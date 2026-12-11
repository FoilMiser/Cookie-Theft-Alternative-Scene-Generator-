# v069 scoring summary (key A)

Coverage check: keys_a.json has 26 pictures and 270 items. scores_a.json has exactly one score for each of those 270 items. Each picture's ids run i01..iNN in the key's order, so no item is missing and none is invented. This was checked by parsing scores_a.json and comparing it with the item count of every picture in the key.

## Mean score by item type

| Type | Items | Sum | Mean |
|---|---|---|---|
| entity | 160 | 156 | 0.975 |
| action | 75 | 75 | 1.000 |
| inference | 17 | 16.5 | 0.971 |
| contradiction_notice | 9 | 9 | 1.000 |
| contradiction_explain | 9 | 9 | 1.000 |
| **all** | **270** | **265.5** | **0.983** |

No item was scored "misread".

## Items scored 0, 0.5 or misread

| Pic | Id | Score | Target | What the describer said |
|---|---|---|---|---|
| pic_01 | i06 | 0.5 | The duck has come to eat the bread | Bread floats "by its beak" and the man is "feeding the duck", but the description never says the duck came for, wants or is eating the bread. The duck going to the bread ("about to reach bread that was there already") appears only in the unsure section, as one of two readings. |
| pic_18 | i05 | 0 | There are a few white clouds | Only "a sunny day"; no clouds or sky anywhere. |
| pic_19 | i07 | 0 | There are a few white clouds | Only "a sunny back garden"; no clouds or sky anywhere. |
| pic_22 | i20 | 0 | There are a few white clouds | Sun and a bird "in the sky", but no clouds. |
| pic_23 | i06 | 0 | There are a few white clouds | Only "a sunny back garden"; no clouds or sky anywhere. |

## Items given a "call" (all 20 are "unsure"; none is "two" or "near")

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_03 | i02 | unsure | Free description: the bird is pulling the slice off or about to snatch it. Unsure section: it could be an open sandwich lying there with the bird just looking. |
| pic_03 | i03 | unsure | Same alternative (bird only looking), so the theft inference has a second reading in the unsure section. |
| pic_04 | i04 | unsure | Pointing at the clouds is plain. Unsure section: he could be calling out to the man and dog. |
| pic_08 | i02 | unsure | "The odd thing is..." is plain. Unsure section: perhaps the can is just empty, so it may not be meant as wrong. |
| pic_10 | i01 | unsure | The red book could be a phone or a small box (unsure section only). |
| pic_10 | i02 | unsure | The cat could be simply lying or stretching rather than crouching to stalk (unsure section only). |
| pic_10 | i04 | unsure | Same alternative for the pounce inference. |
| pic_10 | i06 | unsure | The square wheel could be a poorly drawn wheel seen at an angle (unsure section only). |
| pic_10 | i07 | unsure | Same alternative for the explanation. |
| pic_12 | i02 | unsure | Reaching for the balloon is plain. Unsure section: it could be pointing. |
| pic_13 | i05 | unsure | The cat walking along the fence is plain. Unsure section: it could be about to jump down. |
| pic_17 | i02 | unsure | "Asking to go for a walk" is plain. Unsure section: the dog could simply be carrying the lead. |
| pic_17 | i05 | unsure | The floating box is plain. Unsure section raises a box resting on something far behind the fence, then rejects it. |
| pic_17 | i06 | unsure | Same alternative for the explanation. |
| pic_22 | i02 | unsure | The dog standing on the hose is plain. Unsure section: the dog could just be standing near it. |
| pic_22 | i04 | unsure | Same alternative for the blocked-water inference. |
| pic_23 | i03 | unsure | Frying pan in the free description and inventory. Unsure section: it could be a saucepan or a scoop. |
| pic_25 | i02 | unsure | Begging is plain. Unsure section: the dog could be sitting up to be petted. |
| pic_25 | i03 | unsure | Same alternative for the wants-the-food inference. |
| pic_26 | i01 | unsure | Planting is plain. Unsure section: he could be pulling a plant out (weeding). |

How the rules were applied in borderline cases:
- pic_08 i03: "frying pan or dark saucepan/skillet" names one object side by side, so it gets no call.
- pic_04 i01: the alternative "resting" is itself an accepted phrasing, so it gets no call.
- pic_02 i02/i03 and pic_24 i04/i05: the alternatives keep the object unsupported ("support left out"), so they get no call.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_08 | i01 | boy | man, guy, father, dad, person |

## Unintended oddities (13 across 11 pictures), grouped by kind

**Kite string slack and looping before the reel (2)**
- pic_01: the string drops to the ground and loops by the boy's feet before reaching his reel.
- pic_13: the string drops slack and loops on the grass before reaching the girl's reel.

**Swing still despite motion cues (2)**
- pic_09: the swing hangs still although the wind is strong enough to blow a hat off.
- pic_24: the swing hangs straight and still despite motion lines under the girl's feet.

**Floating or support unclear (2)**
- pic_03: the bird is drawn so close to the bench end that it is hard to tell whether it is perched or hovering [bird, profile].
- pic_06: the bumper block under the raised seesaw end looks like a floating block.

**Odd placement or props (4)**
- pic_05: a tall lamp post stands alone in open grass, away from the path.
- pic_05: the bottle in the picnic basket looks like a wine bottle.
- pic_22: the boy's cup sits beside an open pink paint tin, so he could seem to drink from the tin.
- pic_25: a goat tethered to a post in a park is unusual [goat, profile].

**Drawing or perspective (2)**
- pic_05: the picnic blanket is a flat parallelogram, so its perspective looks flat.
- pic_20: the slide's top platform is too small or thin to stand on.

**Figure identity (1)**
- pic_22: the man with the hose could be an adult or an older boy.

**Oddities about animals, by angle:** profile 2 (bird in pic_03, goat in pic_25); three-quarter front 0.

Borderline mentions left out because the describer called them plausible or they were only small hedges:
- pic_14: the runner's shadow is "a bit large but plausible".
- pic_18: the fruit stall has no seller.
- pic_20: the empty seesaw rests tilted, called plausible.
- Hedges about cap style, shoes and leaf-pile position.
