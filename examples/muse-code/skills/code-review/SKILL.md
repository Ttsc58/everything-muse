---
name: code-review
description: Review code changes for correctness, security, maintainability, tests, and actionable feedback. Use when reviewing a diff or pull request.
---

# Code review

## Workflow

1. Read the task or issue and the test plan before the diff.
2. Inspect changed files and identify high-risk areas.
3. Check correctness, edge cases, error paths, concurrency, data safety, authentication, authorization, and secrets.
4. Check architecture and maintainability. Prefer the smallest change that fits existing patterns.
5. Check tests for behavior changes and failure modes. Run the smallest relevant test suite.
6. Summarize blocking findings first, then suggestions and optional notes.

## Feedback format

- `blocking:` A bug, security issue, broken contract, or failing required behavior.
- `suggestion:` A concrete improvement with a reason and suggested shape.
- `question:` A genuine uncertainty that needs author context.
- `nit:` An optional style issue. Do not block the review for it.

For each blocking or suggestion comment, include the affected location, the impact, and a practical fix.
Critique the code, not the author. Praise important positive decisions explicitly.

## Pitfalls

- Do not review formatting when an automated formatter or linter should own it.
- Do not request a large redesign when a focused fix meets the requirement.
- Do not approve a large diff without enough context or test evidence.
- Do not silently ignore failing tests or unexplained behavior changes.
- Do not treat confident wording as proof; verify the diff and runtime results.

Source: adapted under the MIT license from
[awesome-muse-skills `code-review-pro`](https://github.com/aicodedecode/awesome-muse-skills/tree/main/skills/code-review-pro).
