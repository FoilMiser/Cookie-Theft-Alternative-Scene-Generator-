# v0.71 picture descriptions, key A: score summary

26 pictures (pic_01 to pic_26), 270 scored items.

Completeness check: every item of every picture in keys_a.json has exactly one score in scores_a.json. Each picture has the same item count as the key and the same ids, in order (i01 to the last id). No item is missing and none was invented. The JSON parses cleanly after writing.

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| entity | 160 | 1.00 |
| action | 75 | 1.00 |
| inference | 17 | 1.00 |
| contradiction_notice | 9 | 1.00 |
| contradiction_explain | 9 | 1.00 |
| **all** | **270** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

## Items given a "call" (21)

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_01 | i02 (kite caught in the tree) | unsure | Free description says "caught in the leaves"; the unsure section adds that it could be flying just behind the tree. |
| pic_01 | i03 (kite got stuck) | unsure | Same flying-behind-the-tree reading, offered only in the unsure section. |
| pic_01 | i06 (duck has come to eat the bread) | near | Says the duck is "swimming towards bits of bread"; wanting or eating the bread is implied, not said. |
| pic_03 | i02 (bird pulling bread off the sandwich) | two | Free description: "pecking at or about to steal", so it is not settled whether the bird is already acting. |
| pic_04 | i01 (dog sleeping) | unsure | "as if asleep"; the unsure section adds that it could be hurt or unwell. |
| pic_10 | i06 (something wrong with the wheelbarrow) | unsure | "looks odd for a wheel"; the unsure section adds that it could be a crudely drawn round wheel. |
| pic_10 | i07 (square wheels) | unsure | "drawn as a square with crossed spokes"; same crude-round-wheel alternative in the unsure section. |
| pic_12 | i04 (child let go of a balloon) | unsure | "the child has just let go of it"; the unsure section says it is not certain the balloon was ever this child's. |
| pic_16 | i01 (girl building a sandcastle) | near | Crouching in the sandpit beside the sandcastle, holding a spade; building or playing is not said. |
| pic_17 | i02 (dog wants a walk) | unsure | "as if it wants to be taken for a walk"; the unsure section adds that it could simply be carrying the lead. |
| pic_17 | i05 (something wrong with the box) | unsure | "Strangely... floating"; the unsure section suggests it could rest on something far in the background, then dismisses that. |
| pic_17 | i06 (box floating with nothing holding it up) | unsure | Same background-support alternative, in the unsure section only. |
| pic_19 | i01 (grandfather painting the fence) | unsure | Painting is plain; the unsure section says the roller is not quite touching the fence and raises "just holding it up". |
| pic_20 | i02 (girl eating ice cream) | two | Free description: "licking or holding up" the cone. The inventory says "eating". |
| pic_22 | i01 (man looking into the hose nozzle) | unsure | Peering into the nozzle is plain; the unsure section adds "simply as about to spray". |
| pic_22 | i04 (dog blocking the water) | unsure | Blocked hose under the dog is plain; the same "about to spray" alternative appears in the unsure section. |
| pic_22 | i08 (girl's ball stuck in the tree) | unsure | "stuck in the tree"; the unsure section adds that it could be resting on the branch. |
| pic_25 | i02 (dog begging) | unsure | Begging is plain; the unsure section adds "just sitting up to be friendly". |
| pic_25 | i03 (dog wants the food) | unsure | "probably hoping for some ice cream"; same friendly alternative in the unsure section. |
| pic_25 | i06 (duck has come to eat the bread) | near | Says the duck is "swimming toward the floating pieces"; wanting or eating them is implied, not said. |
| pic_26 | i01 (grandfather planting) | unsure | Planting is plain; the unsure section adds that he could be pulling a plant out. |

Not counted as calls: pic_08 i03 and pic_23 i03, where the pan is named "frying pan" and the unsure section adds "saucepan", "ladle" or "wok-type pan". Each is a second name for the same object and one of the names is the target's word.

## Items with a word under "who" (3)

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_08 | i01 (man watering with a frying pan) | boy | man, guy, father, dad, person |
| pic_21 | i03 (teenager taking a photo) | young man or teenager | teenager, teen, boy, girl, kid, young person |
| pic_22 | i01 (man looking into the hose) | boy | man, guy, father, dad, person |

Treated as matching the names, so nothing under "who":
- "elderly woman" for the grandmother (pic_17 i03, pic_21 i01) was counted as "old woman".
- "young man or teenage boy" for the man sweeping (pic_26 i02) starts with "young man", so it was counted as "man".

## Unintended oddities (12 across 10 pictures)

**Unused watering can beside the frying-pan watering (2)**
- pic_08: an unused watering can stands right by the boy's feet while he waters with a pan.
- pic_23: an unused watering can stands right next to the woman while she waters with a frying pan.

**Unusual placement or activity for the setting (3)**
- pic_01: a man is digging a hole in the middle of the park lawn, which seems unusual for a park.
- pic_05: the lamp post stands alone in the open grass instead of beside the path.
- pic_25: a goat tethered to a stake in a public park is a bit unusual [goat, profile].

**Motion or contact that does not quite fit (3)**
- pic_19: the paint roller is not quite touching the painted planks.
- pic_23: the water pours from the pan in a steady stream, like a jug, which looks unrealistic.
- pic_24: there are motion lines under the swing seat, but the ropes hang straight down.

**Layout and legibility (2)**
- pic_12: the escaping red balloon is drawn far above and to the left of the child, so it is not certain it was the child's.
- pic_19: the sweeping boy is hard to see; he overlaps the gate and fence and is partly cut off by the edge of the path.

**Scale (1)**
- pic_03: the bird is quite large for the sandwich and the bench [bird, profile].

**Scene purpose (1)**
- pic_02: with no people in the scene, it is unclear what the ladder is for, and nothing nearby needs it.

**Oddities about animals, by angle**
- profile: 2 (pic_03 bird, pic_25 goat)
- three-quarter front: 0
