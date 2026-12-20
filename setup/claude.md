# Claude.ai, Claude Mac and Claude iOS

## Automatic recall by default

Open a private project and [connect your approved notes](storage.md)
or add selected files as snapshots. In project instructions, append
the [automatic recall rule](trigger.md) with approval. Preserve existing
instructions. On iOS, configure the same project on Claude.ai if editing
is unavailable. On Mac, use the project in Claude Desktop or the approved
folder in Cowork. [Account instructions](https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features)
apply more broadly. Ask first.

In a fresh chat, ask about a saved decision without naming memory.
Check the file and date. If Claude can't update the original, return
an unsaved draft.

## Manual mode

Follow the [opt-out steps](trigger.md). Where enabled, check Settings → Capabilities for file creation and code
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
