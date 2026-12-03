---
name: repurpose
description: Turn one piece of content (a long YouTube video, a Reel, a blog post, a podcast transcript) into a set of native posts for Instagram and YouTube - Shorts, Reels, carousel, story sequence, community post, captions. Use when the user says "repurpose", "cut this into shorts", "turn this video into posts", or "get more out of this".
---

# Repurpose

Repurposing is re-writing for each format, not cross-posting the same file.

## Steps
1. Read the source (transcript, script or post). If it's a video, ask for the
   transcript or captions file; don't download videos from the internet.
2. **Mine moments**: list every standalone idea, number, story, mistake,
   opinion or before/after. Note the timestamp if there is one.
3. Rank moments by how well each stands alone without context.
4. **Map to formats**:
   - Short/Reel clips: moments with a clear hook and payoff in under 60 s.
     Give start/end timestamps and a new hook line if the original start is slow.
   - Carousel: any list, framework or step-by-step (use `ig-carousel`).
   - Story sequence: a behind-the-scenes or poll-able question (use `ig-story`).
   - YouTube community post: an opinion or a poll from the video.
   - Caption/description: use `ig-caption` / `yt-package`.
5. Output a table: moment, format, platform, hook, notes for editing.

## Rules
- Each derived piece must make sense to someone who never saw the original.
- Only repurpose content the user owns or has rights to.

## Ground rules (every skill in this pack)
- Draft only. Never log in, post, publish, send, schedule or pay for anything on the user's behalf. The user reviews and publishes.
- Helper scripts live in `scripts/` at the plugin root (two folders up from this file). They are offline, read-only Python with no third-party packages. If scripts can't run in this session, apply the same checks by hand using the rules written here.
- Borrow structure, never content: don't copy another creator's script, wording, voice, music, footage or thumbnails.
- Read the user's `voice.md` first if one exists, and write in that voice.
