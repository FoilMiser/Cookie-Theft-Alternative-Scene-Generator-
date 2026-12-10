# v068 scores, key A: summary

The 26 blind descriptions (desc_pic_01.md to desc_pic_26.md) were scored against keys_a.json. Every item counts toward its type.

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

None. Every item got a score of 1.

## Items given a "call" (18)

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_01 | i04 (grandfather throwing bread to the ducks) | unsure | The free description and inventory say he tosses bread and the duck swims to the crumbs. The unsure section says the bread may be falling onto the lawn toward the dog instead. |
| pic_01 | i06 (duck has come to eat the bread) | near | The describer says the duck swims toward the floating crumbs. Its wish to eat is implied by the direction but not stated. |
| pic_03 | i02 (bird pulling bread off the sandwich) | two | The free description says "pecking at or about to steal", and the inventory says the beak is "touching or reaching toward" the sandwich. |
| pic_03 | i03 (bird stealing while teen reads) | unsure | The free description gives the theft and that he "does not notice". The unsure section says the bird may just be standing next to food. |
| pic_04 | i02 (man walking a dog) | unsure | The free description and inventory say he walks the dog. The unsure section says "either" he is walking the dog "or" the dog is dragging him. |
| pic_06 | i03 (grandfather heavier, girl stuck) | unsure | The free description gives the weight difference. The unsure section says he may be keeping her up on purpose, as teasing. |
| pic_08 | i03 (watering with a frying pan) | unsure | The free description and inventory say frying pan. The unsure section says it could be a dark scoop or a saucepan. |
| pic_09 | i03 (wind blew the hat off) | unsure | The free description says a gust blew the cap off. The unsure section says he may have thrown it up. |
| pic_10 | i07 (square wheels) | unsure | The free description and inventory say the wheel is square. The unsure section says it could be a round wheel drawn in a stylised way. |
| pic_12 | i02 (child holding balloons, reaching, upset) | unsure | The free description says "worried or upset". The unsure section says the child may just be concentrating. |
| pic_12 | i04 (child let go of a balloon) | unsure | The free description says "as if they have just let it go". The unsure section says the balloon may have come from somewhere else. |
| pic_17 | i02 (dog wants a walk) | unsure | The free description says "as if asking to be taken for a walk". The unsure section says it could just be sitting and waiting. |
| pic_21 | i03 (teenager taking a photo) | unsure | The free description says he is taking a photo. The unsure section says he may just be looking through the viewfinder. |
| pic_24 | i02 (woman planting flowers) | unsure | The free description says she is planting. The unsure section says she could be pulling a plant up. |
| pic_25 | i02 (dog begging, looking up at the food) | unsure | The free description says "apparently begging". The unsure section says the dog may be standing up to greet her. |
| pic_25 | i03 (dog wants the food) | unsure | Same as i02: the unsure section offers greeting as the other reading. |
| pic_25 | i06 (duck has come to eat the bread) | near | The duck swims toward the floating crumbs. Its wish to eat is implied by the direction but not stated. |
| pic_26 | i01 (grandfather planting flowers) | unsure | The free description says he is planting. The unsure section says he could be pulling out a weed. |

Calls by kind: unsure 15, near 2, two 1.

Some hedges got no call:
- **No-support oddities.** Five items have a hedge on whether the oddity is meant or is a support missing from the drawing: pic_02 i03, pic_17 i06, pic_22 i15, pic_24 i05 and pic_25 i09. Both readings state the same impossible fact, so these got no call.
- **Two names for one object.** These count as one reading and got no call: "shirt or towel" (pic_10 i13), "seeds or crumbs" (pic_14 i01) and "frying pan (or saucepan)" (pic_23 i03).

## Items with a word under "who" (1)

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_08 | i01 (man watering the flowers) | boy | man, guy, father, dad, person |

Some names were close calls and got no "who":
- **pic_03 i04.** The describer wrote "a man (or older boy)". The first word is "man", so there is no "who".
- **pic_21 i01 and pic_26 i01.** "Elderly woman" and "elderly man" were taken as within the names ("woman", "man").

## Unintended oddities (14, in 9 of 26 pictures), grouped by kind

**Kite string behaviour (2)**
- pic_01: the kite string hangs slack and coils on the ground before reaching the reel.
- pic_13: the kite string loops slack on the ground and passes in front of the fence and washing line with nothing catching it.

**Placement, overlap or depth (3)**
- pic_03: the boy sits at the far end with the bench slightly behind him, so he looks perched on its edge.
- pic_05: the picnic basket overlaps the child's side, and it is unclear whether it is beside or behind the child.
- pic_22: the paint roller is right next to the birdhouse pole, with the pink section partly behind it. It is unclear which side of the pole the woman is painting.

**Pose or direction mismatch (2)**
- pic_01: the old man faces away from the pond, so the bread near his hand seems to fall onto the lawn toward the dog rather than into the pond.
- pic_04: the man leans and strides to the right while the dog he is walking goes to the left. This is about the man's pose, so it has no animal tag. The key lists two dogs here, and the description does not say which one is walking.

**Drawing artefacts (2)**
- pic_07: faint extra thin vertical lines near the swing ropes (outlines, or a second pair of ropes).
- pic_10: the wheelbarrow's front leg, frame and wheel are tangled, so it is hard to tell which bar is the leg and which is the frame.

**Unusual for the setting, mild (2)**
- pic_01: a man digging a hole in the middle of the park lawn.
- pic_25: a goat in a public park, tied up and grazing [goat, profile].

**Scale (1)**
- pic_03: the bird is large compared with the sandwich and bench, and its tail sticks out past the end of the bench [bird, profile].

**Physical inconsistency (1)**
- pic_09: the swing hangs perfectly still although the wind is strong enough to blow the cap away.

**Empty scene (1)**
- pic_02: there are no people or animals, so it is unclear whether someone is meant to be missing.

**Animal oddities by angle:**
- profile: 2 (bird in pic_03, goat in pic_25)
- three-quarter front: 0

## Coverage check

keys_a.json has 270 items across 26 pictures. Each one got exactly one score in scores_a.json: none is missing and none is invented. This was checked by parsing the written file against the item ids for each picture, as read from the key. Every score of 1 has a call or null, every other field is null where it should be, and no picture lists more than three unintended oddities.
