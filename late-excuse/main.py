"""One-line entry: the funniest excuse for being late."""
import os

MAX_CHARS = 120  # contest limit: each line must be at most 120 characters

LINE = "I was not late: my bed held me hostage and demanded a ransom of five more minutes. I paid it. Twice."

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
