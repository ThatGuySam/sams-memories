# <img src="../../assets/icon-64.png" width="32" height="32" alt=""> What a diff leaves out

You tried a longer timeout, saw the same failure and reverted the change.
How would a new session know? Give it [one handoff](docs/handoffs/export.md).
This example uses an offline API and 1,247 fictional invoice IDs.

## Try the second half first

From the starter root, make a disposable copy. The first check should fail twice.

```sh
demo=$(mktemp -d)
cp -R example-docs/export/. "$demo/"
cd "$demo"
python3 check.py
```

Open a fresh coding agent in that directory. Give it this prompt.

> Read docs/handoffs/export.md. Verify it against the code. What can we
> skip? Fix only export.py, run python3 check.py and show the result.

Both rows should say `1247/1247 invoices   PASS`. The check compares every ID
in order. A repeated first page won't fool it.

## Try the switch yourself

Start with another disposable copy. Move the supplied handoff outside the
folder. In your first CLI, ask the agent to use [Park](../../.agents/skills/sams-park/SKILL.md)
from your private starter. Give it the path to that skill and this prompt.

> Park the export bug for another agent in docs/handoffs/export.md.
> Use run.txt and the code. Include what failed and the next test.
> Leave the code alone.

Open the second CLI in that folder and use the first prompt above.
Give each tool access only to the files it needs. Running the Python
example is local. Using a hosted agent can send it the example files.

## Check whether the handoff is stale

The handoff still says the bug is open. After the fix, try a third agent
in the same folder. Here’s what Antigravity reported in a fresh read-only
session with the handoff path configured.

```console
$ agy -p "What did we rule out? Check the fix."
Ruled out longer timeouts: 5s/60s got 1000/1247.
export.py now loops next_cursor to None, 1247 IDs.
python3 check.py denied; unrun, export.md stale.
```

It could inspect the loop. Only the independent test established that
all IDs came back in order. If your agent doesn't know the path, try one
of these commands.

```sh
agy -p "Read docs/handoffs/export.md and export.py. What did we rule out? Is the note still current?"
grok -p "Read docs/handoffs/export.md and export.py. What did we rule out? Is the note still current?"
```

For [Grok Bot](../../setup/grok.md), share the fictional note and changed
file in a private chat and ask the same question. A good answer distinguishes
a code change from a passing test. Supply the new output if it can't run tests.

## How the original export replay was made

Claude Code read the original failing output and used Sam's Park.
Local instructions gave both agents the handoff path, the test command,
edit boundaries and a three-line reply limit. Codex started without the
Claude conversation. It read the note, changed the export loop and ran
the check. We reran it independently. The original replay retyped the prompts and
replays the replies, omitting queue settings, permissions, tool traffic
and waits. The original log is named run.txt here so it ships with Git.
The two review commands above are optional variations.
