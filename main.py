#!/usr/bin/env python3
"""Writes the honest restart-required popup line to /output/entry.txt."""

import os

LINE = "Restart required. Your 40 unsaved tabs, the 2 a.m. draft, and the form you filled in twice will all die now \u2014 so Windows can add a weather widget nobody asked for."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
