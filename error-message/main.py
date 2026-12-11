"""One-line entry: the funniest error message for a real-life problem, with a realistic error code."""
import os

MAX_WORDS = 25  # contest limit: one sentence of at most 25 words

LINE = "ERROR 0x00000409: Printer not found. It is sitting right there. It knows. It simply refuses to participate in your deadline."

# The entry must be exactly one line, within the word limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE.split()) <= MAX_WORDS, f"entry is {len(LINE.split())} words, over the {MAX_WORDS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
