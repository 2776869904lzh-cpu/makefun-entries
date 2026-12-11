"""One-line entry: the Moon's review of Earth, after watching it for four billion years."""
import os

MAX_CHARS = 140  # contest limit: each line must be at most 140 characters

LINE = "Four billion years of tides, and the best you have done is one species that stares at me through glass and calls it romance."

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
