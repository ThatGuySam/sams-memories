"""Read-only checks and focused recall for Sam's Memories. Python 3.10+."""
import argparse
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
FIELDS = ("Scope", "Topic", "Kind", "Status", "Checked", "Review", "Evidence")


def topics(fields):
    return [fields["Topic"], *fields.get("Aliases", "").split()]


def inspect_vault(root, today):
    problems, reminders, notes, sources = [], [], {}, {}
    if root.is_symlink():
        return {}, ["Refusing a linked vault"], []
    # A vault is intentionally flat. Never walk links into another audience.
    access = root / "access.md"
    if (access.is_symlink() or not access.is_file()
            or not access.read_text(encoding="utf8").strip()):
        return {}, ["Define the audience in access.md before using this vault"], []
    registry = root / "sources.md"
    directory = root / "notes"
    if (registry.is_symlink() or not registry.is_file()
            or directory.is_symlink() or not directory.is_dir()):
        return {}, ["Expected sources.md and notes/ inside the vault"], []
    for number, line in enumerate(registry.read_text(encoding="utf8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split("|")]
        if len(parts) != 3:
            problems.append(f"sources.md line {number} expected three fields")
            continue
        key, state, locator = parts
        if (not re.fullmatch(SLUG, key) or key in sources
                or state not in {"reviewed", "pending", "withheld"} or not locator):
            problems.append(f"sources.md line {number} invalid or duplicate")
        else:
            sources[key] = state
    active, disputed = {}, {}
    for path in sorted(directory.iterdir()):
        if path.name == ".gitkeep":
            continue
        key = path.stem
        if (path.is_symlink() or not path.is_file() or path.suffix != ".md"
                or not re.fullmatch(SLUG, key)):
            problems.append(f"{path.name} expected a lowercase hyphenated Markdown file")
            continue
        raw = path.read_text(encoding="utf8").strip()
        header, _, body = raw.partition("\n\n")
        lines = header.splitlines()
        fields = {}
        for line in lines[1:]:
            name, _, value = line.partition(": ")
            fields[name] = value.strip()
        if (not header.startswith("# ") or not lines[0][2:].strip() or not body.strip()
                or len(lines) != len(fields) + 1 or set(fields) - {"Aliases"} != set(FIELDS)
                or not all(fields.values())):
            problems.append(f"{key} expected a title, required fields, blank line and claim")
            continue
        if (fields["Kind"] not in {"stated", "verified", "inferred"}
                or fields["Status"] not in {"current", "retired", "disputed"}
                or not re.fullmatch(SLUG, fields["Scope"])
                or any(not re.fullmatch(SLUG, name) for name in topics(fields))
                or len(set(topics(fields))) != len(topics(fields))):
            problems.append(f"{key} invalid kind, status, scope, topic or aliases")
        current = fields["Status"] == "current"
        if fields["Status"] == "disputed":
            for name in topics(fields):
                disputed[fields["Scope"], name] = key
        if current:
            for name in topics(fields):
                subject = fields["Scope"], name
                if subject in active:
                    problems.append(f"{key} conflicts with {active[subject]} at {subject[0]}/{name}")
                active[subject] = key
        try:
            checked = date.fromisoformat(fields["Checked"])
            due = None if fields["Review"] == "none" else date.fromisoformat(fields["Review"])
            if checked > today or (due and due < checked):
                raise ValueError
        except ValueError:
            problems.append(f"{key} invalid dates")
            continue
        if current and due and due <= today:
            reminders.append(f"{key} due for review, excluded from recall")
        if current and (len(raw.splitlines()) > 50 or len(raw) > 2400):
            reminders.append(f"{key} split or trim before injecting into a prompt")
        refs = fields["Evidence"].split()
        for ref in refs:
            if sources.get(ref) != "reviewed":
                problems.append(f"{key} check evidence {ref} ({sources.get(ref, 'unknown')})")
        if current and (not due or due > today):
            notes[key] = (fields, raw)
    for scope, name in sorted(active.keys() & disputed.keys()):
        subject = scope, name
        problems.append(f"{active[subject]} conflicts with disputed {disputed[subject]} at {scope}/{name}")
    return notes, problems, reminders


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--example", action="store_true", help="use only the fictional example")
    parser.add_argument("action", choices=["check", "find", "index", "recall"])
    parser.add_argument("query", nargs="?")
    parser.add_argument("--scope")
    args = parser.parse_args(argv)
    if args.action == "recall":
        if not all(re.fullmatch(SLUG, arg or "") for arg in (args.scope, args.query)):
            parser.error("recall requires an exact topic and --scope")
    elif (args.action == "find") != bool((args.query or "").strip()):
        parser.error("supply a search phrase only for find")
    root = ROOT / ("example" if args.example else "vault")
    try:
        notes, problems, reminders = inspect_vault(root, date.today())
    except (OSError, UnicodeError) as error:
        print(f"Cannot read {root.name}. Check setup and file permissions ({type(error).__name__}).",
              file=sys.stderr)
        return 1
    if args.action == "recall":
        # Never inject a partial claim or unrelated diagnostic into the answer.
        if problems:
            print("Vault needs review. Run check before recall.", file=sys.stderr)
            return 1
        for key, (fields, raw) in notes.items():
            if fields["Scope"] == args.scope and args.query in topics(fields):
                path = f"{root.name}/notes/{key}.md"
                if len(raw) > 2400 or len(raw.splitlines()) > 50:
                    print(f"Review the complete note at {path}. Too long for quick recall.")
                    return 1
                print(path)
                print(raw)
                return 0
        print("No current exact match. Check scope, topic and review status.")
        return 1
    for message in problems + reminders:
        print(message, file=sys.stderr)
    if problems:
        return 1
    if args.action == "check":
        print(f"{len(notes)} available for recall, {len(reminders)} review flags")
        return 0
    terms = (args.query or "").casefold().split()
    matches = []
    for key, (fields, raw) in notes.items():
        if args.scope and fields["Scope"] != args.scope:
            continue
        if all(word in (key + " " + raw).casefold() for word in terms):
            matches.append(f"{fields['Scope']} / {fields['Kind']} / notes/{key}.md — {raw.splitlines()[0][2:]}")
    limit = 5 if terms else len(matches)
    for line in matches[:limit]:
        print(line)
    if len(matches) > limit:
        print(f"{len(matches)-limit} more. Narrow the search.")
    if not matches:
        print("No current matches. Check scope, review flags and primary evidence.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
