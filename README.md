# Sam's Memories

Tell your agent once that vegetable pickup moved to Saturday. Open a fresh
chat next week and ask when to go. It should say **Saturday**, show where
you corrected it, and leave your garden club's Thursday pickup alone.

This is a Markdown starter for personal or team memory. You can read every
note, change agents, and check what the next conversation will find.
It runs without an account, database, background process or model API.

## Try it in a minute

Give an agent with file access this prompt in the starter folder.

> Read AGENTS.md. Use only the fictional example folder for this exercise.
> When do I pick up my vegetable box? What changed? When is the club pickup?
> Who is going? Cite the files and leave them untouched.

Expect Saturday instead of Tuesday, Thursday for the club, and **unknown**
for the volunteer. See the [correction](example/notes/pickup.md),
[previous answer](example/notes/old-pickup.md) and [club decision](example/notes/seeds.md).

Prefer a terminal? With Python 3.10 or later, try these read-only commands.

```sh
python3 memory.py --example check
python3 memory.py --example find pickup --scope home
python3 memory.py --example index
```

## Make it yours

1. Use **Use this template** to create a **private** repository or download
   a local copy. Check who has access before connecting an agent. Keep a
   separate copy for each audience.
2. Open the folder in your agent and paste the prompt below. For a chat
   project, use [these instructions](CHATGPT-PROJECT-INSTRUCTIONS.md) and
   connect a private copy it can actually read. A read-only agent can draft
   an update. You still need a writer to save it.
3. Start a fresh chat and ask the same question without supplying the answer.
   Ask for the file and source. Correct it once and repeat the test.

> Read AGENTS.md and MEMORY.md. Set up an empty vault for me. Ask who can
> read and write it, what to leave out, and what counts as evidence. Create
> vault/access.md, vault/sources.md and vault/notes/ using FORMAT.md. Don't
> copy the examples. Ask me for one thing I want remembered, save it, and
> show me how you verified it. Keep everything local.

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
titles. Open the matching note to read the evidence. No command writes notes.

Read [why these rules exist](WHY.md) for the evidence and tradeoffs.

## Credit

Lauren Tan's [brainmaxxing](https://github.com/poteto/brainmaxxing) inspired
my own Markdown memory and the practice of reflecting on agent sessions.
I wrote this starter around what I needed after using memory across agents
and with a team. It adds explicit audiences, a source withdrawal check,
scoped corrections and a way to test recall from a clean conversation.
