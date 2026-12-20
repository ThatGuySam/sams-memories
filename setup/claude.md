# Claude

## iOS and chat

Open a private project. Paste the [manual request or scoped rule](trigger.md)
in chat or project instructions respectively. If project editing is absent,
use the same project on the web to configure it. A profile preference
applies broadly. Ask before using it. Attach only selected approved files
for a snapshot. If the app can't update the original, hand back an unsaved
draft. [Personalization](https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features)

## Web and desktop skills

Where enabled, check Settings → Capabilities for file creation and code
execution. In Customize → Skills add a personal skill. For ZIP upload,
package only a folder named `memories` containing [SKILL.md](../.agents/skills/memories/SKILL.md).
From an unzipped starter on a computer with zip, run
`(cd .agents/skills && zip -X ../../dist-memories.zip memories/SKILL.md)`
using a fresh output name. Inspect the archive. Enable it and ask “Use
memories to recall my preference.” Check availability separately on iOS.
[Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Cowork

Use an approved local folder on desktop where supported. In a remote
session or on mobile check which connected files the session can actually
reach. Verify the destination after an edit. When [chat and Cowork share
one interface](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork),
use the same capability check. Never infer write access from mode alone.

For Claude Code use [desktop](desktop.md). Return to [setup](../START.md).
