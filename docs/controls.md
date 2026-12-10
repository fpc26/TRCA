# Actions today

One action per class. The same four are written out, with the current-use note and the framework slice, in [sub-attacks.md](sub-attacks.md). The point is to harden the system, the service, and the workflow before an attacker spends that AI allowance against an agentic defense. Nothing here is a tool purchase, and nothing here is a way to drive a meter.

| Class | Action today |
|---|---|
| Insider seat | Cap each person and each AI tool. Cut the AI seat in the leaver process, with VPN and email. |
| Stolen key | Keep the model key out of the app and off the developer machine as the only copy. A public client key gets its own project. |
| Runaway agent | Cap the tool calls, the loop, and the spend, per agent. A new key per job is not the fix. |
| Agentic Service Degradation | Where the product allows it, give the critical service its own key, wallet, or pool, and a month nobody else spends. Where it does not, do not pretend a second API key split the vendor meter. Cap the tool calls. Group repeated events into one investigation, with a ceiling on how much context that investigation can grow. |

## Order

1. List every agentic workflow and which allowance it spends.
2. Where the product allows it, separate the critical service’s allowance from company chat, the helpdesk, and any public bot. A second API key does not split a Microsoft 365 E5 or E7 Security Copilot inclusion pool.
3. Cap the tool calls, and the spend, for one request. Stop the job when the ceiling hits.
4. Group repeated events into one investigation, with a ceiling on how much context that investigation can grow.
5. Alert on the allowance by identity and by service. A green health check is not that alert. Set the alert below the point where the critical service would stop, so there is time to act.
6. Write down what still runs, and what the human queue takes, when that token’s month is spent.
7. When someone gives notice, cut the work-AI seat with virtual private network (VPN) access, mail, and badge.
8. Give each agent a token budget and a rate limit, a ceiling on loop depth and recursion, and a kill switch or circuit breaker that stops it when it passes them. Test the stop before you need it.

## Against an agentic offensive framework

These lines map the advice from the FBI and the Google Threat Intelligence Group (GTIG) onto the meter. The source is named on each line. The last two are reasoning, not a published recommendation.

- **Short-lived, narrowly scoped credentials.** Replace permanent machine credentials, which include model keys where the vendor supports it, with short-lived ones with task-specific permissions. FBI PSA, 5 December 2026. GTIG, 30 October 2026. Stolen key.
- **Close the doors on AI apps and gateways.** Change default administrator credentials, finish installs, and keep settings endpoints behind a login. Amazon Threat Intelligence, as reported by The Hacker News on 16 November 2026. Stolen key.
- **Alert on the meter.** Unexpected spend or unusual usage is a signal, by identity and by service. Amazon Threat Intelligence. Add rate limits and a volume baseline on APIs, as the FBI advises, and apply the same idea to the allowance. Stolen key, Runaway agent.
- **Human approval before sensitive actions.** An internal AI tool that reads outside content such as email, invoices, or tickets should not start payments, change records, or change settings without a person approving. FBI PSA.
- **Triage before the model.** Group and deduplicate repeated events with fixed rules before any paid AI look, and cap how much context one investigation can grow. This is the fourth action above, applied to attack-speed volume. Reasoned.
- **Fund containment separately.** Where possible, automated revocation and isolation should not depend on the same allowance as AI investigation, and the fallback when that allowance is spent should be written down. Reasoned. Agentic Service Degradation.

## Takeaway

Before the next incident, be able to answer four questions in writing:

1. Which allowance does each agent spend, and does the critical service share it?
2. What stops an agent that loops or spends too fast: a per-agent token budget, a rate limit, a loop-depth ceiling?
3. Who is alerted when spend by one identity or one service jumps, and how far ahead of the cap?
4. What still runs, and who runs it, when the allowance is spent?

The list is vendor-neutral. It does not depend on which product you run.

## What a vendor cap does not do

Investigator products already sell a finite allowance. That shows the meter exists. A cap can stop an unbounded invoice. It does not, by itself, keep company chat from spending the month a critical service needs. That split is the fourth action.

The published meters are in [agentic-soc.md](agentic-soc.md).
