# Muse Code: Meta's Terminal Coding Agent (Install, Commands, Skills, Hooks, MCP, CI)

Meta's coding agent for the terminal and CI, built for Muse Spark. Docs: [dev.meta.ai/docs/muse-code](https://dev.meta.ai/docs/muse-code). Runs on macOS, Linux and Windows.

## Install and first run

```powershell
irm https://dev.meta.ai/install.ps1 | iex      # Windows
```
```bash
curl -fsSL https://dev.meta.ai/install.sh | bash   # macOS / Linux
muse --version
cd /path/to/project
muse        # trust the workspace, then browser sign-in or paste an API key
```

- `/login` reopens sign-in. For CI set `META_API_KEY`.
- Default model: `muse-spark-1.2`. Change with `--model` or `/models`.
- Windows: commands run in PowerShell; the sandbox may show a UAC prompt on first init; voice input and session messaging are unavailable.

## Daily commands

| Command | Purpose |
|---|---|
| `/plan` | Built-in skill. Grounded plan, then stops for your approval |
| `/grill` | Stress-test a plan before building |
| `/goal <objective>` | Keep working until done. Also `/goal pause\|resume\|clear\|edit` |
| `/loop 10m /run-tests` | Recurring prompt as a cron job (5-field cron allowed). Jobs expire after 7 days |
| `/side` or `/btw` | Side conversation, doesn't touch the main thread |
| `/fork`, `/resume`, `/rewind`, `/new`, `/clear`, `/name` | Session management |
| `/compact`, `/recap` | Reclaim context; summarize recent activity |
| `/export` | Transcript or trajectory (JSON). `--redacted` scrubs secret-like strings |
| `/tasks`, `/subagents`, `/stop`, `/workflows` | Background work and multi-agent control |
| `/effort`, `/models`, `/settings`, `/mcp`, `/help`, `/keymap` | Configuration |
| `/taste`, `/threejs`, `/migrate` | Frontend quality gate, Three.js references, import Claude Code/Codex memory and MCP servers |

Steer mid-turn: **Enter** injects text, **Alt+Enter** queues for next turn, **Esc** interrupts (and pauses an active goal), **Esc twice** rewinds. Paste or drop images; refer to them as `[Image #2]`.

## Permissions and sandbox

Two independent layers: **approval** and an **OS sandbox** (Seatbelt on macOS, bubblewrap on Linux, a Windows sandbox on Windows).

| Profile | Meaning |
|---|---|
| **Auto-review** (default) | Like Ask me, with an automated judge clearing eligible requests. Falls back to asking you |
| **Ask me** | You decide every eligible approval |
| **Read-only** | Read workspace, no writes or side-effecting commands |
| **Unrestricted** | No approval, no sandbox, workspace trusted. Same as `--yolo`. Only in an isolated container |

Approval modes: `on-request` (default), `untrusted` (stricter), `never`. Network: `--sandbox-network proxy-only` (default, per-destination approval), `restricted`, `unrestricted`.

Compound shell commands are reviewed stage by stage. If one stage is held and you reject it, nothing runs. Trust options: **Allow once**, **Always allow in this workspace** (prefix rule), **Reject**. Deny beats allow. You can't save `python`, `bash` or `node` as a broad allow. `.git`, `.muse` and `.agents` stay read-only inside the workspace.

## Project context

```powershell
muse init            # writes AGENTS.md in the current directory
muse init --dry-run
```
Loading order per directory: `AGENTS.md`, `CLAUDE.md`, `.agents/AGENTS.md`, `.claude/CLAUDE.md`. Project beats user; deeper beats shallower. Project rules load only after you trust the workspace. See [examples/muse-code/AGENTS.md](../examples/muse-code/AGENTS.md).

User settings: `~/.config/muse/settings.json` (model, TUI, `permissions.default_profile`, hooks, `runtime_capabilities`, telemetry, `session_retention_days`).

Privacy switches (all default on): `tools.web_search.mode` (`client`/`hosted`/`off`), `tools.web_fetch.enabled`, `telemetry.enabled`, `tui.feedback_enabled`, `contributor_mode_enabled`. Ready-made file: [examples/muse-code/settings.privacy.json](../examples/muse-code/settings.privacy.json). `MUSE_ENABLE_WEB_TOOLS=0` disables search and fetch for one run.

## Memory

Markdown the agent recalls: personal project memory (default, outside the repo), project memory in `<repo>/.agents/memory/` (shared), and personal memory across projects. Keep a `MEMORY.md` index plus one file per topic (up to 48 files indexed). Record facts the model would get wrong, such as deploy steps or why a workaround exists.

## Skills

Sources: built-in, user (`~/.config/muse/skills`, `~/.agents/skills`; also reads `~/.claude/skills` and Codex skills), project (`<repo>/.agents/skills/<id>/SKILL.md`, also `.claude/skills`, `.codex/skills`), and plugins.

```
muse skills list | inspect <id> | enable <id> --scope project
muse skills install ./my-skill --scope user
muse skills validate ./my-skill
muse skills import --from claude    # or codex
```
Example: [examples/muse-code/skills/release-notes/SKILL.md](../examples/muse-code/skills/release-notes/SKILL.md). `UNVERIFIED`: the exact SKILL.md frontmatter fields. Run `muse skills validate` before installing.

## Hooks

Project hooks in `<project-root>/.muse/hooks.json` (run only after you trust the folder), user hooks in settings, managed hooks via `managed_hooks_path`. Events: `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `PreLLMCall`, `PostLLMCall`, `PreCompact`, `PostCompact`, `SubagentStart`, `SubagentStop`, `Notification`, `Stop`, `StopFailure`, `SessionEnd`. `Notification` fires when the agent needs approval, so it is a natural place to alert you. `UNVERIFIED`: the `hooks.json` field schema. See [Extending](https://dev.meta.ai/docs/muse-code/extending). A malformed file is skipped with a warning, and there is no per-hook trust command.

## MCP

Declare servers in the `mcp_servers` block of settings:

```json
{ "mcp_servers": { "my-tools": { "transport": "stdio", "command": "my-mcp-server", "args": [] } } }
```
A third-party guide writes the block as `mcpServers` with `"schema_version": 1`, while Meta's Extending page uses `mcp_servers`. Follow Meta's page and run `/mcp` to confirm the server loaded. Meta also notes MCP tools run outside the sandbox, so connect only servers you trust (reported by the same third-party guide, `UNVERIFIED` on Meta's page).

`transport`: `stdio` (command, args, env) or `streamable_http` (url, headers). `mode` defaults to `required` (startup failure aborts the run); set `optional` to skip with a warning. `${VAR}` interpolation works. OAuth 2.1 for remote servers: `muse mcp login <server>` / `logout`.

## Subagents and observers

A lead spawns bounded child agents. Default capacity 8 concurrent (set `agents.execution_capacity` 1–64). Request worktree isolation per child when children write in parallel. Four background observers are on by default: memory recall, skill recall, goal tracking, verification.

## Headless and CI

```bash
muse exec "Update the changelog and run the tests."
muse exec --prompt-file ./task.txt
muse exec --json "..."            # JSONL events
muse exec --session-id <uuid> "Continue."
muse export --session <uuid> --out run.json
```
Exit codes: 0 turn completed, 1 failed or cancelled (including `--max-model-steps`), 2 usage error, 130/143 signal. **Exit 0 does not mean the work is right**, so gate on your own tests. Use `--disable-approval` (keeps sandbox) for unattended runs and always set `--max-model-steps`. `--yolo` only in a disposable container. Workflow: [examples/muse-code/muse-ci.yml](../examples/muse-code/muse-ci.yml).

## Embed it

`muse serve` runs a versioned session protocol, `muse schema` prints the JSON schema, and `npm install @muse-code/sdk` wraps it (TypeScript). Docs: the Muse Code SDK docs linked from the overview.

## Plugins and ecosystem

Muse Code has an experimental plugin system and a community of skills, hooks and bridges. Official repos (SDK, cookbooks, legal-agent workshop) and a vetted-by-reading list of community plugins are in [16](16-community-tools-and-skills.md).

## Other docs

Authentication and billing, rewind, workflows (not on every build), session messaging (macOS/Linux only), create 3D assets. Index: [dev.meta.ai/docs/muse-code](https://dev.meta.ai/docs/muse-code). Wearables developers have an AI-assisted setup that uses Muse Code with a MockDevice MCP server: [docs](https://wearables.developer.meta.com/docs/develop/dat/ai-assisted-muse).
