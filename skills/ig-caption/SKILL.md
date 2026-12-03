---
name: ig-caption
description: Write Instagram captions for Reels, carousels and photo posts - a first line that earns the "more" tap, a body that adds value, a single CTA, and a few relevant hashtags - checked against Instagram limits. Use when the user says "caption", "write the caption", "Instagram post text", or "hashtags".
---

# Instagram caption

Only about the first 125 characters show before "more". That line is a second hook.

## Steps
1. Get the post (script, carousel text, or description of the photo) and its one goal:
   reach, saves, comments, profile visits, or a lead.
2. **First line**: a new angle on the hook, not a repeat of the on-screen text.
   No hashtags, emoji strings or greetings up front.
3. **Body** (pick by goal):
   - Saves: the steps/checklist in short lines.
   - Comments: a specific question that's easy to answer ("Which one would you pick, 1 or 2?").
   - Leads: "Comment [WORD] and I'll send you [thing]", and the user must then actually send it.
   - Story: 3-6 short lines with the turn in the middle.
4. **One CTA.** Not follow + like + share + comment all at once.
5. **Hashtags**: 3-5 specific ones (niche + topic), at the end. Skip banned or
   unrelated tags.
6. Check it: save to a file and run `python3 scripts/text_check.py ig-caption caption.txt`.
   Fix every "!" issue. Links in captions aren't clickable, so say "link in bio" instead.
7. Run the `humanize` skill on the final text.

## Output
Two caption options (short and long), the recommended one marked, plus
alt text for accessibility (one plain sentence describing the image/video).

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
