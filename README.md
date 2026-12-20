# ![Sam’s Memories — Switch agents. Keep context.](assets/social-preview.png)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (min-width: 768px)" srcset="assets/handoff.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/handoff-mobile.png">
  <source media="(min-width: 768px)" srcset="assets/handoff.gif">
  <img src="assets/handoff-mobile.gif" alt="A repo-only reminder misses the next project. Shared memory starts it with pnpm and Oxlint.">
</picture>

## Universal shared memory

Shared memory for any app, website or CLI that can access GitHub.

- 💻 [Codex CLI](setup/desktop.md)
- 💻 [Claude Code CLI](setup/desktop.md)
- 💻 [OpenCode](setup/desktop.md)
- 💻 [Antigravity CLI](setup/desktop.md)
- 💻 [GitHub Copilot CLI](setup/desktop.md)
- 🥧 [Pi](setup/pi.md)
- 🪽 [Hermes Agent](setup/hermes.md)
- 🦞 [OpenClaw](setup/openclaw.md)
- 🛠️ [Grok Build (formerly Cursor)](setup/grok-build.md)
- 🖥️ [Codex Mac](setup/desktop.md)
- 🖥️ [Claude Mac](setup/claude.md)
- 📱 [Codex iOS](setup/desktop.md) via ChatGPT Remote
- 📱 [Claude iOS](setup/claude.md)
- 📱 [ChatGPT iOS](setup/chatgpt.md)
- 🌐 [ChatGPT.com](setup/chatgpt.md)
- 🌐 [Claude.ai](setup/claude.md)
- 🌐 [Grok.com](setup/grok.md)
- 🤖 [Grok Bot](setup/grok.md)

Connect the [same private notes](setup/storage.md). Attachments are snapshots.
Browse and edit them in [Obsidian](setup/obsidian.md).

## Features

- 🔁 **Switch agents mid-task.** [Hand off](PARK.md) what failed and what to try next.
- 🎯 **Stop repeating yourself.** [Automatic recall](setup/trigger.md) loads relevant notes to save tokens. Manual mode is optional.
- 🧭 **Keep preferences in scope.** Correct a project rule or [withdraw it](.agents/skills/review-memory/SKILL.md) everywhere it applies.
- 🔎 **Trace decisions.** [Check what changed and why](.agents/skills/memory-history/SKILL.md). A proposal stays a proposal.
- 📚 **Keep research alongside memories.** [Park a study](PARK.md) without turning it into instructions.
- 🧹 **Keep notes current.** The [Boy Scout rule](.agents/skills/boy-scout/SKILL.md) asks agents to fix stale guidance as they work.
- 🔒 **Own your memory.** Keep it locally or in a private repo. No memory subscription required.
- 📝 **It’s just Markdown.** Read and edit it in any text editor.

## Great for when you need

- Shared memory without running an MCP server
- Local recall without an embedding model or a database to maintain
- A plain folder with no mandatory indexing infrastructure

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

### Pick up where Claude Code left off

```text
Hey Codex, recap the
handoff we created with
Claude Code yesterday.
```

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
