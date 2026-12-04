# Scores for pictures 99 to 122 (keys_e.json)

All 241 items in the 24 pictures scored 1. Nothing scored 0 or 0.5, and nothing was misread.

Scorer: Claude Opus 5.5 (claude-opus-5-5).

## Completeness check

Every item in keys_e.json has exactly one score. None is missing and none is invented. I compared the item ids in each picture with the key I had read, and then parsed scores_e.json and counted the items in each picture:

| Pictures | Items in each |
|---|---|
| 99 to 104 | 15, 10, 9, 10, 9, 10 |
| 105 to 110 | 12, 9, 8, 6, 16, 6 |
| 111 to 116 | 11, 5, 11, 8, 25, 9 |
| 117 to 122 | 9, 10, 8, 8, 10, 7 |

Total: 241. That count was made by a short script, which opened only scores_e.json. All the input files were opened with the Read tool.

## Mean score by item type

| Type | Items | Mean score |
|---|---|---|
| entity | 138 | 1.00 |
| action | 73 | 1.00 |
| inference | 12 | 1.00 |
| contradiction_notice | 9 | 1.00 |
| contradiction_explain | 9 | 1.00 |
| **All** | **241** | **1.00** |

## Items scored 0, 0.5 or misread

None.

## Items with a call (19)

A call marks a score of 1 that took some judgement.

**"two": the free description or the inventory sets another reading beside the target (1 item)**

| Picture | Item | Why |
|---|---|---|
| 109 | i06, dog licking the ice cream | The free description says the dog "is licking it or about to eat it". The unsure section adds that it may only be sniffing. |

**"near": a near word, or the target only partly said (1 item)**

| Picture | Item | Why |
|---|---|---|
| 112 | i03, girl catching the ball | She is "ready to catch it", and the ball is still in the air. |

**"unsure": another reading appears only in the unsure section (17 items)**

| Picture | Item | Other reading |
|---|---|---|
| 99 | i03, cat about to catch the bird | The cat may just be walking along the fence. |
| 99 | i10, dog playing | The dog may be guarding the ball. |
| 102 | i02, man hanging up laundry | He may be taking the T-shirt down. |
| 103 | i03, watering with a frying pan | It may be a saucepan or a big ladle. |
| 104 | i03, watering with a frying pan | It may be a saucepan or a big ladle. |
| 105 | i04, bird stealing the sandwich while the man reads | The bird may just be pecking at it. |
| 105 | i05, box | It may be a birdhouse. |
| 109 | i07, girl dropped the ice cream | The dog may have knocked it down. |
| 109 | i10, bucket as a hat | It may be an odd metal hat. |
| 115 | i04, girl reaching up for a balloon | She may be waving at it. |
| 115 | i06, girl let go of a balloon | She may be waving at it. |
| 115 | i16, bucket as a hat | It may be an odd grey hat, such as a chef's hat. |
| 117 | i03, ladder leaning on nothing | It may be balancing by itself, or in the middle of falling. |
| 118 | i03, man much heavier, girl stuck up | He may be keeping her up on purpose. |
| 119 | i01, jumping for joy | He may be exercising, or jumping over something. |
| 120 | i02, girl eating an ice cream | She may just be holding it up to her face. |
| 121 | i03, water going up | It may be a strong jet, as if from a hose or fountain. |

## Items with a word under "who"

None. In 100, 102 and 111 the teenager is "boy or young man". The first word, "boy", is in the item's names, so "who" is null.

## Unintended oddities (43, in 23 pictures; picture 100 has none)

Some of these are mild. I kept a doubt when the describer said a part of the drawing was hard to read or could mislead.

**Animals (6)**
- 99: the bird and cat stand on the pointed fence tops and their feet are hard to see [cat, profile] [bird, profile]
- 109: it is odd to see a goat tied up in a park [goat, profile]
- 109: the goat's eye looks closed or very small [goat, profile]
- 113: one front paw has a second pink band higher up the leg [dog, three-quarter front]
- 122: the red bird overlaps the blue bird and partly hides its tail [bird, profile] [bird, three-quarter front]
- 122: the red bird is larger than the blue one [bird, profile] [bird, three-quarter front]

| Angle | Oddities | Where |
|---|---|---|
| profile only | 3 | 99 (cat and bird), 109 twice (goat) |
| three-quarter front only | 1 | 113 (dog) |
| both angles | 2 | 122 twice (two birds) |

The key for 122 does not say which bird is red and which is blue, so both angles are given.

**A person's head against the background (5)**
- 106: the runner's head overlaps the edge of the pond
- 111: the woman's head overlaps the fruit stall
- 117: the man's head overlaps the edge of the pond
- 120: the girl's head touches the pond's front edge
- 122: the woman's head overlaps the pond

**People's limbs and faces hard to read (6)**
- 99: the child's far arm is thin and bent
- 101: the girl's legs hang on one side of the plank, and lines around the seat and handle are hard to make out
- 108: the man's second arm is hard to see
- 112: the seated man's other arm is hard to make out
- 116: the face of the child on the slide is hard to read
- 118: the man's face is hard to read

**Things or people off the ground or off a surface (3)**
- 116: the child sits slightly above the slide
- 116: it is hard to tell if the low end of the seesaw touches the ground
- 119: the boy jumps so high that he could look as if he is floating

**Hose and hose reel (4)**
- 105: the link between the hose and the nozzle is hard to follow
- 105: the reel stands alone with no tap or pipe
- 108: the hose may look as if it runs through the flower bed
- 108: the reel is not clearly joined to a tap

**Objects whose shape or purpose is hard to read (7)**
- 110: the watering can's shape is hard to make out
- 112: it is not clear what the brown box is for
- 113: overlapping pairs of paw prints are hard to see separately
- 114: the boy's hood could be mistaken for a ball or a scarf
- 115: the sandwich looks like a sub or burger, or could be in an open box
- 117: it is not clear what the ladder is for
- 121: the watering can's shape is hard to see

**Details that do not quite make sense (8)**
- 99: the held balloons tilt left while the loose one floats straight up
- 102: one peg on the line holds nothing
- 103: the man sweeps leaves on grass with a broom, not a rake
- 103: the shallow pan holds a lot of water
- 104: the shallow pan holds a lot of water
- 104: the roller is at the top of a board whose lower part is already painted
- 106: the sprinkler waters the path and the box as well as the grass
- 121: the clothes hang at the right end, yet the line sags on the left

**The way it is drawn (2)**
- 114: the blanket is at a steep slant, so the plate and basket look tilted
- 115: lighter leaf clusters and a branch look drawn on top of the dark leaves

**Baby much lighter-skinned than the man with the pram (2)**
- 107 and 112
