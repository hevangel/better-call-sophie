# OP — opening title sequence

**Status:** PROPOSED concept and shots. **Theme song: take v03 selected by the showrunner (2026-11-24)**; the shot timings below are re-cut to its beats. Draft music edit v01 is made (not reviewed). **All nine shots generated and selected 2026-11-24** (one take each), with the sign lettering and title card added in post. **Picture locked** on rough cut v02 (2026-11-24); **mix v01** (−13.8 LUFS) awaits the showrunner's review; see the [shot record](../shot-lists/demo/demo-op.md).

**Length:** about 30 s for the pilot; the draft music edit of v03 is **33.0 s** (see "Music edit" below). Optionally a 60 s full-song version for YouTube. This matches a 5–8 minute episode: long enough to have a real song, short enough not to eat the runtime.

## Concept: "Arguments as objects"

A music-driven montage with no dialogue. Ordinary objects act out philosophical problems, cut to the beat, ending on Sophie and the title. Silent stylized shots are what Flow produces most reliably, so the OP needs little character continuity. Only the last two shots show Sophie.

Timings follow theme v03 (123 BPM; one bar is about 1.95 s). Each of the first seven shots is one two-bar vocal phrase, so every cut lands on a phrase start. Times are in the music edit; Flow's 8 s clips are trimmed to fit.

| Shot | Time (s) | Music | Image (text, if any, added in post) |
| --- | --- | --- | --- |
| `demo-op-sh01` | 0.00–4.02 | intro | Macro shot: chalk scrapes across a slate board in a puff of dust |
| `demo-op-sh02` | 4.02–7.87 | intro | A toy train on a desk reaches a track switch; a hand in a burgundy sleeve hovers over the lever (trolley problem) |
| `demo-op-sh03` | 7.87–11.70 | intro | Brass scales on the walnut desk tip back and forth between a thick law book and a worn green paperback |
| `demo-op-sh04` | 11.70–15.51 | intro | Timelapse of the Albuquerque skyline at dusk, the Sandia Mountains turning pink |
| `demo-op-sh05` | 15.51–19.34 | "Somebody says that you've done something wrong" | A stack of Goodman business cards fans out across the desk in slow motion |
| `demo-op-sh06` | 19.34–23.20 | "somebody's certain, and the crowd is strong" | A small Socrates bust on a bookshelf, with sunlight sweeping across it |
| `demo-op-sh07` | 23.20–27.00 | "Don't call a lawyer, the law's not the why" | The yellow-red storefront decal flickers on at dusk, seen from the parking lot |
| `demo-op-sh08` | 27.00–28.93 | "Better call Sophie" (the band thins out under it) | Sophie, backlit in silhouette in the office doorway, turns her head toward the camera as her name is sung |
| `demo-op-sh09` | 28.93–33.00 | "She'll tell you why", "Ah ha!", the song's final hit | Title card in post: "BETTER CALL SOPHIE" over a slow push-in on the empty client chair, landing on the final hit |

PROPOSED alternative for the last two shots: give Sophie the whole line-3 phrase (23.20–27.00) and drop the storefront, so the title's "SOPHIE" can land on the sung name at about 27.4 s, as in D01's end card.

## Theme song (Flow Music; take v03 selected 2026-11-24)

```text
An original upbeat theme song for a dark-comedy TV show about a witty philosopher in Albuquerque. Desert surf-rock twang guitar, upright bass, brushed drums, a little lounge-jazz organ; dry, playful, a little dangerous. Female lead vocal, conversational and sly. 30-second TV edit with a strong hook at the end on the words "Better call Sophie." Original melody, not in the style of any existing TV theme.
```

Proposed lyrics (original). AAO cannot pass lyrics separately yet (gap 6), so they go in the prompt text, or are entered by hand in Flow Music:

```text
Somebody says that you've done something wrong,
somebody's certain, and the crowd is strong.
Don't call a lawyer — the law's not the why...
Better call Sophie. She'll tell you why.
```

Generate several songs; the showrunner picks the theme. The chosen song then becomes the **theme music** reference for all later cues (a new decision to record in `spec/canon.md`).

### Theme takes (2026-11-24)

Prompts are in [production/prompts/op-opening-titles.md](../prompts/op-opening-titles.md). Each take has a generation log, and a 30 s listening preview next to it in `production/exports/demo-op-theme/` (local only). Flow Music ignored the 30-second request every time, so the TV edit is the first ~30 s of a longer song.

| Take | Length | Tempo | First 30 s | Rest of the song | Log |
| --- | --- | --- | --- | --- | --- |
| v01 | 127 s | 117.5 BPM | 11 s intro, chorus 11.6–27.6 s; no break after it, needs a fade | two invented verses that make Sophie a criminal fixer ("bury the smoking gun"): not usable | [log](../generation-logs/demo-op-theme-v01.yaml) |
| v02 | 63 s | 117.5 BPM | sung from 0.0 s, hook ends at 30.3 s | chorus repeats; no invented lyrics | [log](../generation-logs/demo-op-theme-v02.yaml) |
| **v03 — selected** | 66 s | 123 BPM | 15 s instrumental intro, chorus 15.4–30.3 s, the band thins out under the hook (27.5–28.8 s), then "Ah ha!" | one invented verse ("Sophie knows how to fix everything") | [log](../generation-logs/demo-op-theme-v03.yaml) |

**The showrunner chose v03** (2026-11-24, "Use v03"). Correction: v03 has no break after the first chorus (an earlier note here misread the measurements); instead the band thins out under the sung hook at 27.5–28.8 s.

### Music edit

Draft **TV edit v01** (local, `production/exports/demo-op-theme/demo-op-theme-v03-tv-edit-v01.mp3`, 33.0 s, −15.2 LUFS before the final mix): v03 from 0 to 31.30 s, through "Ah ha!", spliced on the beat onto the song's own final hit (from 61.86 s) with a 30 ms crossfade. It was made with ffmpeg, no regeneration; the recipe is in the [v03 log](../generation-logs/demo-op-theme-v03.yaml). Not reviewed by ear yet.

## Technical pieces tested

- Song generation and selection in Flow Music, and download through `aao web audio flow-music`
- Shots with no characters, macro shots and timelapse
- Cutting to the beat (find beat times with ffmpeg or an audio tool, then cut on them)
- Animated title typography (Remotion), kept as a reusable title template
- The burgundy sleeve and the office props match the location pack

## Pass criteria

The song works as a theme the showrunner would actually keep. The cuts land on beats. The title card text is correct. The two Sophie shots are believable as her.
