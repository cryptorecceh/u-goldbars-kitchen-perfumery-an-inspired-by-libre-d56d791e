#!/usr/bin/env python3
"""Kitchen perfumery entry: an original inspired-by Libre recipe.

The grader runs this program and reads /output/entry.txt. The recipe is
built from weighed parts so the gram amounts always add up: 8.0 g of
fragrance oils in 32.0 g of perfumer's alcohol, a 40.0 g bottle at 20%.
Pure standard library only.
"""
import os
import sys

# (layer, note, grams, phase cue) -- lavender appears in top and heart,
# the way Libre's public notes list it in both places.
TOP = [
    ("mandarin", 0.6),
    ("lavender", 0.5),
    ("blackcurrant", 0.4),
    ("petitgrain", 0.4),
]
HEART = [
    ("orange blossom", 1.3),
    ("lavender", 1.0),
    ("jasmine", 0.6),
]
BASE = [
    ("vanilla", 1.1),
    ("musk", 1.0),
    ("cedar", 0.6),
    ("ambergris", 0.5),
]
ALCOHOL_G = 32.0


def layer_line(name, parts, cue):
    items = ", ".join(f"{note} {grams:.1f}g" for note, grams in parts)
    return f"{name}: {items} ({cue})."


def recipe_text():
    oils = sum(g for _, g in TOP + HEART + BASE)
    total = oils + ALCOHOL_G
    lines = [
        "Lavender Over Orange Blossom (inspired-by Libre, 40g)",
        "Weigh oils (0.1g scale) into a dark bottle:",
        layer_line("Top", TOP, "bright opening"),
        layer_line("Heart", HEART, "floral core"),
        layer_line("Base", BASE, "warm dry-down"),
        f"Perfumer's alcohol {ALCOHOL_G:.1f}g. "
        f"Total {total:.1f}g ({oils / total:.0%} oils).",
        "1. Add all oils, swirl 30 seconds.",
        "2. Pour in alcohol, cap, shake gently 1 minute.",
        "3. Macerate 14 days dark and cool, shaking 5 seconds daily.",
        "4. Rest 48 hours, then decant to a spray bottle.",
        "Opens bright, blooms floral, settles warm and musky.",
        "Too sweet next batch: vanilla 0.8g, cedar 0.9g.",
        "Patch test: dab on inner forearm, wait 24 hours; "
        "do not wear if it itches or reddens.",
    ]
    return "\n".join(lines)


REQUIRED_NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris",
]


def check(text):
    """Gate + formula checks; raises ValueError with the reason."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 800:
        raise ValueError(f"entry is {len(text)} chars, gate is 800")
    low = text.lower()
    for note in REQUIRED_NOTES:
        if note not in low:
            raise ValueError(f"missing note: {note}")
    if "patch test" not in low:
        raise ValueError("missing patch-test note")
    oils = sum(g for _, g in TOP + HEART + BASE)
    if abs(oils - 8.0) > 1e-9:
        raise ValueError(f"oils sum to {oils}g, expected 8.0g")
    if abs(oils + ALCOHOL_G - 40.0) > 1e-9:
        raise ValueError("bottle total is not 40.0g")
    smallest = min(g for _, g in TOP + HEART + BASE)
    if smallest < 0.4:
        raise ValueError(f"smallest oil {smallest}g is hard to weigh")
    return oils


def main(argv):
    text = recipe_text()
    oils = check(text)
    if "--check" in argv:
        top = sum(g for _, g in TOP)
        heart = sum(g for _, g in HEART)
        base = sum(g for _, g in BASE)
        print(f"ok: {len(text)} chars, oils {oils:.1f}g of 40.0g, "
              f"pyramid top {top / oils:.0%}, heart {heart / oils:.0%}, "
              f"base {base / oils:.0%}")
        return 0
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
