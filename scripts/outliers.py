#!/usr/bin/env python3
"""Rank videos by how far they beat their own account's normal, not by raw views.

Offline: reads a CSV you filled in by hand (or exported yourself), prints a
ranked table. Writes a file only if you pass --out. Never touches the network
and never runs other programs.

CSV columns (header row required; extra columns are kept and ignored):
  account,title,views
Optional columns that are used when present:
  hook,length_s,likes,comments,shares,saves,platform

Outlier multiple = views / median views of that account in the CSV.
A 5x video on a small account teaches more than a 1x video on a huge one.

Usage:
  python3 outliers.py research.csv
  python3 outliers.py research.csv --top 15 --out swipe.md
"""
import argparse
import csv
import io
import statistics
import sys


def to_num(v):
    if v is None:
        return None
    s = str(v).strip().lower().replace(",", "").replace(" ", "")
    if not s:
        return None
    mult = 1
    for suffix, m in (("k", 1_000), ("lakh", 100_000), ("l", 100_000), ("m", 1_000_000), ("cr", 10_000_000)):
        if s.endswith(suffix):
            s, mult = s[: -len(suffix)], m
            break
    try:
        return float(s) * mult
    except ValueError:
        return None


def analyse(rows):
    by_acct = {}
    for r in rows:
        r["_views"] = to_num(r.get("views"))
        if r["_views"] is not None:
            by_acct.setdefault(r.get("account", "?").strip(), []).append(r["_views"])
    medians = {a: statistics.median(v) for a, v in by_acct.items()}
    out = []
    for r in rows:
        if r["_views"] is None:
            continue
        med = medians.get(r.get("account", "?").strip()) or 0
        r["_multiple"] = r["_views"] / med if med else None
        v = r["_views"] or 0
        shares, saves = to_num(r.get("shares")), to_num(r.get("saves"))
        r["_share_rate"] = (shares / v * 1000) if (shares is not None and v) else None
        r["_save_rate"] = (saves / v * 1000) if (saves is not None and v) else None
        out.append(r)
    out.sort(key=lambda r: -(r["_multiple"] or 0))
    return out, medians


def to_markdown(ranked, medians, top):
    lines = ["| multiple | account | views | title / hook | shares per 1k | saves per 1k |", "|---|---|---|---|---|---|"]
    for r in ranked[:top]:
        m = f"{r['_multiple']:.1f}x" if r["_multiple"] else "-"
        sr = f"{r['_share_rate']:.1f}" if r["_share_rate"] is not None else "-"
        sv = f"{r['_save_rate']:.1f}" if r["_save_rate"] is not None else "-"
        label = (r.get("hook") or r.get("title") or "").replace("|", "/")
        lines.append(f"| {m} | {r.get('account','')} | {int(r['_views']):,} | {label} | {sr} | {sv} |")
    lines.append("")
    lines.append("Account medians: " + ", ".join(f"{a} {int(m):,}" for a, m in sorted(medians.items())))
    thin = [a for a in medians if sum(1 for r in ranked if r.get("account", "").strip() == a) < 5]
    if thin:
        lines.append("Fewer than 5 videos for: " + ", ".join(thin) + " (their medians are rough).")
    return "\n".join(lines)


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8-sig") as fh:
        return fh.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", help="CSV file, or - for stdin")
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--out", help="optional path to write the markdown table to")
    args = ap.parse_args(argv)
    rows = list(csv.DictReader(io.StringIO(read_input(args.input))))
    if not rows or "views" not in rows[0] or "account" not in rows[0]:
        print("CSV needs a header row with at least: account,title,views", file=sys.stderr)
        return 2
    ranked, medians = analyse(rows)
    md = to_markdown(ranked, medians, args.top)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(md + "\n")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
