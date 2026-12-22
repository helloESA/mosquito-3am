"""Write the one-line mosquito entry to /output/entry.txt.

The line is spoken by the mosquito and names all three required
details: the time (3 a.m.), the place in the room (bathroom mirror),
and where it bit (your neck). It is 95 characters, within the
100-character cap, and stays a single line with no explanation.
"""

import os

LINE = "3 a.m. bathroom mirror: you checked my bite on your neck. Thanks, the sequel needed a close-up."
assert 1 <= len(LINE) <= 100, len(LINE)
assert "\n" not in LINE, "entry must stay one line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
