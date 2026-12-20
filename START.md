# Set up Sam's Memories

Guide the user one step at a time. Keep the first reply under 60 words.
Ask one question per turn, offer at most two concrete options and allow
“skip”. Resume without repeating questions, resetting files or expanding access.

## Show the payoff

Explain the next action. If no vault is connected, demonstrate with this
fictional example immediately. Never save example data.

> I’ll check what this app can save. In this sample, you told one agent to use pnpm.
> When you say “Set up this repo,” the next agent uses pnpm and checks the lockfile.
> What’s one correction you keep repeating?

Before privacy is clear, request only harmless examples. For an existing
vault start with an authorized lookup instead. For an explicit import or
second-device request go directly to that step, preserving privacy checks.

## Choose the route silently

Check the app, mode and device. If unclear ask which app
they're using. Read only its guide. Resolve relative files from the starter
root in the approved copy or https://raw.githubusercontent.com/ThatGuySam/sams-memories/main/
for public instructions only. If blocked, ask for the specific file. Never
send private paths or queries to the public repo.

- [ChatGPT](setup/chatgpt.md) including iOS, Chat and Work
- [Claude](setup/claude.md) including iOS, chat and Cowork
- [Desktop and CLI](setup/desktop.md) including Codex, Claude Code, OpenCode and Antigravity
- [Pi](setup/pi.md)
- [Obsidian](setup/obsidian.md) for browsing and editing
- [Hermes Agent](setup/hermes.md)
- [OpenClaw](setup/openclaw.md)
- [Meta Muse](setup/muse.md)
- [Grok Build or Cursor](setup/grok-build.md) including the editor, Agents Window and CLI
- [Grok and Grok Bot](setup/grok.md) including web and mobile
- Other apps use the [recall instructions](setup/trigger.md).

Default to [automatic recall](setup/trigger.md). Explain scope, offer manual
mode and honor opt-outs. Never widen access for automation.

## Prove it works

1. Say what you can actually access. Offer a separate local private folder
   by default. Follow [storage](setup/storage.md) yourself. No GitHub required.
   Offer Google Drive for cross-device use when suitable.
   Explain the destination and get approval before creating, connecting or
   changing settings. Never save in the public starter or push to its origin.
2. Confirm the audience and policy before reading real content or writing.
   Offer this default for a personal vault — only you and your chosen agent,
   for preferences you explicitly state, excluding secrets and other people's
   details. Your corrections decide. Review when access changes. For a team
   establish authority, exclusions and permissions separately. Check actual
   sharing. If uncertain stay with the sample.
3. Read [AGENTS](AGENTS.md), [MEMORY](MEMORY.md) and [FORMAT](FORMAT.md).
   With approval create only missing vault/access.md, vault/sources.md and
   vault/notes/. Use the [remember skill](.agents/skills/remember/SKILL.md)
   for one approved preference. Apply it immediately to a short draft.
   If read-only, return the proposed files marked **unsaved** and explain
   where to save them. Do not call a chat reply a backup.
4. Reopen the saved file through the intended reader. Report location,
   evidence, and local or synced status. Give one fresh-chat test that omits
   the answer, e.g. “How should you format my weekly update? Cite the file.”
   A correct guess without a file proves nothing. Report pending verification
   until a fresh reader succeeds. Test manual mode with and without the trigger.
5. After the first useful result in each new setup, offer an import once.
   Explain the benefit even if you don't know what the app remembers.
   “I recommend starting with preferences you’ve already taught this app. Want to
   preview them to avoid repeating yourself, or skip for now?”
   If memory isn't accessible, offer a pasted selection instead. If no
   destination is ready, offer the option for later without collecting data.
   Respect a skip. Never repeat on resume or after an explicit decline.
   If already requested go straight to [IMPORT.md](IMPORT.md).
   A yes starts scope selection only. A backup stays separate from recall.
   Ask before promoting any item. Show one approved preference in action.
6. Later, when another app comes up, offer to [connect it](setup/desktop.md)
   to the same copy. Never require a connector to finish.
