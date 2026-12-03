---
name: ig-carousel
description: Plan and write an Instagram carousel slide by slide - cover hook, one idea per slide, a save-worthy recap and a CTA - with layout notes for 1080x1350 portrait slides. Use when the user says "carousel", "slides for Instagram", "swipe post", or wants to turn a list or framework into a post.
---

# Instagram carousel

Carousels win on saves and shares. The cover sells the swipe; every slide
must earn the next swipe.

## Steps
1. One topic, one promise. Count the points first: 5-8 content slides is typical;
   up to 20 are allowed but rarely needed.
2. **Slide 1 (cover)**: hook under ~8 words, big type, plus a small subtitle that
   makes the promise concrete. Use the `hook-writer` skill if stuck.
3. **Slide 2**: why this matters / the cost of getting it wrong, in one line.
4. **Content slides**: one idea each, a short headline (under ~8 words) and
   1-3 lines of support or an example. Number them if it's a list.
5. **Recap slide**: the whole thing on one screen, the one people screenshot.
6. **Last slide**: one CTA (save, share with someone, comment a word, follow for part 2).
7. Write the caption with `ig-caption` and run `humanize` on all text.

## Layout notes
- Size 1080x1350 (4:5 portrait); keep a safe margin of ~80 px.
- Max ~30 words per slide; one font family, two weights; high contrast.
- Same visual position for headlines on every slide so swiping feels smooth.
- Only use images and icons the user has rights to.

## Output
A table: slide number, headline, body text, visual note. Then the caption.
If the session can make designs, offer to lay the slides out.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
