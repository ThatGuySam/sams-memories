# Desktop, CLI and Codex iOS

## Automatic recall by default

Open the [approved private folder](storage.md). Its [AGENTS.md](../AGENTS.md)
already includes automatic recall. Inspect existing rules and confirm the
agent actually loads them. If needed, add the [recall rule](trigger.md)
to private workspace instructions with approval. Never put private paths in
a public repo. For another workspace, grant access to the same private
copy separately and scope the rule to that workspace.

| App | Start in the private copy |
|---|---|
| [Codex CLI and Codex Mac](https://developers.openai.com/codex/skills/) | Run `codex` or open the folder in the app. Check the active project instructions. |
| [Claude Code CLI](https://code.claude.com/docs/en/skills) | Run `claude`. Check that CLAUDE.md imports AGENTS.md and the .claude/skills links resolve. |
| [OpenCode](https://opencode.ai/docs/rules/) | Run `opencode` at the root. Check AGENTS.md discovery. |
| [Antigravity CLI](https://antigravity.google/docs/skills/) | Start `agy` in the folder. Check the workspace rules. |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) | Open the folder in Copilot CLI and check AGENTS.md. |
| [Grok Build or Cursor](grok-build.md) | Choose editor or CLI. |

## Codex iOS

Configure the desktop project first. With approval, connect the same
account through [ChatGPT Remote](https://openai.com/index/work-with-codex-from-anywhere/).
Open the connected project on your phone. Check which host reads the files.
If unavailable, use [ChatGPT iOS](chatgpt.md) with a selected snapshot.

## Manual mode

Follow the [opt-out steps](trigger.md) in the active private workspace.
If editing shared AGENTS.md would affect others, use a private override
or separate copy. Choose `$memories` in Codex or `/memories` in Claude
Code when listed. Else select [memories](../.agents/skills/memories/SKILL.md)
by name or say “Use memories”.

Verify in a fresh session. Compare the note, date and source across agents.
Return to [setup](../START.md).
