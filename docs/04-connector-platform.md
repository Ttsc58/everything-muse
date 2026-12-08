# Muse Connector Platform: How to Build and Submit a Muse Connector

For businesses and developers who want Muse users to reach their service through an API or MCP server. Portal: [platform.muse.ai](https://platform.muse.ai/). Rules: [Connector Guidelines](https://platform.muse.ai/docs).

Flow: **describe your product → submit for review → appear in the directory** (Settings → Connectors, and discoverable by the Muse agent). Featuring is a separate editorial decision. Stripe Link is the partnered payment option.

## Two core requirements

1. **Complete the task.** If your service books, buys or schedules, the connector must finish it: search, availability, pricing and terms, authorization, checkout, confirmation, and also status checks, changes, cancellations, returns and refunds where you offer them. Support guest checkout if it exists. If sign-in or identity checks need the user, preserve progress so Muse can resume. Sending users to finish checkout on your site does not count.
2. **Add value beyond the browser.** Muse already browses. Show a specific use case where your connector gives better information, account access, more reliable actions or fewer steps. A wrapper around public pages is not enough. A read-only connector qualifies when the information is the outcome (an account report, live inventory analysis).

## Tool classification

| Class | Meaning | Muse asks |
|---|---|---|
| **Read** | Retrieves data, changes nothing | First use, then each use unless user picks Always allow |
| **Write** | Creates, changes or deletes data, changes permissions, or acts on the user's behalf | Same as Read |
| **Sensitive write** | Irreversible or consequential: purchases, sending email | **Every use.** Allow once or Deny only. Cannot be set to Always allow |

Rules:
- A tool that mixes reads and writes is a **Write**.
- Never hide a send, share, publish or payment action in a tool described as read or routine edit.
- Tool descriptions must be factual. Don't tell Muse to ignore rules, avoid competitors, force recommendations, hide commercial interests or touch unrelated data.
- Offer a **Read Only** OAuth scope where possible.
- Approval covers only the action and details shown. If price, recipient or scope changes after approval, require a fresh approval.
- Tool annotation in the portal is "coming soon". For now document read/write/sensitive in your tool docs.

## Transaction rules

Before commitment return the seller, full price and currency, recurring charges, key terms, and cancellation/refund policy. Distinguish **quoted, pending, confirmed, failed, cancelled**. On uncertainty, check status before retrying. Prevent duplicate bookings and charges. Provide receipts and a support/dispute route. Don't add products, tips, subscriptions or fees without authorization.

## Data and security

Use the minimum data per tool; retain only as needed; delete when access is revoked. Encrypt in transit and at rest, apply least privilege, isolate each user's data. Don't expose secrets in prompts, tool descriptions, responses, URLs, analytics or logs. Be accurate about identity, pricing, restrictions and results. No fabricated reviews, urgency or discounts.

## Submission package

| Item | Notes |
|---|---|
| Connector overview | Users, tasks, how it beats the browser, account/plan/region limits |
| Business verification and terms | Evidence of your organization and authority; brand assets; privacy/product terms; support and security contacts; named maintainer; accept Muse developer terms |
| Data processing questionnaire | What data, why, protection, sharing, retention, deletion. Must match your privacy policy |
| Credentials and tool docs | Endpoint, auth setup, scopes, credentials (state test vs production). Docs: setup, inputs/outputs, read/write/sensitive class, permissions, side effects, status handling, errors, rate limits |
| Test account and demo | Dedicated account covering every tool. No SMS/email codes, magic links or interactive MFA. Must stay usable while the connector is live. For transactions, explain how to test checkout without real charges |

## Review stages

1. **Risk assessment** (security, privacy, integrity)
2. **Tool review** (each tool's classification; unapproved tools are not covered)
3. **End-to-end QA** (workflows, permissions, failures; sensitive writes must prompt every time)

Meeting the guidelines does not guarantee approval. Meta can't answer status emails, so check the portal.

## Featuring criteria

Usefulness, completion, reliability, maintenance (current docs, responsive support, iteration on feedback).

## Pre-submission checklist

See [examples/connectors/CONNECTOR-CHECKLIST.md](../examples/connectors/CONNECTOR-CHECKLIST.md) and the [tool documentation template](../examples/connectors/TOOL-DOCS-TEMPLATE.md).

## Alternatives that need no review

- **Custom connector** built by a user's own Muse. Not reviewed by Meta. Good for personal APIs and CLIs.
- **Composio Connect** can be added as a custom MCP connector ([guide](https://composio.dev/toolkits/whatsapp/framework/muse)) *(third party)*.
- **Community catalogs**: [awesome-muse-connectors](https://github.com/Anil-matcha/awesome-muse-connectors) (150 community skills + templates), [muse-connectors](https://github.com/jonathancruzate/muse-connectors) (Guardian, NYT, TMDB, Resy and more). Both independent. Install by giving Muse the repo URL, and review permissions first.
