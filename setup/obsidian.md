# Obsidian

Use Obsidian as a visual editor for the same Markdown files your agents read.
No community plugin or import is required.

1. Use your existing [private local copy](storage.md). If starting fresh,
   continue at “Prove it works” in [setup](../START.md) to create it.
2. In Obsidian's vault switcher choose **Open folder as vault** and select
   the existing `vault/` folder. You should see `access.md`, `sources.md`
   and `notes/`. Keep the agent pointed at the parent folder.
3. Open a note in Source mode. Preserve the [seven fields](../FORMAT.md)
   and blank line. Keep attachments, daily notes and subfolders outside
   `notes/`. Keep studies and handoffs in the sibling [docs folder](../PARK.md).
4. To check the connection, have the agent save a harmless approved
   preference. Verify it in Obsidian. After an authorized edit, ask a fresh
   agent session to cite the updated note and date.

Obsidian stores its settings under `.obsidian/`. Check access before
enabling sync or plugins. Avoid syncing one vault with two services.
Obsidian opens local files. A GitHub link alone won't keep them current.

## Agent recall

Obsidian itself doesn't run the agent. Configure [automatic or manual recall](trigger.md)
in the connected agent. Return to [setup](../START.md) for that app's guide.

[Open an existing folder](https://obsidian.md/help/vault)
