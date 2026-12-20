# Sam's Memories

![Terminal replay. Claude Code saves a failed timeout experiment. Codex reads the handoff and fixes pagination. All 1,247 invoices export.](assets/handoff.gif)

**Switch agents mid-bug without explaining everything again.**

Claude Code parked the failed fix. A fresh Codex session got just
“Pick up the export bug. Fix it.” Both could read the same Markdown file.
[Replay the fictional bug](example-docs/export/README.md) or
[read the handoff](example-docs/export/docs/handoffs/export.md).
The GIF condenses real runs with waits and runner options omitted.

## Get started

Paste this into your usual agent. Keep your notes in a **separate private copy**.

```text
Set up Sam's Memories with me. Read https://raw.githubusercontent.com/ThatGuySam/sams-memories/main/START.md and follow the route for this app. Show me a result before asking for account access.
```

Can't open the link? Attach [START.md](START.md) and the guide it asks for.
For a writable copy, [create a private repo](https://github.com/ThatGuySam/sams-memories/generate)
or [download and unzip](https://github.com/ThatGuySam/sams-memories/archive/refs/heads/main.zip)
into a private folder. Open that folder in your agent and say “Read START.md.”
A download alone doesn't connect your apps.

### Optional · bring your memories with you

Setup offers this once. You can skip it and come back anytime.

```text
Help me back up what this app remembers. Read https://raw.githubusercontent.com/ThatGuySam/sams-memories/main/IMPORT.md and show me what's available before saving anything.
```

## Try these across two sessions

**Before you hit a limit**

```text
Park this investigation for a fresh agent. Save the exact repro, what failed and why, the files I changed, and the cheapest test left. Reopen the handoff and give me its path.
```

**In the next agent**

```text
Read [handoff path]. Check the current diff against it. What can we skip? Run the next safe local test and show me what it proves. Leave my edits intact.
```

**Before you ship a draft**

```text
Compare this draft with the last approved decision in my notes. Flag anything we only discussed but wrote as settled. Quote the evidence and suggest the smallest correction.
```

## Check the connection

Ask a fresh agent which approach failed and where it found that evidence.
If the first agent only drafted a handoff, save it privately first.
[Connect another agent](setup/desktop.md) to the same files.

**Your vault is ignored by Git by default.** To share it with another agent
on this machine, point that agent at the same folder and policy. For a team,
use a separate private copy, verify its remote and membership, then remove
only the `/vault/` line from that copy's .gitignore. Review individual files
before committing. Confirm the saved revision from a second authorized reader.
There is no automatic sync. Keep a private backup. See [security](SECURITY.md).

## Park a study or an unfinished task

> Use $sams-park to file this comparison. Link it from the research
> directory and tell me where to pick up tomorrow.

[Sam's Park](https://github.com/ThatGuySam/skills/tree/main/skills/sams-park)
is included. A long study lives in `docs/research/`, beside the private
vault. A handoff points to the next check. Only an approved answer belongs
in memory. Both folders stay out of Git by default.

[Try the fictional example](PARK.md) where a Saturday suggestion leaves
the club's Thursday rule intact.

## How I use it

- **A correction has a scope.** “Make this one shorter” changes the draft.
  “Always send me a one-paragraph recap” changes the next conversation too.
- **A meeting is evidence.** I want the decision, who agreed to do what and
  where to check it. I don't want an entire transcript in every future chat.
- **One memory, several agents.** Point them at the same files. Ask each one
  to cite its answer. If a tool couldn't save a change, it should say so.
- **Leave it better than you found it.** Every edit should make the next
  answer easier to find or harder to get wrong. The [Boy Scout rule](.agents/skills/boy-scout/SKILL.md)
  ends with a lookup, including a check that the old answer stays gone.

## When something goes wrong

| Symptom | What to do |
|---|---|
| The agent keeps forgetting a correction | [Save it once in the right scope](.agents/skills/remember/SKILL.md) |
| Two notes disagree or a source was withdrawn | [Review the affected notes](.agents/skills/review-memory/SKILL.md) |
| A long chat repeats the same failed fix | [Start fresh from verified work](.agents/skills/reset-context/SKILL.md) |
| A new agent claims it remembers but can't cite anything | [Check the connection and the note format](FORMAT.md) |

Run `python3 memory.py check` inside your private copy. Use
`python3 memory.py find "pickup" --scope home` for up to five matching
titles. Know the exact topic? Try `python3 memory.py --example recall pickup --scope home`.
No command writes notes.

Read [why these rules exist](WHY.md) for the evidence and tradeoffs.

## Credit

Lauren Tan's [brainmaxxing](https://github.com/poteto/brainmaxxing) inspired
my own Markdown memory and the practice of reflecting on agent sessions.
I wrote this starter around what I needed after using memory across agents
and with a team. It adds explicit audiences, a source withdrawal check,
scoped corrections and a way to test recall from a clean conversation.
