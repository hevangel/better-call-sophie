# OP opening titles — prompts

Prompts used for the OP ([plan](../demo/op-opening-titles.md)), verbatim. Shot prompts are added when the shots are made.

## Music (Google Flow Music, via `aao web audio flow-music`)

Flow Music takes only a chat prompt (AAO gap 6: no length, lyrics or instrumental controls), so the proposed lyrics go into the prompt text. AAO downloads the first finished song as an MP3.

### demo-op-theme v01

The plan's PROPOSED prompt plus the lyrics. To keep the shell quoting simple, two contractions were spelled out ("you have", "somebody is"); Flow Music sang them that way.

```text
An original upbeat theme song for a dark-comedy TV show about a witty philosopher in Albuquerque. Desert surf-rock twang guitar, upright bass, brushed drums, a little lounge-jazz organ; dry, playful, a little dangerous. Female lead vocal, conversational and sly. 30-second TV edit with a strong hook at the end on the words "Better call Sophie." Original melody, not in the style of any existing TV theme. Sing exactly these lyrics and no others: "Somebody says that you have done something wrong, / somebody is certain, and the crowd is strong. / Don't call a lawyer, the law's not the why... / Better call Sophie. She'll tell you why."
```

### demo-op-theme v02 and v03

The same prompt with the lyrics exactly as proposed. Both takes used this text unchanged.

```text
An original upbeat theme song for a dark-comedy TV show about a witty philosopher in Albuquerque. Desert surf-rock twang guitar, upright bass, brushed drums, a little lounge-jazz organ; dry, playful, a little dangerous. Female lead vocal, conversational and sly. 30-second TV edit with a strong hook at the end on the words "Better call Sophie." Original melody, not in the style of any existing TV theme. Sing exactly these lyrics and no others: "Somebody says that you've done something wrong, / somebody's certain, and the crowd is strong. / Don't call a lawyer, the law's not the why... / Better call Sophie. She'll tell you why."
```

## Shots (Google Flow video)

All shots: Google Flow video mode, **Ingredients**, 16:9, 720p, x1, model **Omni 1.2 Flash** ("Video · 720p · 8s"), Flow agent off, in the show project `Better Call Sophie - Flow Experiments` (`c9df3f16-dbf1-459b-a447-b20fbd978552`). `@[Name]` marks an asset inserted with Flow's `@` picker, as in [d01-commercial.md](d01-commercial.md). Each 8 s clip is trimmed to its slot in the music edit (about 2–4 s). The theme is added in post, so every prompt asks for no music and no speech. Readable text (the storefront sign, the title) is added in post; the business cards are kept unreadable.

The object inserts (sh01–sh06) use no references: the desk, chalkboard and bust are described in words, which is enough for close-ups. Sophie, the office and the storefront use their approved references.

### demo-op-sh01 v01 (macro, chalk on slate)

```text
Extreme macro close-up of a piece of white chalk dragging across a dark green-black slate chalkboard in a classic wooden frame, drawing one firm curved line from left to right. The chalk squeaks and scrapes, leaving a thick textured white stroke and a small puff of chalk dust that drifts through a beam of warm golden-hour light slanting across the board. Only the fingertips holding the chalk are visible at the edge of the frame. Shallow depth of field, slow, smooth tracking along the line. No music, no speech. No letters, words, numbers or symbols on the board: only the one curved line. No subtitles, no on-screen text, no logos.
```

### demo-op-sh02 v01 (toy train at the switch)

```text
Low macro tabletop shot on a polished dark walnut desk in warm golden-hour light, with a green glass banker's lamp softly out of focus in the background. A small vintage red-and-cream tin toy train rolls slowly along a toy track toward a track switch, where the track splits into two branches. A woman's hand in the sleeve of a deep burgundy suit jacket, with a cream blouse cuff, hovers over the little switch lever and hesitates, fingers just above it, as the train gets closer. Only the hand and sleeve are visible. Shallow depth of field. Sound: the soft clicking of the toy train on the track. No music, no speech. No people visible beyond the hand. No subtitles, no on-screen text, no logos.
```

### demo-op-sh03 v01 (brass scales)

```text
Close-up on a polished dark walnut desk in warm golden-hour light through half-open venetian blinds, which cast striped shadows. An antique brass balance scale stands in the center: on the left pan a thick leather-bound law book, on the right pan a small worn green paperback. The scale tips slowly toward the law book, wobbles, then swings back toward the paperback and settles almost level. The book covers are plain, with no readable titles. Static camera, shallow depth of field, a green banker's lamp out of focus behind. Sound: a faint metallic creak of the scale. No music, no speech. No people. No subtitles, no on-screen text, no logos.
```

### demo-op-sh04 v01 (Albuquerque timelapse)

```text
A wide timelapse of the Albuquerque, New Mexico skyline at dusk, seen from a mesa west of the city: the low downtown towers and the spread of the city in the middle distance, and the long rocky ridge of the Sandia Mountains behind, turning from warm orange to vivid watermelon pink as the sun sets behind the camera. City lights blink on one by one, car headlights streak along the roads, and the sky fades from gold to violet. Static camera, smooth timelapse motion. Sound: soft wind. No music, no speech. No people in frame. No subtitles, no on-screen text, no logos, no watermarks.
```

### demo-op-sh05 v01 (business cards fan out)

```text
Slow-motion overhead close-up on a polished dark walnut desk in warm golden-hour light. A neat stack of thick cream business cards with a deep burgundy border and a thin gold line is pushed by a fingertip and fans out across the desk in a smooth arc, the cards sliding and overlapping. The printing on the cards is too small and soft to read. Shallow depth of field, slow motion. Sound: the soft slide of card stock. No music, no speech. Only one fingertip visible. No readable words or numbers anywhere, no subtitles, no on-screen text, no logos.
```

### demo-op-sh06 v01 (Socrates bust, sweeping light)

```text
Close-up of a small white marble bust of the bearded philosopher Socrates standing on the top shelf of a tall dark-wood bookcase packed with worn leather-bound books, in a quiet office. A band of warm golden sunlight through venetian blinds slowly sweeps across the bust from left to right, lighting the face and then leaving it in soft shadow, with dust motes floating in the beam. Static camera, shallow depth of field, the book spines soft and unreadable. Sound: quiet room tone. No music, no speech. No people. No subtitles, no on-screen text, no logos.
```

### demo-op-sh07 v01 (storefront sign lights up)

```text
Reproduce the strip-mall storefront in @[office-exterior-dusk-v02.jpg] exactly, from the same camera position across the empty parking lot at dusk: the stucco unit with the large window with half-open venetian blinds on the left, the glass front door on the right, the lit waiting room inside, the neighboring shops on both sides, the parking-lot light pole, and the Sandia Mountains under a violet sky behind. The large rectangular sign panel above the window, yellow on top with a red band below, starts dark and unlit, then flickers twice and comes on, glowing bright yellow and red. The sign panel stays completely blank, with no letters on it. Static camera. Sound: the buzz and click of the sign lighting, distant traffic. No music, no speech. No people, no cars moving. No subtitles, no on-screen text, no logos, no words on any sign.
```

### demo-op-sh08 v01 (Sophie in the doorway)

```text
@[Sophie Goodman] stands in the open doorway of her office, seen from inside the dim office, matching the solid dark wood door and frame in @[office-cam-b-golden-v02.jpg]. The hallway behind her is brightly lit with warm light, so she is backlit almost in silhouette: the shape of her tailored deep burgundy pantsuit and her loosely pinned dark wavy hair, a thin rim of light on her hair and shoulders. She stands still looking down the hallway, then slowly turns her head toward the camera, and her face catches a little light with a slight, knowing half-smile. She says nothing. Static camera, cinematic, moody contrast. Sound: quiet room tone. No music, no speech. Exactly one person. No subtitles, no on-screen text, no logos, no writing on the door.
```

### demo-op-sh09 v01 (title plate, empty client chair)

```text
Reproduce the room in @[office-cam-a-golden-v03.jpg] exactly, with the office empty: the brown leather wingback client chair in the foreground, the walnut desk with the green banker's lamp, the closed silver laptop and a short stack of books, the two tall bookcases with the small white bust, and the window with half-open venetian blinds behind. Warm golden-hour light through the blinds, dust floating in the beams. The camera pushes in slowly and smoothly toward the empty wingback chair, ending with the chair and the desk behind it centered in the frame. Add nothing to the room: no plants, no globe, no clock. Sound: quiet room tone. No music, no speech. No people. No subtitles, no on-screen text, no logos.
```
