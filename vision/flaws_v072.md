# v0.72: what the final blind test found (the work list for v0.73)

Nineteen readers described 149 pictures: the set's 21 and 128 probes (test pictures). 131 of the pictures are v0.71's; 18 probes are new. Six scorers marked the descriptions. The readers' and the scorers' instructions are v0.71's, word for word but the folder, the pictures dealt and, for the scorers, the range (and the sixth scorer's letter). Nothing was mended after the test, and nothing was read again.

Nothing was drawn. The 131 old pictures are v0.71's to the pixel. What changed is the number of pictures: 18 new probes put every event type in at least five pictures (before, 16 types were in three and 6 in four). With more pictures, every picture got a new blind number, and the deal's seed is 72 (`make_readers.py 19 --spread --seed 72`). So the old pictures were read with other bundles again, and every move on them is chance: the readers', the deal's, the scorers' or the counting's (each test had its own analyst). This file compares the two tests by picture name, not by number.

## In short

- **Nothing was drawn.** Every row of v0.71's list said to leave it. Placement revision 66 places and draws as revision 65. The new probes are made by `tools/cycle/probes.py 5 72000`, on seeds no old probe uses.
- **All 64 event types pass, all at 1.00,** each now in at least five pictures. All 19 pairs of animal event and angle pass.
- **1,536 of 1,536 things to find have full marks:** the old pictures' 1,352 (as in v0.71) and the new probes' 184. None was misread. All 133 pictures with white clouds have them named.
- **The set has 291 of 291**, as in v0.71.
- **Doubts on the old pictures stayed about where they were.** Another idea in the main text 5 times (v0.71: 4), only in the unsure section 92 (89), a near word 4 (8). Odd spots 50 (51). A description has 540 words (557). On all 149 pictures, with the "two" and the "unsure" halved, 47 of 64 types pass (v0.71: 46 of 64 on 131); with the near words halved as well, 47 (43).
- **The old complaints, counted by name on the same pixels with another deal, moved about as much as before.** Of the 78 rows that v0.71's comparison used, 49 have the same count, 17 differ by one picture, 6 by two and 6 by three or more (v0.70 to v0.71: 46, 20, 8 and 4). The 79th row, the box's words, is 0 of 5 in both.
- **One old picture looked at again.** The man in red who waves (picture 103) has been called a woman, or "a person", in all ten tests since v0.63, with his hair "tied back" or "in a ponytail" in nine of them; v0.61's and v0.62's readers called the same figure, in the same place, a man with a moustache. His drawing has short hair. In the picture, a dark seam between two fence boards runs from the back of his hair down behind his neck, where a ponytail would hang. It may be a cue, but it was there when readers saw a man too, and nothing was tried.
- **The rows to watch:** the park's lamp post called odd in 1 of 37 old park pictures (2 of 37 in v0.71); the swing's child said to float or its shadow missing 0 of 6 (0); the lines under the swing read as something else 4 of 6 (1 of 6).

## Headline (the 21 pictures of the set)

| | v0.69 (same set, the same pixels) | v0.70 (same set, the swing with no shadow) | v0.71 (same set, the same pixels, another deal) | v0.72 (same set, the same pixels, new numbers and another deal) |
|---|---|---|---|---|
| Things | 0.990 | 1.00 | 1.00 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences (what is about to happen, and why) | 0.986 | 1.00 | 1.00 | 1.00 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 0.995 | 1.00 | 1.00 | 1.00 |
| Things to find | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 |

**The gate.** 64 of 64 event types pass, all at 1.00. Every type was read in at least five pictures (47 types in exactly five). All 19 pairs of animal event and angle pass, each in at least two pictures (`vision/v072/gate_yaw.json`).

## No item under full marks

**The new probes.** All 184 items of the 18 new pictures have full marks. Their scorers flagged one "two" (53: "about to catch it (or miss it)") and 11 "unsure", and logged 8 odd spots, in five pictures: a boy's grip on the giant fork, its handle across his chest (71; the same remark at the old picture 75); a watering can that looks almost toy-sized for its spray (81); a ball on a short flat branch like a shelf (105; the branch row below); a hose loop that rises stiffly, a water arc that bends back and a barrow with one short back leg (123); and a goat tied up in a park, with fishing in a small park pond (145).

**The clouds.** All 133 pictures with the item have a cloud named (`cloud_check.py`, before any score existed), and every reader named one in each of its pictures with the item.

**The swing.** The swing's own item ("on the swing") has full marks in all six swing pictures, with no doubt flagged, as in v0.69 to v0.71. The item does not ask whether the swing moves (see the lines under the seat, below).

## How many doubts

The scorers mark a full score even when the reader also offered something else. There are three kinds.

| | v0.71 (1,352 things) | v0.72 (the same 1,352, the same pixels) | v0.72's new probes (184 things) |
|---|---|---|---|
| Another idea in the main text ("two") | 4 | 5 | 1 |
| Another idea only in the unsure section ("unsure") | 89 (6.6%) | 92 (6.8%) | 11 (6.0%) |
| A near word ("near") | 8 | 4 | 0 |
| Odd spots logged | 51 | 50 | 8 |
| Words in a description | 557 | 540 | 536 |

The scorers logged eleven figures by a word outside their names, all people: "boy" for a man five times (43, 71, 79, 91, 119), "girl" for a woman three times (3, 8, 111), "girl or young woman" (56), "older man" for a grandmother (1, a new probe) and "woman" for the man in red who waves (103). The four grown figures that readers sometimes call young were called young first in 8 of their 110 appearances in the old pictures (v0.71: 4 of 110; `tools/cycle/who_cmp.py`), and in 1 of 7 in the new ones. Eight has been seen before on these figures: 8 of 105 in v0.64 and 8 of 104 in v0.66.

The scorers logged their odd spots unevenly: 5, 11, 5, 9, 17 and 11. Their flags: 22 of 244 items, 19 of 245, 22 of 290, 13 of 255, 17 of 277 and 20 of 225. One scorer (d) counted no flag where the other reading offered is itself one of the item's accepted phrasings, as its namesake did in v0.70; it lists those items in its summary.

## What moved, on the same pixels

| | v0.71 | v0.72 (the same 131 pictures) |
|---|---|---|
| Full marks | 1,352 of 1,352 | 1,352 of 1,352 |
| "two" | 4 | 5 |
| "unsure" | 89 | 92 |
| "near" | 8 | 4 |
| Odd spots | 51 | 50 |

Items flagged by event went both ways, by up to six in one event: the dog on the hose 6 then 12 of 20, the cat after the bird 2 then 5 of 9, the fish in the tree 0 then 3 of 9, the jump 4 then 2 of 5, the washing 2 then 0 of 5, the bird and the sandwich 10 then 8 of 21 (`tpdb_work/v072/flags_cmp.py old`). Readers and scorers were Claude Opus 5.5 in both tests, and every one of these pictures is the same to the pixel, so these moves are chance.

## The old complaints, counted by one brief

One analyst read every description of this test with v0.71's brief, word for word but the folder, the count and each row's list of pictures: the same rows, R1a to L10. Each row's old pictures are v0.71's, by name. The file is `tpdb_work/v072/oldc_v072.md` in the work folder. `oldc_quotes.py` looked up every quote in its own description file: 191 of 193 were found by the script, letter for letter. The other two, both in a note under the kite's string, were found in pictures 98 and 149 (the script filed them under 28, the first number on the line).

**By name.** Every picture has a new number, so the two tables are compared by picture name (`tpdb_work/v072/oldc_byname72.py`): a row's count on the 131 old pictures, beside the same row in v0.71. The new probes are counted apart.

**Three measures of chance.** Two analysts who counted v0.69's own descriptions with the same rows agree in 75 of 77 rows. Fresh readers with other bundles and all pictures the same (v0.70 against v0.71) give 46 of 78 rows the same, 20 by one picture, 8 by two and 4 by three or more. Fresh readers with other bundles again (v0.71 against v0.72, by name) give 49 of the same 78 rows the same, 17 by one, 6 by two and 6 by three or more (the 79th, the box's words, is 0 of 5 in both). Each test had its own analyst, so the counting's chance is in these figures too.

Rows with a count in either test, on the 131 old pictures (the rows that only say what a reader saw as meant are left out):

| Row | v0.71 | v0.72 |
|---|---|---|
| The hose's bulge called unclear or given another idea (R2b) | 2 of 5 | 3 of 5 |
| The dog said to stop the water: plainly, or only with a hedge (R2c) | 0 and 5 | 0 and 5 |
| Washing: hanging up only, or taking down offered (R3a) | 3 and 2 | 5 and 0 |
| Planting only, or pulling up offered (R3b) | 2 and 3 | 3 and 2 |
| A walker's way unclear; a walker's foot odd (R4) | 3 and 0 of 131 | 5 and 0 |
| The goat's rope odd (R5a) | 1 of 4 | 1 of 4 |
| The pram on the grass or beside the path; its place odd (R7) | 1 and 1 of 6 | 2 and 1 |
| The sitter given another posture, only in the unsure section (R8a) | 0 of 3 | 1 of 3 |
| The man in red: a moustache plainly; the mark doubted; young first (R8b) | 4, 8, 7 | 11, 1, 8 |
| The painter's tin in an odd place (R8c) | 0 of 9 | 1 of 9 |
| The branch under a thing in a tree odd (R8d) | 4 of 18 | 4 of 18 |
| The wind moves nothing but the hat (R8e) | 1 of 5 | 1 of 5 |
| The seesaw's girl stuck: plainly, or with a hedge (S) | 3 and 1 | 5 and 0 |
| A kite's string called odd (P2) | 0 of 8 | 2 of 8 (6 as counted; see below) |
| A swing that hangs tilted, or straight though it moves (P3) | 1 of 6 | 0 of 6 |
| A watering can low, hidden or with a hose-like jet (P6) | 2 of 6 | 0 of 6 |
| The runner's feet at or over a bench (P7) | 1 of 7 | 1 of 7 |
| The pointer said to point at another thing (P8) | 1 of 5 | 4 of 5 |
| The barrow: pushed only; pulled as the main reading (N1a) | 5 and 0 | 5 and 0 |
| The pan's water called odd (N2) | 2 of 5 | 5 of 5 |
| The lamp post's place or size odd (N3) | 2 of 37 | 1 of 37 |
| The runner about to leap over a bench; running at a thing (N4) | 1 and 0 | 1 and 0 |
| The dog and its walker said to go different ways (N5) | 1 of 8 | 0 of 8 |
| Drips said to come from the laundry basket (N6) | 5 of 5 | 3 of 5 |
| Feet at or past the pond's rim (N7) | 4 of 37 | 4 of 37 |
| A runner at or leaving the picture's edge (M3b) | 0 of 7 | 1 of 7 |
| The kicker faces away from the ball (L4) | 1 of 7 | 0 of 7 |
| A kneeler's back leg called odd, or another posture given (L5) | 0 of 5 | 1 of 5 |
| The runner in the air, or his shadow odd (L6) | 1 of 7 | 1 of 7 |
| A moustache on a waver, or a mark at the mouth (L7) | 1 of 7 | 0 of 7 |
| The swing's child floats, or a shadow said to be missing (L9) | 0 of 6 | 0 of 6 |
| The lines under the swing read as something else (L10) | 1 of 6 | 4 of 6 |

The six rows that moved by three or more are these. The man in red's mark was named, plainly or doubted, in 12 files in both tests; only the split moved (4 and 8, then 11 and 1). The kite's string: this test's analyst counted six strings, four of them only described (slack or looping on the grass in 28, 49 and 149; passing the fence in 98); the row asks for a string called odd, and two readers did (41, 146). The pointer's target was given another reading in 4 of 5 (1 of 5; 2 of 5 in v0.70), each time in the unsure section. The pan's water was called odd in 5 of 5 (2 of 5; 4 of 5 in v0.70): that is the contradiction read. The lines under the swing were read as something else in 4 of 6 (1 of 6; 0 in v0.70), always beside the swinging reading. Read the man in red by the sum, and the others as chance until a second test agrees.

Some of the readers' words:

- The man in red who waves (103): "brown hair in a ponytail".
- The swing (L10; 9): "it is not fully clear whether she is swinging back and forth or just dangling/kicking her legs".
- The lamp post (N3; 39): "The lamp post stands alone in open grass rather than by the path, which is a little unusual but not impossible."
- The man in red (R8b; 2): "a man with short brown hair and a small moustache, in a red T-shirt and blue jeans".
- The pointer (P8; 51): "it could also be read as pointing toward the man (or the dog) further to the right".
- The pan (N2; 2): "The pan seems to pour a lot of water for a shallow frying pan, which looks a bit odd."
- The kite's string (P2; 41): "it is a little odd how far it trails".

## The man in red who waves

The picture (103, `T3_garden_s23044`) is the same to the pixel since v0.68, which drew its waving hand again. From v0.61 to v0.67 its record came back the same each time, but for a bush and a leaf heap that moved in v0.63, so his place, his hair and the fence have not changed since v0.61. Its reader's word for the waver, test by test: v0.61 a man, "brown hair, moustache"; v0.62 a man, "brown hair and moustache"; v0.63 a woman, "in a ponytail"; v0.64 a woman, "brown hair"; v0.65 a woman, "brown ponytail"; v0.66 a woman, "in a ponytail"; v0.67 a woman, "in a ponytail"; v0.68 a person, "pulled back"; v0.69 a woman, "tied back"; v0.70 a person, "tied back"; v0.71 a woman, "tied back"; v0.72 a woman, "in a ponytail". v0.63's to v0.66's lists logged him as a man called a woman, v0.67's noted it under the wave, and v0.68's to v0.71's under the mark under his nose.

The drawing (`person.ben__wave__smile__y045` in the library) has short hair and no tail. In the picture, the fence's boards are about 46 pixels wide, and one seam between two boards falls behind his neck (x 461 to 465). Its dark line meets the back of his hair and runs down to his shoulder, where a ponytail would hang. This was seen after the test, by looking at the picture; nothing was tried. The seam was behind him in v0.61 and v0.62 too, when the readers saw a man, so it is at most a cue that some readers take and others do not. The crops are kept in `tpdb_work/v072/waver_crops/`.

## The list for v0.73

A row's count in one final test is weak evidence: on the same pixels the counts move by up to six or seven pictures (above). The list below leans on the drawing tests, where each picture is read three times in each arm.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The man in red who waves, called a woman with his hair tied back (103) | In all 10 tests from v0.63: a woman 8 times, a person twice, the hair "tied back" or "in a ponytail" in 9; a man with a moustache in v0.61 and v0.62, the same figure in the same place | A possible cue, seen after the test and untested: a fence seam behind his neck. It was there when readers saw a man too. One picture, so the rule (a fall in more than one) cannot pass a test of it. Leave, unless Sam wants it tried in v0.73 (keep a fence seam from running behind a figure's head or neck, in the planner, and see what moves) |
| R2 | The runner close behind the bench, read as leaping over it (14) | 1 of 7 in v0.68 to v0.72, on the same pixels | Tested for v0.69 and not taken. The remark lives in one picture, and the rule asks for a fall in more than one, so a test cannot pass it. Leave |
| R3 | The man in red's mark under the nose | Named plainly or doubted in 12 files (12 in v0.71), doubted in 1 (8); young first in 8 (7); `who_cmp.py`: 4 of 30 (3 of 30) | Drawn and tested in v0.48, v0.53, v0.54 and v0.64. Leave, unless a new idea comes up |
| R4 | The hose's bulge under the dog | Called unclear or given another idea in 3 of 5 (2 of 5); the water stopped plainly in 0, with a hedge in 5 | Full marks. The bulge is the cue of the block (without it the block is lost, v0.56). Leave |
| R5 | The swing | Its child said to float or a shadow missing 0 of 6 (0 of 6); the lines under the seat read as something else 4 of 6 (1 of 6; 0 in v0.70; 2 in v0.69); the swing hanging straight though it moves 0 of 6 (1) | Full marks on "on the swing", with no doubt, in four tests running. The lines under the seat are the motion's cue; a straight hang has no drawing: from the front the ropes cannot lean, and tested side and swung-out views were not taken (v0.67, v0.68). Watch the lines; leave |
| R6 | The branch under a thing in a tree, read as a ledge or pasted on | 4 of 18 old pictures (4 of 18); 1 of 3 new (105) | Tested in v0.68 (leaves over the thing) and v0.70 (a fork) and not taken. Leave, unless a new idea comes up |
| R7 | A figure at the pond's rim | 4 of 37 park pictures (4 of 37) | Tested for v0.69 and not taken. Leave |
| R8 | A park's lamp post called very tall or out on the open grass | 1 of 37 (2 of 37; 4 in v0.70), with one more reader calling it "slightly unusual but plausible" (28) | Watched since v0.70. It moves with the readers and stays small. Leave |
| R9 | The pan's water called odd | 5 of 5 (2 of 5; 4 in v0.70) | That is the contradiction read: a pan is not a watering can. One scorer logged it as an odd spot in four pan pictures (2, 4, 11, 20). Leave |
| R10 | The pointer said to point at another thing | 4 of 5 (1 of 5; 2 in v0.70), each in the unsure section | Full marks. The pointer's target is a reading of its own; see whether it holds in the next test. Leave |
| R11 | The man at the square-wheeled barrow said to pull it | Pulled as the main reading 0 of 5 (0 of 5; 1 in v0.70) | Tested in v0.66 (the pusher's lean, kept) and v0.67 (a pushing pose, not taken). Leave, unless a new idea comes up |
| R12 | The wind moves nothing but the hat | 1 of 5 (1 of 5) | Tested in v0.63 and not taken. Leave, unless a new idea comes up |
| R13 | Still open, tested earlier and not taken: the branch's fork (v0.70); the runner's last try and the pond's end (v0.69); the slide's seat on the chute, the duck's level body, the kite's string (v0.68); the barrow's pushing pose, the opening in the leaves (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the paint tin (v0.64); the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up |
| R14 | An action and its reverse: planting or pulling up (2 of 5), hanging washing up or taking it down (0 of 5; 2 in v0.71) | | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |

Smaller oddities, one or two pictures each, all at things drawn as before: a goat tied up in a park called unusual (49, 106, and the new 145); a walker whose way is unclear (57, 79, 102, 111, 128); a grey rock in front whose use is unclear (27, 34); a fruit stall with nobody minding it (40) or one leg showing (128); a sprinkler in a park (47); a bright pink fence (32); a fisher standing back from the pond (45) or over its rim (95); a walker over the pond's front edge (79); a child just above a slide's chute (109, 122); a branch that looks pasted on (104, 115) or like a shelf (56, 105); a fork's handle across the sweeper's arm (71, 75); a kneeling man's back leg that looks long (113, 144); leaves on a path with no tree above (130); the runner's feet just over the bench's back (14).

**For the way the test is run.** `tools/cycle/probes.py NEED FIRST_SEED` takes the first seed as an option now (default 23000, as before), so that probes added to a carried folder get seeds of their own. Adding pictures renumbers every picture, so compare tests by name (`key_map.json`), as this file does.

## Notes on the keys and the scoring

- **K1. One picture at a time.** All nineteen readers opened a picture, wrote its file and only then opened the next. Two each changed one sentence of the file just written, before opening the next picture: a sun "smiling-style ... (no face)" made "a plain yellow sun" (110), and "a smiling-free yellow sun" made "a plain yellow sun (no face)" (142). Neither touches an item or a complaint. Each reader opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v072/screen_readers_check.py`, `screen_desc_check.py`).
- **K2. The clouds were counted before the scores were read.** 133 of the 133 pictures with the item name a cloud.
- **K3. Each scorer ran one or two short commands over its own files,** to count its items and read its files back. One ran them from the session's scratch folder; four typed their own key's item counts in by hand. None opened a picture, the key map, or another scorer's file (`tpdb_work/v072/screen_scorers_check.py`, given each scorer as letter=id).
- **K4. All readers, scorers and the analyst were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record. The session ran on it too.
- **K5. New numbers.** The 18 new probes change every picture's blind number. The 1,352 old items' keys are v0.71's to the letter; the 184 new ones are new. The six scorers' ranges are 1 to 25, 26 to 50, 51 to 75, 76 to 100, 101 to 125 and 126 to 149.
- **K6. Another deal.** `make_readers.py 19 --spread --seed 72`: 16 readers with eight pictures and 3 with seven; every picture dealt once. No reader holds a v0.71 bundle; 16 of the 441 pairs of pictures that one reader held in v0.71 are held by one reader again. `deal_check.py`: no event over half; the largest share is 2 of 5.
- **K7. The grandmother called an older man (1).** One reader of a new probe called the grandmother on the playground "an older man"; the scorer logged the word and gave the action full marks, as the rules say.

## The set, the planner and the library

- **Like for like.** v0.71's set and probes were built again under placement revision 66 (`tools/cycle/carry_over.py`): 131 of 131 are the same to the pixel. Revision 66 places and draws as revision 65.
- **New probes.** 18, from `tools/cycle/probes.py 5 72000`: 7 garden pictures with three events and 7 with one; 2 playground pictures and 1 park picture with three, and 1 park picture with one. Each new probe was looked at by hand before the test.
- **The cast.** Builder 0.68.0, v0.71's cast: `out072`, `lib072` and `gallery072` start as v0.71's files, checked file by file. After the new probes, the library keeps 435 variants (v0.71: 427), all valid, and the gallery 194.
- **The planner's numbers were left as they are.** The calibration is v0.71's to the byte: none of its 252 numbers moved.
- `verify_all` and `verify_probes` rebuild all 149 pictures exactly: 21 and 128.
