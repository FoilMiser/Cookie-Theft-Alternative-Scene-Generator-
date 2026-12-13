# v0.75: a new placing tested alone

Sam asked for v0.75, working from `flaws_v074.md`. That list had one row to act on: the man in the red T-shirt who waves in picture 103,
called a woman, or a person, in every screen since v0.63. Sam chose to try a placing rule for it, to test it on 103 and a few new pictures, and to keep it
only if the misreading falls in more than one picture and nothing else gets worse. It was tested blind as whole pictures before anything
went into the release. It was kept.

## What the fault is

103's man stands at the garden fence with his head at the tops of the boards. The gap between two boards has its top end behind his hair,
comes out under the back of his head and runs down beside his neck to his shoulder, where a ponytail would hang. Readers wrote "hair tied
back" and called him a woman. A survey of the release's 79 garden pictures (138 people) found this exact case once: in 103.

## How it was done

- **The new placing has a switch,** `scene.sw75("SEAM")`. `O` is v0.74's placing. `B` moves a person who waves, carries a box, walks a dog, points at dark clouds or sits on nothing in
  the garden, side to side and the shortest way (at most 40 units), when the person's outline hides the top end of a fence gap and lets it
  out first between eye level and the chest. The person's event moves with them, and the picture must still pass the generator's last
  tests. Where no move passes, the person stays.
- **First tries were mended before the test.** At first the waver's own keep-clear zone stopped every move, so 103's man could not move;
  the keep-clear zones that the person's own event already overlaps (round the person, a box or a dog) are no longer held against the move. Then the rule looked at only the middle of each gap, and
  after some moves an edge of the gap still came out beside the neck. It now looks at the gap and one unit of the board outline on each
  side (the outline's outer unit lies against the person's own outline and reads as part of it). With those mends, of the release's 149
  pictures only 103 changes: its waver moves 10 units.
- **Six pictures.** 103 and five new ones. A new picture was built as v0.74 draws it and kept only if a short-haired man (the man in red,
  the man with the beard, the grandfather) hangs a gap from his head by the survey's test. Then the same record was built again with the
  switch alone. Which pictures to take was written down before any reader saw one: in a fixed order from four searches, the first five in
  which `B` moves the man and nothing else but what his event drew, and no two with the same events done by the same people. Three pictures
  were passed over: one because `B` found no place and left it, one because it repeated a picture already taken, and one for both reasons. In all six the man
  is the man in red, waving.
- **One round: 36 readings.** 12 readers looked at three pictures each, all in one arm: 18 readings an arm, three a picture and arm. No
  reader saw a scene twice. Each was given the screen's own reader prompt, word for word but the folder, the number of pictures and the pictures.
- **The readers ran on Opus 5.5** (`claude-opus-5-5`, the `opus` setting), checked in each reader's own record. Each opened only its own
  pictures, one at a time, and wrote each file before it opened the next.
- **An analyst counted the answers,** also on Opus 5.5. It read only the tally of the readers' lines, no picture (its record: `tpdb_work/v075/bench_analyst_check.log`), and was not told which arm is the new placing. Its counts and
  quotes are in `isolation_v075/digest/`; all 155 of its quote lines were found word for word in the readers' own files (`digest_quote_check.py`), and an auditor found its other quotes too. `P` there is v0.74's own
  test's reading of 103, kept apart.
- **A fresh agent checked what the readers are shown at their start,** before the test: the notes' index names no drawing, event or
  finding, and the changed file names are code files and cast folders.
- **The rule was written down before any answer existed,** as in v0.69. The new placing is kept if its remark falls from O by three
  readings or more, in more than one picture, and its harm rises by less than the remark falls. If v0.74's placing draws the remark in
  fewer than three readings, the test cannot show a repair. A line that offers the remark and takes it back counts as the remark. The
  remark: the man called a woman (also as one of two readings), or his hair called tied back, a ponytail or long. The harm: anything called
  odd, wrong, unclear or a hazard about his place, about whom he waves at, or about his overlap with a person or a thing.

## Results at a glance

| What | New placing tested | Kept |
|---|---|---|
| A fence gap hanging from a man's head, read as a ponytail (R1) | B: the man moved sideways until no gap hangs from his head | new one kept (a fall of seven, in four pictures) |

**One picture changes in the release:** 103, whose waver stands 10 units to one side. Revision 69 places as revision 68 everywhere else,
and the cast is v0.74's.

## The man at the fence

| What readers wrote | P (1) | O (18) | B (18) |
|---|---|---|---|
| Called a woman, or "a man or a woman", or his hair tied back (the remark) | 1 | 7 | 0 |
| ... called a woman with no other reading | 1 | 2 | 0 |
| ... his hair tied back or a ponytail | 0 | 5 | 0 |
| Whom he waves at called unclear | 1 | 17 | 18 |
| His body or hand against the fence, a post or the gate remarked on (with lines taken back) | 0 | 2 | 7 |
| ... without the lines taken back | 0 | 1 | 3 |
| Another odd thing at or near him (not part of the harm as written; lines taken back included) | 0 | 0 | 3 |
| His mouth open, or calling out | 0 | 1 | 9 |

v0.74's placing drew the remark in seven readings, in four of the six pictures. `B` drew it in none. The harm counted by readings, as the
remark is, rose by one (17 to 18); counted kind by kind, by six. Both are less than seven. Kept: the new placing.

**Sam's condition and the written rule.** Sam's brief said to keep the rule only if the misreading falls in more than one picture and nothing else gets worse. The rule written down before the reading, v0.69's, stood in for "nothing else gets worse": it lets the
harm rise by less than the remark falls. By Sam's words one thing did get worse: remarks on the man's place against the fence or a pole
rose from 2 to 7 readings of 18 (from 1 to 3, leaving out the lines that take the idea back), and whom he waves at was called unclear once
more (17 to 18). The open mouth (1 to 9) is not part of the harm, and it is drawn the same in both arms. Sam was shown this after the final test, with
the written rule and the rise set side by side, and kept the rule (2026-12-12).

- O, 103: "this person could be read as a woman or as a man with longer hair"
- O, a new picture: "seems to have a small ponytail at the back"
- B, a new picture: "at a glance his outline sits right on the fence planks"

## What this test cannot show

Three readings a picture and arm is few, and no difference here was tested against chance. Each reader saw one arm only, so a reader's
habits and the arm cannot be told apart: the man's open mouth, drawn the same in both arms, was named once in O and nine times in B. Four of
the seven B lines about his place against the fence or a pole take the idea back in the same sentence; three of the seven come from one
reader. In 103 the move takes the man 10 pixels nearer the bird-feeder pole. The other odd things in B are readings of the wave as a signal
or a warning, beside the open mouth, and one about a boy's box. The screen, with other readers, may not agree.
