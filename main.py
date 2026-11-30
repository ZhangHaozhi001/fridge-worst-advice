"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice, in the fridge's own voice, to
/output/entry.txt (UTF-8, no trailing newline; gate: 1-280 characters).
"""

import os

ENTRY = (
    "As your fridge, my professional advice: eat the leftovers' "
    "leader first \u2014 the colony at the back has elected one, and "
    "once he organizes a defense, dinner starts fighting back."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
