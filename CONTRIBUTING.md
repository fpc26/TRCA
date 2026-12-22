# Contributing

This repository is an awareness definition, not a lab.

## Welcome

- Clearer plain language
- Additional public citations (vendor docs, standards, peer-reviewed papers)
- Mappings to new official OWASP or MITRE IDs when they exist
- Translations of the definition, with the English name **TRCA** kept stable

## Not welcome

- Exploit steps, prompts designed to burn tokens, or tooling to torch a meter
- Invented incident reports
- Claims that TRCA is already an official OWASP or MITRE ID
- Operational detail about an agentic offensive framework: setup or run instructions, prompts or configurations for running one, or copies of the indicator lists the FBI and vendors already publish. Link the source instead.

## Filing a public item

Add a dated public item to `docs/trade-winds.md` or `docs/public-evidence.md`. Date, source, and what happened, in one sentence. Name every class that fits, in full, or none. One story stays one entry. A second outlet is another citation, not another event. A report about an agentic offensive framework is scored the same way. If it names no meter, no bill, no quota, and no spent allowance, it is 0 of 4. If the case is already written, link `docs/public-evidence.md` from the trade-wind entry.

## Voice

Write so any cyber defender can use the page: security researchers, security engineers, application developers, and the people who run an agentic defense. Use the four class names in full. Prefer “own key, own monthly limit” over a new metaphor.

## Publishing

Do not enable GitHub Pages for this repository. The chronology on GitHub is [timeline/README.md](timeline/README.md). `timeline/events.json` is its data. When you file an item, add its event to `events.json` in the same change, then run `python3 scripts/build-timeline.py` from the repository root to regenerate `timeline/README.md`. `timeline/index.html` reads `events.json` in the browser and needs no build step. Do not edit `timeline/README.md` or `timeline/index.html` by hand.

## How to propose a framework mapping

Open an issue or pull request that cites the official page and quotes the gap in one paragraph. Do not assign unofficial IDs that look official.
