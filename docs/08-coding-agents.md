# Use Muse Spark and Wonder in Claude Code, Codex and OpenCode

Source: [Use Model API with coding agents](https://dev.meta.ai/docs/coding-agents). Working configs: [examples/model-api/](../examples/model-api/).

You need three values: base URL `https://api.meta.ai/v1`, your `MODEL_API_KEY`, and a model ID. Use `muse-wonder-1.0` for complex long-running work and `muse-spark-1.3` for faster, cheaper work.

| Agent | Surface | Key points |
|---|---|---|
| **OpenCode** | Responses via `@ai-sdk/openai` (recommended) | Include `reasoning.encrypted_content` so reasoning carries across turns. Declare modalities `text, image, pdf, video`. Restart after config changes. The `@ai-sdk/openai-compatible` fallback uses Chat Completions with no reasoning replay and no PDFs. |
| **Codex** | `wire_api = "responses"` | `model_provider = "meta"`, `env_key = "MODEL_API_KEY"`, context 1048576, auto-compact at 900000. Set `CODEX_HOME` to isolate from an existing install. |
| **Claude Code** | Anthropic Messages | Host `https://api.meta.ai` with no `/v1`. Use `ANTHROPIC_AUTH_TOKEN` (bearer), not `ANTHROPIC_API_KEY`. Pin **every** model alias (main, opus, sonnet, haiku, subagent) to a Muse model or some paths fall back to a Claude model the API doesn't serve. `ENABLE_TOOL_SEARCH=true` keeps MCP tool search on. |
| **Any OpenAI-compatible tool** | Chat Completions | Base URL plus key plus model ID. Works with LangChain, LlamaIndex, Vercel AI SDK, Continue. |
| **Agent frameworks** | Responses | Claude Agent SDK and the OpenAI Codex app-server are documented in the Model API docs. |

Surface cheat sheet: Chat Completions handles text, images, PDFs and tools and is the safest default. The Responses API adds video input, server-side file fetching and server-managed state. Messages is for Anthropic-format clients.

Prefer Muse Code if you want zero provider config. Prefer these integrations if you already standardize on another agent.
