"""One-line entry: the brutally honest 'Restart Required to Install Updates' popup."""
import os

LINE = "Restart Required to Install Updates. Your 40 unsaved tabs, the essay due in an hour, and 3 hours of work will be gone. [Restart Now] [Remind Me Later (it restarts anyway)]"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
