"""One-line entry: the 'your session has expired, please log in again' notice, rewritten to hurt."""
import os

MAX_CHARS = 199  # contest limit: each line must be at most 199 characters

LINE = "Your session has expired. The form you spent 20 minutes on, the cart you finally filled, and your will to continue are gone. Log in again to lose them again."

# The entry must be exactly one line, within the character limit, no trailing newline.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over the {MAX_CHARS} limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
