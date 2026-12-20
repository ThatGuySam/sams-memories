import contextlib
import io
import re
import shutil
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import memory


class VaultTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.vault = self.root / "vault"
        shutil.copytree(memory.ROOT / "example", self.vault)
        self.note = self.vault / "notes/pickup.md"

    def run_cli(self, *args):
        out = io.StringIO()
        with patch.object(memory, "ROOT", self.root), contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(out):
            code = memory.main(args)
        return code, out.getvalue()

    def test_scoped_recall(self):
        code, result = self.run_cli("recall", "pickup", "--scope", "home")
        self.assertEqual(code, 0)
        self.assertEqual(result, "vault/notes/pickup.md\n" + self.note.read_text().strip() + "\n")
        for subject, scope in [("pick", "home"), ("pickup", "office")]:
            code, result = self.run_cli("recall", subject, "--scope", scope)
            self.assertEqual(code, 1)
            self.assertNotIn("Saturday", result)
        with self.assertRaises(SystemExit):
            self.run_cli("recall", "pickup")

    def test_editor_metadata_is_not_memory(self):
        before = self.run_cli("index")
        for name in (".obsidian", ".trash"):
            folder = self.vault / name
            folder.mkdir()
            (folder / "private.md").write_text("Unrelated editor state")
        self.assertEqual(self.run_cli("index"), before)
        self.note.write_text(self.note.read_text().replace("Saturday", "Monday"))
        code, answer = self.run_cli("recall", "pickup", "--scope", "home")
        self.assertEqual(code, 0)
        self.assertIn("Monday", answer)
        self.assertNotIn("Saturday", answer)

    def test_recall_never_truncates_or_guesses(self):
        original = self.note.read_text()
        for raw in [original.replace("current", "disputed"),
                    original.replace("none", "2026-01-05"),
                    original.replace("owner-02", "missing"),
                    original + "x" * 2401 + " except Saturday"]:
            self.note.write_text(raw)
            code, output = self.run_cli("recall", "pickup", "--scope", "home")
            self.assertEqual(code, 1)
            self.assertNotIn("Saturday", output)
        self.note.write_text(original)
        shutil.copy(self.note, self.note.with_name("copy.md"))
        self.assertEqual(self.run_cli("recall", "pickup", "--scope", "home")[0], 1)

    def test_correction(self):
        code, result = self.run_cli("find", "pickup", "--scope", "home")
        self.assertEqual(code, 0)
        self.assertIn("Saturday", result)
        self.assertNotIn("Former", result)
        self.assertNotIn("Seed", result)
        self.assertIn("Seed", self.run_cli("find", "pickup", "--scope", "garden-club")[1])
        self.assertIn("No current", self.run_cli("find", "Tuesday")[1])

    def test_withdrawal_blocks_recall_even_for_retired_citations(self):
        registry = self.vault / "sources.md"
        for state in ("withheld", "pending"):
            for key in ("owner-01", "owner-02"):
                original = registry.read_text()
                registry.write_text(original.replace(key + " | reviewed", key + " | " + state))
                code, output = self.run_cli("index")
                self.assertEqual(code, 1)
                self.assertIn(state, output)
                self.assertNotIn("Saturday", output)
                registry.write_text(original)

    def test_overdue(self):
        self.note.write_text(self.note.read_text().replace("none", "2026-01-05"))
        notes, errors, flags = memory.inspect_vault(self.vault, date(2026, 1, 5))
        self.assertFalse(errors)
        self.assertTrue(flags)
        self.assertNotIn("pickup", notes)

    def test_aliases(self):
        original = self.note.read_text()
        def assign(names):
            self.note.write_text(original.replace("Topic: pickup", f"Topic: pickup\nAliases: {names}"))
        assign("collection box-pickup")
        for name in ("collection", "box-pickup"):
            self.assertEqual(self.run_cli("recall", name, "--scope", "home"),
                             self.run_cli("recall", "pickup", "--scope", "home"))
        self.assertEqual(self.run_cli("recall", "collection", "--scope", "office")[0], 1)
        for names in ("pickup", "bad!", "a a", "", "foo\nAliases: bar"):
            assign(names)
            self.assertEqual(self.run_cli("check")[0], 1)
        assign("collection")
        other = self.note.with_name("other.md")
        for topic in ("collection", "different\nAliases: collection"):
            other.write_text(original.replace("Topic: pickup", f"Topic: {topic}"))
            self.assertIn("conflicts", self.run_cli("check")[1])
            self.assertNotIn("Saturday", self.run_cli("recall", "pickup", "--scope", "home")[1])
        other.write_text(original.replace("Topic: pickup", "Topic: collection").replace("current", "disputed"))
        self.assertIn("home/collection", self.run_cli("check")[1])
        for name in ("collection", "pickup"):
            self.assertEqual(self.run_cli("recall", name, "--scope", "home")[0], 1)
        other.write_text(other.read_text().replace("disputed", "retired"))
        self.assertIn("Saturday", self.run_cli("recall", "collection", "--scope", "home")[1])
        self.assertEqual(self.run_cli("check")[0], 0)

    def test_duplicate(self):
        shutil.copy(self.note, self.note.with_name("copy.md"))
        self.assertIn("conflicts", self.run_cli("check")[1])

    def test_dispute(self):
        self.note.write_text(self.note.read_text().replace("current", "disputed"))
        self.assertNotIn("Saturday", self.run_cli("index")[1])

    def test_missing_evidence(self):
        self.note.write_text(self.note.read_text().replace("owner-02", "owner-02 missing"))
        self.assertIn("unknown", self.run_cli("check")[1])

    def test_bad_date_and_missing_field(self):
        original = self.note.read_text()
        for invalid in ("Checked: never", "Date: 2026-01-04", "Checked: 9999-12-31"):
            self.note.write_text(original.replace("Checked: 2026-01-04", invalid))
            self.assertEqual(self.run_cli("check")[0], 1)

    def test_reject_link(self):
        self.note.with_name("linked.md").symlink_to(self.note)
        self.assertEqual(self.run_cli("check")[0], 1)

    def test_missing_boundary(self):
        (self.vault / "access.md").write_text("")
        self.assertIn("access.md", self.run_cli("index")[1])

    def test_private_note_never_in_example(self):
        self.note.write_text(self.note.read_text().replace("Saturday", "SENTINEL"))
        shutil.copytree(memory.ROOT / "example", self.root / "example")
        self.assertNotIn("SENTINEL", self.run_cli("--example", "index")[1])

    def test_links_and_skill_entries(self):
        root = memory.ROOT
        self.assertEqual((root / "CLAUDE.md").read_text().strip(), "@AGENTS.md")
        paths = [root / name for name in ("AGENTS.md", "README.md", "PROJECT.md",
                                           "MEMORY.md", "WHY.md", "FORMAT.md", "PARK.md")]
        paths.extend([root / "START.md", root / "IMPORT.md", *root.glob("setup/*.md"),
                 *root.glob(".agents/skills/*/SKILL.md"),
                 *root.glob("example/**/*.md"), *root.glob("example-docs/**/*.md")])
        for path in paths:
            prose = re.sub(r"^```.*?^```[ \t]*$", "", path.read_text(), flags=re.M | re.S)
            for link in re.findall(r"\]\(([^)]+)\)", prose):
                if not link.startswith("https://"):
                    self.assertTrue((path.parent / link).is_file(), (path, link))
        for name in ("memories", "setup-memories", "sams-park", "boy-scout", "review-memory", "reset-context", "remember", "memory-history"):
            self.assertTrue((root / ".claude/skills" / name / "SKILL.md").is_file())

    def test_parked_studies_do_not_change_recall(self):
        docs = self.root / "docs/research"
        docs.mkdir(parents=True)
        before = self.run_cli("index")
        for i in range(100):
            (docs / f"study-{i}.md").write_text("# Proposed weekend shift")
        self.assertEqual(self.run_cli("index"), before)
        self.assertIn("No current", self.run_cli("find", "weekend")[1])
        self.assertIn("Seed library", self.run_cli("find", "pickup", "--scope", "garden-club")[1])

    def test_handoff_leads_to_current_decision(self):
        path = memory.ROOT / "example-docs/handoffs/pickup.md"
        self.assertIn("../../example/notes/seeds.md", path.read_text())
        handoffs = self.root / "docs/handoffs"
        handoffs.mkdir(parents=True)
        reminder = handoffs / "pickup.md"
        for summary in ("Saturday suggested", "Old reminder says Saturday", "Schedule omitted"):
            reminder.write_text(summary)
            code, answer = self.run_cli("recall", "pickup", "--scope", "garden-club")
            self.assertEqual(code, 0)
            self.assertIn("Thursday", answer)
            self.assertIn("Evidence: club-01", answer)
            self.assertNotIn(summary, answer)

    def test_no_example_fallback(self):
        self.vault.rename(self.root / "example")
        self.assertEqual(self.run_cli("index")[0], 1)
        self.assertIn("Saturday", self.run_cli("--example", "index")[1])


if __name__ == "__main__":
    unittest.main()
