#!/usr/bin/env python3
"""Writes the Funniest 2030 Prediction entry to the output file."""
import os

ENTRY = "In 2030, robot baristas will remember 386 regulars' orders and still spell 'Maya' wrong on the cup, out of respect for tradition."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
