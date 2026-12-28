---
name: rex-adversarial-review
description: Run an adversarial review of your current work by launching another agent harness or model in a Rex split in the same tab. Use when the user, inside a Rex terminal, asks for an adversarial review, a second opinion, or a red-team pass, or names a harness or model to review your work ("adversarial review with codex", "have opus tear this apart"). If the user does not name a harness or model, ask before launching.
---

# Rex adversarial review

For changes to responsibilities or interfaces, put these requirements in the brief:

- Read and apply philosophy-of-software-design. For Rails behavior read both
  philosophy-of-software-design and domain-modeling plus relevant domain docs.
- Assess design independently of correctness. Trace a likely changed rule,
  identify its owner and flag leakage or unnecessary coordination. Cite the
  location, consequence and simpler alternative. Design issues need no runtime
  failure. If clean, explain the boundaries examined. Skip mechanical edits.

Verify and resolve material design findings alongside bugs. Have the reviewer
check confirmed fixes once and report the two assessments separately.

1. **Check Rex.** This needs `$REX_BLOCK`. If it is unset, say so and stop. An empty `-b` targets whatever pane is focused, not yours.
2. **Reviewer.** Use the harness and model the user named. If they named only a model and more than one installed harness could run it, ask which harness. If they named neither, ask. Don't pick for them.
3. **Brief.** Write the brief, findings, and pushback files inside the current repo or worktree under a gitignored directory (such as `tmp/`), not in an external scratch directory outside the repo. That keeps everything inside the reviewer's working tree and avoids `--add-dir` trust prompts. Say what is under review and give the goal in a sentence or two. By default, review the current branch against its base (the repo's default branch, or the parent branch in a stack), plus uncommitted changes and untracked files. Tell the reviewer to assume there are bugs and to report each correctness issue with `file:line` and a concrete failing scenario. Include the design pass above for applicable changes. It should skip style and not edit files. Leave out your own guesses about where the problems are so it doesn't anchor on them.
4. **Reply channel.** In the brief, write your pane's resolved ID (the value of `$REX_BLOCK`, not the variable, which means the reviewer's own pane inside its shell). Tell the reviewer to write its findings to a file in the same gitignored directory inside the worktree, then send you a single line naming the path: `rex send -b <your pane> -- "Review done: <path>"`, then `rex send-key -b <your pane> enter`. Content always travels through files. Inline text that starts with `-` fails to parse, and newlines submit early in an agent's input.
5. **Launch.** Split your own pane with `rex split -b "$REX_BLOCK" --focus=false -c <repo root>` and start the reviewer interactively, passing "read <brief> and follow it" as its first prompt, so the user can watch and step in. Because the brief lives inside the worktree, do not pass `--add-dir` (which triggers a directory trust prompt). Capture the pane once it starts. If it is stuck on a trust or permission prompt, tell the user, because only they should answer it. Then end your turn so the reviewer's message arrives as your next input.
6. **Verify.** Check each finding against the code and sort it into confirmed, rejected (with a specific reason), or unclear. Hold off on edits until the pushback round is over, so line numbers don't shift under the reviewer.
7. **Push back once.** If you rejected anything, write the rejections to a file. Capture the reviewer pane to confirm its agent is idle at its input and not at a shell prompt. Then send it the path the same way, asking it to withdraw or defend each item and reply to your pane. End your turn again. Skip this step if nothing was rejected. After its reply, stop. Anything still disputed goes to the user.
8. **Fix and report.** Fix the confirmed findings, unless the user asked only for a review. In that case, list them instead. Report what was confirmed and fixed, what was rejected and why, and any open questions. Leave the reviewer pane open.
