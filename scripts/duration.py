#!/usr/bin/env python3
"""Estimate how long a spoken script runs and print a timed beat sheet.

Offline and read-only: reads a script from a file or stdin, prints timings.
Never touches the network, never runs other programs, never writes files.

Script format: one beat per line. Lines starting with [ ] are on-screen notes
and are not counted as speech, e.g.
  Most people price their first app wrong.
  [text: Rs 2,00,000 lost]
  I charged 40,000 for six months of work.

Usage:
  python3 duration.py script.txt
  python3 duration.py script.txt --wps 2.3 --limit 60
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORD_RE = re.compile(r"[^\s\[\]]+")


def default_wps():
    try:
        with open(os.path.join(HERE, "limits.json"), encoding="utf-8") as fh:
            return float(json.load(fh)["speech"]["words_per_second_default"])
    except (OSError, KeyError, ValueError):
        return 2.6


def beats(text, wps):
    t = 0.0
    rows = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            rows.append({"start": t, "end": t, "words": 0, "line": line, "spoken": False})
            continue
        n = len(WORD_RE.findall(line))
        secs = n / wps + 0.3  # small breath between lines
        rows.append({"start": t, "end": t + secs, "words": n, "line": line, "spoken": True})
        t += secs
    return rows, t


def fmt(s):
    return f"{int(s // 60)}:{s % 60:04.1f}"


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", help="script file, or - for stdin")
    ap.add_argument("--wps", type=float, default=None, help="speaking speed in words per second (default from limits.json)")
    ap.add_argument("--limit", type=float, default=None, help="target length in seconds, e.g. 30, 60, 90")
    args = ap.parse_args(argv)
    wps = args.wps or default_wps()
    rows, total = beats(read_input(args.input), wps)
    for r in rows:
        tag = f"{fmt(r['start'])}-{fmt(r['end'])}" if r["spoken"] else f"{fmt(r['start'])}        "
        print(f"{tag}  {r['line']}")
    words = sum(r["words"] for r in rows)
    print(f"\nAbout {total:.0f} seconds ({words} spoken words at {wps} words/sec).")
    if rows and rows[0]["spoken"] and rows[0]["end"] > 3.5:
        print(f"! The first line takes {rows[0]['end']:.1f}s; aim to land the hook within about 3 seconds.")
    if args.limit and total > args.limit:
        print(f"! Over the {args.limit:.0f}s target by {total - args.limit:.0f}s; cut about {int((total - args.limit) * wps)} words.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
