# Scores, part d: pic_75 to pic_98

Scored by Claude Opus 5.5 (claude-opus-5-5).

## Mean score by item type

| Type | Items | Mean score |
|---|---|---|
| action | 67 | 1.00 |
| entity | 152 | 1.00 |
| inference | 11 | 1.00 |
| contradiction_notice | 5 | 1.00 |
| contradiction_explain | 5 | 1.00 |
| all | 240 | 1.00 |

## Check that every item has one score

Checked by hand against keys_d.json: 24 pictures, 240 items, 240 scores. None is missing and none is invented.

Items per picture: 75: 10, 76: 12, 77: 7, 78: 11, 79: 7, 80: 6, 81: 9, 82: 14, 83: 10, 84: 9, 85: 25, 86: 13, 87: 9, 88: 8, 89: 9, 90: 11, 91: 9, 92: 9, 93: 6, 94: 11, 95: 5, 96: 9, 97: 11, 98: 10.

## Items scored 0, 0.5 or misread

None.

## Items with a call

24 items: 22 "unsure", 1 "two", 1 "near".

| Picture | Item | Call | Why |
|---|---|---|---|
| pic_78 | i02 | unsure | dog begging; the unsure section says it could be asking to play or doing a trick |
| pic_78 | i03 | unsure | dog wants the food; same other reading |
| pic_80 | i03 | unsure | kicking a ball; the unsure section says he could be balancing or juggling it on his toe |
| pic_81 | i03 | unsure | pointing up at the sky; the unsure section says it could be the lamp post, the old woman or something outside the picture |
| pic_82 | i03 | unsure | paw prints; the unsure section says they could be taken for small pink flowers or splashes at first |
| pic_82 | i05 | unsure | sitting and reading; the unsure section says he could be squatting while he reads |
| pic_82 | i06 | unsure | something wrong with the sitting; same other reading, squatting |
| pic_82 | i07 | unsure | sitting on nothing; same other reading, squatting, or a chair left out by mistake |
| pic_83 | i01 | unsure | digging; the unsure section says she could be putting the soil back in |
| pic_83 | i02 | unsure | cat walking on the fence; the unsure section says it could be stalking something |
| pic_85 | i03 | unsure | bird taking her sandwich unnoticed; the unsure section says it could be eating or stealing, and nothing proves the food is hers |
| pic_85 | i04 | unsure | pointing at the tree; the unsure section says he could be pointing at a window |
| pic_85 | i06 | unsure | the child's ball is stuck; the unsure section says "I assume" he lost it, and he could be pointing at the tree itself or a window |
| pic_85 | i15 | unsure | something wrong on his head; the unsure section says it could be a chef's hat or odd tall hat |
| pic_85 | i16 | two | bucket as a hat; the free description says "what looks like a metal bucket", and the inventory calls it a "bucket-like hat" |
| pic_88 | i01 | unsure | building a sandcastle; the unsure section says she could be digging it up |
| pic_89 | i01 | unsure | hanging up laundry; the unsure section says she could be taking it down |
| pic_89 | i02 | unsure | cat walking on the fence; the unsure section says it could be starting to stalk |
| pic_92 | i01 | unsure | hanging up laundry; the unsure section says she could be taking it down |
| pic_92 | i02 | near | dog sleeping; the describer calls the dog a puppy |
| pic_93 | i01 | unsure | planting flowers; the unsure section says he could be pulling the tulip up |
| pic_97 | i01 | unsure | reaching for the hat; the unsure section says she could be waving |
| pic_98 | i02 | unsure | something wrong with the water; the unsure section says it could be read as a blue hose, ribbon or rope |
| pic_98 | i03 | unsure | water going up; same other reading |

## Items with a word under "who"

None. Every person was named with a word the key lists.

## Unintended oddities

38 in all, from 23 of the 24 pictures (none from pic_81).

### Animals (9)

- pic_76: the paw prints are large compared with the dog's feet [dog, profile]
- pic_78: the dog's nose is very close to the bench and could be read as sniffing or touching it [dog, profile]
- pic_80: the bird has only one wing clearly visible and small legs hanging down [bird, profile]
- pic_83: the cat's feet only roughly touch the pointed tops of the fence [cat, profile]
- pic_87: the red bird is quite large [bird, three-quarter front]
- pic_87: the red bird's head is hard to pick out [bird, three-quarter front]
- pic_89: the cat's paws do not clearly rest on the fence tops [cat, profile]
- pic_92: the puppy is very small next to the woman [dog, three-quarter front]
- pic_92: the puppy's legs are bunched together, so its pose is hard to make out [dog, three-quarter front]

Animal oddities by angle:

| Angle | Dog | Bird | Cat | Total |
|---|---|---|---|---|
| profile | 2 | 1 | 2 | 5 |
| three-quarter front | 2 | 2 | 0 | 4 |

### Where things rest or touch (8)

- pic_77: the baby's face sits at the edge of the carriage, as if propped up
- pic_79: the boy seems to sit on top of the slide's near edge, not inside the chute
- pic_86: the fish rests at the tip of the branch and could be read as floating above it
- pic_90: the boy could look slightly off the ground
- pic_93: the tray looks partly sunk into, or overlapping, the edge of the bed
- pic_95: the picnic blanket looks a little tilted
- pic_96: the sandcastle looks slightly flat, as if it stands on top of the sand
- pic_98: the child's shadow is well below the child, so the jump looks very high

### Overlaps and near touches (5)

- pic_87: the broom's bristles overlap the older man's foot and the leaves
- pic_91: the ball is right below the clothesline post, as if the post stands on it or the ball hit it
- pic_96: the girl's arms, the seesaw handle and the seat back are hard to tell apart
- pic_98: the watering can hides its handle and the woman's far arm
- pic_98: the jumping child's hand nearly touches the woman's back

### Things with no source (5)

- pic_80, pic_89, pic_92: the hose reel is not joined to a tap
- pic_85, pic_89: it is not clear where the dry leaves came from

### Sizes of people and seats (4)

- pic_79: the boy is small compared with the playground equipment
- pic_82: the man and the boy with the kite look small next to the boy at the front
- pic_94: the man looks small compared with the lamp post
- pic_96: the man's seat back looks small compared with him

### Faces, hands and arms (3)

- pic_75: the man's face is hard to read, moustache or open mouth
- pic_84: the woman's second hand looks a little odd
- pic_95: the man's lowered arm looks thin

### Other drawing points (4)

- pic_79: the boy casts no shadow
- pic_80: the swing ropes spread wider near the bottom and seem to pass behind or beside the boy's hands
- pic_88: the slide's platform looks thinly held up
- pic_97: only the hat and leaves are moved by the wind, not clothes or trees
