# What is Meta Muse? Features, Availability and Plans of Meta's Personal AI Agent

Muse is Meta's personal AI agent. You give it a goal or task and it works on it, including in the background after you close the app. It launched in the US on 8 September 2026 on iOS, Android, muse.ai and WhatsApp, and runs on the Muse Spark model.
Sources: [Meta newsroom](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/), [muse.ai](https://muse.ai/).

## Core capabilities

| Capability | What it means | Source |
|---|---|---|
| **Its own computer** | Each user gets a persistent, isolated Linux VM ("Muse Secure VM") with a file system, terminal and full browser. Muse can write code and build tools it needs. | [How We Designed Muse](https://muse.ai/blog/how-we-designed-muse) |
| **Browser use** | Searches, navigates, fills forms, books and buys. You can watch and take over at any time. | [Safety post](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse) |
| **Background work** | Keeps working on a schedule and in response to events. Notifies you only when something is new or needs input. | How We Designed Muse |
| **Goals tab** | Tracks long-running goals and its plan for each. | How We Designed Muse |
| **Ideas** | Suggests actions from your goals and patterns, as onboarding tips, an Ideas tab, and proactive messages. | How We Designed Muse |
| **Main chat + side chats** | One continuous conversation. Side chats keep separate context for a topic. You can interrupt or send several tasks without waiting. | How We Designed Muse |
| **Artifacts** | Rich outputs (documents, PDFs, web pages, dashboards, trackers) that live inside or outside chat. | How We Designed Muse |
| **Memory** | Persists across conversations. You can read and edit the memory files, and tell Muse to forget things. | [Newsroom](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) |
| **Avatar, name, voice** | You name it and style its look and voice. | How We Designed Muse |
| **Voice mode** | Talk to it in the app. | [muse.ai](https://muse.ai/) |
| **Payments** | Checkout with Stripe Link: a one-time-use card per purchase. Shop Pay and 1Password support announced as coming soon. | Newsroom |
| **Connectors** | Email, calendar, Instagram, Facebook, Threads and more. Muse can also build custom connectors. | [Help Center](https://www.meta.com/help/superintelligence/1687253048996149/) |
| **Phone calls** | Paid plans include daily phone-call allowances. | [Subscriptions](https://www.meta.com/help/subscriptions/1021145227643680/) |

## Muse for Small Business

Adds skills and connectors for business owners. Listed integrations: Asana, Box, Canva, Dropbox, Figma, Granola, HighLevel, Intuit QuickBooks, Klaviyo, Lovable, Notion, Shopify, Slack, Stripe, Zoom, plus Facebook, Instagram and Meta ads. Nothing publishes, sends or spends without approval.
Source: [muse.ai/business](https://muse.ai/business).

## Availability

- Launched in the US. The business page says the US and Canada, ages 18+. Meta is expanding market by market with no stated dates. Check [muse.ai](https://muse.ai/) for your region.
- Announced: Muse on AI glasses, and a Muse Charm device (the Help Center mentions Charm and says it works with the free tier).
- Not every site allows Muse. A third-party catalog reports Amazon blocked Muse shopping (Axios, 21 Sep 2026). Muse should not try to bypass a site's access decision.

## Plans (as of the Help Center page)

| Plan | Price | Allowance |
|---|---|---|
| Free | $0 | Usage limit that refreshes |
| Power | $20/month | 500M Muse tokens/week, 10 phone calls/day |
| Max | $100/month | 3B Muse tokens/week, 20 phone calls/day |

Subscribe via the mobile app or muse.ai; renews monthly; 18+ with a Meta account. If you run out of credits Muse may switch to a different model. Source: [About Muse subscriptions](https://www.meta.com/help/subscriptions/1021145227643680/). Pricing and regions vary, so re-check before relying on it. Invite codes for bonus tokens: [17](17-invite-codes.md).

## Model

Muse runs on **Muse Spark** (1.3 at launch). The same model family is available to developers through the [Model API](06-model-api.md).
