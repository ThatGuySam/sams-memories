# OpenClaw

Follow [setup](../START.md) for consent and storage. Use a dedicated
personal agent with a private workspace. Confirm who can send it messages.
Never connect a personal vault to a group, public bot or shared channel.

## Automatic recall by default

Check the agent's actual workspace. With approval, put the private copy
in a separate folder inside that workspace, or connect an existing copy
the agent can already read. Keep sandbox restrictions in place.

Append the [recall rule](trigger.md) to the workspace's active `AGENTS.md`
with permission. Include the approved folder and tell the agent to follow
that folder's [AGENTS.md](../AGENTS.md) and [MEMORY.md](../MEMORY.md)
for relevant requests. A nested folder alone may not load those rules.

Preserve OpenClaw's own workspace files. Never overwrite its `MEMORY.md`
with the starter's instructions or duplicate private notes in startup files.

## Manual mode

Replace the automatic rule with the [manual rule](trigger.md) in the active
instructions. With approval, copy the [memories skill](../.agents/skills/memories/SKILL.md)
to `skills/memories/SKILL.md` in this agent's workspace. Check for name
conflicts. In the copied frontmatter set `disable-model-invocation: true`
and keep `user-invocable: true`. Start a new session and try
`/skill memories` with a question. If unavailable, say “Use memories”.

## Check the connection

Run the [fresh-chat test](trigger.md) in a private
session. Verify the answer cites the approved folder's note and date.
If access fails, report the missing permission and stop.

[OpenClaw workspace](https://docs.openclaw.ai/concepts/agent-workspace) ·
[OpenClaw skills](https://docs.openclaw.ai/tools/skills)
