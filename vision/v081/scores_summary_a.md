# Scores summary, set a (v0.81, pic_01 to pic_29)

Scored from desc_pic_01.md to desc_pic_29.md against keys_a.json. Full scores are in scores_a.json.

## Coverage check

Every item of every picture in keys_a.json got exactly one score. There are 29 pictures and 310 items, and the per-picture counts match the key (10, 10, 7, 15, 9, 11, 11, 12, 16, 16, 10, 6, 7, 9, 10, 11, 9, 10, 16, 8, 9, 9, 13, 7, 12, 11, 11, 16, 9). No item is missing and none was invented. The written file was parsed back to confirm it is valid JSON with these counts.

## Mean score by item type

| Type | Items | Sum | Mean |
|---|---|---|---|
| entity | 184 | 183 | 0.995 |
| action | 80 | 80 | 1.000 |
| inference | 18 | 18 | 1.000 |
| contradiction_notice | 14 | 14 | 1.000 |
| contradiction_explain | 14 | 14 | 1.000 |
| **all** | **310** | **309** | **0.997** |

No item was scored 0.5 or "misread".

## Items scored 0, 0.5 or misread

| Pic | Id | Score | Target | What the describer said |
|---|---|---|---|---|
| pic_23 | i09 | 0 | There is a tree | No tree is mentioned anywhere. The describer lists the house, fence, gate, paved path, birdhouse pole, flower bed and a small bush, plus storm clouds, people and props. |

## Items given a "call" (22: 20 "unsure", 2 "near", 0 "two")

| Pic | Id | Type | Call | Why |
|---|---|---|---|---|
| pic_04 | i06 | inference | near | The duck is "swimming toward some bread pieces". That it has come for the bread follows from its direction, but eating is never stated outright. |
| pic_06 | i03 | action | unsure | The free description says he is pushing the wheelbarrow. The unsure section says he could read as pulling. |
| pic_06 | i04 | contradiction_notice | unsure | The free description says the wheel "looks square rather than round". The unsure section says it could be a stylised spoked wheel. |
| pic_06 | i05 | contradiction_explain | unsure | The square wheel is described, though "it can't roll" is not said. The unsure section offers the stylised spoked wheel reading. |
| pic_07 | i04 | contradiction_notice | unsure | The free description calls the box hanging in mid-air the oddest thing. The unsure section says it could be read as thrown or falling. |
| pic_07 | i05 | contradiction_explain | unsure | "Nothing is holding the box up". The unsure section offers thrown or falling, or a drawing mistake. |
| pic_08 | i04 | inference | unsure | The free description says "the dog's weight is pinching off the water". The unsure section says the hose bulge could be a drawing irregularity. |
| pic_09 | i06 | inference | unsure | "It seems to be getting wet". The unsure section says the box could be leaking instead. |
| pic_09 | i09 | contradiction_explain | unsure | The free description gives a fork "shaped like a dinner fork". The unsure section offers a garden fork or rake drawn like one. |
| pic_10 | i06 | inference | near | The duck swims toward the crumbs with its head lowered. Eating appears only as one of two readings in the unsure section. |
| pic_10 | i08 | contradiction_notice | unsure | The free description says there is no seat under him. The unsure section says he may be meant to be crouching. |
| pic_10 | i09 | contradiction_explain | unsure | The free description says "sitting on thin air". The unsure section offers the crouching reading. |
| pic_11 | i01 | action | unsure | The free description says he is reading while walking. The unsure section says his eyes face forward, so he could be glancing ahead. |
| pic_11 | i03 | inference | unsure | He is "about to trip over it or bump into it". The unsure section says he could be walking toward the box to pick it up. |
| pic_14 | i03 | inference | unsure | "The kite seems to be stuck in the tree". The unsure section says it may have just landed, or she is trying to fly it from the ground. |
| pic_15 | i03 | contradiction_explain | unsure | The tool is a giant eating fork, not a broom. The unsure section says it could, less likely, be a garden fork or rake. |
| pic_19 | i07 | inference | unsure | "As if the cat is about to pounce". The unsure section says the cat could be just crouching or stretching. |
| pic_21 | i02 | action | unsure | The free description says the child looks worried or upset. The unsure section says the child may just be concentrating. |
| pic_21 | i04 | inference | unsure | "The child has just let it go". The unsure section says it could be a stray balloon floating past. |
| pic_25 | i03 | inference | unsure | "The dog looks hopeful of getting some ice cream". The unsure section says it may just be sitting up to be friendly. |
| pic_28 | i05 | action | unsure | The free description says the child looks upset. The unsure section says the hand at the mouth could be wiping it. |
| pic_28 | i11 | contradiction_explain | unsure | "A giant fork instead of a broom". The unsure section says it could be an odd-shaped rake. |

Calls by type: action 4, inference 9, contradiction_notice 3, contradiction_explain 6, entity 0.

## Items with a word under "who"

| Pic | Id | Word | Item's names |
|---|---|---|---|
| pic_08 | i01 | boy | man, guy, father, dad, person |

The adult man holding the hose was described as "a boy" throughout, and the action itself was scored 1. No other figure got a first word outside its item's names. "Woman (or older girl)" in pic_18 and pic_27 starts with "woman", and "boy (older child or teenager)" in pic_13 starts with "boy", so neither counts.

## Unintended oddities (15 across 14 pictures), grouped by kind

**Hose and water drawing (5)**
- pic_12: the water arc is drawn stiff and curved like a tube, so it could be read as a second piece of hose.
- pic_12: the boy stands on the far side of his own hose, and it is not obvious at a glance which end goes where.
- pic_16: the hose seems to pass behind or through the flower bed, and it is unclear whether it goes around or through.
- pic_08: the hose runs from the tap down into the reel and out again, and the joins are unclear.
- pic_05: the water seems to pour from the side of the frying pan rather than over its rim.

**Figure pose and body (4)**
- pic_06: the older man's grip on the wheelbarrow handles looks awkward. He leans back and could read as pulling.
- pic_11: the man's eyes face forward rather than down at the book he is reading.
- pic_27: the fishing rod seems to pass in front of the woman's body at an odd angle.
- pic_01: the child's feet hang below the seesaw seat in a slightly awkward way.

**Swing frame with a single seat (2)**
- pic_03 and pic_17: the swing frame has only one seat, and it is unclear whether a second swing is missing.

**Out-of-place activity (2)**
- pic_26: a goat tethered and grazing in a town park is a little unusual. The describer says it looks deliberate, not a mistake. [goat, profile]
- pic_04: it is unclear why a man is digging a hole in a park, at the edge of the path. The describer says nothing looks clearly wrong.

**Depth and placement (1)**
- pic_09: the two potted plants could read as sitting on the fence rail rather than on the ground.

**Animal drawing (1)**
- pic_10: the duck's body looks tilted, with the head low and forward, so it may be an awkwardly drawn swimming duck. [duck, profile]

**Animal oddities by angle:** profile 2 (pic_10 duck, pic_26 goat); three-quarter front 0. Neither three-quarter-front animal (pic_26 duck, pic_28 dog) drew any comment.
