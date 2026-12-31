# agent-skills

A collection of Claude Code skills and rules, organized by domain.

## Layout

```
design/
  domain-modeling/              # MVC domain modeling (Rails-flavored, generally applicable)
  philosophy-of-software-design/ # Ousterhout's APoSD principles
rails/
  rspec-test-prof/              # Fast, maintainable RSpec tests with TestProf
  rules/                        # Path-scoped Rails guidance (controllers, UUIDs, PRs, callbacks)
productivity/
  babysit/                      # Watch a remote PR/MR until review comments and CI settle
  gh-comment-attribution/       # Mark agent-written GitHub comments with a model callout
  handoff/                      # Compact a conversation into a handoff doc
  rex-adversarial-review/       # Run a second agent in a Rex split to attack your work
  rex-orchestrator/             # Run subagents in Rex tabs; a watcher reports when one needs you
  singleshot-comment-one/       # Trim one file's comments, open a PR/MR
  singleshot-refactor-one/      # Find one refactor, implement it, open a PR/MR
  singleshot-untested-one/      # Find one file that needs tests, write them, open a PR/MR
  unslop/                       # Cut AI tells from any writing
```

## Skills

- **[design/domain-modeling](design/domain-modeling/SKILL.md)** — Guides domain modeling decisions. Favors rich models, vanilla conventions, and pragmatic simplicity over architectural ceremony. Written for Rails but the principles apply to any MVC framework.
- **[design/philosophy-of-software-design](design/philosophy-of-software-design/SKILL.md)** — Applies principles from John Ousterhout's *A Philosophy of Software Design* to code development, review, and refactoring.
- **[rails/rspec-test-prof](rails/rspec-test-prof/SKILL.md)** — Patterns for writing fast, clear, and maintainable RSpec tests using TestProf recipes (`let_it_be`, `before_all`, `factory_default`).
- **[productivity/babysit](productivity/babysit/SKILL.md)** — Watches a remote pull/merge request for new review comments and CI failures, fixing legitimate issues and replying until it settles. Host- and CI-agnostic.
- **[productivity/gh-comment-attribution](productivity/gh-comment-attribution/SKILL.md)** — Puts a `[!NOTE]` callout naming the agent model at the top of every GitHub comment an agent writes on the user's behalf, so readers know who wrote it.
- **[productivity/handoff](productivity/handoff/SKILL.md)** — Compacts the current conversation into a handoff document for another agent to pick up. Originally by [Matt Pocock](https://github.com/mattpocock/skills) (MIT).
- **[productivity/rex-adversarial-review](productivity/rex-adversarial-review/SKILL.md)** — Run `rex-adversarial-review setup` in your agent to save or update available models and their harnesses in `~/.config/rex-adversarial-review/reviewers.md`. All projects and harnesses share this preference order. A review launches the first eligible different LLM in a Rex split, respects any named model or harness, and stops if none qualifies. Changing harnesses alone doesn't count.
- **[productivity/rex-orchestrator](productivity/rex-orchestrator/SKILL.md)** — Runs interactive subagents (Claude Code, Codex) in their own Rex tabs, each with a brief. A bundled watcher reads their OSC 7501 program status and reports the moment one is blocked on a prompt, finishes a turn, or exits, so the orchestrator answers and collects results without polling.
- **[productivity/singleshot-comment-one](productivity/singleshot-comment-one/SKILL.md)** — Trims, rewrites, or deletes the comments in one file, changing no code, and opens a pull/merge request. Defers to the project's comment rules and any unslop/humanize skill. Learns generic lessons from rejected requests.
- **[productivity/singleshot-refactor-one](productivity/singleshot-refactor-one/SKILL.md)** — Autonomously finds one behavior-preserving refactor, implements it, and opens a pull/merge request. Learns generic lessons from rejected requests. Originally by [Mike Whittemore](https://gitlab.com/mike-whittemore/claude/-/tree/main/skills/singleshot-refactor-one).
- **[productivity/singleshot-untested-one](productivity/singleshot-untested-one/SKILL.md)** — Finds source files with no tests, picks the one that most needs them, writes tests, and opens a pull/merge request. Learns generic lessons from rejected requests. Originally by [Mike Whittemore](https://gitlab.com/mike-whittemore/claude/-/tree/main/skills/singleshot-untested-one).
- **[productivity/unslop](productivity/unslop/SKILL.md)** — Edits writing to remove common AI patterns (puffery, filler, em dashes, chatbot phrases, vague jargon) and add a human voice. Originally by [Lauren Tan](https://github.com/poteto) in [cursor/plugins](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) and [poteto/noodle](https://github.com/poteto/noodle) (MIT).

## Rules

The `rails/rules/` directory contains path-scoped Rails guidance documents. Each rule has a `paths:` frontmatter listing the glob patterns it applies to. Reference them from your project's `CLAUDE.md`, or load them through whatever rules mechanism your setup uses.

## Installation

Skills and rules live in subfolders, so symlink each one individually into `~/.claude`. Run these from the root of your clone:

```bash
# Clone once
git clone https://github.com/jordanbyron/agent-skills.git ~/code/agent-skills
cd ~/code/agent-skills

# Symlink the skills you want into ~/.claude/skills/
mkdir -p ~/.claude/skills
ln -s "$PWD/design/domain-modeling"               ~/.claude/skills/domain-modeling
ln -s "$PWD/design/philosophy-of-software-design" ~/.claude/skills/philosophy-of-software-design
ln -s "$PWD/rails/rspec-test-prof"                ~/.claude/skills/rspec-test-prof
ln -s "$PWD/productivity/babysit"                 ~/.claude/skills/babysit
ln -s "$PWD/productivity/gh-comment-attribution"  ~/.claude/skills/gh-comment-attribution
ln -s "$PWD/productivity/handoff"                 ~/.claude/skills/handoff
ln -s "$PWD/productivity/rex-adversarial-review"  ~/.claude/skills/rex-adversarial-review
ln -s "$PWD/productivity/rex-orchestrator"        ~/.claude/skills/rex-orchestrator
ln -s "$PWD/productivity/singleshot-comment-one"  ~/.claude/skills/singleshot-comment-one
ln -s "$PWD/productivity/singleshot-refactor-one" ~/.claude/skills/singleshot-refactor-one
ln -s "$PWD/productivity/singleshot-untested-one" ~/.claude/skills/singleshot-untested-one
ln -s "$PWD/productivity/unslop"                  ~/.claude/skills/unslop

# Optionally symlink rules
mkdir -p ~/.claude/rules
ln -s "$PWD/rails/rules" ~/.claude/rules/rails
```

## License

This repository is licensed under the [MIT License](LICENSE).

The `productivity/handoff/` skill is derived from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, Copyright © 2026 Matt Pocock) — see [`productivity/handoff/LICENSE`](productivity/handoff/LICENSE).

The `productivity/unslop/` skill is derived from Lauren Tan's unslop skill in [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) and [poteto/noodle](https://github.com/poteto/noodle) (MIT, Copyright © 2026 Lauren Tan) — see [`productivity/unslop/LICENSE`](productivity/unslop/LICENSE).

The `productivity/singleshot-refactor-one/` and `productivity/singleshot-untested-one/` skills are from Mike Whittemore's [mike-whittemore/claude](https://gitlab.com/mike-whittemore/claude) (commit `c900583`). `singleshot-refactor-one/LESSONS.md` has two extra entries added here.

## Workflow checks

[Design evals](evals/README.md) exercise implementation, independent review, delegation and mechanical edits.
