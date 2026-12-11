# v0.70 scores, set a (26 pictures, 270 items)

Scored from desc_pic_01.md to desc_pic_26.md against keys_a.json only.

**Completeness check:** every item of every picture in keys_a.json has exactly one score in scores_a.json. Each picture's ids run from i01 to its last id with no gaps, so none is missing. No id that is not in the key was added, so none is invented. The JSON was parsed again after it was written: 270 items, all scored.

## Mean score by item type

| Item type | Items | Mean score | Calls (two / unsure / near) |
|---|---|---|---|
| entity | 160 | 1.00 | 0 / 0 / 0 |
| action | 75 | 1.00 | 1 / 12 / 0 |
| inference | 17 | 1.00 | 0 / 5 / 2 |
| contradiction_notice | 9 | 1.00 | 0 / 1 / 0 |
| contradiction_explain | 9 | 1.00 | 0 / 4 / 0 |
| **all** | **270** | **1.00** | **1 / 21 / 2** |

## Items scored 0, 0.5 or misread

None. All 270 items scored 1.

## Items given a "call" (24)

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_01 | i06 | near | The duck is "swimming toward" the floating crumbs. That it came for the food is implied, but eating is never stated. |
| pic_03 | i02 | unsure | Bird "pecking or pulling at" the sandwich. The unsure section adds that it may just be drawn as an open sandwich. |
| pic_04 | i01 | unsure | Dog "apparently asleep". The unsure section adds "cowering or hiding". |
| pic_06 | i01 | two | He sits on the low end, plainly said. The inventory gives his gaze as "looking down or toward the girl", but the target is looking up at her. |
| pic_06 | i02 | unsure | "As if she is stuck up in the air". The unsure section offers a neutral look and "playing normally". Calling out is not mentioned. |
| pic_06 | i03 | unsure | "Stuck up in the air because he is much heavier". The unsure section offers "simply heavier and they are playing normally". |
| pic_08 | i03 | unsure | Frying pan instead of the watering can. The unsure section adds "some kind of scoop or ladle". |
| pic_09 | i03 | unsure | Wind blew the cap off. The unsure section adds "thrown up by the man". |
| pic_10 | i02 | unsure | Cat "crouched low". The unsure section adds "just walking along the fence". |
| pic_10 | i04 | unsure | Cat "about to spring at" the bird. Same walking alternative. |
| pic_12 | i02 | unsure | Child reaching up, upset. The unsure section offers pointing and "concentrating". |
| pic_17 | i02 | unsure | Dog "wants to be taken for a walk". The unsure section adds "just carrying the lead around". |
| pic_17 | i06 | unsure | Box floating with nothing holding it. The unsure section adds "being thrown/falling". |
| pic_20 | i01 | unsure | Child partway down the slide. The unsure section adds "sitting still near the top". |
| pic_23 | i03 | unsure | Frying pan instead of the watering can. The unsure section adds "a saucepan or a ladle". |
| pic_24 | i02 | unsure | Woman planting. The unsure section adds "pulling a plant out". |
| pic_24 | i05 | unsure | Box floating with nothing holding it. The unsure section adds "some unseen high surface". |
| pic_25 | i02 | unsure | Dog begging for the ice cream. The unsure section adds "just sitting up for attention". |
| pic_25 | i03 | unsure | "Apparently begging for the ice cream". Same alternative. |
| pic_25 | i06 | near | The duck is "swimming ... toward the floating pieces" of bread. Eating is not stated. |
| pic_25 | i07 | unsure | Man in a sitting pose, drinking. The unsure section adds "crouching/squatting". |
| pic_25 | i08 | unsure | "Appears to be sitting on thin air". Same squatting alternative. |
| pic_25 | i09 | unsure | "No bench, chair or anything under him". Same squatting alternative. |
| pic_26 | i01 | unsure | Elderly man planting. The unsure section adds "lifting it out". |

## Items with a word under "who" (1)

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_08 | i01 | boy | man, guy, father, dad, person |

"Elderly man" (pic_26 i01) and "elderly woman" (pic_21 i01) were counted as within "old man" and "old woman", so they have no "who" entry.

## Unintended oddities (13, in 11 pictures), grouped by kind

**Tall pole objects standing alone in open grass (3)**
- pic_03: the lamp post and bin stand alone in open grass, away from the path ("a little odd").
- pic_05: the lamp post is very tall compared with everything else and stands alone in open grass, away from the path.
- pic_26: the birdhouse pole is very tall and stands alone on the lawn, so at first glance it could be taken for a lamp post.

**Physical consistency (3)**
- pic_08: more water pours from the frying pan than a pan could hold, and it is unclear where the water came from.
- pic_23: the water stream from the shallow frying pan is too long and steady to be realistic.
- pic_09: the swing seat hangs perfectly still although the wind is strong enough to blow a hat away.

The two frying-pan points come with the intended frying-pan contradiction.

**Drawing or rendering details (2)**
- pic_14: the running woman's shadow is a large grey oval, offset to the right of her feet.
- pic_16: the slide platform has only a single, rather thin back support post.

**Scene or story unclear (2)**
- pic_02: there are no people or animals, so it is unclear whether anything is meant to be happening.
- pic_14: it is unclear why the woman is running (hurrying or fleeing), since nothing is chasing her.

**Figure placement (1)**
- pic_03: the boy sits at the very left edge of the bench with his legs over the path, almost off the end.

**Prop placement or ownership (1)**
- pic_22: the pot of pink paint sits nearer the seated boy than the painter, so it is unclear whose it is.

**Animals (1)**
- pic_25: a goat in a public park is a bit unusual (it is tethered and grazing) [goat, profile].

Animal oddities by angle: profile 1, three-quarter front 0.
