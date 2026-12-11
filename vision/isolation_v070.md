# v0.70: new drawings tested alone

Sam asked for v0.70, working from `flaws_v069.md`. That list had thirteen rows. Most said to leave the drawing; two had leads that a new drawing
could test (R4, R5), and both were tested blind as whole pictures before anything went into the release. One was kept. The other eleven
rows were left, as the list proposed (`flaws_v070.md`, the list for v0.71, gives each one's state).

## How it was done

- **Every new drawing has a switch.** `O` is v0.69's drawing. The switches are `scene.sw70(NAME)`: TREEFORK (the branch under a ball or
  a fish up in a tree, R5 of the list) and SWINGSHADE (the shadow under a swing, R4). TREEFORK `B` gives the branch a second arm: the ball
  rests in the fork, and the fish lies on a branch that forks past its inner end, the arm leaning into the leaves. SWINGSHADE `B` is v0.69's
  swing with no shadow under it.
- **First tries were mended before the test.** The ball's arm was first drawn as part of the ball. The generator's own check then read the
  arm as part of the ball, and two pictures were planned anew. The arm is now drawn on its own, and the arm was moved out so that it does
  not cross the ball. The fish's arm was first at the outer end of the branch, where it poked out of the leaves into the sky; it was moved to
  the inner end. With those mends, every picture keeps its plan, and only the arm (or, for the swing, the shadow's place) differs from v0.69.
- **Two rows, six pictures a row.** All of them are v0.69's own pictures, chosen by a rule written down before any reader saw one. The swing
  row has all six of v0.69's swing pictures. The tree row has the three fish pictures and, of the four ball pictures, the first three by the
  record's name.
- **One round: 72 readings.** 18 readers looked at four pictures each: two swing pictures, both in one arm, and two tree pictures (one fish,
  one ball), both in one arm. The arms of the two rows were crossed. So each row has 18 readings an arm, three a picture and arm. No reader
  saw a picture twice. Each was given the screen's own reader prompt, word for word.
- **The readers ran on Opus 5.5** (`claude-opus-5-5`, the `opus` setting), checked in each reader's own record. Each opened only its own
  pictures, one at a time, and wrote each file before it opened the next.
- **Analysts counted the answers,** one for each row, also on Opus 5.5. Neither saw a picture, and neither was told which arm is the new
  drawing. Their counts and quotations are in `isolation_v070/digest/`. `P` there is v0.69's own screen's reading of the same picture,
  kept apart: readers differ from day to day.
- **A fresh agent checked what the readers are shown at their start, before the test.** It found nothing that describes a picture or a
  finding.
- **The rule was written down before any answer existed,** the same as v0.69's. A new drawing is kept if its remark falls from O by three
  readings or more, in more than one picture, and its harm rises by less than the remark falls. If v0.69's drawing draws the remark in fewer
  than three readings of the row, the test cannot show a repair. A line that offers the remark and takes it back counts as the remark.
  Anything that only the new arm's readers call odd, wrong, unclear or a hazard at the row's thing or at what changed counts as harm. Some
  things were set down beforehand to be counted beside the rule, not in it: for the tree, the thing said to be caught, wedged, lodged or held in a fork or between branches; for
  the swing, its movement doubted.

## Results at a glance

| What | New drawing tested | Kept |
|---|---|---|
| The branch under a ball or fish in a tree, read as a shelf or a ledge (R5) | B: the branch forks | old one kept (a fall of two; the fish called a toy or ornament more often) |
| The shadow under a swing, read as off to one side or too low (R4) | B: no shadow under the swing | new one kept (a fall of four, in three pictures) |

**One thing changes in the pictures:** a swing has no shadow under it. SWINGSHADE is "B" in the source; TREEFORK stays in the source at "O".

## The tree

| What readers wrote | P (6) | O (18) | B (18) |
|---|---|---|---|
| The branch or the thing's place called odd (the remark) | 5 | 10 | 8 |
| ... fish pictures / ball pictures | 3 of 3 / 2 of 3 | 6 of 9 / 4 of 9 | 3 of 9 / 5 of 9 |
| ... a shelf, a ledge, a platform, flat | 3 | 4 | 1 |
| ... sticking or poking out | 3 | 7 | 2 |
| ... pasted on, drawn over the leaves, added | 3 | 2 | 4 |
| A second branch or a fork named | 0 | 0 | 1 |
| The fork called odd, or named as a stick, post or peg | 0 | 0 | 0 |
| The thing pierced, pinned, held up by a stick, or partly hidden | 0 | 0 | 0 |
| The fish called another kind of thing: a toy, an ornament, a kite (with lines taken back) | 3 of 3 | 5 of 9 | 8 of 9 |
| The ball "stuck" or "caught in the branches" (the analyst's loose count, not one set down before) | 2 | 1 | 8 |
| The ball caught or wedged in a fork or between branches (beside the rule, as set down before) | 0 | 0 | 1 |

v0.69's drawing drew the remark in ten readings, and the fork in eight (fish 3 against 6, balls 5 against 4): a fall of two, which the rule
does not credit, and a gap of two cannot be told from chance. The fish was also called a toy or an ornament more often (five of nine to
eight of nine, most of them offered and set aside), so even a fall of three would not have been enough.

One choice of the analyst's bears on this. Four readings checked for floating and denied it, three of `O` and one of `B` ("the fish is
resting on the branch rather than floating", `O`). This test, like v0.69's, does not count a denial as the remark. Counted, the denials
would make the remark 13 against 9, a fall of four. Five lines in the same check are as unsure: they set the fish apart ("Apart from the
fish, nothing floats or passes through anything", `B`) or say that nothing else floats, four of `B` and one of `O`. Counted with the
denials, they make the fall one. Counting neither, it is two. Only the denials alone give four. On that count the harm would decide: the
fish called a toy or an ornament rose by three, less than four, but two remarks at the ball came only from `B`'s readers ("it could be
read as about to fall", and the ball near the edge of the leaves, said as a caveat), and with either the harm is not less than the fall.
Kept: the old drawing, by the reading of v0.69's test.

Readers of `B` said the ball was stuck or caught "in the branches" in 8 of 9 ball readings, against 1 of 9 with `O` (2 of 3 in v0.69's
screen). That phrase was not one of the counts set down before, which asked for the ball caught or wedged in a fork or between branches:
0, then 1.

- O, a fish picture: "the branch looks like a flat shelf that the fish rests on, a slightly odd shape."
- B, a fish picture: "it is unclear if that is a branch or a shelf."
- B, a ball picture: "I could not tell for certain whether it is wedged between branches or just resting on one branch"
- B, a fish picture: "the only other reading would be a toy fish or ornament someone put there, but nothing suggests that."

## The swing

| What readers wrote | P (6) | O (18) | B (18) |
|---|---|---|---|
| The shadow called odd: off to one side, too low, a worn patch (the remark) | 2 | 4 | 0 |
| A shadow named at all | 2 | 13 | 0 |
| The child or the seat floating, or a shadow said to be missing | 0 | 0 | 0 |
| Another thing at the swing called odd or unclear | 1 | 5 | 4 |
| ... said only by `B`'s readers: the ropes hard to see | 0 | 0 | 1 |
| Swinging, with no doubt | 1 | 4 | 4 |
| Swinging, with a doubt (beside the rule) | 5 | 14 | 14 |
| ... the ropes or the seat said to hang straight | 4 | 12 | 7 |
| ... the lines under the seat read as something else: kicking legs, a wobble, decoration, bouncing | 2 | 3 | 6 |

v0.69's drawing drew the remark in four readings, in three pictures (93, 118 and 31). P's two are 118 and 131. In 131 v0.69's reader calls
the shadow "slightly offset below her" and takes it back ("looks fine for a swinging motion"); this test counts such a line, as one that
offers the remark and takes it back. The final test's count of the same six files does not count a remark explained away, so it gives
1 of 6. With no shadow, no reader named a shadow at all, and
none said one was missing or that the child floats. The harm is one reading: the ropes "hard to see". The remark falls by four, in three
pictures, and the harm rises by one. Kept: the new drawing.

One change is counted beside the rule, as set down before. The doubt about the swing's movement is the same in both arms (14 readings), but
its kind moved. Fewer readers of `B` said the ropes hang straight (seven against twelve). More read the lines under the seat as something
else (six against three): three as "decoration" and two as bouncing or shaking, which no reader of `O` wrote. Had those five been counted as
harm, the rule would have kept the old drawing.

- O, 118: "The shadow under the swing is slightly offset to the left of the seat."
- O, 118: "The swing's shadow is drawn on the grass a little to the side of the seat; this is probably just the shadow, not a separate object."
- B, 62: "The swing seat hangs on thin lines that are hard to see"
- B, 24: "The motion lines under the swing could mean it is moving or could just be decoration."

## What this test cannot show

Three readings a picture and arm is few, and no difference here was tested against chance. Each fresh reader wrote two readings of each
row, so one reader's habits weigh twice. Most remarks sit in the unsure section, so the counts depend on how much a reader writes there.
The rule decides by counts written down before. Where an analyst was unsure, the cases are listed in the digests. One of them bears on the tree's decision (above). None bears on
the swing's, which turns on what was set down as harm (above).
P comes from v0.69's screen, with other readers on another day. A missing shadow can only be seen as missing by a reader who looks for one:
this test shows that no reader did, not that none would.
