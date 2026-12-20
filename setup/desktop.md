# Connect another agent

Offer this when the user mentions a second app. Name one target and the
private folder it would see. Get permission before launching anything,
editing settings or sharing data with another provider. Reuse the existing
folder. Never clone the public starter over it. If this chat can't operate
the computer, give just the relevant step below.

Open a terminal in the approved private copy. Check that the skill files
are present and inspect them before granting trust. Use the project scope.

| Agent | In that folder |
|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | Run `claude`, then `/memories` with your question. For installation use `/setup-memories`. Check that .claude/skills links resolve. If symlinks were lost, copy only the corresponding reviewed .agents/skills folder to a missing slot with permission. |
| [Codex](https://developers.openai.com/codex/skills/) | Open the folder in the app or run `codex`. Select `$memories` or `$setup-memories` from .agents/skills. |
| [OpenCode](https://opencode.ai/docs/skills/) | Run `opencode` in the private folder. Ask it to load the `memories` skill for recall or `setup-memories` for setup. If discovery fails, point it to the corresponding `.agents/skills` file. |
| [Antigravity](https://antigravity.google/docs/skills/) | Open the folder as the workspace, or start [the CLI](https://antigravity.google/docs/cli/reference/) with `agy` inside it. Ask “Use the memories skill in .agents/skills to find my last decision.” If discovery fails, point to the SKILL.md file directly. |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) | Open the private folder in Copilot CLI. Ask it to read AGENTS.md and use the [memories skill](../.agents/skills/memories/SKILL.md). |
| [Grok Build or Cursor](grok-build.md) | Choose editor or CLI. |
| Other editors | Open the same root. Ask the agent to read AGENTS.md and [memories](../.agents/skills/memories/SKILL.md). |

If already installed and authorized, configure the selected app yourself.
Check for a conflicting skill first. Don't replace one silently. Avoid
machine-wide access. If a command is missing, offer the manual route.

On another device use a reviewed private sync or transfer. Confirm the
current revision and membership first. See [storage limits](storage.md).
Ask the second app a question without the answer. Compare file, date and
source with the first. Report any stale copy. Return to [setup](../START.md).
