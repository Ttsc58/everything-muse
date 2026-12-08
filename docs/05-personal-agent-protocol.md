# Personal Agent Protocol (Poppy): Make Your Business Ready for Muse and Personal AI Agents

Open standard for how personal agents work with businesses. Muse is the first supporting agent. Version 1.0 was published 13 Nov 2026 at [personalagentprotocol.org](https://personalagentprotocol.org/). Announcement: [More Ways for Muse to Work With Businesses](https://muse.ai/blog/poppy-personal-agent-protocol).

Design partners named by Meta: Sierra, Genesys, NiCE, Decagon, Rocket, Shopify, Stripe, Walmart. Early businesses: BYLT, Mercury (via Sierra), Hertz (via Decagon's Personal Agent Gateway pilot).

## The problem

Today a company either blocks agents or the agent signs in as the user and can do everything. Poppy adds the middle: which agents are allowed, how users sign in, and what scopes agents can request.

```
Blocked  →  Search rooms (any agent)  →  See reservations (after sign-in)  →  Book (with user approval)  →  Full access
```

## Building blocks

| Area | How it works |
|---|---|
| **Discovery** | A document at `/.well-known/poppy.json` identifies the organization and lists the website, APIs and company agent it offers, and the access agents can request. Standard OAuth metadata says where to sign in. |
| **Sign-in** | Standard OAuth on the company's own page. The user picks what to grant, and the agent never handles the password in that flow. Fallback: an extension lets the agent sign in with credentials the company asks for. |
| **One session** | API calls, conversations and web browsing share a session. The agent signs a header with a short-lived key, naming the session and a per-company user ID. Access lasts until expiry or revocation. |
| **Interfaces** | OpenAPI, MCP, or web pages, plus an optional company agent. Each API keeps its own schema. |
| **Web access** | The agent's browser gets a one-time code and the company sets its own cookie. Companies can ask agents not to browse. |
| **Conversations** | Agent-to-company-agent chat with text plus structured data. Both sides declare whether a person or an AI is speaking. |
| **Extensions** | Examples: approval of exact terms before an action, links and disclosures in messages, checkout through UCP. |

## How to adopt (businesses)

1. Read the docs and the **company implementation kit** at personalagentprotocol.org.
2. **Start with one customer task**, such as checking an order.
3. Publish `poppy.json`. A website-only setup can start with just this file and no customer sign-in. APIs, sign-in and business-agent chat need the matching setup from the kit.
4. Choose capabilities and permissions per task. Offer them via website, existing API, or your agent.
5. Test with the kit's **validation tool and checklist** in a test environment, then expand.
6. If you have APIs or MCP servers, apply for a Meta-verified connector at [platform.muse.ai](https://platform.muse.ai/) ([guide](04-connector-platform.md)).

`UNVERIFIED`: the `poppy.json` field schema. It is defined in the official docs and kit, so this repo does not reproduce it. Use the kit's validator rather than hand-writing the file.

## Poppy vs Connector Platform

| | Poppy | Connector Platform |
|---|---|---|
| Review by Meta | No. Open standard, any agent | Yes. Functional, security, legal, E2E |
| Works with | Any personal agent that implements it | Muse |
| Entry point | Publish a file | Submit an API/MCP and test account |
| Muse benefit | Recognized as a real customer, guided path | Directory listing, possible featuring |

They are complementary. Publish Poppy for reach, apply for a connector when you have an agent-ready API.
