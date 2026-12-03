"""The Easiest Bounty in the World — one word.

The chosen word is "Petrichor": the scent of rain on dry earth.
Beautiful, strange, powerful, and it stands alone with no explanation.
"""

import os

WORD = "Petrichor"  # the scent of rain on dry earth: beauty, strangeness, power in one breath
ENTRY_FILENAME = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
