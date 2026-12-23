#!/usr/bin/env python3
import argparse
import os

TEXT = "3:07 a.m., inside your pillowcase, I bit the mole on your neck. Five stars, would haunt again."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()
    assert TEXT.isascii(), "text must be ASCII"
    assert "  " not in TEXT, "no double spaces"
    assert "\n" not in TEXT, "one line only"
    assert len(TEXT) <= 100, len(TEXT)
    parent = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(parent, exist_ok=True)
    with open(args.output, "w", encoding="ascii", newline="\n") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
