#!/usr/bin/env python3
"""Render timeline/README.md from timeline/events.json.

timeline/events.json is the data. Add an event there, in the same change that
adds it to docs/trade-winds.md or docs/public-evidence.md, then run this script
from the repository root:

    python3 scripts/build-timeline.py

timeline/index.html reads events.json in the browser and needs no build step.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVENTS = ROOT / "timeline" / "events.json"
README = ROOT / "timeline" / "README.md"


def render(events, header):
    out = [header.rstrip("\n"), ""]
    year = None
    for event in sorted(events, key=lambda e: e["sort"]):
        if event["sort"][:4] != year:
            year = event["sort"][:4]
            out += [f"## {year}", ""]
        classes = ", ".join(event["classes"]) or "None of the four classes"
        # Stops are printed without a kind word, as in the existing chronology.
        kind = "" if event["kind"] == "stop" else event["kind"].capitalize() + ". "
        out += [
            f"### {event['when']} — {event['title']}",
            "",
            f"{kind}{event['found']} of 4. {classes}.",
            "",
            event["text"],
            "",
        ]
        if event["url"]:
            out += [f"[Source]({event['url']})", ""]
    return "\n".join(out)


def main():
    events = json.loads(EVENTS.read_text(encoding="utf-8"))["events"]
    current = README.read_text(encoding="utf-8")
    header = current.split("\n## ", 1)[0] + "\n"
    README.write_text(render(events, header), encoding="utf-8")


if __name__ == "__main__":
    main()
