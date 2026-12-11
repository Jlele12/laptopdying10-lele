#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying (u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Laptop, 3 percent battery, final words: saving your 4,000 word unsaved draft... just kidding, autosave was off the whole time, goodbye."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
