# v0.76 scores, set A: summary

25 pictures (pic_01 to pic_25), 244 scored items. Sources: desc_pic_01.md to desc_pic_25.md and keys_a.json only. Scores are in scores_a.json.

## Completeness check

Every item in keys_a.json has exactly one score in scores_a.json. A script compared the two files: no item is missing, none is invented, and all 25 pictures are present. It also confirmed that every "call" is on a score of 1 and every "who" is on an action item.

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| entity | 153 | 1.00 |
| action | 62 | 1.00 |
| inference | 9 | 1.00 |
| contradiction_notice | 10 | 1.00 |
| contradiction_explain | 10 | 1.00 |
| **All** | **244** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

## Items given a "call"

There are 24 calls, all "unsure": the free description and the inventory give the target plainly, and another reading is offered only in the "unsure or ambiguous" section. No item got "two" or "near".

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_03 | i03 (no water coming out) | unsure | The free description says no water is coming out. The inventory and the unsure section mention a possible tiny drip at the nozzle, and the unsure section settles on "essentially no water". |
| pic_03 | i04 (dog blocking the water, inference) | unsure | Says the swollen hose suggests the dog is blocking the water. The unsure section offers the swelling as possibly just a drawing quirk. |
| pic_04 | i04 (woman painting the fence) | unsure | The inventory says she is painting the fence pink. The unsure section asks whether she is still painting or has just finished. |
| pic_05 | i04 (dog stepped in paint, inference) | unsure | Says the dog clearly stepped in the paint. The unsure section notes the pink feet could read as socks or booties at a glance. |
| pic_09 | i02 (woman planting flowers) | unsure | Says she is planting. The unsure section offers that she could be pulling the plant out. |
| pic_09 | i04 (something wrong with the box) | unsure | Calls the box the odd thing. The unsure section adds "unless it is meant to be on something that was not drawn". |
| pic_09 | i05 (box floating) | unsure | Same as i04: the box floats with nothing holding it up, but the unsure section suggests it may rest on something not drawn. |
| pic_13 | i02 (something wrong with the wheelbarrow) | unsure | Calls the square wheel the striking thing. The unsure section offers a round wheel drawn badly or seen at an odd angle. |
| pic_13 | i03 (square wheel, cannot roll) | unsure | Same alternative as i02, in the unsure section. |
| pic_14 | i02 (woman feeding the birds) | unsure | The seed falls to two birds at her feet. The unsure section says she could be feeding the duck instead. |
| pic_16 | i07 (child reaching for a balloon, upset) | unsure | Says the child reaches up for the escaped balloon. The unsure section says the child could just be pointing at it. |
| pic_17 | i04 (cat about to catch the bird, inference) | unsure | Says the cat looks about to pounce. The unsure section says it could simply be walking along the fence. |
| pic_18 | i02 (woman running) | unsure | Says she is running. The unsure section says she could also be read as leaping. |
| pic_19 | i04 (something wrong with the box) | unsure | Calls the box the strangest thing and impossible. The unsure section offers "thrown or falling" or "meant to sit on the fence but drawn too high". |
| pic_19 | i05 (box floating) | unsure | Same alternatives as i04, in the unsure section. |
| pic_20 | i03 (watering with a frying pan) | unsure | Says frying pan. The unsure section says it might be read as a saucepan or a scoop. |
| pic_21 | i02 (girl stuck up in the air) | unsure | Says the girl is stuck high up. The unsure section says it could be a normal moment of see-sawing. |
| pic_21 | i03 (grandfather heavier, so the girl is stuck; inference) | unsure | Gives the weight cause plainly. The same normal see-sawing reading is offered in the unsure section. |
| pic_24 | i02 (child reaching for a balloon, upset) | unsure | Says the child reaches up. The unsure section says the child could be waving or pointing. |
| pic_24 | i04 (child let go of a balloon, inference) | unsure | Says the child let go or it slipped away. The unsure section says the balloon might have come from somewhere else. |
| pic_25 | i03 (bird taking the sandwich) | unsure | Says the bird is pecking at or taking his sandwich. The unsure section says it could be eating crumbs beside it. |
| pic_25 | i04 (bird stealing while the man reads, inference) | unsure | Says he does not notice and is about to lose his lunch. The unsure section raises the crumbs reading. |
| pic_25 | i06 (something wrong with the box) | unsure | Says it looks impossible or wrong. The unsure section offers a box carried by the wind. |
| pic_25 | i07 (box floating) | unsure | Same wind alternative, in the unsure section. |

How the contradiction calls were decided: a call is given when the unsure section offers a reading in which the impossible fact would not hold (the box is supported, thrown or blown by the wind; the wheel is really round). When the unsure section only asks whether the fact is deliberate or a drawing glitch, the call is null, because the fact stays impossible either way. That is the case for the ladder in pic_07 and the square wheel in pic_17.

Close cases with no call:
- **pic_21 i01:** "sitting on the low end" is an accepted phrasing. "Looking up at the child" was not stated.
- **pic_16 i09:** "a red balloon that has escaped" matches the accepted phrasing "one balloon got away".
- **Two names for one object:** "frying pan (or saucepan)" in pic_02 and pic_11, and "fruit/vegetables" in pic_22, count as one reading under the two-names rule.

## Items with a word under "who"

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i03 (sitting on the bench with a drink) | older person (unsure section: elderly man or woman) | grandmother, grandma, old woman, older woman, lady, woman |
| pic_03 | i01 (holding the hose, looking into the nozzle) | girl or young woman | woman, lady, mother, mom, person |
| pic_08 | i02 (eating an ice cream) | girl or young woman | woman, lady, mother, mom, person |
| pic_11 | i01 (watering the flowers) | boy or young man | man, guy, father, dad, person |

Not listed, because the first word is in the item's names:
- pic_02 i04: "a man (or older boy)".
- pic_06 i01: "elderly man".
- pic_25 i02: "young man".

## Unintended oddities, grouped by kind

There are 10 in total, across 9 pictures. 16 pictures had none.

**Pose or facing conflicts (4)**
- **pic_10:** the man's upper body is drawn front-on while his cap, face and shoes point left, so his direction is unclear.
- **pic_15:** the kicking child's face is turned left while his kicking leg and the ball go right, so the pose looks awkward.
- **pic_18:** the running woman's face is turned to the right while her body and motion lines run left.
- **pic_16:** it is unclear whether the red bird on the fence faces the cat or away from it [bird, profile].

**Prop or rendering oddities (2)**
- **pic_02:** water pours from the pan in a long clean stream, as if from a tap, which looks odd for a pan.
- **pic_08:** the goat's tether rope is hard to follow, and the stake looks too short and thin to hold it [goat, three-quarter front].

**Motion cue against a static pose (1)**
- **pic_09:** the girl has motion lines as if swinging, but the swing hangs straight down.

**Depth or overlap (1)**
- **pic_14:** the running man's feet are right behind the bench, so he could be running past it or about to jump over it.

**Scale (1)**
- **pic_08:** the goat looks small next to the woman although it is further forward [goat, three-quarter front].

**Story or composition (1)**
- **pic_15:** the running boy runs away from the ball game, and it is not clear why.

**Oddities about animals, by angle (3 in total)**

| Angle | Count | Oddities |
|---|---|---|
| three-quarter front | 2 | pic_08 goat: scale; tether rope and stake |
| profile | 1 | pic_16 bird: which way it faces |
