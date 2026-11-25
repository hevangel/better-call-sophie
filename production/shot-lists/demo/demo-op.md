# OP opening titles — shot record

Plan and timings: [production/demo/op-opening-titles.md](../../demo/op-opening-titles.md). Prompts: [production/prompts/op-opening-titles.md](../../prompts/op-opening-titles.md). First run: **2026-11-24**, one take per shot, all in the show project with Omni 1.2 Flash, 720p, 8 s, driven with playwright-cli as for D01.

The agent may mark takes `generated` or `rejected`; only the showrunner sets `selected` or `final`.

## Music

| Take | Status | Length | Log |
| --- | --- | --- | --- |
| `demo-op-theme` v01 | generated (not chosen) | 127.3 s | [log](../../generation-logs/demo-op-theme-v01.yaml) |
| `demo-op-theme` v02 | generated (not chosen) | 62.9 s | [log](../../generation-logs/demo-op-theme-v02.yaml) |
| `demo-op-theme` v03 | **selected** (showrunner, 2026-11-24) | 65.9 s; TV edit v01 33.0 s | [log](../../generation-logs/demo-op-theme-v03.yaml) |

## Shots

The "Used" column is the part of each 8 s clip in rough cut v01 (24 fps; frames in brackets).

| Shot | Take | Status | Flow name | Used | Agent notes | Log |
| --- | --- | --- | --- | --- | --- | --- |
| `demo-op-sh01` | v01 | **selected** (showrunner, 2026-11-24) | Chalk drawing curved line on cha… | 0.00–4.00 s [0–96] | Good macro chalk stroke and dust; dust turns to smoke-like curls after 6 s | [log](../../generation-logs/demo-op-sh01-v01.yaml) |
| `demo-op-sh02` | v01 | **selected** (showrunner, 2026-11-24) | Hand hovering over toy train swi… | 1.00–4.88 s [24–117] | Burgundy sleeve and cream cuff right; a passenger coach, not a locomotive; the switch lever is unclear | [log](../../generation-logs/demo-op-sh02-v01.yaml) |
| `demo-op-sh03` | v01 | **selected** (showrunner, 2026-11-24) | Brass scale balancing books | 0.00–3.83 s [0–92] | Law book vs. green paperback; small swing | [log](../../generation-logs/demo-op-sh03-v01.yaml) |
| `demo-op-sh04` | v01 | **selected** (showrunner, 2026-11-24) | Albuquerque skyline timelapse at… | 0.50–4.29 s [12–103] | Sandia ridge turns pink; goes to night by 6 s | [log](../../generation-logs/demo-op-sh04-v01.yaml) |
| `demo-op-sh05` | v01 | **selected** (showrunner, 2026-11-24) | Fingertip fanning business cards… | 0.00–3.83 s [0–92] | Cards fan in an arc; printing tiny and unreadable, as asked | [log](../../generation-logs/demo-op-sh05-v01.yaml) |
| `demo-op-sh06` | v01 | **selected** (showrunner, 2026-11-24) | Marble bust of Socrates on bookc… | 1.50–5.38 s [36–129] | Light sweeps the bust; **book spines carry nearly readable garbled titles** | [log](../../generation-logs/demo-op-sh06-v01.yaml) |
| `demo-op-sh07` | v01 | **selected** (showrunner, 2026-11-24) | Storefront sign lighting up | 0.50–4.29 s [12–103] | Matches the approved exterior; sign flickers on at 2.25–3.75 s, panel blank for the name in post | [log](../../generation-logs/demo-op-sh07-v01.yaml) |
| `demo-op-sh08` | v01 | **selected** (showrunner, 2026-11-24) | Woman standing in office hallway | 5.21–7.13 s [125–171] | Sophie backlit in the doorway, turns to camera; face matches the reference; turns her whole body | [log](../../generation-logs/demo-op-sh08-v01.yaml) |
| `demo-op-sh09` | v01 | **selected** (showrunner, 2026-11-24) | Camera pushes toward empty chair | 0.00–4.08 s [0–98], plus an 8% zoom in post | Office cam-a reproduced closely; Flow's push-in barely moves; small blurred disc on the chair at 3 s | [log](../../generation-logs/demo-op-sh09-v01.yaml) |

Audio: every clip is quiet (−34.7 to −47.9 LUFS) and Whisper found no speech in any of them. The rough cut uses the music only.

## Rough cut v01 (2026-11-24)

`production/exports/demo-op-roughcut/demo-op-roughcut-v01.mp4` (gitignored), **33.0 s, 792 frames**, SHA-256 `F5F5DFAB7E41CF37B8CFA46F1AF2446D2D0BECD94F60D4D3B94D275A6A4D8D3C`. Each shot fills one slot of the [timing table](../../demo/op-opening-titles.md#concept-arguments-as-objects), so every cut lands on a two-bar phrase of theme v03. Sound: theme TV edit v01 only (clip audio muted). Video: ffmpeg trim and concat, libopenh264 8 Mb/s (this ffmpeg build has no libx264); shot 9 gets a slow 1.00→1.08 zoom with `zoompan` in place of Flow's push-in.

Not in it: the storefront sign text (sh07) and the title card (sh09); no mix or loudness pass.

**All nine takes are selected** (showrunner, 2026-11-24: "Accept all, add titles") and committed with Git LFS as golden versions (`<shot>-v01.mp4` beside each shot's exports).

## Titles in post (2026-11-24)

Traditional tools only ([production-pipeline.md](../../../spec/production-pipeline.md#post-production-text-and-graphics)); commands and checksums are in each shot's log.

- **Storefront sign (sh07):** [scripts/sign_overlay.py](../../../scripts/sign_overlay.py) letters the blank panel: "BETTER CALL SOPHIE" in burgundy on the yellow face (the poster's two typefaces) and 505-555-0148 on the red band. The letters are tracked to the panel (0.2 px drift) and dim with its measured brightness, so they flicker on with the sign.
- **Title card (sh09):** first a cleanup: [scripts/spot_cleanup.py](../../../scripts/spot_cleanup.py) paints out the pale disc Flow left on the wingback chair (3.08–3.83 s). Then [scripts/end_card.py](../../../scripts/end_card.py), now able to use a video plate, draws the D01 title lettering: "BETTER CALL" slides in, "SOPHIE" and the swoosh land at 2.37 s, on the song's final hit, over an 8% push-in. No phone number or fine print.

## Rough cut v02 (2026-11-24)

`production/exports/demo-op-roughcut/demo-op-roughcut-v02.mp4`, **33.0 s, 792 frames, −15.3 LUFS** (the music edit as is; no loudness pass yet), SHA-256 `CC6A42124C8A8234D4733C040C0468A3076BA6047E5B7FB7764916CF6098D820`, **kept in Git LFS until the mix replaced it as the current cut (its LFS object stays in history). As v01, with shot 7 replaced by the lettered sign and shot 9 by the title card (which carries its own push-in).

**Picture lock:** rough cut v02, approved by the showrunner on 2026-11-24 ("Lock it, do the mix").

## Mix v01 (2026-11-24)

`production/exports/demo-op-mix/demo-op-mix-v01.mp4` (local; it was in Git LFS until the final replaced it). **33.0 s, −13.8 LUFS integrated, true peak −1.4 dBFS, loudness range 2.0 LU**; SHA-256 `21F7F80EF46E3864715A5475CA68860D0E0CE0A49515896FCBA49BDED40AB4AC`. Made with [scripts/op_mix.ps1](../../../scripts/op_mix.ps1):

- Picture: rough cut v02, copied without re-encoding (the video stream's MD5 matches v02's).
- Music: theme v03 TV edit v01, as is.
- Effects: each shot's own Flow sound, cut to the same frames as the picture with 10 ms fades, lifted 8 dB. It sits roughly 15–20 dB under the music (the clips measured −34 to −48 LUFS in their slots): chalk scrape, train clicks, the sign's buzz.
- Master: ffmpeg `loudnorm` to −14 LUFS, true peak −1.5 dB (one pass; it landed 0.2 dB hot and 0.1 dB over the peak target).
- Whisper on the mix: the chorus comes through clearly over the effects ("Somebody says that you've done something wrong" ... "Better call Sophie" at 26.7–28.3 s, "She'll tell you why"). In the intro it also wrote "The Law of the Why" at 4.2–6.1 s, which may be a sung ad-lib in the song or a Whisper error: listen.

Approved by the showrunner as final (2026-11-24, "Yes. Final op").

## Final v01 (2026-11-24)

**The OP is FINAL:** `production/exports/demo-op-final/demo-op-v01.mp4`, **in Git LFS**, identical bytes to mix v01: **33.0 s, −13.8 LUFS, 1280x720, 24 fps**. Record: [demo-op-v01.yaml](../../generation-logs/demo-op-v01.yaml). Rebuild: the post scripts in each shot's log, the cut list above, then [scripts/op_mix.ps1](../../../scripts/op_mix.ps1). **Published** (2026-11-24): https://www.youtube.com/watch?v=bQwuwQ1YjkU, uploaded with youtube-mcp: private upload, then tags, category, not made for kids and the altered or synthetic content flag, then public; each step approved by the showrunner. Text: [op-youtube.md](../../demo/op-youtube.md).
