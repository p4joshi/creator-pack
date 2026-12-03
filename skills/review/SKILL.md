---
name: review
description: Review Instagram and YouTube performance from numbers the user pastes or exports - find which posts beat the account's own average, why, and what to make next. Use when the user says "analyse my analytics", "why did this flop", "what's working on my channel", "audit my account", or shares insights/analytics screenshots or CSVs.
---

# Performance review

Judge each post against the creator's own median, then look at the signals
that show real interest (shares, saves, watch time, follows), not just views.

## Steps
1. Get the data: a CSV export, a pasted table, or screenshots of Instagram
   Insights / YouTube Studio. Ask the user to share it; don't log in for them.
2. Put it in a CSV (`account,title,views,...`) and run
   `python3 scripts/outliers.py my_posts.csv` (use the user's handle as account).
3. For the top and bottom 3, compare: hook, topic, length, format, posting
   time, and if available: average view duration / retention at 3 s,
   shares and saves per 1,000 views, follows or subscribers gained.
4. **Diagnose** with the funnel:
   - Low views + good retention: packaging problem (hook, title, thumbnail, cover).
   - Good views + early drop-off: hook didn't match the content, or slow start.
   - Good retention + few shares/saves: entertaining but not useful/personal enough.
   - Lots of views + no follows: the content doesn't promise more of the same.
5. **Next steps**: 3 concrete changes and 5 next video ideas based on the winners.

## Rules
- Separate what the numbers show from your interpretation; label guesses.
- Small sample (under ~10 posts): say conclusions are tentative.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
