# v0.67: new drawings tested alone

Sam asked for v0.67, working from `flaws_v066.md` and beginning with the wheelbarrow's pusher. This file covers the drawings that were tested blind before they went into pictures.

## How it was done

- **Every new drawing has a switch.** `O` is v0.66's drawing. `B` is the new one. The scene switches are `scene.sw67(NAME)`; the one cast switch is `TPDB_PUSH67`, for the pusher's new pose.
- **8 test pictures are v0.66's own.** Six of the seven pictures of a ball or a fish in a tree (the seventh has the same tree and fish as another) and two of the swing pictures were built again with the new drawing. The six tree pictures and one swing picture keep their plan. The other swing picture (picture 81, the one with the remark) does not: with the new swing a boy who kicks a ball stands a little elsewhere and a bird flies elsewhere. That is said wherever its counts are given.
- **16 more pictures were made in pairs.** Each was built once as v0.66 draws it and once with the new drawing: 6 for the wheelbarrow, 6 for the runner, 4 for the swing. A pair was used only if both arms have one plan. In the wheelbarrow's and the swing's pairs only the drawing under test differs. In the runner's pairs only the runner and his speed lines moved, and in three of the six a bush at the picture's right is gone, because the rule keeps things out of his way. These pictures were not held to the usual range of difficulty; a row reads its drawing, not the difficulty.
- **Why the wheelbarrow has only new pictures.** The picture with the remark (picture 42) cannot be read in both arms: with the new pose the figure is wider, the picture is planned anew, and the pusher then goes left. So six new scenes were searched in which the pusher goes right in both arms, three of them with the man with the beard, who is the pusher of picture 42.
- **One round: 192 readings.** 24 readers looked at eight pictures each: 96 readings of the old drawings and 96 of the new. There were four rows (the wheelbarrow, the runner, the tree, the swing), each with six pictures, 24 readings an arm and four readings a picture and arm. A reader is a fresh agent. It gets the final test's own reader instructions, word for word, and its eight pictures. A reader saw each row's pictures in one arm only.
- **The readers ran on Opus 5.5** (`claude-opus-5-5`), on the `opus` setting that readers have had since v0.57. This was checked in each reader's own record. So was this: every reader opened only its own eight pictures. 23 of 24 took them strictly one at a time. One reader corrected a sentence in the description it had just written (which way the runner runs) before it opened its next picture; it had seen no other picture in between, and its reading is counted as it stands.
- **The descriptions were checked before they were counted.** All 192 have their three sections and name their own setting, and none is a near copy of another by the same reader.
- **Analysts counted the answers**, one for each row. None of them saw a picture, and none was told which arm is the new drawing. For the question that a row's remark is counted by, each brief gives one example that counts and one that does not. Their counts and quotations are in `isolation_v067/digest/`. Cases an analyst was not sure of are kept apart from the counts.
- **`S` is v0.66's final test. `O` is the same drawing, read again by this round's readers.** They are kept apart, because readers differ from day to day. The wheelbarrow's and the runner's rows have no `S`: their pictures are new.
- **Before the test, a fresh agent checked what every reader is shown at its start** (the notes' index, the list of changed file names and the last five commit titles). Nothing there named a drawing.
- **The rule was written down before any answer was read**, and it is stricter than v0.66's. A new drawing is kept if its remark falls from O to B by three readings or more, in more than one picture, and its harm rises by less than the remark falls. With no such fall, or with a harm as large as the fall, it is not kept. If the old drawing draws the remark in fewer than three readings in all, the test cannot show a repair, and the row is written up as not shown. For each row the remark and the harm were named beforehand: for the wheelbarrow, readings with pulling, dragging or facing away, against a posture, arms or handles called odd; for the runner, readings that tie him to the bench, against the runner said to run into a thing, called too large or oddly placed, or another figure or thing said to stand oddly; for the tree, the branch called odd, against the new opening in the leaves called odd or unclear; for the swing, the swing said to hang still, against the frame, the rope or the child's posture called odd.

## The old drawings: v0.66's readers and the fresh readers

| Fault | S | O |
|---|---|---|
| The branch under the ball or the fish called odd (sticks out, pasted on, a shelf) | 4 of 6 | 12 of 24 |
| The swing said to hang still, or its movement doubted | 1 of 2 | 8 of 24 |
| The runner tied to the bench (a leap over it, his feet or his shadow at its top) | no S | 4 of 24 |
| The wheelbarrow pulled, or its pusher facing away | no S | 0 of 24 |

**What this means.** The fresh readers found three of the four old faults again, so for those rows the test could show a repair as well as harm. They did not find the wheelbarrow's: drawn as v0.66 draws it, the figure pushed the barrow in every one of 24 readings of six new pictures, the three with the man with the beard among them. For that row the test could show harm only.

## Results at a glance

| What | New drawing tested | Kept |
|---|---|---|
| A runner behind a bench, read as about to leap over it (R2) | B: the runner is set down in the foreground, with his way clear | **B**, on the least fall the rule takes; it changes none of v0.66's pictures |
| The wheelbarrow that seems pulled where its pusher goes right (R1) | B: a pushing pose of its own for the pusher | **old one kept** (not shown) |
| A ball or a fish on a branch stub that sticks out of the tree (R3) | B: no branch; the thing sits in an opening in the leaves | **old one kept** |
| The swing that hangs straight, its movement doubted (R4) | B: the swing seen from its side, the child swung out | **old one kept** |

Looked at and not drawn anew: the dog on the garden hose (R8; enlarged, its front paws are plainly on the pinched hose). R5, R6, R7 and R9 were left, as the list says.

**No figure changes.** The new pose was not taken, so v0.67's cast is v0.63's, file for file.

## The runner

In one picture of v0.66 (picture 69) a runner is drawn far back, above and behind a bench, and its reader had him about to run into the bench or jump over it. v0.66's test of a rule against that place lost, but it left a lead: with the runner in the foreground no reader offered a jump, a leap or a hover. This release tested his depth. The new rule sets a runner down in the foreground (his ground line in the lowest part of the picture), off the flower bed, with nothing in his way for one and a half of his own heights. It tries the usual places first, then more places for him alone. If none fits, it keeps v0.66's own place for him, so it gives no picture up.

All six pictures of the row are park scenes in which v0.66 draws him above the bench, with a woman who feeds birds placed before him.

| What readers wrote | O (24) | B (24) |
|---|---|---|
| The runner tied to the bench (a leap over it, feet or shadow at its top, his place by it called unclear) | 4 | **1** |
| ... readers who did so (of 12) | 3 | 1 |
| ... cases the analyst left unsure, not counted | 1 | 2 |
| A jump or a leap offered at all | 5 | **0** |
| The runner said to be off the ground, lifted, floating or hovering | 10 | 2 |
| Another idea offered beside running | 8 | 1 |
| Running, with no other idea or only a note that he is lifted in mid-stride | 11 | 19 |
| The runner said to run into, through or over a thing, or to trample it | 0 | 0 |
| The runner said to run at the feeder or her birds | 2 | 1 |
| The runner called too large | 1 | 1 |
| The runner called oddly placed where he stands | 0 | 1 |
| Another figure or thing said to stand oddly | 2 | **4** |
| The harm, summed as the row names it | 5 | **7** |
| The runner at, toward or leaving the picture's side | 0 | 7 |
| A rock at the front called a thing someone might trip on (not in the row's harm) | 0 | 4 |

By picture, the remark, old then new (four readings each): 0 then 1, 0 then 0, 0 then 0, 1 then 0, 2 then 0, 1 then 0.

- O: "she most likely is running on the grass behind the bench, but she could also be read as leaping over the bench"
- O: "his shadow sits at the same level as the bench's top, so his depth is a little hard to judge"
- O: "The running boy is drawn with feet slightly above the grass and a shadow below, readable as mid-stride running or as hovering; the speed lines make running likelier."
- B: "she does not seem to pass through it, but they are close"
- B: "The man seems to be passing in front of the right-hand tree trunk; depth is a bit unclear but nothing goes through anything."
- B, left unsure: "The runner's speed lines start right at the bench edge, so they could briefly read as coming from the bench; reads as the boy running past the bench."
- B: "The grey rock has no obvious role; it could be a plain rock or a stone that someone might trip on."

**B is kept, and only just.** The remark fell from 4 readings to 1, in three pictures, and the harm rose from 5 to 7. A fall of three is the least the rule takes.

**How thin that is.** The result hangs on how single lines are sorted, and the sorting was the blind analyst's, as in the other three rows.

- One reader of the new drawing wrote, of two pictures, that the speed lines could read as coming from the bench ("could briefly read as coming from the bench" in one, "for a moment they could look like they are coming from the bench" in the other). The analyst left both unsure. Counted as the remark, they make the fall 1, and the rule is not met.
- Four readings of the new drawing (three readers) call the rock at the front a thing someone might trip on; none of the old drawing does. Two of them add that no one is heading toward it. The row's harm, as it was written down, does not name this. Counted as harm, it makes the rise 6, and the rule is not met.
- The one remark left in the new drawing is itself mild: the runner is "close" to the bench and does not pass through it. Without it the fall is 4.
- The two readings by which the harm rises are of things the rule did not move. The feeder before the pond (2 readings, then 3) and the lamp post's place (0, then 1) stand the same in both arms; this was checked in the pictures' records.

**What carries it beside the rule.** A jump or a leap was offered in 5 readings of the old drawing and in none of the new. The runner was said to be off the ground or floating in 10 and in 2. Running with no other idea rose from 11 readings to 19. v0.66's test found the same at these two depths (a jump, a leap or a hover in 12 of 24 readings far back, 0 of 19 in the foreground). And the harm that lost v0.66's test is not here: no reader has him run into, through or over anything, where v0.66's rule had him run into or trample a flower bed in 5 readings and run through or bump into the feeder or her birds in 5.

**What it does not do.**

- It changes none of v0.66's pictures. Picture 69, whose remark opened the row, is drawn by the rule's last try, which is v0.66's own place: no place in its foreground is clear. So its remark stays, and the list's row stays open.
- Its reach is small where others are placed before him. Of 35 park scenes with the bench under him and the feeder placed first, it brought him forward in 6. Twelve more such scenes were built after the test, for the release's own new test pictures: he stood above the bench in 5 of them, and the rule brought him forward in 1. So new pictures with a runner above a bench will still be drawn. Where he is placed first it does more. In trial builds of twelve scenes each he got a clear place in the foreground in 8 for 3 (park), 7 for 1 (park with ducks), 12 for 3 (street) and 6 for none (playground). In the playground it also costs scenes: 6 of 12 could be placed, for 9 with v0.66's placing. These are counts of builds, not of readings.
- In the foreground he is near the picture's side more often: 7 readings name the side, all four readings of one picture among them ("far right"), and none of the old drawing does. In five of the six pairs he runs toward a tree's trunk that stands further back than he does; one reading calls his depth by the tree unclear.

## Not kept

**The wheelbarrow's pusher: not shown.** A person pushes a wheelbarrow that has a square wheel. In the screens of v0.64 to v0.66 the one picture in which the man with the beard goes right was read as pulled, or as a man who faces away from his barrow. v0.66 leaned the pusher 7 degrees into the barrow, and the gain did not hold. This release drew a pushing pose of its own: the trunk leans in, both arms are straight to the grips, the rear foot is back on its toe.

| What readers wrote | O (24) | B (24) |
|---|---|---|
| Pushing or wheeling, with no other idea | 24 | 23 |
| Pulling, dragging or walking away as the main reading | 0 | 0 |
| Pushing, with pulling offered as well (unsure section) | 0 | 1 |
| He is said to face away from the barrow, or to hold the handles behind his back | 0 | 0 |
| The posture, arms or handles called odd | 0 | **2** |
| The posture or grip named, and not called odd ("leaning into it") | 2 | 8 |
| The barrow's own build called off (its leg, its tilt, the place of its wheel) | 0 | 3 |
| The wheelbarrow named, and its square wheel | 24 | 24 |

On the three pictures with the man with the beard: pushing with no other idea in 12 of 12 readings of the old drawing, and in 11 of 12 of the new.

- O: "leaning forward pushing a red wheelbarrow to the right"
- B: "Hard to tell if the man is pushing it forward or pulling it; his posture suggests pushing to the right."
- B: "The man's arms reach quite far to the handles; the handles look slightly stretched but plausible."

The old drawing drew the remark in none of 24 readings, so by the rule the test could show no repair, and v0.66's drawing stays. Nothing beside the rule speaks for the new pose: it drew the only doubt between pushing and pulling, and the only remarks on stretched handles. Readers did see it (the posture is named in 8 readings for 2), but it mended nothing that these pictures show.

What this says about the list's row: a right-going pusher drawn as v0.66 draws him, the man with the beard included, was read as pushing by all 12 fresh readers. The remark belongs to picture 42, not to every picture in which he goes right. Picture 42 stays as it is, and its remark stays on the list.

**The ball and the fish in a tree.** A ball is stuck in a tree, or a fish lies in one. Both rest on a short branch that sticks out of the leaves. In v0.66's final test four readings, by two readers, remarked on that branch: it sticks out, it looks pasted on. The new drawing has no branch: the thing sits in a darker opening in the leaves, with a leaf over its lowest part.

| What readers wrote | S (6) | O (24) | B (24) |
|---|---|---|---|
| The ball or the fish named, and in the tree | 6 | 24 | 24 |
| The branch called odd (sticks out, pasted on, a plank, a shelf) | 4 | 12 | **0** |
| ... of these, readings that only say it sticks out, with no word of doubt | 0 | 4 | 0 |
| The dark opening named as a thing | 0 | 0 | 19 |
| ... called a cut-out or artificial | 0 | 0 | 4 |
| ... given a second reading (a hole in the tree, a nest, a picture, a sign) | 0 | 0 | 10 |
| ... only likened to a hole, and then read as stuck | 0 | 0 | 5 |
| The opening called odd or unclear (a cut-out, or a second reading) | 0 | 0 | **14** |
| How the thing is held called odd or unclear at all | 4 | 12 | 19 |
| The fish called out of place in a tree (of the fish readings) | 2 of 2 | 8 of 8 | 8 of 8 |
| Another idea of what the fish is: a toy, a sign, a picture (of the fish readings) | 0 of 2 | 3 of 8 | 8 of 8 |

- S: "The ball sits on a short branch that sticks out of the tree's outline; looks a little pasted-on but reads as stuck."
- O: "The ball rests on a branch that pokes out of the tree; it looks slightly stuck-on but reads as caught in the tree."
- O: "The branch holding the fish looks like a flat plank sticking out of the leaves, a bit like a shelf."
- B: "looks like a cut-out or nest-like hollow rather than the ball naturally resting in leaves; slightly artificial"
- B: "The fish in the tree is impossible/out of place; it sits in a dark oval shape that could be a bird's nest, a hole in the tree, or a picture of a fish."

The remark fell from 12 readings to none, in all six pictures. But the opening was called odd or unclear in 14 readings for none: a harm as large as the fall, so it is not kept. The new drawing trades one side remark for another that is made more often, and it makes the fish less plain: every one of its 8 fish readings offers that the fish is a toy, a sign or a picture, for 3 of 8 before. The event itself is read in both arms: all 48 readings name the ball or the fish and have it in the tree.

One thing is worth keeping. Readers say what they expect: the ball "naturally resting in leaves". A leaf over the ball's lower part with no darker patch behind it is the drawing that was not tried. That is a lead, not a result.

**The swing.** A child sits on a swing that is drawn from the front. Its ropes hang straight down, and small lines at the seat say that it moves. Two readings of v0.66's final test said that it hangs straight though its lines say it moves. The new drawing shows the swing from its side: one A-shaped frame seen from its end, one rope from its top, and the child swung far out, leaning back.

| What readers wrote | S (2) | O (24) | B (24) |
|---|---|---|---|
| The child named, and on the swing | 2 | 24 | 24 |
| The swing said to hang straight or still, or its movement doubted | 1 | 8 | **0** |
| The movement given with "suggest" or "as if" in the free description | | 15 | 0 |
| Swinging "high" | 0 | 0 | 22 |
| The frame called odd, incomplete or unclear | 0 | 0 | **23** |
| ... with "no crossbar" or "no top bar" | 0 | 0 | 21 |
| The rope called odd (one rope only) | 0 | 0 | 23 |
| The child said to be about to fly off (unsure section) | 0 | 0 | 7 |
| The swing's shadow spoken of in the unsure section | 0 | 11 | 0 |
| ... called offset, detached, or a sign that the child floats | 0 | 5 | 0 |

By picture, the remark, old then new (four readings each): 1 then 0 (picture 81), 1 then 0, 2 then 0, 2 then 0, 0 then 0, 2 then 0. The frame called odd, new drawing: 4, 3, 4, 4, 4, 4. Picture 81 is not on one plan in its two arms (see above); its counts are 1 then 0 for the remark and 4 of 4 for the frame.

- S: "The swing motion lines are drawn below the seat; the swing could be read as moving or simply hanging still."
- O: "The swing ropes hang straight down, so the swinging is only suggested by small lines."
- B: "The swing has only one rope/chain from the top of a single A-shaped frame, with no crossbar; a real swing would have two ropes and a top bar. It looks odd/incomplete."
- B: "The girl is swung out very far, nearly sideways; could be read as a strong swing or as her about to fly off."
- O, the shadow: "The shadow under the swing is well below the seat and slightly offset; the child could be read as swinging high (motion lines) or as floating a little above the seat area, but the swinging reading seems most natural."

The remark fell from 8 readings to none. But the frame was called odd or incomplete in 23 of 24 readings of the new drawing, by all 12 of its readers, and the single rope in 23: a harm far larger than the fall. It is not kept.

Two things are worth keeping. The swung-out child ends the doubt outright: no reading of the new drawing doubts that the swing moves, none needs "suggest", and 22 have the child swing high. What costs is the frame seen from its end. The drawing that was not tried is the swung-out child on a frame that still shows its top bar and both ropes. And the old drawing has a remark the list did not have: 11 of its 24 readings speak of the swing's shadow in the unsure section, 5 of them as offset, detached or a sign that the child floats. Both go to the next list as leads.

## Defaults

- Scene: `SW67_DEFAULT` names `BARROWPOSE`, `TREEHOLD` and `SWINGSIDE` with "O"; `RUNNEAR` is "B".
- Cast: `TPDB_PUSH67` is "O", so the cast has no new pose and no figure changes. The builder's version stays 0.63.0.
- What the numbers cannot show: each arm has 12 readers with two readings a row, and remarks run by reader, so 24 readings are nearer to 12 voices. The runner's four old remarks come from three readers, and two of them from one reader. A difference of one or two readings is noise, and the runner's result is one reading away from failing the rule in two different ways. It was kept because the rule was written first and the analyst's sorting was blind, and because a leap and a hover fell clearly beside it; it is not a clear result, and the final test and the next releases should be read with that in mind. The clear results here are the two that lost: the swing's frame (23 of 24) and the tree's opening (14 of 24).
