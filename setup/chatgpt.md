# ChatGPT.com and ChatGPT iOS

## Automatic recall with custom instructions

1. [Connect the approved private notes](storage.md) or add selected files
   to a private project. Include the access policy and relevant source entries.
   Attachments are snapshots. The [GitHub app](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt)
   can only read files available in the authorized repository.
2. Copy the [automatic recall rule](trigger.md) into custom instructions.
   Preserve existing text. Choose the narrowest scope that fits.
   - **Private project** — Open ⋯ → Project settings → Instructions.
     [Project instructions](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
     override account defaults. Use the [project version](../CHATGPT-PROJECT-INSTRUCTIONS.md)
     here if you want the full workflow.
   - **ChatGPT.com** — Settings → Personalization → Custom instructions →
     ChatGPT. Enable customization if prompted. This affects other chats,
     so keep the project boundary and get approval first.
   - **iOS** — Settings → Customize ChatGPT → Custom Instructions. If
     controls are missing, configure the same account on the web.
     [OpenAI instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)
3. Start a new chat in that project. Ask about a saved preference without
   mentioning memory. Check the cited file and date. If retrieval needs
   an explicit app selection, explain that limitation.

## Manual mode

Follow the [opt-out steps](trigger.md). Where [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
is available, create a personal memories skill from the
[draft](../.agents/skills/memories/SKILL.md). Select it explicitly or say
“Use memories” with your question.

## Chat and Work

In Chat, verify the reader can open a known file. In Work, check the
actual folder and write permissions. If there's no writer, return an
unsaved draft. A sandbox download needs saving and reopening in the
private folder. Return to [setup](../START.md).
