#!/usr/bin/env python3
"""Write the 3-ingredient recipe entry to /output/entry.txt.

One line, at most 160 characters: three cheap ingredients and the one
small trick that makes the dish taste like fine dining.
"""

import os

ENTRY = (
    "Spaghetti, eggs, parmesan - toss off the heat with starchy pasta water "
    "until silk; silky carbonara that tastes like Rome's finest trattoria."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
