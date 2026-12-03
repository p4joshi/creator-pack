#!/usr/bin/env python3
"""Check captions, bios, titles, descriptions and tags against platform limits.

Offline and read-only: reads text from a file or stdin, prints a report. Never
touches the network, never runs other programs, never writes files.

Usage:
  python3 text_check.py ig-caption caption.txt
  python3 text_check.py yt-title title.txt
  echo "My title" | python3 text_check.py yt-title -
  python3 text_check.py yt-tags tags.txt        # comma-separated tags

Modes: ig-caption, ig-bio, yt-title, yt-description, yt-tags
Limits come from limits.json next to this script.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HASHTAG_RE = re.compile(r"(?<!\w)#\w+", re.UNICODE)
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+", re.I)
MODES = ("ig-caption", "ig-bio", "yt-title", "yt-description", "yt-tags")


def load_limits():
    with open(os.path.join(HERE, "limits.json"), encoding="utf-8") as fh:
        return json.load(fh)


def visible_cut(text, n):
    first = text.strip()[:n]
    return first + ("..." if len(text.strip()) > n else "")


def check(mode, text, limits):
    ig, yt = limits["instagram"], limits["youtube"]
    text = text.rstrip("\n")
    n = len(text)
    issues, notes = [], []

    def cap(limit, label):
        if n > limit:
            issues.append(f"{label} is {n} characters; the limit is {limit}. Cut {n - limit}.")
        else:
            notes.append(f"{n}/{limit} characters.")

    if mode == "ig-caption":
        cap(ig["caption_max_chars"], "Caption")
        tags = HASHTAG_RE.findall(text)
        if len(tags) > ig["hashtags_max"]:
            issues.append(f"{len(tags)} hashtags; Instagram allows {ig['hashtags_max']}.")
        elif len(tags) > ig["hashtags_suggested_max"]:
            notes.append(f"{len(tags)} hashtags; {ig['hashtags_suggested_max']} or fewer relevant ones usually read cleaner.")
        if LINK_RE.search(text):
            issues.append("Contains a link; links in Instagram captions are not clickable. Point to the bio or use a keyword CTA.")
        first_line = text.strip().splitlines()[0] if text.strip() else ""
        notes.append(f"Visible before 'more': \"{visible_cut(text, ig['caption_visible_chars'])}\"")
        if first_line and HASHTAG_RE.match(first_line.strip()):
            issues.append("Caption opens with a hashtag; put the hook first.")
    elif mode == "ig-bio":
        cap(ig["bio_max_chars"], "Bio")
    elif mode == "yt-title":
        cap(yt["title_max_chars"], "Title")
        if n > yt["title_visible_chars"]:
            notes.append(f"May be cut off after about {yt['title_visible_chars']} characters on some screens: \"{text[:yt['title_visible_chars']]}...\"")
        letters = [c for c in text if c.isalpha()]
        if letters and sum(c.isupper() for c in letters) / len(letters) > 0.6:
            issues.append("Mostly capital letters; reads as shouting and can look spammy.")
        if "#shorts" in text.lower():
            notes.append("#shorts in the title is optional; vertical videos up to the Shorts length limit are treated as Shorts.")
    elif mode == "yt-description":
        cap(yt["description_max_chars"], "Description")
        if "<" in text or ">" in text:
            issues.append("Contains '<' or '>', which YouTube does not allow in descriptions.")
        notes.append(f"Shown above the fold: \"{visible_cut(text, yt['description_visible_chars'])}\"")
        if re.search(r"^0?0:00\b", text, re.M):
            stamps = re.findall(r"^\d{1,2}:\d{2}(?::\d{2})?\b", text, re.M)
            if len(stamps) < 3:
                issues.append("Chapters need at least 3 timestamps, starting at 0:00.")
            else:
                notes.append(f"{len(stamps)} chapter timestamps found.")
    elif mode == "yt-tags":
        tags = [t.strip() for t in text.split(",") if t.strip()]
        total = sum(len(t) for t in tags) + max(len(tags) - 1, 0)
        if total > yt["tags_total_max_chars"]:
            issues.append(f"Tags total about {total} characters; the limit is {yt['tags_total_max_chars']}.")
        else:
            notes.append(f"{len(tags)} tags, about {total}/{yt['tags_total_max_chars']} characters.")
    return {"mode": mode, "chars": n, "ok": not issues, "issues": issues, "notes": notes}


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("mode", choices=MODES)
    ap.add_argument("input", help="text file, or - for stdin")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    result = check(args.mode, read_input(args.input), load_limits())
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    print(("OK" if result["ok"] else "NEEDS WORK") + f"  [{args.mode}]")
    for i in result["issues"]:
        print("  ! " + i)
    for i in result["notes"]:
        print("  - " + i)
    return 0


if __name__ == "__main__":
    sys.exit(main())
