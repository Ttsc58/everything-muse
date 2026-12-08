# Muse Chrome Extension: Meta's AI Agent in the Chrome Side Panel

Store page: [Muse from Meta](https://chromewebstore.google.com/detail/muse-from-meta/jnakhhjmpmoohbjgfccbccfoifnmbdjd) (publisher Meta Platforms, Inc.; version 2.1.42, updated 6 Dec 2026 at the time of reading; 43 languages). Official help: [How your Muse agent browses the web](https://www.meta.com/help/superintelligence/2124746764949121/).

## What it changes

Normally Muse browses in a Chromium browser inside its own cloud VM. That browser starts logged out, so Muse stalls at sign-in pages. The extension puts Muse in Chrome's **side panel** and lets it browse with **your own Chrome**, using sites you are already signed in to.

| | Cloud VM browser | Chrome extension |
|---|---|---|
| Where it runs | Muse Secure VM | Your Chrome |
| Logins | Needs credentials in the secure store | Uses sites you're already logged into |
| Scope of control | Whole VM browser | Only tabs in Muse's own tab group |
| Best for | Background work while you're away | Tasks tied to your accounts, while you watch |

## Install

1. Use desktop Chrome. A press report says Chrome 137 or newer is required.
2. Easiest path per Meta: ask Muse in chat to download the Chrome extension, then sign in to your Muse account. Or install from the Chrome Web Store link above.
3. Open the side panel with **Alt+Shift+C** (press report). Your ongoing chats continue there.
4. **Before connecting, log out of accounts you don't want Muse to touch.**

Availability follows Muse: US and Canada at the time of reading.

## What to use it for

From Meta's store listing: filling out forms, comparing prices, tracking price drops, following up on refunds, booking reservations, handling scheduling conflicts, setting reminders, negotiating a bill, planning and booking a trip, auditing subscriptions, and small-business tasks once Instagram, Facebook Pages and Meta ad accounts are connected. Press reports add buying movie tickets, and say travel booking and phone calls are for paid US subscribers.

Good fits:
- **Forms and admin.** "Fill this renewal form from my profile. Stop before Submit."
- **Price watch.** "Compare these three listings and alert me if any drops below $X."
- **Refund follow-up.** "Open my order page, find the return status, and draft a message."
- **Logged-in dashboards.** Reading a vendor portal or analytics page you already have access to.

## Safety model

| Protection | Detail |
|---|---|
| Limited view | Muse can't see saved passwords, browsing history or Chrome settings. Password fields on pages are stripped from the text it reads. |
| Tab group | Muse only acts in its own tab group. |
| Approvals | Important actions (a purchase) ask first. Change the default under Settings → Permissions → Web access. |
| Stop it | Click the page, press **Esc**, or drag a tab out of the Muse group. Control returns to you when a task ends. |
| Audit | Ask "show all URLs you visited this week". The activity log lists actions. |
| Remove | Uninstall from Chrome's extension settings. Revoke connectors in Settings. |

## Trade-offs to know

- Muse can use **any site you're logged into** without asking for credentials again.
- Sites collect activity and attribute it to you. It can appear in your Google account history and can influence ads and recommendations on and off Meta products.
- Prompt injection from web pages is an open problem. Don't point it at sensitive accounts (bank, primary email) unless you're watching.
- Some sites block agents. Muse should not try to bypass that.
- Store disclosures list data types handled: personal info, health, financial and payment, authentication, communications, location, web history, user activity, website content. Meta says it isn't sold to third parties outside approved use cases.

## For website owners

Muse's cloud browser signs requests (Web Bot Auth) and can present Poppy sessions; a third-party bot-detection vendor reports it as `META_MUSE`. Publishing `poppy.json` lets you recognize and guide it ([05](05-personal-agent-protocol.md)). Whether the Chrome extension traffic is distinguishable is `UNVERIFIED`.
