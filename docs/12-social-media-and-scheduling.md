# Muse for Social Media Management and Scheduling

Be clear about two different kinds of "scheduling":

| | Scheduling **Muse's work** | Scheduling **posts on your accounts** |
|---|---|---|
| Documented by Meta | **Yes** | **No** (as of the pages I read) |
| Mechanism | Reminders and recurring tasks | A connector to a scheduler, or Muse using the browser |

## What Meta documents for social

- **Facebook, Instagram and Threads connect automatically** when the accounts are in the same Accounts Center. ([Help: Connectors](https://www.meta.com/help/superintelligence/1687253048996149/))
- **Muse for Small Business** connects Instagram professional analytics, Facebook Pages and Meta ad accounts "in a few clicks". Nothing publishes, sends or spends without your approval. Muse learns your voice and what's working, and helps improve ads and content. Also listed: Canva, Klaviyo, HighLevel, Shopify, Slack, Stripe, Notion, Figma and more. ([muse.ai/business](https://muse.ai/business))
- The Chrome store listing says you can give Muse a goal like "find new customers or grow sales" once Instagram, Pages and ad accounts are connected.

Not documented in the pages I read: Muse publishing posts to Instagram, Facebook or Threads on a schedule. Early reviews disagree. Test on a throwaway account before trusting it. (A third-party analysis reached the same conclusion on 21 Sep 2026.)

## Safe social workflow

1. **Connect read-only.** Pull analytics first.
2. **Ask for drafts, not posts.** "Draft 10 captions in my voice. Save as a doc. Do not publish."
3. **Make images** in Muse ([11](11-image-and-video.md)).
4. **Schedule through a tool you control.** Options:
   - Ask Muse to build a **custom connector** to your scheduler's API (Meta does not review these. Use a scoped key that can create drafts and schedule, not delete accounts).
   - Use a scheduler that offers an MCP server and add it as a custom connector.
   - Post manually after approving drafts.
5. **Keep approvals on.** Every publish is a write. Use "Allow once" for sensitive writes.
6. **Review the activity log** weekly.
7. **Add an AI disclosure** when your platform or brand policy asks for it.

Example asks:
- "Summarize last month's Instagram analytics: top 5 posts, what they share, what to repeat."
- "Build a 4-week content calendar as a spreadsheet. No publishing."
- "Read new comments, group by sentiment, draft replies, wait for my approval."
- "Every Monday 9:00, send me a one-page performance summary."

Prompts: [prompts/social-content-calendar.md](../prompts/social-content-calendar.md).

## Scheduling Muse's own work (documented)

From Meta's [reminders help page](https://www.meta.com/help/artificial-intelligence/1484325780075655/):

- One-off reminders by time, or **by location**.
- Recurring tasks: daily, weekly or custom ("Every Monday at 09:00, remind me to submit my timesheet").
- View under **Assistant icon → Upcoming**. Edit or cancel by chat.
- Delivered as messages in your Muse conversation, in your time zone. Recurring tasks run until you cancel.
- Muse's background tasks can also run on a schedule and surface only meaningful changes. Scheduled checks run at intervals, not continuously, so a change that reverses between checks can be missed *(third-party description)*.

## Calendar scheduling

Connect your calendar. Muse can flag conflicts, book reservations, and follow up with people. Keep write access to "ask first" so it shows the exact event before creating or moving it. Prompt: [prompts/chief-of-staff.md](../prompts/chief-of-staff.md).

## Muse Code scheduling (developers)

`/loop 10m /run-tests` or `/loop "0 9 * * 1-5" standup` creates a cron job inside a session. Limits per [Meta's recipe](https://dev.meta.ai/docs/cookbook/loop-and-cron): the process must be running, jobs belong to the session, recurring jobs expire after 7 days, forward jitter up to 30 minutes, one catch-up run after a missed interval. For work that must run with the terminal closed, use CI schedules (`on: schedule`) with [`muse exec`](../examples/muse-code/muse-ci.yml) or system cron.
