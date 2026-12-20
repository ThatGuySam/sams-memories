---
name: reset-context
description: Recover when a session repeats a rejected answer, loses a constraint or circles through the same failed action.
---

# Restart from evidence

If the task is progressing, finish it. Don't reset on a timer. When a constraint
drops out, pause and compare the latest user request with the current artifact.
Check for a changed file or missing permission before blaming conversation length.

- When a productive chat is getting long, request a short summary focused
  on the active constraints, decisions, changed files and any blocker. Drop
  old tool output. Compare the summary with the owner's words before reuse.
- Try one focused correction with a real check. If the same mistake returns,
  stop repeating it. Rewind to the last reliable point or start a fresh chat.
  Never roll back files or repeat external actions as part of a chat reset.
- Rebuild from the user's current instructions and verified files. Don't pass
  the whole conversation or a confident summary of a wrong answer. Preserve
  one failed hypothesis only if a specific test ruled it out.
- Put this short handoff in the private task area, outside the vault. Replace
  it when stale. Remove it when finished, subject to retention rules.

```text
Goal and current constraints in the owner's words
Last verified state and where to inspect it
Actions already taken and their receipts
Prior evidence (scope and date), test settings, result and when to reconsider
Current task and open questions
Approval (granted, outstanding or unknown) and deciding authority
Current decision sources and any changes in authority
Only for a blocker, one reversible check and expected result
```

In the new chat, ask the agent to state the goal and independently check that
last state before acting. If evidence disagrees, resolve it first. If chat
reset isn't available, offer the handoff and say that no restart happened.
