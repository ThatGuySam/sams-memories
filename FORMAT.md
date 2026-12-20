# A small private vault

Keep three things in `vault/`. File paths are relative to the template root.

**access.md** names the owner, allowed readers and writers, purpose, excluded
material, which records settle disputes and when to review access. Avoid
personal identifiers when roles suffice. The file documents a decision.
Enforce it separately with folder or repository permissions.

**sources.md** contains one line per source. Use a unique lowercase ID,
review status and a short locator separated by vertical bars. No extra bars.
Use a heading starting with # if desired. Keep raw material outside the vault.

```text
minutes-07 | reviewed | Garden club, July minutes, vote 3
idea-08 | pending | August agenda, item 2
old-01 | withheld | withdrawn by owner
```

**notes/** holds one Markdown file per subject. Use lowercase letters, digits
and single hyphens for names, topics, scopes and IDs. Leave a blank line
between the header fields and the answer. Use plain text in this exact shape.

```md
# Saturday vegetable box
Scope: home
Topic: pickup
Kind: stated
Status: current
Checked: 2026-01-04
Review: none
Evidence: owner-02

Pick up the vegetable box on Saturday mornings.
```

- Give each scope and topic pair one current answer. Other statuses are
  `retired` and `disputed`. Keep unrelated audiences in separate vaults.
- When two names mean the same thing, optionally add a line such as
  `Aliases: collection box-pickup` in the header. Use space-separated topic
  keys. Exact recall accepts each one. A current name or alias belongs to
  only one note per scope. Check meaning manually before declaring aliases.
  Disputed names block overlapping current notes until resolved. Retired
  names may be reused after checking the replacement and its evidence.
  Older readers require seven fields, so update them before adding aliases.
- Choose `stated` for a direct statement, `verified` for a checked artifact,
  or `inferred` for a revisable interpretation. Name the observation supporting
  an inference and what would disprove it. Never act on a guess as permission.
- Checked is the last real verification date. Review is a date for volatile
  claims or `none` for stable ones. Use YYYY-MM-DD. Due notes drop out of recall.
- Evidence is one or more space-separated IDs from reviewed sources. A meeting
  discussing a plan proves discussion. Look for a decision before recording one.
- `python3 memory.py index` builds a current list on demand. It writes nothing.
  Search by hand if Python is unavailable. The checker sees structure and
  declared IDs only. Humans still verify meaning, permissions and redactions.
