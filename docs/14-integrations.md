# Muse Integrations: Connectors, Custom Connectors and MCP Servers

Muse reaches other systems six ways. Ordered from least to most effort.

| # | Route | Reviewed by Meta | Setup |
|---|---|---|---|
| 1 | **Built-in connectors** | Yes | Settings → Connectors, or say "Connect my Gmail" |
| 2 | **Directory connectors** (Connector Platform) | Yes | Same list, third-party built |
| 3 | **Custom connectors** | **No** | Ask Muse to build one from an API doc and key. Stored in the Secure Credentials Store |
| 4 | **Chrome extension / browser** | n/a | Muse uses sites you're signed into ([10](10-chrome-extension.md)) |
| 5 | **Poppy** | n/a | Business publishes `poppy.json` ([05](05-personal-agent-protocol.md)) |
| 6 | **Model API / Muse Code** | n/a | Your own code or CI ([06](06-model-api.md), [07](07-muse-code.md)) |

## Named integrations (official sources)

| Area | Services |
|---|---|
| Meta | Facebook, Instagram, Threads (auto-connect via Accounts Center), WhatsApp (chat surface), Meta ads and Pages (business) |
| Mail and calendar | Email and calendar connectors (Gmail and Google Calendar are used in Meta's examples) |
| Device data | Apple Health, Android SMS (managed in device settings after setup) |
| Payments | Stripe Link (one-time cards). Shop Pay and 1Password support announced as coming |
| Small business | Asana, Box, Canva, Dropbox, Figma, Granola, HighLevel, Intuit QuickBooks, Klaviyo, Lovable, Notion, Shopify, Slack, Stripe, Zoom |
| Partner-confirmed (community catalog) | Plaid (finance), Spotify (music) |
| Files (third-party report) | Google Drive, Dropbox, Box; on Mac, local files via macOS permissions |

The full live list is in **Settings → Connectors**. It grows over time and varies by region.

## Permission model for every connector

- **Read, write, sensitive write.** Sensitive writes ask every time.
- Prompt options seen in the app: Allow once, Allow for this task, Allow for this site, Always allow, Deny. Settings → Permissions sets the default ("Ask for some actions" or "Always ask").
- Many connectors can be **retrieve-only**. Start there.
- Disconnecting stops data exchange. Earlier info may remain in memory and history, so ask Muse to forget it.
- Some connectors push updates (calendar changes, new email). Muse says which before you connect. Email: it won't download the whole inbox unless you ask.

## Building a custom connector (user path)

1. Pick a service with a documented API or CLI.
2. Tell Muse: "Create a custom connector for [service]. Here's the API doc URL." It guides you, and may need an API key.
3. The key goes into the secure store. Muse uses a surrogate token and Sentinel injects the real one at the network boundary.
4. **Scope the key.** Read-only or draft-only if possible.
5. Test with a read action, then a draft, then a real write with approval.
6. Meta doesn't review it. Check the allowed hosts and the write actions.

Community connectors use a folder with `SKILL.md` or `CONNECTOR.md` (Purpose, Tooling, Auth with provider id and allowed hosts, Operating Rules, Files, Maturity) plus a small CLI. Examples: [jonathancruzate/muse-connectors](https://github.com/jonathancruzate/muse-connectors), [awesome-muse-connectors](https://github.com/Anil-matcha/awesome-muse-connectors). Template: [examples/connectors/CUSTOM-CONNECTOR-TEMPLATE.md](../examples/connectors/CUSTOM-CONNECTOR-TEMPLATE.md).

## MCP

- **Into Muse:** the directory accepts MCP servers (via Connector Platform review). Gateways like Composio can be added as a custom connector *(third party)*.
- **Into Muse Code:** `mcp_servers` in settings, `muse mcp login` for OAuth ([07](07-muse-code.md)).
- **Into other agents using Muse models:** [08](08-coding-agents.md).

## Connectors added after launch (third-party reports)

A third-party guide ([Parallel](https://parallel.ai/articles/best-mcp-servers-for-meta-muse), a vendor with its own MCP product) reports these as built in. Confirm in Settings → Connectors:

- Connect, 24 Sep 2026: Notion, Granola, GitHub, Box
- Small Business launch, 29 Sep 2026: Slack, Asana, Dropbox, Canva, Figma, Stripe and more
- Others reported: Google Workspace, Todoist, Zapier (staged rollout), Ticketmaster, OpenTable, Walmart, Best Buy, Sephora, Wayfair, Instacart, Spotify, Peloton, Function Health, Plaid

Built-ins get skills Meta tuned and stronger credential isolation than custom connectors. Prefer them when one exists. A server running only on your laptop is unreachable from Muse's cloud VM. Muse Code runs locally and can start local servers.

More skills and community connectors: [16](16-community-tools-and-skills.md).

## Business integration checklist

- [ ] Publish `poppy.json` ([05](05-personal-agent-protocol.md))
- [ ] Expose an API or MCP server with Read/Write/Sensitive tool classes
- [ ] Submit at platform.muse.ai ([04](04-connector-platform.md))
- [ ] Provide test account and checkout sandbox
- [ ] Monitor traffic: Muse signs requests, so you can allow it instead of blocking it
