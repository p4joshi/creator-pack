---
name: yt-longform
description: Outline and script a long-form YouTube video (5-30 minutes) for retention - packaging-first concept, cold open, payoff structure, re-hooks, B-roll notes and a strong ending. Works for talking-head, faceless/voiceover, explainers, history and documentary-style videos. Use when the user says "YouTube video script", "long video", "outline my video", "documentary script", or "explainer".
---

# Long-form YouTube script

Retention comes from a clear promise in the first 30 seconds and a reason to
stay at every turn.

## Steps
1. **Concept test**: write the title + thumbnail idea first (`yt-package`). If
   you can't make the package interesting, change the concept, not the edit.
2. **Research**: list the key facts and where they come from. For history,
   science, money or health topics, verify facts with reliable sources and keep
   a source list for the description. Mark speculation (e.g. "what if"
   scenarios) clearly as speculation in the script.
3. **Cold open (0:00-0:30)**: confirm the click (show the title's promise),
   raise the stakes, preview the payoff. No long intros or channel plugs.
4. **Body**: 3-6 sections, each a mini-story with its own question and answer.
   End each section with an open loop into the next ("but that wasn't the real problem").
5. **Re-hooks** every 60-90 seconds: a reveal, a number, a visual change, a question.
6. **Payoff and ending**: deliver the biggest payoff near the end, then end
   quickly with one CTA, ideally the next video to watch.
7. **Production notes** per line: `[B-roll: ...]`, `[graphic: ...]`, `[map: ...]`,
   `[music: mood]`. Use only footage, images and music the user has rights to
   (their own, licensed, public domain, or AI-generated that they're allowed to use).
8. Time it with `python3 scripts/duration.py script.txt`, then `humanize`.

## Output
Title options, thumbnail concept, the full script with timestamps and
production notes, chapter list, and the source list.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
