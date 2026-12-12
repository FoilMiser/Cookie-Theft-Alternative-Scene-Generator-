# Scores summary, set B (pic_26 to pic_50)

Scored from desc_pic_26.md to desc_pic_50.md against keys_b.json. The per-item scores are in scores_b.json.

## Completeness check

There are 25 pictures and 245 items, and every item in keys_b.json has exactly one score. I compared the item ids with the key for each picture: none is missing and none was added. The per-picture counts are 10, 9, 15, 9, 10, 10, 9, 8, 8, 10, 8, 13, 10, 7, 8, 9, 8, 8, 11, 9, 12, 9, 11, 16 and 8. The JSON parses, and every "call" that is not null belongs to a score of 1.

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| entity | 156 | 1.00 |
| action | 67 | 1.00 |
| inference | 14 | 1.00 |
| contradiction_notice | 4 | 1.00 |
| contradiction_explain | 4 | 1.00 |
| **All items** | **245** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every one of the 245 items scored 1.

## Items scored 1 as a judgement call (18)

### "unsure" (14): the target is stated plainly, and another reading appears only in the unsure section

| Pic | Item | Why it is a call |
|---|---|---|
| pic_28 | i02 kite caught in the tree | The unsure section says the kite could be flying just in front of the tree. |
| pic_28 | i03 kite got stuck (inference) | Same alternative: flying in front of the tree. |
| pic_29 | i02 girl catching the ball | The unsure section says the ball might sail over her head. |
| pic_30 | i02 dog wants a walk (inference) | Alternative: the dog has simply picked up its lead. |
| pic_31 | i03 wind blew the hat off (inference) | Alternative: the man tossed the cap up himself. |
| pic_32 | i04 watering with a frying pan (contradiction_explain) | The pan "might alternatively be read as a saucepan or a scoop". |
| pic_33 | i02 dog wants a walk (inference) | Alternative: the dog is just carrying its lead around. |
| pic_37 | i01 woman looking into the nozzle | Alternative: she is about to drink from it. |
| pic_37 | i04 dog blocking the water (inference) | The flattened bulge in the hose "could also be read as just a lump or a drawing quirk". |
| pic_43 | i01 grandfather planting flowers | Alternative: he is pulling the seedling out. |
| pic_46 | i03 wind blew the woman's hat off (inference) | Alternative: a hat that blew in from somewhere else. |
| pic_48 | i02 dog begging, looking up at the food | Alternative: the dog is just sitting up to be noticed or petted. |
| pic_48 | i03 dog wants the food (inference) | Same alternative: wants to be noticed or petted. |
| pic_49 | i04 girl with an empty cone, upset | Alternative: she is shocked, or eating something. |

### "near" (3): the score is 1 for a near word, or for a target only partly said

| Pic | Item | Why it is a call |
|---|---|---|
| pic_28 | i04 grandfather throwing bread to the ducks | The describer says "tossing crumbs" to the duck, not bread, and never says "feeding". |
| pic_28 | i06 duck has come to eat the bread (inference) | The duck is "swimming toward the floating crumbs". The intent to eat is implied, not stated. |
| pic_37 | i03 no water is coming out | The free description says "only a small drop coming out". The words "no water comes out" appear only in the unsure section. |

### "two" (1): another reading stands beside the target in the free description

| Pic | Item | Why it is a call |
|---|---|---|
| pic_42 | i01 dog is playing | The free description says the dog "looks as if it wants to play". It also says "or perhaps interested in her ice cream". |

## Items with a word under "who"

None. In every picture the describer's first word for each acting figure is one of the item's names. Two figures were named with a hedge, but the first word was still in the names, so "who" stays null. Neither hedge is a call:
- pic_36 i03 (names: man, guy, father, dad, person): "a tall person who looks like a man or older boy". The first word is "person", which is in the names.
- pic_44 i01 (names: woman, lady, mother, mom, person): "a young woman (or older girl)". The first word is "woman", which is in the names.

## Unintended oddities (5 across 5 pictures; 20 pictures had none)

### Figure pose or drawing
- pic_39: the woman's body and arms face right, but her shoes seem to point left. The describer suggests a twisted pose or the drawing style.

### Physics or wind consistency
- pic_46: the wind blows the hat, the leaves and the flowers. The woman's ponytail, the other woman's clothes and the trees show no sign of wind.

### Implausible quantity
- pic_32: the steady stream pouring from the shallow frying pan is more water than such a pan could plausibly hold. This sits next to the intended frying-pan oddity, but it is a separate point.

### Odd behaviour or activity
- pic_28: a man digging a hole in the middle of a public park lawn is "a bit unusual".
- pic_48: the dog begs for the ice cream while its own full food bowl sits ignored nearby [dog, three-quarter front]. The describer calls this "the funny part".

### Oddities about animals, counted by angle
| Angle | Count | Pictures |
|---|---|---|
| three-quarter front | 1 | pic_48 (dog) |
| profile | 0 | none |

No describer reported floating objects, objects passing through people or wrong body parts beyond the scored contradictions. Several explicitly said "nothing floats or passes through anything".
