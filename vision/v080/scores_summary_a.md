# v0.80 picture-description scores, set A (pic_01 to pic_28)

Scored against keys_a.json using the whole description file for each picture: free description, inventory and the "unsure or ambiguous" section.

## Completeness check

All 310 items in keys_a.json have exactly one score. Each picture's item ids in scores_a.json run without gaps from i01 to the last id in the key: pic_01 24, pic_02 8, pic_03 10, pic_04 11, pic_05 12, pic_06 15, pic_07 10, pic_08 8, pic_09 11, pic_10 9, pic_11 8, pic_12 7, pic_13 12, pic_14 12, pic_15 10, pic_16 9, pic_17 7, pic_18 9, pic_19 11, pic_20 9, pic_21 15, pic_22 25, pic_23 8, pic_24 8, pic_25 11, pic_26 12, pic_27 8, pic_28 11. No item is missing and none was invented. scores_a.json was parsed after writing and is valid JSON.

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| entity | 175 | 1.00 |
| action | 94 | 1.00 |
| inference | 23 | 1.00 |
| contradiction_notice | 9 | 1.00 |
| contradiction_explain | 9 | 1.00 |
| **all** | **310** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

## Items given a "call" (26: 23 "unsure", 3 "near", 0 "two")

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_01 | i02 dog standing on the hose | unsure | Free text says the dog is "standing right on it"; the unsure section adds it could just be standing near the hose by chance |
| pic_01 | i04 dog blocking the water | unsure | "the dog seems to be blocking the water"; the unsure section offers the by-chance reading |
| pic_01 | i09 woman painting the fence | unsure | Free text says she paints the fence; the unsure section says the roller touches the birdhouse pole, so fence or pole is unclear |
| pic_01 | i14 something wrong with how the person sits | unsure | "no chair or seat under him"; the unsure section offers that he may be meant to be squatting |
| pic_01 | i15 sitting on nothing | unsure | Same as i14: squatting is offered only in the unsure section |
| pic_03 | i01 grandfather painting the fence | unsure | The unsure section says the roller could be read as just held up near the fence |
| pic_03 | i02 dog walking away from the paint | unsure | The unsure section says the prints could be read as the dog walking toward the tray |
| pic_06 | i06 duck has come to eat the bread | near | The describer says the duck "swims ... towards some bits of bread": the purpose is implied by the direction, but eating is not said |
| pic_10 | i03 kite got stuck in the tree | unsure | "as if she has just realised it is stuck"; the unsure section says she may simply have let the string go slack |
| pic_12 | i03 about to rain | unsure | "rain is about to start"; the unsure section says the storm may just be passing |
| pic_16 | i01 man hanging up laundry | unsure | The unsure section says he could be taking the T-shirt down |
| pic_18 | i02 child holding balloons, reaching up, upset | unsure | "upset or worried"; the unsure section says the face could just show concentration |
| pic_18 | i04 child let go of a balloon | unsure | "a red balloon that has got away"; the unsure section offers a separate balloon floating past |
| pic_20 | i04 girl pointing up at the sky | unsure | The unsure section says she could be pointing at the boy's raised hands |
| pic_21 | i01 cat crouching on the fence | unsure | "stalking crouch"; the unsure section says it could just be walking |
| pic_21 | i03 cat about to catch the bird | unsure | "about to pounce"; the unsure section says it could just be walking along the fence |
| pic_21 | i06 teenager about to trip over the box | unsure | "about to trip over it"; the unsure section considers the boy walking the other way |
| pic_21 | i09 child let go of a balloon | unsure | Free text has the balloon floating "out of reach" of the upset boy; the unsure section says "slipped from the balloon boy's hand (most likely)" or a separate balloon |
| pic_22 | i03 duck has come to eat the bread | near | The duck is "swimming fast towards the bread": the purpose is implied, but eating is not said |
| pic_22 | i09 child let go of a balloon | unsure | "a red balloon that has escaped"; the unsure section offers a stray balloon |
| pic_23 | i02 dog wants to go for a walk | unsure | "waiting for someone to ... take it for a walk"; the unsure section says it may just have picked up its lead |
| pic_24 | i02 grandmother eating an ice cream | unsure | "as if she is eating it"; the unsure section is not sure whether she is licking it or just holding it |
| pic_26 | i03 duck has come to eat the bread | near | "the duck is about to reach the bread": the purpose is implied, but eating is not said |
| pic_27 | i02 woman hanging up laundry | unsure | The unsure section says she could be taking the shirt down |
| pic_28 | i02 something wrong with the sweeping tool | unsure | "Strangely ... not a broom"; the unsure section says it could possibly be a garden rake or garden fork |
| pic_28 | i03 sweeping with a giant fork | unsure | "a giant silver dinner fork"; the same garden-rake/fork alternative is in the unsure section |

## Items with a word under "who"

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i01 man holding a hose, looking into the nozzle | boy | man, guy, father, dad, person |
| pic_12 | i02 woman pointing up at the sky | girl or young woman | woman, lady, mother, mom, person |
| pic_14 | i05 man sweeping | boy | man, guy, father, dad, person |

## Unintended oddities (15 in 13 pictures), grouped by kind

**A gate drawn with a diagonal line, so it is unclear whether it is open or closed (3)**
- pic_04: the gate's diagonal line could show an open gate or a closed gate in odd perspective
- pic_09: the gate's diagonal line could be a brace on a closed gate or a gate standing slightly open
- pic_13: same as pic_09

**Unclear contact, depth or overlap (3)**
- pic_01: the painting woman's roller touches the birdhouse pole, so fence or pole is unclear
- pic_10: the kite string drops in front of the fence from a tree that is behind the house, so the depth is unclear
- pic_23: the dog partly overlaps the bottom of the door, so it could be in the doorway rather than on the step [dog, three-quarter front]

**Unusual but possible content (5)**
- pic_04: only a narrow middle section of the fence has been painted, not starting from an end
- pic_05: the fence paint is a very bright magenta, an unusual fence colour
- pic_06: a man is digging a hole in the middle of the park lawn
- pic_22: a goat in a park (drawn tethered) [goat, three-quarter front]
- pic_26: a tethered goat grazing in an ordinary public park [goat, profile]

**Scale or drawing awkwardness (2)**
- pic_02: the ladder looks very tall relative to the trees
- pic_27: the wheelbarrow is drawn flat and side-on, with its support leg and handle a little awkward

**An object that could be misread (1)**
- pic_01: the sitting boy's drink cup is right next to the open paint pot and could be mistaken for drinking from the paint pot

**An extra element on a scored contradiction (1)**
- pic_15: a small dark bird sits on top of the floating box, reading as a bird perched on or carrying a floating box. The key lists no animals for pic_15, so this oddity has no angle.

**Oddities about animals listed in the key, counted by angle**
- three-quarter front: 2 (pic_23 dog; pic_22 goat)
- profile: 1 (pic_26 goat)
