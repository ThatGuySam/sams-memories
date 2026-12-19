# Why these rules exist

The practical test of a memory is whether a fresh conversation can use it
correctly. These are design choices, not universal thresholds.

## Spend less time rereading

A long chat can preserve a bad assumption as easily as a good decision.
[Multi-turn experiments](https://arxiv.org/abs/2505.06120) document failures
to recover after early wrong turns. [Anthropic's engineering guidance](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
describes loading relevant information when needed. That's why the search
command offers five titles first and lets you choose which files to open.

## Carry forward evidence

[JetBrains' study of agent histories](https://arxiv.org/abs/2508.21433)
compared hiding old tool observations with summarizing them. In its coding
setting, a summary wasn't consistently better. We keep a pointer to the
original and the last passing check. Try dropping stale output before
writing another summary.

## Restart when the failure repeats

[Research on deciding when to restart](https://arxiv.org/abs/2610.35971)
cautions against interrupting productive runs. [Experiments with carrying
a diff into a fresh run](https://arxiv.org/abs/2608.03222) suggest that the
artifact can still help. The reset skill preserves work, asks the next agent
to verify it, and uses a repeated failure as a cue. That's a working rule
for humans and agents, not a measured optimum.

## Treat a correction as a test

In personal use, the easiest mistake is turning “just this once” into
“always.” For teams, even a correctly quoted fact can outlive permission to
use it. That's why every change gets a positive lookup and a negative one.
The withdrawal test covers old notes too. Software can catch a forbidden
source ID, but a person still has to recognize a paraphrase.

## Repair the instruction where the agent reads it

One [practitioner described a loop caused by stale paths](https://news.ycombinator.com/item?id=45491978).
Another [reported that competing versions survived together](https://news.ycombinator.com/item?id=50238432).
These are individual experiences. They suggest a useful drill. Rename a file
in a disposable copy, then start at AGENTS.md and follow the link a new agent
would use. Repair that path instead of adding a warning elsewhere.
