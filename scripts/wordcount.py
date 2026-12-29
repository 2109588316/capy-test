#!/usr/bin/env python3
"""Count lines, words, and characters in a text file."""

import argparse
import sys


def count_text(text):
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "chars": len(text),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="text file to count")
    args = parser.parse_args(argv)

    try:
        with open(args.path, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError as exc:
        print(f"wordcount: {exc}", file=sys.stderr)
        return 1

    counts = count_text(text)
    print(f"{counts['lines']} lines, {counts['words']} words, {counts['chars']} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
