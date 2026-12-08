# The Chair (Integrity Index review panel)

**Status:** PROPOSED (2026-12-08), made for the T3 hearing test. **Not created in Flow**, no portrait yet, no voice chosen. She is an unnamed, one-off demo character, not canon, and she is **not** Professor Elena Salazar (see "Decision needed").

## Why she gets a reference pack

She speaks in two shots (sh02 and sh06) and is in the wide and the cutaways, and the test is whether a **second speaking character** keeps her face and her voice across shots. So she is reused and gets a portrait, a Flow character and a voice, like Sophie. The two other panelists do not: they are described in prose and held by the populated wide image.

## Look (PROPOSED)

A woman of about 55. Silver-gray chin-length bob, parted on one side. Dark rectangular reading glasses, worn on her nose. Charcoal tailored suit, white blouse, small pearl studs. Fair skin, no jewelry other than the studs. Upright, still, with a faint "I have heard this before" expression. Courteous, never warm.

The look differs from Sophie's on purpose: gray against burgundy, silver against dark waves, still against quick.

## Role in T3

The credible opponent: she makes a serious, reliance-based case that Sophie's client wronged his employees, and in the last shot she turns Sophie's own standard on her. She should not read as a villain. Dry and fair.

## Voice (PROPOSED, to be chosen by ear)

Flow's built-in voice list (read on 2026-11-23; see [Sophie's record](../sophie-goodman/flow-character.md#shortlist-proposed-2026-11-23)) includes **Gacrux — "Female, mature, mid pitch"**, which the Sophie shortlist rejected as too old for a late-twenties advocate. It is the natural first candidate for a woman of fifty-five. The sample file follows the pattern Flow uses for previews: [Gacrux.wav](https://www.gstatic.com/aitestkitchen/voices/samples/Gacrux.wav). The agent has **not listened** to it.

| Voice | Flow's description | Why |
| --- | --- | --- |
| **Gacrux** (first choice) | Female, mature, mid pitch | Age and authority; clearly unlike Sophie's Kore |
| Sulafat | Female, warm, mid pitch | Backup if Gacrux is too gravelly; add a dry performance text so it isn't warm |
| Vindemiatrix | Female, gentle, mid pitch | Backup for a quieter, more courteous opponent |

**Performance text (PROPOSED)** for Flow's **Customise performance** field, the same method as Sophie's v02 (custom voice on top of a base voice; Omni Flash, Ingredients only):

```text
A woman in her fifties with a General American accent. Measured, dry and institutional: an even, unhurried pace with clear consonants and calm authority that never raises its volume. Courteous but unmoved. Not warm, not theatrical, not breathy, not sing-song or announcer-like.
```

**Sample dialogue** (108 of 120 characters, her first line): `Your client let two hundred people believe their jobs were safe. Good outcomes don't erase a broken promise.`

The performance setting has to be previewed before it is trusted (Sophie's v01 text made her about 20% slower than plain Kore, though it asked for "quick, crisp"); see Sophie's record for the method and the forum report that the field is not always honored.

## Flow character (PROPOSED)

Name: **Integrity Index Chair**. Info text, kept short and visual like Sophie's:

```text
A woman of about 55, the chair of a private ethics-rating organization's review panel in Albuquerque in 2030. Silver-gray chin-length bob parted to one side, dark rectangular reading glasses, charcoal tailored suit, white blouse, small pearl stud earrings. Still, upright, courteous and unmoved. Speaks measured American English with calm authority; dry, never warm, never loud.
```

Create it with AAO once the portrait is approved (free with `--image`):

```bash
uv run aao flow new-character c9df3f16-dbf1-459b-a447-b20fbd978552 --name "Integrity Index Chair" --image <portrait.jpg> --info "<info text>" --voice Gacrux
```

AAO cannot set a performance text on a voice (gap 4 in [spec/flow-automation.md](../../../spec/flow-automation.md)); that step is by hand, as for Sophie.

## Portrait prompt (PROPOSED)

Same template as Sophie's age-27 portrait. Image mode, Nano Banana 2.1, 16:9, x1:

```text
A realistic television casting reference photograph of a fictional woman, age about 55. Silver-gray chin-length bob parted to one side, dark rectangular reading glasses worn on her nose, fair skin with natural fine lines, subtle makeup, small pearl stud earrings, white blouse under a charcoal tailored suit jacket. Upright, calm, courteous and unmoved expression. Neutral light gray studio background, soft even lighting, camera at eye level, shoulders and face unobscured. No writing, posters, props, extra people, watermarks or stylization. This is a consistent original fictional character design, not a portrait of a real actor.
```

Make three takes, as for Sophie, and let the showrunner choose. Then a full-body triptych (front, three-quarter, back) for the character's Body image, using the same method as Sophie's.

## Status

| Item | State |
| --- | --- |
| Portrait | not generated |
| Body triptych | not generated |
| Flow character | not created |
| Voice | not chosen (Gacrux proposed, not heard) |

## Decision needed

Is she a **one-off demo panelist** (default) or a **stand-in for Professor Elena Salazar**? Salazar (PROPOSED in `story/characters/supporting-cast.md`) is a credible academic rival and former mentor. If the chair were Salazar, this look and voice would become hers for the season, which is a larger commitment than a test needs. Default: one-off and unnamed.
