# Hermes Agent

Use [setup](../START.md) to confirm the private folder, audience and
permissions. Start Hermes in that folder with a personal profile. For a
gateway, check the actual working directory and who can reach the agent.
Keep personal notes out of shared channels.

## Automatic recall by default

Start a new session in the private copy. Hermes reads project instructions
from [AGENTS.md](../AGENTS.md). Check for a higher-priority `.hermes.md`
or `AGENTS.override.md` first. If either takes precedence, offer to append
the [recall rule](trigger.md) to the active private file with approval.
Preserve existing instructions and identify the approved folder there.

Keep vault contents out of Hermes profile memory. Use the original files
so corrections take effect without maintaining a second copy.

## Manual mode

Apply the [manual rule](trigger.md) in the active file. With permission,
copy the reviewed [memories skill](../.agents/skills/memories/SKILL.md)
to `~/.hermes/skills/memories/SKILL.md` for the default profile. Check
for an existing skill first. Use the active profile's skills directory
for other profiles. Restart and confirm `/memories` is listed.
If unavailable, say “Use memories”.

## Check the connection

Run the [fresh-chat test](trigger.md). Check the cited
file and date against the private copy. In manual mode confirm a plain
question skips vault access before trying the command.

[Hermes context files](https://hermesagent.com/docs/user-guide/features/context-files) ·
[Hermes skills](https://hermesagent.com/docs/user-guide/features/skills)
