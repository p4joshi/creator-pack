# creator-pack

Instagram + YouTube content skills for Claude. Original work, MIT licensed.

16 skills that help you plan, write, package and review Reels, Shorts, carousels,
stories and long-form YouTube videos, plus 5 small offline helper scripts.

**Safe by design:** skills only. No hooks, no MCP servers, no background
programs, no network access, no third-party packages. Claude drafts; you post.
See [SECURITY.md](SECURITY.md).

## Skills

| skill | what it does |
|---|---|
| `voice` | Builds your `voice.md` from your own videos/posts so every draft sounds like you |
| `hook-writer` | 10 hooks across different angles, scored, top 3 with on-screen text and first visual |
| `short-script` | One idea into a full Reel/Short: hook, beats, on-screen text, shots, timing, CTA |
| `humanize` | Removes typographic tells and stock phrases, rewrites in your voice |
| `research` | Finds what works in your niche, ranked by outlier multiple, into a swipe file |
| `plan` | Weekly/monthly calendar across both platforms, built around your real hours |
| `repurpose` | One long video or post into Shorts, Reels, carousel, stories, community post |
| `review` | Reads your analytics, finds outliers, diagnoses packaging vs content problems |
| `ig-caption` | Captions with a strong first line, one CTA, few relevant hashtags, alt text |
| `ig-carousel` | Slide-by-slide carousel: cover, one idea per slide, recap, CTA |
| `ig-story` | 3-8 frame story sequences with the right stickers for one goal |
| `ig-profile` | Bio, name field, highlights, pinned posts review and rewrite |
| `engage` | Draft replies to comments and DMs, community posts, collab outreach |
| `yt-package` | Titles, thumbnail concepts, description with chapters, tags, pinned comment |
| `yt-longform` | Long video scripts for retention: cold open, sections, re-hooks, B-roll notes |
| `yt-channel` | Channel name, positioning, banner, About, trailer, playlists, channel review |

Start with `voice`, then try `short-script` on one idea.

## Helper scripts (`scripts/`)

All are plain Python 3 with only the standard library. They read text you give
them and print a report. Only `humanize.py` and `outliers.py` write a file,
and only when you pass `--out`.

```bash
python3 scripts/hook_check.py hooks.txt                 # score hooks, one per line
python3 scripts/text_check.py ig-caption caption.txt    # also: ig-bio, yt-title, yt-description, yt-tags
python3 scripts/humanize.py draft.txt                   # clean text + list phrases to rewrite
python3 scripts/duration.py script.txt --limit 60       # timed beat sheet
python3 scripts/outliers.py research.csv --top 20       # rank videos by outlier multiple
```

Platform limits live in `scripts/limits.json`. Update them if Instagram or YouTube changes a rule.

## Install

**Claude Desktop / claude.ai:** Plugins, then Add. Either add this repo as a
marketplace (`<your-github-username>/creator-pack`) or upload a .zip of this folder.

**Claude Code:**
```
/plugin marketplace add <your-github-username>/creator-pack
/plugin install creator-pack@creator-pack
```

## Before you update or accept changes

```bash
python3 tests/safety_check.py
python3 -m unittest discover -s tests
```
The same checks run on every push via GitHub Actions.

## License

MIT, Copyright (c) 2026 Prashant Joshi. All skill text and code in this repo is
original. It is not derived from any other plugin.
