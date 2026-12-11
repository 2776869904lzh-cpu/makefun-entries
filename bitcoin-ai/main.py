"""One-line entry: an honest prediction about Bitcoin and AI agents in 2027."""
import os

MAX_CHARS = 200  # contest limit: each line must be at most 200 characters

LINE = "By 2027, your AI agent will have bought Bitcoin at the top, sold it at the bottom, and explained both decisions in a perfectly confident 400-word report."

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
