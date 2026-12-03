---
name: research
description: Find what is working in a niche on Instagram and YouTube and turn it into a ranked swipe file of formats and hook patterns, judged by outlier multiple (views vs that account's own normal) instead of follower count. Use when the user says "what's working in my niche", "research competitors", "find viral videos", "trend research", or "swipe file".
---

# Niche research

Big accounts get views because they're big. Small accounts that suddenly beat
their own average reveal what the topic and format did on their own.

## Steps
1. **Define the niche** in one line and agree on 8-12 accounts or channels to
   study (mix of sizes; include some under 10k followers/subscribers).
2. **Collect, by reading.** Use whatever browsing the session has (web search,
   a browser the user is present for), or ask the user to paste what they see.
   For each account record about 10-15 recent videos into a CSV:
   `account,title,views,hook,length_s,platform` (+ `shares,saves` if visible).
   - Read at a normal human pace. No scrapers, bots, bulk downloaders, or
     scraping services; they break platform terms and can get accounts restricted.
   - Never ask for or use the user's password. If a page needs login, the user
     opens it themselves.
   - Don't download other people's videos.
3. **Rank**: `python3 scripts/outliers.py research.csv --top 20 --out swipe.md`.
4. **Find patterns** in the top outliers: hook angle, length, format (talking
   head, faceless, list), topic, CTA. Count how often each repeats.
5. **Report**: top 10 outliers with why each worked (your read, labelled as
   such), the 3-5 patterns that repeat, and 10 original video ideas for this
   creator that use those patterns with their own experience.

## Rules
- Credit the source account on every swipe-file row.
- Copy the pattern, never the script, voice, footage or thumbnail.
- Small samples are noisy; say so when an account has fewer than 5 videos.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
