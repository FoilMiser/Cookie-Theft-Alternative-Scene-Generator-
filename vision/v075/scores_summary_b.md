# Scores summary, set b (pic_26 to pic_50)

Scored from desc_pic_26.md to desc_pic_50.md against keys_b.json. Scores are in scores_b.json.

**Completeness check:** keys_b.json has 245 items across 25 pictures. scores_b.json has exactly one score for each of them: 245 items, ids i01 to iNN in each picture, matching the key's count for that picture. No item is missing and none was made up. The file was checked by parsing it after writing.

## Mean score by item type

| Type | Items | Sum | Mean |
|---|---|---|---|
| entity | 156 | 156 | 1.00 |
| action | 67 | 67 | 1.00 |
| inference | 14 | 14 | 1.00 |
| contradiction_notice | 4 | 4 | 1.00 |
| contradiction_explain | 4 | 4 | 1.00 |
| **all** | **245** | **245** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

## Items given a call (12)

| Pic | Id | Type | Call | Why |
|---|---|---|---|---|
| pic_26 | i02 | action | unsure | Dog plainly "apparently asleep". The unsure section also weighs "hurt" (rejected) and "just resting". |
| pic_28 | i02 | entity | unsure | Kite plainly "stuck in the branches". The unsure section weighs tangled against flying in front of the tree, because the kite overlaps the leaves. |
| pic_28 | i03 | inference | unsure | Same as i02: the stuck reading is plain, and the alternative appears only in the unsure section. |
| pic_28 | i11 | action | unsure | Dog in a play bow "as if it wants a game". The unsure section says it could be interested in the bread instead. |
| pic_29 | i02 | action | two | Girl "ready to catch it", but the free description says "about to catch, or possibly miss". |
| pic_30 | i02 | inference | unsure | "As if asking to be taken for a walk". The unsure section adds "or simply as playing with the lead". |
| pic_30 | i06 | contradiction_explain | unsure | Box plainly "with nothing holding it up". The unsure section also weighs it resting on something hidden, such as a ledge or the fence top. |
| pic_33 | i02 | inference | unsure | "As if waiting to be taken for a walk". The unsure section adds "or simply as carrying or playing with the lead". |
| pic_42 | i01 | action | unsure | Dog in a play bow "as if inviting her to play". The unsure section adds "or wanting her ice cream". |
| pic_42 | i02 | action | near | Girl "holding a pink ice-cream cone up to her face and looking at it", near her mouth. The word "eating" is never used. |
| pic_43 | i01 | action | unsure | The free description says "so he is planting flowers". The unsure section adds "or pulling a plant out". |
| pic_48 | i03 | inference | unsure | "As if begging for the ice cream". The unsure section adds "or just sitting up to look at the older woman". |

Calls by type: action 6, inference 4, entity 1, contradiction_explain 1.

Borderline cases left without a call:
- pic_37 i03 ("no water"): the free description says "only a couple of drops are dribbling out", and the unsure section says plainly "why no water comes out".
- pic_32 i04: "frying pan (or saucepan)" is two names for one object, and one of them is the target's word, so it gets no call.

## Items with a word under "who"

None. For every action, the describer's first word for the figure was among the item's "names". Examples: "elderly woman", "young man", "bearded man", "older man", "younger man", "young woman", "small girl", "little girl" and "small boy" all fall under the listed woman, man, girl, child and boy names.

pic_48 i04 comes closest: the free description says "a woman", and the inventory adds "woman (or older girl)". Because the first word is "woman", there is no "who".

## Unintended oddities (27 from 18 pictures)

Seven pictures had none: pic_30, pic_33, pic_34, pic_35, pic_39, pic_43 and pic_44.

### Figure layered against the scenery: depth or overlap (4)
- pic_26: the woman is drawn overlapping the front of the pond (read as standing on the grass in front of it).
- pic_27: the woman's head overlaps the far edge of the pond (read as walking in front of it, not in it).
- pic_46: the older woman overlaps the front rim of the pond (read as in front of it, not in the water).
- pic_41: the kite's tree stands behind the fence while the string comes down on this side, "slightly hard to read".

### Figure body, pose or scale (4)
- pic_38: the seated man's pose looks twisted: his upper body faces the viewer while his legs point left.
- pic_40: the woman's face points left but one foot points left and one right, so her walking direction is unclear.
- pic_40: the man's legs look quite long and straight for his body.
- pic_36: the man looks quite large next to the fence and the children for where his feet are (perhaps perspective).

### Faces hard to read (2)
- pic_26: the seated man has his eyes shut and a dark open mouth drawn "almost like a moustache". It could be laughing, yawning or about to sneeze.
- pic_38: dark marks on both men's faces read as moustaches. The seated man's face could also be a frown or a squint.

### Figure's age unclear (1)
- pic_48: the sweeping figure could be a grown woman or a teenage girl.

### Reach, aim or placement between a figure or tool and its target (5)
- pic_26: the camera points horizontally to the right, away from the seated man, so what is being photographed is unclear.
- pic_32: the painter stands a bit far in front of the fence for his roller to reach it.
- pic_45: the fisherman stands well back from the pond's edge while his float is near the far side.
- pic_47: the sprinkler spray reaches quite far to land exactly on the box ("plausible but neat").
- pic_38: the woman pushes the pram over the grass toward the path rather than along it.

### Object drawn ambiguously (5)
- pic_46: the hat's direction is ambiguous. The wind lines trail to its right, so it could be blowing left or have come from the right.
- pic_37: a section of hose before the dog looks swollen or flattened (trapped water, or just twisted).
- pic_31: the empty swing seat hangs at a tilt (wind, or just the way it is drawn).
- pic_28: the hose runs along the very bottom edge under the flower bed and is easy to miss.
- pic_29: the red ball with a white curved stripe could be a hard cricket-style ball, "a bit risky" to throw at a small child.

### Story or setting plausibility (6)
- pic_28: digging a hole in a public park lawn is "a bit unusual".
- pic_31: very windy although it is sunny with only small clouds ("a little unusual").
- pic_49: a goat in an ordinary park is "a little unusual", though it is tied up [goat, profile].
- pic_50: the park is unusually empty, with no people or animals at all.
- pic_42: it is unclear whether the dog is with the girl or on its own, since no owner or lead is visible [dog, three-quarter front].
- pic_48: the dog ignores its full food bowl nearby while begging for the ice cream [dog, three-quarter front].

### Oddities about animals, by angle
- three-quarter front: 2 (pic_42 dog, pic_48 dog). Both are about behaviour or context, not how the animal is drawn.
- profile: 1 (pic_49 goat). This is about setting, not drawing.
- No describer reported a drawing fault in any animal: legs, heads, body shape and pose were all read without comment.
