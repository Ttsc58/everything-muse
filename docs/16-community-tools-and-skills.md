# Muse Skills, Plugins and GitHub Tools: Community Directory and Safety Checklist

Independent projects found on GitHub and the web, read in December 2026. **None is an official Meta product** unless the section says so. Stars and push dates are from GitHub's API or the cited list at the time of reading, and they change. Read a project's code before you give it credentials.

## Official GitHub (`meta-models` org)

| Repo | What it is |
|---|---|
| [meta-model-cookbook](https://github.com/meta-models/meta-model-cookbook) | Recipes for the Model API: agent workflows, multi-agent patterns, cost comparisons. Colab notebooks and Python. MIT |
| [meta-oss-cookbook](https://github.com/meta-models/meta-oss-cookbook) | Recipes for Meta's open-weight models. Apache-2.0 |
| [muse-code-sdk](https://github.com/meta-models/muse-code-sdk) | SDK and docs to drive Muse Code programmatically. MIT. Docs: meta-models.github.io/muse-code-sdk |
| [meta-sam](https://github.com/meta-models/meta-sam) | Client libraries for SAM 3.1 streaming segmentation (TypeScript, Python parser) |
| [legal-agent-workshop](https://github.com/meta-models/legal-agent-workshop) | Build a legal agent with Muse Code and Muse Spark. MIT |

## Skills for Muse (personal agent)

A skill is a `SKILL.md` playbook (YAML frontmatter with `name` and `description`, then instructions), sometimes with a small script. Muse also saves a skill when it builds a custom connector. There is no documented one-click skill store for consumer Muse yet, according to one community catalog, so installing means giving Muse a repo link or pasting the file. Check each skill's tool scripts before approving anything.

| Project | What it has | Notes |
|---|---|---|
| [TScadden/muse-skills](https://github.com/TScadden/muse-skills) | ~35 sanitized skills: openFDA drug info, NASA EONET events, storage cleanup, file delivery, verifying delegated work, subagent teams, GSAP and motion design, Blender, video assembly. `SETUP.md` and `catalog.json` let you say "set these up for me" | Hand Muse the link; it walks you through install and offers daily auto-update. Auto-update means you trust the repo owner's future commits, so pin or decline it |
| [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills) | Large catalog (the README says hundreds of original skills plus curated imports) in categories such as business-marketing, document-processing, everyday-assistant, media, career | Describes itself as safety-reviewed. Spot check before use. Skip referral codes in its README |
| [AdityaRaj2434/awesome-muse-ai-skills](https://github.com/AdityaRaj2434/awesome-muse-ai-skills) | Curated skills for video, voice, 3D and engineering, with install commands | Not opened in detail |
| [Anil-matcha/awesome-muse-connectors](https://github.com/Anil-matcha/awesome-muse-connectors) | Connector catalog, permission staging, workflow templates | Already in [09](09-community-and-resources.md) |
| [jonathancruzate/muse-connectors](https://github.com/jonathancruzate/muse-connectors) | Production custom connectors | Already in [09](09-community-and-resources.md) |

### Included skill examples

The repository includes a small, adapted set of MIT-licensed examples in
[`examples/muse-code/skills/`](../examples/muse-code/skills/), covering code review,
atomic git commits, dated source research, PDF workflows, and prompt engineering.
They are general workflow playbooks, not executable plugins.

- [code-review](../examples/muse-code/skills/code-review/SKILL.md) — review diffs and PRs with blocking, suggestion, question, and nit labels
- [git-commit](../examples/muse-code/skills/git-commit/SKILL.md) — stage and describe logical commits
- [personal-research](../examples/muse-code/skills/personal-research/SKILL.md) — compare options and verify consequential claims
- [pdf-workflow](../examples/muse-code/skills/pdf-workflow/SKILL.md) — generate, extract, manipulate, and fill PDFs
- [prompt-engineering](../examples/muse-code/skills/prompt-engineering/SKILL.md) — evaluate and harden production prompts

The examples are adapted from the
[awesome-muse-skills catalog](https://github.com/aicodedecode/awesome-muse-skills),
which is MIT-licensed and provides individual source links in each skill.
Review upstream files before use and pin them to a commit if they become external dependencies.

## Connectors and MCP servers (examples)

| Project | What it does |
|---|---|
| [harris-ryder/dowser](https://github.com/harris-ryder/dowser) | Read-only MCP connector that looks for hidden money in your finances |
| [gops22/muse-linkedin-connector](https://github.com/gops22/muse-linkedin-connector) | Custom connector for LinkedIn |
| [1clawAI/muse-connector](https://github.com/1clawAI/muse-connector) | 1Claw approvals, portfolio and agent activity as a custom connector |
| [Nsilswal/Porter](https://github.com/Nsilswal/Porter) | Unified service-booking MCP connector |
| [marvo-bd/muse-commerce-mcp](https://github.com/marvo-bd/muse-commerce-mcp) | MCP bridge to retail inventory and checkout |

Hosted MCP servers people connect to Muse as custom connectors (third-party guide, with the vendor's own interest in the first entry): Parallel (web search and fetch), Zapier, Notion, Todoist, GitHub, Home Assistant. See [14](14-integrations.md).

Early, low-star projects. Treat as examples to read, not as vetted software.

## Muse Code: plugins, skills and bridges

Muse Code has an **experimental plugin system** (`.muse-plugin/plugin.json`, a marketplace catalog, `muse plugins marketplace add`, `muse plugins approve <id>`). Curated list: [metacpp/awesome-muse-code](https://github.com/metacpp/awesome-muse-code) (also [Mohith-Kumar28/awesome-muse-code](https://github.com/Mohith-Kumar28/awesome-muse-code)).

| Need | Project | Summary |
|---|---|---|
| Productivity bundle | [hypery11/oh-my-musecode](https://github.com/hypery11/oh-my-musecode) | 35 skills, 3 slash commands, 8 hooks, themes, settings profiles. Records every file it writes so `omm uninstall` reverts it. Installs a binary via a curl script, so inspect it first |
| Memory | muse-code-memory, muse-supermemory, HydraDB for Muse Code | Cross-session memory via hooks and MCP |
| Context after compaction | muse-context-persistence | Re-injects `AGENTS.md` after compaction |
| Guardrails | Cleanroom, Sparkguard, muse-maestro, Agentic Control Plane | Block risky tool calls, track secrets, enforce "Rule of Two", audit. Hook-based and experimental, some fail open |
| Planning | muse-flow, LitMuse, taskrock | Phased skills with review gates, GitHub-driven task planning |
| Security testing | Bypass | Scoped security testing with evidence. Only on systems you own or are authorized to test |
| Multi-agent | Mjolnir, Locust, claude-muse-mentor, muse-lanes | Run Muse Code beside Claude Code, Codex and others |
| Use Muse Code from other agents | [danny-hines/muse-code-bridge](https://github.com/danny-hines/muse-code-bridge), [stts0919/Muse-Code-Bridge-plugin](https://github.com/stts0919/Muse-Code-Bridge-plugin), muse-mcp | MCP bridges that call `muse exec` or `muse serve` |
| Desktop and editor UI | [HarjjotSinghh/helicon](https://github.com/HarjjotSinghh/helicon) | Desktop app and VS Code extension for Muse Code. Unofficial |

The listed projects claim tests and versions in their READMEs. I did not run any of them.

## Third-party clients for the consumer app (read the risk first)

| Project | What it does | Risk |
|---|---|---|
| [nikships/muse-cli](https://github.com/nikships/muse-cli) | Terminal client: chat, side chats, goals, ideas, sessions, JSON output | Reads your **browser login cookies** and talks to Muse's app gateway directly. Unofficial protocol |
| [andrew-babo/muse4ai](https://github.com/andrew-babo/muse4ai) | Desktop app that turns Muse accounts into named "AI employees", controllable over MCP/REST/CLI | Sign-in window and automation of your accounts. Says "not for commercial use" and that following Muse's terms is on you |
| [duclm1x1/Muse-Chat-MCP](https://github.com/duclm1x1/Muse-Chat-MCP) | MCP server and OpenAI-style adapter that drives a logged-in Chrome | Browser automation of the consumer app |
| [siri2moon/moonreel](https://github.com/siri2moon/moonreel) | Short-video generator that automates muse.ai (no Muse video API exists) | Same |
| Telegram, Discord, WeChat bridges | Chat with Muse from other apps | Messages route through third-party code |
| [useapi/muse-api](https://github.com/useapi/muse-api) | Hosted third-party REST API and MCP server for Muse images and video on your own subscription | Paid third-party service. Not Meta's API |

These work by scraping cookies, driving a browser, or using an undocumented gateway. That may break without notice, may violate Muse's terms, and puts account access in third-party code. If you use one: separate account where possible, no sensitive connectors, read the source, and prefer the official Model API for programmatic work.

## Excluded on purpose

- Repos that say they archive Muse's **internal runtime**, skills, system prompts or "Hatch" environment files (for example a repo that claims a snapshot of 68 internal skills, and a repo of leaked system prompts). I didn't open or use them: provenance is unclear, and they may be leaked material. Meta's own safety post describes the architecture publicly.
- Referral and invite codes.

## Vetting checklist for any skill, plugin or connector

- [ ] Open the `SKILL.md` and every script. No hidden network calls, no `curl | sh` you haven't read
- [ ] Allowed hosts are listed and minimal
- [ ] Writes (send, post, buy, delete) are gated in code, not only in text
- [ ] Keys go through Muse's secure credential flow, never into the repo or chat
- [ ] Scoped, revocable credentials. Read-only first
- [ ] Pin to a commit. Disable auto-update unless you trust the author
- [ ] Last commit, license and open issues look healthy
- [ ] Test on a throwaway account with fake data
- [ ] Review the activity log after the first run
