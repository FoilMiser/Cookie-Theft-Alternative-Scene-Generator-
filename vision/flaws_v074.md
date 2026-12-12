# v0.74: what the final blind test found (the work list for v0.75)

Nineteen readers described 149 pictures: the set's 21 and 128 probes (test pictures). All 149 are v0.73's, to the pixel, and keep v0.73's blind numbers. Six scorers marked the descriptions. The readers' and the scorers' instructions are v0.73's, word for word but the folder and the pictures dealt. Nothing was mended after the test, and nothing was read again.

Nothing was drawn and no probe was added. v0.73's list said to leave every row, and its pointer row asked whether the pointer would hold at 4 of 5 "again". Its note on method says to read the same pictures again when a list asks whether a jump holds. So this test is the third reading of the same 149 pictures, with a new deal (`make_readers.py 19 --spread --seed 74`) and fresh readers, scorers and analyst. Every move between the three tests is chance: the readers', the deal's, the scorers' or the counting's.

## In short

- **Nothing was drawn.** Every row of v0.73's list said to leave it. Sam's brief did not ask for the one row (the man in red who waves) that could be tried on request. Placement revision 68 places and draws as revision 67. No probe was added, so no picture changed its number.
- **All 64 event types pass, all at 1.00,** each in at least five pictures. All 19 pairs of animal event and angle pass.
- **1,536 of 1,536 things to find have full marks,** as in v0.72 and v0.73. None was misread. All 133 pictures with white clouds have them named.
- **The set has 291 of 291**, as in v0.70 to v0.73.
- **Fewer doubts, on the same pixels.** On the 131 pictures that v0.71 to v0.73 had: another idea in the main text 7 times (v0.73: 3), only in the unsure section 68 (102), a near word 6 (6). Odd spots 34 (42). A description has 561 words (552). On all 149 pictures, 53 of 64 types pass with the "two" and the "unsure" halved (v0.73: 44). With the near words halved as well, 53 pass (44). Nearly half of the fall is in one scorer's range: the first range had 24 flags in v0.73 and 6 now.
- **The pointer did not hold.** What a pointing figure points at was given another reading in 2 of 5 pictures (135, 137), after 4 of 5 in v0.72 and v0.73. That is back inside the 1 to 3 of v0.68 to v0.71. Each time it is only in the unsure section, with full marks. v0.73's list asked for a drawing test of the arm only "if it holds at 4 again", so there is none.
- **The man in red's mark moved most.** Named plainly or doubted in 17 files, on the same pixels: 6 in v0.73 counted the same way (v0.73's own count, 7, also took in his picture as the waver, 103), and 12 in v0.71 and v0.72.
- **The man in red who waves (103)** is called a woman again. The mark under the nose is doubted again: "an open mouth or ... a moustache". That makes 12 tests from v0.63: a woman 10 times and a person twice. The hair was tied back or in a ponytail in 10 of them; this time it is only "brown hair".
- **Three readings now measure chance.** On the 131 pictures, 46 of 79 rows of old complaints kept their count, 18 moved by one picture, 9 by two and 6 by three or more. v0.72 against v0.73 gave 45, 20, 8 and 6.

## Headline (the 21 pictures of the set)

| | v0.71 (same set, the same pixels, another deal) | v0.72 (same set, the same pixels, new numbers and another deal) | v0.73 (same set, the same pixels and numbers, another deal) | v0.74 (same set, the same pixels and numbers, a third deal) |
|---|---|---|---|---|
| Things | 1.00 | 1.00 | 1.00 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences (what is about to happen, and why) | 1.00 | 1.00 | 1.00 | 1.00 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 1.00 | 1.00 | 1.00 | 1.00 |
| Things to find | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 |

**The gate.** 64 of 64 event types pass, all at 1.00. Every type was read in at least five pictures (47 types in exactly five). All 19 pairs of animal event and angle pass, each in at least two pictures (`vision/v074/gate_yaw.json`).

## No item under full marks

**All 1,536 items have full marks,** as in v0.72 and v0.73. The scorers flagged 92 of them (v0.73: 130): 7 "two", 79 "unsure" and 6 "near".

**The clouds.** All 133 pictures with the item have a cloud named (`cloud_check.py`, before any score existed), and every reader named one in each of its pictures with the item.

**The swing.** The swing's own item ("on the swing") has full marks in all six swing pictures, with no doubt flagged, as in v0.69 to v0.73. The item does not ask whether the swing moves (see the lines under the seat, below).

## How many doubts

The scorers mark a full score even when the reader also offered something else. There are three kinds.

| | v0.73 (the 131 pictures from v0.71, 1,352 things) | v0.74 (the same 1,352, the same pixels) | v0.72's probes in v0.73 (184 things) | v0.74 (the same 184) |
|---|---|---|---|---|
| Another idea in the main text ("two") | 3 | 7 | 0 | 0 |
| Another idea only in the unsure section ("unsure") | 102 (7.5%) | 68 (5.0%) | 19 (10.3%) | 11 (6.0%) |
| A near word ("near") | 6 | 6 | 0 | 0 |
| Odd spots logged | 42 | 34 | 8 | 10 |
| Words in a description | 552 | 561 | 523 | 544 |

The scorers logged 9 figures by a word outside their names (v0.73: 13), eight people and one dog:
- "boy" for a man twice (11, 91);
- "girl" for a woman three times (3, 8, 135), and "girl or young woman" once (111);
- "older man" for the grandmother (1);
- "woman" for the man in red who waves (103);
- "puppy" for a dog (5). That dog's item lists no names, so the scorer took its accepted phrasings as its names.

The four grown figures that readers sometimes call young were called young first in 6 of 110 appearances in the old pictures (v0.73: 9 of 110; `tools/cycle/who_cmp.py`), and in 0 of 7 in v0.72's probes (1 of 7). The woman in the yellow dress is back to 0 of 24 (3 of 24 in v0.73, 0 in each test from v0.67 to v0.72). The woman in purple was called young first in 4 (3, 8, 111, 135; 2 in v0.73). Their pixels have not changed.

The scorers logged their odd spots unevenly: 15, 5, 4, 3, 8 and 9. Their flags: 6 of 244 items, 18 of 245, 22 of 290, 18 of 255, 17 of 277 and 11 of 225. In v0.73 the same six ranges had 24, 18, 30, 18, 24 and 16 flags.

## What moved, on the same pixels

| | v0.73 | v0.74 (the same 131 pictures) |
|---|---|---|
| Full marks | 1,352 of 1,352 | 1,352 of 1,352 |
| "two" | 3 | 7 |
| "unsure" | 102 | 68 |
| "near" | 6 | 6 |
| Odd spots | 42 | 34 |

Items flagged on those 131 pictures went from 111 to 81. By event they moved by up to five. These moved by three or more, all down (`tpdb_work/v074/flags_cmp.py old`):
- the seesaw: 7, then 2 of 15;
- the cat stalking a bird: 5, then 1 of 9;
- the water flowing upward: 6, then 2 of 9;
- the lost balloon: 6, then 3 of 15;
- the ball in a tree: 4, then 1 of 12;
- the paint tracks: 3, then 0 of 12;
- sitting on nothing: 3, then 0 of 9.

Readers and scorers were Claude Opus 5.5 in all three tests, and every picture is the same to the pixel, so these moves are chance.

## The old complaints, counted by one brief

One analyst read every description of this test with v0.73's brief, word for word but the folder. It has the same rows, R1a to L10, and the same pictures under each. The file is `tpdb_work/v074/oldc_v074.md` in the work folder. `oldc_quotes.py` looked up every quote in its own description file and found all 205, letter for letter.

**By name.** The pictures kept their numbers, but the tables are still compared by picture name (`tpdb_work/v074/oldc_byname74.py`). Each row is counted on the 131 pictures that v0.71 to v0.73 had. v0.72's 18 probes are counted apart.

**Measures of chance.** Each pair below is the same pixels, read by fresh readers with other bundles:

| Tests compared | Rows the same | By one picture | By two | By three or more |
|---|---|---|---|---|
| v0.70 against v0.71 (78 rows) | 46 | 20 | 8 | 4 |
| v0.71 against v0.72 (79 rows) | 50 | 17 | 6 | 6 |
| v0.72 against v0.73 (the same 79 rows) | 45 | 20 | 8 | 6 |
| v0.73 against v0.74 (the same 79 rows) | 46 | 18 | 9 | 6 |

Each test had its own analyst, so the counting's chance is in these figures too.

Rows with a count in either test, on the 131 pictures (the rows that only say what a reader saw as meant are left out):

| Row | v0.73 | v0.74 |
|---|---|---|
| The hose's bulge called unclear or given another idea (R2b) | 5 of 5 | 5 of 5 |
| The dog said to stop the water: plainly, or only with a hedge (R2c) | 1 and 4 | 0 and 5 |
| Washing: hanging up only, or taking down offered (R3a) | 3 and 0 | 5 and 0 |
| Planting only, or pulling up offered (R3b) | 2 and 3 | 2 and 2 (one more "planting or tending", set apart) |
| A walker's way unclear; a walker's foot odd (R4) | 1 and 0 of 131 | 4 and 1 |
| The goat's rope odd (R5a) | 1 of 4 | 1 of 4 |
| The rod called very long, or the fisher far back (R6b) | 1 of 3 | 0 of 3 (one explained away, set apart) |
| The pram on the grass or beside the path; its place odd (R7) | 2 and 0 of 6 | 2 and 0 |
| The sitter given another posture, only in the unsure section (R8a) | 1 of 3 | 1 of 3 |
| The man in red: a moustache plainly; the mark doubted; young first (R8b) | 5, 2, 7 | 12, 5, 3 |
| The branch under a thing in a tree odd (R8d) | 0 of 18 | 2 of 18 |
| The wind moves nothing but the hat (R8e) | 1 of 5 | 1 of 5 |
| The seesaw's girl stuck: plainly, or with a hedge (S) | 3 and 1 | 1 and 3 |
| A kite's string called odd (P2): as counted; in so many words | 5 and 0 of 8 | 1 and 1 of 8 (see below) |
| The swing hanging straight down though said to move (P3) | 0 of 6 | 1 of 6 |
| A figure's feet said to be off the ground (P4) | 6 of 131 | 0 of 131 (see below) |
| A watering can low, hidden or with a hose-like jet (P6) | 3 of 6 | 1 of 6 |
| The runner's feet at or over a bench (P7) | 0 of 7 | 1 of 7 |
| The pointer said to point at another thing (P8) | 4 of 5 | 2 of 5 |
| The barrow: pushed only; pulled as the main reading (N1a) | 5 and 0 | 4 and 1 |
| The pan's water called odd (N2) | 3 of 5 | 4 of 5 |
| The lamp post's place or size odd (N3) | 1 of 37 | 1 of 37 |
| The runner about to leap over a bench; running at a thing (N4) | 0 and 2 | 1 and 0 |
| Drips said to come from the laundry basket (N6) | 4 of 5 | 4 of 5 |
| Feet at or past the pond's rim (N7) | 5 of 37 | 4 of 37 |
| A rock called a thing to trip on (M2) | 2 of 22 | 0 of 22 |
| A runner at or leaving the picture's edge (M3b) | 1 of 7 | 0 of 7 |
| A waver's hand given another reading (L1a) | 1 of 7 | 1 of 7 |
| A child on a slide said to sit above the chute (L2) | 2 of 3 | 0 of 3 |
| A duck called tilted or odd (L3) | 1 of 11 | 0 of 11 |
| The runner in the air, or his shadow odd (L6) | 2 of 7 | 1 of 7 |
| A moustache on a waver, or a mark at the mouth (L7) | 2 of 7 | 1 of 7 |
| A figure very close to a lamp post (L8) | 1 of 37 | 0 of 37 |
| The lines under the swing read as something else (L10) | 1 of 6 | 2 of 6 |

Six rows moved by three or more:
- **A walker's way (R4a):** 1, then 4 (5 in v0.72).
- **The man in red's plain moustache (R8b a):** 5, then 12 (11 in v0.72).
- **The man in red's mark doubted (R8b b):** 2, then 5.
- **The man in red called young first (R8b c):** 7, then 3.
- **A kite's string (P2):** 5, then 1. This is the analysts' line (see below).
- **Feet off the ground (P4):** 6, then 0. v0.73's analyst counted five jumpers and a runner said to be in the air. This one set the jumpers apart, as v0.72's did, because each reader says in the same breath that the figure is jumping.

The kite's string: v0.72's and v0.73's analysts counted strings described as slack or looping on the grass. This one set four of them apart (28, 41, 49, 149), because each reader takes the slack string as a sign that the kite is stuck, which is the event; v0.71's analyst did the same. Counted the other way, it is 5 again, in the same five pictures as v0.73 (28, 41, 49, 146, 149). Called odd in so many words, it is 1 (146: "a little odd if the kite is pulling on it"), after 0 in v0.73 and 2 in v0.72.

## The third reading

v0.72's list asked for the rows that jumped in its test to be read again; v0.73 read them a second time and found that only the pointer held (a kite's string held only as the analysts counted it). This test reads them a third time.

| Row | v0.71 | v0.72 | v0.73 | v0.74 |
|---|---|---|---|---|
| The man in red: a moustache plainly or the mark doubted (R8b a and b, files; his own picture as the waver left out) | 12 | 12 | 6 (7 with it) | 17 |
| The pointer said to point at another thing (P8) | 1 of 5 | 4 of 5 | 4 of 5 | 2 of 5 |
| The pan's water called odd (N2) | 2 of 5 | 5 of 5 | 3 of 5 | 4 of 5 |
| The lines under the swing read as something else (L10) | 1 of 6 | 4 of 6 | 1 of 6 | 2 of 6 |
| A kite's string called odd, slack loops included (P2) | 0 of 8 | 6 of 8 | 5 of 8 | 5 of 8 |
| A kite's string called odd in so many words | 0 of 8 | 2 of 8 | 0 of 8 | 1 of 8 |
| The branch under a thing in a tree odd (R8d, old pictures) | 4 of 18 | 4 of 18 | 0 of 18 | 2 of 18 |
| The park's lamp post called odd (N3) | 2 of 37 | 1 of 37 | 1 of 37 | 1 of 37 |

**The pointer fell back.** It is 2 of 5 (135, 137), both among the four of v0.72 and v0.73, and again only in the unsure section. Beside the storm clouds, which the key accepts, the readers offer "something in the sky that is not drawn" (135), and "something off-picture" or a plain gesture (137). The item ("... is pointing up at the sky") has full marks in all five pictures. From v0.68 the count runs 2, 3, 2, 1, 4, 4 and 2. (v0.67's own analyst counted none, with three set apart; v0.68's analyst, counting v0.67's files again, found 2.)

**The man in red's mark moved by eleven files.** Named plainly in 12 files and doubted in 5 (no file in both), and hedged in two more that the analyst set apart (25, 130). His own picture as the waver (103) is counted under L7 only, as in v0.71 and v0.72; v0.73's analyst counted it here too, so v0.73's 7 is 6 counted the same way. The sum ran 12, 12, 6 and 17. He is called young first in 3 files (7 in v0.73).

**The rest stayed in their range.** The pan's water is the contradiction read and moves with the readers (2 to 5 of 5). The lines under the swing are 1 or 2 in three tests of four. The branch is 2 of 18 old pictures, and 2 of v0.72's 3 probes (68, 105). The lamp post is 1 of 37 again, in another picture (140: "slightly unusual, but not impossible"; 148 in v0.73). Two more readers called a lamp post very tall and explained it away (104, 129). The fisher is 1 of 5 (145); the reader of 45 places the fisher "slightly in front of the pond rim" and says "nothing looks impossible", and this analyst set that apart, as v0.72's did.

Some of the readers' words:

- The man in red who waves (103): "The woman's face has a small dark mark under her nose that could read as an open mouth or as a moustache."
- The pointer (P8; 137): "It could also be read as him pointing at something off-picture or simply gesturing"
- The pan (N2; 11): "It is unclear how a shallow pan held out at arm's length would hold enough water for such a long, steady stream."
- The swing (L10; 9): "The girl's motion lines could mean she is swinging, or just swinging her feet while sitting still."
- The man in red's mark (R8b; 65): "it could be a moustache, or a smudge of ice cream / chocolate on his face."
- The runner by the bench (L6; 14): "it could also be read as him leaping over the bench."

## The list for v0.75

A row's count in one final test is weak evidence. On the same pixels a row's count moves by up to seven pictures, and one sum by eleven files, as shown above. The list below leans on the drawing tests, where each picture is read three times in each arm.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The man in red who waves, called a woman (103) | In all 12 tests from v0.63: a woman 10 times, a person twice, the hair "tied back" or "in a ponytail" in 10 (this time only "brown hair"). In v0.61 and v0.62, readers saw the same figure in the same place as a man with a moustache. The mark under the nose is doubted in 6 of the 12 (v0.68 to v0.71, v0.73 and v0.74) | A possible cue, untested: a fence seam behind his neck. It was there when readers saw a man too. One picture, so the rule (a fall in more than one) cannot pass a test of it. Leave, unless Sam wants it tried (keep a fence seam from running behind a figure's head or neck, in the planner, and see what moves) |
| R2 | The runner close behind the bench, read as leaping (14) | "could also be read as him leaping over the bench" 1 of 7 (0 in v0.73; 1 in v0.68 to v0.72) | Tested for v0.69 and not taken. The remark lives in one picture, and the rule asks for a fall in more than one. Leave |
| R3 | The man in red's mark under the nose | Named plainly or doubted in 17 files (6 in v0.73 counted the same way, 7 with his picture as the waver; 12 in v0.71 and v0.72): plainly 12, doubted 5. Young first in 3 (7). `who_cmp.py`: 2 of 30 (4 of 30) | Drawn and tested in v0.48, v0.53, v0.54 and v0.64. Read by the sum and over several tests: on the same pixels it ran 12, 12, 6 and 17. Leave, unless a new idea comes up |
| R4 | The hose's bulge under the dog | Called unclear or given another idea in 5 of 5 (5 of 5; 3 in v0.72), each as one of two readings. The water stopped with a hedge in all 5, plainly in none | Full marks. The bulge is the cue of the block: without it the block is lost (v0.56). Leave |
| R5 | The swing | Its child said to float or a shadow missing 0 of 6 (0 of 6). The lines under the seat read as something else 2 of 6 (1 of 6). The child said to hang straight down though the lines show it moving 1 of 6 (118, the set's swing; 0 in v0.72 and v0.73) | Full marks on "on the swing", with no doubt, in six tests running. Leave |
| R6 | The branch under a thing in a tree, read as a stick, a shelf or added on | 2 of 18 old pictures (0 of 18; 4 in v0.71 and v0.72); 2 of 3 of v0.72's probes (68, 105; 52 and 105 in v0.73) | Tested in v0.68 (leaves over the thing) and v0.70 (a fork) and not taken. Leave, unless a new idea comes up |
| R7 | A figure at the pond's rim | 4 of 37 old park pictures (5 of 37), and one probe (139) | Tested for v0.69 and not taken. Leave |
| R8 | A park's lamp post called very tall or out on the open grass | 1 of 37 (1 of 37 in v0.72 and v0.73): 140 now; 104 and 129 called very tall and explained away | Watched since v0.70. It moves with the readers and stays small. Leave |
| R9 | The pan's water called odd | 4 of 5 (3 of 5; 5 in v0.72) | That is the contradiction read: a pan is not a watering can. Leave |
| R10 | The pointer said to point at another thing | 2 of 5 (4 of 5 in v0.72 and v0.73), each only in the unsure section | Full marks in every test. Back inside the 1 to 3 of v0.68 to v0.71, so the drawing test that v0.73's list held in reserve is not needed. Leave |
| R11 | The man at the square-wheeled barrow said to pull it | Pulled as the main reading 1 of 5 (61: "That reads as him pulling or dragging the barrow backwards"; 0 in v0.72 and v0.73) | Tested in v0.66 (the pusher's lean, kept) and v0.67 (a pushing pose, not taken). Leave, unless a new idea comes up |
| R12 | The wind moves nothing but the hat | 1 of 5 (1 of 5) | Tested in v0.63 and not taken. Leave, unless a new idea comes up |
| R13 | A fisher said to stand well back from the pond | 1 of 5 (145; 3 of 5 in v0.73, 0 in v0.72) | Mostly the analysts' line: a fisher placed back from the water is often explained away in the same breath (45). Leave |
| R14 | A child on a slide said to sit just above the chute | 0 of 5 (2 of 5); one reader unsure (109) | Tested in v0.68 (the slide's seat on the chute) and not taken. Leave, unless a new idea comes up |
| R15 | Still open, tested earlier and not taken: the branch's fork (v0.70); the runner's last try and the pond's end (v0.69); the duck's level body, the kite's string (v0.68); the barrow's pushing pose, the opening in the leaves (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the paint tin (v0.64); the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up |
| R16 | An action and its reverse: planting or pulling up (2 of 5; 3 in v0.73), hanging washing up or taking it down (0 of 5) | | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |

Smaller oddities, one to four pictures each, all at things drawn as before:
- **Pictures with a goat:** a goat tied up in a park (8, 106, 145); the goat's rope across its front legs (8).
- **Figures overlapping things:** the girl on the sandpit's rim (1); the swing frame's back legs over the girl (9); a woman pressed against the fence (23); the child and the duck over the pond's edge (67).
- **Poses:** a woman's shoes pointing the other way from her body (39); a woman's two arms on one side of her body (14); a man watering who looks at the viewer rather than at the flowers (6).
- **The painter:** the birdhouse pole in front of the boards being painted, and a second roller in the tray (5).
- **Birds:** the red bird facing the cat that stalks it (16, 17); a bird large beside the bench (116); the small red bird at the boy's feet "drawn quite roughly", read as a small red chicken or a toy (126). v0.73's list also had 126's bird, its pose hard to make out. One picture, two tests running.
- **Hoses:** the hose's route from the tap through the reel (123).
- **Scene choices:** a hole dug in a park lawn (28); fishing in a small park pond (139, 145); a dog begging beside its full bowl (48); a boy feeding a bird while the duck is left out (126); two women who look alike (95); washing blowing while the swing hangs still (131).
- **Water:** the pan's stream through a flower (20); a drop from the laundry basket (100).
- **Faces:** a dark mark at a girl's mouth (104).

**For the way the test is run.** Three readings of the same pictures now give the size of chance: on the same pixels, a row moves by up to seven pictures between two tests, and the man in red's sum by eleven files. A fourth reading would measure the same thing again. No row on this list asks for one. Anything that moves the next test has to be drawn or placed: the man in red who waves (R1), if Sam wants it tried, or a new idea.

## Notes on the keys and the scoring

- **K1. One picture at a time.** All nineteen readers opened a picture, wrote its file and only then opened the next. One reader (9) changed a file once: right after writing picture 16's file, and before it opened the next picture, it reworded one inventory line on which way a bird faces. Each reader opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v074/screen_readers_check.py`, `screen_desc_check.py`). Descriptions run 349 to 917 words, 559 on average.
- **K2. The clouds were counted before the scores were read.** 133 of the 133 pictures with the item name a cloud.
- **K3. Each scorer ran one or two short commands over its own files** to count its items and read its files back. Two of them ran a command from the session's scratch folder, and one wrote a small check script there. None opened a picture, the key map or another scorer's file (`tpdb_work/v074/screen_scorers_check.py`, given each scorer as letter=id; each command read by hand).
- **K4. All readers, scorers and the analyst were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record. The session ran on it too (its own record; `tpdb_work/v074/analyst_check.log`, which also lists the analyst's calls).
- **K5. The same keys and numbers.** No picture changed its blind number, and the six scorers' keys hold the same values as v0.73's. The ranges are 1 to 25, 26 to 50, 51 to 75, 76 to 100, 101 to 125 and 126 to 149.
- **K6. Another deal.** `make_readers.py 19 --spread --seed 74` gave 16 readers eight pictures and 3 readers seven; every picture was dealt once. No reader holds a v0.73 bundle, and 22 of the 511 pairs of pictures that one reader held in v0.73 are held by one reader again. `deal_check.py`: no event over half; the largest share is 2 of 5.
- **K7. Three analysts drew lines three ways.** v0.74's analyst set apart slack kite strings that the reader takes as a sign of the stuck kite (as v0.71's did; v0.72's and v0.73's counted them), jumpers said to be in the air (as v0.72's did; v0.73's counted them) and a fisher whose place is explained away (as v0.72's did; v0.73's counted it). Each is noted above.

## The set, the planner and the library

- **Like for like.** v0.73's set and probes were built again under placement revision 68 (`tools/cycle/carry_over.py`): 149 of 149 are the same to the pixel (21 and 128). Revision 68 places and draws as revision 67.
- **No new probes.** The 128 probes are v0.73's.
- **The cast.** Builder 0.68.0, v0.73's cast: `out074`, `lib074` and `gallery074` start as v0.73's files, checked file by file. The library keeps 435 variants, all valid, and the gallery 194.
- **The planner's numbers were left as they are.** The calibration is v0.73's to the byte: none of its 252 numbers moved.
- `verify_all` and `verify_probes` rebuild all 149 pictures exactly: 21 and 128.
