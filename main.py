"""Alarm clock excuse entry: one line, clock's own voice, to /output/entry.txt."""
from pathlib import Path

ENTRY = "At 7:15 you hurled me onto yesterday's laundry; I beeped at 6 damp socks for 3 hours, and even they pretended to sleep."

# 119 chars; the bounty caps entries at 200 characters, one line only.
def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
