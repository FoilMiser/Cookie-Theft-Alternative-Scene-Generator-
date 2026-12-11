# v0.69: new placings tested alone

Sam asked for v0.69, working from `flaws_v068.md`. That list had eleven rows. Two of them asked for a change in where a figure is put, and
both were tested blind as whole pictures before anything went into the release. Neither was kept. The other nine rows were looked at and
left (`flaws_v069.md`, the list for v0.70, says why for each); for five of them the list itself had proposed that.

## How it was done

- **Every new placing has a switch.** `O` is v0.68's placing. The switches are `scene.sw69(NAME)`: RUNLAST (the runner's last try, R1 of the
  list) and PONDEND (a figure at the pond's end, R5). RUNLAST has two arms: `B` takes the first spot off the bench's line and keeps the
  picture's plan; `C` gives the layout up, so the picture is planned anew. PONDEND has one: `B` sets a standing figure at the pond's depth
  well clear of the pond's outline, and not onto the lamp post.
- **First tries were mended before the test.** RUNLAST `B` at first found no spot in picture 112 among the eighty it tried, so it goes on to
  240 more. PONDEND `B` at first measured the wrong gap: it moved 92's figure onto the lamp post and 101's hardly at all. It now measures
  from the feet to the nearest point of the pond's outline and keeps the figure off the post. With those mends, of v0.68's seven runner pictures
  only 112 changes under RUNLAST, and of its 37 park pictures only 92 and 101 under PONDEND.
- **Two rows, six pictures a row.** The runner row has v0.68's 112 and five new pictures; the pond row has 92 and 101 and four new ones. A new
  picture was built as v0.68 draws it and kept only if it shows the row's fault (the runner straight behind the bench, by the test the
  generator itself uses; a standing figure's feet within 48 units of the pond's outline). Then the same record was built again with the
  row's switch alone. Which pictures to take was written down before any reader saw one: the first five runner pictures in which `B` moves
  the runner (one, in which `B` found no spot and left the picture as it was, was passed over), and the first four pond pictures in which
  `B` moves the figure.
- **What moved.** In the pond row `B` moves only the standing ice-cream eater, in all six pictures. In the runner row `B` moves the runner,
  and in the five new pictures the figures placed after him move too; one of them changed its layout. In 112 `B` moves only the runner,
  far back by the path. In the five new pictures both `B` and `C` set the runner in the front of the picture.
- **One round: 90 readings.** 18 readers looked at five pictures each: three runner pictures, all in one arm, and two pond pictures, both in
  one arm. The arms of the two rows were crossed, three readers to each pair. So the runner row has 18 readings an arm and the pond row 18,
  three a picture and arm. No reader saw a scene twice. Each was given the screen's own reader prompt, word for word.
- **The readers ran on Opus 5.5** (`claude-opus-5-5`, the `opus` setting), checked in each reader's own record. Each opened only its own
  pictures, one at a time, and wrote each file before it opened the next. One reader corrected a file it had just written, before it
  opened the next picture.
- **Analysts counted the answers,** one for each row, also on Opus 5.5. Neither saw a picture, and neither was told which arm is the new
  placing. Their counts and quotations are in `isolation_v069/digest/`. `P` there is v0.68's own test's reading of the same picture, kept
  apart: readers differ from day to day.
- **No fresh agent checked what the readers are shown at their start before this test,** as was done in v0.68. Looked at afterwards: the notes'
  index names no drawing, the changed file names are code files and a library folder, and the last five commit titles are the release
  titles. The check was run later that day, before the set was carried over, and not again just before the screen's readers.
- **The rule was written down before any answer existed,** the same as v0.68's. A new placing is kept if its remark falls from O by three
  readings or more, in more than one picture, and its harm rises by less than the remark falls. If v0.68's placing draws the remark in fewer
  than three readings of the row, the test cannot show a repair: the row is "not shown". A line that offers the remark and takes it back
  counts as the remark. Anything that only a new arm's readers call odd, wrong or a hazard at the row's figure or at what moved counts as
  harm; for `C`, which plans the picture anew, anything in the picture.

## Results at a glance

| What | New placing tested | Kept |
|---|---|---|
| A runner straight behind a bench, read as leaping over it (R1) | B: the first spot off the bench's line; C: the picture planned anew | old one kept (a fall of one, and none) |
| A figure at the pond's end, read as at its rim (R5) | B: the figure set well clear of the pond's outline | old one kept (not shown; the remark rose) |

**Nothing changes in the pictures.** Both switches stay in the source at "O". Revision 63 places as revision 62, and the cast is v0.68's.

## The runner

| What readers wrote | P (1) | O (18) | B (18) | C (18) |
|---|---|---|---|---|
| Running, with a bench idea offered as well (the remark, counted broadly) | 1 | 4 | 3 | 4 |
| ... a leap or jump over the bench, standing on it or running into it, named | 1 | 2 | 0 | 0 |
| ... only heading toward the bench | 0 | 2 | 3 | 4 |
| Floating, hovering or in the air (with lines taken back) | 0 | 6 | 4 | 5 |
| A bump or a collision named | 0 | 3 | 4 | 1 |
| A rock just behind the runner, to be tripped on or run over | 0 | 0 | 6 | 0 |
| The runner called hard to make out or his pose or face odd | 0 | 0 | 6 | 1 |
| The runner over or against the pond's edge, or another oddity of his | 0 | 2 | 6 | 8 |
| Said to be in the front of the picture | 0 | 0 | 15 | 14 |

v0.68's placing drew the remark in four readings, two of them a leap or a run into the bench. `B` lowers it by one and `C` by none. Both
bring harm: in `B` a rock behind the runner and his face or pose, in `C` the runner against the pond's edge. Kept: the old placing. In 112
alone, the remark falls from two of three to none in `B`, but that is one picture, and its readers called him small and far off.

- O, 112: "It most likely reads as him running past behind the bench, but it could also be read as him about to jump over or run into the bench."
- O, a new picture: "The runner is drawn just above and behind the bench; he reads as being further back, not standing on it."
- B, a new picture: "which could also be read as him being in the air or slightly floating. The running reading seems intended."

## The pond's end

| What readers wrote | P (2) | O (18) | B (18) |
|---|---|---|---|
| At the pond's rim or edge, right at it, very close, or the feet's place unclear (the remark) | 2 | 1 | 5 |
| ... with the two unsure cases moved out | 2 | 1 | 3 |
| Near or beside the pond, nothing odd | 0 | 5 | 2 |
| By the lamp post, the pond named apart | 0 | 12 | 11 |
| Something odd about the figure and the lamp post offered | 0 | 2 | 0 |
| Very close to the post or almost touching it, with contact denied | 0 | 2 | 9 |
| In someone's way, too close to someone, hard to make out | 0 | 0 | 0 |
| Another odd thing at or near the figure | 0 | 1 | 5 |

v0.68's own test read the remark in both 92 and 101. The fresh readers of v0.68's placing gave it once in 18, and not in 92 or 101. So the
test cannot show a repair. The new placing drew it five times, and set the figure near the lamp post in nine readings that say he is close
to it but not touching. Kept: the old placing.

- P, 101: "it is not completely clear whether his feet are on the grass beside the pond or right on its rim"
- O, a new picture: "The man stands very close to the pond's rim and the lamp post"
- B, a new picture: "stands right at the left end of the pond, near the reeds, which makes it look as if he might be at the water's edge"

## What this test cannot show

Three readings a picture and arm is few, and no difference here was tested against chance. Each fresh reader wrote three runner readings
and two pond readings, so one reader's habits weigh more than once. Most remarks sit in the unsure section, so the counts depend on how
much a reader writes there. The rule decides by counts written down before; where an analyst was unsure, both ways are given above, and no
decision turns on them. P comes from v0.68's test, with other readers on another day: the two remarks there did not come back with fresh
readers of the same pictures.
