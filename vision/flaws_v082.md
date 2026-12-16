# v0.82: what the final blind test found (the work list for v0.83)

Sixteen readers described 128 pictures: the set's 21 and 107 probes (test pictures). The set's 21 are v0.81's, to the pixel. The 107 probes are new: built for this test on new seeds, under names that no earlier set picture or probe had, so no reader of any test had seen them. Five scorers marked the descriptions. The readers' and the scorers' instructions are v0.81's, word for word but the folder, the count and the pictures dealt. Nothing was mended after the test, and nothing was read again.

Nothing was drawn. Every row of v0.81's list said to leave it. So v0.81's 122 probes were set aside and 107 were built afresh, with every event type in at least five pictures and every animal angle in at least two. The set stays, so its 21 pictures are read a thirteenth time on the same pixels (unchanged since v0.70) and the rest for the first time.

## In short

- **Full marks on every item: 1,376 of 1,376.** The 107 new probes have 1,085 of 1,085 (v0.81's new probes: 1,190 of 1,191), and the set all 291. All 64 event types pass at 1.00, and all 19 pairs of animal event and angle pass at 1.00.
- **The readers worked differently this time, so the side counts below cannot be set against earlier tests.** They are the same model by name, at the same setting, with the same instructions. But they spent 0.3 seconds thinking on a picture, where every test from v0.70 to v0.81 had 2.9 to 3.8. The app that runs them had moved to a new version. More on this in the next section.
- **They remarked on more.** The scorers logged 165 odd spots (v0.81: 59 over 143 pictures), and the readers' own remarks are 5.19 a picture (3.43). On the set's same pixels the odd spots went from 11 to 28.
- **Two drawings were read as meant more often.** The man in red's small moustache was named plainly in 18 of his 27 pictures and doubted in 6 (v0.81: 4 and 1 of 32). The dog on the hose was said plainly to stop the water in 5 of 5 (0 of 5; no test since v0.72 had more than 1).
- **Several were called odd more often than in any test since v0.72.** The two that rose most: the branch under a thing in a tree, 9 of 19 (v0.81: 3), and 6 of 12 on the set's same pixels (1); and the pointer's target said to be another thing, or not clear, 5 of 5 (1).
- **One remark is new: a bush that seems to float.** It has a round bottom and no shadow, and that is true of the drawing. It came in 14 pictures, but from two of the 16 readers only. No reader's file of any earlier test has it, by a search for the words.
- **The swing was said to hang "nearly straight down", though its lines show it moving, in 1 of its 5 pictures,** the set's own (85), as in v0.80 and v0.81. None of the 4 new swing pictures had it, so it is short of the yardstick for a drawing test (3 or more). No reader took the lines under it for anything else (v0.81: 3 of 5).

## The readers worked differently this time

The analyst's counts jumped in several rows. So before anything was put down to the pictures, the readers' own records were set beside those of the twelve tests before (`tpdb_work/v082/reader_table.py`, `reader_env.py`, `reader_sent_diff.py`).

| For each picture | v0.70 to v0.81 (twelve tests) | v0.82 |
|---|---|---|
| Thinking steps | 1.11 to 1.14 | 0.48 |
| Seconds spent thinking | 2.9 to 3.8 | 0.3 |
| Words written, thinking included (counted in tokens) | 1,524 to 1,625 | 1,296 |
| The app that runs the readers | 2.1.345 | 2.1.347 |

**The same in both:** the model's name (`claude-opus-5-5`), its effort setting (`xhigh`), the other request settings, the standing instructions, the prompts, and the pictures as they reached the reader (1600 by 1000). **Different:** the app's version, with a few lines of its tool texts reworded, none of the new words about pictures. The new version also put a short note before each reader's prompt. It says that Claude "was answered or interrupted in a way not shown here". It is the same for all 16 and says nothing about a picture, so the readers were blind.

**The scorers and the analyst changed too,** and they had no such note. The scorers took 3.0 thinking steps each and wrote 35,000 tokens (5.6 to 7.8 steps and 47,000 to 61,000 tokens in v0.70 to v0.81); the analyst took 10 steps and wrote 49,000 (23 to 38, and 81,000 to 93,000, in v0.79 to v0.81). So the note alone is not the cause. It may be the app's new version, the note it adds for the readers, or the model as it is served now. These records cannot say which.

**What moved with it.** The set's 21 pictures are the control: same pixels, same keys, so what moved there is not the drawings. Two counts made by one word rule over every test, with no analyst in them (`tpdb_work/v082/rows_alike.py`, `rows_alike2.py`):

| | v0.72 to v0.81 (ten tests) | v0.82 |
|---|---|---|
| The man in red given a moustache, on the set's same pixels | 0 to 5 of 8 | 7 of 8 |
| The same, all his pictures | 5 to 20 files (16 to 65%) | 24 of 27 (89%) |
| Anything said to have no shadow | 1 file of 1,412 | 23 of 128 |

**What follows from it.**
- The marks still compare: each item is scored against its own key, and all are full. A random sample of 34 marks, and all nine marked "near", were read by hand against the descriptions, and all rest on the readers' words (`tpdb_work/v082/sample_marks.log`).
- The side counts do not compare. No rise or fall below is put down to a drawing, a place or a picture.
- v0.82 is the first test of its kind, so it is the one to set v0.83 against, if v0.83's readers work the same way. That must be checked first (K8).

## Headline (the 21 pictures of the set)

| | v0.79 (another deal, with new probes again) | v0.80 (another deal, with new probes a third time) | v0.81 (another deal, with new probes a fourth time) | v0.82 (another deal, with new probes a fifth time) |
|---|---|---|---|---|
| Things | 1.00 | 1.00 | 1.00 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences (what is about to happen, and why) | 1.00 | 1.00 | 1.00 | 1.00 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 1.00 | 1.00 | 1.00 | 1.00 |
| Things to find | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 |

The set has 291 of 291 (v0.81: 291). Its odd spots are 28 (11).

**The gate.** 64 of 64 event types pass, all at 1.00. Every type was read in at least five pictures (56 types in exactly five; v0.81: 54). All 19 pairs of animal event and angle pass, each in at least two pictures and each at 1.00 (`vision/v082/gate_yaw.json`).

## No item under full marks

The nearest are the nine items the scorers marked "near": the hose that gives "only a drop" of water, in all five blocked-hose pictures (35, 49, 67, 73, 77; 67 is a set picture); a duck that swims to the bread but is not said to come to eat it (84, 120); and an ice cream held near the mouth but not plainly said to be eaten (36, 127).

The scorers flagged 115 of the 1,376 items (v0.81: 145 of 1,482): 0 "two", 106 "unsure" and 9 "near".

**The swing.** "On the swing" has full marks in all five swing pictures (the set's 85 and the new 8, 83, 103 and 105), with no flag. The scorers logged an odd spot at 103 (the ropes at odd angles) and at 105 (hard to tell how high the girl swings). What the readers said about its ropes and lines is under the old complaints below.

**The clouds.** The clouds were counted before the scores were read: all 112 pictures with the item name the clouds, and no reader has none.

## How many doubts

The scorers mark a full score even when the reader also offered something else. There are three kinds. The set is the same pixels in both tests; the probes are other pictures, so they are compared per 100 things. Both the readers and the scorers worked more briefly this time, so a fall or a rise here may be theirs.

| | v0.81 set (291 things) | v0.82 set (the same 291, the same pixels) | v0.81 probes (1,191 things) | v0.82 probes (1,085 new things) |
|---|---|---|---|---|
| Another idea in the main text ("two") | 1 | 0 | 6 (0.5 per 100) | 0 |
| Another idea only in the unsure section ("unsure") | 36 | 22 | 94 (7.9) | 84 (7.7) |
| A near word ("near") | 4 | 1 | 4 (0.3) | 8 (0.7) |
| Odd spots logged | 11 | 28 | 48 (0.39 a picture) | 137 (1.28 a picture) |
| Words in a description | 665 | 699 | 521 | 539 |

The scorers logged 4 figures by a word outside their names (v0.81: 6): "person" for the teenager (53, 59) and "boy or young man" for a man (73, 128). One is a set picture (53).

No one called the man in red a woman. By his red shirt, the man in red is in 27 pictures. His readers' first word was man in 25, "man or boy" in 1 (75) and "boy/young man" in 1 (128) (`tools/cycle/who_called.py person.ben "red (t-?shirt|top|shirt)"`, with 12 and 119 read by hand; v0.81: man in 25 of 32).

The four grown figures that readers sometimes call young were called a girl, a boy, a teen or a child first in 2 of 117 appearances (v0.81: 5 of 120; `tools/cycle/who_cmp.py`): the man in green (73, "boy or young man") and the man in red (128, "boy/young man"). The script took the first word of a line that starts "Person" as the word for the figure and showed 0; it now reads past it, and v0.81's count stays 5.

The scorers logged their odd spots: 33, 46, 28, 24 and 34 (165; v0.81 59 over 143 pictures). The scorers' "unsure" flags: 22 of 292 items, 27 of 276, 24 of 300, 15 of 237 and 18 of 271.

With the judgement calls halved, the gate still passes 64 of 64 with the "two" halved, 48 of 64 with the "two" and the "unsure" halved (v0.81: 43), and 47 of 64 with all three (42).

## What moved

**On the same pixels (the set's 21).** Full marks 291 of 291 (291). Items flagged 23 of 291 (41). By event the flags moved by up to five: the sitter on nothing 5, then 0 of 6; the bucket on a man's head 1, then 5 of 15; a dropped ice cream 4, then 0 of 20; the ball in a tree and the kite in a tree each 3, then 0 of 12; the cat stalking a bird 4, then 1 of 6; the bird that steals a sandwich 4, then 1 of 12; the lost balloon 5, then 2 of 15.

**On all pictures** (`tpdb_work/v082/flags_cmp.py all`; the probes are other pictures). Items flagged 115 of 1,376 (v0.81: 145 of 1,482). Seventeen event types moved by three or more (v0.81: nine).
- Up: the windy hat 4, then 8 of 15; the fish in a tree 4, then 8 of 15; the bucket on a man's head 1, then 5 of 15; rain coming 0, then 4 of 15; the dog that wants a walk 6, then 9 of 10; the heavy man's seesaw 4, then 7 of 15; playing catch 1, then 4 of 10.
- Down: the bird that steals a sandwich 11 of 21, then 2 of 24; the square wheel 7, then 1 of 15; the kite in a tree 5, then 0 of 15; the person about to trip 6, then 2 of 15; the sitter on nothing 6, then 2 of 15; the dog begging 5, then 1 of 15; a dropped ice cream 4, then 0 of 20; the hose blocked by a dog 13, then 9 of 20; the ball in a tree 3, then 0 of 15; the lost balloon 5, then 2 of 15.

Every flagged item has full marks.

## The old complaints, counted by one brief

One analyst read every description of this test with v0.81's brief, word for word but the folder, the count and the picture lists. It has the same rows, R1a to L10, each with the pictures of this test that hold its event (`tpdb_work/v082/mk_oldc82.py` built the lists from the pictures' own records, and first checked that v0.81's lists, built the same way, give v0.81's brief to the letter). Row E, the seesaw that nobody rides, has two pictures (44, 119). The analyst read all 128 files itself and no picture, ran no command and started no other agent (`tpdb_work/v082/analyst_check.log`). The file is `tpdb_work/v082/oldc_v082.md` in the work folder. `oldc_quotes.py` found all 221 of its quotes in the description files they name.

**By name.** The set's pictures have new numbers, so the tables are compared by picture name (`tpdb_work/v082/oldc_byname82.py`), the set apart from the probes.

**Measures of chance.** Each pair below is the same pixels, read by fresh readers with other bundles. The last row is also across the change in the readers:

| Tests compared (52 row parts on the set's 21 pictures) | Rows the same | By one picture | By two | By three or more |
|---|---|---|---|---|
| v0.77 against v0.78 | 37 | 13 | 2 | 0 |
| v0.78 against v0.79 | 47 | 5 | 0 | 0 |
| v0.79 against v0.80 | 36 | 13 | 1 | 2 |
| v0.80 against v0.81 | 41 | 7 | 2 | 2 |
| v0.81 against v0.82 | 38 | 8 | 3 | 3 |

Each test had its own analyst, so the counting's chance is in every row. The three that moved by three or more on the set: the man in red's moustache named plainly (1, then 5 of 21), the branch under a thing in a tree (1, then 6 of 12) and a kite's string called odd (5, then 2 of 5, which is the counting; K7). The three that moved by two: his mark doubted (0, then 2 of 21), a walker's way unclear (2, then 0 of 21) and the sitter given another posture (2, then 0 of 2).

Rows with a count in either test, on all pictures of each test (v0.81: 143 pictures, of which 122 new; v0.82: 128, of which 107 new; the rows that only say what a reader saw as meant are left out, but for two that jumped). The last column is the row's run from v0.72 to v0.81:

| Row | v0.81 | v0.82 | v0.72 to v0.81 |
|---|---|---|---|
| The pots' place or height called odd (R1b) | 1 of 37 | 0 of 31 | 0 or 1 |
| The hose's bulge called unclear or given another idea (R2b) | 4 of 5 | 2 of 5 (35, 49) | 3 to 5 |
| The dog said to stop the water: plainly, or only with a hedge (R2c) | 0 and 5 | 5 and 0 | plainly 0 or 1 |
| Washing: hanging up only, or taking down offered (R3a) | 1 and 4 | 0 and 5 (32, 35, 39, 73, 97) | 1 to 5, and 0 to 4 |
| Planting only, or pulling up offered (R3b) | 5 and 0 | 3 and 2 (46, 78) | pulling up 0 to 4 |
| A walker's way unclear (R4a) | 5 of 143 | 0 of 128 (five unclear goals listed apart) | 1 to 7 |
| A walker's leg odd (R4b) | 0 of 143 | 1 of 128 (123) | 0 or 1 |
| The goat's rope odd (R5a) | 0 of 6 | 1 of 5 (34) | 0 to 3 |
| The rod's end, reel or grip odd (R6a) | 1 of 5 | 0 of 5 | 0 or 1 |
| The rod very long or the fisher's place odd (R6b) | 0 of 5 | 2 of 5 (12, 124) | 0 to 3 |
| The pram on the grass or beside the path (R7a b) | 2 of 5 | 3 of 5 (75, 80, 114) | 0 to 2 |
| The pram's place called odd or unclear (R7b) | 0 of 5 | 2 of 5 (80, 114) | 0 to 2 |
| The sitter given another posture, only in the unsure section (R8a b) | 3 of 5 | 1 of 5 (62; three remarks that a seat may be missing from the drawing, under unsure) | 0 to 3 |
| The man in red: a moustache plainly; the mark doubted; a boy, teen or young man first (R8b) | 4, 1, 4 | 18, 6, 1 | a moustache or a doubt in 5 to 17 files |
| The paint tin's place odd (R8c) | 0 of 10 | 2 of 10 (62, 95) | 0 or 1 |
| The branch under a thing in a tree odd (R8d) | 3 of 19 | 9 of 19 (3, 24, 28, 55, 71, 74, 110, 121, 126) | 0 to 8 |
| The trees, or the clothes, said not to move in the wind (R8e) | 1 of 5 | 3 of 5 (50, 61, 105) | 0 to 2 |
| The box high in the air called a block (R8f) | 0 of 5 | 2 of 5 (51, 69; each as one of several words) | 0 |
| The seesaw's girl stuck: plainly, or with a hedge (S) | 3 and 2 | 3 and 2 | 2 to 5 of 5 together |
| The empty seesaw named; its seats named; its handles named (E a to c) | 1, 1 and 1 of 1 | 2, 2 and 2 of 2 (44, 119) | |
| The roller's head or frame odd (P1) | 1 of 10 | 1 of 10 (115) | 0 or 1 |
| A kite's string called odd (P2) | 6 of 10 | 2 of 10 (24, 28); 6 of 10 counted as v0.81's analyst did (K7) | 0 to 6, by analysts who counted it differently |
| The swing tilted, crooked, or hanging straight down though said to move (P3) | 2 of 5 | 2 of 5 (85 hanging "nearly straight down"; 103 its ropes at odd angles) | 0 to 3 |
| Feet above the ground or a figure said to float (P4) | 0 of 143 | 3 of 128 (29, 47, 84, the runners of L6) | 0 to 6 |
| The tap or its plate odd (P5) | 0 of 78 | 1 of 72 (43) | 0 |
| A watering can's water likened to a hose's jet (P6) | 1 of 10 | 3 of 10 (5, 29, 98) | 0 to 4 |
| The pointer said to point at another thing, or his target unclear (P8) | 1 of 5 | 5 of 5 (25, 33, 62, 65, 116; two weak, 33 and 116) | 1 to 4 |
| Pushing the barrow only, or pulling offered (N1a a and b) | 4 and 1 | 5 and 0 | 4 or 5, and 0 or 1 |
| The pan's water called odd (N2) | 3 of 5 | 3 of 5 (6, 27, 95) | 1 to 5 |
| Drips said to come from the laundry basket (N6) | 5 of 5 | 5 of 5 | 3 to 5 |
| Feet at or past the pond's rim (N7) | 3 of 33 | 0 of 30 (three lines of figures at its edge put under unsure) | 2 to 6 |
| A rock called a thing to trip on (M2) | 2 of 18 | 1 of 15 (89) | 0 to 4 |
| A waver's hand given another reading (L1) | 1 of 5 | 0 of 5 | 0 or 1 |
| The slide's child above the chute, or the place odd (L2) | 0 of 5 | 1 of 5 (40) | 0 to 2 |
| A duck tipped, or its body odd (L3) | 1 of 10 | 0 of 10 | 0 to 2 |
| The runner in the air, or the shadow odd (L6) | 0 of 5 | 3 of 5 (29, 47, 84) | 0 to 2 |
| The waver's moustache named or the mark doubted (L7) | 0 of 5 | 1 of 5 (24, the older man) | 0 to 2 |
| The lines under the swing read as something else (L10) | 3 of 5 | 0 of 5 | 0 to 4 |

**Past their range since v0.72, all in the first test of the new way of working.** Up: the dog said plainly to stop the water (5; 0 or 1 before), the man in red's mark (24 files; 5 to 17), the branch (9; up to 8), the pointer (5; up to 4), washing with taking it down offered (5; up to 4), the pram on the grass (3; up to 2), the trees that do not move in the wind (3; up to 2), the runner's shadow (3; up to 2), the paint tin (2; up to 1), the box called a block (2; 0) and the tap (1; 0). Down: the hose's bulge (2; 3 to 5), the sitter given no other posture (1; 2 to 5), a walker's way (0; 1 to 7) and the pond's rim (0; 2 to 6), the last three partly by how this analyst sorted its lines (K7). One script counts this for every test since v0.77, each against all the tests before it from v0.72 (`tpdb_work/v082/row_ranges.py`): 9, 10, 8, 4 and 5 row parts were out of range in v0.77 to v0.81, and 18, of fifteen rows, are now. So many at once fits the change in the readers and the analyst better than as many chances in the pictures.

**The man in red's mark** is his small moustache, the mark that makes him a grown man. It is named plainly in 18 files ("a man with brown hair and a moustache, in a red T-shirt and blue trousers", 95) and doubted in 6 ("The small dark mark on the sweeping man's face could be a moustache or a slightly open mouth.", 54): 24 of the 27 pictures he is in. On the set's pixels it went from 1 to 7 of his 8 pictures. So most readers now read it as meant, and only one first calls him a boy or a young man (4 in v0.81).

**The dog on the hose.** All five readers say it plainly ("so the dog is blocking the water.", 73). v0.81's five said it with a hedge ("so the dog seems to be blocking the water", its 58). The event had full marks in both. The bulge was called unclear less often (2 of 5; 4).

**The branch.** R8d is 9 of 19. Four say that it looks stuck on or like a shelf ("so it looks a bit like a shelf stuck on the front of the tree.", 71; 3, 74, 110), three that the curved line beside it looks like a notch, a hole or a lump in the leaves (55, 121, 126), one that it has "no visible connection to the trunk" (24) and one that it looks "short and cut off" (28). They come from eight readers. Full marks on every item of these pictures. The curved line is drawn on purpose, as the leaves the branch comes out of; one more reader takes it so (118). Other drawings of the branch were tested in v0.68 and v0.70 and not taken.

**The bush that seems to float.** A remark outside the rows, 14 pictures: 9, 12, 57, 113, 115 and 119 ("The bush has a rounded bottom edge and no shadow, so it looks slightly as if it is hovering over the grass.", 119) and 37, 44, 45, 48, 49, 50, 51 and 93. Two readers made all of them, in 14 of the 16 pictures they had; the other fourteen readers made none. It is true of the drawing (looked at in 49 and 55): people, animals and the playground's big tree have a shadow, and the bush, the other trees, the bench, the swing, the slide, the pots and the house have none. One other reader said so of such things in seven pictures (20, 22 to 25, 27, 80), and another in one (26). The swing has had none since v0.70, when its shadow was tested and taken out.

**The swing.** P3 is 2 of 5: "the swing hangs nearly straight down, so the swinging is shown mostly by the small lines." (85, the set's swing, which had it before in v0.74, v0.80 and v0.81, on the same pixels) and "The swing ropes run up in front of the crossbar at slightly odd angles, closer together at the top than at the seat." (103, new). None of the new swing pictures is said to hang straight down (0 of 4). All four of their readers say that, seen from the front, it is hard to tell how far or how high the child swings (8, 83, 103, 105). Nobody reads the lines as anything but moving (L10, 0 of 5). The child's shadow (M1) and a child said to float (L9): 0 of 5 each.

**The seesaw.** On the heavy man's seesaw all five readers say he holds his handle (S a, 5 of 5). The girl is said to be stuck plainly in three (11, 101, 106) and with a hedge in two ("so she seems to be stuck up there.", 31; 26), as in v0.81. All new pictures; the set has no heavy man's seesaw.

**The pointer.** Five of five give him another target or call it unclear, two of them weakly: "her arm slants to the right, so it could also be read as pointing toward the tree or the house roof." (25). All five readers name the dark clouds first, two of them with "perhaps" (62) or "apparently" (65), and the items have full marks.

## The rows that jumped before, read again

v0.72's list asked for the rows that jumped in its test to be read again. v0.73 to v0.77 read them on the same pixels; v0.78 to v0.82 read the set's pixels again and new pictures for the rest, so their columns are not the same pictures as the others, nor as each other. v0.82's column is also by readers who worked differently.

| Row | v0.75 | v0.76 | v0.77 | v0.78 | v0.79 | v0.80 | v0.81 | v0.82 |
|---|---|---|---|---|---|---|---|---|
| The man in red: a moustache plainly or the mark doubted (R8b a and b, files; his picture as the waver left out) | 13 | 10 | 14 | 8 | 7 | 12 | 5 | 24 |
| The pointer said to point at another thing (P8) | 2 of 5 | 3 of 5 | 2 of 5 | 1 of 5 | 4 of 5 | 1 of 5 | 1 of 5 | 5 of 5 |
| The pan's water called odd (N2) | 4 of 5 | 2 of 5 | 1 of 5 | 2 of 5 | 1 of 5 | 4 of 5 | 3 of 5 | 3 of 5 |
| The lines under the swing read as something else (L10) | 1 of 6 | 1 of 6 | 0 of 6 | 2 of 5 | 3 of 5 | 0 of 6 | 3 of 5 | 0 of 5 |
| The swing hanging straight down though said to move (P3) | 0 of 6 | 1 of 6 | 0 of 6 | 3 of 5 | 0 of 5 | 3 of 6 | 2 of 5 | 1 of 5 (2 with the crooked ropes) |
| A kite's string called odd, slack loops included (P2) | 5 of 8 | 5 of 8 | 5 of 8 | 6 of 10 | 5 of 10 | 2 of 10 | 6 of 10 | 6 of 10 (2 as this analyst counted) |
| The branch under a thing in a tree odd (R8d) | 0 of 18 | 1 of 18 | 4 of 18 | 1 of 19 | 2 of 19 | 8 of 19 | 3 of 19 | 9 of 19 |
| The park's lamp post called odd (N3) | 0 of 37 | 1 of 37 | 1 of 37 | 0 of 27 | 0 of 28 | 1 of 30 | 0 of 33 | 0 of 30 |

v0.72's to v0.74's columns are in `flaws_v081.md`.

Some of the readers' words:

- The branch (R8d; 110): "The branch looks like a short flat plank sticking out of the leaves, so it could also be read as a small shelf."
- The wind (R8e; 50): "The tree, hedge and bush do not bend in the wind, although the flowers and washing do."
- The runner (L6; 84): "The woman's shadow is a little below her feet, so she looks slightly off the ground, as if in mid-stride."
- The pan (N2; 27): "The stream looks like more water than a shallow pan could hold."
- The swing seen from the front (8): "The swing is seen from the front, so it is hard to tell how high the girl is swinging."

## The list for v0.83

A row's count in one final test is weak evidence, and this test's counts are the first of a new kind. So the list leans on one thing: whether a row holds when v0.83's readers work the same way. Two rows have a yardstick for a drawing test.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The readers themselves | 0.3 seconds of thinking a picture (2.9 to 3.8 before) | **First of all:** when v0.83's readers are back, run `reader_table.py`. If they work as v0.82's did, compare v0.83 with v0.82 only. If they work as v0.81's did, compare with v0.81 and set v0.82 apart |
| R2 | The branch under a thing in a tree | Called odd in 9 of 19 (3), 6 of 12 on the set's same pixels (1), by eight readers; full marks | Highest since v0.72. Tested in v0.68 and v0.70 and not taken. Count it again. **Yardstick: if it is 6 or more of 19 again, test a new drawing,** with the curved line beside it taken out or joined to the leaves |
| R3 | The bush with a round bottom and no shadow, said to float | 14 pictures, two readers | New. True of the drawing. **Yardstick: if three or more readers say it, test a bush with a flat bottom and a shadow** |
| R4 | The swing said to hang straight down, or nearly, though the lines show it moving | 1 of 5, the set's (85); 0 of the 4 new. On new swing pictures 3 of 4, 0 of 4, 2 of 5, 1 of 4 and 0 of 4 in five tests. The lines read as something else 0 of 5 | Short of the yardstick (3 or more of the new swing pictures). Leave |
| R5 | The man in red's mark, and the word for him | Moustache plainly 18, doubted 6, of 27; a boy or young man first in 1 | Read as meant. Leave |
| R6 | The hose's bulge under the dog | The water stopped plainly in 5 of 5 (0); the bulge unclear in 2 (4) | Read as meant. Leave |
| R7 | The pointer's target | Another thing, or unclear, 5 of 5 (1), two weakly | Full marks in every test. Leave; count it again |
| R8 | The runner's shadow a little below the feet | 3 of 5 (0), each read as mid-stride | Reads as running. Full marks. Leave; count it again |
| R9 | The trees that do not move in the wind, though the flowers do | 3 of 5 (1) | Full marks. Leave; count it again |
| R10 | The sitter on nothing | Another posture only under unsure in 1 of 5 (3); flagged in 2 of 15 items (6); full marks | The sitter's pose was tested in v0.64 and not taken. Leave |
| R11 | The slide's child just above the chute | 1 of 5 (0) | Leave |
| R12 | A watering can's water likened to a hose's jet | 3 of 10 (1), always where the water goes up | Full marks. Leave |
| R13 | The pan's water called odd | 3 of 5 (3) | Full marks. The pan's narrower sheet was tested in v0.66 and not taken. Leave |
| R14 | The girl on the heavy man's seesaw said to be stuck | Plainly 3, with a hedge 2 (3 and 2) | Full marks. Leave |
| R15 | The bird that steals a sandwich; the square wheel (both flagged often before) | 2 of 24 items (11 of 21); 1 of 15 (7) | Full marks. Leave |
| R16 | Still open, tested earlier and not taken: the branch's fork (v0.70); the runner's last try and the pond's end (v0.69); the duck's level body, the kite's string, the slide's seat (v0.68); the barrow's pushing pose, the opening in the leaves (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the paint tin (v0.64); the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up |
| R17 | An action and its reverse: planting or pulling up (pulling up offered in 2 of 5; 0 of 5 in v0.81), hanging washing up or taking it down (5 of 5; 4 of 5) | | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |

Smaller oddities, one to four pictures each, all at things drawn as before:
- **Pictures with a goat:** a goat tethered in a park (12, 45, 86).
- **Other animals:** a bird that faces the stalking cat and does not react (21, 64, 104); a bird large for what is near it (18, 77, 113, 127); one leg to be seen on a bird (77, 94, 113); a small bird hard to make out (2, 92, 120); a cat that could be a fox or a small dog (96).
- **Paths and hedges:** a path that ends with a flat edge at the hedge (10, 47, 99, 100); a hedge cut off straight along the fence's rail (55, 58).
- **Water:** a spout's end hidden by a flower (16, 19, 29, 56); a sprinkler that sprays to one side (48).
- **Poses and hands:** the boy on the slide with arms stretched out to nothing (11, 26); both the girl's legs on the near side of the seesaw's plank (31, 101); a can held from the top with a straight arm (86, 91); a picnicker who looks pasted on his blanket (72).
- **Figures and things that overlap:** a flower or seedling in the hand over the flowers behind it (46, 66, 78, 128); a bench over the paw prints (52) or the doorstep (67); a bird-house post before the pink boards (67).
- **Things that do not add up:** leaves to rake or sweep under a green tree (18, 78); more water than a pan could hold (6, 27, 95); a wave to nobody (74); a dustpan that stands by itself (60); a ladder's shadow under one leg only (41).
- **Scene choices:** a bright pink fence (46, 95, 102, 115); a market stall with no seller (92); a box on the ground with no purpose (117).
- **Drawing details:** a watermelon slice that stands flat side up and looks cut off (59, 72); a tap and plate large beside the door (43); a hose reel that could be a small pump (14, 43); a short piece of the path's outline by a man's back (80).

**For the way the test is run.** This is the fifth test running on pictures that no reader had seen. On v0.82's 107 new pictures all 1,085 things have full marks (v0.81's 122: 1,190 of 1,191), and each of the 59 event types they carry passes with the set at 1.00. All 64 event types have passed in every test since v0.72, and all at 1.00 in the last three, so the pass mark can no longer show a small gain or loss; the remarks can, but only between tests whose readers work alike. If v0.83 is run like this one, with the set kept and fresh probes again (seeds from 108001), it will show whether the new counts hold, and the two yardsticks will say whether the branch and the bush need a drawing test.

## Notes on the keys and the scoring

- **K1. One picture at a time, with three readers mending their newest file.** All sixteen readers opened a picture, wrote its file and only then opened the next. Three changed a file once written, each right after writing it and before it opened its next picture: reader 2 (104) and reader 7 (21) had first written that the bird on the fence faces away from the cat and then saw that its beak points to it, and reader 5 put one sentence right (126). Each reader opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v082/screen_readers_check.py`, `screen_desc_check.py`). Descriptions run 380 to 975 words, 566 on average.
- **K2. The clouds were counted before the scores were read.** All 112 pictures with the item name the clouds (a word count).
- **K3. The scorers kept to their own files.** Two ran one short command each, a check of their own scores (one from a small script it wrote in the session's scratch folder); three ran none. One (e) then mended a count in its own summary. None opened a picture, the key map or another scorer's file (`tpdb_work/v082/screen_scorers_check.py`, given each scorer as letter=id; each command read by hand).
- **K4. All readers, scorers and the analyst were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record. The session ran on it too.
- **K5. New keys for the new pictures.** The set's 21 keys are v0.81's, item for item, under new numbers (20 of the 21 changed number). The 107 new probes have their keys from their own records. The five scorers' ranges are 1 to 26, 27 to 52, 53 to 78, 79 to 103 and 104 to 128.
- **K6. Another deal.** `make_readers.py 16 --spread --seed 82` gave 16 readers eight pictures each; every picture was dealt once. No reader holds a v0.81 bundle, and none of the 497 pairs of pictures that one reader held in v0.81 is held by one reader again (only 12 of them are two set pictures; the rest hold a v0.81 probe, which is not in this test). `deal_check.py`: no event over half; the largest share is 2 of 5.
- **K7. The analyst's lines.** This analyst counted a kite's string only where the reader calls something about it odd, as v0.80's did, and listed three slack strings apart (4, 8, 45); v0.81's counted slack loops where described and a string that passes in front of the fence, and counted that way the row is 6 of 10 (4, 8, 24, 28, 45, 70), five of them kites stuck in a tree, and the set's part is 5 of 5, as in v0.81. It listed apart five remarks that a walker's goal is unclear while the way is said (8, 36, 68, 81, 93), and put under unsure three figures at the edge of the pond whose feet are not named (41, 80, 84), where v0.81's counted such lines. For the sitter on nothing it put a seat that may be missing from the drawing under unsure (7, 76, 83), as another idea but not another posture.
- **K8. How the readers ran is now part of the check.** `reader_table.py` prints one row a test from the readers' own records: the app's version, the effort setting, the thinking steps, thinking time and output a picture, and the same for the scorers (`reader_table.log`). `reader_env.py` adds the picture sizes as delivered, and `reader_sent_diff.py` sets side by side what a reader of two tests was sent before its first answer. Run them before any count is compared with an earlier test.

## The set, the planner and the library

- **Like for like.** v0.81's set was built again under placement revision 76 (`tools/cycle/carry_over.py`): all 21 are the same to the pixel.
- **New probes.** v0.81's 122 probes were set aside. `tools/cycle/probes.py 5 102000` ran out of rounds with 23 event types short, one of them (the seesaw) at none; `tools/cycle/probe_angle.py` (first seed from `TPDB_SEED0`, 102400) added 8 for the animal angles; `probes.py 5 102100` filled the rest and left the windy hat in 4 pictures; a second `probe_angle.py` run (102500) found none short; `tools/cycle/more_probes.py` (102600) built the last windy hat in the park at its first try. 107 in all: 67 garden, 24 park and 16 playground. With the set, every event type is in at least five pictures and every animal angle in at least two. No new probe has the name of any picture of an earlier release (1,792 names; `tpdb_work/v082/names_check.py`). All 107 were looked at before the test, four to a sheet.
- **The cast.** Builder 0.68.0, v0.81's cast: `out082`, `lib082` and `gallery082` start as v0.81's files, checked file by file. The library keeps 443 variants, all valid, and the gallery 194.
- **The planner's numbers were left as they are.** The calibration is v0.81's to the byte (none of the 252 values that `calib_cmp.py` compares moved).
- `verify_all` and `verify_probes` rebuild all 128 pictures exactly: 21 and 107.
