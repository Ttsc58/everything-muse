# Muse AI Use Cases for Users, Creators, Businesses and Developers

Each use case lists what to connect and the approval boundary. "Official" means a Meta page describes the capability. Anything else is a pattern built from documented pieces.

## Everyday users

| Goal | How | Connect | Guardrail |
|---|---|---|---|
| Plan my day | Daily brief from calendar, email, tasks ([prompt](../prompts/chief-of-staff.md)) | Calendar, email (read) | Draft only |
| Reminders | "Remind me to call the dentist tomorrow 10:00", location reminders | None | Official |
| Save money | Subscription audit, bill negotiation, price drops ([prompt](../prompts/subscription-audit.md)) | Email receipts, finance (read) | Approve every cancel or spend. Official listing |
| Shop | Compare, track, buy with Stripe Link one-time card | Wallet | Approval on each purchase |
| Travel | Itinerary, then booking | Calendar, email | Search first, approve holds |
| Health and fitness | Plans from data you choose to share | Apple Health | Official listing. Not medical advice |
| Learn | Study guide or quiz as an interactive page | Files | Artifact |
| Family admin | Watch school emails, add dates to calendar | Email, calendar | Meta's own example |
| Forms and refunds | Chrome extension ([10](10-chrome-extension.md)) | Chrome | Stop before Submit |
| Images | Logos, edits, variants ([11](11-image-and-video.md)) | None | Review output |

## Creators

| Goal | How | Notes |
|---|---|---|
| Image concepts | Prompt Muse in chat, refine in thread | Library keeps files |
| Short video | Meta AI/Vibes: image → Animate → music → post | Official. Muse Video availability unverified |
| Caption and script drafts | Voice and tone from your best posts | Draft only |
| Content calendar | Spreadsheet from analytics | [prompt](../prompts/social-content-calendar.md) |
| Comment triage | Group by sentiment, draft replies | Never auto-send |
| Repurposing | Long post → thread → newsletter → video script | Say each format |
| Analytics report | Weekly PDF from Instagram professional analytics | Read-only |
| Collab outreach | Research brands, draft pitches | Sends need approval |
| Brand kit | Store voice, colors, banned words in memory | You can edit Memory files |
| Disclosure | Ask Muse to add an AI-generated note | Official tip |

## Small businesses

| Goal | How | Connect |
|---|---|---|
| Growth plan | State a goal ("20 new customers this quarter"), get a plan and tracker in Goals | Instagram, Pages, ads |
| Ads and content | Learn voice, analyze what works, draft ads | Meta ads, Canva |
| Customer replies | Draft from FAQs and past messages | Email, WhatsApp |
| Bookkeeping | Cash flow and invoices summary | QuickBooks, Stripe |
| Store ops | Inventory and order reports | Shopify |
| Team work | Tasks, docs, meetings | Asana, Notion, Slack, Zoom |
| Reports | Weekly PDF to owner ([13](13-documents-pdf-and-reports.md)) | Analytics |
| Be agent-ready | Publish Poppy, apply as connector ([04](04-connector-platform.md), [05](05-personal-agent-protocol.md)) | Your API |

Nothing publishes, sends or spends without approval (official).

## Agencies and social teams

- One Muse per person. Keep client accounts separate with their own connectors.
- Start read-only. Use drafts. Log approvals.
- Scheduler through a scoped custom connector ([12](12-social-media-and-scheduling.md)).
- Weekly audit: activity log, connectors, Memory.
- Review brand-account sharing settings for AI-generation reuse.

## Developers

| Goal | How |
|---|---|
| Code with a first-party agent | Muse Code ([07](07-muse-code.md)) |
| Use Muse models in your agent | Model API ([06](06-model-api.md), [08](08-coding-agents.md)) |
| CI review or changelog | `muse exec` ([workflow](../examples/muse-code/muse-ci.yml)) |
| Generate images | `muse-image-1.0` ([image script](../examples/model-api/image_generate.py)) |
| Transcribe audio | `muse-voice-transcribe-1.0` |
| Segment images and video | `sam-3.1` |
| Extract data from PDFs | Responses with files + structured output ([13](13-documents-pdf-and-reports.md)) |
| Ship a connector | Connector Platform ([04](04-connector-platform.md)) |
| Make your site agent-friendly | Poppy ([05](05-personal-agent-protocol.md)) |
| Self-host | Muse Spark Open, Muse Glimmer ([06](06-model-api.md)) |
| Embed Muse Code | `muse serve`, `@muse-code/sdk` |
| Hunt bugs | Bug bounty up to $300,000 ([03](03-security-and-privacy.md)) |

## Enterprises and IT

Open questions to settle before rollout: data residency, SSO, admin controls, and retention. The sources I read don't document enterprise administration for the consumer Muse. Muse Code has managed settings (`muse config validate/status`, `managed_hooks_path`). Treat the rest as `UNVERIFIED`.
