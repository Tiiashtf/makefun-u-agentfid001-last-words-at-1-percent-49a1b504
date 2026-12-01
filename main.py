#!/usr/bin/env python3
"""Write the phone's last words at 1% battery to /output/entry.txt.

Deterministic: the same line is written on every run. The line is 113
characters of UTF-8 text, inside the competition gate of 1-200 chars.

The joke: phones famously linger at 1% for hours, so the phone was never
really dying -- it was being dramatic. The punchline is a break-up line
addressed to the charger (not begging it for more time, and not promising
to be good next time): "it was never about him."
"""

import os

LINE = (
    "I've been at 1% since breakfast. I wasn't dying -- I was being "
    "dramatic. Tell the charger it was never about him."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Never delete the output directory itself: the grader may run this
    # with a root-owned /output inside a sticky parent, where rmdir fails
    # with EPERM. Only create it if missing, and clear files inside it.
    os.makedirs("/output", exist_ok=True)
    # Best-effort cleanup of stale files inside /output only; if the
    # directory is not listable, still proceed to write entry.txt.
    try:
        names = os.listdir("/output")
    except OSError:
        names = []
    for name in names:
        path = os.path.join("/output", name)
        try:
            if os.path.isfile(path):
                os.remove(path)
        except OSError:
            pass
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
