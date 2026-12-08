# T3 hearing — prompts

**Status:** PROPOSED prompts (2026-12-08); **none has been run.** Plan: [production/demo/t3-hearing.md](../demo/t3-hearing.md). Room: [assets/locations/integrity-index-review-room/README.md](../../assets/locations/integrity-index-review-room/README.md). Chair: [assets/characters/integrity-index-chair/README.md](../../assets/characters/integrity-index-chair/README.md).

The dialogue below is **script v2 (PROPOSED)**. If the showrunner keeps v1 (see the plan), only the quoted lines change.

## Settings

- **Images:** Flow image mode, Nano Banana 2.1, 16:9, x1, quality High, Flow agent off. Work in a scratch project like the office pack (`d0b10764-5004-4f27-9269-a447a70807fe`), then upload the approved files to the show project `Better Call Sophie - Flow Experiments` (`c9df3f16-dbf1-459b-a447-b20fbd978552`) under their file names.
- **Videos:** Flow video mode, **Ingredients**, 16:9, 720p, x1, **Omni 1.2 Flash** (custom voices work only in Ingredients, on Omni Flash), Flow agent off, in the show project. Clips are 8 s unless the composer offers more (see preflight in the plan).
- **Mentions:** `@[Name]` is an asset inserted with Flow's `@` picker, as in [d01-commercial.md](d01-commercial.md). Each mention is also an ingredient. Flow's ingredient limit isn't recorded in this repo (AAO allows 3 per generation); note the real limit the first time it is hit.
- **Every video prompt** ends with the same guard line: *No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.* Room tone only. Nameplates, captions and the Index's logo are added in post.
- **Lessons from D01 applied:** name what is in the room and say "add nothing else"; give the camera position; say "exactly one speaker"; name the screen direction of the eyeline.

## Reference images

### hearing-room-master-wide-day v01 (`cam-h1`, empty room, text only)

```text
Interior of a restrained corporate review room in a mid-rise downtown Albuquerque office building, year 2030, used by a private ethics-rating organization for review hearings. Wide establishing shot from the back of the public seating on the center aisle, eye level, looking north toward the far end of the room. In the foreground, three rows of eight gray upholstered chairs with a center aisle, empty. In the middle distance, a plain pale-oak witness table facing the far wall, with two chairs, two small gooseneck microphones, a water pitcher and two glasses. At the far end, a low riser carries a long, shallow-curved pale-oak panel table with three high-backed charcoal-gray chairs behind it and a small gooseneck microphone at each seat. Behind the panel, a plain pale warm-gray wall with one large blank rectangular recessed panel in the center. The left wall is a continuous window of frosted glass that fills the room with soft, even, shadowless daylight. The right wall is pale oak paneling with a pair of double doors near the back. Medium-gray carpet, an acoustic drop ceiling with recessed lights, pale oak and brushed steel. Restrained, quiet and institutional, but not a courtroom: no judge's bench, no flags, no seals, no scales of justice, no jury box, no columns. No people, no readable text, no logos, no watermarks. Photorealistic, cinematic, prestige TV production design, 16:9.
```

### hearing-room-cam-h2-day v01 (`cam-h2`, empty, witness side)

References: master (first).

```text
Use the attached image as the reference for the room: the same frosted-glass window wall, pale-oak panel table on its low riser, three high-backed charcoal-gray chairs, blank recessed wall panel, pale-oak witness table, gray carpet and soft daylight. Add nothing else to the room. A medium shot from beside the witness table, at seated eye level, looking up and toward the far wall at the panel table: the center chair of the three fills the middle of the frame, with the edge of the right-hand chair at the right of the frame, and the blank recessed panel on the wall behind. The frosted window wall is out of frame on the left, its soft light falling across the table. No people, no readable text, no logos, no watermarks. Photorealistic, cinematic, prestige TV production design, 16:9.
```

### hearing-room-cam-h3-day v01 (`cam-h3`, empty, panel side)

References: master (first).

```text
Use the attached image as the reference for the room: the same frosted-glass window wall, pale-oak witness table with two chairs, two gooseneck microphones, a water pitcher and two glasses, rows of gray upholstered chairs, gray carpet and soft daylight. Add nothing else to the room. A medium shot from the east end of the panel table, from a seated panel member's height, looking south-west and slightly down at the witness table: the witness table with its two empty chairs fills the frame, with the first rows of the gray public chairs and the double-door wall softly out of focus behind it. The frosted window wall is on the right of the frame. No people, no readable text, no logos, no watermarks. Photorealistic, cinematic, prestige TV production design, 16:9.
```

### hearing-populated-wide-day v01 (`cam-h1`, everyone seated)

References: master (first), the Chair's approved portrait (second).

```text
Keep the same room, camera position, framing, soft daylight, panel table, witness table and public chairs as the first attached image, and add the people, with nothing else changed. Behind the panel table, three people sit still on the riser, looking down at the witness table. In the center seat: the woman from the second attached image exactly as she is, in her charcoal suit with a silver-gray bob and dark glasses, with a slim folder in front of her. On the left seat: a man of about 62 with white hair and a gray suit. On the right seat: a woman of about 40 with a dark braid, a dark green blazer. At the witness table, seen from behind, two people sit side by side: on the left a young woman with dark wavy hair loosely pinned up, in a deep burgundy pantsuit; on the right a man of about 48 in a navy suit, shoulders slumped. On the table in front of the young woman lies a worn dark-green paperback. In the public rows, seven people sit scattered and still, seen from behind, in everyday business clothes. Exactly three panelists, exactly two people at the witness table, and seven people in the public rows. No readable text, no logos, no watermarks. Photorealistic, cinematic, prestige TV production design, 16:9.
```

**Fallback if the second reference is ignored:** run it in two passes: first add the three panelists only (master + the Chair's portrait), then add the two people at the witness table and the public (the pass-1 result as the only reference).

## Chair portrait

In [assets/characters/integrity-index-chair/README.md](../../assets/characters/integrity-index-chair/README.md#portrait-prompt-proposed).

## Video shots

All shots below have `Ingredients` as in [Settings](#settings). Each prompt names its mentions first.

### demo-t3-sh01 v01 (`cam-h1`, wide, silent)

Mentions: `@[hearing-populated-wide-day.jpg]` only.

```text
Reproduce the room and the people in @[hearing-populated-wide-day.jpg] exactly, from the same camera position: a static wide shot from the back of the public seats, looking north: the panel of three on the low riser, the young woman in the burgundy pantsuit and the man in the navy suit seen from behind at the witness table, seven people scattered in the public rows. Soft, even daylight from the frosted window wall on the left. Add nothing else to the room. Nobody speaks. For the first moment the room is still; then the Chair in the center lifts her eyes from her folder and looks down at the witness table, and the man on the left of the panel turns a page. Everyone else stays seated and still. Sound: only quiet room tone and one page turning. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

### demo-t3-sh02 v01 (`cam-h2`, the Chair, line 1)

Mentions: `@[Integrity Index Chair]`, `@[hearing-room-cam-h2-day.jpg]`, `@[hearing-populated-wide-day.jpg]` (the third only holds the other two panelists; drop it if the ingredient limit is two).

```text
@[Integrity Index Chair] sits in the center seat of the panel table in the review room, matching @[hearing-room-cam-h2-day.jpg]: a static medium shot from beside the witness table, looking up at her, with the edge of the right-hand panelist's chair at the right of the frame and the blank recessed wall panel behind her; the same soft daylight from the frosted window wall. The two other panelists match @[hearing-populated-wide-day.jpg]. Her silver-gray chin-length bob, dark rectangular glasses, charcoal suit and white blouse are exactly as in her character reference. She looks down and to the left of the frame, toward the witness table, and says clearly in English, in a measured, dry, unhurried tone, with a short pause before the last sentence: "Your client let two hundred people believe their jobs were safe. Good outcomes don't erase a broken promise." Exactly one person speaks: the other panelists sit still and silent with their mouths closed. Static camera. Quiet room tone. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

### demo-t3-sh03 v01 (`cam-h3`, Sophie, part 1)

Mentions: `@[Sophie Goodman]`, `@[hearing-room-cam-h3-day.jpg]`.

```text
@[Sophie Goodman] sits at the witness table in the review room, matching @[hearing-room-cam-h3-day.jpg]: a static medium close-up from the east end of the panel table, from a seated panelist's height, looking slightly down at her; a man in a navy suit sits at the left of the frame, mostly out of shot and silent, and the frosted window wall's soft daylight comes from the right. Same deep burgundy pantsuit, cream blouse, gold hoops and loosely pinned dark wavy hair as her character reference; a worn dark-green paperback lies on the table in front of her. She looks up and slightly to the right of the lens, toward the panel, and says clearly in English, calm and level, with a small deliberate beat after "promise": "Agreed. Promises matter. So show me the promise. I've read every contract. It isn't there." Exactly one person speaks. Static camera. Quiet room tone. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

### demo-t3-sh04 (the long speech, part 2: three routes, tested separately)

Sophie's second half runs 19 words. It is made three ways so the plan's long-speech test compares them (see the plan). **Common line:** "Hope isn't a promise. Otherwise every employer owes every hire a job forever. You're rating your theory, not him."

**sh04a v01 (Extend of sh03 v01).** Select sh03 v01, **Extend**, then:

```text
Continue the same shot: the same room, the same camera position, the same soft daylight and the same Sophie with the same pinned-up hair, burgundy pantsuit and voice. She keeps looking up toward the panel and, in the same calm, level tone, says: "Hope isn't a promise. Otherwise every employer owes every hire a job forever. You're rating your theory, not him." Exactly one person speaks. Do not cut, move the camera, change her costume or add anyone. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

**sh04b v01 (second generation, last frame of sh03 as an ingredient).** First save the last good frame of sh03 v01 (**Save frame**) and upload or reuse it as `sh03-v01-last-frame.jpg`. Mentions: `@[Sophie Goodman]`, `@[hearing-room-cam-h3-day.jpg]`, `@[sh03-v01-last-frame.jpg]`.

```text
@[Sophie Goodman] sits at the witness table in the review room, matching @[hearing-room-cam-h3-day.jpg] and exactly as in @[sh03-v01-last-frame.jpg]: the same static medium close-up from the east end of the panel table, the same man in the navy suit at the left of the frame, mostly out of shot, the same soft daylight from the right, the same dark-green paperback on the table, the same deep burgundy pantsuit, cream blouse, gold hoops and pinned-up dark wavy hair. She is looking up and slightly to the right of the lens, toward the panel, and says clearly in English, in the same calm, level tone: "Hope isn't a promise. Otherwise every employer owes every hire a job forever. You're rating your theory, not him." Exactly one person speaks. Static camera. Quiet room tone. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

**sh04c v01 (one longer generation; only if the composer offers more than 8 s).** Use the sh03 prompt with both lines in one go, at the longest duration offered:

```text
[the sh03 prompt, with the spoken line replaced by:] "Agreed. Promises matter. So show me the promise. I've read every contract. It isn't there." Then, after a deliberate beat: "Hope isn't a promise. Otherwise every employer owes every hire a job forever. You're rating your theory, not him."
```

### demo-t3-sh05a v01 (`cam-h2` side, Panelist A frowns, silent)

Mentions: `@[hearing-populated-wide-day.jpg]`, `@[hearing-room-cam-h2-day.jpg]`.

```text
A static medium close-up on the man of about 62 with white hair and a gray suit who sits in the left seat of the panel table, matching the panel in @[hearing-populated-wide-day.jpg] and the room in @[hearing-room-cam-h2-day.jpg]: the soft daylight from the frosted window wall, the blank recessed wall panel behind him. He has been listening; slowly his brow tightens into a frown and he looks down at the table. Nobody speaks. Sound: quiet room tone only. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

### demo-t3-sh05b v01 (`cam-h4`, a member of the public nods, silent; one-shot cameo)

Mentions: `@[hearing-room-master-wide-day.jpg]` (room only).

```text
A static medium close-up from the panel riser looking south into the public seating of the same pale review room as @[hearing-room-master-wide-day.jpg]: gray upholstered chairs, soft even daylight from a frosted window wall. A woman of about 35 in a green cardigan sits in the second row, listening; slowly she nods once, then looks down at her hands. Nobody speaks. Sound: quiet room tone only. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

### demo-t3-sh05c v01 (`cam-h3`, the Client exhales, silent)

Mentions: `@[The Client]`, `@[hearing-room-cam-h3-day.jpg]`.

```text
@[The Client] sits at the witness table in the review room, matching @[hearing-room-cam-h3-day.jpg]: a static medium close-up from the east end of the panel table, from a seated panelist's height, with the soft daylight of the frosted window wall coming from the right. He is a man of about 48 in a navy suit and pale blue shirt, as in his character reference. He has been holding his breath; he lets it out slowly in relief, then his eyes drop to the table and his jaw tightens, relieved but not at ease. Nobody speaks. Sound: a slow exhale and quiet room tone. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

### demo-t3-sh06 v01 (`cam-h2`, the Chair, line 2)

Same mentions and framing as sh02.

```text
@[Integrity Index Chair] sits in the center seat of the panel table in the review room, matching @[hearing-room-cam-h2-day.jpg]: the same static medium shot from beside the witness table, looking up at her, the same edge of the right-hand panelist's chair, the same blank recessed wall panel behind her, the same soft daylight; the other two panelists match @[hearing-populated-wide-day.jpg]. Her silver-gray bob, dark rectangular glasses, charcoal suit and white blouse are exactly as in her character reference. She takes off her glasses, folds them in one hand, looks down and to the left of the frame, toward the witness table, and says clearly in English, in the same measured, dry tone, with a small pause before "On you": "Then let's test your standard, Dr. Goodman. On you." Exactly one person speaks: the other panelists sit still and silent with their mouths closed. Static camera. Quiet room tone. No music. No subtitles, no on-screen text, no logos, no readable writing anywhere.
```

## Dialogue v1 (the lines in the earlier plan, kept for comparison)

| Shot | v1 line | Words | v2 line | Words |
| --- | --- | --- | --- | --- |
| sh02 Chair | "Your client broke an implicit promise of employment. Good outcomes don't erase a broken promise." | 15 | "Your client let two hundred people believe their jobs were safe. Good outcomes don't erase a broken promise." | 18 |
| sh03 Sophie | "Agreed. Promises matter. But a promise to keep jobs nobody asked him to keep..." | 14 | "Agreed. Promises matter. So show me the promise. I've read every contract. It isn't there." | 15 |
| sh04 Sophie | "...is an obligation you invented after the fact. You're not rating him. You're rating your own theory." | 17 | "Hope isn't a promise. Otherwise every employer owes every hire a job forever. You're rating your theory, not him." | 19 |
| sh06 Chair | "Then let's test your theory, Dr. Goodman. On you." | 9 | "Then let's test your standard, Dr. Goodman. On you." | 9 |
