# Sam's Memories

![Illustrated demo. Codex saves the picnic plan. Claude Code changes my job from cups to ice. Grok confirms Jo has cups, Antigravity drafts a reminder, and Grok Bot tells me at the store to buy just ice.](assets/picnic.gif)

**Change the plan in one chat. Get the right answer in another.**
This illustrated demo assumes each agent can read the same up-to-date private note.

This is a Markdown starter for personal or team memory. You can read every
note, change agents, and check what the next conversation will find.
It runs without an account, database, background process or model API.

## Get started

Paste this into the AI app you already use. You can try it on your phone
without GitHub. For lasting memory, give it a **separate private copy**.
You don't need to put anything in your other projects.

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

## Try one of these

**Recover a decision**

```text
What did we decide about [topic]? Show me what changed and cite the original note.
```

**Pick up where you left off**

```text
Resume [project] from my last handoff. What's the first thing I can do in ten minutes?
```

**Stop repeating yourself**

```text
Remember that I prefer three bullets for weekly updates only. Show me what that replaces and use it to draft my next update.
```

## Check the connection

In a new chat ask for the saved preference without giving away the answer.
Ask for the note path and evidence. If the agent only produced a draft,
save it in your private copy first. [Connect another agent](setup/desktop.md)
to the same files.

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
