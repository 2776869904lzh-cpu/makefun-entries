"""One-line entry: a joke about robots quietly taking over everyday life."""
import os

MAX_CHARS = 200  # keep the line tight and within a sane bound

LINE = "The robots did not take over with lasers. They took over by learning my coffee order, my schedule, and exactly how long I pretend to read the terms and conditions."

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
