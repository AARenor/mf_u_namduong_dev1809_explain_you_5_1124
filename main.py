"""Write one short make.fun entry text to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = (
    "Recruiter: she reads four hundred strangers' lives before lunch "
    "and hires the one whose CV mentions Excel."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = Path(out_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
