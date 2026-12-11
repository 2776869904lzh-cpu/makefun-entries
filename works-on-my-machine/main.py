"""One-line entry: the excuse for why it works on your machine but not in production."""
import os

MAX_CHARS = 200  # contest limit: each line must be at most 200 characters

LINE = "It works on my machine because my machine has three years of undocumented fixes, a config file I wrote at 2 a.m., and a folder named do_not_delete_final_v2_REAL."

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
