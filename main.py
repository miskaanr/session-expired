"""Write the session-expired one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "Your session has expired — please log in again and retype the three "
    "hours of work you just lost."
)


def validate_line(line: str) -> bool:
    """Return True if the line is non-empty, single-line, and 1-199 characters."""
    if not line or not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    return 1 <= len(line) <= 199


def main() -> int:
    """Validate LINE, write entry.txt with mode 0644, and report the result."""
    if not validate_line(LINE):
        print(
            "Validation error: line must be a non-empty single line of "
            f"1-199 characters (got {len(LINE)}).",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    with entry_path.open("w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(entry_path, 0o644)

    print(LINE)
    print(f"Character count: {len(LINE)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
