# v0.71: what the final blind test found (the work list for v0.72)

Seventeen readers described 131 pictures: the set's 21 and 110 probes (test pictures). Five scorers marked the descriptions. The readers' and the scorers' instructions are v0.70's, word for word but the folder and, for the readers, the pictures dealt. Nothing was mended after the test, and nothing was read again.

Nothing in the pictures changed: all 131 are v0.70's to the pixel. Every picture keeps v0.70's number. What changed is the deal: the seed that hands out the pictures was 68 in v0.68 to v0.70 and is 71 now, so no reader had the same bundle as before (`make_readers.py --spread --seed 71`). So this test reads the same pixels with other bundles, and every move from v0.70 is chance: the readers', the deal's, the scorers' or the counting's (each test had its own analyst).

## In short

- **Nothing was drawn.** Every row of v0.70's list said to leave it. Placement revision 65 places and draws as revision 64.
- **All 64 event types pass, all at 1.00.** All 19 pairs of animal event and angle pass.
- **1,352 of 1,352 things to find have full marks** (v0.70: 1,351; v0.69: 1,344; v0.68: 1,351), the first time on this set of 131 pictures. None was misread. The kite in 131, the half mark in v0.70, has the full mark, with its other reading in the unsure section. All 115 pictures with white clouds have them named again.
- **The set has 291 of 291**, as in v0.70.
- **Doubts fell a little.** Another idea in the main text 4 times (v0.70: 9), only in the unsure section 89 (88), a near word 8 (8). Odd spots 51 (55). A description has 557 words (561). With the "two" and the "unsure" halved, 46 of 64 types pass (44); with the near words halved as well, 43 (42).
- **The old complaints, counted again on the same pixels with another deal, moved about as much as before.** Of the 78 rows that v0.70's comparison used, 46 have the same count, 20 differ by one picture, 8 by two and 4 by three or more. With the same deal (v0.69 to v0.70, 125 of the pictures the same) it was 42, 19, 12 and 5. The four big moves are two figures, each split two ways: the man in red's mark named plainly or doubted, and the seesaw's girl stuck plainly or with a hedge.
- **The rows to watch:** the park's lamp post called odd in 2 of 37 (4 of 37 in v0.70); the swing's child said to float or its shadow missing 0 of 6 (0); the lines under the swing read as something else 1 of 6 (0).

## Headline (the 21 pictures of the set)

| | v0.68 (same set, the waving hand drawn again) | v0.69 (same set, the same pixels) | v0.70 (same set, the swing with no shadow) | v0.71 (same set, the same pixels, another deal) |
|---|---|---|---|---|
| Things | 1.00 | 0.990 | 1.00 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences (what is about to happen, and why) | 0.986 | 0.986 | 1.00 | 1.00 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 0.998 | 0.995 | 1.00 | 1.00 |
| Things to find | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 |

**The gate.** 64 of 64 event types pass, all at 1.00. Every type was read in at least three pictures. All 19 pairs of animal event and angle pass, each in at least two pictures (`vision/v071/gate_yaw.json`).

## No item under full marks

**The kite (131).** v0.70's half mark was the kite's inference in 131: the reader saw it "stuck in or just in front of the tree". This test's reader of 131 gave the kite stuck in the tree in the main text and the other reading only in the unsure section: full marks, flagged "unsure". The kite in picture 1 has the same flag.

**The clouds.** All 115 pictures with the item have a cloud named (`cloud_check.py`, before any score existed), and every reader named one in each of its pictures with the item.

**The swing.** The swing's own item has full marks in all six swing pictures, with no doubt flagged, as in v0.69 and v0.70.

## How many doubts

The scorers mark a full score even when the reader also offered something else. There are three kinds.

| | v0.70 (1,352 things) | v0.71 (the same 1,352, the same pixels) |
|---|---|---|
| Another idea in the main text ("two") | 9 | 4 |
| Another idea only in the unsure section ("unsure") | 88 (6.5%) | 89 (6.6%) |
| A near word ("near") | 8 | 8 |
| Odd spots logged | 55 | 51 |
| A figure called by a word outside its names, as the scorers logged it | 9 (5 of them "puppy" for a dog; people: 4) | 6 (all people) |
| Words in a description | 561 | 557 |

With the four "two" halved, all 64 types still pass. With the 89 "unsure" halved as well, 46 pass (v0.70: 44). The four "two" are in three events: two at the heavy man on the seesaw (63: the girl "stuck up high", with a bounce offered beside it), one at the bird and the sandwich (3: "pecking at or about to steal") and one at the ice cream (20: "licking or holding up"). The four grown figures that readers sometimes call young were called young first in 4 of 110 files (v0.70: 3 of 110; `tools/cycle/who_cmp.py`).

The scorers logged their odd spots unevenly: 12, 12, 10, 11 and 6 (v0.70: 13, 7, 11, 12 and 12). Their flags: 21 of 270 items, 22 of 304, 24 of 277, 16 of 261 and 18 of 240.

## What moved, on the same pixels

| | v0.70 | v0.71 |
|---|---|---|
| Full marks | 1,351 of 1,352 | 1,352 of 1,352 |
| "two" | 9 | 4 |
| "unsure" | 88 | 89 |
| "near" | 8 | 8 |
| Odd spots | 55 | 51 |

Items flagged by event went both ways, by up to six in one event: the water going up 0 then 6 of 9, the sitter with no seat 5 then 0 of 9, the fish in the tree 5 then 0 of 9, the square wheel 5 then 2 of 15, the ball in the tree 0 then 3 of 12, the bird and the sandwich 7 then 10 of 21. In v0.70, with the same bundles, the largest move was five. Readers and scorers were Claude Opus 5.5 in both tests, and every picture is the same to the pixel, so these moves are chance.

## The old complaints, counted by one brief

One analyst read every description of this test with v0.70's brief, word for word but the folder: the same rows, R1a to L10. The file is `tpdb_work/v071/oldc_v071.md` in the work folder. `oldc_quotes.py` looked up every quote in its own description file: 184 of 186 were found by the script, letter for letter. The other two, both under the seesaw nobody rides, were found by hand in picture 20's file (the script read the count "1/1" as a picture number).

**Three measures of chance.** Two analysts who counted v0.69's own descriptions with the same rows agree in 75 of 77 rows. Fresh readers with the same bundles (v0.69 against v0.70; 125 of the pictures the same) give 42 of 78 rows the same, 19 by one picture, 12 by two and 5 by three or more. Fresh readers with other bundles and all pictures the same (v0.70 against v0.71) give 46 of the same 78 rows the same, 20 by one, 8 by two and 4 by three or more (`oldc_cmp.py`; the 79th row, the box's words, which v0.70 left out because v0.69's two analysts filled it two ways, is 0 of 5 in both). Each test had its own analyst, so the counting's chance is in these figures too. So a new deal adds nothing that can be seen beside the readers' own chance, and a move of three or four pictures in a row is still within it.

Rows with a count in either test (the rows that only say what a reader saw as meant are left out):

| Row | v0.70 | v0.71 |
|---|---|---|
| The hose's bulge called unclear or given another idea (R2b) | 3 of 5 | 2 of 5 |
| The dog said to stop the water: plainly, or only with a hedge (R2c) | 0 and 5 | 0 and 5 |
| Washing: hanging up only, or taking down offered (R3a) | 3 and 2 | 3 and 2 |
| Planting only, or pulling up offered (R3b) | 3 and 2 | 2 and 3 |
| A walker's way unclear; a walker's foot odd (R4) | 2 and 1 of 131 | 3 and 0 |
| The goat's rope odd (R5a) | 1 of 4 | 1 of 4 |
| The pram on the grass or beside the path; its place odd (R7) | 2 and 2 of 6 | 1 and 1 |
| The sitter given another posture, only in the unsure section (R8a) | 2 of 3 | 0 of 3 |
| The man in red: a moustache plainly; the mark doubted; young first (R8b) | 10, 3, 5 | 4, 8 (9 with 105), 7 |
| The painter's tin in an odd place (R8c) | 1 of 9 | 0 of 9 |
| The branch under a thing in a tree odd (R8d) | 3 of 18 | 4 of 18 |
| The wind moves nothing but the hat (R8e) | 1 of 5 | 1 of 5 |
| The seesaw's girl stuck: plainly, or with a hedge (S) | 0 and 5 | 3 and 1 |
| A kite's string odd (P2) | 2 of 8 | 0 of 8 |
| A swing that hangs tilted, or straight though it moves (P3) | 0 of 6 (2 more called normal) | 1 of 6 |
| A watering can low, hidden or with a hose-like jet (P6) | 1 of 6 | 2 of 6 |
| The runner's feet at or over a bench (P7) | 1 of 7 | 1 of 7 |
| The pointer said to point at another thing (P8) | 2 of 5 | 1 of 5 |
| The barrow: pushed only; pulled as the main reading (N1a) | 4 and 1 | 5 and 0 |
| The pan's water called odd (N2) | 4 of 5 | 2 of 5 |
| The lamp post's place or size odd (N3) | 4 of 37 | 2 of 37 |
| The runner about to leap over a bench; running at a thing (N4) | 1 and 2 | 1 and 0 |
| The dog and its walker said to go different ways (N5) | 0 of 8 | 1 of 8 |
| Drips said to come from the laundry basket (N6) | 4 of 5 | 5 of 5 |
| Feet at or past the pond's rim (N7) | 6 of 37 | 4 of 37 |
| A runner at or leaving the picture's edge (M3b) | 1 of 7 | 0 of 7 |
| The kicker faces away from the ball (L4) | 1 of 7 | 1 of 7 |
| The runner in the air, or his shadow odd (L6) | 2 of 7 | 1 of 7 |
| A moustache on a waver, or a mark at the mouth (L7) | 1 of 7 | 1 of 7 |
| The swing's child floats, or a shadow said to be missing (L9) | 0 of 6 | 0 of 6 |
| The lines under the swing read as something else (L10) | 0 of 6 | 1 of 6 |

The four rows that moved by three or more are two figures, each split two ways. The man in red's mark was named, plainly or doubted, in 12 files in v0.70 (10 plainly and 3 doubted, with one file in both) and in 13 now (4 and 9), counting the wave picture 105 as v0.70's analyst did; v0.71's analyst left it out, as its reader calls the figure "a woman", so its own count is 4 and 8 in 12 files. Only the split changed. The seesaw's girl was called stuck, plainly or with a hedge, in 5 of 5 and then 4 of 5; v0.69 to v0.70 moved the split the other way (4 and 1, then 0 and 5). Read these rows by their sum.

Some of the readers' words:

- The lamp post (N3; 5): "The lamp post stands alone in the open grass rather than beside the path, which is a little unusual but not impossible."
- The swing (L10; 31): "The motion lines under the swing could mean she is swinging back and forth, or just that her feet are dangling/kicking."
- The swing (P3; 24): "the motion lines under the seat suggest movement, but the ropes hang straight down".
- The seesaw (S; 46): "the child is stuck up high and the seesaw is not moving".
- The man in red (R8b; 44): "The mark under the man's nose could be a small moustache or his mouth or tongue licking the ice cream."
- The man in red who waves (105): called "a woman", whose mark at the mouth "could look like a little moustache".
- The walker and his dog (N5; 80): "The older man's legs look like they are stepping toward the left while his face and the dog point right".

## The list for v0.72

A row's count in one final test is weak evidence: on the same pixels the counts move by up to six pictures (above). The list below leans on the drawing tests, where each picture is read three times in each arm.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The runner close behind the bench, read as leaping over it (112) | 1 of 7 in v0.68 to v0.71, on the same pixels | Tested for v0.69 and not taken. The remark lives in one picture, and the rule asks for a fall in more than one, so a test cannot pass it. Leave |
| R2 | The man in red's mark under the nose | Named plainly or doubted in 13 files (12 in v0.70), doubted in 9 (3), counting 105 as v0.70's analyst did (v0.71's analyst: 12 files, doubted in 8); young first in 7 (5); `who_cmp.py`: 3 of 30 (3 of 30) | In the wave picture (105) the reader calls him "a woman" whose mark "could look like a little moustache". Drawn and tested in v0.48, v0.53, v0.54 and v0.64. Leave, unless a new idea comes up |
| R3 | The hose's bulge under the dog | Called unclear or given another idea in 2 of 5 (3 of 5); the water stopped plainly in 0, with a hedge in 5 | Full marks. The bulge is the cue of the block (without it the block is lost, v0.56). Leave |
| R4 | The swing | Its shadow called odd 0 of 6 (0 of 6); the child said to float or a shadow missing 0 of 6 (0 of 6); the lines under the seat read as something else 1 of 6 (0 of 6; 2 in v0.69); the swing hanging straight though it moves 1 of 6 (0, with 2 called normal) | Full marks, with no doubt, in all six, in three tests running. The straight hang has no drawing: from the front the ropes cannot lean, and tested side and swung-out views were not taken (v0.67, v0.68). Leave |
| R5 | The branch under a thing in a tree, read as a ledge or pasted on | 4 of 18 pictures (3 of 18); under a ball or a fish 3 (2) | Tested in v0.68 (leaves over the thing) and v0.70 (a fork) and not taken. Leave, unless a new idea comes up |
| R6 | A figure at the pond's rim | 4 of 37 park pictures (6 of 37) | Tested for v0.69 and not taken. Leave |
| R7 | A park's lamp post called very tall or out on the open grass | 2 of 37 (4 of 37; 1 of 37 in v0.69; 0 in v0.68), on the same pixels; picture 5 in both of the last two tests; each reader softens it ("not impossible") | Watched, as v0.70's list asked. It moves with the readers and stays small. Leave |
| R8 | The pan's water called odd | 2 of 5 (4 of 5) | That is the contradiction read: a pan is not a watering can. The can at the holder's feet is drawn on purpose (v0.57 `CANBY`); one scorer logged it as an odd spot in both pan pictures it scored (8, 23). Leave |
| R9 | The kite's inference | Full marks in 131 and 1, with the other reading (just in front of the tree in 131, just behind it in 1) in the unsure section | The kite at the tree's edge can read as just in front of it. A string with no loop on the grass, running to the stuck kite, was tested in v0.68 and not taken. Leave; a note for the pilot's scoring |
| R10 | The man at the square-wheeled barrow said to pull it (58) | Pulled as the main reading 0 of 5 (1 of 5; 0 in v0.69) | Tested in v0.66 (the pusher's lean, kept) and v0.67 (a pushing pose, not taken). It comes and goes with the reader. Leave, unless a new idea comes up |
| R11 | The wind moves nothing but the hat | 1 of 5 (1 of 5) | Tested in v0.63 and not taken. Leave, unless a new idea comes up |
| R12 | Still open, tested earlier and not taken: the branch's fork (v0.70); the runner's last try and the pond's end (v0.69); the slide's seat on the chute, the duck's level body, the kite's string (v0.68); the barrow's pushing pose, the opening in the leaves (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the paint tin (v0.64); the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up |
| R13 | An action and its reverse: planting or pulling up (3 of 5), hanging washing up or taking it down (2 of 5) | | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |

Smaller oddities, one or two pictures each, all at things drawn as in v0.70: a goat tied up in a park called unusual (25, 127), its rope across its leg (127); a walker whose way is unclear (80, 94, 104); sizes that disagree with depth (the girl nearer but smaller, 106; the man behind as big as the child in front, 101; a small barrow, 85); a branch that sticks out oddly or looks pasted on (29, 36, 37) or looks like a plank (99); a person in front of or behind the washing line (47); a swing frame's legs that overlap oddly (86); a bright pink fence (35, 62); a seed trail that curves a long way to the birds (80) and a throw that does not line up with the bread (98); a seesaw fully down though both children look the same size (126); the runner's feet just over the bench's back (112).

**For the way the test is run.** The deal's seed is now an option, `make_readers.py --spread --seed N`; the default, 68, rebuilds v0.68 to v0.70's deals. To compare drawings, keep the seed; a new seed on the same pixels, as here, measures chance.

## Notes on the keys and the scoring

- **K1. One picture at a time.** All seventeen readers opened a picture, wrote its file and only then opened the next; none changed a file after it was written. Each opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v071/screen_readers_check.py`, `screen_desc_check.py`).
- **K2. The clouds were counted before the scores were read.** 115 of the 115 pictures with the item name a cloud.
- **K3. Each scorer ran one or two short commands over its own files,** to count its items and read its files back. Two ran them from the session's scratch folder; two typed their own key's item counts in by hand; one read its own key in its check. None opened a picture, the key map, or another scorer's file (`tpdb_work/v071/screen_scorers_check.py`, given each scorer as letter=id).
- **K4. All readers, scorers and the analyst were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record. The session ran on it too.
- **K5. The same numbers.** No probe is new, so every picture keeps v0.70's blind number, and `key_map.json`, `keys.json` and the five scorers' keys are v0.70's.
- **K6. Another deal.** `make_readers.py 17 --spread --seed 71`: 0 of 17 readers had the bundle of v0.70's reader with the same number; the bundles have the same sizes; 17 of the 441 pairs of pictures that one reader held in v0.70 are held by one reader again. Every picture was dealt once. `deal_check.py`: no event over half; the largest share is 2 of 4.
- **K7. Names outside the list.** Six, all people: "boy" for a man three times (8, 22, 70), "young man or teenager" (21), "girl (or young woman)" (43) and "woman" for the man in red who waves (105). No scorer logged "puppy" for a dog this time; the reader of 114 still calls the dog a "white puppy", but the dog's item has no list of names, so it was not logged.
- **K8. The bird on the box (121).** One scorer noted that the reader saw a dark bird on the floating box, while the key lists only the bird at the sandwich. That bird is drawn: v0.70's reader of the same picture named it too.

## The set, the planner and the library

- **Like for like.** v0.70's set and probes were built again under placement revision 65 (`tools/cycle/carry_over.py`): 131 of 131 are the same to the pixel. Revision 65 places and draws as revision 64.
- **The cast.** Builder 0.68.0, v0.70's cast: `out071`, `lib071` and `gallery071` are v0.70's files, checked file by file. The library has 427 variants, all valid, and the gallery 194.
- **The planner's numbers were left as they are.** The calibration is v0.70's to the byte: none of its 252 numbers moved. The same six priors as in v0.66 to v0.70 would move a little.
- `verify_all` and `verify_probes` rebuild all 131 pictures exactly: 21 and 110.
