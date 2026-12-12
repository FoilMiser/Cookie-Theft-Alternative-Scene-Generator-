# Scores summary, set f (pic_126 to pic_149)

Scored from desc_pic_126.md to desc_pic_149.md against keys_f.json. Full per-item scores are in scores_f.json.

## Coverage check

Every item of every picture in keys_f.json has exactly one score: 24 pictures and 225 items, with item ids matching the key for each picture (i01 to iN). No item is missing and none was invented. scores_f.json was parsed after writing and its item count per picture matched the key.

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| entity | 141 | 1.00 |
| action | 64 | 1.00 |
| inference | 12 | 1.00 |
| contradiction_notice | 4 | 1.00 |
| contradiction_explain | 4 | 1.00 |
| **All items** | **225** | **1.00** |

## Items scored 0, 0.5 or misread

None. All 225 items scored 1.

## Items given a "call"

All 11 calls are "unsure". In each case the free description and the inventory state the target plainly, and another reading appears only in the "unsure or ambiguous" section. There are no "two" or "near" calls.

| Pic | Id | Type | Call | Why |
|---|---|---|---|---|
| pic_126 | i03 | action (teenager feeding the birds) | unsure | The unsure section says the red bird could also be a small red chicken or a toy. |
| pic_131 | i02 | inference (dog wants a walk) | unsure | The unsure section says the dog may just be carrying its lead. |
| pic_131 | i05 | contradiction_explain (giant fork for a broom) | unsure | The unsure section allows a garden rake or fork reading, though it favours cutlery. |
| pic_135 | i03 | inference (bird steals the sandwich while the man reads) | unsure | The unsure section says the sandwich could belong to someone else. |
| pic_135 | i06 | inference (woman will trip over the box) | unsure | The unsure section says she may walk past the box. |
| pic_136 | i03 | inference (dog wants the food) | unsure | The unsure section says the dog may just be sitting and watching the boy. |
| pic_138 | i05 | action (child with an empty cone, upset) | unsure | The unsure section says the hand-to-mouth pose could be the child licking their fingers. |
| pic_141 | i03 | inference (grandmother will trip over the box) | unsure | The unsure section says she may or may not actually trip. |
| pic_143 | i03 | contradiction_explain (water goes up) | unsure | The unsure section offers a stream falling onto the spout from above as the other reading, while still calling it impossible. |
| pic_149 | i06 | entity (kite caught in the tree) | unsure | The unsure section says the kite might be flying just in front of the tree. |
| pic_149 | i07 | inference (kite got stuck in the tree) | unsure | Same alternative reading as i06. |

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_135 | i04 (woman reading while walking) | girl | woman, lady, mother, mom, person |

I counted "elderly woman", "older woman", "young woman" and "older man" as within the names (old woman, older woman, woman, man), so they get no "who" entry.

## Unintended oddities (9 in total, in 7 pictures)

Grouped by kind:

**Activity or setting plausibility (3)**
- pic_139: fishing in such a small, ornamental park pond looks a little unusual.
- pic_145: a goat in a public park is unusual, though it is tethered [goat, three-quarter front].
- pic_145: fishing in a small park pond is slightly unusual.

**Object placement or scale (2)**
- pic_129: the lamp post stands alone on open grass, away from the path, and looks very tall for its surroundings.
- pic_140: the lamp post stands alone on the grass rather than beside the path.

**Physics or internal consistency (2)**
- pic_131: the washing blows sideways in a breeze while the swing seat hangs perfectly still.
- pic_146: the kite string lies slack in a loop on the ground before rising to the boy's hand, which is odd if the kite is pulling on it.

**Animal drawing or identity (1)**
- pic_126: the small red bird is drawn roughly and could be read as a small red chicken or a toy [bird, three-quarter front].

**Story logic (1)**
- pic_126: it is odd that the boy feeds a small bird on the grass while the duck on the pond is left out [duck, profile].

**Oddities about animals, counted by angle**

| Angle | Count | Oddities |
|---|---|---|
| three-quarter front | 2 | pic_126 bird (roughly drawn, could be a chicken or a toy); pic_145 goat (a goat in a park) |
| profile | 1 | pic_126 duck (left out while the bird is fed) |
