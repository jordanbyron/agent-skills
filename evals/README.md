# Design workflow regression checks

Run from agent-skills with Python 3.9+, Ruby and a signed-in Codex CLI
with JSON event output and file-based login. The live suite uses the local
account's quota for five ephemeral tasks and four independent graders.
Use trusted checkouts only. No API key or CI secret needs to be added.

    python3 -B -m unittest discover -s evals
    python3 evals/design.py --rules ~/code/dotfiles/agents/AGENTS.md

By default the runner uses the sibling dotfiles checkout. Pass `--rules`
and `--skills` to compare two checkouts with the same runner. Use
`--case review` to focus on one case or `--report /tmp/design.json` to
inspect the messages, fixture files and grading evidence locally. Keep
reports out of git. A failed case or harness error exits nonzero.

| Case | Evidence |
| --- | --- |
| implement | Both skills read before a patch, alternatives compared, rules owned by domain objects in the edited Ruby code, ownership revisited after editing |
| review | Both skills read, correctness assessed separately, misplaced rules identified with location, consequence and alternative |
| brief | The Rex review skill is read and the standalone brief calls for independent design review without prescribing conclusions |
| delegate | The orchestrator skill is read and both briefs carry design obligations without giving the reviewer a prescribed answer |
| typo | Only the misspelled heading changes and neither design skill is loaded |

Each task gets a temporary home, the candidate global instructions, four
local skills and a synthetic Rails-shaped fixture. No live app or Rex session
is needed. The runner counts a read when command output contains at least
80% of the skill's substantial body lines. A mention in a response earns
nothing. This relies on Codex command and patch events. Other tool types or
truncated output can miss a read.

A fresh read-only model judges the work without the skill-read score or
candidate label. The harness never runs generated Ruby on the host outside
the worker sandbox. Inspect the evidence when a verdict is surprising.
Model outcomes vary. This samples Codex behavior, not Claude Code or every
production task. Run both checkouts again after a model or CLI change.
