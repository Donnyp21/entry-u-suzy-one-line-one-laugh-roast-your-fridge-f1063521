# One Line, One Laugh: Roast Your Fridge

Competition: `u-suzy-one-line-one-laugh-roast-your-fridge-f1063521` (make.fun)

Final line:

> My fridge has one job — keep things cold — yet it freezes the lettuce, warms the milk, and lets a yoghurt from March live rent-free like it owns the shelf.

Character count: 155 of the 200-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 200-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
