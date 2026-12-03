---
name: hook-writer
description: Write and score opening hooks (the first 1-3 seconds) for Instagram Reels and YouTube Shorts, plus first lines of carousels and long videos. Use when the user says "hook", "opening line", "first 3 seconds", "make this grab attention", or asks why a video loses viewers at the start.
---

# Hooks

A hook has one job: make the right viewer need the next sentence. It is spoken,
shown as on-screen text, and shown visually, all in the first ~3 seconds.

## Steps
1. Get the idea in one sentence and the single viewer it is for. If the idea
   has no payoff (a result, a lesson, a surprise), say so before writing hooks.
2. Write 10 hooks using different angles. Mix at least five of these:
   - **Cost**: what it cost me / will cost you ("I lost 40,000 because...")
   - **Contrarian**: the common advice is wrong ("Stop posting daily.")
   - **Result first**: the end state, then how ("0 to 10k subscribers in 90 days, here's the one change")
   - **Mistake**: what most people get wrong
   - **Before/after**: a visible change
   - **Specific question**: one the viewer can't answer yet
   - **Insider**: what people in the job know and outsiders don't
   - **Challenge/test**: "I tried X for 7 days"
   - **Ranking**: worst to best, number one is surprising
   - **Story drop-in**: start mid-action ("The client called at 11pm.")
3. Score them: save one hook per line to a file and run
   `python3 scripts/hook_check.py hooks.txt`. It rewards 5-12 words, no filler
   opener, a concrete number, a tension word and direct address.
4. Keep the top 3. For each, write:
   - spoken line
   - on-screen text (shorter than the spoken line, 3-7 words)
   - opening visual (what is on screen in frame 1, ideally movement or the result)
5. Recommend one, with a one-line reason, and say what the video must then
   deliver so the hook isn't clickbait.

## Rules
- The hook must be true and the video must pay it off. No fake numbers.
- Never start with greetings, "in this video", or the channel name.
- Script scores compare drafts; they do not predict views.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
