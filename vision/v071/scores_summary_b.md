# Scores summary, set b (pic_27 to pic_52)

Completeness check: all 26 pictures in keys_b.json are scored, 304 items in all. Every item has exactly one score. No item is missing and no item was invented: each picture's item ids run i01 to the key's last id with no gaps or extras. scores_b.json was parsed back after writing and the counts were checked.

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| entity | 179 | 1.00 |
| action | 82 | 1.00 |
| inference | 19 | 1.00 |
| contradiction_notice | 12 | 1.00 |
| contradiction_explain | 12 | 1.00 |
| **all** | **304** | **1.00** |

## Items scored 0, 0.5 or misread

None. All 304 items scored 1.

## Items given a "call" (22: 19 "unsure", 3 "near", 0 "two")

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_27 | i03 (duck has come to eat the bread) | near | Says the duck swims fast towards the floating bread. The aim of eating is implied by its direction, not stated. |
| pic_27 | i09 (child let go of a balloon) | unsure | The free description says "looks like they just let it go". The unsure section adds that it could be someone else's balloon drifting past. |
| pic_27 | i14 (something wrong with the headwear) | unsure | Bucket on the head "looks silly". The unsure section says it could be read as a tall grey hat. |
| pic_27 | i15 (bucket worn as a hat) | unsure | Same: the unsure section offers "tall grey hat". |
| pic_29 | i03 (bird stealing the sandwich while she reads) | unsure | Bird "pecks at (or is stealing) her sandwich". The unsure section says it could just be sitting next to it. |
| pic_30 | i01 (man hanging up laundry) | unsure | Pegging wet washing. The unsure section says he could be taking the T-shirt down. |
| pic_31 | i04 (something wrong with the box) | unsure | Floating box called the strangest thing. The unsure section says it could be resting on something far behind the fence. |
| pic_31 | i05 (box floating with nothing holding it up) | unsure | Same alternative in the unsure section. |
| pic_32 | i02 (something wrong with the water) | unsure | "The odd thing is the water". The unsure section says it could be a hidden hose or sprinkler spraying up. |
| pic_32 | i03 (water going up, not down) | unsure | Same alternative in the unsure section. |
| pic_33 | i03 (grandfather heavier, so girl stuck) | unsure | Stated plainly. The unsure section offers a grandfather just playing with a grandchild. |
| pic_35 | i03 (dog wants the food) | unsure | "begging". The unsure section says it could be sitting up for attention. |
| pic_35 | i11 (bird feeder) | near | Called a "bird box on a pole", a birdhouse rather than the target's word. |
| pic_36 | i03 (bird stealing the sandwich while he reads) | unsure | Bird pecks at his sandwich and he does not notice. The unsure section says it could be eating something he left for it. |
| pic_36 | i04 (girl reaching up for a balloon, upset) | unsure | Reaching up, looking upset. The unsure section says the raised arm could be waving. |
| pic_36 | i10 (child dropped the ice cream) | unsure | Ice cream "has fallen". The unsure section says the dog may have knocked it out of the child's hand. |
| pic_38 | i01 (grandmother reaching up for her hat) | unsure | Reaching up as the hat blows off. The unsure section says she could be waving. |
| pic_40 | i03 (grandmother will trip over the box) | unsure | "about to walk into the box and trip over it". The unsure section says she could step just past it. |
| pic_41 | i03 (dog wants the food) | unsure | "as if begging". The unsure section says it may just be sitting up. |
| pic_43 | i04 (dog blocks the water by standing on the hose) | unsure | Stated plainly. The unsure section's "Reading 2" is that the tap is simply off. |
| pic_44 | i03 (duck has come to eat the bread) | near | Same as pic_27 i03: swims towards the bread, eating not stated. |
| pic_49 | i03 (sweeping with a giant fork) | unsure | "a giant dinner fork". The unsure section says it could be a garden fork. |

## Items with a word under "who"

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_43 | i01 (woman holding a hose, looking into the nozzle) | girl (or young woman) | woman, lady, mother, mom, person |

This is the only one. pic_52 i03 is called "a man (or older teenager)". Its first word, "man", is in the names, so "who" is null there.

## Unintended oddities (12 in 10 pictures; 16 pictures have none)

### Branch or perch looks pasted on or sticks out oddly (3)
- pic_29: the branch holding the beach ball sticks out of the leaves in a slightly odd way.
- pic_36: the red bird's branch sticks out over the front of the tree's crown and looks pasted on [bird, three-quarter front].
- pic_37: the branch the fish lies on sticks out over the front of the leafy crown and looks pasted on.

### Awkward figure pose (2)
- pic_28: the old man's legs are spread in a stride that looks too wide for an elderly man.
- pic_30: the man's face turns right towards the jeans while his hands peg the T-shirt on the left.

### Overlap, depth or scale (2)
- pic_47: the woman's head overlaps the washing line, so it is hard to tell whether she is in front of or behind it.
- pic_49: the woman is drawn fairly large and close to the right edge.

### Unclear placement or relation of objects (2)
- pic_27: the digging man's hole is right next to the goat's stake, and it is unclear whether they are connected [goat, three-quarter front].
- pic_35: the dog bowl sits alone at the front, a long way from the dog [dog, profile].

### Whole scene (1)
- pic_27: so many separate odd things happen at once that the scene feels crowded.

### Physics inconsistency (1)
- pic_38: the seeds fall in a straight line although the picture shows wind elsewhere.

### Colour (1)
- pic_35: the fence is being painted a very bright pink, an odd colour for a fence.

### Oddities about animals, counted by angle (3)
| Angle | Count | Oddities |
|---|---|---|
| three-quarter front | 2 | goat (pic_27, hole by its stake); bird (pic_36, branch looks pasted on) |
| profile | 1 | dog (pic_35, bowl far from the dog) |

None of the three is about how the animal itself is drawn. They are about where its stake, perch or bowl is placed.
