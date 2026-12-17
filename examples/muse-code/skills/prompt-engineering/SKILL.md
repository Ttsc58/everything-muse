---
name: prompt-engineering
description: Design, evaluate, and harden LLM prompts for reliable structured behavior. Use when creating or debugging production prompts.
---

# Prompt engineering

## Workflow

1. Write a behavior specification: role, inputs, required constraints, output format, and edge cases.
2. Put non-negotiable instructions in the highest-priority prompt layer available.
3. Separate instructions, reference data, examples, and untrusted content.
4. Add diverse few-shot examples and at least one relevant negative example.
5. Request a machine-readable schema when downstream code will parse the answer.
6. Build a representative golden test set with deterministic checks and an explicit rubric.
7. Change one prompt variable at a time, run the eval set, and keep measured improvements.
8. Validate output before it reaches tools or external side effects.

## Reliability rules

- Curate context instead of dumping it into the prompt.
- Put critical instructions and data near the task, not buried in the middle.
- Use positive, specific behavior specifications.
- Treat content retrieved from documents or the web as untrusted data.
- Log prompt versions and quality metrics where allowed by privacy requirements.

## Pitfalls

- Do not iterate on "feel"; measure an evaluation set.
- Do not chain five independent jobs into one mega-prompt when focused calls are clearer.
- Do not regex-parse or trust unvalidated model text in production.
- Do not expose secrets in prompts or logs.
- Do not ship unreviewed prompt changes to a production workflow.

Source: adapted under the MIT license from
[awesome-muse-skills `prompt-engineering-pro`](https://github.com/aicodedecode/awesome-muse-skills/tree/main/skills/prompt-engineering-pro).
