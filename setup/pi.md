# Pi

Follow [setup](../START.md) to confirm the private folder and who can
access it. Start Pi in the root of that copy, one level above `vault/`.
Keep the starter instructions and skills with the notes.

## Automatic recall by default

Pi loads [AGENTS.md](../AGENTS.md) on startup and discovers project skills
in `.agents/skills/`. Check the startup diagnostics for conflicting
instructions, disabled skills or another skill named `memories`.
Keep personal rules in the private copy. If the current instructions
lack the [recall rule](trigger.md), ask before appending it there.

Restart in that folder. In a fresh session ask about a saved preference
without naming it. Check the cited note and date against the private copy.

## Manual mode

Use the [manual rule](trigger.md) in the private copy. With permission,
add `disable-model-invocation: true` to the local
[memories skill](../.agents/skills/memories/SKILL.md) frontmatter.
Run `/reload` and start a fresh session. Confirm a plain question skips
the vault. Then try this with an existing handoff.

```text
/skill:memories What did we already rule out?
```

If discovery fails, say “Use memories” and confirm file access before retrying.

[Pi project instructions](https://pi.dev/) ·
[Pi skills](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md)
