# v0.64: new drawings tested alone

Sam asked for v0.64, working from `flaws_v063.md`. This file covers the drawings that were tested blind before they went into pictures.

## How it was done

- **Every new drawing has a switch.** `O` is v0.63's drawing. `B` and `C` are new ones. Scene switches are `scene.sw64(NAME)`; cast switches are `TPDB_<NAME>64`.
- **The test pictures are v0.63's own.** 41 pictures of v0.63's screen were built again with the new drawings, each on its own plan. 12 of them were built a third time with the walk's second drawing. Every new picture was looked at beside the old one before the test.
- **Eight more pictures were made for the figure who sits on nothing.** v0.63 has three pictures of him, and one of them does not place with the new pose. So eight new scenes were built, each once with the old pose and once with the new: two each in the garden, park, playground and street. These eight were not held to the usual range of difficulty; the row reads the sitter, not the difficulty.
- **One round: 192 readings.** 24 readers looked at eight pictures each: 88 readings of the old drawings, 88 of `B`, 16 of `C`. A reader is a fresh agent. It gets the screen's own reader instructions and its eight pictures. Each reader saw a picture in one arm only.
- **The readers ran on Opus 5.5** (`claude-opus-5-5`), the readers' model since v0.57. This was checked in each reader's own record. So was this: every reader opened only its own eight pictures, and took them one at a time (24 of 24).
- **One sentence is new in the reader instructions** (after v0.63's slip K1): "Take the pictures one at a time: open one picture, write its file, and only then open the next."
- **Analysts counted the answers.** None of them saw a picture. Their counts and quotations are in `isolation_v064/digest/`.
- **`S` is v0.63's final test. `O` is the same drawing, read again by this round's readers.** They are kept apart, because readers differ from day to day.
- **Before the test, a fresh agent checked what every reader is shown at its start** (the notes' index, the list of changed file names and the last five commit titles). Nothing there named a drawing.

## The fresh readers saw some faults less

The prompt was the same as v0.63's, but for the one new sentence.

| Fault | S | O |
|---|---|---|
| The mark under the man's nose doubted (a moustache, or an open mouth, or a smear) | 7 of 11 | 0 of 24 |
| Which way a walker goes called unclear, or a second way offered | 4 of 12 | 0 of 16 |
| Who or what is in front at the washing line | 4 of 6 | 4 of 12 |
| The hose by the leg, or its path, called odd | 2 of 4 | 2 of 12 |
| The sitter with no seat could be squatting or crouching | 2 of 2 | 5 of 12 |

**What this means.** As in v0.63, the test can show harm better than it can show a repair. For the moustache and the walk, the fresh readers hardly named the old fault, so a new drawing had nothing to gain and could only lose. A new drawing was kept when the fault it was made for went down and nothing the picture is for was lost. It was left out when it gained nothing and brought a new doubt.

## Results at a glance

| What | New drawing tested | Kept |
|---|---|---|
| Who is in front at the washing line (R2) | B: the posts meet the grass higher up, behind the person who hangs the washing | **B** |
| The blocked hose by the leg (R4) | B: the hose rises to the hand clear of the legs | **B** |
| The garden's flower pots | B: the two pots stand at the fence's foot | **B** |
| Which way a walker goes (R1) | B: the rear leg ends over the heel of its shoe. C: and the front sole tips up | **old one kept** |
| The mark under the man's nose (R5) | B: his mouth lower and narrower under the moustache | **old one kept** |
| The figure who sits on nothing (R3) | B: leaning back, legs stretched out, nothing behind his back | **old one kept** |
| The paint tin beside the painter | B: the tin moves away from a figure placed before the painter | **old one kept** |

Not drawn at all, so not tested: the bulge in the hose (R4's second half; earlier releases tested it four times), a new drawing of the garden tap, whose plate one reader said could float before the wall (v0.60's drawing of it lost v0.61's test), the kite's string behind the fence (the fence's top would cut it), and a new pose for the waterer in picture 121. R6 (the branch, the wind, the box, the seeds) was left, as the list says.

**No figure changes.** All three cast drawings lost. So v0.64's cast is v0.63's, file for file.

## The washing line

In v0.63 the posts' feet were drawn lower in the picture than the shoes of the person who hangs the washing. So she seemed to stand behind the posts while she was drawn over the line. Now the posts meet the grass higher up, behind her. A raker goes near a post only if she has no other place. A game of catch keeps its players and its ball off the posts.

| What readers wrote | S (6) | O (12) | B (12) |
|---|---|---|---|
| Who or what is in front of a post or the line: odd or unclear | 4 | 4 | **0** |
| ... the ball and a post | 1 | 2 | 0 |
| ... a person and a post | 1 | 1 | 0 |
| ... a person and the clothes on the line | 2 | 1 | 0 |
| The posts or the line called odd | 0 | 0 | 0 |
| Hanging the washing read with no other idea (10 readings in O and B) | 5 of 5 | 5 | 1 |
| Taking the washing down offered as well | 0 of 5 | 3 | 6 |

- S: "it is a little unclear whether she is in front of or behind the hanging clothes"
- O: "she may be partly hidden by the post, which makes her depth slightly unclear"
- B, the game of catch: "The ball is in the air between them, heading towards her."
- O: "it could be either hanging it up or taking it down"

**B is kept.** No reader of the new drawing was unsure who is in front.

Two things to hold against that. One of O's four doubts is about the woman and the clothes, which the new drawing does not change. And taking the washing down was offered as a second idea twice as often with the new drawing, though the woman, the washing and the line are the same pixels in both arms: the only pixels that differ in these six pictures are the posts' feet and the flower pots. The final test's readings of the washing were to be the check. They came out the same way: taking the washing down is offered in 4 of 5 pictures (0 of 5 in v0.63). So the rise shows in both tests, and it cannot be put down to the readers alone (R3 of `flaws_v064.md`).

## The hose

The dog stands on the hose and no water comes. In v0.63 the hose bowed back toward its holder on the way up, over the near shoe and along the shin or the dress. Now it rises in one curve to the hand, clear of the legs.

| What readers wrote | S (4) | O (12) | B (12) |
|---|---|---|---|
| The hose by the leg, or its path, called odd or unclear | 2 | 2 | 1 |
| ... in the two pictures it was said of in v0.63 | 2 of 2 | 2 of 6 | 1 of 6 |
| ... "in front of or behind" hard to tell, in those two | 2 of 2 | 1 of 6 | 0 of 6 |
| The dog on the hose read as the reason for no water | 4 | 12 | 12 |
| A bulge or swelling named | 4 | 7 | 8 |

- S: "The upright part of the hose passes very close to the front of the man's leg; it is hard to tell if it is in front of or behind him."
- B: "The hose's path is a bit odd: it goes from the reel along the ground, under the dog, then sharply up to the woman; it looks fine but the woman appears to stand just behind where the hose rises."

**B is kept.** It loses nothing: the blocking is read in every reading of both arms.

## The flower pots

The garden's two pots stood on the lawn, some way in front of the fence. Now they stand at the fence's foot. Where that place is taken, they are left out (one picture of the test).

| What readers wrote | S (5) | O (10) | B (10) |
|---|---|---|---|
| The pots named | 5 | 10 | 8 |
| Said to be by, near or against the fence | 2 | 4 | **8** |
| Called odd in place | 1 | 0 | 0 |
| Called odd in size, floating or in the way | 0 | 0 | 0 |

- O: "Two potted plants stand near the fence"
- B: "Two potted plants stand against the fence"

**B is kept.** The two readings of B that do not name the pots are of the picture where they are left out.

## Not kept

**The walk.** The walker's rear shoe lay behind the shin's end, so the foot could seem to point the other way. B puts the rear leg's end over the heel. C does that and tips the front sole up.

| What readers wrote | S (12) | O (16) | B (16) | C (16) |
|---|---|---|---|---|
| Walking read with no other idea | 11 | 10 | 10 | 13 |
| The way called unclear, or a second way offered | 4 | 0 | 2 | 1 |
| Face or body against the feet or legs | 3 | 2 | 0 | 1 |
| A foot or leg named as odd | 2 | 1 | 0 | 0 |
| Two readers of one picture give opposite ways (of 4 pictures) | | 0 | 1 | 1 |

- S: "Her head faces left, but her feet point slightly different ways"
- B: "if she were moving right/backwards, the rock could be a tripping hazard. I read her as walking left."

The fresh readers of the old drawing never called the way unclear. Each new drawing brought a second way back in one or two readings, and one picture in each new arm was read as going left by one reader and right by another. Neither is kept.

**The moustache.** His mouth was drawn lower and narrower, so that skin shows between it and the moustache.

| What readers wrote | S (11) | O (24) | B (24) |
|---|---|---|---|
| The mark doubted | 7 | 0 | 0 |
| A moustache named plainly | 1 | 9 | 8 |
| Glum, sad, tired or worried | 2 | 3 | 7 |
| Called a boy only | 1 | 0 | 3 |
| Called a man only | 7 | 21 | 19 |

- S: "A small dark mark under his nose could be a moustache or an open mouth."
- O: "a man with a moustache in a red T-shirt and blue trousers"
- B: "his expression looks a bit glum"
- B: "a boy in a red T-shirt and blue jeans"

No fresh reader doubted the mark in either arm. The new mouth made him look glum more often and a boy three times. It is not kept.

**The figure who sits on nothing.** v0.63's readers offered a squat or a wall sit. The new pose leans back with the legs stretched out, which nobody can hold without a seat, and nothing may stand close behind his back.

| What readers wrote | S (2) | O (12) | B (12) |
|---|---|---|---|
| The missing seat said | 2 | 12 | 11 |
| Called odd, wrong or impossible | 2 | 10 | 9 |
| A squat or a crouch offered | 2 | 5 | **0** |
| Sitting on the ground or the grass offered | 0 | 1 | **8** |
| ... written as what he does, not as a doubt | 0 | 0 | 2 |
| "Leaning back" | 0 | 0 | 7 |
| The missing seat said, and no other posture offered | 0 | 6 | 3 |

- O: "he could be read as squatting, but his pose is clearly a seated one with knees bent at a right angle"
- B: "while sitting leaning back on the grass, posed as if in a chair although there is no chair under her."
- B: "sits on the grass, leaning back"

The squat is gone, but sitting on the ground took its place and is more common. One reader of the new pose did not find a missing seat at all. The new pose is also wider, so it finds a place less often (21 of 48 tries against 25). It is not kept, and neither are its two new poses in the cast.

**The paint tin.** The rule moves the tin of one picture, and no reader of either arm remarked on that tin (2 readings each). It does not move the tin in the picture it was named in, where the other figure is placed after the painter. A stricter rule that would mend it leaves that picture, one of the set, with no layout. It is not kept.

## Defaults

- Scene: `SW64_DEFAULT` names `SITAIR` and `TINSIDE` with "O"; `LINECLEAR`, `HOSELEG` and `POTS` are "B".
- Cast: `WALK64`, `LIP64` and `SITAIR64` are "O". No figure is drawn anew, and the builder's version stays 0.63.0.
- What the numbers cannot show: with 2 to 24 readings an arm, a difference of one or two readings is noise. The hose and the pots are kept on v0.63's screen and on a look at each picture as much as on this test.
