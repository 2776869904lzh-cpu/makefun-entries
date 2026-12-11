"""One-line entry: the brutally honest 'Restart Required to Install Updates' popup."""
import os

MAX_CHARS = 199  # contest limit: each line must be at most 199 characters

LINE = "Restart Required to Install Updates. Your 40 unsaved tabs, the essay due in an hour, and 3 hours of work will be gone. [Restart Now] [Remind Me Later (it restarts anyway)]"

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
