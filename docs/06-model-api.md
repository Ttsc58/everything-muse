# Meta Model API: Muse Spark, Wonder, Ember, Image and Voice Transcribe

Inference API for Meta's Muse family. Docs: [dev.meta.ai/docs](https://dev.meta.ai/docs/overview). Muse Wonder is in preview.

## Models

| Model | ID | Use for |
|---|---|---|
| **Muse Wonder** | `muse-wonder-1.0` | Most capable. Complex software engineering, long-horizon agentic work, sub-agent delegation. 1M-token context. |
| **Muse Spark** | `muse-spark-1.3` (also `1.2`, `1.1`; `-contributor` variants for 1.3/1.2) | Agentic and coding work at scale. Parallel tool calls, streamed tool arguments, reasoning carried across turns. 1,048,576-token context. |
| **Muse Ember** | `muse-ember-1.0` | Efficient execution: sub-agent tasks, routing, bulk processing. Same request body as Spark at lower price. Max output 524,288. |
| **Muse Image** | `muse-image-1.0` | Image generation and multi-turn editing. `/v1/images/generations`, `/v1/images/edits` |
| **Muse Voice Transcribe** | `muse-voice-transcribe-1.0` | Speech to text. Streaming (`wss://api.meta.ai/v1/asr/realtime`) and file (`POST /v1/asr/transcribe`). Diarization, endpointing, keyword biasing, 25 languages. $0.18/hour. Turn-level timestamps only. |
| **SAM 3.1** | `sam-3.1` | Open-weight segmentation of images and video from a text prompt. Boxes and masks. |
| **Muse Spark Open** | self-hosted | Open weights. 816B MoE, 42B active. Text, image, audio, video in; text out. BF16/NVFP4 checkpoints, serve with SGLang or vLLM. |
| **Muse Glimmer** | self-hosted | Open weights, Apache 2.0, distilled from Spark for local/edge. vLLM, SGLang, llama.cpp, ExecuTorch. |

Pick a model: let Wonder or Spark plan, and Ember handle volume. Switching Spark to Ember or Wonder is mostly a model ID change.

## Connection basics

| | |
|---|---|
| Base URL | `https://api.meta.ai/v1` |
| Auth | `Authorization: Bearer $MODEL_API_KEY` |
| Pricing | Pay-as-you-go. See [Pricing and rate limits](https://dev.meta.ai/docs/overview) |
| Spark modes | Standard and **Contributor** (discounted, reported as involving training use of your data, so read the terms before enabling) |

## API surfaces (same models, same auth)

| Surface | Path | Notes |
|---|---|---|
| Responses | `/v1/responses` | Agentic, reasoning replay, server-managed state, video input |
| Chat Completions | `/v1/chat/completions` | OpenAI-compatible, universal |
| Messages | `/v1/messages` | Anthropic-compatible (host `https://api.meta.ai`, no `/v1` for the base) |

Drop-in with the OpenAI SDK, the Anthropic SDK and OpenAI-compatible tools such as LangChain, LlamaIndex, Vercel AI SDK and Continue: set base URL, key and model.

## Capabilities

Tool calling (parallel, streamed, on-demand tool sets), search grounding with citations, computer use, image/video/audio understanding, image generation, SAM segmentation, file upload by ID, reasoning effort control, structured JSON output, prompt caching and token counting.

Reasoning effort values (Muse Code and Codex configs): `none | minimal | low | medium | high | xhigh | max`. Muse Code also lists `ultra`. Availability varies by model; for example `max` isn't on `muse-spark-1.3-contributor`.

## First call

```powershell
$env:MODEL_API_KEY = "your-key"
curl.exe -X POST "https://api.meta.ai/v1/responses" `
  -H "Authorization: Bearer $env:MODEL_API_KEY" `
  -H "Content-Type: application/json" `
  -d '{\"model\":\"muse-spark-1.3\",\"input\":\"What is the capital of France?\"}'
```

Runnable versions: [examples/model-api/](../examples/model-api/).

## Troubleshooting

| Symptom | Fix |
|---|---|
| 401 `invalid_api_key` | Key missing or wrong. Check the env var and the dashboard. |
| 404 `model_not_found` | Use an exact ID such as `muse-spark-1.3`. No trailing slash on the base URL. |
| Images/PDFs dropped by an agent | Declare modalities in the client config. Use the Responses adapter (`@ai-sdk/openai`) for PDFs and video. |
| Cost shows $0 in an agent | Custom providers lack pricing metadata. Not an API error. |

## Keep keys safe

Store `MODEL_API_KEY` in an environment variable or credential store. Never commit it.
