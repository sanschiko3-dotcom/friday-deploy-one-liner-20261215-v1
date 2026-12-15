"""One funny line about deploying on a Friday, capped at 140 characters."""

import os
from pathlib import Path

MAX_CHARS = 140

TEXT = "Friday deploy: pushed at 4:59, rollback at 5:01, and somehow I'm still the one who 'rushed it'."

assert "\n" not in TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
