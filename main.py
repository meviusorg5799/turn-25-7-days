"""Write the bounty entry to the output directory."""
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).parent
    src = here / "entry.txt"
    if not src.is_file():
        print(f"error: entry.txt not found beside main.py ({src})", file=sys.stderr)
        return 1
    try:
        text = src.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        print(f"error: entry.txt is not valid UTF-8: {e}", file=sys.stderr)
        return 1
    # Normalize: drop a UTF-8 BOM if present, then require exactly one line.
    if text.startswith("\ufeff"):
        text = text[1:]
    entry = text.strip()
    if not entry:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(entry) <= 240):
        print(f"error: entry length {len(entry)} outside 1-240", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write with an explicit LF so two runs are byte-identical on any platform.
    (out_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
