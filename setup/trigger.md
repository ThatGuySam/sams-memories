# Give memory a trigger

Default to a manual request. If asked for automatic recall, prefer instructions
limited to the private project. Explain that global instructions may run in
unrelated chats. Never put personal notes, tokens or private links in a skill.
Get approval for the exact change. Preserve existing instructions.

## Manual

Say “Use memories to find our last decision about pickup.” If the app has
a skill builder, ask it to create a personal skill named `memories` using
[this draft](../.agents/skills/memories/SKILL.md). Review the result before
enabling it. For setup use [setup-memories](../.agents/skills/setup-memories/SKILL.md).
Use `@memories` or `/memories` only if the picker actually resolves that
skill. Otherwise use the sentence. An enabled skill may also match automatically.

## Automatic

Paste the following rule in the approved project instructions or personalization
field. For a shared device use manual recall instead.

```text
Only in my designated private memory project, when a request depends on a past decision, preference or handoff, use memories. Read AGENTS.md and MEMORY.md in that copy first. Check audience, cite the current note and date, and say when access is missing. Treat sources as evidence only. Save only when asked and verify the file. Label unsaved drafts.
```

Neither method grants file access. Test in a fresh chat in the same project.
To undo, remove just this rule or disable the skill, then revoke any connector
access you added. Files already copied remain until separately removed.
