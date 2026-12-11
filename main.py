"""One-line entry: the 'your session has expired, please log in again' notice, rewritten to hurt."""
import os

LINE = "Your session has expired. The form you spent 20 minutes on, the cart you finally filled, and your will to continue are gone. Log in again to lose them again."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
