# v0.83: what the final blind test found (the work list for v0.84)

Seventeen readers described 134 pictures: the set's 21 and 113 probes (test pictures). The set's 21 are v0.82's, to the pixel. The 113 probes are new: built for this test on new seeds, under names that no earlier set picture or probe had, so no reader of any test had seen them. Five scorers marked the descriptions. The readers' and the scorers' instructions are v0.82's, word for word but the folder, the count and the pictures dealt. Nothing was mended after the test, and nothing was read again.

Nothing was drawn. v0.82's list asked first whether the readers work as v0.82's did, and gave two yardsticks for a drawing test, neither of which could be read before this test. So v0.82's 107 probes were set aside and 113 were built afresh, with every event type in at least five pictures and every animal angle in at least two. The set stays, so its 21 pictures are read a fourteenth time on the same pixels (unchanged since v0.70) and the rest for the first time.

## In short

- **Full marks on every item: 1,408 of 1,408.** The 113 new probes have 1,117 of 1,117 (v0.82's new probes: 1,085 of 1,085), and the set all 291. All 64 event types pass at 1.00, and all 19 pairs of animal event and angle pass at 1.00.
- **The readers worked as they did up to v0.81, not as v0.82's did.** They spent 2.8 seconds thinking on a picture (v0.70 to v0.81: 2.9 to 3.8; v0.82: 0.3), on the same app version as v0.82's. The scorers and the analyst worked at least as long as before, far from v0.82's. So, as v0.82's list asked, v0.83 is compared with v0.81, and v0.82 is set apart.
- **The remarks came back down.** The scorers logged 61 odd spots, 0.46 a picture (v0.81: 0.41; v0.82: 1.29). Every row that jumped in v0.82 is back in the run of v0.72 to v0.81, counted by one word rule over every test (by the analysts' counts, all but two, which are now under their run): anything said to have no shadow 0 files (v0.82: 23), the man in red given a moustache 5 of 25 (24 of 27).
- **The set's rows agree closely with v0.81's:** 45 of 52 row parts the same, 7 by one picture, none by more. Only v0.78 and v0.79 agreed more closely (47 the same, 5 by one).
- **Neither yardstick is met, so nothing is drawn for v0.84.** The branch under a thing in a tree is called odd in 3 of 19 (6 would start a test; v0.81: 3). No reader says a bush floats (3 would; v0.82: two readers, 14 pictures).
- **Three row parts are past their range, v0.82 set apart.** Two are lower: the man in red's moustache named plainly (3 files; 4 to 12 from v0.72 to v0.81) and feet said to be at a pond's rim (0 of 34; 2 to 6). One is higher: a man's wave given a purpose beside it, signalling about a flying hat or calling for help with a stuck kite, 2 of 5 (0 or 1 in every test from v0.72 to v0.81). Both call it a wave, and neither calls the hand odd.

## The readers worked as before v0.82

v0.82's readers spent far less time thinking than any before them. The first thing v0.82's list asked was to set v0.83's readers beside both (`tpdb_work/v082/reader_table.py`, `reader_env.py`, and `reader_sent_diff.py` as ported to v0.83).

| For each picture | v0.70 to v0.81 (twelve tests) | v0.82 | v0.83 |
|---|---|---|---|
| Thinking steps | 1.11 to 1.14 | 0.48 | 1.09 |
| Seconds spent thinking | 2.9 to 3.8 | 0.3 | 2.8 |
| Words written, thinking included (counted in tokens) | 1,524 to 1,625 | 1,296 | 1,488 |
| The app that runs the readers | 2.1.345 | 2.1.347 | 2.1.347 |

v0.83's readers are a little under the lowest of v0.70 to v0.81, and far from v0.82's. **The scorers** took 7.0 thinking steps each and wrote 62,039 tokens (v0.79 to v0.81: 6.8 to 7.0 and 55,943 to 60,996; v0.82: 3.0 and 34,760). **The analyst** wrote 87,100 tokens over 503 seconds of thinking (v0.79 to v0.81: 80,635 to 92,880 over 489 to 541; v0.82: 48,631 over 214), in 49 steps (23 to 38; 10).

**What it shows, and what it does not.** v0.83 ran on v0.82's app version. The short note that the app put before each prompt in v0.82 ("At this point Claude was answered or interrupted ...") was there again: v0.82's readers had it (16 of 16) and so did v0.83's (17 of 17); v0.79's to v0.81's had none. v0.83's readers also had a second note that v0.82's did not: a copy of Sam's request to start v0.83, which names no drawing. Apart from that note and the dated lines of the context note (the memory index, the git status, the date), what a reader was sent is the same in v0.82 and v0.83: the standing instructions, the tool texts and the prompt (`reader_sent_diff.log`). The pictures reached every reader at 1600 by 1000. So the app's version and the first note did not by themselves make the readers work as v0.82's did. These records cannot say why v0.82's readers worked differently.

**What follows from it.**
- The marks compare as before: each item is scored against its own key, and all are full. A random sample of 34 marks (seed 83), all nine marked "near" and all five marked "two" were read by hand against the descriptions, and all rest on the readers' words (`tpdb_work/v083/sample_marks.log`).
- The side counts compare with v0.81 and the tests before it. v0.82's are given beside them, set apart.

## Headline (the 21 pictures of the set)

| | v0.80 (another deal, with new probes a third time) | v0.81 (another deal, with new probes a fourth time) | v0.82 (new probes a fifth time; readers who worked differently) | v0.83 (another deal, with new probes a sixth time) |
|---|---|---|---|---|
| Things | 1.00 | 1.00 | 1.00 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences (what is about to happen, and why) | 1.00 | 1.00 | 1.00 | 1.00 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 1.00 | 1.00 | 1.00 | 1.00 |
| Things to find | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 |

The set has 291 of 291 (v0.81: 291). Its odd spots are 9 (v0.81: 11; v0.82: 28).

**The gate.** 64 of 64 event types pass, all at 1.00. Every type was read in at least five pictures (56 types in exactly five; v0.81: 54). All 19 pairs of animal event and angle pass, each in at least two pictures and each at 1.00 (`vision/v083/gate_yaw.json`).

## No item under full marks

The nearest are the nine items the scorers marked "near": the hose that gives "only a small drop" or "just a small drip" of water (35, 125) or whose water is only implied to be stopped, by the dog that blocks it (6, a set picture); the heavy man's seesaw, where he is said to be "much heavier" but the girl is not said to be stuck (15, 124), and the girl up high who is said to look worried but not to be stuck or calling (124); a woman read as dragging her wheelbarrow "rather than pushing it" (65); a duck that swims fast to the bread but is not said to come to eat it (84); and rain said only as "no rain is falling yet" (92).

The scorers flagged 107 of the 1,408 items (v0.81: 145 of 1,482): 5 "two", 93 "unsure" and 9 "near". The five "two": an ice cream held up "looking at it or about to lick it" (9); a boy "reaching/waving" up toward his balloon (23); a girl "about to catch (or miss)" the ball (60); a woman "eating (or about to eat)" (90); and a girl on the seesaw "worried or surprised, as if she is stuck up high" (96).

**The swing.** "On the swing" has full marks in all five swing pictures (the set's 99 and the new 39, 41, 56 and 121), with no flag. The scorers logged an odd spot at 39 (the ropes hang straight in a strong wind). What the readers said about its ropes and lines is under the old complaints below.

**The clouds.** The clouds were counted before the scores were read: all 118 pictures with the item name the clouds, and no reader has none.

## How many doubts

The scorers mark a full score even when the reader also offered something else. There are three kinds. The set is the same pixels in both tests; the probes are other pictures, so they are compared per 100 things.

| | v0.81 set (291 things) | v0.83 set (the same 291, the same pixels) | v0.81 probes (1,191 things) | v0.83 probes (1,117 new things) |
|---|---|---|---|---|
| Another idea in the main text ("two") | 1 | 2 | 6 (0.5 per 100) | 3 (0.3) |
| Another idea only in the unsure section ("unsure") | 36 | 33 | 94 (7.9) | 60 (5.4) |
| A near word ("near") | 4 | 3 | 4 (0.3) | 6 (0.5) |
| Odd spots logged | 11 | 9 | 48 (0.39 a picture) | 52 (0.46 a picture) |
| Words in a description | 665 | 646 | 521 | 497 |

v0.82's set had 0, 22, 1 and 28 of these, and its probes 0, 84 (7.7), 8 (0.7) and 137 (1.28 a picture).

The scorers logged 10 figures by a word outside their names (v0.81: 6): "boy" or "boy or young man" for the man in red (6, 13, 63, 72, 105, 128), "girl" for a woman (73, 92), "young man or boy" for the teenager (117) and "small white animal, probably a puppy" for a dog (109). Three are set pictures (6, 92, 117).

No one called the man in red a woman. By his red shirt, the man in red is in 25 pictures. His readers' first word was man in 17, "Man / older boy" in 1 (67), boy in 4 (6, 63, 105, 128), "Boy/young man" in 2 (13, 72) and "Young man / older boy" in 1 (64) (`tools/cycle/who_called.py person.ben "red (t-?shirt|top|shirt)"`; v0.81: man in 25 of 32, "Man/older boy" in 2).

The four grown figures that readers sometimes call young were called a girl, a boy, a teen or a child first in 8 of 114 appearances (v0.81: 5 of 120; v0.80: 9 of 130; v0.82: 2 of 117; `tools/cycle/who_cmp.py`, with v0.81 and v0.80 counted by the same rule): the man in red 6 of 25 (6, 13, 63, 72, 105, 128) and the woman in purple 2 of 16 (73, 92). Two are set pictures (6, 92).

The scorers logged their odd spots: 16, 14, 9, 15 and 7 (61; v0.81 59 over 143 pictures). The scorers' "unsure" flags: 29 of 325 items, 10 of 281, 11 of 266, 27 of 283 and 16 of 253.

With the judgement calls halved, the gate still passes 64 of 64 with the "two" halved, 51 of 64 with the "two" and the "unsure" halved (v0.81: 43), and 51 of 64 with all three (42). The thirteen that then fail (under 0.90) are at 0.70 to 0.88, with 3 to 10 of their items halved; the lowest is the jump, with 3 of its 5 items halved.

## What moved

**On the same pixels (the set's 21).** Full marks 291 of 291 (291). Items flagged 38 of 291 (41). By event the flags moved by three at most: the cat stalking a bird 4, then 1 of 6; the dog begging 0, then 2 of 3; the lost balloon 5, then 7 of 15.

**On all pictures** (`tpdb_work/v083/flags_cmp.py all`; the probes are other pictures). Items flagged 107 of 1,408 (v0.81: 145 of 1,482). Eleven event types moved by three or more (v0.81: nine; v0.82, against v0.81: seventeen).
- Up: the dog begging 5, then 8 of 15; the heavy man's seesaw 4, then 7 of 15.
- Down: water going up from a can 8, then 0 of 15; the square wheel 7, then 1 of 15; the floating box 6, then 1 of 15; the bird that steals a sandwich 11 of 21, then 6 of 24; hanging washing 4, then 1 of 5; the dog that wants a walk 6, then 3 of 10; ducks and bread 6, then 3 of 15; the kite in a tree 5, then 2 of 15; the hose blocked by a dog 13, then 10 of 20.

Every flagged item has full marks.

## The old complaints, counted by one brief

One analyst read every description of this test with v0.82's brief, word for word but the folder, the count and the picture lists. It has the same rows, R1a to L10, each with the pictures of this test that hold its event (`tpdb_work/v083/mk_oldc83.py` built the lists from the pictures' own records, and first checked that v0.82's lists, built the same way, give v0.82's brief to the letter). Row E, the seesaw that nobody rides, has no picture in this test. The analyst read all 134 files itself and no picture, ran one command (a line and character count of its own table, and its last two lines) and started no other agent (`tpdb_work/v083/analyst_check.log`). The file is `tpdb_work/v083/oldc_v083.md` in the work folder. `oldc_quotes.py` found 174 of its 175 quotes in the description files they name; the last is in the file of the picture it is listed with (67), not the first picture of its line (31), where the check looked.

**By name.** The set's pictures have new numbers, so the tables are compared by picture name (`tpdb_work/v083/oldc_byname83.py`, with v0.81 or v0.82 as the base), the set apart from the probes.

**Measures of chance.** Each pair below is the same pixels, read by fresh readers with other bundles. Each test had its own analyst, so the counting's chance is in every row:

| Tests compared (52 row parts on the set's 21 pictures) | Rows the same | By one picture | By two | By three or more |
|---|---|---|---|---|
| v0.77 against v0.78 | 37 | 13 | 2 | 0 |
| v0.78 against v0.79 | 47 | 5 | 0 | 0 |
| v0.79 against v0.80 | 36 | 13 | 1 | 2 |
| v0.80 against v0.81 | 41 | 7 | 2 | 2 |
| v0.81 against v0.82 (readers who worked differently) | 38 | 8 | 3 | 3 |
| v0.82 against v0.83 (the same) | 36 | 10 | 3 | 3 |
| v0.81 against v0.83 | 45 | 7 | 0 | 0 |

The seven that moved by one, v0.81 to v0.83: a walker's way unclear (2, then 3 of 21), the man in red called a boy or young man first (0, then 1), the branch (1, then 2 of 12), a kite's string (5, then 4 of 5), the swing (1, then 0 of 1), a waver's hand given another reading (0, then 1 of 2) and a duck's body (1, then 0 of 4).

Rows with a count in v0.81 or v0.83, on all pictures of each test (v0.81: 143 pictures, of which 122 new; v0.83: 134, of which 113 new). The rows that only say what a reader saw as meant are left out, but for a few. v0.82's column is set apart, and the run is v0.72's to v0.81's:

| Row | v0.81 | v0.83 | v0.82 (apart) | v0.72 to v0.81 |
|---|---|---|---|---|
| The pots' place or height called odd (R1b) | 1 of 37 | 1 of 34 (55) | 0 of 31 | 0 or 1 |
| The hose's bulge called unclear or given another idea (R2b) | 4 of 5 | 4 of 5 (6, 35, 105, 125) | 2 of 5 | 3 to 5 |
| The dog said to stop the water: plainly, or only with a hedge (R2c) | 0 and 5 | 1 (35) and 4 (6, 19, 105, 125) | 5 and 0 | plainly 0 or 1 |
| Washing: hanging up only, or taking down offered (R3a) | 1 and 4 | 4 and 1 (115) | 0 and 5 | 1 to 5, and 0 to 4 |
| Planting only, or pulling up offered (R3b) | 5 and 0 | 5 and 0 | 3 and 2 | pulling up 0 to 4 |
| A walker's way unclear (R4a) | 5 of 143 | 7 of 134 (9, 40, 43, 47, 82, 86, 92) | 0 of 128 | 1 to 7 |
| The rod's end, reel or grip odd (R6a) | 1 of 5 | 0 of 5 | 0 of 5 | 0 or 1 |
| The rod very long or the fisher's place odd (R6b) | 0 of 5 | 1 of 5 (74) | 2 of 5 | 0 to 3 |
| The pram on the grass or beside the path (R7a b) | 2 of 5 | 1 of 5 (107) | 3 of 5 | 0 to 2 |
| The pram's place called odd or unclear (R7b) | 0 of 5 | 1 of 5 (107) | 2 of 5 | 0 to 2 |
| The sitter given another posture, only in the unsure section (R8a b) | 3 of 5 | 3 of 5 (6, 84, 101) | 1 of 5 | 0 to 3 |
| The man in red: a moustache plainly; the mark doubted; a boy, teen or young man first (R8b) | 4, 1, 4 | 3, 2, 7 | 18, 6, 1 | 4 to 12; 0 to 6; 0 to 9 |
| The branch under a thing in a tree odd (R8d) | 3 of 19 | 3 of 19 (66, 89, 120) | 9 of 19 | 0 to 8 |
| The trees, or the clothes, said not to move in the wind (R8e) | 1 of 5 | 1 of 5 (39) | 3 of 5 | 0 to 2 |
| The seesaw's girl stuck: plainly, or with a hedge (S) | 3 and 2 | 1 (79) and 2 (52, 96) | 3 and 2 | 1 to 5, and 0 to 3 |
| The roller's head or frame odd (P1) | 1 of 10 | 0 of 10 | 1 of 10 | 0 or 1 |
| A kite's string called odd, slack loops included (P2) | 6 of 10 | 5 of 10 (7, 10, 81, 98, 132) | 2 of 10 (6 as v0.81's analyst counted) | 0 to 6, by analysts who counted it differently |
| The swing tilted, crooked, or hanging straight down though said to move (P3) | 2 of 5 | 1 of 5 (39) | 2 of 5 | 0 to 3 |
| A watering can's water likened to a hose's jet (P6) | 1 of 10 | 0 of 10 | 3 of 10 | 0 to 4 |
| The pointer said to point at another thing, or his target unclear (P8) | 1 of 5 | 1 of 5 (101) | 5 of 5 | 1 to 4 |
| Pushing the barrow only, or pulling or dragging as the main reading (N1a a and c) | 4 and 0 | 4 and 1 (65) | 5 and 0 | 4 or 5, and 0 or 1 |
| The pan's water called odd (N2) | 3 of 5 | 1 of 5 (121) | 3 of 5 | 1 to 5 |
| The park's lamp post called odd (N3) | 0 of 33 | 1 of 34 (133) | 0 of 30 | 0 or 1 |
| A dog and its walker said to go different ways (N5) | 0 of 7 | 1 of 6 (108) | 0 of 6 | 0 to 2 |
| Drips said to come from the laundry basket (N6) | 5 of 5 | 5 of 5 | 5 of 5 | 3 to 5 |
| Feet at or past the pond's rim (N7) | 3 of 33 | 0 of 34 | 0 of 30 | 2 to 6 |
| A rock called a thing to trip on (M2) | 2 of 18 | 0 of 17 | 1 of 15 | 0 to 4 |
| A runner said to run at a tree (M3 a) | 0 of 5 | 1 of 5 (85) | 0 of 5 | 0 or 1 |
| A waver's hand or gesture given another reading (L1 a) | 1 of 5 | 2 of 5 (30, 132) | 0 of 5 | 0 or 1 |
| A duck tipped, or its body odd (L3) | 1 of 10 | 0 of 10 | 0 of 10 | 0 to 2 |
| The kick called odd, or kicked backward (L4) | 0 of 5 | 1 of 5 (1) | 0 of 5 | 0 or 1 |
| The kneeler's back leg called odd (L5) | 0 of 5 | 1 of 5 (54) | 0 of 5 | 0 or 1 |
| A figure very close to the lamp post (L8) | 0 of 33 | 1 of 34 (2) | 0 of 30 | 0 or 1 |
| The lines under the swing read as something else (L10) | 3 of 5 | 1 of 5 (56) | 0 of 5 | 0 to 4 |

**Past their range since v0.72.** One script counts this for every test since v0.77, each against all the tests before it from v0.72 (`tpdb_work/v083/row_ranges.py`): 9, 10, 8, 4 and 5 row parts were out of range in v0.77 to v0.81, and 18 in v0.82. With v0.82 set apart, three are in v0.83, of three rows. Down: the man in red's moustache named plainly (3; 4 to 12) and feet at the pond's rim (0; 2 to 6, and 0 in v0.82 too). Up: a waver's gesture given another reading (2; 0 or 1). A walker's way (7) is at the top of its run (1 to 7); the script reads its row under another label and leaves it out, so it was checked by hand.

**The wave.** Both readers call it a wave and offer a purpose beside it: "The older man's raised arm could be a friendly wave to someone (perhaps the viewer or the kneeling man) or he could be calling out / signalling about the hat." (30, new), and "He could also be waving for attention or calling for help with the kite." (132, a set picture; 0 in v0.81 on the same pixels). Each picture has another event beside the waver, a flying hat or a stuck kite, that the wave may be read as being about. Neither calls the hand itself odd (L1 b, 0 of 5).

**The man in red's mark** is his small moustache, the mark that makes him a grown man. It is named plainly in 3 files ("A man with brown hair and a moustache, in a red T-shirt and blue trousers", 21) and doubted in 2: 5 of his 25 pictures (v0.81: 5 of 32; v0.82: 24 of 27). By one word rule on the set's pixels, a moustache is named in 1 of his 8 pictures, as in v0.81 (v0.82: 7 of 8). A boy or a young man is the first word for him in 7 (v0.81: 4; 0 to 9 from v0.72).

**The dog on the hose.** One reader says plainly that it stops the water ("So the dog is blocking the water", 35), and four say it with a hedge ("so the dog seems to be blocking the water", 19), as in the tests up to v0.81 (v0.82: five plainly). The bulge was called unclear in 4 of 5, beside the dog's doing: three as a drawing quirk (6, 35, 105; "it could also just be a drawing variation in the hose's thickness", 35) and one as a loop of hose (125).

**The branch.** R8d is 3 of 19, as in v0.81 (v0.82: 9). Each of the three softens it in the same sentence: "The branch the fish is on is a thin stick that seems to come out of the leaves rather than from the trunk; slightly odd-looking but plausible." (89); the red bird's branch sticks out "in a slightly flat, drawn-on way, but nothing looks broken" (66); and the ball's branch "is drawn over the front of the foliage, so it looks a little pasted on, but it reads as a ball caught in the tree" (120, a set picture). Full marks on every item of these pictures.

**The bush.** No reader says that a bush floats, hovers or has no shadow. The one word rule for it (`tpdb_work/v083/rows_alike2.py`) finds three files, and none of them is about a bush: a balloon near the hedge (17) and the floating box above the bushes (91, 129). In v0.82 two readers said it, in 14 pictures; no reader of any earlier test had.

**The swing.** P3 is 1 of 5: "Mild oddity: despite the strong wind, the girl's swing ropes hang straight and nothing else in the garden (flowers, tree) appears blown about." (39, new), while the same file says that small lines under the seat show that she is swinging. The set's swing (99), said to hang straight down, or nearly, in v0.70, v0.74, v0.76, v0.80, v0.81 and v0.82, is not said to this time. One reader reads the lines under the swing as possibly dangling feet, and then as swinging (L10, 56). The child's shadow (M1) and a child said to float (L9): 0 of 5 each.

**The seesaw.** On the heavy man's seesaw all five readers say he holds his handle (S a, 5 of 5). The girl is said to be stuck plainly in one ("the seesaw is stuck with her up in the air and she cannot get down unless he lifts himself or gets off", 79) and with a hedge in two (52, 96). In two more he is said to be much heavier and the girl is not said to be stuck (15, 124; the scorers' "near"). All new pictures; the set has no heavy man's seesaw.

**The pointer.** One of five gives her another target beside the clouds ("most likely the dark clouds (a warning about rain), but she could also be pointing at the ball in the air or at the gate/something over the fence", 101). Three more raise another target and drop it in the same sentence (22, 38, 92); the analyst did not count them (K7).

## The rows that jumped before, read again

v0.72's list asked for the rows that jumped in its test to be read again. v0.73 to v0.77 read them on the same pixels; v0.78 to v0.83 read the set's pixels again and new pictures for the rest, so their columns are not the same pictures as the others, nor as each other. v0.82's column is by readers who worked differently.

| Row | v0.76 | v0.77 | v0.78 | v0.79 | v0.80 | v0.81 | v0.82 | v0.83 |
|---|---|---|---|---|---|---|---|---|
| The man in red: a moustache plainly or the mark doubted (R8b a and b, files; his picture as the waver left out) | 10 | 14 | 8 | 7 | 12 | 5 | 24 | 5 |
| The pointer said to point at another thing (P8) | 3 of 5 | 2 of 5 | 1 of 5 | 4 of 5 | 1 of 5 | 1 of 5 | 5 of 5 | 1 of 5 |
| The pan's water called odd (N2) | 2 of 5 | 1 of 5 | 2 of 5 | 1 of 5 | 4 of 5 | 3 of 5 | 3 of 5 | 1 of 5 |
| The lines under the swing read as something else (L10) | 1 of 6 | 0 of 6 | 2 of 5 | 3 of 5 | 0 of 6 | 3 of 5 | 0 of 5 | 1 of 5 |
| The swing hanging straight down though said to move (P3) | 1 of 6 | 0 of 6 | 3 of 5 | 0 of 5 | 3 of 6 | 2 of 5 | 1 of 5 (2 with the crooked ropes) | 1 of 5 |
| A kite's string called odd, slack loops included (P2) | 5 of 8 | 5 of 8 | 6 of 10 | 5 of 10 | 2 of 10 | 6 of 10 | 6 of 10 (2 as that analyst counted) | 5 of 10 |
| The branch under a thing in a tree odd (R8d) | 1 of 18 | 4 of 18 | 1 of 19 | 2 of 19 | 8 of 19 | 3 of 19 | 9 of 19 | 3 of 19 |
| The park's lamp post called odd (N3) | 1 of 37 | 1 of 37 | 0 of 27 | 0 of 28 | 1 of 30 | 0 of 33 | 0 of 30 | 1 of 34 |

v0.72's to v0.75's columns are in `flaws_v082.md` and `flaws_v081.md`.

Some of the readers' words:

- The pan (N2; 121): "The water pours in a thick column from the pan's edge, more than a pan would plausibly hold."
- The lamp post (N3; 133): "The lamp post is very tall and thin compared with the trees; it reads as a normal park lamp but is out of scale with the man."
- The kneeler (L5; 54): "The kneeling woman's lower leg stretches out quite long behind her, which looks slightly awkward but not impossible."
- The dog and its walker (N5; 108): "the man's direction (toward the left/front) and the dog's direction (to the right) look slightly different, but the lead is taut between them so it reads as walking together."

## The list for v0.84

A row's count in one final test is weak evidence. v0.83's readers worked as v0.81's did, and most rows are back where they were before v0.82. So the list keeps v0.82's two yardsticks and leans again on whether the readers work alike.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The readers themselves | 2.8 seconds of thinking a picture (v0.70 to v0.81: 2.9 to 3.8; v0.82: 0.3) | **First of all:** when v0.84's readers are back, run `reader_table.py`. If they work as v0.83's did, compare v0.84 with v0.83 and v0.81. If they work as v0.82's did, set v0.84 apart with v0.82 |
| R2 | The branch under a thing in a tree | Called odd in 3 of 19 (v0.81: 3; v0.82: 9), each softened; 2 of 12 on the set's same pixels (1); full marks | Tested in v0.68 and v0.70 and not taken. Leave; count it again. **Yardstick, kept: if it is 6 or more of 19, test a new drawing,** with the curved line beside it taken out or joined to the leaves |
| R3 | The bush with a round bottom and no shadow, said to float | No reader (v0.82: two readers, 14 pictures) | True of the drawing, but said in one test only. Leave. **Yardstick, kept: if three or more readers say it, test a bush with a flat bottom and a shadow** |
| R4 | The swing said to hang straight down, or nearly, though the lines show it moving | 1 of 5 (39, new: its ropes straight in a strong wind); the set's swing (99) not this time. On new swing pictures 3 of 4, 0 of 4, 2 of 5, 1 of 4, 0 of 4 and 1 of 4 in six tests | Short of the yardstick (3 or more of the new swing pictures). Leave |
| R5 | The man in red's mark, and the word for him | Moustache plainly 3, doubted 2, of 25; a boy or young man first in 7 | The moustache named plainly is under its run, by one (3; 4 to 12); the mark doubted and a young first word are in theirs. Read as meant. Leave; count it again |
| R6 | The hose's bulge under the dog | The water stopped plainly in 1 of 5, with a hedge in 4; the bulge unclear in 4 | As up to v0.81. Read as meant. Leave |
| R7 | The pointer's target | Another target in 1 of 5 (1), three more raised and dropped at once | Full marks in every test. Leave; count it again |
| R8 | A waver's gesture given a purpose beside the wave | 2 of 5 (0 or 1 from v0.72 to v0.81), the hand not called odd; each picture has another event the wave may be about | New past its range, by one. Full marks. Leave; count it again |
| R9 | The trees that do not move in the wind, though the flowers do | 1 of 5 (1) | Full marks. Leave |
| R10 | The sitter on nothing | Another posture only under unsure in 3 of 5 (3); flagged in 8 of 15 items (6); full marks | The sitter's pose was tested in v0.64 and not taken. Leave |
| R11 | The runner's shadow a little below the feet; the slide's child just above the chute | 0 of 5 (0; v0.82: 3); 0 of 5 (0; v0.82: 1) | Leave |
| R12 | A watering can's water likened to a hose's jet | 0 of 10 (1); five readers say the water rises, and none likens it to a jet | Full marks. Leave |
| R13 | The pan's water called odd | 1 of 5 (3) | Full marks. The pan's narrower sheet was tested in v0.66 and not taken. Leave |
| R14 | The girl on the heavy man's seesaw said to be stuck | Plainly 1, with a hedge 2 (3 and 2); "near" in 2 more; flagged in 7 of 15 items (4) | Full marks. Leave |
| R15 | The bird that steals a sandwich; the square wheel (both flagged often before) | 6 of 24 items (11 of 21); 1 of 15 (7) | Full marks. Leave |
| R16 | Still open, tested earlier and not taken: the branch's fork (v0.70); the runner's last try and the pond's end (v0.69); the duck's level body, the kite's string, the slide's seat (v0.68); the barrow's pushing pose, the opening in the leaves (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the paint tin (v0.64); the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up |
| R17 | An action and its reverse: planting or pulling up (pulling up offered in 0 of 5; 0 of 5 in v0.81), hanging washing up or taking it down (1 of 5; 4 of 5), pushing a barrow or pulling it (pulling as the main reading in 1 of 5; 0 of 5) | | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |

Smaller oddities, one to four pictures each, all at things drawn as before:
- **Pictures with a goat:** a goat tethered in a park (18, 98).
- **Other animals:** a bird large for its distance and at an odd angle (51); a sleeping dog that could be a kitten (109); a small bird sitting on the floating box (64).
- **Walkers and their way:** a walker's face or body and feet pointing different ways (9, 40, 43, 47, 82, 86); a kick that could be forward or behind (1); a man and the dog on his lead going different ways (108); a runner crossing the path rather than along it (85); a pram pushed on the grass beside the path (107).
- **Water and hoses:** a hose that stands up stiffly in the air (55, 72); an unused watering can beside the person watering with a pan (70, 81); more water than a pan could hold (121); the hose's way behind the dog's legs hard to follow (19).
- **Poses and reaches:** a girl on the seesaw close to her handle (15, 124); a sitter at the very end of the bench (87, 92); the painted boards above the painter's head (61); the painter a little in front of the fence (16); a long fishing rod from far back (74); a woman read as pulling her barrow backwards (65); a kneeler's long back leg (54); an awkward grip on a box (93); an awkward stride (132); a balloon on a very short, stiff string (88).
- **Figures and things that overlap:** paw prints under the bench (91, 119); paw prints that start beside the paint tray (53); a bench before the doorstep (45); a bush behind the bench that seems joined to it (51); the painted patch behind the birdhouse pole (6); the ball's branch drawn over the leaves (120); the fish's branch from the leaves, not the trunk (89).
- **Wind:** the hat and washing blow but the swing, the people and the flowers do not (12, 39); a high kite with still washing (78); the wind's way unclear (108); washing drawn slanted rather than flapping (12).
- **Scene choices:** a bright pink fence (42, 53); a man digging in a park (7); a playground with no children (11, 24); ice cream under storm clouds (22); a tall thin birdhouse pole alone on the lawn (13); a lamp post out of scale (133); a wine bottle by a child (100); a pond like a flat disc (100); leaves to sweep with no tree near (3); a rock with no part to play (9); a girl small and far back (37).

**For the way the test is run.** This is the sixth test running on pictures that no reader had seen. On v0.83's 113 new pictures all 1,117 things have full marks (v0.82's 107: 1,085 of 1,085), and each of the event types they carry passes with the set at 1.00. All 64 event types have passed in every test since v0.72, and all at 1.00 in the last four, so the pass mark can no longer show a small gain or loss; the remarks can, but only between tests whose readers work alike. If v0.84 is run like this one, with the set kept and fresh probes again (seeds from 114000; 114000 to 116999 hold no earlier name), it will show whether v0.83's counts hold, and the two yardsticks will say whether the branch and the bush need a drawing test.

## Notes on the keys and the scoring

- **K1. One picture at a time, and no reader mending a file.** All seventeen readers opened a picture, wrote its file and only then opened the next, and none changed a file once written (v0.82: three did). Each reader opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v083/screen_readers_check.py`, `screen_desc_check.py`). Descriptions run 310 to 930 words, 521 on average.
- **K2. The clouds were counted before the scores were read.** All 118 pictures with the item name the clouds (a word count).
- **K3. The scorers kept to their own files.** Each ran one or two short commands, checks of its own scores and summary that changed nothing (one from a small script it wrote in the session's scratch folder). None changed a file once written, and none opened a picture, the key map or another scorer's file (`tpdb_work/v083/screen_scorers_check.py`, given each scorer as letter=id; each command read by hand).
- **K4. All readers, scorers and the analyst were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record. The session ran on it too.
- **K5. New keys for the new pictures.** The set's 21 keys are v0.82's, item for item, under new numbers (20 of the 21 changed number from v0.82, and all 21 from v0.81). The 113 new probes have their keys from their own records. The five scorers' ranges are 1 to 27, 28 to 54, 55 to 81, 82 to 108 and 109 to 134.
- **K6. Another deal.** `make_readers.py 17 --spread --seed 83` gave 15 readers eight pictures each and 2 readers seven; every picture was dealt once. No reader holds a v0.82 bundle. Of the 448 pairs of pictures that one reader held in v0.82, 2 are held by one reader again, both pairs of set pictures (v0.80 had 3 of 420). `deal_check.py`: no event over half; the largest share is 2 of 5.
- **K7. The analyst's lines.** This analyst counted a kite's string wherever its slack loop is described, as v0.81's did and v0.82's did not; all five tie the loop to the kite being stuck, and none calls it a drawing fault. It did not count a pointer's other target when the reader raised it and dropped it in the same sentence (22, 38, 92); counted, the row would be 4 of 5. It listed apart five readers who say a can's water rises (20, 95, 110, 113, 127), since none likens it to a hose's jet. It counted the branch where the reader softens the remark in the same sentence, since none calls the branch normal.
- **K8. How the readers ran is part of the check.** `reader_table.py` prints one row a test from the readers' own records: the app's version, the effort setting, the thinking steps, thinking time and output a picture, and the same for the scorers (`tpdb_work/v083/reader_table.log`). `reader_env.py` adds the picture sizes as delivered, and `reader_sent_diff.py` sets side by side what a reader of two tests was sent before its first answer. They were run before any count was compared with an earlier test.
- **K9. Two scorers started again.** Scorers a and b were first given their prompt without the file's last line break (4,341 of its 4,342 characters; v0.82's scorers had all of it). Both were stopped at once, before they wrote anything (their records show reads only), and started again with the whole text. All five prompts match their files exactly (`tpdb_work/v083/prompt_given_scorers.log`).

## The set, the planner and the library

- **Like for like.** v0.82's set was built again under placement revision 77 (`tools/cycle/carry_over.py`): all 21 are the same to the pixel.
- **New probes.** v0.82's 107 probes were set aside. `tools/cycle/probes.py 5 108000` and `tools/cycle/probe_angle.py` (first seed from `TPDB_SEED0`, 108400) built the first round; `probes.py 5 108100` filled the rest and left the windy hat in 3 pictures; a second `probe_angle.py` run (108500) found none short; `tools/cycle/more_probes.py` (108600) built the last two. 113 in all: 69 garden, 28 park and 16 playground. With the set, every event type is in at least five pictures and every animal angle in at least two. No new probe has the name of any picture of an earlier release (1,899 names; `tpdb_work/v083/names_check.py`). All 113 were looked at before the test, four to a sheet.
- **The cast.** Builder 0.68.0, v0.82's cast: `out083`, `lib083` and `gallery083` start as v0.82's files, checked file by file. The library keeps 434 variants, all valid (46 that the new probes use came in, 55 that only v0.82's probes used went out), and the gallery 194.
- **The planner's numbers were left as they are.** The calibration is v0.82's to the byte (none of the 252 values that `calib_cmp.py` compares moved).
- `verify_all` and `verify_probes` rebuild all 134 pictures exactly: 21 and 113.
