# Sam's Memories

<picture>
  <source media="(prefers-reduced-motion: reduce) and (min-width: 768px)" srcset="assets/handoff.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/handoff-mobile.png">
  <source media="(min-width: 768px)" srcset="assets/handoff.gif">
  <img src="assets/handoff-mobile.gif" alt="Fictional terminal demo. Asked to use pnpm for every new project, Codex replies “You're right” and offers to update only this repo’s AGENTS.md. In a new repo, Claude Code reads shared memories and starts with the latest pnpm and Oxlint.">
</picture>

## Get started

Paste this into your agent.

```text
Set up private memories.
On GitHub, open the repo
ThatGuySam/sams-memories
and follow START.md.
```

## Bring your preferences with you

Setup offers a preview after your first result. You can also start here.

```text
Preview my preferences.
On GitHub, open the repo
ThatGuySam/sams-memories
and follow IMPORT.md.
Ask before you read or
save my private data.
```

## Try it

### Stop repeating the same correction

```text
Save my last correction
for this project only.
Show me the new rule and
where you saved it.
```

### Keep proposals out of the release notes

```text
Write my release notes
in my usual style.
Use approved changes.
Keep proposals separate.
```

### Switch agents mid-task

```text
Find the latest project
handoff in my memories.
Check what changed and
skip fixes we tried.
Run the next safe check
and show me the result.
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
