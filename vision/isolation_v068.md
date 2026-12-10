# v0.68: new drawings tested alone

Sam asked for v0.68, working from `flaws_v067.md`. This file covers the drawings that were tested blind before they went into pictures, and the
re-reading of the seesaw pictures that the list asked for.

## How it was done

- **Every new drawing has a switch.** `O` is v0.67's drawing. `B` is the new one (`C` for the tree). The scene switches are `scene.sw68(NAME)`:
  SLIDESEAT (the slide), TREELEAF (the tree), KITELOOP (the kite's string), SWINGOUT (the swing). The two cast switches are `TPDB_WAVE68` (the raised
  hand of a wave) and `TPDB_DUCKLOOK68` (the duck that goes for the bread).
- **Six rows, six pictures a row.** Each picture was read in both arms. Some pictures are v0.67's own, built again from their records with the row's
  drawing alone: 88 and 94 (wave), 26 and 83 (slide), 37, 54, 66 and 74 (duck), 04, 89, 13, 90, 16 and 39 (tree), 28 and 75 (kite), 84, 07 and 61
  (swing). The others are new pictures, made in pairs: once as v0.67 draws them and once with the new drawing. A pair or a rebuilt picture was used only
  if both arms have one plan (the same layout, figures and fillers; only the row's own parts differ). The element ids were checked to be the same in
  both arms of the 38 pictures built for the wave, slide, duck, kite and tree rows (0 differ); the swing's six were checked for one plan with the swing's
  own parts left out.
- **Three pictures were left out.** With the new swing, v0.67's 62 and 106 are planned anew (a box, two fillers, a digger
  move). Picture 38 was left out of the duck row because it is a kite picture too; once `TPDB_DUCKFIT68` was in place it kept its plan.
- **A fit found while building.** The new duck holds its bill nearer the person who feeds it, so the bread's arc in the air was shorter, and three
  pictures lost the bread in the air. A small rule mends it (`TPDB_DUCKFIT68` in `scenegen/templates.py`). It acts only on the new duck's pose; with
  v0.67's duck, five pictures built with it in place are identical to v0.67's to the pixel.
- **One round: 231 readings.** 36 readers looked at six or seven pictures each. Each reader had one picture of each row, in one arm. So each row has
  18 readings an arm and three a picture and arm. Fifteen readers also had one seesaw picture as v0.67's test showed it (arm `S`).
- **The readers ran on Opus 5.5** (`claude-opus-5-5`, the `opus` setting), checked in each reader's own record. Each opened only its own pictures, one at
  a time, and wrote each file before it opened the next.
- **The descriptions were checked before they were counted.** All 231 have their three sections and name their own setting, none is short, and none
  is a near copy of another by the same reader.
- **Analysts counted the answers,** one for each row. None of them saw a picture, and none was told which arm is the new drawing. Their counts and
  quotations are in `isolation_v068/digest/`. `P` there is v0.67's own test's reading of the same picture, kept apart: readers differ from day to day.
- **Before the test, a fresh agent checked what every reader is shown at its start** (the notes' index, the changed file names, the last five commit
  titles). Nothing there named a drawing.
- **The rule was written down before any answer was read,** the same as v0.67's. A new drawing is kept if its remark falls from O to B by three
  readings or more, in more than one picture, and its harm rises by less than the remark falls. With no such fall, or a harm as large as the fall, it
  is not kept. If the old drawing draws the remark in fewer than three readings in all, the test cannot show a repair: the row is "not shown". A line
  that offers the remark and takes it back counts as the remark. Anything that only the new arm's readers call odd, wrong or a hazard at the row's
  figure or thing counts as harm.

## Results at a glance

| What | New drawing tested | Kept |
|---|---|---|
| A raised hand of a wave read as hailing, knocking, reaching or a fist (R2) | B: an open hand, fingers spread, palm to the viewer | **B** |
| A child that seems to hover over the slide's chute (R3) | B: the seat and the shoes set on the chute | old one kept (a fall of two) |
| A duck read as tipped over (R4) | B: the body level, a longer neck bent to the water | old one kept (not shown) |
| A ball, fish or bird on a branch that sticks out of the tree (R9) | C: leaves drawn over the thing's lower part, no branch | old one kept (harm as large as the fall) |
| A loop of kite string on the grass while the kite is held (R8) | B: the string runs to the stuck kite with no loop | old one kept (the remark rose) |
| A swing that hangs straight though lines say it moves (R10) | B: the frame turned three quarters, the child swung out | old one kept (harm far larger) |
| The seesaw: is the girl read as stuck up high? (R1) | no new drawing: v0.67's pictures read again | **the pictures stand** |

**One figure changes: the waving hand.** The cast is built again with the open hand (`TPDB_WAVE68` "B"). The duck's switch stays at "O", so the duck is
v0.67's. The scene switches stay in the source at "O".

## The wave

| What readers wrote | P | O (18) | B (18) |
|---|---|---|---|
| Waving, with another act offered as well (counted broadly, "trying to get attention" included) | 2 of 2 | 14 | **10** |
| ... with a word for another act: hail, signal, knock, reach, stretch, raise a hand to ask, a raised fist | 2 of 2 | 12 | **2** |
| Waving with no other idea | 0 of 2 | 4 | 8 |
| The hand's form named as a fist | 1 of 2 | 1 | 0 |
| The hand called odd (a claw, a star, too many fingers and so on) | 0 | 0 | 0 |
| The arm or pose called odd or stiff | 0 | 0 | 0 |

The remark falls by four on the broad count, in five pictures of six, and by ten on the narrow one. No harm rises. Kept.

- O, a new picture in a playground: "His raised hand is small and could be read as an open waving hand or a raised fist."
- O, a new picture in a garden: "It could also be read as raising a hand to ask or call out rather than waving, but the motion lines suggest a wave."
- B, a new picture in a street: "the main thing going on is the boy trying to get someone's attention." (a purpose of the wave, counted broadly)

**Seen on its own:** in picture 94 all three O readers call the waver a woman, as v0.67's reader did. Two B readers were unsure ("there seems to be a small
moustache") and one called the waver a "man with brown hair and a moustache". The face is the same in both arms (only a few edge pixels differ); the
open mouth's dark upper lip reads as a moustache. That is the face, not the hand, and it goes on the next list.

## The slide

| What readers wrote | P | O (18) | B (18) |
|---|---|---|---|
| The child said to hover, sit above or be lifted off the chute (all in the unsure section) | 1 of 2 | 4 | 2 |
| The child's posture called odd | 0 | 2 | 0 |
| The slide called odd | 1 of 2 | 1 | 0 |

A fall of two, under the three the rule needs. Nothing got worse, but the old drawing is kept.

- O: "hovering very slightly above it, but it mostly reads as sliding."
- B: "being slightly lifted off the surface."

## The duck

| What readers wrote | P | O (18) | B (18) |
|---|---|---|---|
| The duck said to be tilted, tipped or on its side (all in the unsure section) | 2 of 4 | 1 | 4 |
| Diving or upending offered | 0 | 0 | 4 |
| The head or bill lowered to the water | 2 of 4 | 4 | 16 |
| Eats or pecks | 0 | 2 | 13 |

The fresh readers of v0.67's duck called it tipped once in 18, so the test cannot show a repair. With the new duck it rose to four, and diving came
in. The new duck does go for the bread plainly, but that was not the remark. Kept: the old one.

- O: "as if it is tilted or lying somewhat on its side in the water rather than sitting upright"
- B: "The other is that it is starting to dive or dunk its head."

## The tree

| What readers wrote | P | O (18) | C (18) |
|---|---|---|---|
| The branch under the thing called odd (a shelf, sticking out, pasted on), or the thing pasted on or floating | 3 of 6 | 9 | 3 |
| A branch named as what the thing rests on | 6 of 6 | 17 | 0 |
| The thing called partly hidden | 0 | 0 | 2 |
| The thing offered as another kind of thing (an umbrella, a leaf, an orange bird) | 0 | 0 | 4 |
| The bird read as perched or flying off, unclear (one picture) | 0 of 1 | 0 of 3 | 3 of 3 |
| The leaves' edge read as a bite, a hole or a gap | 0 | 0 | 0 |

The leaves do hide the branch, and the remark falls by six. But the harm is as large or larger: nine readings in all, six without the bird. Kept:
the old one. By kind, the fish pictures move most (four to none); a leaf cover for the fish alone would be a new drawing to test, not a split of this
row after the fact.

- O: "It sits on a small flat branch, almost like a shelf."
- C: "a small open umbrella/parasol seen from above"
- C: "either perched there or just flying out"

## The kite

| What readers wrote | P | O (18) | B (18) |
|---|---|---|---|
| The slack string on the grass called odd | 1 of 2 | 5 | 8 |
| Stuck, with something about the string called odd or unclear | 1 of 2 | 7 | 14 |
| The string called odd in another way (a straight or steep rise) | 0 | 1 | 10 |

Without its curl the string still lies on the grass, and every reader in both arms names it. The remark rose, and a new one came. Kept: the old one.

- B: "a string that slack rising straight to the kite looks a little unusual"

## The swing

| What readers wrote | P | O (18) | B (18) |
|---|---|---|---|
| Swinging, with a doubt that it moves (hangs straight down, the shadow apart from the seat) | 1 of 3 | 10 | 0 |
| Any of the swing's remarks (with faint lines under the seat called unclear) | 2 of 3 | 11 | 6 |
| The child at, over or passing through the frame's leg | 0 | 0 | 17 |
| The swing said to go sideways | 0 | 0 | 14 |
| The frame called sloping, skewed or crooked | 0 | 0 | 9 |

The movement reads plainly, but almost every reader saw the child against the frame's leg. Kept: the old one. The shadow's remark ("detached",
"offset": O 5) and "hangs straight down" (O 8) go back to the list. Taking only the shadow away was drawn but not tested.

- O: "The swing hangs almost straight down"
- B: "It could also look as though he is swinging sideways into or through the frame's leg, which would be impossible."

## The seesaw (R1)

v0.67's test had two of its five seesaw pictures read without the girl being stuck, both by one reader. The list asked for them to be read again
before any drawing changed. The rule, written first: if the girl is read as stuck (plainly or with a hedge) in 12 or more of 15 fresh readings, and
in at least two of three of each picture, the pictures stand.

| What readers wrote | P (5) | S (15) |
|---|---|---|
| Stuck, said plainly | 1 | 4 |
| Stuck, with a hedge or only in the unsure section | 1 | 10 (7 of them also offer ordinary play) |
| Ordinary play only | 3 | 1 |
| The man's weight given as the reason | 3 | 14 |

Fourteen of fifteen, and at least two of three in every picture. The pictures stand, and no drawing changes. The girl's face is named in all 15
(worried in 15; frightened or scared in 12, all in the unsure section). The face stays, by Sam's decision of 2026-12-03.

- S: "Because he is much heavier, the girl is stuck up in the air with her feet dangling."

## What this test cannot show

Three readings a picture and arm is few, and no difference here was tested against chance. Most remarks sit in the unsure section, so the counts
depend on how much a reader writes there. The rule decides by counts written down before; where an analyst was unsure, both ways are given above,
and no decision turns on them. P comes from v0.67's test, with other readers on another day.
