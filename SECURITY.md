# Security

## What this plugin can do
- Give Claude written instructions (skills) for content tasks.
- Offer 5 helper scripts that read text you provide and print results.

## What it cannot do
- **No hooks**: nothing runs automatically before or after Claude's actions.
- **No MCP servers or background programs.**
- **No network**: scripts import only `argparse, csv, io, json, os.path, re, statistics, sys, unicodedata`.
  No `urllib`, `requests`, `socket`, `subprocess`, `ctypes` or `pickle`.
- **No file deletion or system access**: scripts use `os.path` only, never `os.system`, `os.remove` or `os.environ`.
- **No dynamic code**: no `eval`, `exec`, `compile` or `__import__`.
- **No hidden text**: no zero-width or bidirectional Unicode characters
  (these can hide instructions from human reviewers). Python files are pure ASCII.
- **No remote instructions**: skill files contain no web links.
- **No posting, sending, login or payments**: every skill says Claude drafts
  and you publish. Skills tell Claude never to ask for passwords or one-time codes (OTPs).

## How it's enforced
`tests/safety_check.py` checks all of the above and fails on any violation.
It runs on every push and pull request (`.github/workflows/safety.yml`, read-only permissions).

## Keeping it safe
- Only you should have write access to this repo. Turn on branch protection for `main`.
- Don't merge pull requests you haven't read, even small ones.
- Run `python3 tests/safety_check.py` before updating the installed plugin.
- No software is risk-free. This plugin keeps risk low by doing very little
  and making every part easy to read.
