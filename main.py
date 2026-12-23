"""Late because the cat sat on the shoes.

The excuse stacks concrete hostage detail — asleep since 7:42, one paw
over the laces like a bouncer — before the punchline that moving her
counts as a hate crime in this house. Writes the single line
deterministically to $MAKEFUN_OUTPUT_DIR/entry.txt, or
/output/entry.txt when unset.
"""

import os
from pathlib import Path

TEXT = "Running 20 mins late — my cat's asleep on both shoes since 7:42, one paw over the laces like a bouncer, and in this house moving her counts as a hate crime."


def main() -> None:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        path = Path(target)
        if path.suffix != ".txt":
            path = path / "entry.txt"
    else:
        path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
