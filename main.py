#!/usr/bin/env python3
"""Write a single one-liner joke to the make.fun output file.

The competition gate is /output/entry.txt containing 1-200 characters.
The output directory can be overridden with MAKEFUN_OUTPUT_DIR (used
for local testing); otherwise /output is used.
"""

import os
import sys
import tempfile
from pathlib import Path

LINE = (
    "I set my phone to Do Not Disturb to focus, then kept checking "
    "whether anyone was disturbed by my silence."
)
MAX_CHARS = 200


def validate(text: str) -> None:
    """Raise ValueError unless text is a clean single-line entry."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )


def main() -> int:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Write atomically via a temp file in the same directory so a
    # crash mid-write can never leave a truncated entry behind.
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp:
            tmp.write(LINE)
        os.replace(tmp_name, entry_path)
        # mkstemp creates the temp file mode 0600 and the rename keeps
        # that mode; the grader reads /output as another user, so the
        # entry must be world-readable (0644).
        os.chmod(entry_path, 0o644)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise

    # Read back and re-validate exactly what landed on disk.
    written = entry_path.read_text(encoding="utf-8")
    validate(written)
    if written != LINE:
        raise ValueError("read-back does not match the intended line")

    print(f"Wrote {len(written)} characters to {entry_path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
