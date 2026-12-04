# Scores for pic_51 to pic_74 (set c)

Scorer: Claude Opus 5.5 (claude-opus-5-5).

## Mean score by item type

| Type | Items | Points | Mean |
|---|---|---|---|
| entity | 147 | 146.5 | 0.997 |
| action | 65 | 65 | 1.000 |
| inference | 16 | 16 | 1.000 |
| contradiction_notice | 6 | 6 | 1.000 |
| contradiction_explain | 6 | 6 | 1.000 |
| all | 240 | 239.5 | 0.998 |

## Completeness check

I compared the scores with keys_c.json by eye, picture by picture. No script was used. All 24 pictures and all 240 items have exactly one score; none is missing and none is invented.

Items per picture: 51: 9, 52: 11, 53: 10, 54: 10, 55: 9, 56: 9, 57: 10, 58: 9, 59: 11, 60: 10, 61: 10, 62: 10, 63: 15, 64: 9, 65: 5, 66: 7, 67: 16, 68: 16, 69: 12, 70: 8, 71: 10, 72: 7, 73: 8, 74: 9.

## Items scored 0, 0.5 or misread

| Pic | Id | Score | Target | What the describer said |
|---|---|---|---|---|
| pic_54 | i03 | 0.5 | There is a box | "wooden block or box" in both the free description and the inventory, then "the block". Box is only ever one of two readings. The same describer still said it floats with nothing holding it up, so i04 and i05 get 1. |

No item scored 0. No item was misread.

## Items with a call

23 calls: 21 "unsure", 2 "near", 0 "two".

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_51 | i03 | unsure | Girl may be pointing at the swing set or something farther right |
| pic_52 | i01 | unsure | The pieces could be pebbles or eggs |
| pic_52 | i03 | unsure | The duck may be eating the piece or just reaching it |
| pic_56 | i04 | unsure | The pan could be a large ladle or the bowl of a shovel. "Frying pan or saucepan" in the free description is not counted as a second reading, because "pan" is accepted |
| pic_58 | i02 | unsure | Girl could be waving goodbye to the balloon |
| pic_59 | i01 | unsure | The pieces could be pebbles or eggs |
| pic_61 | i02 | unsure | The two may be happily playing, so the girl may not be stuck. Calling out is not said |
| pic_61 | i03 | unsure | Same doubt: playing or stuck |
| pic_62 | i01 | unsure | The lead could be a rope toy or a strap |
| pic_62 | i02 | unsure | The dog may simply be bringing something to the woman |
| pic_62 | i04 | unsure | The box could be a wooden crate or block |
| pic_63 | i06 | near | Duck is "swimming up to the pieces"; wanting to eat is not said outright |
| pic_66 | i01 | unsure | Could be a star jump as exercise |
| pic_67 | i11 | unsure | The giant fork could be a garden fork or rake |
| pic_67 | i13 | unsure | The waving woman could be hailing someone or calling for attention |
| pic_68 | i04 | unsure | The pieces could be crackers or pebbles |
| pic_68 | i06 | near | Duck is "swimming towards the food"; wanting to eat is not said outright |
| pic_68 | i09 | unsure | A seat may have been left out by mistake |
| pic_69 | i03 | unsure | The woman could have thrown the hat |
| pic_70 | i03 | unsure | The ladder's support may be missing, or it may be just about to fall |
| pic_71 | i02 | unsure | She could be just holding the ice cream close to her face |
| pic_72 | i01 | unsure | The strap could be a rope toy or a ribbon |
| pic_72 | i02 | unsure | The dog could be waiting to be let into the house |

Not counted as calls, because the other reading is itself an accepted phrasing: pic_64 i01 and pic_73 i01 (sleeping or resting), pic_67 i02 (pointing or reaching), pic_67 i07 (sniffing or licking), pic_71 i01 (swimming or floating; "duck in the pond"), pic_63 i08 and pic_74 i02 (parcel or some other box).

## Items with a word under "who"

None. pic_62 i03 says "elderly woman", which I took as covered by "woman" and "old woman" in the item's names.

## Unintended oddities by kind

38 in all, in 21 of the 24 pictures. None in pic_51, pic_55 and pic_57. I left out plain "could be X or Y" doubts and neutral remarks. Many of those listed are mild remarks from the "unsure" section.

### Animals (9)

- pic_64: the dog's body is hard to make out: the back legs and tail run together [dog, three-quarter front]
- pic_64: the dog is very small compared with the man [dog, three-quarter front]
- pic_73: the dog's rear end is raised and its back leg is bunched, pose slightly hard to read [dog, three-quarter front]
- pic_73: the dog is small compared with the swing set [dog, three-quarter front]
- pic_72: the dog is very close to the house wall and slightly overlaps the step [dog, three-quarter front]
- pic_59: the duck looks nearly as big as the child's head and shoulders, though farther away [duck, profile]
- pic_63: the bird's leg looks like a small dark stick [bird, profile]
- pic_68: part of the goat's grass tuft seems to be on the path [goat, profile]
- pic_54: the bird's legs are hardly visible, so it seems to sit directly on the block (the key lists no animal for this picture, so no angle)

Animal oddities by angle:

| Angle | Count | Which |
|---|---|---|
| three-quarter front | 5 | dog 5 (pic_64 twice, pic_73 twice, pic_72) |
| profile | 3 | duck 1, bird 1, goat 1 |
| not in the key | 1 | bird in pic_54 |

### Overlap, depth or placement (8)

- pic_69, pic_70, pic_71: the left bush slightly overlaps the edge of the pond (3)
- pic_59: the bread piece in the air looks as if it might land on the grass
- pic_60: the seated man appears to be sitting very close to the pond
- pic_60: the basket seems to stand at or just past the edge of the blanket
- pic_62: the hose passes in front of the flower bed, over its edge
- pic_72: hard to tell if the strap's loop rests on the step or hangs in the air

### Object drawn oddly or incomplete (6)

- pic_52: the paper bag looks slightly transparent or cut off at the hand
- pic_61: the swing has only one seat although the frame looks wide enough for more
- pic_62: the hose reel is not joined to any tap
- pic_65: the box looks as if it rests on the woman's hand at one corner
- pic_70: the ladder is narrower at the top, as if it might lean away from the viewer
- pic_74: the hose has slightly pointed bumps at even spaces

### Direction of movement unclear (5)

- pic_54, pic_56: movement lines on both sides under the swing (2)
- pic_58: rake and leaves do not show which way she is raking
- pic_64: broom and leaves do not show which way he is sweeping
- pic_58: the held balloons lean left while the loose one drifts right

### Tree branches and leaves (3)

- pic_53: branches drawn in front of the leaves, lighter clumps on top
- pic_63: forked trunk, branch past the leaves and lighter clumps look a little odd
- pic_67: the branch with leaves in front of and behind the ball looks a little odd

### What people are doing (3)

- pic_61: the man's hands do not hold the seesaw handle
- pic_65: the box may block the woman's view, and she might bump into the girl
- pic_66: nothing shows why the boy is jumping

### Splash marks by the box (2)

- pic_63: the dark blue dashed mark is hard to read
- pic_74: the short dashed blue curve is not fully clear

### Wind and water (2)

- pic_69: nothing else shows the wind
- pic_74: the sprinkler sprays only to the left
