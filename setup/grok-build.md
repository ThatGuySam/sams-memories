# Grok Build and Cursor

[Cursor is now Grok Build](https://forum.cursor.com/t/cursor-is-now-grok-build/179623).
Use the installed app name, version and visible tools to pick one route.
Ask which interface is open only if you can't tell. Keep the current version.

Open the approved private copy as the workspace. For first setup use
[setup-memories](../.agents/skills/setup-memories/SKILL.md). For everyday
recall use [memories](../.agents/skills/memories/SKILL.md). If already in
START.md, continue setup here without restarting the installer.

## Automatic recall by default

Check whether the workspace loads [AGENTS.md](../AGENTS.md). If needed,
append the [automatic recall rule](trigger.md) with permission to the
private project's always-on rules. Test a saved preference without naming
the skill. Check the source and date.

## Manual mode

Follow the [opt-out steps](trigger.md) before selecting a skill below.
Use only a listed trigger or say “Use memories”.

### Editor or Agents Window

Check the [editor skill locations](https://docs.grok.com/build/agents-window/skills).
Look for the bundled skill in the project skill picker. Current versions
read `.agents/skills/` and `.cursor/skills/`. If an older Cursor release
misses it, point the agent to the linked SKILL.md directly. For persistent
discovery, offer to copy only the reviewed skill into the matching
`.cursor/skills/` subfolder with permission. Never overwrite a skill.

### Grok Build CLI

Check [CLI skill discovery](https://docs.grok.com/build/features/skills-plugins-marketplaces).
In the private root, inspect `/skills` for an existing match. If missing,
read the linked file directly. With approval, copy the selected skill
folder into the project's `.grok/skills/` if absent. Reopen the session
and check the picker before invoking a slash command.

## Verify the connection

If controls differ, consult the linked official docs for the installed
version. Never put private content in a search. Use the direct file
fallback if discovery remains uncertain. Leave global settings and cloud
sync alone. Remote agents need separate permission and access to the notes.

Return to [setup](../START.md) for the fresh-chat test. Check that the
agent cites the right file and date. Verify writes separately by reopening
an approved change. If read-only, mark any draft unsaved.
