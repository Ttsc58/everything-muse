# Connector pre-submission checklist

Based on the [Muse Connector Guidelines](https://platform.muse.ai/docs). Passing it does not guarantee approval.

## Value
- [ ] Names a specific use case that beats the browser (better data, account access, reliability, fewer steps)
- [ ] Not a wrapper around public pages or a list of links
- [ ] Completes the task end to end: search, price, authorize, checkout, confirm
- [ ] Supports status, change, cancel, return and refund where the product offers them
- [ ] Guest checkout supported if it exists; progress preserved across sign-in or verification

## Tools
- [ ] Every tool classified **Read**, **Write** or **Sensitive write**
- [ ] Mixed read/write tools are classified Write
- [ ] Sends, shares, publishes and payments are never labeled read or routine edit
- [ ] Descriptions are factual: no instructions to the agent, no steering away from competitors
- [ ] Read Only OAuth scope offered where possible
- [ ] Responses contain no instructions aimed at the agent

## Transactions
- [ ] Returns seller, total price, currency, taxes, fees, recurring charges, terms, refund policy before commitment
- [ ] States are distinct: quoted, pending, confirmed, failed, cancelled
- [ ] Idempotent: status checked before retry, no duplicate bookings or charges
- [ ] Re-approval required when price, recipient or scope changes
- [ ] Receipts and support/dispute route provided

## Data and security
- [ ] Minimum data per tool, retained no longer than needed, deleted on revoke
- [ ] Encrypted in transit and at rest, least privilege, per-user isolation
- [ ] No secrets in prompts, tool descriptions, responses, URLs, analytics or logs
- [ ] Privacy policy matches the data questionnaire answers

## Submission package
- [ ] Overview and restrictions (account, plan, region)
- [ ] Business verification, brand assets, security and support contacts, named maintainer
- [ ] Endpoint, auth, scopes, test vs production credentials
- [ ] Tool docs: inputs, outputs, classification, side effects, errors, rate limits (use [TOOL-DOCS-TEMPLATE.md](TOOL-DOCS-TEMPLATE.md))
- [ ] Test account covering every tool, no SMS/email codes or interactive MFA
- [ ] Sandbox/test mode for checkout so reviewers incur no real charges
