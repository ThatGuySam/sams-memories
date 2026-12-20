# Sam's Memories

<picture>
  <source media="(prefers-reduced-motion: reduce) and (min-width: 768px)" srcset="assets/handoff.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/handoff-mobile.png">
  <source media="(min-width: 768px)" srcset="assets/handoff.gif">
  <img src="assets/handoff-mobile.gif" alt="Fictional terminal demo. Codex saves a correction after using npm. Claude Code reads the shared preference and installs only the web app and its dependencies with pnpm and a frozen lockfile.">
</picture>

## Get started

Paste this into your agent.

```text
Set up private memories.
Follow START.md on GitHub
in ThatGuySam/sams-memories.
Guide me if you get stuck.
```

## Bring your preferences with you

Setup offers a preview after your first result. You can also start here.

```text
Preview my preferences.
Follow IMPORT.md on GitHub
in ThatGuySam/sams-memories.
Ask before reading or saving
anything private.
```

## Try it

### Stop repeating the same correction

```text
Save my last correction
for this project only.
What will change next time?
Show me where you saved it.
```

### Keep proposals out of the release notes

```text
Write my release notes
in my usual style.
Include approved changes.
List proposals separately.
```

### Switch agents mid-task

```text
Find this project’s latest
handoff in my memories.
Check what changed.
Skip fixes we already tried.
Run the next safe check
locally and show the result.
```

## Keep it private

Use a private folder, restricted Google Drive folder or private GitHub copy.
Check who has access before saving anything.

Git ignores your vault, handoffs and backups by default. Connecting a second agent requires access to the same files.

[Connect another agent](setup/desktop.md) · [Storage options](setup/storage.md) · [Privacy](SECURITY.md)

## Go further

- [Try the export bug](example-docs/export/README.md) in a disposable folder.
- [Park research or an unfinished task](PARK.md) for another agent.
- [Correct a memory](.agents/skills/remember/SKILL.md) or [retire an outdated answer](.agents/skills/review-memory/SKILL.md).
- [Check the evidence](FORMAT.md) behind an answer.
- [See how agents leave notes better](.agents/skills/boy-scout/SKILL.md) after every edit.

## Credit

Lauren Tan’s [brainmaxxing](https://github.com/poteto/brainmaxxing) inspired this Markdown system.
I added [scoped corrections and recall checks](WHY.md) for work across agents and teams.

[Sam’s Park](https://github.com/ThatGuySam/skills/tree/main/skills/sams-park) is included.
