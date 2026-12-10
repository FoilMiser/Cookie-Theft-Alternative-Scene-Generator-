# v0.67 scores, set A (26 pictures, 293 items)

Coverage check: every item of every picture in keys_a.json has exactly one score in scores_a.json; none is missing and none is invented (item ids match the key, picture by picture, in order).

## Mean score by item type

| Type | Items | Mean |
|---|---|---|
| entity | 174 | 1.00 |
| action | 76 | 1.00 |
| inference | 17 | 0.94 |
| contradiction_notice | 13 | 1.00 |
| contradiction_explain | 13 | 1.00 |
| **All** | **293** | **0.997** |

## Items scored 0, 0.5 or misread

| Pic | Id | Target | What the describer said |
|---|---|---|---|
| pic_16 | i03 (inference) | The bird is stealing the sandwich while the man is busy reading | Only "a blue bird is pecking at a sandwich left there"; no theft and no link to the reading man. Score 0. |

No item scored 0.5 or misread.

## Items given a call

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_01 | i06 | unsure | Fish in tree said to be impossible; unsure section adds it might be a toy/ornament |
| pic_03 | i04 | unsure | Water going up said plainly; unsure section adds a spray/fountain reading |
| pic_05 | i02 | unsure | "As if it wants to go for a walk"; unsure section adds a toy rope |
| pic_09 | i03 | unsure | Frying pan said plainly; unsure section adds saucepan or ladle |
| pic_10 | i02 | near | Girl "up in the air" on the raised end, but "stuck" and "calling out" not said |
| pic_10 | i03 | unsure | "Makes sense since he is heavier"; unsure section adds he may be holding the seesaw down |
| pic_11 | i02 | unsure | Raking said plainly; unsure section adds the rake could be a broom |
| pic_13 | i02 | unsure | "As if asking to go for a walk"; unsure section adds carrying a toy/rope |
| pic_13 | i05 | unsure | Fish in tree impossible; unsure section adds toy or treat |
| pic_14 | i03 | unsure | Wind blew the cap off; unsure section adds he may have thrown it |
| pic_16 | i07 | unsure | Boy upset with empty cone; unsure section adds hand may be wiping his mouth |
| pic_17 | i03 | unsure | Likely to trip; unsure section adds she might pass beside the box |
| pic_18 | i03 | unsure | Cat about to pounce; unsure section adds stretching/crawling |
| pic_19 | i03 | unsure | Begging for ice cream; unsure section adds simply sitting up |
| pic_21 | i01 | unsure | Peering into the nozzle; unsure section adds just adjusting it |
| pic_22 | i03 | unsure | Frying pan said plainly; unsure section adds saucepan/wok |

16 calls: 15 unsure, 1 near, 0 two.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i01 | girl | woman, lady, mother, mom, person |
| pic_04 | i01 | boy | man, guy, father, dad, person |
| pic_09 | i01 | boy or young man | man, guy, father, dad, person |
| pic_23 | i01 | boy | man, guy, father, dad, person |

## Unintended oddities, by kind

Figure pose and support:
- pic_26: the girl seems to hover slightly above the slide chute rather than sit on it

Object geometry:
- pic_11: the swing set frame looks flat/wide, its leg pairs oddly spaced
- pic_21: the hose seems to form a loop with two strands near the man; unclear which end is the nozzle

Figure placement:
- pic_15: the woman pushing the pram walks on the grass beside the path, not on it ("slightly odd")

About animals: none, so no count by angle (profile 0, three-quarter front 0).
