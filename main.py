"""Entry for make.fun competition u-suzy-one-line-one-laugh-roast-your-fridge-f1063521
(One Line, One Laugh: Roast Your Fridge).

Writes exactly one line roasting a fridge (at most 200 characters, per
RULES.txt) to <output_dir>/entry.txt. Deterministic: no network, no randomness.
"""

import os

# Construction: open with the fridge's ONE job, then list its failures in
# threes -- frozen lettuce, warm milk -- and close on the squatter yoghurt
# from March living rent-free "like it owns the shelf".
# REVISION (v2): v1 mocked only the hum and the old yoghurt; v2 attacks the
# fridge's core competence with concrete failures first, so the yoghurt
# punchline lands as the third and worst offence.
LINE = "My fridge has one job \u2014 keep things cold \u2014 yet it freezes the lettuce, warms the milk, and lets a yoghurt from March live rent-free like it owns the shelf."

MAX_CHARS = 200


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
