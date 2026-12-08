# Muse Image and Video Generation: Muse App, Meta AI Vibes and Image API

Three separate routes. Pick by where you work.

| Route | Who | Image | Video |
|---|---|---|---|
| **Muse app** (artifacts) | Everyone | Yes. Ask in chat, refine in follow-ups | Not documented by Meta's Muse help pages |
| **Meta AI / Vibes apps** | Creators | Yes | Yes. Animate an image into a "vibe" |
| **Model API** | Developers | Yes (`muse-image-1.0`, $0.01/image) | **Not listed** in the Model API models |

## In the Muse app

Muse can generate and edit images as artifacts. Official examples: "Draw a logo with a mountain and a sunrise", then "Make the sky more orange" or "Add some clouds". Output is shared in chat and saved to your **Library**. Upload a PNG, JPEG, GIF or WebP to have Muse read or edit it. ([Help: artifacts](https://www.meta.com/help/superintelligence/2074655449783957/))

Tips:
- Name the format and use: "square 1080×1080 Instagram post, flat vector style, brand colors #0A66C2 and white".
- Upload a reference and say what to keep and what to change.
- Iterate in the same chat: "same layout, new headline", "make three variants".
- Ask for provenance notes: you can have Muse add a note that content was AI-generated when it sends things to others.

## Muse Image (model)

Meta's first in-house image model, announced 7 July 2026. Per third-party coverage it follows instructions closely, edits precisely, blends multiple references, uses search for real places and products, and can run code to make charts and QR codes. It was free in the Meta AI app, Instagram Stories (US at launch) and WhatsApp (limited countries), with usage caps. Images carry an invisible Content Seal watermark, and a detection page exists at meta.ai/identification *(third party)*. An Instagram feature that generated images from public profiles was removed on 10 July 2026 *(third party)*. To limit reuse of your posts, review Instagram's "Sharing and reuse" settings.

## Meta AI and Vibes (video for creators)

Official flow ([Help](https://www.meta.com/help/artificial-intelligence/imagine/)):
1. In the Meta AI app, prompt with "imagine…" or "create an image…" and be detailed. Include "me" or "@username" to add people.
2. Pick a generated image and tap **Animate**. Add a motion prompt or send for the default. Add **Music**.
3. Optionally add lip sync or a voiceover.
4. Post to the Vibes feed, or download.

Prompt pattern that works: subject + action + setting + extra background + style. Example from Meta: a polar bear relaxing in a deck chair next to a pool, other bears walking around, early-2000s 3D animation style.

**Muse Video** was previewed on 7 July 2026 with native audio and short clips. The sources I found did not confirm general availability or an API. Treat it as `UNVERIFIED` and check Meta's current announcements.

## Developers: Muse Image API

Docs: [Image generation](https://dev.meta.ai/docs/image-generation). Model `muse-image-1.0`, flat **$0.01 per generated image**, billed only for images returned.

| Need | Use |
|---|---|
| Generate then refine across turns | `POST /v1/responses` with `previous_response_id` |
| One-off generate | `POST /v1/images/generations` (OpenAI Images compatible) |
| Edit or compose references | `POST /v1/images/edits` (1–10 images) |
| Speed vs polish | `reasoning_strength`: `low` (one pass) or `high` (default) |
| Turn off lookups | `enable_image_search`, `enable_web_search`, `enable_shell` = false |
| Aspect ratio | `size` like `1536x1024` (ratio only, not exact pixels; max 16:1) |
| Format | `webp` (default), `png`, `jpeg` |

Notes: only the `image_generation` tool is accepted; `mask`, `input_fidelity`, `partial_images` and `moderation` return 400; a safety block returns 400 `content_policy_violation`; retry 503 with backoff.

Example: [examples/model-api/image_generate.py](../examples/model-api/image_generate.py).

## Segmentation (SAM 3.1)

For cut-outs and masks: send an image or video and a short text prompt, get boxes and masks. Model `sam-3.1` through `/v1/responses`. See [06](06-model-api.md).

## Creator workflow that respects approvals

1. Brief Muse with brand rules and a reference. Ask for 3 concepts.
2. Pick one, refine in the same chat.
3. Export from Library.
4. Publish manually or through an approved scheduler ([12](12-social-media-and-scheduling.md)). Label AI content where the platform requires it.
5. Check that the image doesn't reproduce someone's likeness or trademark without permission.
