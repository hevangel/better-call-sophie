# T3 — The Hearing (about 45 s)

**Status:** PROPOSED rehearsal material, planning refined 2026-12-08; **not generated**, and not pilot canon. The Integrity Index is itself a PROPOSED element (see `spec/canon.md`). The dialogue is **script v2 (PROPOSED)**; the showrunner has not chosen between v1 and v2.

Shot record: [production/shot-lists/demo/demo-t3.md](../shot-lists/demo/demo-t3.md). Prompts: [production/prompts/t3-hearing.md](../prompts/t3-hearing.md). Room: [assets/locations/integrity-index-review-room/README.md](../../assets/locations/integrity-index-review-room/README.md).

## What this test is for

Hard problems, in order of how much the pilot depends on them:

1. **A group scene** with four or more people in one room, where only one person speaks at a time and the others stay still and silent.
2. **A speaker longer than one generation.** Sophie's argument is about 35 words. So far the longest line checked in the demo is 13 words (D01 shot 4, word-perfect), and the Chair's first line here is 18. The test finds how many words fit in one clip, and which way of continuing a speech works best.
3. **A second speaking character** (the Chair) with her own face and voice, across two separate shots.
4. **A new institutional location** that must hold across six camera positions.
5. **A credible opponent.** The opposing argument must be a serious one, per `AGENTS.md`.

## Story beat (illustrative)

Sophie's client has been called a bad person for replacing workers with software (the S01E01 situation). The Integrity Index's review panel is deciding his rating. The Chair argues that he wronged the employees by letting them rely on their jobs. Sophie does not deny that promises matter; she denies that there was a promise. The Chair turns Sophie's standard on Sophie, which sets up T4, where her own Index score drops.

The scene is the same case as the treatment for S01E01, but this is rehearsal material: no name, company or employee is canon.

## Dialogue

**Script v2 (PROPOSED).** Why the change from v1: the Chair's argument becomes a real *reliance* claim (people organized their lives around an assurance) instead of a bare "implicit promise", and Sophie's reply becomes a proper reductio (if hope counts as a promise, every hire is owed a job forever) instead of "you invented it". The opponent is stronger, and the lines still fit one clip each.

| Shot | Speaker | v2 line | Words |
| --- | --- | --- | --- |
| sh02 | CHAIR | "Your client let two hundred people believe their jobs were safe. Good outcomes don't erase a broken promise." | 18 |
| sh03 | SOPHIE | "Agreed. Promises matter. So show me the promise. I've read every contract. It isn't there." | 15 |
| sh04 | SOPHIE | "Hope isn't a promise. Otherwise every employer owes every hire a job forever. You're rating your theory, not him." | 19 |
| sh06 | CHAIR | "Then let's test your standard, Dr. Goodman. On you." | 9 |

The v1 lines are in the table at the end of [the prompts file](../prompts/t3-hearing.md#dialogue-v1-the-lines-in-the-earlier-plan-kept-for-comparison). Note that a thorough opponent would answer the reductio ("assurance is not hope"); the scene is short, so that rejoinder is saved for a longer version.

## Characters (what gets a reference and what does not)

| Who | Shots | Reference |
| --- | --- | --- |
| Sophie | sh03, sh04 and seen in sh01 | Her approved Flow character, voice "Sophie Goodman (Kore, v02)" |
| The Chair | sh02, sh06, sh01 | **New:** portrait, Flow character and voice ([record](../../assets/characters/integrity-index-chair/README.md)) |
| The Client (silent) | sh05c, sh01 | Existing Flow character, **needs a sync and approval** ([record](../../assets/characters/the-client/README.md)) |
| Panelists A and B | sh01, sh05a, sh02, sh06 (in frame) | Held by the populated wide image, described in prose; no character |
| Public extras (6–10) | sh01, sh05b | Described in prose; a one-shot nod cameo needs nothing |

## Location

The Integrity Index review room: a pale, calm, **non-courtroom** review suite. Reference pack of four images and four cameras in [the location record](../../assets/locations/integrity-index-review-room/README.md). It is a new set, so generate and approve the master before any shot.

## Shots

| Shot | Cam | Action and dialogue (script v2) |
| --- | --- | --- |
| `demo-t3-sh01` | `cam-h1` wide, from the public seats | The panel of three on the riser; Sophie and the Client at the witness table, seen from behind. The Chair lifts her eyes from her folder; Panelist A turns a page. Silent, room tone |
| `demo-t3-sh02` | `cam-h2`, medium on the Chair | **CHAIR:** "Your client let two hundred people believe their jobs were safe. Good outcomes don't erase a broken promise." |
| `demo-t3-sh03` | `cam-h3`, medium close on Sophie | **SOPHIE:** "Agreed. Promises matter. So show me the promise. I've read every contract. It isn't there." |
| `demo-t3-sh04` | `cam-h3`, same framing | **SOPHIE:** "Hope isn't a promise. Otherwise every employer owes every hire a job forever. You're rating your theory, not him." Made three ways (see below) |
| `demo-t3-sh05a` | `cam-h2`, Panelist A | Silent: he frowns and looks down |
| `demo-t3-sh05b` | `cam-h4`, public rows | Silent: a woman in the second row nods once (one-shot cameo, no reference) |
| `demo-t3-sh05c` | `cam-h3`, the Client | Silent: he exhales, relieved but uneasy, then his jaw tightens (his motives are more complicated than his public statement) |
| `demo-t3-sh06` | `cam-h2`, the Chair | She takes off her glasses. **CHAIR:** "Then let's test your standard, Dr. Goodman. On you." |

Estimated cut: sh01 5 s, sh02 7 s, sh03 6 s, sh05a 2 s, sh04 7 s, sh05b 2 s, sh05c 3 s, sh06 5 s, about **37–45 s**. The 55 s of the first plan was too high for single clips of this length.

## Order of work

1. **Preflight** (read-only, on the showrunner's computer): check whether the video composer offers a duration longer than 8 s (the tutorial's 2026-11-14 model table says subscribers get 3–15 s on Omni Flash 1.2, but the live panel on 2026-11-22 showed only 8 s), whether **Extend** is offered for the clips, and how many ingredients a prompt accepts. Record the real values.
2. **The Client:** read-only sync, look at him, showrunner approves or regenerates.
3. **The Chair:** three portrait takes, the showrunner picks one; then body, Flow character (AAO `new-character`), voice by ear, and the performance text previewed.
4. **The room:** master first, the showrunner approves, then the h2 and h3 views, then the populated wide.
5. **Shots** in this order: sh02, sh06 (the Chair's voice and face across two shots), sh03, the three versions of sh04, then sh01 and the silent cutaways.
6. **Edit and checks:** two cuts (direct join, and with a cutaway), Whisper check of every line, `.srt` subtitles, room tone, no music.
7. **Log and report:** every take logged; write what the test showed (below) into the shot record and the demo write-up.

## The long-speech test

Sophie's reply is split across sh03 and sh04. The three ways to make sh04, all recorded in the shot record:

| Route | How | What it risks |
| --- | --- | --- |
| **A. Extend** | Extend sh03 v01 with the second half | Extend may drop the character's voice or the ingredient set; some edit modes can't be applied afterwards |
| **B. Second generation** | New Ingredients generation with Sophie, the room view and the **last frame** of sh03 as ingredients | The seam: a small jump in her pose, light or voice at the join |
| **C. One longer generation** | Both lines in one clip, only if the composer offers more than 8 s | More words per clip may mean rushed speech or a failed ending |

Cut each route two ways: **direct join** (shows the seam honestly) and **with the Panelist A cutaway** between sh03 and sh04 (the usual way to hide a seam). Record, for each route: does the face hold, does the voice hold, is the lip sync good, is the seam visible, is the line word-perfect.

## Checks

- **Group consistency:** the panel's appearance and seating order (A, Chair, B) stay the same in sh01, sh02, sh05a and sh06; the count of people at the witness table stays two.
- **Only one speaks:** in sh02 and sh06 the other panelists sit still with closed mouths (the stretch test: can Flow keep non-speakers silent?).
- **Eyelines:** the Chair looks screen left in `cam-h2`; Sophie looks slightly screen right of the lens in `cam-h3`.
- **Opponent credibility:** the Chair's claim is a genuine reliance-based objection, and Sophie's reply challenges whether an obligation arose, not whether promises matter.
- **Two voices:** the Chair does not sound like Sophie, and each keeps her voice across her shots.
- **The room:** not a courtroom; the same room in every view.
- **Text:** no generated captions, nameplates or logos. Optional: add a lower-third in post ("Integrity Index review hearing", and "Dr. Sophie Goodman, philosophical advocate") with `scripts/end_card.py` or similar, as a second text-in-post exercise.
- **Subtitles:** a Whisper `.srt` that lines up with the cut.

## Pass criteria

Sophie reads as the same person in sh03 and sh04. The Chair keeps one face and one voice across sh02 and sh06, and sounds unlike Sophie. The room is the same in every shot. Every line is word-perfect, or the number of words that fit in a clip is recorded. At least one of the three long-speech routes gives a join the showrunner would accept. The report says which route, and what the pilot script should avoid.

## Decisions needed

1. **Dialogue:** script v2 (reliance argument, reductio) or the v1 lines?
2. **The Chair:** a one-off, unnamed panelist (default), or a stand-in for Professor Elena Salazar?
3. **The room concept:** approve the pale, non-courtroom review suite before anything is generated.
4. **The Client:** approve his tutorial face after the sync, or regenerate.
5. **The Chair's voice:** listen to Gacrux (or the backups) and choose.
