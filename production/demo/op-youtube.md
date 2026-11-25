# OP — YouTube upload text

**Status:** **PROPOSED** draft (2026-11-24), for uploading `production/exports/demo-op-final/demo-op-v01.mp4` (final, 33.0 s) to [@better-call-sophie](https://www.youtube.com/@better-call-sophie). Nothing is uploaded yet. Upload route: youtube-mcp through `scripts/youtube_mcp.py` (see [spec/flow-automation.md](../../spec/flow-automation.md#distribution)), each write previewed and approved by the showrunner, or by hand in YouTube Studio. After the upload, record the URL as `youtube_url` in [the OP record](../generation-logs/demo-op-v01.yaml).

Disclosures follow [spec/ai-creative-policy.md](../../spec/ai-creative-policy.md) and the README's rights notice, as for [D01](d01-youtube.md): AI-generated, made with human direction, unofficial fan work, no endorsement.

## Title

```text
Better Call Sophie — Opening Titles & Theme Song (AI-Generated Fan Concept)
```

## Description

```text
Somebody says that you've done something wrong? Better call Sophie.

The opening title sequence for Better Call Sophie, an AI-generated philosophical drama in development about Dr. Sophie Goodman, a philosopher who defends the strongest defensible argument for her clients. Everyday objects stand in for the arguments: chalk on slate, a trolley at the switch, the scales of law and conscience, Socrates in the light.

Theme song lyrics:
Somebody says that you've done something wrong,
somebody's certain, and the crowd is strong.
Don't call a lawyer, the law's not the why...
Better call Sophie. She'll tell you why.

Also watch Sophie's 30-second TV commercial: https://www.youtube.com/watch?v=iZbO5J0NBl4

HOW IT WAS MADE
AI-generated, with human direction. The showrunner set the direction, chose the theme song and every shot, and approved the final cut.
• Pictures: Google Flow (Omni 1.2 Flash), using one saved character for Sophie
• Theme song: Google Flow Music, from original lyrics
• Sign lettering, title card, cleanup, edit and mix: ordinary editing tools (Python, OpenCV, ffmpeg)

UNOFFICIAL FAN WORK
Better Call Sophie is an unofficial, non-commercial fan concept inspired by the Breaking Bad / Better Call Saul universe. It is not affiliated with or endorsed by the creators or rights holders of those series. The theme song is original and is not based on any existing TV theme. All characters are fictional, and no real person's likeness or voice is used. The phone number on the sign is a fictional 555 number.
```

## Tags

```text
Better Call Sophie, AI-generated, AI video, Google Flow, Flow Music, opening titles, theme song, philosophy, fan concept
```

## YouTube Studio settings

- **Altered or synthetic content:** Yes. Sophie is a realistic AI-generated person, and the city and storefront are realistic AI-generated places, which YouTube asks creators to disclose.
- **Audience:** No, it's not made for kids.
- **Category and language:** Film & Animation; English (as for D01).
- **Visibility:** PROPOSED **Public**, like D01: upload as private, set the metadata and the altered-content flag, then switch to public, so the video is never public without its disclosure. The showrunner decides at upload.

## Decisions needed

1. Approve or change the title, description and tags.
2. Visibility: public (as D01), unlisted, or private.
