---
name: ig-profile
description: Review and rewrite an Instagram profile - name field, bio, link, highlights and pinned posts - so a new visitor understands in 3 seconds who it's for and why to follow. Use when the user says "fix my bio", "profile review", "Instagram bio", "highlights", or "pinned posts".
---

# Instagram profile

Visitors arrive from one Reel and decide in seconds. The profile must answer:
who is this for, what do I get, why trust them, what next.

## Steps
1. Get the current profile (screenshot or pasted text) and the goal.
2. Score each element 0-2 with a one-line reason:
   - Name field: includes a searchable keyword (e.g. "Prashant | Odoo dev tips")
   - Bio line 1: who it's for + what they get
   - Bio line 2: proof (a number, a result, a credential)
   - Bio line 3: CTA pointing at the link
   - Link: one clear destination
   - Pinned posts (up to 3): best intro, best proof, best value
   - Highlights: 3-5, named simply (Start here, Results, Free, About)
   - Grid/covers: readable titles on Reel covers
3. Write 3 bio options. Check each with
   `python3 scripts/text_check.py ig-bio bio.txt` (150 characters max).
4. List the 3 highest-impact fixes first.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
