# Scores for pic_70 to pic_92

## Completeness check
I counted the items by hand against keys_d.json, picture by picture. There are 23 pictures and 222 items. Each item has exactly one score. None is missing and none is invented.

Items per picture: 70: 11, 71: 9, 72: 10, 73: 7, 74: 12, 75: 10, 76: 8, 77: 10, 78: 7, 79: 9, 80: 9, 81: 16, 82: 11, 83: 8, 84: 11, 85: 4, 86: 11, 87: 5, 88: 15, 89: 9, 90: 11, 91: 9, 92: 10.

## Mean score by item type

| Type | Items | Mean score | Score of 1 with a call |
|---|---|---|---|
| entity | 145 | 1.00 | 1 |
| action | 56 | 1.00 | 16 |
| inference | 15 | 1.00 | 7 |
| contradiction_notice | 3 | 1.00 | 1 |
| contradiction_explain | 3 | 1.00 | 1 |
| all | 222 | 1.00 | 26 |

## Items scored 0, 0.5 or misread
None.

The two closest to 0.5 were pic_89 i03 and pic_92 i03. Both got 1 with the call "near" (see below).

## Items with a call (26: 4 "two", 20 "unsure", 2 "near")

| Pic | Item | Type | Call | Why |
|---|---|---|---|---|
| pic_70 | i01 | action | unsure | duck; could also be called a duckling or a small goose |
| pic_71 | i03 | action | unsure | woman points at the clouds; could be pointing at the tree or the house |
| pic_72 | i01 | action | unsure | girl reaches for the balloon; could be waving goodbye to it |
| pic_73 | i01 | action | unsure | carries a bag; could be a shopping bag or a handbag |
| pic_74 | i02 | action | unsure | dog stands on the hose; the bulge could be a connector or a sprinkler it stands on |
| pic_74 | i04 | inference | unsure | dog stops the water; the bulge could be a connector or a sprinkler |
| pic_75 | i01 | action | unsure | duck; could be a small goose |
| pic_75 | i02 | action | two | free description: "is eating it or about to lick it" |
| pic_76 | i02 | contradiction_notice | unsure | ladder is odd; could be in the middle of falling, or meant to lean on something far behind |
| pic_76 | i03 | contradiction_explain | unsure | ladder leans on nothing; same two other readings as i02 |
| pic_79 | i06 | action | unsure | dog ready to play; closed eyes could be read as growling or straining |
| pic_80 | i08 | entity | two | free description: "a back or front garden" |
| pic_81 | i03 | inference | unsure | bird eats or steals the sandwich (both accepted); could be just opening it |
| pic_82 | i02 | action | unsure | dog begs; could be just doing a trick |
| pic_82 | i03 | inference | unsure | dog begs for the ice cream; could be just doing a trick |
| pic_83 | i03 | action | unsure | boy points at the clouds; could be aimed at the tree or the house roof |
| pic_84 | i02 | action | unsure | dog stands on the hose; hard to tell whether on it or just beside it |
| pic_84 | i04 | inference | unsure | dog blocks the water; may stand beside the hose, and the bulge could be a kink or a separate object |
| pic_88 | i06 | action | unsure | happy child jumps; could be dancing or doing a star jump |
| pic_89 | i02 | action | unsure | girl up in the air, frightened; could be calling for help, reaching for the man, or just not holding on |
| pic_89 | i03 | inference | near | says the old man is much heavier, so her end is up; "stuck" is not plainly said, and the tilt is called normal in the unsure section |
| pic_90 | i02 | action | two | free description: "a big sandwich or burger" |
| pic_90 | i03 | inference | unsure | bird steals or eats her lunch (both accepted); could be opening the sandwich, and that it is hers is assumed |
| pic_92 | i01 | action | unsure | child feeds the duck; the pieces could be pebbles, so throwing stones at it |
| pic_92 | i02 | action | two | free description: "a white duck (or goose)" |
| pic_92 | i03 | inference | near | duck swims to the bread and pecks at it; that it came to eat is not said in so many words |

Two notes on borderline cases:
- pic_92 i01: the free description also says "bread or other food". I did not count this as "two", because "feeding the duck" is an accepted phrasing and is plainly said.
- Left without a call, because every reading offered is accepted: pic_85 i02 (dog asleep or resting) and pic_88 i08 (woman beside, walking or standing over the bicycle).

## Items with a word under "who"
None. Every describer's first word for a person was among the item's names.

In pic_82 i01 ("boy or young man") and pic_86 i04 ("boy (or young person)"), the first word "boy" is among the names.

## Unintended oddities (38), grouped by kind
No oddity was listed for pic_73, pic_75, pic_76 and pic_80.

**Animals (8)**
- pic_70: a goat tied up in a park is a little unusual [goat, three-quarter front]
- pic_70: the goat's rope crosses its body and could be read as part of the goat [goat, three-quarter front]
- pic_79: the dog's closed eyes could be read as happy, or as growling or straining [dog, three-quarter front]
- pic_81: the bird is bigger than the woman's head [bird, three-quarter front]
- pic_84: hard to tell whether the dog stands on the hose or beside it [dog, profile]
- pic_90: the bird is the size of a large chicken [bird, profile]
- pic_92: part of the duck's wake is drawn on the bank [duck, profile]
- pic_92: the duck swims to bread at the right while the child throws to the left [duck, profile]

**Where a person's body is (5)**
- pic_83: the man seems to have only one foot clearly on the ground
- pic_86: a bit of blue by the boy's upper hand looks odd (probably his elbow)
- pic_87: the child seems to sit on the edge or top of the chute, not inside it
- pic_88: unclear whether the woman is beside the bicycle, walking it or standing over it
- pic_89: the girl's hands do not hold the seesaw's handle

**Tap and hose (4)**
- pic_74: the tap seems to stand in the air beside the house corner
- pic_74: the bulge could be read as a connector or a sprinkler
- pic_84: the tap seems to be in front of the door's edge, not on the wall
- pic_84: the bulge could be read as a kink, a shoe or a connector

**Shadows (4)**
- pic_72: the watering can and the swing have no shadow, other things do
- pic_78: the watering can and the swing have no shadow, the wheelbarrow does
- pic_82: the man's shadow is away from his feet, so his feet look raised
- pic_88: the jumping child's shadow is far below and to the right

**Swing (3)**
- pic_72: the seat is off the middle of its frame
- pic_78: the swing moves sideways along its top bar
- pic_78: the ropes hang from the left half of the top bar

**Picnic blanket (3)**
- pic_70: white stripes stick out past its edge
- pic_77: it looks as if it tilts downhill
- pic_77: white bits show outside its edge

**Sandwich too big (2)**
- pic_81: as long as the old woman's forearm
- pic_90: as big as the bird's body

**Window bright blue under a grey sky (2)**
- pic_71
- pic_83

**Other (7)**
- pic_79: the kite string seems to hang from the branch, not from the kite
- pic_81: the bench stands right in front of the house door
- pic_85: the far right is empty, so the picture looks unfinished
- pic_86: the broom's bristles point away from the pile
- pic_89: no handle seen at the old man's end of the seesaw
- pic_91: the rod seems for a moment to touch the far bank
- pic_92: the piece in the air could be read as a crumb on the grass

### Animal oddities by angle

| Angle | Oddities | Which | Animal entries in the keys at this angle |
|---|---|---|---|
| three-quarter front | 4 | goat 2, dog 1, bird 1 | 6 (goat 1, duck 2, dog 2, bird 1) |
| profile | 4 | duck 2, dog 1, bird 1 | 9 (dog 6, bird 2, duck 1) |
