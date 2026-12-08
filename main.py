#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula (one text, <=280 chars) to /output/entry.txt.
Deterministic: same output on every run. Stdlib only, no network.
"""

import os

FORMULA = (
    "HOOK 0-2s: alarm 06:00 + balance moved \u2014 "
    "'My AI farmed while I slept. What broke?' "
    "CAPTIONS: word-by-word bold white, low, "
    "yellow $/times = proof. "
    "BEATS: 02:00/03:30/05:00 moves, 20s re-hook: failure, "
    "28s payoff + 'tomorrow?' loop. "
    "TOOLS: Veo, ElevenLabs, CapCut auto-captions."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
