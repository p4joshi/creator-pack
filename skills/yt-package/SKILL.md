---
name: yt-package
description: Package a YouTube video or Short - title options, thumbnail text and concept, description with chapters, tags, pinned comment and end-screen plan - checked against YouTube limits. Use when the user says "title", "thumbnail", "YouTube description", "chapters", "tags", "SEO", or "package this video".
---

# YouTube packaging

Title and thumbnail decide whether anyone sees the video. Write them before
filming if possible; the video should deliver what the package promises.

## Steps
1. Get the script/transcript, the target viewer and what they'd search or
   click on.
2. **Titles**: write 10, then keep 3. Mix: curiosity, result, how-to/searchable,
   contrarian. Put the strongest words in the first ~60 characters. Check each:
   `python3 scripts/text_check.py yt-title title.txt`.
3. **Thumbnail** (long videos): one subject, one emotion, max ~4 words of text that
   ADD to the title (never repeat it), high contrast, readable at phone size.
   Describe 2 concepts. Use only images the user owns or made.
4. **Description**: first 1-2 lines restate the payoff with the main search
   phrase (shown above the fold), then a short summary, chapters
   (`0:00 Intro`, at least 3, each 10 s+), links, and credits for any licensed music.
   Check: `python3 scripts/text_check.py yt-description desc.txt`.
5. **Tags**: 5-10 specific phrases, mostly for misspellings and the exact search
   phrase. Check: `python3 scripts/text_check.py yt-tags tags.txt`.
6. **Pinned comment**: a question that invites answers, or the next-step resource.
7. **End screen**: the one video that best continues this viewer's journey.

## Shorts
- Title matters less than the first second, but keep it clear and searchable.
- No thumbnail needed; pick a frame that reads well if the Shorts shelf shows it.
- Link related long videos where YouTube allows it.

## Rules
- No misleading titles or thumbnails; the video must deliver the promise.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
