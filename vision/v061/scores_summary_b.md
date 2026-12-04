# Scores for pic_26 to pic_50 (set B)

Scorer: Claude Opus 5.5 (claude-opus-5-5). It read only the prompt, the key and the 25 descriptions. It opened no pictures.

## Mean score by item type

| Type | Items | Total score | Mean |
|---|---|---|---|
| entity | 166 | 166 | 1.000 |
| action | 83 | 83 | 1.000 |
| inference | 24 | 23.5 | 0.979 |
| contradiction_notice | 14 | 14 | 1.000 |
| contradiction_explain | 14 | 14 | 1.000 |
| **all** | **301** | **300.5** | **0.998** |

## Completeness check

- The key has 25 pictures and 301 items. Every item has exactly one score.
- None is missing and none is invented.
- How it was checked: I counted the items of each picture in the key by reading it. A short script then confirmed that the scores file has that many items for each picture, numbered i01 upward with no gaps.
- The type totals in the table above were counted by hand from the key. They add up to 301.

## Items scored 0, 0.5 or misread

| Picture | Item | Score | Target | What the describer said |
|---|---|---|---|---|
| pic_49 | i09 (inference) | 0.5 | The child let go of one of the balloons | A boy with two balloons reaches up for a red balloon that is floating away, and looks upset. It never says he let go of it, or that it got away from him. |

No item scored 0, and none was misread.

## Items with a "call" (a score of 1 that was a judgement)

There are 30: one "two", two "near" and 27 "unsure".

### "two": another reading stands beside the target

| Picture | Item | Why |
|---|---|---|
| pic_29 | i04 | The free description says the girl is eating the ice cream. The inventory says "licking or holding up". |

### "near": a near word, or only part of the target

| Picture | Item | Why |
|---|---|---|
| pic_26 | i03 | Target: no water. It says only a small drip is coming out, and that the dog is blocking the water. |
| pic_39 | i03 | Target: no water. It says only a drop is coming out, and that the dog is stopping the water. |

### "unsure": said plainly, with another reading only in the unsure section

| Picture | Item | The other reading |
|---|---|---|
| pic_26 | i01 | The nozzle could point just up and to the right, not at the man's face. |
| pic_26 | i02 | The dog could be just in front of the hose. |
| pic_26 | i04 | The same doubt about the dog, so it might not be blocking the water. |
| pic_27 | i01 | The lead could be a rope toy or a collar. |
| pic_27 | i03 | The fish could be a toy or ornament. |
| pic_27 | i04 | The same doubt about the fish, which would make it less odd. |
| pic_27 | i05 | The same doubt about the fish. |
| pic_28 | i04 | The boy could be pointing at the man and dog. |
| pic_30 | i13 | The bucket could be an odd grey hat. |
| pic_32 | i01 | The man could be waving or pointing at the cap. |
| pic_32 | i03 | The cap could be someone else's. |
| pic_34 | i01 | The woman could be about to drink from the hose. |
| pic_37 | i04 | The boy could be balancing or juggling the ball on his foot. |
| pic_39 | i01 | The man could be about to drink from the hose. |
| pic_41 | i01 | The man could be pulling the plant up. |
| pic_41 | i02 | The woman could be waving or pointing at the hat. |
| pic_45 | i02 | The fork could be a garden fork or rake. (It describes the odd fact but does not call it odd.) |
| pic_45 | i03 | The fork could be a garden fork or rake. |
| pic_46 | i02 | The woman could be pointing at the tree or over the fence. |
| pic_47 | i02 | The fork could be a garden fork or rake. (It describes the odd fact but does not call it odd.) |
| pic_47 | i03 | The fork could be a garden fork or rake. |
| pic_48 | i01 | The man could have thrown the cap. |
| pic_48 | i03 | The same doubt, so the wind might not have taken the cap. |
| pic_49 | i01 | The bread could be small stones or eggs. |
| pic_49 | i03 | The same doubt about the bread. |
| pic_49 | i14 | The bucket could be a tall grey hat. (It describes the odd fact but does not call it odd.) |
| pic_49 | i15 | The bucket could be a tall grey hat. |

## Items with a word under "who"

None. Every figure's first name was in the item's list or means the same. "Workman" (pic_49 i17) was taken as "worker", and "delivery man" (pic_30 i19) as "delivery person".

## Unintended oddities

There are 30, in 16 of the 25 pictures. Pictures 26, 28, 31, 33, 35, 43, 46, 47 and 49 have none.

### People: hard to read (hands, legs, feet, faces) (8)

- pic_30: the boy's reaching hand overlaps the fence rail and is a little hard to see.
- pic_37: the girl's legs hang in front of the seesaw board, and part of her hand or the seat is hard to make out.
- pic_37: the man's hands are near his knees, and it is not clear that he holds the handle.
- pic_40: only one of the sweeping man's feet is clear.
- pic_42: the man's face could be laughing, singing, yawning or dozing.
- pic_44: the girl's legs hang to one side of the plank, so it is hard to tell whether she sits astride or side-on.
- pic_44: the man's hands are near his knees rather than clearly on the handle.
- pic_44: the man's face is small and hard to read.

### People: pose, size or clothes look off (4)

- pic_29: the woman looks rather large next to the bench, and her body hides its left end.
- pic_38: the man runs on the grass in ordinary trousers and brown shoes, not running clothes.
- pic_40: the man with the broom is sweeping on grass, not on the path.
- pic_41: the kneeling man's lower legs stick out flat behind him, so the pose looks slightly long.

### Animals (8)

- pic_29: the bird looks large next to the sandwich and the woman [bird, profile].
- pic_34: the dog's paw and the pinched part of the hose overlap, so the pressing point is hard to see [dog, profile].
- pic_36: the bird faces the cat but is still sitting there [bird, profile].
- pic_36: the cat and the bird sit on the pointed tips of the fence boards [cat, profile; bird, profile].
- pic_38: the blue bird's pose is a bit awkward [bird, three-quarter front or profile, not clear which].
- pic_38: the blue bird is a lot bigger than the red one [bird, three-quarter front; bird, profile].
- pic_39: the pinched part of the hose is partly hidden by the dog's paw [dog, profile].
- pic_48: the red bird is much bigger than the blue one [bird, three-quarter front; bird, profile].

Count by angle:

| Angle | Oddities |
|---|---|
| profile only | 5 (pic_29, pic_34, pic_36 twice, pic_39) |
| three-quarter front only | 0 |
| both angles (one bird's size against the other's) | 2 (pic_38, pic_48) |
| not clear which (the key and the description do not say which bird is which) | 1 (pic_38) |

### Wind shown unevenly (3)

- pic_32: the swing's ropes slant by different amounts, and the seat could be hanging crooked.
- pic_32: the flowers and the tree stand upright and do not bend in the wind.
- pic_48: the old man's hat stays on although the wind took the other cap.

### Objects and plants (7)

- pic_27: the tree trunk bends sharply left into the branch.
- pic_41: the plant in the man's hands is a bit hard to separate from the flowers behind it.
- pic_41: the hose is not joined to any tap.
- pic_42: the large tree's trunk is long and reaches well down into the grass.
- pic_45: the dustpan stands tilted by itself, with nobody holding it.
- pic_50: the higher plant pot looks slightly as if it floats, because it has no shadow.
- pic_50: the clothes are bunched at the left end of the line, and the rest is empty.
