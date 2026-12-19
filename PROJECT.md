# Sam's Memories

The public starter contains fictional examples, instructions and a local checker.
Each owner decides what to keep in a separate private vault. No application
server, background sync, hosted storage, deployment or app profiles.

## Checks

- Run one test with `python3 -B -m unittest test_memory.VaultTests.test_correction`.
- Check changed files with `git diff --check` and `git diff --cached --check`.
- Run `bash scripts/verify.sh` for the whole template. Tests use disposable copies.
- Check real local notes with `python3 memory.py check`. Findings can contain private identifiers.
- For template changes run a staged secret scan and inspect paths before pushing.
  Never stage a live vault, source extracts or handoff. Push does not deploy.

## Maintenance

The starter was initialized from project-starter v2.2.0. This distribution
keeps the runtime independent of the author's private build tools.
Review the fictional walkthrough after changes. Keep all agent entry points
pointing at the same policy. Record release checks in [progress](PROGRESS.md).
