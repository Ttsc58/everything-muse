# Muse AI Security and Privacy: Secure VM, Sentinel, Approvals and Bug Bounty

Summary of Meta's published design ([How We Built Safety Into Muse](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse), 8 Sep 2026) and the follow-up on the bug bounty ([Securing Muse](https://muse.ai/blog/securing-muse), 2 Nov 2026). It describes the system at launch.

## Architecture in one page

Two isolated security domains on one VM, not "an LLM with root".

| Component | Role |
|---|---|
| **Runtime cell** | `systemd-nspawn` container holding the agent harness ("Hatch"), your files and the tools Muse runs. Root inside maps to an unprivileged host user. Own root filesystem, virtual NIC, filtered syscalls, limited capabilities. Expected to process untrusted data. |
| **hatch-safety** | Separate models and classifiers that inspect inference requests/responses (prompt injection, frontier risk). Outside the cell so attackers can't disable it. |
| **privsep workers** | Run built-in connector code with scoped privileges so credentials stay out of the agent's reach. Each worker has an explicit credential allowlist. |
| **hatch-authd** | Stores credentials (including OAuth tokens, kept in your VM, not central Meta infrastructure) and issues surrogate tokens. |
| **Sentinel** | Separate host-side agent. Sole authority for connector actions and **all** network egress. Muse proposes, Sentinel decides. |
| **Postgres** | Durable app state, separate from the cell and the credential store. |

Clients (iOS, Android, web) connect directly to your VM.

## Key mechanisms

- **Credential surrogation.** The agent only sees surrogate tokens. Sentinel swaps in real credentials at the network boundary after authorizing the request. Coercing the agent to reveal a secret doesn't work because it never has one.
- **Tainted egress.** eBPF-based data-flow tracking marks a process "tainted" once it reads user data. Tainted processes lose auto-allow and fall back to approvals.
- **Layer 4 and 7 egress checks.** Hostname, resolved IP, port, protocol, method, path and decoded request, with SSRF protection.
- **Read/write separation and finer-than-OAuth scopes.** For example, Gmail read access without Gmail settings access.
- **Email connector filtering.** One-time passcodes, password-reset links and magic links are filtered out, so a hijacked agent can't reset your other accounts.
- **Browser isolation.** The browser sub-agent sees an accessibility-tree snapshot, can't run JavaScript in the page, and has DevTools disabled. Classifiers watch for data egress, prompt injection in DOM, images and downloads, and high-risk form submissions. Known-malicious sites are blocked.
- **Purchases.** Stripe Link issues a single-use card tied to merchant, amount and time window. Every payment needs your approval. Where a card is already saved on a site, Muse detects checkout and prompts with exact details.
- **Prompt-injection defense in depth.** Model training, untrusted-input labeling in the harness, a classifier ensemble, human approvals, and deterministic boundaries beneath. The post names Simon Willison's "lethal trifecta" (private data + untrusted content + external communication) as the design driver.

## Data policy

- Files, memory and generated content live in your VM. You can inspect, edit and download them. The VM is backed up continuously.
- Conversations and VM data are not shared with Meta ad systems. Browsing appears as your own activity, so it can influence ads indirectly (for example a store you visit via Muse).
- Sanitized trajectories may be used for model training. A Settings switch opts you out.
- Meta personnel access is restricted by policy, but the current design does not technically prevent Meta from accessing data when needed to support, secure or operate the service.
- **Muse Confidential VM** (key held only by the user, so Meta cannot read the VM) was announced for later in 2026. Third-party reporting says it was not yet released as of early November 2026. Treat it as planned.

## Bug bounty

Open to everyone. Up to $300,000 per valid report, up to $130,000 for prompt injection affecting one user. Meta reports over $1M paid, 630+ submissions, 64 valid findings, and will match donations to a charity. Examples paid out include a prompt injection that imitated Muse's own tool status messages ($90,000), an OTP-redaction bypass ($90,000), and an Android WebView credential leak ($50,000).

## Practical checklist for users

- [ ] Start connectors read-only.
- [ ] Keep sensitive writes on "Allow once".
- [ ] Review the activity log and Memory files weekly.
- [ ] Opt out of training if you want to.
- [ ] Don't paste secrets into chat. Use the secure credential UI.
- [ ] Remember that prompt injection is unsolved. Meta says so too.

## Practical checklist for businesses

- [ ] Publish Poppy so Muse is recognized as a customer's agent instead of blocked as a bot. See [05](05-personal-agent-protocol.md).
- [ ] Classify every tool Read, Write or Sensitive write. See [04](04-connector-platform.md).
- [ ] Never put instructions for the agent in tool descriptions or responses.
