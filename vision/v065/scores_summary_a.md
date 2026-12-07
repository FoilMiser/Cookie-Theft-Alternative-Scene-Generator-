# Scores summary, set A (v065)

Coverage check: all 25 pictures and all 275 items in keys_a.json have exactly one score in scores_a.json; none is missing and none is invented (checked by matching item ids, picture by picture).

## Mean score by item type

| Type | Items | Mean |
|---|---|---|
| entity | 164 | 0.988 |
| action | 72 | 1.000 |
| inference | 17 | 0.971 |
| contradiction_notice | 11 | 1.000 |
| contradiction_explain | 11 | 1.000 |
| **All** | **275** | **0.991** |

## Items scored 0, 0.5 or misread

| Pic | Id | Score | Target | What the describer said |
|---|---|---|---|---|
| pic_12 | i05 | 0 | There are a few white clouds | Only "sunny back garden"; no clouds or sky mentioned |
| pic_13 | i04 | 0 | There are a few white clouds | Only "sunny playground"; no clouds or sky mentioned |
| pic_25 | i03 | 0.5 | The bird is stealing the sandwich while the man is busy reading | Bird "pecking at or carrying away a sandwich"; unsure section: "could be eating it or stealing it"; never says the man does not notice |

No misreads.

## Items given a "call"

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_02 | i02 | unsure | Planting said plainly; unsure section adds "or pulling it up" |
| pic_02 | i05 | unsure | Floating box called impossible; unsure section offers a box on an undrawn ledge or post |
| pic_04 | i01 | unsure | Planting said plainly; unsure section adds "or pulling up a plant" |
| pic_06 | i04 | unsure | Upset with empty cone; unsure section: hand to mouth could be eating something |
| pic_06 | i12 | unsure | Cat asleep; unsure section: "might be sleeping or crouching" |
| pic_11 | i04 | unsure | Dog blocking the water; unsure section: hose could just be lying there |
| pic_14 | i03 | unsure | Cat about to pounce; unsure section: could be simply stretching |
| pic_14 | i05 | unsure | Jumping, looking happy; unsure section: possibly star-jump exercise |
| pic_17 | i04 | unsure | Dog blocking the water; unsure section: bulge could be water building up |
| pic_22 | i04 | unsure | Dog blocking the water; unsure section: water pressure behind a kink |
| pic_24 | i03 | unsure | Hat blown off by the wind; unsure section: or he threw it |
| pic_25 | i06 | unsure | Balloon floated away, "she just let go"; unsure section: or simply waving |

No "two" or "near" calls.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i01 | girl | woman, lady, mother, mom, person |
| pic_03 | i02 | girl | woman, lady, mother, mom, person |
| pic_04 | i01 | boy or young man | man, guy, father, dad, person |
| pic_04 | i02 | girl | woman, lady, mother, mom, person |
| pic_05 | i01 | boy | man, guy, father, dad, person |
| pic_16 | i01 | boy or young man | man, guy, father, dad, person |

Pattern: the woman figure in purple top and teal trousers was called a girl three times; the man in red shirt and blue trousers was called a boy (or young man) three times.

## Unintended oddities (not scored items)

Physics or drawing:
- pic_16: more water pours from the shallow pan than it could hold.

Animal pose or direction:
- pic_19: the woman walks left while the dog on her lead faces and walks the other way [dog, profile].

Animal oddities by angle: profile 1, three-quarter front 0.

All other pictures: no unintended oddities reported (hedges about small details left out, e.g. a stiff pose, a small shadow, a flat fence top).
