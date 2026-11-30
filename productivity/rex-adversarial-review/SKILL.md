---
name: rex-adversarial-review
description: Run an adversarial review of your current work by launching another agent harness or model in a Rex split in the same tab. Use when the user asks for an adversarial review, a second opinion, or a red-team pass, or names a harness to review your work ("adversarial review with codex", "have opus tear this apart"). If the user does not name the harness or model, ask before launching.
---

# Rex adversarial review

1. **Reviewer.** Use the harness and model the user named. If they named neither, ask which one. Don't pick for them.
2. **Launch.** Split your own pane (`rex split -b "$REX_BLOCK" --focus=false`) and start the reviewer interactively, so the user can watch and step in.
3. **Brief.** Tell it what is under review (default: the current branch against main, plus uncommitted changes) and the goal in a sentence or two. Tell it to assume there are bugs, report each one with `file:line` and a concrete failing scenario, skip style, and not edit files. Leave out your own guesses about where the problems are so it doesn't anchor on them.
4. **Reply channel.** Give it your pane ID (`$REX_BLOCK`) and tell it to send its findings back to you when it is done, with `rex send -b <your pane>` followed by `rex send-key -b <your pane> enter`. For long reports, have it write the findings to a file and send you the path. Then end your turn so the message arrives as your next input. If it stops on a permission prompt, tell the user rather than answering it yourself.
5. **Verify.** Check each finding against the code. Fix the confirmed ones and reject the others with a specific reason. Send the rejections to its pane once the same way, so it can withdraw or defend them and reply to your pane. Anything still disputed goes to the user.
6. **Report.** Confirmed and fixed, rejected and why, open questions. Leave the reviewer pane open.
