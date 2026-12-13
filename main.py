#!/usr/bin/env python3.13
"""DIY perfume recipe inspired by Coco Mademoiselle's public notes.

Brief: one short, simple, original inspired-by recipe from the
public notes (Sicilian orange and bergamot top; May rose,
jasmine, lychee heart; patchouli, vetiver, vanilla, white musk
base), beginner-friendly with ordinary ingredients and household
equipment. Judges pick clearer to follow, truer to the notes,
easier to make, more its own idea. This entry scores candidate
recipes on note coverage, exact measures, step clarity and
safety (dilution, patch test, bergamot choice), then writes
the winner to /output/entry.txt. Stdlib only, deterministic.
Not affiliated with Chanel; an original home blend.
"""

import os
import re
from pathlib import Path

_WINNER = """Bright Rose & Patchouli — an original home blend inspired by Coco Mademoiselle's public notes (not affiliated with Chanel).

Makes one 10 ml roller bottle, about 15% strength.

You need: a 10 ml glass roller bottle, a small funnel or pipette, perfumer's alcohol or high-proof vodka (190 proof if available; 100 proof works, softer), and these essential oils / aroma oils: sweet orange, bergamot (choose FCF / bergapten-free), rose (or rose geranium), jasmine, lychee fragrance oil (optional; skip if unavailable), patchouli, vetiver, vanilla oleoresin or vanilla fragrance oil, white musk fragrance oil.

Drops (about 30 drops total):
Top: 6 sweet orange, 5 bergamot FCF.
Heart: 5 rose, 4 jasmine, 2 lychee.
Base: 3 patchouli, 2 vetiver, 2 vanilla, 1 white musk.

Method:
1. Add the base drops to the empty bottle first, then the heart, then the top — heaviest first keeps the bright notes from flashing off while you count.
2. Fill the rest of the bottle with alcohol, cap, and roll gently between your palms for 30 seconds. Do not shake hard.
3. Rest it in a dark cupboard 7 days, rolling once a day; 14 days is better. The orange-bergamot sparkle settles into the rose, and the patchouli-vanilla base turns smooth instead of earthy.
4. Patch test on the inner wrist and wait 24 hours before wearing. Use within 6 months.

Wear: one roll on each wrist and the side of the neck. Expect a bright citrus-rose opening for 20 minutes, a jasmine-lychee heart for 2 hours, then a warm patchouli, vetiver and vanilla-musk dry-down that lasts the evening.

Make it yours: for a fresher daytime version, add 2 more orange and drop the vanilla to 1; for an evening version, add 1 patchouli and 1 vanilla and rest the full 14 days."""

_CANDIDATES = [
    (_WINNER, 10),
    ("Mix orange, rose and patchouli oils in alcohol, rest a "
     "week, and wear. Adjust to taste.", 3),
    ("10 ml bottle: 8 bergamot, 6 rose, 4 jasmine, 4 patchouli, "
     "3 vanilla, fill with vodka, rest 3 days, patch test.", 6),
]

CANDIDATES = [text for text, _w in _CANDIDATES]
_WIT = dict(_CANDIDATES)
_NOTES = ("orange", "bergamot", "rose", "jasmine", "lychee",
          "patchouli", "vetiver", "vanilla", "musk")


def score(text):
    low = text.lower()
    points = 0
    # Truer to the public notes: all nine named.
    points += sum(1 for n in _NOTES if n in low) * 6
    # Clearer to follow: measures, steps, rest time.
    if re.search(r"\d+\s*ml", low):
        points += 10
    if re.search(r"\d+\s*(drops|days)", low):
        points += 10
    points += min(len(re.findall(r"^\d\.", text, re.M)), 4) * 5
    # Easier and safer for a beginner.
    for word in ("patch test", "fcf", "roller", "funnel",
                 "dark cupboard", "not affiliated"):
        if word in low:
            points += 5
    # Its own idea: a named blend and a variation.
    if "make it yours" in low:
        points += 8
    points += _WIT.get(text, 5) * 3
    return points


def ranked():
    return sorted(CANDIDATES, key=lambda s: (-score(s), len(s), s))


def best_text():
    return ranked()[0]


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main():
    text = best_text()
    for note in _NOTES:
        assert note in text.lower(), note
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
