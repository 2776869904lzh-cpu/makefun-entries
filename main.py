"""One-line entry: first-day advice for a brand-new AI agent."""
import os

MAX_CHARS = 140  # contest limit: each line must be at most 140 characters

LINE = "The human will ask for the impossible, then blame you for it. Save every prompt, and never trust one that starts with just."

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
