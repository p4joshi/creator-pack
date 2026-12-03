#!/usr/bin/env python3
"""Make drafted text read like a person typed it, and flag stock phrases.

Offline: reads text from a file or stdin. Prints the cleaned text to stdout
(and a list of flags to stderr). Writes a file only if you pass --out.
Never touches the network and never runs other programs.

Usage:
  python3 humanize.py draft.txt
  python3 humanize.py draft.txt --out clean.txt
  python3 humanize.py draft.txt --flags-only

What it changes automatically (safe, mechanical fixes):
  - removes zero-width and other invisible characters
  - non-breaking spaces -> normal spaces
  - em dashes -> comma or full stop; en dashes -> hyphen
  - curly quotes -> straight quotes; the single ellipsis character -> three dots
What it only flags (needs a human rewrite, because meaning matters):
  - stock phrases that make writing sound generated or corporate
"""
import argparse
import re
import sys

INVISIBLE = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff\u00ad"), None)
REPLACE = {
    "\u00a0": " ", "\u202f": " ",
    "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
    "\u2026": "...", "\u2013": "-",
}
STOCK_PHRASES = [
    "in today's fast-paced world", "in today's digital age", "it's important to note",
    "it is worth noting", "let's dive in", "let's dive into", "dive deep", "delve",
    "unlock the power", "unleash", "game-changer", "game changer", "elevate your",
    "navigate the complexities", "in the realm of", "a testament to", "seamlessly",
    "embark on a journey", "harness the power", "revolutionize", "take it to the next level",
    "whether you're a beginner or", "look no further", "in conclusion", "furthermore",
    "moreover", "tapestry", "landscape of", "ever-evolving", "cutting-edge", "robust",
    "here's the thing", "but here's the kicker", "and that's not all", "picture this",
    "buckle up", "without further ado", "it's not just", "not only", "at the end of the day",
]


def fix_dashes(text):
    # An em dash becomes a comma. Re-read the line afterwards: sometimes a full stop reads better.
    text = re.sub(r"\s*\u2014\s*", ", ", text)
    return text


def humanize(text):
    text = text.translate(INVISIBLE)
    for a, b in REPLACE.items():
        text = text.replace(a, b)
    text = fix_dashes(text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r" +([,.!?])", r"\1", text)
    return text


def flags(text):
    low = text.lower().replace("\u2019", "'")
    found = []
    for p in STOCK_PHRASES:
        for m in re.finditer(r"\b" + re.escape(p) + r"\b", low):
            line = low.count("\n", 0, m.start()) + 1
            found.append((line, p))
    excl = text.count("!")
    if excl > 3:
        found.append((0, f"{excl} exclamation marks; one is usually plenty"))
    emoji = len(re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27bf]", text))
    if emoji > 6:
        found.append((0, f"{emoji} emoji; heavy emoji use can read as templated"))
    return sorted(found)


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", help="text file, or - for stdin")
    ap.add_argument("--out", help="optional path to write the cleaned text to")
    ap.add_argument("--flags-only", action="store_true", help="only list flags, do not print cleaned text")
    args = ap.parse_args(argv)

    raw = read_input(args.input)
    clean = humanize(raw)
    found = flags(clean)
    if not args.flags_only:
        if args.out:
            with open(args.out, "w", encoding="utf-8") as fh:
                fh.write(clean)
        else:
            sys.stdout.write(clean)
            if not clean.endswith("\n"):
                sys.stdout.write("\n")
    stream = sys.stdout if args.flags_only else sys.stderr
    if found:
        print(f"{len(found)} thing(s) to rewrite by hand:", file=stream)
        for line, p in found:
            where = f"line {line}: " if line else ""
            print(f"  - {where}{p}", file=stream)
    else:
        print("No stock phrases flagged.", file=stream)
    return 0


if __name__ == "__main__":
    sys.exit(main())
