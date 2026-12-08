# AGENTS.md

Project rules for coding agents (read by Muse Code, and by other tools that follow AGENTS.md).
Seed a fresh one with `muse init`. Replace the bracketed parts.

## Project

[One sentence: what this repo is and who uses it.]

## Commands

- Install: `[npm ci]`
- Test: `[npm test]` (run before declaring a task done)
- Lint: `[npm run lint]`
- Build: `[npm run build]`

## Conventions

- [Language/version, formatting, naming.]
- Keep changes scoped to the request. No drive-by refactors.
- Add or update tests with every behavior change.

## Boundaries

- Never edit: `[generated/]`, `[vendor/]`, lockfiles unless asked.
- Never commit secrets. Read keys from environment variables.
- Ask before: deleting files, changing CI, changing dependencies, anything touching production.

## Definition of done

Tests pass, lint passes, and the summary states what changed and what was not verified.
