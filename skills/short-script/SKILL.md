---
name: short-script
description: Turn one idea into a complete Instagram Reel or YouTube Short - hook, spoken script, on-screen text, shot list and a timed beat sheet. Use when the user says "reel", "short", "script this", "make a video about", "faceless video script", or gives a topic for a vertical video.
---

# Short-form script (Reels + Shorts)

One idea, one viewer, one payoff. Most short videos fail because they hold two
ideas or bury the payoff.

## Steps
1. **Lock the idea.** One sentence: "[Viewer] learns/sees [payoff]". Ask which
   platform(s), target length (15 / 30 / 60 / 90 s) and format: talking head,
   faceless voiceover with B-roll, screen recording, or text-on-screen only.
2. **Hook.** Use the `hook-writer` skill approach; pick the strongest.
3. **Structure** (pick one):
   - Problem > mistake > fix > proof > CTA
   - Story: setup > turn > lesson
   - List: 3 items, best one last, each with an example
   - Before/after: show the after first, then how
   - Myth > truth > what to do instead
4. **Write the spoken script**, one beat per line. Short lines, spoken words,
   no line longer than about 15 words. Put on-screen text and visuals on their
   own lines in square brackets: `[text: ...]`, `[shot: ...]`.
5. **Re-hook every 5-8 seconds**: a new number, a turn ("but"), a visual change.
6. **Ending**: one CTA that fits the payoff (follow for part 2, comment a
   keyword, save for later, watch the full video). Consider a loop: the last
   line flows back into the first.
7. **Time it**: run `python3 scripts/duration.py script.txt --limit 60`.
   Cut words until it fits; never speed-read to fit.
8. **Run the humanizer** (`humanize` skill) on the final script.

## Output
```
Title (internal):
Platform / length / format:
HOOK  spoken | on-screen | first visual
BEAT SHEET  (time - spoken line - on-screen text - shot)
CTA:
Caption: (hand off to ig-caption or yt-package)
```

## Platform notes
- Both Reels and Shorts can run up to about 3 minutes (see `scripts/limits.json`);
  shorter usually holds attention better for a single idea.
- Keep text away from the bottom ~20% and right edge where app buttons sit.
- Captions/subtitles burned in help people watching without sound.
- Use only music and footage the user has rights to (in-app libraries,
  royalty-free, or their own).

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
