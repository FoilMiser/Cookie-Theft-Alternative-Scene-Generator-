# v0.73: what the final blind test found (the work list for v0.74)

Nineteen readers described 149 pictures: the set's 21 and 128 probes (test pictures). All 149 are v0.72's, to the pixel, and keep v0.72's blind numbers. Six scorers marked the descriptions. The readers' and the scorers' instructions are v0.72's, word for word but the folder and the pictures dealt. Nothing was mended after the test, and nothing was read again.

Nothing was drawn and no probe was added. v0.72's list asked for a second reading of the same pictures: it read the man in red's mark by the sum and called the other jumps chance "until a second test agrees". So this test reads the same 149 pictures again, with a new deal (`make_readers.py 19 --spread --seed 73`) and fresh readers, scorers and analyst. Every move between the two tests is chance: the readers', the deal's, the scorers' or the counting's.

## In short

- **Nothing was drawn.** Every row of v0.72's list said to leave it. Sam's brief did not ask for the one row (the man in red who waves) that could be tried on request. Placement revision 67 places and draws as revision 66. No probe was added, so no picture changed its number.
- **All 64 event types pass, all at 1.00,** each in at least five pictures. All 19 pairs of animal event and angle pass.
- **1,536 of 1,536 things to find have full marks,** as in v0.72. None was misread. All 133 pictures with white clouds have them named.
- **The set has 291 of 291**, as in v0.70 to v0.72.
- **Doubts moved a little, both ways.** On the 131 pictures that v0.72 compared: another idea in the main text 3 times (v0.72: 5), only in the unsure section 102 (92), a near word 6 (4). Odd spots 42 (50). A description has 552 words (540). On all 149 pictures, 44 of 64 types pass with the "two" and the "unsure" halved (v0.72: 47). With the near words halved as well, 44 pass (47).
- **The second test mostly did not agree.** The pointer row held at 4 of 5, in the same four pictures, each time only in the unsure section. It was 1 to 3 of 5 from v0.67 to v0.71. A kite's string held only as the analysts counted it: 6 of 8, then 5, all strings described as slack, which v0.71's analyst did not count. Called odd in so many words, it was 2, then none. The other rows that jumped in v0.72 fell back on the same pixels. The pan's water fell from 5 of 5 to 3 of 5 and the lines under the swing from 4 of 6 to 1 of 6. The man in red's mark, plainly named or doubted, fell from 12 files in v0.71 and v0.72 to 7. The branch under a thing in a tree, 4 of 18 in both earlier tests, fell to 0 of 18.
- **The man in red who waves (103)** is called a woman again, "brown hair tied back". This time a small dark mark under the nose is doubted: "could be read as a mouth or a small moustache. It is most likely just her mouth." That makes 11 tests from v0.63: a woman 9 times and a person twice, the hair tied back or in a ponytail in 10.
- **A fisher well back from the pond** was counted in 3 of 5 (v0.72: 0 of 5). That is mostly the analysts' line. v0.72's readers of 45 and 139 said much the same and explained it away, and v0.72's analyst did not count them. This test's reader of 145 also says it "looks fine", and was counted.

## Headline (the 21 pictures of the set)

| | v0.70 (same set, the swing with no shadow) | v0.71 (same set, the same pixels, another deal) | v0.72 (same set, the same pixels, new numbers and another deal) | v0.73 (same set, the same pixels and numbers, another deal) |
|---|---|---|---|---|
| Things | 1.00 | 1.00 | 1.00 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences (what is about to happen, and why) | 1.00 | 1.00 | 1.00 | 1.00 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 1.00 | 1.00 | 1.00 | 1.00 |
| Things to find | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 |

**The gate.** 64 of 64 event types pass, all at 1.00. Every type was read in at least five pictures (47 types in exactly five). All 19 pairs of animal event and angle pass, each in at least two pictures (`vision/v073/gate_yaw.json`).

## No item under full marks

**All 1,536 items have full marks:** the 1,352 that v0.71 and v0.72 had, and the 184 of v0.72's new probes. The scorers flagged 130 of them (v0.72: 113): 3 "two", 121 "unsure" and 6 "near".

**The clouds.** All 133 pictures with the item have a cloud named (`cloud_check.py`, before any score existed), and every reader named one in each of its pictures with the item.

**The swing.** The swing's own item ("on the swing") has full marks in all six swing pictures, with no doubt flagged, as in v0.69 to v0.72. The item does not ask whether the swing moves (see the lines under the seat, below).

## How many doubts

The scorers mark a full score even when the reader also offered something else. There are three kinds.

| | v0.72 (the 131 pictures from v0.71, 1,352 things) | v0.73 (the same 1,352, the same pixels) | v0.72's new probes (184 things) | v0.73 (the same 184) |
|---|---|---|---|---|
| Another idea in the main text ("two") | 5 | 3 | 1 | 0 |
| Another idea only in the unsure section ("unsure") | 92 (6.8%) | 102 (7.5%) | 11 (6.0%) | 19 (10.3%) |
| A near word ("near") | 4 | 6 | 0 | 0 |
| Odd spots logged | 50 | 42 | 8 | 8 |
| Words in a description | 540 | 552 | 536 | 523 |

The scorers logged 13 figures by a word outside their names (v0.72: 11), all people:
- "boy" for a man four times (71, 79, 91, 119), and "boy or young man" once (80);
- "girl" for a woman four times (3, 8, 48, 121), and "girl or young woman" once (37);
- "young man or boy" for the teenager (65);
- "older man" for the grandmother (1);
- "woman" for the man in red who waves (103).

The four grown figures that readers sometimes call young were called young first in 9 of 110 appearances in the old pictures (v0.72: 8 of 110; `tools/cycle/who_cmp.py`), and in 1 of 7 in v0.72's probes (1 of 7). The woman in the yellow dress was called young first in 3 of 24 (37, 48, 121). She had 0 of 24 in each test from v0.67 to v0.72, but earlier lists counted her called a girl in 5 of 18 and 6 of 27. Her pixels have not changed.

The scorers logged their odd spots unevenly: 11, 14, 4, 6, 10 and 5. Their flags: 24 of 244 items, 18 of 245, 30 of 290, 18 of 255, 24 of 277 and 16 of 225.

## What moved, on the same pixels

| | v0.72 | v0.73 (the same 131 pictures) |
|---|---|---|
| Full marks | 1,352 of 1,352 | 1,352 of 1,352 |
| "two" | 5 | 3 |
| "unsure" | 92 | 102 |
| "near" | 4 | 6 |
| Odd spots | 50 | 42 |

Items flagged on those 131 pictures went from 101 to 111. By event they went both ways, by up to five in one event. These moved by three or more (`tpdb_work/v073/flags_cmp.py old`):
- the bird and the sandwich: 8, then 3 of 21;
- the dog playing: 4, then 0 of 7;
- the dog on the hose: 12, then 9 of 20;
- the lost balloon: 3, then 6 of 15;
- the paint tracks: 0, then 3 of 12.

Readers and scorers were Claude Opus 5.5 in both tests, and every picture is the same to the pixel, so these moves are chance.

## The old complaints, counted by one brief

One analyst read every description of this test with v0.72's brief, word for word but the folder. It has the same rows, R1a to L10, and the same pictures under each. The file is `tpdb_work/v073/oldc_v073.md` in the work folder. `oldc_quotes.py` looked up every quote in its own description file: the script found 205 of 211, letter for letter. The other six were found by hand:
- four are on a line that names another picture first (140, 40, 147 and 67);
- two have quote marks inside them (37 and 10).

**By name.** The pictures kept their numbers, but the tables are still compared by picture name (`tpdb_work/v073/oldc_byname73.py`). Each row is counted on the 131 pictures that v0.71 and v0.72 had. v0.72's 18 probes are counted apart.

**Measures of chance.** Each pair below is the same pixels, read by fresh readers with other bundles:

| Tests compared | Rows the same | By one picture | By two | By three or more |
|---|---|---|---|---|
| v0.70 against v0.71 (78 rows) | 46 | 20 | 8 | 4 |
| v0.71 against v0.72 (79 rows) | 50 | 17 | 6 | 6 |
| v0.72 against v0.73 (the same 79 rows) | 45 | 20 | 8 | 6 |

Each test had its own analyst, so the counting's chance is in these figures too.

Rows with a count in either test, on the 131 pictures (the rows that only say what a reader saw as meant are left out):

| Row | v0.72 | v0.73 |
|---|---|---|
| The hose's bulge called unclear or given another idea (R2b) | 3 of 5 | 5 of 5 |
| The dog said to stop the water: plainly, or only with a hedge (R2c) | 0 and 5 | 1 and 4 |
| Washing: hanging up only, or taking down offered (R3a) | 5 and 0 | 3 and 0 (two readers offer "adjusting a peg") |
| Planting only, or pulling up offered (R3b) | 3 and 2 | 2 and 3 |
| A walker's way unclear; a walker's foot odd (R4) | 5 and 0 of 131 | 1 and 0 |
| The goat's rope odd (R5a) | 1 of 4 | 1 of 4 |
| The rod called very long, or the fisher far back (R6b) | 0 of 3 | 1 of 3 |
| The pram on the grass or beside the path; its place odd (R7) | 2 and 1 of 6 | 2 and 0 |
| The sitter given another posture, only in the unsure section (R8a) | 1 of 3 | 1 of 3 |
| The man in red: a moustache plainly; the mark doubted; young first (R8b) | 11, 1, 8 | 5, 2, 7 |
| The painter's tin in an odd place (R8c) | 1 of 9 | 0 of 9 |
| The branch under a thing in a tree odd (R8d) | 4 of 18 | 0 of 18 |
| The wind moves nothing but the hat (R8e) | 1 of 5 | 1 of 5 |
| The seesaw's girl stuck: plainly, or with a hedge (S) | 5 and 0 | 3 and 1 |
| A kite's string called odd (P2): as counted; in so many words | 6 and 2 of 8 | 5 and 0 of 8 (see below) |
| A figure's feet said to be off the ground (P4) | 0 of 131 | 6 of 131 (see below) |
| A watering can low, hidden or with a hose-like jet (P6) | 0 of 6 | 3 of 6 |
| The runner's feet at or over a bench (P7) | 1 of 7 | 0 of 7 |
| The pointer said to point at another thing (P8) | 4 of 5 | 4 of 5 |
| The barrow: pushed only; pulled as the main reading (N1a) | 5 and 0 | 5 and 0 |
| The pan's water called odd (N2) | 5 of 5 | 3 of 5 |
| The lamp post's place or size odd (N3) | 1 of 37 | 1 of 37 |
| The runner about to leap over a bench; running at a thing (N4) | 1 and 0 | 0 and 2 |
| Drips said to come from the laundry basket (N6) | 3 of 5 | 4 of 5 |
| Feet at or past the pond's rim (N7) | 4 of 37 | 5 of 37 |
| A rock called a thing to trip on (M2) | 0 of 22 | 2 of 22 |
| A runner at or leaving the picture's edge (M3b) | 1 of 7 | 1 of 7 |
| A waver's hand given another reading (L1a) | 0 of 7 | 1 of 7 |
| A child on a slide said to sit above the chute (L2) | 0 of 3 | 2 of 3 |
| A duck called tilted or odd (L3) | 0 of 11 | 1 of 11 |
| A kneeler's back leg called odd, or another posture given (L5) | 1 of 5 | 0 of 5 |
| The runner in the air, or his shadow odd (L6) | 1 of 7 | 2 of 7 |
| A moustache on a waver, or a mark at the mouth (L7) | 0 of 7 | 2 of 7 |
| A figure very close to a lamp post (L8) | 0 of 37 | 1 of 37 |
| The swing's child floats, or a shadow said to be missing (L9) | 0 of 6 | 0 of 6 |
| The lines under the swing read as something else (L10) | 4 of 6 | 1 of 6 |

Six rows moved by three or more:
- **A walker's way (R4a):** 5, then 1.
- **The man in red's plain moustache (R8b a):** 11, then 5.
- **The branch (R8d):** 4, then 0 on the old pictures. Two of v0.72's three probes now have it (52, 105), against one before.
- **Feet off the ground (P4):** 0, then 6. The six are five jumpers and a runner said to be in the air, which is what a jump shows. None is called odd, and v0.72's analyst did not count them.
- **The watering can (P6):** 0, then 3. All three are the upward water (73, 143, 149), whose readers offer a jet or a spray arcing from the can (143: "the stream is meant to be a jet arcing out of the can"). That hedge is already known and was tested in v0.56.
- **The swing's lines (L10):** 4, then 1.

The kite's string: both this analyst and v0.72's counted strings described as slack or looping on the grass, as the row's examples allow ("a slack loop"). That gives 6 in v0.72 and 5 now (28, 41, 49, 146, 149). v0.71's analyst set such strings apart as explained away, and counted 0. Called odd in so many words, it was 2 in v0.72 (41, 146) and none now.

## The second test

v0.72's list asked for the rows that moved by three or more to be read again before anything was done: the man in red's mark, the pointer, the pan's water, the swing's lines and the kite's string. The branch and the lamp post are set beside them.

| Row | v0.71 | v0.72 | v0.73 |
|---|---|---|---|
| The man in red: a moustache plainly or the mark doubted (R8b a and b, the sum) | 12 | 12 | 7 |
| The pointer said to point at another thing (P8) | 1 of 5 | 4 of 5 | 4 of 5 |
| The pan's water called odd (N2) | 2 of 5 | 5 of 5 | 3 of 5 |
| The lines under the swing read as something else (L10) | 1 of 6 | 4 of 6 | 1 of 6 |
| A kite's string called odd (P2), as both later analysts counted it, slack loops included | 0 of 8 | 6 of 8 | 5 of 8 |
| A kite's string called odd in so many words | 0 of 8 | 2 of 8 | 0 of 8 |
| The branch under a thing in a tree odd (R8d, old pictures) | 4 of 18 | 4 of 18 | 0 of 18 |
| The park's lamp post called odd (N3) | 2 of 37 | 1 of 37 | 1 of 37 |

**The pointer held.** It is the same four pictures (51, 96, 135, 137) in both tests, and every time the other target is offered only in the unsure section. In v0.73 the other targets are the man, the man or something else in the sky, the balloon, and "unclear" (137). In v0.72 they were the man or the dog, the swing's top bar, something higher up, and something unseen in the sky. The item ("... is pointing up at the sky") has full marks in all five pictures. The count was 2, 2, 3, 2 and 1 from v0.67 to v0.71, so two tests at 4 are above that range of 1 to 3.

**The kite's string held only as counted.** Both later analysts counted strings described as slack; v0.71's did not. In so many words, a string was called odd in 2 of 8, then none.

**The rest fell back.** The pan's water is the contradiction read and moves with the readers (4 of 5 in v0.70). The swing's lines are back where they were in v0.71. The branch, which did not jump in v0.72 (4 of 18 in v0.71 and v0.72), fell to 0 of 18. The man in red's mark is named in 7 files: 5 plainly and 2 doubted. One of the doubted is his own picture as the waver (103). He is called young first in 7 files. All of this is on the same pixels.

**The lamp post** is 1 of 37 again, in another picture than v0.72's (148: "slightly unusual but not impossible"; v0.72: 39). 148 was also one of v0.71's two.

Some of the readers' words:

- The man in red who waves (103): "a small dark mark under the nose that could be read as a mouth or a small moustache. It is most likely just her mouth."
- The pointer (P8; 137): "What the workman is pointing at is unclear."
- The pan (N2; 20): "which seems more than a flat pan would hold".
- The swing (L10; 9): "she might be swinging gently or simply kicking her legs".
- The fisher (R6b; 139): "She is standing quite far back from the water's edge, on the lawn rather than at the bank."
- The slide (L2; 122): "The child on the slide seems to be sitting a little above the chute surface rather than right on it, but this is minor."

## The list for v0.74

A row's count in one final test is weak evidence. On the same pixels the counts move by up to six pictures, as shown above. The list below leans on the drawing tests, where each picture is read three times in each arm.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The man in red who waves, called a woman with his hair tied back (103) | In all 11 tests from v0.63: a woman 9 times, a person twice, the hair "tied back" or "in a ponytail" in 10. In v0.61 and v0.62, readers saw the same figure in the same place as a man with a moustache. In v0.73 the mark under the nose is doubted as "a mouth or a small moustache" | A possible cue, untested: a fence seam behind his neck. It was there when readers saw a man too. One picture, so the rule (a fall in more than one) cannot pass a test of it. Leave, unless Sam wants it tried (keep a fence seam from running behind a figure's head or neck, in the planner, and see what moves) |
| R2 | The runner close behind the bench, read as leaping (14) | Leaping over the bench 0 of 7 (1 of 7 in v0.68 to v0.72). "Could also be read as a small jump or leap" 1, with "almost as if she is leaping" at another runner (18) | Tested for v0.69 and not taken. The remark lives in one picture, and the rule asks for a fall in more than one. Leave |
| R3 | The man in red's mark under the nose | Named plainly or doubted in 7 files (12 in v0.72 and v0.71): plainly 5, doubted 2. Young first in 7 (8). `who_cmp.py`: 4 of 30 (4 of 30) | Drawn and tested in v0.48, v0.53, v0.54 and v0.64. Leave, unless a new idea comes up |
| R4 | The hose's bulge under the dog | Called unclear or given another idea in 5 of 5 (3 of 5; 2 in v0.71), each as one of two readings (37: "could be a deliberate "squashed hose" or just a wider bit of hose"). The water stopped plainly in 1, with a hedge in 4 | Full marks. The bulge is the cue of the block: without it the block is lost (v0.56). Leave |
| R5 | The swing | Its child said to float or a shadow missing 0 of 6 (0 of 6). The lines under the seat read as something else 1 of 6 (4 of 6; 1 in v0.71). The swing hanging straight though it moves 0 of 6 (0) | Full marks on "on the swing", with no doubt, in five tests running. The lines fell back. Leave |
| R6 | The branch under a thing in a tree, read as a stick, a ledge or pasted on | 0 of 18 old pictures (4 of 18); 2 of 3 of v0.72's probes (52, 105; 1 of 3); one more explained away (104) | Tested in v0.68 (leaves over the thing) and v0.70 (a fork) and not taken. Leave, unless a new idea comes up |
| R7 | A figure at the pond's rim | 5 of 37 park pictures (4 of 37) | Tested for v0.69 and not taken. Leave |
| R8 | A park's lamp post called very tall or out on the open grass | 1 of 37 (1 of 37; 2 in v0.71; 4 in v0.70): 148 now, 39 in v0.72; 148 was also one of v0.71's two | Watched since v0.70. It moves with the readers and stays small. Leave |
| R9 | The pan's water called odd | 3 of 5 (5 of 5; 2 in v0.71; 4 in v0.70) | That is the contradiction read: a pan is not a watering can. Leave |
| R10 | The pointer said to point at another thing | 4 of 5 (4 of 5; 1 in v0.71), the same four pictures, each only in the unsure section | Full marks in every test. Two tests at 4, against 1 to 3 from v0.67 to v0.71. Leave; if it holds at 4 again, a drawing test of the arm's angle could be weighed |
| R11 | The man at the square-wheeled barrow said to pull it | Pulled as the main reading 0 of 5 (0 of 5; 1 in v0.70); pushing only, 5 of 5 | Tested in v0.66 (the pusher's lean, kept) and v0.67 (a pushing pose, not taken). Leave, unless a new idea comes up |
| R12 | The wind moves nothing but the hat | 1 of 5 (1 of 5) | Tested in v0.63 and not taken. Leave, unless a new idea comes up |
| R13 | A fisher said to stand well back from the pond | Counted in 3 of 5 (0 of 5): 45, and v0.72's probes 139 and 145. It was 1 of 3 in v0.64 and v0.67 and 0 in v0.65 and v0.68 | Mostly the analysts' line. v0.72's readers of 45 and 139 said much the same and explained it away ("so it reads as fine"; "so this looks plausible"), and v0.72's analyst did not count them; v0.72's scorers logged 45. This test's 139 says "slightly stretched but plausible" and 145 "this looks fine". Leave |
| R14 | A child on a slide said to sit just above the chute | 2 of 5 (109, 122). v0.72's analyst counted 0, but v0.72's scorers logged the same two pictures | Tested in v0.68 (the slide's seat on the chute) and not taken. Leave, unless a new idea comes up |
| R15 | Still open, tested earlier and not taken: the branch's fork (v0.70); the runner's last try and the pond's end (v0.69); the duck's level body, the kite's string (v0.68); the barrow's pushing pose, the opening in the leaves (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the paint tin (v0.64); the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up |
| R16 | An action and its reverse: planting or pulling up (3 of 5; 2 in v0.72), hanging washing up or taking it down (0 of 5, with two readers offering "adjusting a peg") | | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |

Smaller oddities, one to four pictures each, all at things drawn as before:
- **Pictures with a goat:** a goat tied up in a park (8, 145); the goat's rope across its front legs (8).
- **Figures overlapping things:** a figure overlapping the pond's front edge (39, 44, 45, 79); the dog over the door's step (33).
- **Hoses:** the hose over the flower bed's edge or round it (12, 25, 30); its route from the tap through the reel (119, 123); a flattened bit at the dog's feet that may be a drawing glitch (83).
- **Rocks:** a grey rock with no clear use (27, 35).
- **Pink:** a bright pink fence (4, 32, 56); pink paint behind the birdhouse pole (5).
- **Runners:** it is unclear why a runner runs (15, 18).
- **Digging:** a hole dug in the middle of a lawn (28, 76).
- **Stalls and things unexplained:** a stall with nobody minding it (92, 125); a garden with nobody in it (89); a box whose use is unclear (98).
- **Small drawing details:** the empty swing seat tilted by the wind while its ropes hang straight (31); a swing frame wide enough for two seats with one (122); a thrown ball above the catcher's hands (29); a bin in front of or behind the railings (10); the bulrushes over the pond's rim (101); a roller a little in front of the fence (112); a bench over the path's edge (116); a picnic blanket's uneven stripes (65); a small red bird whose pose is hard to make out (126).
- **Scene choices:** leaves swept in summer (66); fishing in a small park pond (139).

**For the way the test is run.** A second reading of the same pictures with the same numbers works as a measure of chance. Use it again when a list asks whether a jump holds.

## Notes on the keys and the scoring

- **K1. One picture at a time.** All nineteen readers opened a picture, wrote its file and only then opened the next. None changed a file once written. Each reader opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v073/screen_readers_check.py`, `screen_desc_check.py`). Descriptions run 317 to 909 words, 549 on average.
- **K2. The clouds were counted before the scores were read.** 133 of the 133 pictures with the item name a cloud.
- **K3. Each scorer ran one or two short commands over its own files** to count its items and read its files back. None opened a picture, the key map, or another scorer's file (`tpdb_work/v073/screen_scorers_check.py`, given each scorer as letter=id; each command read by hand).
- **K4. All readers, scorers and the analyst were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record. The session ran on it too.
- **K5. The same keys and numbers.** No picture changed its blind number, and the six scorers' keys hold the same values as v0.72's. The ranges are 1 to 25, 26 to 50, 51 to 75, 76 to 100, 101 to 125 and 126 to 149.
- **K6. Another deal.** `make_readers.py 19 --spread --seed 73` gave 16 readers eight pictures and 3 readers seven; every picture was dealt once. No reader holds a v0.72 bundle, and 38 of the 511 pairs of pictures that one reader held in v0.72 are held by one reader again. `deal_check.py`: no event over half; the largest share is 2 of 5.
- **K7. Two analysts drew lines differently.** v0.73's analyst counted jumpers said to be in the air under the feet-off-the-ground row; v0.72's did not. v0.73's analyst also counted fishers placed well back from the pond where the reader calls it plausible or fine; v0.72's set such remarks apart as explained away. Both counted kite strings that are only described as slack; v0.71's did not. Each is noted above.

## The set, the planner and the library

- **Like for like.** v0.72's set and probes were built again under placement revision 67 (`tools/cycle/carry_over.py`): 149 of 149 are the same to the pixel (21 and 128). Revision 67 places and draws as revision 66.
- **No new probes.** The 128 probes are v0.72's.
- **The cast.** Builder 0.68.0, v0.72's cast: `out073`, `lib073` and `gallery073` start as v0.72's files, checked file by file. The library keeps 435 variants, all valid, and the gallery 194.
- **The planner's numbers were left as they are.** The calibration is v0.72's to the byte: none of its 252 numbers moved.
- `verify_all` and `verify_probes` rebuild all 149 pictures exactly: 21 and 128.
