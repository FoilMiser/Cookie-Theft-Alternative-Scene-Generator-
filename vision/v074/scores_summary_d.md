# Scores summary, set d (pic_76 to pic_100)

Coverage check: keys_d.json holds 25 pictures and 255 items. scores_d.json scores all 255 of them, one score each. None is missing, none is invented, and every picture's ids run i01 to its last key id with no gaps. Item counts: pic_76 10, pic_77 9, pic_78 8, pic_79 9, pic_80 9, pic_81 6, pic_82 8, pic_83 13, pic_84 25, pic_85 11, pic_86 13, pic_87 11, pic_88 14, pic_89 8, pic_90 11, pic_91 11, pic_92 9, pic_93 8, pic_94 14, pic_95 10, pic_96 9, pic_97 8, pic_98 5, pic_99 7, pic_100 9. I read the written file back and it parses as valid JSON.

## Mean score by item type

| Type | Items | Mean score |
|---|---|---|
| entity | 158 | 1.00 |
| action | 67 | 1.00 |
| inference | 14 | 1.00 |
| contradiction_notice | 8 | 1.00 |
| contradiction_explain | 8 | 1.00 |
| **all** | **255** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

Two seesaw items get full credit without one part of the target. The key accepts "up in the air" and "stuck at the top" on their own:
- pic_77 i02 and pic_97 i02: "A girl is stuck up in the air on the seesaw, calling out". The describers say she is stuck up high and looks worried or surprised. Neither mentions calling out.

## Items given a "call" (18: 15 unsure, 2 two, 1 near)

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_78 | i01 | unsure | Sandcastle building is stated plainly. The unsure section adds that she might be about to knock part of it down. |
| pic_80 | i02 | unsure | Waving is stated plainly. The unsure section adds she could be raising a hand to ask or call for something. |
| pic_82 | i01 | unsure | "Seems to be jumping for joy" is stated plainly. The unsure section adds "or just playing". |
| pic_83 | i01 | unsure | Peering into the nozzle is stated plainly. The unsure section adds he could simply be adjusting it. |
| pic_83 | i04 | unsure | The free description says the dog's weight is blocking the water. The unsure section adds the hose bulge could be a drawing quirk. |
| pic_84 | i03 | near | The inference appears only in the unsure section: the man "does not seem to notice the bird eating the sandwich". The describer also says it is "unclear whether the sandwich is his", so the theft itself is never stated. |
| pic_84 | i07 | unsure | The empty cone and dismay are stated plainly. The unsure section adds the hand at his mouth could mean he is licking his fingers. |
| pic_87 | i02 | two | The free description says the bird is "about to steal the sandwich, or is already pulling at it". |
| pic_88 | i02 | unsure | "Oddly, the water curves upward" is stated plainly. The unsure section offers a second reading (a spray or hose-like jet) and then rejects it. |
| pic_88 | i06 | unsure | "About to walk into it or trip over it" is stated plainly. The unsure section adds his next step might miss the box. |
| pic_90 | i01 | unsure | Reaching for the flying cap is stated plainly. The unsure section adds he could have thrown it up himself. |
| pic_90 | i03 | unsure | "The wind has just blown his cap off" is stated plainly. The unsure section adds he may have thrown it, or it may have blown in from elsewhere. |
| pic_92 | i03 | unsure | "About to pounce on the bird" is stated plainly. The unsure section adds the cat might just be crouching or creeping along. |
| pic_92 | i05 | unsure | Jumping, happy or excited, is stated plainly. The unsure section adds he might be jumping to reach something. |
| pic_94 | i04 | unsure | The dog squashing the hose and blocking the water is stated plainly. The unsure section adds the bulge could be a loose coil or kink. |
| pic_94 | i07 | unsure | "Nothing supports it, which looks impossible" is stated plainly. The unsure section adds the box might rest on something far behind the hedge. |
| pic_94 | i08 | unsure | The box hanging in mid-air is stated plainly. The unsure section offers the same alternative as for i07. |
| pic_99 | i01 | two | The free description says "as if jumping for joy or doing a star jump". |

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_91 | i01 (A man is sweeping) | boy | man, guy, father, dad, person |

Not recorded under "who": in pic_79 i04 (A man is eating an ice cream) the figure is called a "young man or older boy". The first word, "young man", falls within the names, so "who" is null. The unsure section also says it is hard to tell whether he is a teenager or a young adult.

## Unintended oddities (3, all outside scored items)

Grouped by kind:
- **Gesture with no visible target (1):** pic_80. It is unclear whom the child is waving at, since the man is looking down and nobody else is visible.
- **Look-alike figures (1):** pic_95. The two women look very similar (same hairstyle and skin tone).
- **Stray water drop (1):** pic_100. A drop of water seems to fall from the laundry basket sitting on the grass.

**Animals:** no oddity was reported about any animal. Count by angle: profile 0, three-quarter front 0.

Left out as hedges about small details, which the describers did not present as wrong:
- pic_84: the cat's pink ear marks could be read as a little bow [cat, three-quarter front].
- pic_93: the bench looks slightly small for the woman.
- pic_81: the watering can is small in the boy's hand.
- pic_99: the boy is high above his shadow.
- pic_83: the hose bulge might be a drawing quirk. The bulge is the intended blocked-hose cue.
- pic_85: sweeping leaves on a sunny day is a little unseasonal.
- pic_91: the man's head direction is ambiguous.
- pic_76: the motion lines are under the swing seat.
- pic_77: the sandpit child kneels partly on the box edge.
- pic_82, pic_92, pic_99: it is unclear why the boy is jumping.

Also noted: in pic_94 the describer reports a small dark bird perched on the floating box. The key lists only a dog for that picture. The describer did not call the bird odd in itself.
