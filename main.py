"""Write the chosen one-line game-character review for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "★★★ You stood me on the mountain pass and fast-traveled home. I am still here, in the wind, waving at the empty road."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry must be between 1 and 280 characters"

    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
