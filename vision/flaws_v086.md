# v0.86: what the final blind test found (the work list for v0.87)

Seventeen readers described 135 pictures: the set's 21 and 114 probes (test pictures). The set's 21 are v0.85's, to the pixel. The 114 probes are new: built for this test on new seeds, under names that no earlier set picture or probe had, so no reader of any test had seen them. Five scorers marked the descriptions. The readers' and the scorers' instructions are v0.85's, word for word but the folder, the count and the pictures dealt. Nothing was mended after the test, and no description that was scored was read again.

Nothing was drawn. v0.85's list met neither of its two yardsticks for a drawing test, and it asked first how this test's readers would work. So v0.85's 104 probes were set aside and 114 were built afresh, with every event type in at least five pictures and every animal angle in at least two. The set stays, so its 21 pictures are read a seventeenth time on the same pixels (unchanged since v0.70) and the rest for the first time.

**Every helper was started at xhigh, and its record was read back.** The session ran on Claude Fable 5.2, as v0.85's did; the readers, the scorers and the analyst are Claude Opus 5.5. As v0.85's list asked, each helper got the effort setting "xhigh" on its own start. The setting was read back from the record of the agent that looked at the new pictures, before any reader started, and from the records of the first five readers before the other twelve started. Every record says xhigh on every line. No bundle was read twice.

## In short

- **Full marks on all but one item: 1,452 of 1,453.** The one has half marks and is no miss. It is on a set picture, "The duck has come to eat the bread" (8): the reader writes that the duck "swims in it, leaving a wake, next to a few pale pieces of bread floating on the water", and never that it came for the bread. The 114 new probes have 1,162 of 1,162 (v0.85's new probes: 1,059 of 1,060), and the set 290 of 291 (290). All 64 event types pass, 63 at 1.00 and the ducks and the bread at 0.97. All 19 pairs of animal event and angle pass at 1.00.
- **The readers worked as v0.83's and v0.84's did. v0.85's longer thinking did not come back.** They took 1.12 thinking steps a picture (v0.85: 1.14; v0.84: 1.13; v0.82: 0.48) and spent 2.8 seconds thinking on it (v0.85: 5.6; v0.84: 3.3; v0.83: 2.8; v0.82: 0.3), and wrote 554 words a description (602; 565; 521). So, as v0.85's list asked, v0.86 is compared with v0.85 and v0.84, and v0.82 is set apart. The thinking time is nearer v0.84's than v0.85's.
- **The app that runs the helpers is a newer one.** Its version is 2.1.352 (v0.82 to v0.85: 2.1.347), and the standing instructions it gives a helper are another text, among other changes in what a helper is sent. The prompt is the same but the folder, the count and the pictures. This is the caution on every side count below, for the readers and for the analyst.
- **The remarks are level, and more rows left their run.** The scorers logged 65 odd spots, 0.48 a picture (v0.85: 0.47; v0.84: 0.40; v0.83: 0.46; v0.82: 1.29); 14 on the set's same pixels (v0.85: 13; v0.84 and v0.83: 9; v0.82: 28). Eight row parts of the analyst's table are out of the run of v0.72 to v0.85 with v0.82 set apart, each by one picture (v0.85: one; v0.84: none; v0.83: three; v0.77 to v0.81: four to ten). Four of them say nothing against a drawing. The other four are remarks one picture over the top of their run: a walker's way called unclear (8 of 135), a rock called a thing to trip on (5 of 18), the park's lamp post (2 of 32) and a figure at the pond's edge (7 of 32).
- **The scorers flagged about as many doubts.** 96 "unsure" flags, 6.6 per 100 items (v0.85: 7.2; v0.84: 9.4; v0.83: 6.6). With the judgement calls halved, the gate keeps 50 of 64 (v0.85 and v0.84: 47; v0.83: 51).
- **The set's rows agree with v0.85's about as before:** 38 of 52 row parts the same, 12 by one picture, 1 by two and 1 by more. The one by more is the kite's string (0, then 5 of 5), which this analyst counted where the last two listed it apart. By one word rule a slack loop is named in 4 of the set's 5 kite pictures in each of the six tests from v0.81. No reader calls a string a fault.
- **The branch is one short of its yardstick.** The branch under a thing in a tree is called odd in 5 of 19 (6 would start a drawing test; v0.85: 2; v0.84: 0; v0.83: 3). Two of the five are borderline by the analyst's own word, both on the set's same pixels. The other three, all new pictures, say the thing may lie on a plank, a shelf or a ledge. No reader says a bush floats (3 would start a test). The swing is said to hang still or straight though it moves in 1 of the 4 new swing pictures (3 would; 2 with one reader's hedge). **So by the yardsticks nothing is drawn for v0.87, and the branch is the count to watch.**

## The readers worked as v0.84's did, and the app changed

The first thing v0.85's list asked was to set v0.86's readers beside the earlier ones (`tpdb_work/v082/reader_table.py`, `reader_env.py`, and `reader_sent_diff.py` as ported to v0.86).

| For each picture | v0.70 to v0.81 (twelve tests) | v0.82 | v0.83 | v0.84 | v0.85 | v0.86 |
|---|---|---|---|---|---|---|
| Thinking steps | 1.11 to 1.14 | 0.48 | 1.09 | 1.13 | 1.14 | 1.12 |
| Seconds spent thinking | 2.9 to 3.8 | 0.3 | 2.8 | 3.3 | 5.6 | 2.8 |
| Words written, thinking included (counted in tokens) | 1,524 to 1,625 | 1,296 | 1,488 | 1,626 | 1,918 | 1,568 |
| Words in a description | 542 (v0.81) | 566 | 521 | 565 | 602 | 554 |
| The effort setting | xhigh | xhigh | xhigh | xhigh | xhigh, given on each start | xhigh, given on each start |
| The app that runs the readers | 2.1.345 | 2.1.347 | 2.1.347 | 2.1.347 | 2.1.347 | 2.1.352 |
| The model that ran the session | Opus 5.5 | Opus 5.5 | Opus 5.5 | Opus 5.5 | Fable 5.2 | Fable 5.2 |

v0.86's readers took as many thinking steps as every test's from v0.68 to v0.85 but v0.82's, and spent as long thinking as v0.83's. Reader by reader: v0.86's seventeen spent 1.4 to 4.1 seconds a picture (the middle one 2.6), v0.85's sixteen 3.3 to 8.9 (5.6), v0.84's fifteen 2.1 to 4.6 (3.1) (`tpdb_work/v086/per_reader.log`). **The scorers** took 5.2 thinking steps each and wrote 57,295 tokens over 284 seconds of thinking (v0.85: 6.8, 63,064 and 334; v0.84: 5.8, 53,343 and 266; v0.83: 7.0, 62,039 and 331; v0.82: 3.0, 34,760 and 128). **The analyst** wrote 98,940 tokens over 432 seconds of thinking, in 31 steps (v0.85: 89,321 over 522, in 28; v0.84: 84,055 over 497, in 23; v0.83: 87,100 over 503, in 49; v0.82: 48,631 over 214, in 10).

**v0.85's longer thinking did not come back.** v0.85's list asked whether the longer thinking was that session's or would stay. It did not stay. v0.85 differed from v0.84 in three things: the session ran on Fable 5.2, the effort setting was given on each helper's own start, and the note ahead of each prompt held Sam's words "Yes, use xhigh". The first two are the same in v0.86, and its readers spent 2.8 seconds, not 5.6. But the app changed in the same test, so this one test cannot show what either of the two does by itself. What made v0.85's readers think longer is still not known.

**What a reader was sent** (`tpdb_work/v086/reader_sent_diff.log`, reader 3 of v0.85 beside reader 3 of v0.86; `reader_env.log`; `first_note.log`).
- The prompt is v0.85's but the folder, the count and the pictures (`tpdb_work/v086/prompt_cmp.log`, `prompt_given_readers.log`). The pictures reached every reader at 1600 by 1000.
- The app is 2.1.352, where v0.82 to v0.85 had 2.1.347. With it the standing instructions the app gives a helper are another text (41 lines for 34), and 31 lines of the tool texts changed.
- More changed around the prompt. The memory index is framed in other words (v0.85's frame told a helper to follow what it shows; v0.86's says only that it is shown) and has its newer lines. The list of tools on offer is longer (46 lines changed). The connectors' own instructions are now sent with their names, and a paragraph on doing file work through the shell is gone (62 lines changed). There is one new short system message, on running slow commands. None of it names a drawing, event or finding.
- The note the app puts ahead of each prompt has a new lead-in, and for all seventeen readers and all five scorers it holds the message that started this release: "Sam: "Time for the next version?" Please start v0.86 from main, working from vision/flaws_v085.md, the same clean way (records out of git, records zip through gh). Ask Sam before each push, page, spec doc section and records release." It names no drawing, event or finding. No reader's or scorer's own writing mentions it (`tpdb_work/v086/note_words.log`).

**What follows from it.**
- The marks compare as before: each item is scored against its own key. 34 of the 587 action, inference and contradiction marks, drawn at random (seed 86), all three marked "near" and all three marked "two" were read by hand against the descriptions, and all rest on the readers' words (`tpdb_work/v086/sample_marks.log`). The scorers themselves name six full marks on a target with two parts where one part is not said: a girl on a seesaw "calling out" (79, 119, 132), a girl being upset (66), a man looking up at the girl (79) and a slice of bread being pulled off (126). Each has full marks on a phrasing the key accepts. None moves an event type.
- The side counts compare with v0.85, v0.84 and v0.83, with this test's caution: a helper under other standing instructions may remark, or count, a little differently. Where a count is up by one picture, that is one possible reason. v0.82's counts are given beside them, set apart.

## Headline (the 21 pictures of the set)

| | v0.83 (new probes a sixth time) | v0.84 (new probes a seventh time) | v0.85 (new probes an eighth time; readers that thought longer) | v0.86 (new probes a ninth time; a newer app) |
|---|---|---|---|---|
| Things | 1.00 | 1.00 | 1.00 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences (what is about to happen, and why) | 1.00 | 1.00 | 0.99 | 0.99 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 1.00 | 1.00 | 1.00 | 1.00 |
| Things to find | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 |

The set has 290 of 291 at full marks (v0.85: 290), and its one other item has half marks, so the inferences are at 0.986 and all items at 0.998. Its odd spots are 14 (v0.85: 13; v0.84 and v0.83: 9; v0.81: 11; v0.82: 28).

**The gate.** 64 of 64 event types pass: 63 at 1.00, and the ducks and the bread at 0.97 (one half mark in 15 items, 5 pictures). Every type was read in at least five pictures (56 types in exactly five; v0.85: 58). All 19 pairs of animal event and angle pass at 1.00, each in at least two pictures (`vision/v086/gate_yaw.json`).

## One item with half marks

**The duck and the bread (8, a set picture).** The key's inference is "The duck has come to eat the bread". The reader writes that a mallard duck "swims in it, leaving a wake, next to a few pale pieces of bread floating on the water", and in the inventory that it is "swimming toward/near floating bread pieces". That the duck came for the bread is not said. The scorer gave half. The same target is behind two of this test's three "near" marks, both on set pictures: the duck "swimming towards a trail of bread pieces on the water" (9) and "swimming towards the floating bread" (25). In v0.85 it was behind four of the six "near" marks. In the two new pictures with the event it has plain full marks. So this is one target that readers often tell only halfway: they say where the duck swims, and leave out why.

**Neither of v0.85's two half marks came again** (`tpdb_work/v086/r12_check.log`). The bird that steals a sandwich on the same set picture (66) has full marks on the action and on the inference, each with an "unsure" flag. The square wheel is explained with full marks in all five of its pictures (26, 34, 46, 56, 131), once with an "unsure" flag.

The three items the scorers marked "near": the two ducks above (9, 25) and "hardly any water is coming out, just a small drip" for no water (95). The three "two": a girl with her arms out "ready to catch it" where the reader adds that "she will either catch it or miss it" (60) or that "the only thing about to happen is the girl catching (or missing) the ball" (72), and water that goes up from a can, which one reader starts at "the flower bed / can spout" (63).

The scorers flagged 102 of the 1,453 items (v0.85: 106 of 1,351): 3 "two", 96 "unsure" and 3 "near".

**No thing of the setting was missed.** Every item that names a thing has full marks.

**The swing.** "On the swing" has full marks in all five swing pictures (the set's 99 and the new 34, 83, 113 and 116), with no flag. The scorers logged an odd spot at 99 (the ropes hang straight down though lines show the swing moving) and at 83 (the frame looks narrow and tall). What the readers said about it is under the old complaints below.

**The clouds.** The clouds were counted before the scores were read: all 119 pictures with the item name the clouds, and no reader has none.

## How many doubts

The scorers mark a full score even when the reader also offered something else. There are three kinds. The set is the same pixels in both tests; the probes are other pictures, so they are compared per 100 things.

| | v0.85 set (291 things) | v0.86 set (the same 291, the same pixels) | v0.85 probes (1,060 things) | v0.86 probes (1,162 new things) |
|---|---|---|---|---|
| Another idea in the main text ("two") | 1 | 1 | 2 (0.2 per 100) | 2 (0.2) |
| Another idea only in the unsure section ("unsure") | 18 | 21 | 79 (7.5) | 75 (6.5) |
| A near word ("near") | 2 | 2 | 4 (0.4) | 1 (0.1) |
| Odd spots logged | 13 | 14 | 46 (0.44 a picture) | 51 (0.45 a picture) |
| Words in a description | 722 | 654 | 578 | 536 |

v0.84's set had 0, 32, 3 and 9 of these, and its probes 1 (0.1), 90 (8.9), 0 and 39 (0.39 a picture). v0.83's set had 2, 33, 3 and 9, and its probes 3 (0.3), 60 (5.4), 6 (0.5) and 52 (0.46 a picture). v0.81's set had 1, 36, 4 and 11, and its probes 6 (0.5), 94 (7.9), 4 (0.3) and 48 (0.39 a picture). v0.82's set had 0, 22, 1 and 28, and its probes 0, 84 (7.7), 8 (0.7) and 137 (1.28 a picture).

The scorers logged 2 figures by a word outside their names (v0.85: 7; v0.84: 9): "boy" for the man in red (91) and "girl or young woman" for the woman in purple (109). Both are new pictures.

No one called the man in red a woman. By his red shirt, the man in red is in 27 pictures. His readers' first word was man in 23, "Person" in 1 (123), "Young man/boy" in 1 (61), "Young man / older boy" in 1 (52) and "Boy" in 1 (91) (`tools/cycle/who_called.py person.ben red`, with eleven lines where the rule caught another red thing read by hand in the files; v0.85: man in 24 of 30, boy in 2).

The four grown figures that readers sometimes call young were called a girl, a boy, a teen or a child first in 2 of 128 appearances (v0.85: 7 of 118; v0.84 and v0.83: 8 of 114; v0.81: 5 of 120; v0.82: 2 of 117; `tools/cycle/who_cmp.py`): the man in red 1 of 27 (91), the woman in purple 1 of 28 (109), the woman in yellow 0 of 39 and the man in green 0 of 34. Neither is a set picture.

The scorers logged their odd spots: 23, 3, 14, 12 and 13 (65; v0.85: 59 over 125 pictures). The second scorer logged 3 where the others logged 12 to 23; it listed six more remarks that its readers had called fine and left them out, as its instructions allow. The scorers' "unsure" flags: 13 of 323 items, 18 of 305, 26 of 284, 15 of 263 and 24 of 278.

With the judgement calls halved, the gate still passes 64 of 64 with the "two" halved, 50 of 64 with the "two" and the "unsure" halved (v0.85 and v0.84: 47; v0.83: 51; v0.81: 43), and 50 of 64 with all three (46; 46; 51; 42). The fourteen that then fail (under 0.90) are at 0.70 to 0.87. The lowest are the sleeping dog, with 3 of its 5 items halved, and playing catch, with 6 of its 10.

## What moved

**On the same pixels (the set's 21).** Full marks 290 of 291 (290). Items flagged 24 of 291 (v0.85: 21; v0.84: 35). By event the flags moved by four at most: the lost balloon 7, then 3 of 15. Four moved by two: the bucket worn as a hat 2, then 0 of 15; the bird that steals a sandwich 1, then 3 of 12; the cat stalking a bird 1, then 3 of 6; playing catch 0, then 2 of 2. The rest moved by one.

**On all pictures** (`tpdb_work/v086/flags_cmp.py all`, summed up by `flags_moved.py`; the probes are other pictures). Items flagged 102 of 1,453 (v0.85: 106 of 1,351). Ten event types moved by three or more (v0.85, against v0.84: six).
- Down: the ice cream 5 of 26, then 1 of 27; the lost balloon 7, then 3 of 15; watering with a pan 4, then 0 of 15; the floating box 7, then 4 of 15; the coming rain 3, then 0 of 15.
- Up: the cat stalking a bird 4, then 7 of 15; the sleeping dog 0, then 3 of 5; the kite in the tree 1, then 4 of 15; playing catch 3, then 6 of 10; the hat in the wind 4, then 7 of 15.

Every flagged item has full marks; the one item with half marks carries no flag. Of the two types v0.85's list named as still flagged often, the floating box is down (4 of 15; 7) and water going up from a can stays (7 of 15; 6): six times another reading offered only in the unsure section, and once in the main text (63).

## The old complaints, counted by one brief

One analyst read every description of this test with v0.85's brief, word for word but the folder, the count and the picture lists. It has the same rows, R1a to L10, each with the pictures of this test that hold its event (`tpdb_work/v086/mk_oldc86.py` built the lists from the pictures' own records, and first checked that v0.85's lists, built the same way, give v0.85's brief to the letter). Row E, the seesaw that nobody rides, has one picture in this test (57). The analyst read all 135 files itself and no picture, and started no other agent (`tpdb_work/v086/analyst_check.log`). Unlike the analysts of v0.84 and v0.85, it kept running notes in a file of its own, outside the repository, by 27 short shell commands (K7). Its table is `tpdb_work/v086/oldc_v086.md` in the work folder, and a copy of its notes is `tpdb_work/v086/analyst_notes.txt`. `oldc_quotes.py` found 219 of its 220 quotes in the description files they name; the other one is its own summing-up of three readers' words.

**By name.** The set's pictures have new numbers, so the tables are compared by picture name (`tpdb_work/v086/oldc_byname86.py`, with v0.85, v0.84, v0.83, v0.81 or v0.82 as the base), the set apart from the probes.

**Measures of chance.** Each pair below is the same pixels, read by fresh readers with other bundles. Each test had its own analyst, so the counting's chance is in every row:

| Tests compared (52 row parts on the set's 21 pictures) | Rows the same | By one picture | By two | By three or more |
|---|---|---|---|---|
| v0.78 against v0.79 | 47 | 5 | 0 | 0 |
| v0.79 against v0.80 | 36 | 13 | 1 | 2 |
| v0.80 against v0.81 | 41 | 7 | 2 | 2 |
| v0.81 against v0.82 (readers who worked differently) | 38 | 8 | 3 | 3 |
| v0.82 against v0.83 (the same) | 36 | 10 | 3 | 3 |
| v0.81 against v0.83 | 45 | 7 | 0 | 0 |
| v0.83 against v0.84 | 43 | 4 | 4 | 1 |
| v0.84 against v0.85 | 42 | 8 | 1 | 1 |
| v0.85 against v0.86 | 38 | 12 | 1 | 1 |
| v0.84 against v0.86 | 45 | 3 | 3 | 1 |
| v0.83 against v0.86 | 39 | 8 | 5 | 0 |
| v0.81 against v0.86 | 43 | 5 | 4 | 0 |

The fourteen that moved, v0.85 to v0.86 (`tpdb_work/v086/set_rows.py`). By one, up: the man in red's moustache named plainly (2, then 3 of 21), the swing said to hang straight (0, then 1 of 1), a runner said to head toward a thing in the way (0, then 1 of 1) and a duck's body called odd (0, then 1 of 4). By one, down: the hose's bulge given another idea (1, then 0 of 1), a walker's way unclear (2, then 1 of 21), the man in red's mark doubted (2, then 1 of 21), feet said to be above the ground (1, then 0 of 21), the pointer given another target (1, then 0 of 1), the lamp post called odd (1, then 0 of 6), a figure at the pond's rim (3, then 2 of 6) and a runner's shadow called odd (1, then 0 of 1). By two: the branch under a thing in a tree (0, then 2 of 12). By more: the kite's string (0, then 5 of 5), which is the analyst's way of counting and is read below (K7).

Rows with a count in v0.85 or v0.86, on all pictures of each test (v0.84: 120 pictures; v0.85: 125; v0.86: 135, of which 114 new). The rows that only say what a reader saw as meant are left out, but for a few. v0.82's column is set apart, and the run is v0.72's to v0.85's without v0.82:

| Row | v0.84 | v0.85 | v0.86 | v0.82 (apart) | v0.72 to v0.85 |
|---|---|---|---|---|---|
| The pots' place or height called odd (R1b) | 1 of 31 | 0 of 26 | 0 of 28 | 0 of 31 | 0 or 1 |
| The hose's bulge called unclear or given another idea (R2b) | 3 of 5 | 5 of 5 | 2 of 5 (49, 95) | 2 of 5 | 3 to 5 |
| The dog said to stop the water: plainly, or only with a hedge (R2c) | 1 and 4 | 0 and 5 | 1 (95) and 4 | 5 and 0 | plainly 0 or 1 |
| Washing: hanging up only, or taking down offered (R3a) | 3 and 1 | 5 and 0 | 4 and 1 (37) | 0 and 5 | 1 to 5, and 0 to 4 |
| Planting only, or pulling up offered (R3b) | 4 and 1 | 3 and 2 | 3 and 2 (64, 131) | 3 and 2 | pulling up 0 to 4 |
| A walker's way unclear (R4a) | 5 of 120 | 6 of 125 | 8 of 135 (13, 23, 40, 68, 87, 100, 112, 125) | 0 of 128 | 1 to 7 |
| The goat's rope called odd (R5a) | 1 of 6 | 0 of 5 | 2 of 5 (68, 117) | 1 of 5 | 0 to 3 |
| The rod very long or the fisher's place odd (R6b) | 0 of 5 | 1 of 5 | 0 of 5 | 2 of 5 | 0 to 3 |
| The pram said to be on or along the path (R7a a) | 0 of 5 | 0 of 5 | 1 of 5 (50) | 0 of 5 | 0 |
| The pram on the grass or beside the path (R7a b) | 1 of 5 | 1 of 5 | 0 of 5 | 3 of 5 | 0 to 2 |
| The pram's place called odd or unclear (R7b) | 1 of 5 | 0 of 5 | 0 of 5 | 2 of 5 | 0 to 2 |
| The sitter given another posture, only in the unsure section (R8a b) | 2 of 5 | 1 of 5 | 2 of 5 (38, 39) | 1 of 5 | 0 to 3 |
| The man in red: a moustache plainly; the mark doubted; a boy, teen or young man first (R8b) | 3, 0, 5 | 7, 5, 4 | 11, 3, 3 | 18, 6, 1 | 3 to 12; 0 to 6; 0 to 9 |
| The branch under a thing in a tree odd (R8d) | 0 of 19 | 2 of 19 | 5 of 19 (3, 38, 41, 101, 106) | 9 of 19 | 0 to 8 |
| The trees, or the clothes, said not to move in the wind (R8e) | 0 of 5 | 1 of 5 | 1 of 5 (107) | 3 of 5 | 0 to 2 |
| Seeds or crumbs said to fall on a bird (R8g) | 0 of 5 | 1 of 5 | 0 of 7 | 0 of 6 | 0 or 1 |
| The seesaw's girl stuck: plainly, or with a hedge (S) | 2 and 3 | 4 and 1 | 4 (79, 86, 119, 132) and 1 (84) | 3 and 2 | 1 to 5, and 0 to 3 |
| A kite's string called odd, by each test's analyst (P2); after it, a slack loop named, by one word rule | 0 of 10; 5 of 10 | 0 of 10; 5 of 10 | 6 of 10 (8, 10, 27, 82, 116, 133); 5 of 10 | 2 of 10; 5 of 10 | 0 to 6, by analysts who counted it differently; 5 of 10 by the rule in each test from v0.81 |
| The swing tilted, crooked, or hanging straight down though said to move (P3) | 2 of 5 | 1 of 5 (3 with the two who excuse it at once) | 2 of 5 (83, 99) | 2 of 5 | 0 to 3 |
| Feet said to be above the ground or the shadow, or a figure said to float (P4) | 0 of 120 | 1 of 125 | 0 of 135 | 3 of 128 | 0 to 6 |
| A watering can's water likened to a hose's jet, or the can held low (P6) | 2 of 10 | 1 of 10 | 3 of 10 (13, 48, 69) | 3 of 10 | 0 to 4 |
| The pointer said to point at another thing, or his target unclear (P8) | 1 of 5 | 3 of 5 | 0 of 5 (four raise another target and rule it out, listed apart as in v0.83 to v0.85) | 5 of 5 | 1 to 4 |
| Pushing the barrow only, or pulling or dragging as the main reading (N1a a and c) | 5 and 0 | 5 and 0 | 5 and 0 | 5 and 0 | 4 or 5, and 0 or 1 |
| The pan's water called odd (N2) | 1 of 5 | 1 of 5 | 4 of 5 (1, 16, 80, 135) | 3 of 5 | 1 to 5 |
| The park's lamp post called odd (N3) | 1 of 31 | 1 of 28 | 2 of 32 (14, 103) | 0 of 30 | 0 or 1 |
| A runner said to head toward a thing or a figure in the way (N4 b) | 3 of 5 | 2 of 5 | 2 of 5 (21, 103) | 0 of 5 | 0 to 3 |
| A thing near the runner said to stand oddly (N4 c) | 0 of 5 | 0 of 5 | 1 of 5 (28, the planned ladder) | 0 of 5 | 0 |
| A dog and its walker said to go different ways (N5) | 0 of 5 | 0 of 5 | 0 of 7 | 0 of 6 | 0 to 2 |
| Drips said to come from the laundry basket (N6) | 4 of 5 | 5 of 5 | 3 of 5 (37, 62, 127) | 5 of 5 | 3 to 5 |
| Feet at or past the pond's rim, or a figure placed at its edge (N7) | 3 of 31 | 6 of 28 | 7 of 32 (2, 8, 9, 14, 74, 94, 134) | 0 of 30 | 0 to 6 |
| A rock called a thing to trip on (M2) | 1 of 13 | 0 of 9 | 5 of 18 (50, 65, 107, 108, 111) | 1 of 15 | 0 to 4 |
| A runner said to be at, or leaving, the picture's edge (M3 b) | 0 of 5 | 2 of 5 | 0 of 5 | 0 of 5 | 0 to 2 |
| A duck tipped, or its body odd (L3) | 1 of 10 | 0 of 10 | 1 of 10 (8) | 0 of 10 | 0 to 2 |
| The kneeler's back leg called odd (L5) | 1 of 5 | 0 of 5 | 0 of 5 | 0 of 5 | 0 or 1 |
| A runner said to be in the air, or his shadow called odd (L6) | 0 of 5 | 1 of 5 | 0 of 5 | 3 of 5 | 0 to 2 |
| The lines under the swing read as something else (L10) | 1 of 5 | 0 of 5 | 1 of 5 (83) | 0 of 5 | 0 to 4 |

**Past their range since v0.72.** One script counts this for every test since v0.77, each against all the tests before it from v0.72 (`tpdb_work/v086/row_ranges.py`): 9, 10, 8, 4 and 5 row parts were out of range in v0.77 to v0.81, 18 in v0.82, 3 in v0.83 with v0.82 set apart, none in v0.84 and one in v0.85. **Eight are in v0.86 with v0.82 set apart** (seven with v0.82 counted in), each by one picture. Read one by one:

- **Four say nothing against a drawing.** Two are under their run. The pointer (0 of 5, run 1 to 4): no reader leaves another target open this time; four of the five raise another target and rule it out themselves, and the analyst listed all four apart, as the analysts of v0.83, v0.84 and v0.85 listed such remarks. The hose's bulge given another idea (2 of 5, run 3 to 5; v0.82: 2). Two only say where a thing is. The pram (1 of 5 said to be on the path, none before): "walks along the path pushing a teal pram" (50); no one calls its place odd. A thing near the runner (1 of 5, none before): the thing is the ladder that leans on nothing, a planned event that shares a picture with a runner (28); the analyst marked it unsure.
- **Four are remarks one picture over the top of their run.** A walker's way called unclear, 8 of 135 (run 1 to 7). A rock called a thing to trip on, 5 of 18 (0 to 4). The park's lamp post called odd, 2 of 32 (0 or 1). A figure at the pond's edge, 7 of 32 (0 to 6), counted as v0.85's analyst counted it. Each is read below.

Four more row parts are at the top of their run (`tpdb_work/v086/row_tops.py`): the dog said plainly to stop the water (1 of 5), the heavy man's hands on his handle (5 of 5), the barrow said only to be pushed (5 of 5), and the kite's string (6 of 10), which is there by this analyst's wider line (read below).

Eight out of range is more than in v0.83, v0.84 or v0.85, and about what v0.77 to v0.81 had. Each is by one picture, and the scorers' odd spots a picture are level with v0.85's. With the app's standing instructions changed for the readers and for the analyst, these records cannot say whether the readers remarked a little more, the analyst counted a little more, or it is chance.

**The branch.** R8d is 5 of 19 (v0.85: 2; v0.84: 0; v0.83 and v0.81: 3; v0.82: 9), one short of the six that would start a drawing test, and 2 of 12 on the set's same pixels (v0.85 and v0.84: 0).
- Three are new pictures, and each offers a second reading of the branch as something flat and made: a ball that "could also be read as a ball resting on a little platform or a birdhouse ledge, but it looks like a branch" (38); a fish on what "looks like a straight branch or a little plank sticking out of the tree's leaves; I could not tell which" (41); a fish that "could be read as lying on a branch, or as sitting on a small flat shelf/plank attached to the tree" (101).
- Two are set pictures, and the analyst marked both as borderline. One reader says it and excuses it in the same sentence: "The beach ball sits on a single thin branch poking out of the leafy crown — slightly odd-looking, but reads as "stuck in the tree"." (3). The other describes the branch and calls it neither a stick nor a shelf: "The branch holding the ball sticks straight out to the right of the leaves, so the ball looks like it is sitting on the edge of the tree rather than tangled deep inside it" (106).
- One more set picture's remark is about the ball and not the branch, and was not counted: "it reads as stuck rather than floating, but it is drawn quite cleanly on top of the foliage." (121).

So it is 5 as the analyst counted and 3 without the two it marked borderline; nothing else in the files would make it 6. The same two set pictures drew a remark of this kind in v0.81 and v0.82 (the first) and in v0.83 (the second), and none in v0.84 or v0.85 (`tpdb_work/v086/branch_set.py`). The branch is drawn as before: a short straight brown bar across an opening in the leaves, with a small curved line at one end. What the three new readers offer is the bar read as a plank or a shelf. The curved line, which the yardstick's drawing test would take out or join to the leaves, is named by no reader this time. Every item of all 19 pictures has full marks.

**The bush.** No reader says that a bush floats, hovers or has no shadow, and the one word rule finds no file (`tpdb_work/v086/rows_alike2.py`). One reader remarks on a bush in another way: "The bush sits exactly behind the bench so that it looks almost like it is growing out of the back of the bench; it is most likely just behind it." (120). In v0.82 two readers said a bush floats, in 14 pictures; no reader of any other test has.

**The swing.** P3 is 2 of 5. One is the set's swing: "The swing ropes hang straight down even though motion lines suggest the swing is moving; it could be read as swinging gently or just sitting still." (99). The other is a new picture, and it is about the child more than the ropes: "the child sits upright and centred, so it could also be read as the swing just being still with a little wobble." (83). A third reader, of a new picture, hedges the lines only, and the analyst listed it as unsure: "The motion lines under the swinging child are short and could also be read as the swing just coming to rest." (34). No reader says it and excuses it this time. So on the four new swing pictures it is 1 as the analyst counted, and 2 with the hedge (v0.85: 1 of 4, and 2 with one who excused it). The child's shadow (M1) and a child said to float (L9): 0 of 5 each.

**The man in red's mark** is his small moustache, the mark that makes him a grown man. It is named plainly in 11 files ("a man with a moustache in a red T-shirt and blue trousers", 64) and doubted in 3 ("The seated man's face has a small dark mark that reads as a moustache; it could also be just his mouth drawn darkly.", 21). That is 14 of his 27 pictures (v0.85: 11 of 30; v0.84: 3 of 25; v0.83: 5 of 25; v0.81: 5 of 32; v0.82: 24 of 27). By one word rule on the set's pixels, a moustache is named or doubted in 4 of his 8 pictures (v0.85: 4; v0.84 and v0.83: 1; v0.72 to v0.81: 0 to 5; v0.82: 7). A boy or a young man is the first word for him in 3 (v0.85: 4; 0 to 9 from v0.72). All three parts are inside their runs. The mark is named more often than in v0.85, by readers who thought half as long, so v0.85's guess that longer thinking finds the mark is not borne out.

**The dog on the hose.** One reader says plainly that it stops the water ("The reason is in the middle of the lawn: a white dog with brown spots is standing on the hose", 95), and four say it with a hedge ("probably what is blocking the water", 49), as in v0.83 and v0.84. The bulge was given another idea in 2 of 5 ("alternatively the bulge might just be the drawing style of the hose", 95); three more name the bulge as the sign of the blockage.

**The pointer.** No reader is counted. Four of the five raise another target and rule it out in the same breath: "pointing out something in the sky; the only thing in that direction is the dark clouds" (39); "or at something else in the sky; nothing else is visible up there" (92, a set picture); "A second reading is that she is pointing at something in the sky such as a bird, but no bird is visible" (109); "nothing else is visible up there, so the clouds seem most likely" (124). The analysts of v0.83, v0.84 and v0.85 listed remarks of this kind apart too. The three readers that v0.85's analyst counted left another target open (one wrote of "something in the sky I cannot see"), and no reader of this test does. Every item of the five pictures has full marks.

**The runner.** Two of five readers say the runner heads toward something, each with a hedge: "but it could be read at a glance as running towards the flower bed." (21, a set picture); "heading in the direction of the picnic and the woman." (103). v0.85 had two and v0.84 three. No runner is said to be at the picture's edge (v0.85: 2).

**A walker's way.** Eight readers call a walker's direction unclear (v0.85: 6; v0.84: 5; run 1 to 7). Three give the same reason, that the feet "point in opposite directions" (23, 100, 112): "her face looks left, but her feet point in opposite directions (back foot to the left, front foot to the right)" (23). One is a set picture (40). The walkers are drawn as before.

**The rock.** In five new park pictures, by four readers, the park's grey rock is said to be something one could trip over (v0.85: 0 of 9; v0.84: 1 of 13; run 0 to 4): "The rock right in front of the blanket could be just scenery, or something that could be tripped over" (50); "so if she steps forward while looking at her ice cream she could trip over it." (108). None of the five pictures has the tripping event; the rock is part of the park. One more calls it "just scenery" (85). Two of the five are one reader's (107, 111).

**The lamp post.** Two readers of new parks: "The lamp post stands alone in the open grass, not beside the path; slightly odd placement but not impossible." (14); "The lamp post is very tall compared with the trees and stands right at the back edge of the pond; it is not floating, its base sits on the grass." (103). A third says it is very tall and adds that this "is just how it is drawn" (117); the analyst listed it apart. The set's park with the runner, whose reader called the lamp post very tall in v0.85 and in v0.84, has no such remark this time.

**The pond's edge.** N7 is 7 of 32. As in v0.85, the analyst counted every figure a reader places at the edge. Three are plain: "stands at the edge of the pond holding a paper bag" (9). One calls the place close: "The man stands very close to the pond's right-hand rim; he appears to be on the grass, not in the water, but it is a close placement." (2). None says that feet are on or past the rim.

**The kite's string.** P2 is 6 of 10, where v0.85's and v0.84's analysts had 0 and v0.83's had 5. This analyst counted four slack loops named plainly ("with slack looping on the ground by his feet", 8; also 27, 116 and 133), a string whose place by the fence is called hard to tell ("it is hard to tell exactly where the string goes relative to the fence", 10) and a string said to pass "fairly close to the balloon child" (82). v0.83's analyst counted slack loops only, and listed apart a string said to pass close to a child on the same set picture as this test's 82. v0.84's and v0.85's analysts listed the loops apart, as explained by the readers themselves. So three analysts drew this row's line in three places. By one word rule, with no analyst in it, a slack or looped string is named in 5 of the 10 kite pictures in each of the six tests from v0.81 to v0.86, and in 4 of the set's 5 each time, the same four set pictures (`tpdb_work/v086/p2_loops.py`; the sentences are in `p2_loops_show.log`). On the set the analyst's count is 5 of 5. No reader calls a string a drawing fault.

**The pan's water.** Four of five readers call it a lot for a pan (v0.85, v0.84 and v0.83: 1; run 1 to 5): "The water coming out of the pan is a lot (a full stream) for a shallow frying pan." (1). All four have full marks on the contradiction, and the scorers flagged none of the event's 15 items (v0.85: 4).

**The seesaw.** On the heavy man's seesaw all five readers say he holds his handle (S a, 5 of 5). The girl is said to be stuck plainly in four ("the girl is stuck high up on the left-hand end", 132) and with a hedge in one ("Because he is much heavier, she seems stuck up high.", 84). All new pictures; the set has no heavy man's seesaw. The empty seesaw of the one playground that has it (57) is named, with its handles; its seats are called "yellow ends", and its reader writes that "its tilt is normal for an empty seesaw, so it does not look wrong."

**The seeds.** No reader is counted for seeds said to fall on a bird (0 of 7; v0.85: 1 of 5, the first in any test). One writes of "a dotted trail falling from the man's hand to the birds on the ground" (107); the analyst listed it as unsure. The row is back in its run.

## The rows that jumped before, read again

v0.72's list asked for the rows that jumped in its test to be read again. v0.73 to v0.77 read them on the same pixels; v0.78 to v0.86 read the set's pixels again and new pictures for the rest, so their columns are not the same pictures as the others, nor as each other. v0.82's column is by readers who worked differently, v0.85's by readers who thought longer, and v0.86's by readers under a newer app.

| Row | v0.79 | v0.80 | v0.81 | v0.82 | v0.83 | v0.84 | v0.85 | v0.86 |
|---|---|---|---|---|---|---|---|---|
| The man in red: a moustache plainly or the mark doubted (R8b a and b, files; his picture as the waver left out) | 7 | 12 | 5 | 24 | 5 | 3 | 11 | 14 |
| The pointer said to point at another thing (P8) | 4 of 5 | 1 of 5 | 1 of 5 | 5 of 5 | 1 of 5 | 1 of 5 | 3 of 5 | 0 of 5 (4 raised and ruled out) |
| The pan's water called odd (N2) | 1 of 5 | 4 of 5 | 3 of 5 | 3 of 5 | 1 of 5 | 1 of 5 | 1 of 5 | 4 of 5 |
| The lines under the swing read as something else (L10) | 3 of 5 | 0 of 6 | 3 of 5 | 0 of 5 | 1 of 5 | 1 of 5 | 0 of 5 | 1 of 5 |
| The swing hanging straight down though said to move (P3) | 0 of 5 | 3 of 6 | 2 of 5 | 1 of 5 (2 with the crooked ropes) | 1 of 5 | 2 of 5 | 1 of 5 (3 with the two who excuse it at once) | 2 of 5 |
| A kite's string called odd, by each test's analyst (P2); from v0.81 also a slack loop named, by one word rule | 5 of 10 | 2 of 10 | 6 of 10; rule 5 | 2 of 10; rule 5 | 5 of 10; rule 5 | 0 of 10; rule 5 | 0 of 10; rule 5 | 6 of 10; rule 5 |
| The branch under a thing in a tree odd (R8d) | 2 of 19 | 8 of 19 | 3 of 19 | 9 of 19 | 3 of 19 | 0 of 19 | 2 of 19 | 5 of 19 |
| The park's lamp post called odd (N3) | 0 of 28 | 1 of 30 | 0 of 33 | 0 of 30 | 1 of 34 | 1 of 31 | 1 of 28 | 2 of 32 |

v0.72's to v0.78's columns are in `flaws_v085.md`, `flaws_v084.md`, `flaws_v083.md` and `flaws_v082.md`.

Some more of the readers' words:

- The can's water (P6; 48): "A second reading is that it is a jet of water spraying up from somewhere near the flower bed (like a sprinkler or hose) that happens to start right at the can"
- The wind (R8e; 107): "Only the hat and a few leaves show the wind; the trees, the elderly woman's hair/skirt and the dog's ears are not visibly blown, which is a little inconsistent with a gust strong enough to take a hat."
- The goat's rope (R5a; 68): "The rope from the goat to the stake is fairly short and curls oddly"
- Washing (R3a; 37): "The man could be either hanging the washing up or taking it down"

## The list for v0.87

A row's count in one final test is weak evidence. v0.86's readers worked as v0.83's and v0.84's did, under a newer app, and eight row parts are out of their run by one picture each. So the list keeps the two yardsticks, and it leans again on whether the readers work alike and now also on what the app sends them.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The readers themselves, the setting they run at, and the app | 2.8 seconds of thinking a picture at xhigh (v0.85: 5.6; v0.84: 3.3; v0.83: 2.8; v0.82: 0.3); every helper at xhigh, read back from its record; the app 2.1.352 with other standing instructions (v0.82 to v0.85: 2.1.347) | **First of all:** start every reader, scorer, analyst and other helper with the effort setting given on its own start (xhigh), and read it back from the first readers' records before the others start. Note the app's version, and run `reader_sent_diff.py` against a v0.86 reader. When the readers are back, run `reader_table.py`. If they work as v0.83's, v0.84's and v0.86's did, compare v0.87 with v0.86 and v0.85. If they work as v0.82's did, set v0.87 apart with v0.82 |
| R2 | The branch under a thing in a tree | Called odd in 5 of 19 (v0.85: 2; v0.84: 0; v0.83: 3; v0.82: 9); 2 of 12 on the set's same pixels, both borderline; three new pictures offer a plank, a shelf or a ledge; full marks | **One short of the yardstick.** Tested in v0.68 and v0.70 and not taken. Leave; count it again. **Yardstick, kept: if it is 6 or more of 19, test a new drawing.** Three of this test's five offer a plank, a shelf or a ledge as a second reading, each with a hedge. If a test comes, it could also try a branch that reads less like a board, beside the curved line taken out or joined to the leaves |
| R3 | The bush with a round bottom and no shadow, said to float | No reader (v0.85, v0.84 and v0.83: none; v0.82: two readers, 14 pictures) | True of the drawing, but said in one test only. Leave. **Yardstick, kept: if three or more readers say it, test a bush with a flat bottom and a shadow** |
| R4 | The swing said to hang straight down, or to be still, though the lines show it moving | 2 of 5 (99, the set's; 83, new); one more hedges the lines only (34, new). On new swing pictures 3 of 4, 0 of 4, 2 of 5, 1 of 4, 0 of 4, 1 of 4, 2 of 4, 1 of 4 and 1 of 4 in nine tests (2 of 4 this time with the hedge) | Short of the yardstick (3 or more of the new swing pictures). Leave; count it again, and count apart the readers who hedge the lines only or excuse it |
| R5 | The man in red's mark, and the word for him | Moustache plainly 11, doubted 3, in 14 of 27 pictures (v0.85: 11 of 30; v0.84: 3 of 25); a boy or young man first in 3 | In their runs, and up again though these readers thought half as long as v0.85's. Read as meant. Leave; count it again |
| R6 | The hose's bulge under the dog | The water stopped plainly in 1 of 5, with a hedge in 4; the bulge given another idea in 2 | As in v0.84 and v0.83. Read as meant. Leave |
| R7 | The pointer's target | No reader leaves another target open (v0.85: 3 of 5); four raise one and rule it out, listed apart as in v0.83 to v0.85 | Full marks in every test. Leave; count it again |
| R8 | A runner said to head toward a thing or a figure in the way | 2 of 5, each with a hedge (v0.85: 2; v0.84: 3); no runner at the picture's edge (2) | In its run. Full marks. Leave; count it again |
| R9 | A walker's way called unclear | 8 of 135 (v0.85: 6; v0.84: 5; run 1 to 7); three say the feet point in opposite directions | One over its run. The walkers are drawn as before. Leave; count it again, and count apart the readers who name the feet |
| R10 | The park's rock called a thing to trip on | 5 of 18 new park pictures, by four readers (v0.85: 0 of 9; v0.84: 1 of 13; run 0 to 4) | One over its run. The rock is part of the park and no tripping is planned in these pictures. Leave; count it again. If it is 5 or more again, look at where the rock sits beside the walkers |
| R11 | The park's lamp post called odd | 2 of 32 (v0.85, v0.84 and v0.83: 1); one more says it is very tall and excuses it | One over its run. Leave; count it again |
| R12 | A figure at the pond's edge | 7 of 32 (v0.85: 6; v0.84: 3), counted wherever a reader places a figure at the edge; one calls the place close | One over its run, by the analysts' way of counting since v0.84. No one says feet are on or past the rim. Leave; count it again, and count apart the plain "stands at the edge" |
| R13 | The item with half marks: "The duck has come to eat the bread" (8, a set picture) | One half mark and two "near" in this test, four "near" in v0.85; the readers say where the duck swims and not why | The event passes (0.97). The drawing is read as meant. Leave; a note for the pilot's scoring: a reader who says the duck swims to the bread has seen the event |
| R14 | Seeds said to fall to the bird | 0 of 7 (v0.85: 1 of 5); one unsure | Back in its run. Leave |
| R15 | The sitter on nothing | Another posture only under unsure in 2 of 5 (1); flagged in 1 of 15 items (3); full marks | The sitter's pose was tested in v0.64 and not taken. Leave |
| R16 | Event types still flagged often: water going up from a can, the heavy man's seesaw, the hose blocked by a dog | 7 of 15 items (6), 8 of 15 (6), 8 of 20 (7) | Full marks. 21 of the 23 flags are another reading offered only in the unsure section; one is in the main text (63) and one rests on a near word (95). The floating box is down (4 of 15; 7). Leave; count it again |
| R17 | v0.85's two half marks: the bird that steals a sandwich and the square wheel | Neither came again: full marks in both | Done for now. Leave |
| R18 | The pan's water called odd | 4 of 5 (v0.85: 1) | In its run (1 to 5). Full marks. The pan's narrower sheet was tested in v0.66 and not taken. Leave; count it again |
| R19 | The kite's string | 6 of 10 as this analyst counted (four slack loops, a string by the fence and one close to a child); 0 as v0.85's and v0.84's counted, 5 as v0.83's; a slack loop named in 5 of 10 by one word rule in each test from v0.81 | No reader calls it a fault. The string was tested in v0.68 and not taken. Leave; say in the brief whether a slack loop named plainly counts, and run `p2_loops.py` beside the analyst |
| R20 | A thing of the setting missed | None (v0.85: none) | Done for now. Leave |
| R21 | Still open, tested earlier and not taken: the branch's fork (v0.70); the runner's last try and the pond's end (v0.69); the duck's level body, the kite's string, the slide's seat (v0.68); the barrow's pushing pose, the opening in the leaves (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the paint tin (v0.64); the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up |
| R22 | An action and its reverse: planting or pulling up (pulling up offered in 2 of 5; 2 of 5 in v0.85), hanging washing up or taking it down (1 of 5; 0 of 5), pushing a barrow or pulling it (pulling as the main reading in 0 of 5; 0 of 5) | | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |

Smaller oddities, one to three pictures each, all at things drawn as before:
- **Pictures with a goat:** a goat tethered in a park (27, 68); a goat small enough to be taken for a sheep or a kid (117); a rope that is short and curls (68).
- **Other animals:** a duck's body colouring (8); a bird large beside the sandwich (126); a small bird on top of the floating box (4); a dog's face read as grinning or tense (2); paw prints that pass under a bench (110).
- **Figures and where they look:** a girl on the slide who looks back up it (15); a picnicking man whose head and body point different ways (18); a man whose face is turned so that his look is unclear (127); a reading man who looks cross (6).
- **Water and hoses:** a hose that loops round the flower bed (11) or rises stiffly to the hand (19); water going up that seems to start in the flower bed (63) or reads as a stick or a wire (69); a can held the wrong way round (48); a stiff fan of drops from a can (120); a fishing line short for its rod (104); fishing in a small ornamental pond (103).
- **Sizes and places:** a swing frame large, tall or narrow for the garden (62, 63, 83); a swing seat low and short for its frame (23, 73); a woman large beside the swing set (102); a bench crowded against the door step (70); a boy with a kite right against the fence (1); a ball level with the fence rails, small and easy to miss (5); a tree behind the fence beside a house in front of it (10); a girl a little above the slide's chute (98); a woman in front of the pond and not at its bank (134).
- **Wind:** the wind's direction unclear from the lines (59, 81); an empty swing seat pushed sideways (81); a hat blown off where nothing else moves (107, 111).
- **Scene choices and marks:** dry brown leaves in a summer garden (31, 102); a spare watering can behind the woman who waters with a pan (80); a red-and-white cup like the paint tin beside it (6); a roller beside the birdhouse pole (6); a bottle like a wine bottle in a child's picnic basket (118); a bush right behind a bench (120); a kite's string close past a boy's leg (116).

**For the way the test is run.** This is the ninth test running on pictures that no reader had seen. On v0.86's 114 new pictures all 1,162 things have full marks (v0.85's 104: 1,059 of 1,060), and each of the event types they carry passes with the set. All 64 event types have passed in every test since v0.72, so the pass mark can no longer show a small gain or loss; the remarks can, but only between tests whose readers work alike, and this test shows that the app's own instructions to a helper can change between two tests without anyone choosing it. If v0.87 is run like this one, with the set kept and fresh probes again (seeds from 132000; 132000 to 137999 hold one earlier name, s134299), it will show whether the branch stays near its yardstick and whether the four rows that went one over their run come back.

## Notes on the keys and the scoring

- **K1. One picture at a time.** All seventeen readers opened a picture, wrote its file and only then opened the next. One (reader 1) went back to its second file after it had written all eight: it mended a typing slip ("raks up" became "rakes up") and took out a line of its own that pointed at the slip. No reading changed (v0.85 and v0.84: one reader changed one file once; v0.83: none). Each reader opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v086/screen_readers_check.py`, `screen_desc_check.py`). Descriptions run 327 to 890 words, 554 on average.
- **K2. The clouds were counted before the scores were read.** All 119 pictures with the item name the clouds (a word count).
- **K3. The scorers kept to their own files.** Each ran one or two short commands that checked its own scores against its own key, or looked at its own summary; one (the first) wrote its check as a small script in the session's scratch folder, outside the repository, and ran it on its own scores. One (the fifth) reworded one sentence of its own summary once. None opened a picture, the key map or another scorer's file (`tpdb_work/v086/screen_scorers_check.py`, given each scorer as letter=id; each command read by hand).
- **K4. All readers, scorers and the analyst were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record, each at xhigh on every line. The session that started them ran on Claude Fable 5.2 (`claude-fable-5-2`), as v0.85's did.
- **K5. New keys for the new pictures.** The set's 21 keys are v0.85's, item for item, under new numbers (all 21 changed number from v0.85). The 114 new probes have their keys from their own records. The five scorers' ranges are 1 to 27, 28 to 54, 55 to 81, 82 to 108 and 109 to 135.
- **K6. Another deal.** `make_readers.py 17 --spread --seed 86` gave 17 readers, sixteen with eight pictures and one with seven; every picture was dealt once. No reader holds a v0.85 bundle. One of the 427 pairs of pictures that one reader held in v0.85 is held by one reader again, two set pictures; the deal was left as made. `deal_check.py`: no event over half; the largest share is 2 of 5.
- **K7. The analyst's lines, and its notes.** This analyst counted every figure a reader places at the pond's edge (N7), as v0.85's and v0.84's did. For the kite's string (P2) it counted four slack loops named plainly (8, 27, 116, 133), a string whose place by the fence is called hard to tell (10) and a string said to pass close to a child (82); v0.83's analyst counted slack loops only, and v0.84's and v0.85's listed them apart. It listed apart, and did not count, four pointers whose reader raises another target and rules it out (39, 92, 109, 124), as the analysts of v0.83, v0.84 and v0.85 did with such remarks. It counted two branches it marked as borderline (3, 106) and did not count a ball "drawn quite cleanly on top of the foliage" (121). It counted for a thing standing oddly near a runner the planned ladder that leans on nothing (28), marked unsure. It counted a can held "low down beside the flowers" (69) and a hose under the dog called "pinched/flattened" (49), both marked unsure. It listed apart a lamp post called very tall and excused (117), a rock said not to be in the walker's path (87) and a wind remark called "cartoon-normal" (111). It kept running notes, five pictures at a time, in a file in the session's scratch folder, written by 27 shell commands, and checked its own table with one more; the analysts of v0.84 and v0.85 ran no command. Every command was read by hand: none opens, lists or searches any file but its own notes and its own table. The notes are kept as `tpdb_work/v086/analyst_notes.txt`.
- **K8. How the readers ran is part of the check.** `reader_table.py` prints one row a test from the readers' own records: the app's version, the effort setting, the thinking steps, thinking time and output a picture, and the same for the scorers (`tpdb_work/v086/reader_table.log`). `reader_env.py` adds the picture sizes as delivered, and `reader_sent_diff.py` sets side by side what a reader of two tests was sent before its first answer. `first_note.py` prints the note each helper had ahead of its prompt. They were run before any count was compared with an earlier test. This time they showed the app's new version and its new standing instructions. The first `reader_sent_diff.log` stopped partway, at a character the console could not print, and this release's audit found it; the script was run again in full (`python -I -X utf8`), and what it shows beyond the standing instructions and the tool texts is listed under "What a reader was sent".
- **K9. The scorers' prompts.** Three scorers were started once every description in their ranges was written (133 files), and the other two once all 135 were. All five got their prompt whole, the file's last line break included (`tpdb_work/v086/prompt_given_scorers.log`).
- **K10. A habit of the readers, counted by one written rule.** The files in which "nothing" is followed in its sentence by "float" or "pass through" are 81 of 135 (60%; v0.85: 64 of 125, 51%; v0.84: 58 of 120, 48%; v0.83: 72 of 134, 54%; v0.81: 89 of 143, 62%; v0.82: 15 of 128, 12%; `tpdb_work/v086/habit.py`). v0.86's readers have the habit of the tests around them.

## The set, the planner and the library

- **Like for like.** v0.85's set was built again under placement revision 80, which places and draws as 79 (`tools/cycle/carry_over.py`): all 21 are the same to the pixel.
- **New probes.** v0.85's 104 probes were set aside. `tools/cycle/probes.py 5 126000` and `tools/cycle/probe_angle.py` (first seed from `TPDB_SEED0`, 126400) built the first round; `probes.py 5 126100` filled the rest but for the hat in the wind, which was in two pictures of the five it needs; `tools/cycle/more_probes.py` built three more with it (first seeds 126600 and 126800). 114 in all: 67 garden, 26 park and 21 playground. With the set, every event type is in at least five pictures and every animal angle in at least two. No new probe has the name of any picture of an earlier release (2,215 names; `tpdb_work/v086/names_check.py`). All 114 were looked at before the test, four to a sheet.
- **The cast.** Builder 0.68.0, v0.85's cast: `out086`, `lib086` and `gallery086` start as v0.85's files, checked file by file. The library keeps 433 variants, all valid (42 that the new probes use came in, 40 that only v0.85's probes used went out), and the gallery 194.
- **The planner's numbers were left as they are.** The calibration is v0.85's to the byte (none of the 252 values that `calib_cmp.py` compares moved).
- `verify_all` and `verify_probes` rebuild all 135 pictures exactly: 21 and 114.
