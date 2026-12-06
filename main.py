"""Write a one-line forecast of the 2027 economic crisis."""

import os
from pathlib import Path

LINE = (
    "In the 2027 crisis, a Toledo grocer tapes 'EGGS $19, LIMIT 1' over "
    "bare shelves as 214 laid-off drivers queue for one warehouse job."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise ValueError("forecast must be one line of 1 to 140 characters")
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
