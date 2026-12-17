---
name: git-commit
description: Create atomic, well-described commits and clean private branch history. Use when staging changes or writing commit and pull request descriptions.
---

# Git commit

## Workflow

1. Inspect `git status`, `git diff --stat`, and the relevant unstaged and staged diffs.
2. Split unrelated changes into logical commits. A commit should build and revert cleanly.
3. Stage hunks deliberately rather than staging every changed file indiscriminately.
4. Use an imperative subject, ideally `type(scope): summary`, and keep it under roughly 72 characters.
5. Add a body explaining why the change exists, alternatives considered, and non-obvious consequences.
6. Self-review `git diff --cached` before committing. Never stage secrets or generated junk.
7. Push only after tests pass and use the repository's existing commit convention.

## Pull request description

Include:

- What changed and why.
- How it was tested.
- Risk areas or migrations.
- Breaking changes.
- Screenshots or examples for user-visible work.

## Pitfalls

- Do not rewrite public or shared history.
- Do not combine unrelated refactors and behavior changes in one commit.
- Do not use vague subjects such as `fix stuff` or `updates`.
- Do not auto-rebase, squash, amend, force-push, or delete branches unless explicitly requested.
- Do not commit credentials, `.env` files, caches, or local configuration.

Source: adapted under the MIT license from
[awesome-muse-skills `git-commit-helper`](https://github.com/aicodedecode/awesome-muse-skills/tree/main/skills/git-commit-helper).
