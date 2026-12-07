# v0.64 scoring summary (keys_a)

Coverage check: all 274 items in keys_a.json across pic_01 to pic_25 were scored exactly once. None is missing and none was invented. Item counts per picture match the key: 14, 10, 10, 7, 11, 16, 8, 9, 16, 10, 12, 9, 8, 9, 10, 10, 13, 8, 9, 10, 8, 13, 9, 10, 25.

## Mean score by item type

| Type | Items | Sum | Mean |
|---|---|---|---|
| entity | 164 | 162 | 0.988 |
| action | 73 | 73 | 1.000 |
| inference | 17 | 16.5 | 0.971 |
| contradiction_notice | 10 | 10 | 1.000 |
| contradiction_explain | 10 | 10 | 1.000 |
| **all** | **274** | **271.5** | **0.991** |

## Items scored 0, 0.5 or misread

| Pic | Id | Target | Score | What the describer said |
|---|---|---|---|---|
| pic_11 | i06 | There are a few white clouds | 0 | Sky not described beyond "sunny"; no clouds mentioned |
| pic_25 | i03 | The bird is stealing the sandwich while the man is busy reading | 0.5 | Free text has the bird pecking a sandwich "left on the bench"; only the unsure section says it "might belong to the reading man who hasn't noticed" |
| pic_25 | i21 | There are a few white clouds | 0 | "Sunny park"; no clouds mentioned |

No item was scored misread.

## Judgement calls (score 1 with a call)

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_02 | i02 | unsure | Planting is plain; the unsure section adds "planting or picking" |
| pic_04 | i01 | unsure | Planting is plain; the unsure section adds "or pulling a plant up" |
| pic_06 | i03 | unsure | Kite "stuck in the tree"; the unsure section adds "flying just in front of the tree" |
| pic_06 | i09 | unsure | Bucket "looks silly or odd"; the unsure section adds "or just an odd hat" |
| pic_09 | i03 | unsure | Dog begging; the unsure section adds "or just sitting up" |
| pic_09 | i09 | unsure | "No seat under him"; the unsure section adds an invisible stump or the ground |
| pic_10 | i03 | unsure | Heavy man keeps her stuck; the unsure section adds "holding her up as a game" |
| pic_11 | i02 | unsure | Dog on the hose; the unsure section adds "standing just beside it" |
| pic_11 | i03 | near | "Only a small drip is coming out" for "no water" |
| pic_11 | i04 | unsure | Dog blocking the flow; the unsure section adds "hose lying in a curve" |
| pic_12 | i03 | unsure | About to trip; the unsure section adds "box just to the side" |
| pic_14 | i03 | unsure | About to pounce; the unsure section adds "stretching or sniffing" |
| pic_17 | i02 | two | Free text "looks as if its paws are on the hose"; inventory "standing on or right next to the hose" |
| pic_17 | i04 | two | "Could be squashing it and stopping the water", with "on or right next to" left open in the inventory |
| pic_20 | i05 | unsure | Box hangs in empty sky; the unsure section adds "far away, resting on something out of sight" |
| pic_22 | i03 | near | "A tiny drop or dribble ... but no real spray" for "no water" |
| pic_22 | i04 | unsure | Dog squashing the hose; the unsure section adds "hose drawn lying flat" |
| pic_25 | i04 | unsure | Reaching for the escaped balloon; the unsure section adds "or simply waving" |
| pic_25 | i10 | near | "His pink ice cream lies splattered on the ground" with an empty cone; dropping not said outright |
| pic_25 | i12 | unsure | Bucket worn as a hat; the unsure section adds "a grey hat shaped like a bucket" |
| pic_25 | i13 | unsure | Same as i12 |
| pic_25 | i18 | unsure | Cat curled up asleep; the unsure section adds "or crouching" |

Totals: 17 unsure, 2 two, 3 near.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i01 | girl | woman, lady, mother, mom, person |
| pic_03 | i02 | girl | woman, lady, mother, mom, person |
| pic_04 | i01 | boy or young man | man, guy, father, dad, person |
| pic_04 | i02 | girl | woman, lady, mother, mom, person |
| pic_05 | i01 | boy | man, guy, father, dad, person |

## Unintended oddities, grouped by kind

**Scene empty of people (2)**
- pic_07: the park is completely empty of people, which feels unusual
- pic_08: the garden is empty of people, which feels a little unusual

**Hose path unclear around a figure's legs (2)**
- pic_17: the hose seems to cross itself or pass behind the man's legs in an unclear way
- pic_22: the hose seems to pass behind or through the woman's legs; hard to tell where it goes

**Scale or proportion (1)**
- pic_10: an adult-sized man is on a children's seesaw

**Drawing glitch (1)**
- pic_24: the swing seat is tilted while its ropes stay nearly straight, possibly just drawn crooked

**Animals (2)**
- pic_09: a goat tethered in a park is unusual [goat, profile]
- pic_09: the duck's posture is slightly odd, body tilted [duck, profile]

Animal oddities by angle: profile 2, three-quarter front 0.
