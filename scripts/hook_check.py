#!/usr/bin/env python3
"""Score opening hooks for short-form video (Reels, Shorts) on simple, explainable rules.

Offline and read-only: reads text from a file or stdin, prints a report. Never
touches the network, never runs other programs, never writes files.

Usage:
  python3 hook_check.py hooks.txt            # one hook per line
  echo "I lost 2 lakh on my first app" | python3 hook_check.py -
  python3 hook_check.py hooks.txt --json

Each hook gets 0-100. The checks are heuristics, not predictions: use the score
to compare your own drafts, then trust your judgement.
"""
import argparse
import json
import re
import sys

FILLER_OPENERS = (
    "so ", "hey guys", "hi guys", "hello everyone", "welcome back", "in this video",
    "today i", "today we", "let me tell you", "i want to talk", "have you ever wondered",
)
VAGUE_WORDS = {"things", "stuff", "something", "amazing", "awesome", "incredible", "great", "nice", "very"}
YOU_WORDS = {"you", "your", "you're", "youre", "yourself"}
TENSION_WORDS = {
    "mistake", "mistakes", "wrong", "never", "stop", "lost", "lose", "failed", "fail", "secret",
    "nobody", "why", "how", "before", "after", "instead", "actually", "truth", "worst", "cost",
    "regret", "quit", "warning", "don't", "dont", "almost", "without",
}
NUMBER_RE = re.compile(r"(?:\u20b9|\$|rs\.?\s?)?\d[\d,.]*\s?(?:k|lakh|lakhs|crore|cr|%|x|days?|hours?|minutes?|years?|months?)?", re.I)
WORD_RE = re.compile(r"[A-Za-z0-9\u20b9$%'\u2019]+")


def words(text):
    return [w.lower().replace("\u2019", "'") for w in WORD_RE.findall(text)]


def score(hook):
    text = hook.strip()
    low = text.lower()
    ws = words(text)
    n = len(ws)
    checks = {}

    # 1. Length: spoken in about 3 seconds is roughly 6-12 words.
    if 5 <= n <= 12:
        checks["length"] = (25, f"{n} words, fits in about 3 seconds")
    elif n < 5:
        checks["length"] = (12, f"{n} words, may be too thin to create a question")
    elif n <= 16:
        checks["length"] = (15, f"{n} words, a little long for the first 3 seconds")
    else:
        checks["length"] = (5, f"{n} words, too long to land before people swipe")

    # 2. Gets to the point: no throat-clearing opener.
    filler = next((f for f in FILLER_OPENERS if low.startswith(f)), None)
    checks["direct"] = (0, f"starts with filler '{filler.strip()}'") if filler else (20, "no filler opener")

    # 3. Specific: a number, amount, or time frame.
    has_number = bool(NUMBER_RE.search(text))
    checks["specific"] = (20, "contains a concrete number") if has_number else (5, "no number, amount or time frame")

    # 4. Tension: a word that opens a gap (mistake, why, before/after, nobody...).
    tension = sorted(set(ws) & TENSION_WORDS)
    checks["tension"] = (20, "tension word: " + ", ".join(tension)) if tension else (5, "no clear tension or open question")

    # 5. Personal or direct address, and low vagueness.
    personal = bool(set(ws) & YOU_WORDS) or (ws[:1] == ["i"]) or ("i'" in low[:3])
    vague = sorted(set(ws) & VAGUE_WORDS)
    pts = (10 if personal else 4) + (5 if not vague else 0)
    note = ("speaks to 'you' or tells a first-person story" if personal else "neither 'you' nor a first-person story")
    if vague:
        note += "; vague words: " + ", ".join(vague)
    checks["clarity"] = (pts, note)

    total = sum(v[0] for v in checks.values())
    weakest = min(checks, key=lambda k: checks[k][0] / {"length": 25, "direct": 20, "specific": 20, "tension": 20, "clarity": 15}[k])
    return {"hook": text, "score": total, "weakest": weakest, "checks": {k: {"points": v[0], "note": v[1]} for k, v in checks.items()}}


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", help="text file with one hook per line, or - for stdin")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = ap.parse_args(argv)

    hooks = [line for line in read_input(args.input).splitlines() if line.strip()]
    results = sorted((score(h) for h in hooks), key=lambda r: -r["score"])
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    for r in results:
        print(f"{r['score']:>3}/100  {r['hook']}")
        print(f"         weakest: {r['weakest']} ({r['checks'][r['weakest']]['note']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
