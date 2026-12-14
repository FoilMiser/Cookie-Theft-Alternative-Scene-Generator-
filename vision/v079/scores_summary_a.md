# v0.79 picture-description scores, key A (25 pictures)

Check: keys_a.json has 273 items across pic_01 to pic_25. scores_a.json has exactly one score for each of these 273 items, with the same ids in every picture. No item is missing and none is invented. The file was parsed after writing, and its per-picture item counts match the key.

## Mean score by item type

| Item type | Items | Mean score | Scored 1 | 0.5 | 0 | Misread | Calls on a 1 |
|---|---|---|---|---|---|---|---|
| entity | 158 | 1.00 | 158 | 0 | 0 | 0 | 0 |
| action | 80 | 1.00 | 80 | 0 | 0 | 0 | 15 (11 unsure, 1 two, 3 near) |
| inference | 21 | 1.00 | 21 | 0 | 0 | 0 | 11 (10 unsure, 1 two) |
| contradiction_notice | 7 | 1.00 | 7 | 0 | 0 | 0 | 0 |
| contradiction_explain | 7 | 1.00 | 7 | 0 | 0 | 0 | 2 (unsure) |
| **all** | **273** | **1.00** | 273 | 0 | 0 | 0 | 28 |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

## Items given a call (all scored 1)

How "unsure" was applied: it marks items where the free description and the inventory state the target plainly, but the "unsure or ambiguous" section offers a reading of the target itself under which it would not hold. Alternatives about details outside the target were not counted, for example who someone waves at or what a held object is.

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_03 | i01 | near | Says he sits on the low end of the seesaw, but not that he is looking up at the child |
| pic_03 | i02 | near | Says she is "stuck up in the air" and "worried", but not that she is calling out |
| pic_04 | i01 | unsure | The cat is in a low crouch, creeping; the unsure section says it "could just be walking along the fence" |
| pic_04 | i03 | unsure | Says the cat is stalking the bird; the unsure section says it could just be walking |
| pic_04 | i09 | unsure | Says the red balloon "has just escaped from them"; the unsure section says it could be a separate balloon drifting past |
| pic_04 | i10 | unsure | Says the dog is in a play bow with a tennis ball; the unsure section says it could be about to chase or pounce toward the boy |
| pic_05 | i03 | unsure | Says she is "about to trip over it"; the unsure section says she could be stepping just past it |
| pic_06 | i01 | unsure | Says she reaches up to grab her hat; the unsure section says she could have tossed it |
| pic_06 | i03 | unsure | Says the hat was "blown off her head by the wind"; the unsure section says she could have tossed it |
| pic_09 | i02 | near | Says she is "stuck up high" and "a little worried or surprised", but not that she is calling out |
| pic_09 | i03 | unsure | Says it is "because he is much heavier"; the unsure section says the man could be deliberately keeping her up |
| pic_10 | i02 | unsure | Says the dog sits up "as if begging"; the unsure section says it could be "just sitting up" |
| pic_10 | i03 | unsure | Says the dog is begging for the ice cream; the unsure section says it could be just sitting up |
| pic_10 | i04 | unsure | Says the cat is crouched and creeping; the unsure section says it could be just walking along the fence top |
| pic_10 | i06 | unsure | Says the cat is stalking the bird and may pounce; the unsure section says it could be just walking |
| pic_12 | i03 | unsure | Says she is reading in a seated position; the unsure section says she could be floating or squatting |
| pic_12 | i05 | unsure | Says she is "sitting on thin air"; the unsure section says she could be floating or squatting |
| pic_13 | i06 | unsure | Says the girl is pointing or reaching up at the ball in the tree; the unsure section says she could be pointing at the cat on the fence |
| pic_14 | i03 | unsure | Says the cat is "about to pounce on the bird"; the unsure section says it could be "simply crouching/stretching" |
| pic_15 | i02 | unsure | Says the girl is pointing or reaching up at the ball in the tree; the unsure section says she could be calling the man to help |
| pic_16 | i02 | unsure | Says she stretches up toward her blowing hat; the unsure section says she could be "just watching it go" |
| pic_17 | i02 | unsure | Says the bird is pecking the sandwich and seemingly lifting the top slice; the unsure section says it could be just landing or pecking crumbs |
| pic_17 | i03 | unsure | Says the bird is "about to steal his sandwich"; the unsure section says it could be just pecking crumbs |
| pic_18 | i01 | unsure | Says the cat is crouched low and creeping; the unsure section says it could be just walking along the fence |
| pic_18 | i03 | two | The free description gives two outcomes: "the cat is about to pounce on the bird, or the bird is about to fly away" (the cat is also called "stalking") |
| pic_19 | i04 | unsure | Says it is a giant dinner fork used instead of a broom; the unsure section raises "garden fork or rake", then rejects it |
| pic_25 | i02 | two | The free description says the bird is "pecking at it or lifting the top slice"; both readings fit the key's accepted phrasings |
| pic_25 | i03 | unsure | Says the bird is "about to steal his lunch"; the unsure section says it could be just eating from it, and that the sandwich may not be his |

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_12 | i03 | girl | woman, lady, mother, mom, person |

Words for figures that fit the item's names were not listed. These include "elderly woman" (pic_02, pic_16), "young woman" (pic_07), "grown man" (pic_09) and "small boy" (pic_22).

## Unintended oddities (17 in 13 pictures; pic_05, 11, 12, 13, 16, 18, 19, 20, 22, 23, 24 and 25 have none)

**Seating and pose of figures (3)**
- pic_02: the kneeling woman's lower legs stretch out flat behind her and look slightly long and flat
- pic_03: the girl's seesaw seat looks slightly small, and she seems perched near the handle
- pic_09: the man sits a bit forward of the yellow seat, perched in front of it rather than squarely on it

**How a tool or prop is held or used (3)**
- pic_01: the hose rises almost straight up to the man's hands, and the spray seems to leave the nozzle pointing back to the left
- pic_04: the rake handle crosses in front of the woman's body in a slightly awkward way
- pic_08: the boy stands well back from the pond, so the rod must reach a long way over the rim

**Overlap, placement or depth (4)**
- pic_04: the gate looks like a door set into the fence; hard to tell whether it is open or just drawn at an angle
- pic_14: the jumping boy's shadow is quite far below his feet, either a very high jump or a misplaced shadow
- pic_15: the sprinkler's water arcs cross the leg of the swing set, and the overlap looks a little odd
- pic_21: the balloon floats only just above the girl's head on a short string, as if losing air

**Props with no clear purpose (3)**
- pic_07: a grey rock in the foreground, not in anyone's way
- pic_10: a dog bowl with food far from the dog; unclear whether it matters [dog, three-quarter front]
- pic_14: a closed box alone on the ground by the fruit stall

**Plausibility of the scene (4)**
- pic_06: bright sunshine together with such strong wind is "a slight mix"
- pic_17: dead leaves on the paved path with no tree overhead
- pic_21: a goat tied up in a public park is "a little unusual" [goat, three-quarter front]
- pic_21: the goat's stake is very short and could be read as a stick lying on the ground [goat, three-quarter front]

**Oddities about animals, by angle**
- three-quarter front: 3 (pic_10 dog, 1; pic_21 goat, 2)
- profile: 0

None of these three is about how the animal's body is drawn. The dog one is about where its bowl is, and the goat ones are about the park setting and the tether stake. No describer reported trouble with any animal's legs, head or pose.
