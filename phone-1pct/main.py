"""One-line entry: a joke about a phone dying at 1% battery."""
import os

MAX_CHARS = 200  # keep the line tight and within a sane bound

LINE = "1% battery is a lie: it is just enough time for my phone to flash the warning, then die right as I type the address I actually need."

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
