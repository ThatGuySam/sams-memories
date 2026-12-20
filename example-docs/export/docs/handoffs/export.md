# Invoice export returns only 1000 of 1247
As of 2026-12-19, the bug is open. `export.py` has not been changed.
For: Codex, resuming with no chat history. All data is fictional.

## Read next
- [export.py](../../export.py): the only file to change.
- [api.py](../../api.py): simulated paginated API. Do not change.
- [check.py](../../check.py): the success check. Do not change.
- [run.txt](../../run.txt): output of the completed check.

## Evidence
- Tested (run.txt): 5s timeout, 1000/1247, FAIL.
- Tested (run.txt): 60s timeout, 1000/1247, FAIL.
- Ruled out: a longer timeout does not help.
- Observed in code, fix not yet tested: `export` calls `list_invoices`
  once and returns `page["ids"]`, ignoring `page["next_cursor"]`.
  The API returns at most 1000 IDs per page.

## Next
In `export.py`, keep calling `list_invoices(timeout=timeout, cursor=...)`
with the returned `next_cursor` until it is `None`, collecting every page's
`ids`. Pass the cursor back unchanged; treat it as opaque (do not decode it
or build offsets).

Then run `python3 check.py`. Success is 1247/1247 and PASS for both the 5s
and 60s timeouts, with exit code 0.

## Constraints
Work only in this folder. No network, browser, Git operations, other agents
or commits.
