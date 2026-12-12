# v0.73 picture-description scoring, set A (pic_01 to pic_25)

Scored from desc_pic_01.md to desc_pic_25.md against keys_a.json. Output: scores_a.json.

## Completeness check

- keys_a.json holds 244 items across 25 pictures. scores_a.json holds 244 scored items, one per key item.
- Per picture (key = scored): 01: 7, 02: 9, 03: 12, 04: 10, 05: 11, 06: 6, 07: 11, 08: 8, 09: 10, 10: 7, 11: 10, 12: 6, 13: 9, 14: 11, 15: 8, 16: 15, 17: 14, 18: 10, 19: 10, 20: 9, 21: 9, 22: 11, 23: 10, 24: 9, 25: 12.
- Each picture's ids run i01 to its last id with no gaps, the same as in the key. No item is missing and none is invented.

## Mean score by item type

| Type | Items | Sum | Mean | Scored 1 with a call |
|---|---|---|---|---|
| entity | 153 | 153 | 1.00 | 0 |
| action | 62 | 62 | 1.00 | 8 (7 unsure, 1 near) |
| inference | 9 | 9 | 1.00 | 8 (7 unsure, 1 near) |
| contradiction_notice | 10 | 10 | 1.00 | 2 (unsure) |
| contradiction_explain | 10 | 10 | 1.00 | 6 (unsure) |
| **all** | **244** | **244** | **1.00** | **24** |

## Items scored 0, 0.5 or misread

None. All 244 items scored 1.

## Items given a call (24)

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_02 | i03 | unsure | Frying pan is plain in the free description and the inventory. The unsure section offers a large saucepan or ladle. |
| pic_03 | i04 | unsure | "the dog seems to be blocking the water" is plain. The unsure section offers "the tap is simply not on". |
| pic_04 | i03 | unsure | Frying pan is plain. The unsure section offers a saucepan or scoop. |
| pic_05 | i04 | unsure | "the dog stepped in the paint tray" is plain. The unsure section raises, then rejects, the prints being some other mark. |
| pic_09 | i02 | unsure | "seems to be planting a new flower". The unsure section offers pulling the plant up. |
| pic_11 | i03 | unsure | "frying pan (or shallow pan)" counts as one reading. The unsure section adds a wide saucepan or a wok. |
| pic_13 | i02 | unsure | "this looks wrong". The unsure section offers a stylised, low-detail wheel, which would mean nothing is wrong. |
| pic_13 | i03 | unsure | "Clearly square" wheel. The unsure section offers a stylised, low-detail wheel. |
| pic_14 | i03 | unsure | Running is plain. The unsure section offers a small jump or leap. |
| pic_16 | i01 | unsure | "low stalking crouch". The unsure section offers the cat just walking along the fence. |
| pic_16 | i03 | unsure | "about to pounce on the bird". The unsure section offers the cat just walking. |
| pic_16 | i06 | unsure | "looks about to trip over it". The unsure section says he might pass beside the box. |
| pic_16 | i07 | unsure | Holding balloons and reaching up are plain, and "worried/unhappy" is in the inventory. The unsure section offers "simply concentrating". |
| pic_16 | i09 | unsure | The balloon "has floated away" and is "escaped". The unsure section offers a separate balloon floating by. |
| pic_17 | i02 | unsure | "crouched low and creeping". The unsure section offers the cat just walking low along the fence. |
| pic_17 | i04 | unsure | "stalking the bird, may be about to pounce". The unsure section offers the cat just walking. |
| pic_18 | i02 | unsure | Running is plain. The unsure section says she looks almost as if she is leaping. |
| pic_19 | i04 | unsure | "Something clearly impossible". The unsure section raises, then rejects, the box resting far away behind the fence. |
| pic_19 | i05 | unsure | Box floating with nothing holding it up. The unsure section raises the same rejected reading as i04. |
| pic_20 | i03 | unsure | Frying pan is plain. The unsure section offers a saucepan or skillet. |
| pic_21 | i02 | near | Girl "lifted up high", "surprised or worried". She is not said to be stuck or calling out. |
| pic_21 | i03 | near | "Because he is heavier ... she is lifted up high" gives the cause. "Stuck" is not stated, and the describer calls the tilt physically sensible. |
| pic_24 | i04 | unsure | The balloon "has got away". The unsure section offers the child still almost holding it. |
| pic_25 | i03 | unsure | The bird pecks at a sandwich. The unsure section offers a cake or a slice of bread. |

No "two" calls: no free description or inventory put a competing reading beside a target.

## Items with a word under "who" (3)

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i03 | older man (elderly man) | grandmother, grandma, old woman, older woman, lady, woman |
| pic_03 | i01 | girl | woman, lady, mother, mom, person |
| pic_08 | i02 | girl | woman, lady, mother, mom, person |

Note: in pic_11 i01 and pic_25 i02 the man is called "young man (or older boy)". The first word, "young man", is within the names, so neither item has a "who" entry.

## Unintended oddities (11 in 10 pictures; the other 15 pictures have none)

**Overlap, depth or placement unclear (4)**
- pic_08: the goat's rope crosses its front legs and looks tangled. It seems to pass in front of them, not through. [goat, three-quarter front]
- pic_10: it is hard to tell whether the green bin stands in front of or behind the railings.
- pic_12: the hose runs across the edge of the flower bed, as if lying over the soil edge. The describer calls this minor.
- pic_25: the hose seems to touch the flower bed outline. It is unclear whether it passes over or through the bed's edge.

**Implausible water volume from a pan (2)**
- pic_11: a shallow pan pours a long, steady stream, more water than it could plausibly hold.
- pic_20: a flat frying pan pours a steady stream, more water than it seems it could hold.

**Scene plausibility (3)**
- pic_08: a goat tied up in a park next to a girl with food is a little unusual. [goat, three-quarter front]
- pic_05: the pink paint continues behind the birdhouse pole. It is not obvious how the boy painted there, though it is not impossible.
- pic_04: the fence is being painted bright pink. The describer is unsure whether pink is a "wrong" colour for a fence.

**Unclear reason for running (2)**
- pic_15: it is unclear why the boy in the red cap is running. He runs away from the kicked ball, roughly towards the sleeping dog.
- pic_18: it is unclear why the woman is running. She wears a dress rather than sports clothes, and nothing is chasing her.

**Animal oddities by angle**
- three-quarter front: 2 (both about the goat in pic_08)
- profile: 0
- No oddity was reported about any dog, cat, bird or duck.
