# v0.75 picture-description scores, set a (pic_01 to pic_25)

Scored from desc_pic_01.md to desc_pic_25.md against keys_a.json. Full per-item scores are in scores_a.json.

**Completeness check:** keys_a.json has 25 pictures and 244 items. scores_a.json has the same 25 pictures and 244 items, each scored once. Every picture's ids run i01 to iNN with no gaps, matching the key. No item is missing and none was added. (The written file was parsed back as valid JSON and recounted.)

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| action | 62 | 1.00 |
| entity | 153 | 1.00 |
| inference | 9 | 1.00 |
| contradiction_notice | 10 | 1.00 |
| contradiction_explain | 10 | 1.00 |
| **all** | **244** | **1.00** |

## Items scored 0, 0.5 or misread

None. All 244 items scored 1.

## Items scored 1 as a judgement call

8 items, all "unsure". None were "two" or "near".

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_02 | i03 (frying pan instead of watering can) | unsure | The free description and inventory say "frying pan". The unsure section adds "a saucepan or a scoop"; a scoop is a different object. |
| pic_09 | i05 (box floating, nothing holding it up) | unsure | The free description says "nothing holding it up". The unsure section adds that it could be a box falling or thrown. |
| pic_16 | i06 (teenager will trip over the box) | unsure | The free description says "he looks likely to trip over it". The unsure section says it is not certain he is on a line to hit it. |
| pic_16 | i09 (child let go of a balloon) | unsure | The free description says "as if they have just let go of the red balloon". The unsure section adds that it could have floated in from elsewhere. |
| pic_19 | i05 (box floating, nothing holding it up) | unsure | The free description says "nothing holding it up". The unsure section adds a distant box resting on something hidden, or a misplaced object. |
| pic_20 | i03 (frying pan instead of watering can) | unsure | The free description and inventory say "frying pan". The unsure section adds "a saucepan or a scoop". |
| pic_24 | i04 (child let go of a balloon) | unsure | The free description says "has got away from him". The unsure section can't tell whether he just let go or is only pointing at it. |
| pic_25 | i07 (box floating, nothing holding it up) | unsure | The free description says "nothing under it". The unsure section adds a misplaced box, or a distant box resting behind the hedges. |

**How calls were decided:** a call was given only when the other reading, taken alone, would not earn 1. These items had a second reading but were not flagged, because both readings fall within the accepted meaning:

- pic_01 i02: "building or decorating" the sandcastle.
- pic_09 i02: "planting or tending".
- pic_15 i03: asleep, or the unsure section's "resting", which is accepted.
- pic_21 i03: the unsure section's "deliberately keeping her up" still fits "stuck because he is sitting on the other end".
- pic_25 i03: "pecking at it or about to make off with it".
- pic_25 i04: the unsure section's "sandwich might have been left there"; "he hasn't noticed" is still stated.
- pic_04 i03: the unsure section offers only "saucepan", which is the same object as a frying pan.

The dog in pic_03 i02 and i04 is called "puppy". This was treated as the right animal, not a near word.

## Items with a word under "who"

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i03 (grandmother sitting on the bench with a drink) | elderly man | grandmother, grandma, old woman, older woman, lady, woman |
| pic_03 | i01 (woman holding a hose, looking into the nozzle) | girl or young woman | woman, lady, mother, mom, person |
| pic_11 | i01 (man watering the flowers) | boy | man, guy, father, dad, person |

Not put under "who":
- pic_24 i05: "elderly woman" is the same as the listed "old woman".
- pic_23 i01: "a person" is in the names list. The unsure section says the person's gender is unclear.

## Unintended oddities, grouped by kind

There are 20 oddities across 15 pictures. Ten pictures have none: pic_06, 07, 13, 15, 16, 21, 22, 23, 24 and 25.

**Water volume from the pan** (4; a side effect of the scored frying-pan contradiction)
- pic_02: the water stream is very large for a pan.
- pic_04: the water stream is very large for a pan.
- pic_11: it is unclear where the water came from; a frying pan would not hold much water.
- pic_20: the stream is more than a shallow frying pan could hold.

**Props with no clear role** (4; only where the describer says outright that it has no role or purpose)
- pic_02: an empty wheelbarrow stands unattended with no obvious purpose.
- pic_04: the empty wheelbarrow has no clear role.
- pic_05: the wheelbarrow and watering can have no clear role.
- pic_10: the bin and the rock have no obvious role.

**Hose routing** (2)
- pic_03: the hose runs from the tap down into the reel and out again, and seems to loop back on itself near the puppy.
- pic_12: the hose loops along the front of the flower bed back to the reel instead of running directly. The describer judges it normal slack.

**Paint and occlusion** (2)
- pic_04: the roller rests on still-brown boards but leaves no pink on them.
- pic_05: the boards behind the birdhouse pole are painted, which raises how they were painted behind the pole.

**Runners look airborne (offset shadow)** (2)
- pic_14: the man's feet are off the ground and his shadow is offset, so he looks to be floating or leaping, possibly over the bench.
- pic_18: the woman's shadow sits to the right of and below her feet, which suggests she is mid-leap.

**Swing motion cue** (2)
- pic_09: the swing hangs straight down, not tilted, although motion lines show the girl swinging.
- pic_19: the motion lines are under her feet rather than along an arc, so swinging is inferred only from them.

**Scale and depth** (2)
- pic_01: the bench looks small for the man on it. The describer calls this drawing style.
- pic_17: the washing-line post stands in front of the fence, but its top bar lines up with the fence top. The describer reads it as normal.

**Animals** (2)
- pic_08: a goat tethered to a stake in a park is a little unusual, with no owner clearly with it [goat, three-quarter front].
- pic_08: at a glance, the goat's rope seems to run across a front leg [goat, three-quarter front].

**Animal oddities by angle:** three-quarter front 2 (both the goat in pic_08); profile 0. The pic_03 hose oddity mentions the puppy only as a place on the picture and is not counted as an animal oddity.

**Left out on purpose:**
- Hedges about where someone stands (on the path or beside it, on the sandbox rim).
- Hedges about faces, gestures and motives.
- Hedges about bird species.
- Absences the describer reports neutrally (the unattended fruit stall in pic_22, a parked wheelbarrow or a left-out watering can in pic_06 and pic_13).
