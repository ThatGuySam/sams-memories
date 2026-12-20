# Sam's Memories

<picture>
  <source media="(prefers-reduced-motion: reduce) and (min-width: 768px)" srcset="assets/handoff.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/handoff-mobile.png">
  <source media="(min-width: 768px)" srcset="assets/handoff.gif">
  <img src="assets/handoff-mobile.gif" alt="A repo-only reminder misses the next project. Shared memory starts it with pnpm and Oxlint.">
</picture>

## Features

- 💻 **Shared CLI memory.** [Codex, Claude Code, OpenCode and Antigravity](setup/desktop.md) can use one private folder.
- 🌐 **Web apps.** Reuse decisions in [ChatGPT](setup/chatgpt.md) and [Claude](setup/claude.md) through connected files or attachments.
- 📱 **Mobile apps.** Resume on your phone with a private project or a [handoff](PARK.md) snapshot.
- ⚡ **Token-efficient context.** [Enable automatic recall](setup/trigger.md) to load only relevant notes.
- 🔁 **Switch agents mid-task.** [Park](PARK.md) failed attempts and the next check together.
- 🔍 **Trace decisions.** [Check sources](FORMAT.md) and keep proposals separate from approvals.
- 🔒 **Own your Markdown.** [Store it privately](setup/storage.md) and edit it anywhere.

## Get started

Paste this into your agent.

```text
Set up private memories.
On GitHub, open the repo
ThatGuySam/sams-memories
and follow START.md.
```

## Bring your preferences with you

Preview saved preferences during setup or anytime.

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

Check folder access before saving.

Git ignores your vault, handoffs and backups by default.

[Connect another agent](setup/desktop.md) · [Storage options](setup/storage.md) · [Privacy](SECURITY.md)

## Go further

- [Try the export bug](example-docs/export/README.md) locally.
- [Correct a memory](.agents/skills/remember/SKILL.md) or [retire an outdated answer](.agents/skills/review-memory/SKILL.md).
- [Explore the Boy Scout rule](.agents/skills/boy-scout/SKILL.md).

## Credit

Lauren Tan’s [brainmaxxing](https://github.com/poteto/brainmaxxing) inspired this Markdown system.
I added [scoped corrections and recall checks](WHY.md).

[Sam’s Park](https://github.com/ThatGuySam/skills/tree/main/skills/sams-park) is included.
