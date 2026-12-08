# T3 hearing — shot record

Plan: [production/demo/t3-hearing.md](../../demo/t3-hearing.md). Prompts: [production/prompts/t3-hearing.md](../../prompts/t3-hearing.md). Room: [assets/locations/integrity-index-review-room/README.md](../../../assets/locations/integrity-index-review-room/README.md).

**Status 2026-12-08: nothing is generated.** Every row is `proposed`. The agent may mark takes `generated` or `rejected`; only the showrunner sets `selected` or `final`. Each take gets a generation log (`production/generation-logs/<id>-vNN.yaml`) with only values read from Flow, ffprobe or Whisper.

## Preflight and references

| Item | Needs | Status | Log |
| --- | --- | --- | --- |
| Preflight: duration control, Extend, ingredient limit, `@` picker finds the new assets | the showrunner's computer, read-only | not run | — |
| The Client synced and approved | [record](../../../assets/characters/the-client/README.md) | not done | — |
| Chair portrait (three takes), body, Flow character, voice | [record](../../../assets/characters/integrity-index-chair/README.md) | not generated | — |
| `hearing-room-master-wide-day` | showrunner approves the room concept first | not generated | — |
| `hearing-room-cam-h2-day`, `hearing-room-cam-h3-day` | the approved master | not generated | — |
| `hearing-populated-wide-day` | master + Chair portrait | not generated | — |

## Shots

Settings for every video: Ingredients, 16:9, 720p, x1, Omni 1.2 Flash (confirm at submit; record what the composer shows).

| Shot | Cam | Ingredients | Line (script v2, PROPOSED) | Take | Status |
| --- | --- | --- | --- | --- | --- |
| `demo-t3-sh01` | `cam-h1` wide | populated wide | silent; room tone | — | proposed |
| `demo-t3-sh02` | `cam-h2` | Chair, h2 view (+ populated wide) | CHAIR: "Your client let two hundred people believe their jobs were safe. Good outcomes don't erase a broken promise." | — | proposed |
| `demo-t3-sh03` | `cam-h3` | Sophie, h3 view | SOPHIE: "Agreed. Promises matter. So show me the promise. I've read every contract. It isn't there." | — | proposed |
| `demo-t3-sh04a` | `cam-h3` | Extend of sh03 | SOPHIE: "Hope isn't a promise. Otherwise every employer owes every hire a job forever. You're rating your theory, not him." | — | proposed (long-speech route A) |
| `demo-t3-sh04b` | `cam-h3` | Sophie, h3 view, last frame of sh03 | same line | — | proposed (route B) |
| `demo-t3-sh04c` | `cam-h3` | Sophie, h3 view | both lines in one generation | — | proposed (route C; only if longer clips exist) |
| `demo-t3-sh05a` | `cam-h2` | populated wide, h2 view | silent: Panelist A frowns | — | proposed |
| `demo-t3-sh05b` | `cam-h4` | room master | silent: a member of the public nods (one-shot cameo) | — | proposed |
| `demo-t3-sh05c` | `cam-h3` | Client, h3 view | silent: the Client exhales, relieved but uneasy | — | proposed |
| `demo-t3-sh06` | `cam-h2` | Chair, h2 view (+ populated wide) | CHAIR: "Then let's test your standard, Dr. Goodman. On you." | — | proposed |

## Review fields for each take (fill from real checks)

| Check | How |
| --- | --- |
| Line word-for-word | `scripts/check_lines.py` (Whisper) against the line above |
| Face and costume match the reference | contact sheet at 1 frame per second against the character's repo copy |
| Voice matches the character's other shots | listen; Sophie's custom voice "Sophie Goodman (Kore, v02)"; the Chair's voice once chosen |
| One speaker only | contact sheet and listening: no lip movement on the other people |
| Room matches the pack | contact sheet against the hearing-room views; no bench, flags or seals |
| Eyelines | Chair looks screen left in `cam-h2`; Sophie looks screen right in `cam-h3` |
| Group stability | panel seating order and count unchanged between sh01, sh02, sh05a and sh06; public extras do not merge |
| No generated text | no captions, nameplates or logos burned in |

## Long-speech comparison (to fill in)

| Route | Result | Face holds | Voice holds | Lip sync | Seam visible | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| A: Extend | — | — | — | — | — | — |
| B: two generations, last frame as ingredient | — | — | — | — | — | — |
| C: one longer generation | — | — | — | — | — | — |

## Edits and outputs (to fill in)

None yet. Planned: cut 1 with a direct join of sh03 and sh04; cut 2 with the reaction cutaway sh05a between them; Whisper `.srt` subtitles; room tone; final file in `production/exports/demo-t3-final/`. Only the showrunner's selected takes and the final cut go to Git LFS.
