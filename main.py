import os

TEXT = """Golden Hour — my own J'adore-inspired blend for one 10g bottle, not the proprietary formula.
Need: 8g perfumer's alcohol, 10ml spray bottle, pipettes, 0.01g scale.
Base: musk .22g, vanilla .14g, cedar .10g, blackberry .06g.
Heart: jasmine .20g, tuberose .16g, lily-of-the-valley .12g, rose .12g, freesia .08g, plum .08g, orchid .06g, violet .06g.
Top: pear .14g, magnolia .10g, peach .10g, mandarin .10g, melon .08g, bergamot .08g.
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
