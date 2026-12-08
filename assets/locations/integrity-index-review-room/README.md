# Location: Integrity Index — review room

**Status:** PROPOSED design (2026-12-08), written for the T3 hearing test ([plan](../../../production/demo/t3-hearing.md)). **Not approved and not generated.** The Integrity Index itself is still a PROPOSED element in `spec/canon.md`, so nothing here is canon.

## Why this set gets a reference pack

Every shot of T3 happens in this room, so it is reused and must look like one room. That is the whole point of the test. Per the showrunner's rule "only lock down what is reused", the room gets a small pack: one empty master, two matching coverage views, and one populated wide.

## Concept

A leased review suite on the fourth floor of a mid-rise downtown Albuquerque office building, 2030. The Integrity Index is a private rating organization, so the room is **restrained, institutional and a little cold, but not a courtroom**: no judge's bench, no flags, no seals, no scales, no jury box. It is a conference room that has been arranged to give someone's reputation a verdict. That is the point: Sophie is in a room that looks like authority but has none in law.

Style-guide fit: "grounded, not generic futuristic glass rooms". Materials are pale oak veneer, charcoal fabric, brushed steel, gray carpet and frosted glass. The only 2030 touch is thin gooseneck microphones and a blank wall panel where a screen or logo could sit.

Contrast with Sophie's office (warm, cluttered, gaudy yellow and red): this room is calm, pale and clean.

## Floor plan (PROPOSED)

Seen from above. North is the far end, behind the panel. The public side is south.

```text
                         NORTH: far wall, plain pale warm-gray
   ┌───────────────────────────────────────────────────────────────┐
   │             [ blank recessed wall panel (logo added in post) ] │
   │                                                                 │
 F │         [ panelist A ]   [  CHAIR  ]   [ panelist B ]           │
 R │        ╭──────────── curved panel table, low riser ──────────╮  │ S
 O │                                                                 │ O
 S │                                                                 │ L
 T │              [SOPHIE]          [CLIENT]                          │ I
 E │              ──── witness table, faces north ────               │ D
 D │                                                                 │
   │            ▫ ▫ ▫ ▫ ▫ ▫ ▫ ▫      row 1                           │ P
 G │            ▫ ▫ ▫ ▫ ▫ ▫ ▫ ▫      row 2     (center aisle)        │ A
 L │            ▫ ▫ ▫ ▫ ▫ ▫ ▫ ▫      row 3                           │ N
 A │                                                  [ double doors ]│ E
 S │                                                                 │ L
 S │                                                                 │
   └───────────────────────────────────────────────────────────────┘
                         SOUTH: public seating, back of room
```

- **Window wall (west, frosted glass):** soft, even, shadowless daylight. It is on the **left** as seen from the public seats, looking north.
- **Solid wall (east):** pale oak paneling with a pair of double doors near the back (south-east).
- **Panel:** three seats on a low riser (about 15 cm) behind a long, shallowly curved pale-oak table. Seen from the public seats, left to right: **Panelist A**, the **Chair** (center), **Panelist B**. A small gooseneck microphone at each seat. No nameplates (names go in post).
- **Witness table:** plain pale oak, facing north, two chairs: **Sophie on the left (west)**, **the Client on the right (east)** as seen from the public seats. On it: two gooseneck microphones, a water pitcher with two glasses, and Sophie's worn dark-green paperback (the prop that travels from her office).
- **Public seating:** three rows of eight gray upholstered chairs with a center aisle. Six to ten people, scattered.

## Fixed set elements (the continuity checklist)

| Element | Exact description |
| --- | --- |
| Panel table | Long, shallow-curved pale-oak table on a low riser; three high-backed charcoal-gray chairs; a small gooseneck mic at each seat; no papers except one slim folder in front of the Chair |
| Back wall | Plain pale warm-gray; one large blank rectangular recessed panel in the middle (nothing on it) |
| Witness table | Plain pale oak, two chairs, two gooseneck mics, water pitcher, two glasses, Sophie's dark-green paperback |
| Window wall | West wall, continuous frosted glass, no view through it |
| East wall | Pale oak paneling, double doors near the back |
| Public seats | Three rows of eight gray upholstered chairs, center aisle |
| Floor, ceiling | Medium-gray carpet; acoustic drop ceiling with recessed lights |
| Not in this room | Bench, flags, seals, scales of justice, jury box, columns, crests, any readable text or logo |

## Lighting state (only one for the demo)

**Day, overcast-bright:** soft, even daylight from the frosted west wall plus the ceiling lights. Slight cool cast. No hard sun and no slatted shadows (that is Sophie's office). A second state is not needed for T3.

## Camera positions

| ID | Position | Used for |
| --- | --- | --- |
| `cam-h1` | Wide from the back of the public seats on the center aisle, eye level, looking north: backs of the public in the foreground, the witness table mid-frame (Sophie and the Client seen from behind), the panel on its riser at the far end | Establishing (sh01) |
| `cam-h2` | Witness side: from beside the witness table, south-east of it, looking up and north-west at the Chair in the center seat, with the edge of Panelist B in frame. The Chair looks **screen left** toward Sophie | Chair and Panelist A coverage (sh02, sh05a, sh06) |
| `cam-h3` | Panel side: from the east end of the panel table, behind Panelist B, looking south-west down at the witness table. Sophie looks up and **slightly screen right** of the lens toward the Chair; the Client sits screen left of her | Sophie and the Client coverage (sh03, sh04, sh05c) |
| `cam-h4` | From the riser looking south into the public rows | Public reaction (sh05b), a one-shot cameo |

**Eyeline rule:** `cam-h2` and `cam-h3` form a shot/reverse pair across the Sophie–Chair axis. The Chair looks screen left in `cam-h2`; Sophie looks screen right in `cam-h3`. If a take breaks this, reject or flip in the edit.

## Reference pack to generate (PROPOSED)

Images in Flow (Nano Banana 2.1, 16:9, x1, High quality), as for the office pack. Each view is made from the master as its only reference.

| File | View | People | Made from |
| --- | --- | --- | --- |
| `hearing-room-master-wide-day` | `cam-h1` | none | text only |
| `hearing-room-cam-h2-day` | `cam-h2` | none | master |
| `hearing-room-cam-h3-day` | `cam-h3` | none | master |
| `hearing-populated-wide-day` | `cam-h1` | panel of three, Sophie and the Client from behind, 6–10 public | master and the Chair's portrait |

The prompts are in [production/prompts/t3-hearing.md](../../../production/prompts/t3-hearing.md).

## Acceptance checks for the pack

1. All views show the same room: one frosted window wall, one solid wall with doors, the same panel table and three chairs, the same witness table, the same public rows.
2. It does **not** look like a courtroom: no bench, no flags, no seals, no jury box.
3. Window wall on the left in `cam-h1`; it follows from the floor plan in the other views.
4. No readable text or logos anywhere, and the wall panel is blank.
5. The populated wide shows exactly three panelists, exactly two people at the witness table (seen from behind), and 6–10 public, with no merged or duplicated bodies.
6. The showrunner approves the master before the other views are made.

## Decisions needed

1. Approve this concept (a pale, calm, non-courtroom review suite) before anything is generated.
2. Approve the floor plan, in particular Sophie on the west seat of the witness table and the panel order. After that, changes need a documented reason.

## Status of the pack

| File | State |
| --- | --- |
| `hearing-room-master-wide-day` | not generated |
| `hearing-room-cam-h2-day` | not generated |
| `hearing-room-cam-h3-day` | not generated |
| `hearing-populated-wide-day` | not generated |
