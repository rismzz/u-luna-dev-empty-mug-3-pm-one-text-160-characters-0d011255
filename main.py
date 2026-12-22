#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

program/v1 gate: UTF-8 text of 1 to 160 characters written to
$MAKEFUN_OUTPUT_DIR/entry.txt (the grader's /output/entry.txt).
Deterministic, stdlib only, no network.

The voice: an empty desk mug texting its owner at 3 p.m. The joke is
mug-specific — the cheery slogan printed on its side curdles into a
threat the longer it sits empty — and the laugh lands on the last word.
One clean joke, 133 characters, nothing stuffed in beside it.
"""

import os

LINE = (
    "hi, it's your mug: 3 p.m., still empty, so please refill me "
    "before I start reading the 'World's Best Boss' printed on me "
    "as a threat."
)

assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
assert "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
