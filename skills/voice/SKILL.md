---
name: voice
description: Build or update the creator's voice profile (voice.md) that every other creator-pack skill writes from. Use when the user says "set up my voice", "write my voice.md", "learn how I talk", shares their own videos or posts to copy their style, or before a first script if no voice.md exists.
---

# Voice profile

Every other skill sounds generic until this exists. The goal is a one-page
`voice.md` that lets anyone write a line the creator would actually say out loud.

## Inputs (any of these)
- 3 or more of the creator's own transcripts, captions or posts (best)
- Answers to the questions in `templates/voice.md` at the plugin root
- A short voice note transcript of them explaining their niche

Only use the creator's own material. If they paste someone else's content
"to sound like them", decline that part and work from their own samples.

## Steps
1. Read the samples. Note: average sentence length, words they repeat, how they
   open, how they close, language mix (e.g. English with Hindi/Gujarati words),
   how they handle numbers and money, what they never do.
2. Ask at most 3 questions for anything the samples can't show: who the viewer
   is, 3 opinions they hold, topics that are off limits.
3. Fill in `templates/voice.md`. Quote real phrases from their samples under
   "Words and phrases I actually say".
4. Add a "Sounds like me / Doesn't sound like me" pair: write one line in their
   voice and one generic line on the same point, so future drafts have a test.
5. Save as `voice.md` in the user's project folder and show it to them for edits.

## Quality bar
- Specific over flattering: "short sentences, starts with a number, says
  'see' to start a point" beats "authentic and relatable".
- Nothing invented: if the samples don't show it, leave the field for the user.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
