---
name: humanize
description: Edit any drafted script, caption, title, reply or post so it reads like the creator typed or said it, not like a template - removes invisible characters and typographic tells, flags stock phrases, and rewrites them in the creator's voice. Use before anything is published, or when the user says "make this sound human", "less AI", "sounds robotic", "sounds generic".
---

# Humanize

The goal is not to fool a detector. It's to make the text sound like this
specific person, because generic text gets scrolled past.

## Steps
1. Run `python3 scripts/humanize.py draft.txt`. It mechanically:
   removes invisible characters, normalises odd spaces, turns em dashes into
   commas, curly quotes into straight ones, and lists stock phrases to rewrite.
2. Rewrite every flagged phrase by hand in the creator's voice (read `voice.md`).
   Replace the abstract with the concrete: a number, a name, a place, a moment.
3. Read it as if spoken aloud:
   - vary sentence length; cut words that don't change meaning
   - prefer verbs to adjectives; delete "very", "really", "truly"
   - one idea per sentence for scripts
   - avoid the "It's not X, it's Y" pattern and lists of exactly three adjectives
4. Check the facts didn't change while editing.
5. Show the before/after, and list any claims you could not verify.

## Do not
- Add fake typos, fake personal stories or invented numbers to seem "human".
- Change the meaning, a price, a promise or a disclaimer.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
