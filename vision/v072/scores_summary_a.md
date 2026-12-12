# v072 scores, set a (pic_01 to pic_25)

Completeness check: keys_a.json has 25 pictures and 244 items. scores_a.json has a score for each of those 244 items, exactly one each. No item is missing and no item was invented; every picture's ids run i01 to its last key id with no gaps. JSON parses.

## Mean score by item type

| Type | Items | Mean score |
|---|---|---|
| action | 62 | 1.00 |
| inference | 9 | 1.00 |
| contradiction_notice | 10 | 1.00 |
| contradiction_explain | 10 | 1.00 |
| entity | 153 | 1.00 |
| **all** | **244** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

## Items given a "call" (22: 2 "two", 20 "unsure", 0 "near")

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_03 | i02 | unsure | Dog plainly "standing right on the hose"; the unsure section adds that the hose could be passing under or through its feet. |
| pic_03 | i03 | two | Free description says no water is coming out, but the inventory says a blue mark at the nozzle tip "may be a drop of water"; the unsure section adds "or a trickle is starting". |
| pic_03 | i04 | unsure | "the dog is blocking the water" is plainly stated; the unsure section suggests a trickle may be starting and the bulge may just be uneven drawing. |
| pic_09 | i02 | two | "as if planting or tending" (free) and "planting or weeding" (inventory) give weeding/tending beside planting. All count as gardening, which the key accepts. |
| pic_09 | i04 | unsure | Box plainly called "the odd thing"; the unsure section offers a box resting on something far away. |
| pic_09 | i05 | unsure | Box plainly floating with nothing holding it up; same alternative in the unsure section. |
| pic_14 | i03 | unsure | Man plainly running; the unsure section says he could look as if he is leaping over the bench. |
| pic_15 | i03 | unsure | Dog plainly asleep; the unsure section says its face is hard to read ("asleep rather than hurt"). |
| pic_16 | i01 | unsure | Cat plainly creeping low and stalking; the unsure section says it could just be walking along the fence. |
| pic_16 | i03 | unsure | "as if about to pounce" is plain; the same walking alternative is in the unsure section. |
| pic_16 | i06 | unsure | Teen is "likely to walk into it or trip over it"; the unsure section says he might just miss it. |
| pic_17 | i02 | unsure | Cat plainly crouched low and creeping; the unsure section says it could just be walking. |
| pic_17 | i04 | unsure | "about to pounce" is plain; the same walking alternative is in the unsure section. |
| pic_19 | i05 | unsure | Box plainly hanging with nothing holding it up; the unsure section offers a box falling or being dropped. |
| pic_20 | i03 | unsure | Frying pan plainly named; the unsure section says it could be a saucepan or a ladle/scoop. |
| pic_21 | i02 | unsure | Girl plainly stuck high and worried; the unsure section says her look could be surprise or excitement. |
| pic_21 | i03 | unsure | "because the man is much heavier" is plain; the unsure section says he could be deliberately holding the seesaw down. |
| pic_24 | i02 | unsure | Child plainly reaching up for the balloon and upset; the unsure section says the raised hand could be pointing. |
| pic_24 | i04 | unsure | "as if he has just let the red balloon go" is plain; the unsure section says the balloon might have come from elsewhere. |
| pic_25 | i03 | unsure | Bird plainly at the sandwich, "pecking at it or about to take it" (both accepted); the unsure section says the item could be a snack or cake. |
| pic_25 | i06 | unsure | Box plainly called strange; the unsure section offers the box standing on the fence seen in perspective (then dismisses it). |
| pic_25 | i07 | unsure | Same as i06, for the "nothing holding it up" explanation. |

No calls where an alternative only touched a detail outside the target, for example who the woman waves at (pic_10), what the camera points at (pic_07, pic_22), or whether the swing is moving (pic_09, pic_19). Also no call for pic_19 i04: the falling-box alternative still leaves the box odd.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i03 | older man | grandmother, grandma, old woman, older woman, lady, woman |
| pic_03 | i01 | girl | woman, lady, mother, mom, person |
| pic_08 | i02 | girl | woman, lady, mother, mom, person |

Not under "who": pic_11 i01, where the first words are "young man or older boy" ("man" is among the names), and pic_02 i04, where the unsure section offers "teenager" but the describer calls him a man.

## Unintended oddities (5, in 5 pictures)

**Frying pan pours more water than a pan could hold (4).** These sit next to the intended frying-pan oddity, but the describers report the amount of water as a separate oddity.
- pic_02: the frying pan pours a lot of water for a shallow pan
- pic_04: a thick column of water pours from the frying pan; unclear where a pan got that much water
- pic_11: unclear how the frying pan holds that much water
- pic_20: the frying pan pours a longer, steadier stream than a pan could hold

**Figure and furniture overlap / ambiguous depth (1).**
- pic_14: the running man is drawn right above/behind the bench with his back foot off the ground, so he could look as if he is leaping over it

**Animals (0).** No describer reported an oddity about an animal. By angle: profile 0, three-quarter front 0.

Left out as hedges about small details, where the describer said it still reads normally:
- pic_01: the older figure's legs dangle stiffly in front of the bench
- pic_05: the boy's stiff arms and short roller handle
- pic_08: the route of the goat's rope past its front legs is "a little unclear"; it still reads as a tether [goat, three-quarter front]
- pic_09: the woman's legs look awkward but read as kneeling
- pic_10: the bin could be just in front of or just behind the fence
- pic_12: the hose runs tight past the man's legs but does not pass through him
- pic_22: the lamp post sits very close to the fruit stall but not through it
