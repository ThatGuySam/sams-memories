---
name: review-memory
description: Audit stale facts, reduce duplicate guidance and remove claims that depend on withdrawn evidence.
---

# Review a bounded slice

Start with one scope after a correction, a change in ownership or a missed
lookup. For a recurring review, agree on a cadence and audience first.
This skill schedules nothing.

1. Run `python3 memory.py check` and inspect the relevant files directly.
   Look for two different topics that answer the same question, stale
   instructions, expired commitments and unsupported inferences. The
   checker cannot infer undeclared synonyms. Group related notes by the
   question they answer, including renamed projects and alternate terms.
   Compare scope, dates and authority. For failures match item, version,
   symptom and measurement before merging. Record confirmed
   synonyms as aliases on one current note. Keep distinct decisions separate.
   Review repeated misses together before proposing a rule per distinct cause.
   After a move or rename,
   follow the old path from the agent entry point. Fix stale pointers at
   their source. If a fact changes every run, keep the lookup procedure
   instead of yesterday’s result.
2. Verify due claims against the original. Refresh dates only with evidence.
   Retire expired instructions, mark unsettled claims disputed, and leave
   useful stable facts alone. Age alone proves nothing. Keep one authoritative
   answer and link to it instead of copying it into more places.
3. **Withdrawal drill** — Change the source to `withheld`, replace its
   locator with an opaque marker, then check again. Search the ID, wording
   and paraphrases across *all* notes, including retired ones, summaries, research indexes, studies,
   handoffs and authorized downstream copies. Remove unsupported content.
   Rebuild surviving claims solely from independent reviewed evidence.
   Simply removing the citation or retiring the note is insufficient.
4. Recheck until no invalid references remain. Test one known answer, one
   obsolete answer and one unknown. Report remaining gaps, including copies
   or Git history you cannot access. Follow [SECURITY.md](../../../SECURITY.md)
   before sharing. Never claim erasure based on a passing check.
5. Apply [boy-scout](../boy-scout/SKILL.md) to the affected area. Propose
   policy changes for human review. Don't turn a pattern into a rule silently.
