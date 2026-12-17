"""Write one umbrella-voiced excuse to the make.fun output file."""

import os
from pathlib import Path


LINE = (
    "I wasn't missing, I was in witness protection under the passenger "
    "seat \u2014 last rain you opened me indoors, snapped three ribs in a "
    "revolving door, then blamed me for seven years of bad luck you "
    "earned yourself."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
