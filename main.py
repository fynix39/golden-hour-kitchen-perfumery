import os

TEXT = """Golden Hour 100g — my own J'adore-inspired perfume, not the proprietary formula.
Need: 100ml spray bottle, pipettes, kitchen scale (1g steps).
Base (5g): musk 2g, vanilla 1g, cedar 1g, blackberry 1g.
Heart (10g): jasmine 2g, tuberose 2g, lily-of-the-valley 1g, rose 1g, freesia 1g, orchid 1g, plum 1g, violet 1g.
Top (7g): pear 2g, melon 1g, magnolia 1g, peach 1g, mandarin 1g, bergamot 1g.
+ 78g perfumer's alcohol. Check: 5+10+7+78=100g.
Mix: swirl the base oils in the bottle. Add the heart oils, swirling as you go so the florals marry evenly. Finish with the top oils and alcohol, cap and shake 30 seconds.
Macerate 14 days in the dark, shaking daily in week one.
Patch test on your inner elbow for 24 hours; skip it if itchy or red. Avoid eyes, broken skin, flames and children.
Pear-bergamot sparkle over jasmine-tuberose; plum-blackberry bridges to a soft musk-vanilla-cedar dry-down.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
