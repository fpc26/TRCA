# Agentic Offensive Frameworks

An **Agentic Offensive Framework (AoF)** is software that uses AI agents, driven by a large language model, to carry out stages of an intrusion with little human input, from reconnaissance to data theft. Many began as penetration-testing tools. The term is used by Google Threat Intelligence Group (GTIG) in its 30 October 2026 report, and by Elastic Security as the name of a detection rule.

This page is a reading aid. It names the frameworks that public reports name, says what those reports say, and says where they meet the four classes. It is not a guide to any framework. It has no setup steps, no prompts or configurations, and no indicator lists. The FBI and the vendors publish those, and the links are below.

## Why an AoF belongs in this record

1. **An AoF needs a model, and a model is a meter.** The FBI says ARTEX has no model of its own and calls external large language model (LLM) providers. Whose allowance that spends is the TRCA question. The reports reviewed here say little about who pays for the model calls. Where one does, it is stolen keys (item 2).
2. **Stolen key.** Amazon Threat Intelligence, reported by The Hacker News on 16 November 2026, captured records from agents that were hunting internet-exposed AI apps for provider keys, and that used the stolen keys to run the models behind the search. Amazon has moderate confidence the agents ran on ARTEX. It says it cannot verify the outcomes the agents reported. No invoice and no named victim is shown, so this is context here and not a case on [the evidence page](public-evidence.md).
3. **Speed on the defender's side.** GTIG describes intrusions "at machine speed." The FBI's 5 December 2026 public service announcement (PSA) tells defenders to set core containment to run automatically. Automated response that calls a model sits on an allowance. That is where [Agentic Service Degradation](sub-attacks.md#agentic-service-degradation) would come in. It is a reasoned extension, not a published case. See [agentic-soc.md](agentic-soc.md).

## Frameworks named in public reports

| Framework | What the source says | Source |
|---|---|---|
| ARTEX | An autonomous, multi-agent, LLM-driven penetration-testing platform written in Go. GTIG says it splits the attack lifecycle across six specialized sub-agents and uses frontier and open-source model APIs. The FBI says it has been used since at least August 2026, that its original GitHub repository was removed on 8 October 2026, and that it persists through forks, archived copies, and a commercial edition. | FBI FLASH, 13 November 2026. GTIG, 30 October 2026. |
| ScopeWeaver | A community fork of ARTEX, called a localized variation. | GTIG, 30 October 2026. |
| ARTEX PRO | The commercial edition of ARTEX. | FBI FLASH. GTIG. |
| PentAGI | An autonomous offensive framework from VXControl, in open-source and commercial editions. The user describes a target and a goal, and a team of agents breaks the work into steps and runs them in sandboxes. It supports more than a dozen cloud and local model backends. GTIG says most observed use stopped at asset mapping or scanning, and some operations went on to intrusions. | GTIG, 30 October 2026. |
| HexStrike | Named by GTIG, with ARTEX and CAIRN, among open-source agentic pentesting frameworks abused in incident response engagements. Nothing further is taken from that report here. | GTIG, 30 October 2026. |
| CAIRN | Named by GTIG in the same sentence as HexStrike. Nothing further is taken from that report here. | GTIG, 30 October 2026. |

The list is what the sources name, not a census. Other frameworks and custom harnesses exist, and GTIG says so.

## What the reports show, and what they do not

- They show AoFs in real intrusions, at speed, and the FBI's call to automate the response.
- They show an AoF-linked hunt for model keys (item 2 above), with the limits Amazon states.
- They do not show an AoF, or anyone, spending a defender's AI investigator allowance. No public case of Agentic Service Degradation exists, and this page does not claim one.
- **Takeaway.** Treat AoF-speed alert volume as load on your own AI allowance. Before a campaign, know how many alerts your automated triage can pay for, set a token budget for it, and group repeated events before any paid AI look. The actions are in [controls.md](controls.md).
- A report that names no meter, bill, quota, or spent allowance is scored 0 of 4. The FBI's 13 November FLASH and 5 December PSA are both 0 of 4 in [trade-winds.md](trade-winds.md).

## Indicators and defense

Read the primary sources, which are kept current and carry the caveats:

- FBI PSA I-120526-PSA, 5 December 2026, and FBI FLASH-20261113-001, 13 November 2026. The FBI warns that user agents can be changed after reconnaissance or made to look like a company tool, so a user-agent match is a lead and not a verdict.
- GTIG, 30 October 2026, with five defensive layers: protect control planes, restrict identities and keys, harden configurations, protect applications, and detect behavioral and volume change.

The actions that touch the meter are in [controls.md](controls.md).

Sources are in [references.md](references.md).
