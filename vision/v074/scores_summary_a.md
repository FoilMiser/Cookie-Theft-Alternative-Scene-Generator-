# v0.74 picture-description scores, key set A (pic_01 to pic_25)

Scored from desc_pic_01.md to desc_pic_25.md against keys_a.json. Scores are in scores_a.json.

## Completeness check

All 25 pictures in keys_a.json are scored, 244 items in all. Every item in the key has exactly one score, and no item was added that is not in the key. Each picture's ids run i01 to iNN, the same as in the key. scores_a.json was parsed back after writing to confirm this.

## Mean score by item type

| Item type | Items | Mean score | Scored 1 | 0.5 | 0 | misread | 1 with a call |
|---|---|---|---|---|---|---|---|
| entity | 153 | 1.00 | 153 | 0 | 0 | 0 | 0 |
| action | 62 | 1.00 | 62 | 0 | 0 | 0 | 0 |
| inference | 9 | 1.00 | 9 | 0 | 0 | 0 | 3 |
| contradiction_notice | 10 | 1.00 | 10 | 0 | 0 | 0 | 0 |
| contradiction_explain | 10 | 1.00 | 10 | 0 | 0 | 0 | 3 |
| **all** | **244** | **1.00** | **244** | **0** | **0** | **0** | **6** |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

Some items scored 1 although part of the target text was not said. The key's accepted phrasings cover these, so they are not calls:
- pic_01 i02 (a girl building a sandcastle): the describer has her crouching at the sandpit with a bucket or spade beside a sandcastle. "Building" is implied but not stated.
- pic_21 i01 (the grandfather on the low end of the seesaw, looking up at the child): sitting on the lowered end is said. Looking up at the girl is not.
- pic_21 i02 (the girl stuck up in the air, calling out): "high up in the air" is said and she looks "surprised or nervous". "Stuck" and calling out are not said.

## Items given a "call"

All six calls are "unsure". In each, the free description gives the target plainly and the unsure section offers another reading.

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_03 | i04 (inference: the dog blocks the water) | unsure | Free text: the hose is squashed and "the dog is cutting off the water". Unsure section: the pinch "could also just be the way the hose is drawn". |
| pic_04 | i03 (explain: a frying pan instead of a watering can) | unsure | Free text: "frying pan (or saucepan)". Unsure section adds "a ladle or scoop" as a possible reading. |
| pic_09 | i05 (explain: the box floats with no support) | unsure | Free text: "Nothing seems to hold the box up". Unsure section: it "could be read as a box falling or thrown". |
| pic_16 | i09 (inference: the child let go of a balloon) | unsure | Free text: the red balloon "has got loose". Unsure section: it could be one "the child is about to grab". |
| pic_24 | i04 (inference: the child let go of a balloon) | unsure | Free text: the red balloon "has got away". Unsure section: it may have "came from somewhere else". |
| pic_25 | i07 (explain: the box floats with no support) | unsure | Free text: the box "has nothing holding it up". Unsure section: it might be "sitting on something far away behind the hedge". |

Some cases were considered for a call and given none:
- Two readings that both earn 1 under the accepted phrasings: pic_09 i02 "planting or tending" (both are gardening), pic_15 i03 "asleep or resting" and pic_25 i03 "pecking at, or pulling at".
- Two names side by side for the pan: pic_02 i03 (wok/skillet) and pic_11 i03 (saucepan/skillet).
- Remarks of the form "deliberate oddity or drawing error", which do not change what is seen: pic_07 i04, pic_13 i03, pic_17 i07 and pic_19 i05.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i03 (sitting on the bench with a drink) | older man | grandmother, grandma, old woman, older woman, lady, woman |
| pic_03 | i01 (holding the hose, looking into the nozzle) | girl | woman, lady, mother, mom, person |
| pic_05 | i02 (dog walking away from the paint) | puppy | no names list; the accepted phrasings call it "dog" |
| pic_08 | i02 (eating an ice cream) | girl | woman, lady, mother, mom, person |
| pic_11 | i01 (watering the flowers) | boy | man, guy, father, dad, person |

Related cases with no word under "who", because the describer's first word was in the item's names:
- pic_02 i04: the sweeper is a "person", then "man, or possibly an older boy".
- pic_25 i02: the reader is a "man", who "could also be read as an older teen".

The man in a red T-shirt and blue trousers was read as young three times: pic_02, pic_11 and pic_25.

## Unintended oddities (15 in 12 pictures)

### Depth, overlap or placement (6)
- pic_14: the running man is drawn directly above the bench, so he could look as if he is leaping over it.
- pic_05: the birdhouse pole stands right in front of the boards being painted, so the boy seems to paint just beside or behind it.
- pic_09: the swing set's back legs and the girl overlap, so the depth is slightly unclear.
- pic_23: the woman is drawn against the fence, so she may seem to stand at the fence rather than out on the lawn.
- pic_01: the girl seems to crouch on the wooden rim of the sandpit, partly in it and partly out.
- pic_20: the water stream from the pan looks a little as if it falls through or behind a flower. The describer read this as overlap.

### Pose or gaze (2)
- pic_14: the woman's arms overlap. She seems to hold the bag and pinch crumbs on the same side of her body.
- pic_06: the man watering seems to look towards the viewer or down at the can, not at the flowers.

### Props (1)
- pic_05: a second grey roller or brush lies in the paint tray, although the boy already holds a roller.

### A figure's age is unclear (2)
- pic_02: the sweeper is drawn fairly small and young-looking, so he could be a grown man or a teenage boy.
- pic_25: the man reading on the bench could also be read as an older teen.

### Animals (4)
- pic_08: a goat tied to a stake in what looks like an ordinary public park seems a little unusual [goat, three-quarter front].
- pic_08: the goat's rope passes in front of or between its front legs and could read as tangled round a leg [goat, three-quarter front].
- pic_16: the red bird faces the stalking cat, and it is unclear whether it has noticed it [bird, profile].
- pic_17: the red bird faces the stalking cat, and it is unclear whether it has noticed it [bird, profile].

Animal oddities by angle:

| Animal and angle | Oddities |
|---|---|
| goat, three-quarter front | 2 (pic_08) |
| bird, profile | 2 (pic_16, pic_17) |
| dog, profile | 0 |
| dog, three-quarter front | 0 |
| cat, profile | 0 |
| cat, three-quarter front | 0 |
| duck, profile | 0 |
| bird, three-quarter front | 0 |

Some remarks were left out as hedges about small details or about intent:
- whether an object is a bucket or a spade
- a child's gender
- bird species and colours (pic_14, pic_18)
- whom someone is waving at or photographing
- the dog's red mouth patch (pic_15)
- a low swing seat (pic_11)
- a pan holding a lot of water (pic_02, pic_11, pic_20). This is part of the intended frying-pan oddity.
