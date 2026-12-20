# Park a document

Ask an agent with write access to your private copy.

> Use $sams-park to file this research under docs/research. Find an existing
> study first. Index it by the question it answers, flag any open question
> and leave my standing preferences alone.

The starter includes [Sam's Park](.agents/skills/sams-park/SKILL.md). Its
[public home](https://github.com/ThatGuySam/skills/tree/main/skills/sams-park)
is Sam's Skills. For another project, install it separately with
`npx skills add ThatGuySam/skills --skill sams-park`. In the bundle use
`/sams:park`. You only need one copy.

## Three places for three questions

| Question | Private location | Fictional example |
| --- | --- | --- |
| What do we do now? | `vault/notes/` | [Current pickup rule](example/notes/seeds.md) |
| Why did we consider changing it? | `docs/research/` | [Study directory](example-docs/research/README.md) |
| Where should I resume? | `docs/handoffs/` or the active plan | [Next check](example-docs/handoffs/pickup.md) |

The two private folders are siblings. Both are ignored by Git. A study may
be useful for years without becoming an instruction. The memory command
reads the vault only. Open the research directory when you need the evidence.
The public examples use `example/` and `example-docs/` so they stay separate
from yours.

## File once, update in place

1. Check the audience in `vault/access.md`. Store only material approved for
   that audience. If access differs, keep the original separate and omit
   restricted links and identifying titles.
2. File a study as `docs/research/topic-YYYY-MM-DD.md`. Include the question,
   date, evidence, limits and what would change the conclusion. Add one link
   under that question in `docs/research/README.md`. Keep dated observations
   intact. Link follow-ups to earlier studies.
3. Use one handoff per topic. Split bugs by affected item and symptom. Link to the study.
   Include a next check only when a specific uncertainty blocks the work.
   Say what it resolves. Omit it for settled work and completed exceptions.
   When replacing a handoff, carry forward links to applicable decisions.
   If no durable record exists, preserve the decision, reason, authority,
   scope and source when known. Keep open issues separate. Never invent a link.
   Keep names or roles attached to actions. Say who delegated what to
   whom and who made the choice. Cut headings before cutting attribution.
   Update it in place. Separate prior evidence from the current task.
   For a failed test, keep the target, revision, exact settings, observed
   result and when to retry. Distinguish a proposed fix from a verified one.
   For a deferred idea, keep the reason and what would reopen it.
   Preserve who reported a guess. Never promote a report into a verified
   result or an observed value into an agreement.
   Keep feedback in the speaker’s terms. “Looks good” records an opinion.
   Record approval only for the action an authorized person explicitly
   approved. Preserve who decides, what remains open and what is unknown.
4. Only after an authorized decision, use [Remember](.agents/skills/remember/SKILL.md)
   to update the short answer. Record the decision source in `vault/sources.md`.
   Link the evidence without copying the report. Keep implementation and
   tests in their own project.
5. Reopen the files and follow the links in both directions. Run
   `python3 memory.py check` for the vault. That check cannot validate a
   study or its links. On withdrawal, check aliases, the index, studies, summaries
   and handoffs as well as the notes.

For a shared private copy, review the remote, readers and history first.
Include `docs/` in sync only if every reader is authorized. Review the
individual paths before removing the `/docs/` ignore rule in that copy.
