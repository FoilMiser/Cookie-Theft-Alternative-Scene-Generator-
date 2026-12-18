# v0.85: what the final blind test found (the work list for v0.86)

Sixteen readers described 125 pictures: the set's 21 and 104 probes (test pictures). The set's 21 are v0.84's, to the pixel. The 104 probes are new: built for this test on new seeds, under names that no earlier set picture or probe had, so no reader of any test had seen them. Five scorers marked the descriptions. The readers' and the scorers' instructions are v0.84's, word for word but the folder, the count and the pictures dealt. Nothing was mended after the test, and no description that was scored was read again.

Nothing was drawn. v0.84's list met neither of its two yardsticks for a drawing test, and it asked first how this test's readers would work. So v0.84's 99 probes were set aside and 104 were built afresh, with every event type in at least five pictures and every animal angle in at least two. The set stays, so its 21 pictures are read a sixteenth time on the same pixels (unchanged since v0.70) and the rest for the first time.

**Six bundles were read twice, and only the second reading counts.** This test's session ran on Claude Fable 5.2, where the sessions of the seventeen tests before it (v0.68 to v0.84) ran on Opus 5.5; the readers, the scorers and the analyst are Claude Opus 5.5, as before. Under a Fable session an Opus helper that is started with no effort value of its own runs at "medium", not at the session's "xhigh": the first six readers ran so. (The audit of this release found that the same had happened, unseen, in nineteen earlier tests; see "The earlier tests read at medium" below.) It was found from their own records after six readers (48 pictures), before any description was scored. The other ten were held and Sam was asked; on Sam's word ("Yes, use xhigh") the setting was put on every helper, and all sixteen bundles were read by sixteen new readers at xhigh. The six medium readers' 48 descriptions were set aside unscored and are kept with the records (`vision/v085/first_six_medium/`). Every count below is from the sixteen readers at xhigh.

## In short

- **Full marks on all but two items: 1,349 of 1,351.** Both have half marks, and neither is a miss: in each the reader gives the meant reading only in the unsure section, beside another one. One is on a set picture, "The bird is stealing the sandwich while the man is busy reading" (6): "it might be stealing the man's sandwich while he reads (he doesn't seem to notice), or the sandwich might just be lying there". The other is on a new probe, "The wheelbarrow has square wheels, so it could not roll" (15): "it looks like a square wheel (or a wheel seen from an odd angle)". The 104 new probes have 1,059 of 1,060 (v0.84's new probes: 1,008 of 1,009), and the set 290 of 291 (291). All 64 event types pass, 62 at 1.00, the bird that steals a sandwich at 0.98 and the square wheel at 0.97. All 19 pairs of animal event and angle pass, 18 at 1.00.
- **The readers worked as v0.84's and v0.83's did in kind, but they thought longer.** They took 1.14 thinking steps a picture (v0.84: 1.13; v0.82: 0.48) and spent 5.6 seconds thinking on it (v0.84: 3.3; v0.83: 2.8; v0.70 to v0.81: 2.9 to 3.8; v0.82: 0.3), and wrote 602 words a description (565). So, as v0.84's list asked, v0.85 is compared with v0.84 and v0.83, and v0.82 is set apart. The longer thinking is a caution on every count below: these readers thought longer than those of any test from v0.64 to v0.84.
- **The remarks are a little up, inside the run.** The scorers logged 59 odd spots, 0.47 a picture (v0.84: 0.40; v0.83: 0.46; v0.81: 0.41; v0.82: 1.29); 13 on the set's same pixels (v0.84 and v0.83: 9; v0.81: 11; v0.82: 28). One row part of the analyst's table is out of the run of v0.72 to v0.84: seeds said to fall "to the bird", in 1 of 5 (none in any test before). It is one reader's remark on how the seeds are drawn.
- **The scorers flagged fewer doubts.** 97 "unsure" flags, 7.2 per 100 items (v0.84: 9.4; v0.83: 6.6; v0.81: 8.8). With the judgement calls halved, the gate keeps 47 of 64 (v0.84: 47; v0.83: 51; v0.81: 43).
- **The set's rows agree closely with v0.84's:** 42 of 52 row parts the same, 8 by one picture, 1 by two and 1 by three. The one by three is a figure said to stand at the pond's edge (0, then 3 of 6), which this analyst counted wherever a reader places a figure "at the edge"; none of the three calls it odd.
- **Neither yardstick is met, so nothing is drawn for v0.86.** The branch under a thing in a tree is called odd in 2 of 19 (6 would start a test; v0.84: 0; v0.83 and v0.81: 3). No reader says a bush floats (3 would). The swing is said to hang straight though it moves in 1 of the 4 new swing pictures (3 would; 2 with one more reader who says it and excuses it at once).

## The readers worked as v0.84's did, and thought longer

v0.82's readers spent far less time thinking than those of v0.68 to v0.81, and v0.83's and v0.84's were back near them. The first thing v0.84's list asked was to set v0.85's readers beside them (`tpdb_work/v082/reader_table.py`, `reader_env.py`, and `reader_sent_diff.py` as ported to v0.85).

| For each picture | v0.70 to v0.81 (twelve tests) | v0.82 | v0.83 | v0.84 | v0.85 | v0.85's first six, at medium (set aside) |
|---|---|---|---|---|---|---|
| Thinking steps | 1.11 to 1.14 | 0.48 | 1.09 | 1.13 | 1.14 | 0.48 |
| Seconds spent thinking | 2.9 to 3.8 | 0.3 | 2.8 | 3.3 | 5.6 | 0.3 |
| Words written, thinking included (counted in tokens) | 1,524 to 1,625 | 1,296 | 1,488 | 1,626 | 1,918 | 1,038 |
| Words in a description | 542 (v0.81) | 566 | 521 | 565 | 602 | 402 |
| The effort setting | xhigh | xhigh | xhigh | xhigh | xhigh | medium |
| The app that runs the readers | 2.1.345 | 2.1.347 | 2.1.347 | 2.1.347 | 2.1.347 | 2.1.347 |
| The model that ran the session | Opus 5.5 | Opus 5.5 | Opus 5.5 | Opus 5.5 | Fable 5.2 | Fable 5.2 |

v0.85's readers took as many thinking steps as every test's from v0.68 to v0.84 but v0.82's. They spent about 1.7 times v0.84's thinking time and wrote about 7% more words in a description. Reader by reader the two tests overlap: v0.85's sixteen spent 3.3 to 8.9 seconds a picture (the middle one 5.6), v0.84's fifteen 2.1 to 4.6 (3.1) (`tpdb_work/v085/per_reader.log`). **The scorers** took 6.8 thinking steps each and wrote 63,064 tokens over 334 seconds of thinking (v0.79 to v0.81: 6.8 to 7.0, 55,943 to 60,996 and 288 to 313; v0.82: 3.0, 34,760 and 128; v0.83: 7.0, 62,039 and 331; v0.84: 5.8, 53,343 and 266). **The analyst** wrote 89,321 tokens over 522 seconds of thinking, in 28 steps (v0.79 to v0.81: 80,635 to 92,880 over 489 to 541, in 23 to 38; v0.82: 48,631 over 214, in 10; v0.83: 87,100 over 503, in 49; v0.84: 84,055 over 497, in 23).

**The six readers at medium.** They took 0.48 thinking steps and 0.3 seconds a picture, as v0.82's readers did, and wrote 402 words a description, a quarter to a third fewer than the readers of v0.81 to v0.85 (521 to 602), v0.82's included. The same 48 pictures have 605 words each from the readers at xhigh. So a reader at medium is another kind of reader than v0.82's: v0.82's records say xhigh on every line, and they wrote as much as the others.

**The earlier tests read at medium, found by this release's audit.** The first draft of this file called v0.85 the first test whose session ran on Fable 5.2. The audit set that against the sessions' own records, and it is not so (`tpdb_work/v085/older_readers.py` and `older_readers.log`: every blind reader in every session's records, found by the pictures named in its prompt; `words_by_test.log`). The sessions of v0.45 to v0.59 and of v0.64 to v0.67 ran on Fable 5.2 at xhigh, and every reader of those nineteen tests ran at medium. It was not seen then: no findings file or README of those releases names the readers' setting. The sessions of v0.24 to v0.44, v0.60 to v0.63 and v0.68 to v0.84 ran on Opus 5.5, and their readers ran at xhigh. So in every test on record, an Opus reader that a Fable session started with no effort value of its own ran at medium, and one that an Opus session started ran at the session's xhigh. What v0.85 changed is that it was seen, and that the value is now given on each start.

| Tests | The model that ran the session | The readers' setting | Seconds spent thinking, a picture | Words in a description |
|---|---|---|---|---|
| v0.40 to v0.44 | Opus 5.5 | xhigh | 6.3 to 7.9 | 475 to 534 |
| v0.45 to v0.59 (fifteen tests) | Fable 5.2 | medium | 0.8 to 1.6 | 338 to 386 |
| v0.60 to v0.63 | Opus 5.5 | xhigh | 0.2 to 0.9, and 5.9 in v0.63 | 482 to 495 |
| v0.64 to v0.67 (four tests) | Fable 5.2 | medium | 0.3 to 0.6 | 377 to 412 |
| v0.68 to v0.84 (seventeen tests) | Opus 5.5 | xhigh | 2.8 to 3.8, and 0.3 in v0.82 | 521 to 570 |
| v0.85, the six set aside | Fable 5.2 | medium | 0.3 | 402 |
| v0.85, the sixteen counted | Fable 5.2 | xhigh, given on each start | 5.6 | 602 |

Before v0.68 the app was an older one (2.1.309 to 2.1.335) that recorded thinking another way (0.01 to 0.63 steps a picture), so the seconds may not compare exactly with later ones. The instructions also changed in those releases, so the words are no clean measure either; but they step down and up just where the session's model changes (534 to 370 at v0.45, 347 to 482 at v0.60, 488 to 385 at v0.64, 412 to 567 at v0.68).

What follows from it:

- For this test's counts, nothing. Every range in the table of old complaints runs from v0.72, and every test from v0.68 to v0.84 was read at xhigh under an Opus session.
- v0.85's readers did not think longer than any before them. By the same records the readers of sixteen of the twenty tests from v0.25 to v0.44, and of v0.63, spent 5.9 to 9.1 seconds a picture. v0.85's thought longer than those of any test from v0.64 to v0.84.
- A look back to v0.45 to v0.59 or to v0.64 to v0.67 is a look at readers at medium, and a change at v0.45, v0.60, v0.64 or v0.68 in a mark, a doubt or a remark may be the readers and not the drawings.
- v0.82's readers stay unexplained: an Opus session, xhigh in every record, 0.3 seconds a picture, and words like their neighbours'. The readers of v0.60 to v0.62 were alike in that (xhigh under an Opus session, 0.2 to 0.9 seconds, 482 to 495 words), on the older app.

**What it shows, and what it does not.** What a reader of v0.85 was sent is the same as in v0.84 in the standing instructions, the tool texts and the prompt (`tpdb_work/v085/reader_sent_diff.log`: no line of the standing instructions or the tool texts changed, and the prompt differs only in the folder, the count and the pictures), and the pictures reached every reader at 1600 by 1000. Three things differ. The session ran on Fable 5.2. The effort setting was put on each helper's own start, where before it came from the session. And the short note the app puts before each prompt was another one: v0.82's, v0.83's and v0.84's readers had "At this point Claude was answered or interrupted ...", and all sixteen of v0.85's had a copy of Sam's last words to the session, which were "Yes, use xhigh" (`tpdb_work/v085/first_note.log`; the six at medium had "go for v0.85!"). No reader's written text or file mentions the note or the word; their thinking cannot be read in the records. These records cannot say which of the three made the readers think longer.

**What follows from it.**
- The marks compare as before: each item is scored against its own key. A random sample of 34 marks (seed 85), all six marked "near" and all three marked "two" were read by hand against the descriptions, and all rest on the readers' words (`tpdb_work/v085/sample_marks.log`). One full mark is generous: "A girl is stuck up in the air on the seesaw, calling out" has full marks with no flag where the reader wrote that she is "stuck up in the air" with a "surprised or worried" face, and nothing about calling out (24, a new probe). It moves no event type.
- The side counts compare with v0.84, v0.83 and the tests before them, with the caution above: a reader who thinks longer may notice more. Where a count is up from v0.84's, that is one possible reason, and where a count only just meets or misses a yardstick it is said so. v0.82's counts are given beside them, set apart.

## Headline (the 21 pictures of the set)

| | v0.82 (new probes a fifth time; readers who worked differently) | v0.83 (another deal, with new probes a sixth time) | v0.84 (another deal, with new probes a seventh time) | v0.85 (another deal, with new probes an eighth time) |
|---|---|---|---|---|
| Things | 1.00 | 1.00 | 1.00 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences (what is about to happen, and why) | 1.00 | 1.00 | 1.00 | 0.99 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 1.00 | 1.00 | 1.00 | 1.00 |
| Things to find | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 |

The set has 290 of 291 at full marks (v0.84: 291), and its one other item has half marks, so the inferences are at 0.986 and all items at 0.998. Its odd spots are 13 (v0.84 and v0.83: 9; v0.81: 11; v0.82: 28).

**The gate.** 64 of 64 event types pass: 62 at 1.00, the bird that steals a sandwich at 0.98 (one half mark in 24 items, 8 pictures) and the square wheel at 0.97 (one half mark in 15 items, 5 pictures). Every type was read in at least five pictures (58 types in exactly five; v0.84: 57). All 19 pairs of animal event and angle pass, each in at least two pictures: 18 at 1.00, and the bird that steals a sandwich at the three-quarter-front angle at 0.97 (`vision/v085/gate_yaw.json`).

## Two items with half marks

**The bird and the sandwich (6, a set picture).** The key's inference is "The bird is stealing the sandwich while the man is busy reading". The reader writes that "a blue bird at the other end of the bench pecks at a sandwich lying there", and only in the unsure section that "it might be stealing the man's sandwich while he reads (he doesn't seem to notice), or the sandwich might just be lying there". The scorer gave half. The action on the same picture ("A bird is pulling a slice of bread off a sandwich on the bench") has full marks with a "two" flag. In v0.84 and v0.83 this picture's inference had full marks.

**The square wheel (15, a new probe).** The key's contradiction is "The wheelbarrow has square wheels, so it could not roll". The free description and the inventory say only that a boy is "pushing a red wheelbarrow to the right". The unsure section has it: "The wheelbarrow's wheel does not look round: it is drawn as a dark square box with a cross/diagonal lines inside, so it looks like a square wheel (or a wheel seen from an odd angle)." The scorer gave half, and gave "Something is wrong with the wheelbarrow" full marks with a "two" flag. The picture carries three planned events (paint tracks, the square wheel and playing catch), and the wheel is small, dark and low at the front. The other four square-wheel pictures have full marks on every item.

The six items the scorers marked "near": four are one inference, "the duck has come to eat the bread", where the duck swims "towards some pieces of bread floating on the water" (12) or the like and eating is not said (12 and 53, set pictures; 45 and 117); one is a child "as if about to lick" an ice cream for eating it (24); one is "only a drop of water is coming out" for no water (111). The three "two": the two above (6, 15) and a grandmother's ice cream "being eaten or looked at" (40).

The scorers flagged 106 of the 1,351 items (v0.84: 126 of 1,300): 3 "two", 97 "unsure" and 6 "near".

**No thing of the setting was missed.** v0.84's one item under full marks was a tree its reader did not name. Every "There is a tree" item has full marks this time.

**The swing.** "On the swing" has full marks in all five swing pictures (the set's 83 and the new 32, 36, 64 and 101), with no flag. The scorers logged an odd spot at 32, 83 and 101 (the swing hangs straight down though lines show it moving). What the readers said about it is under the old complaints below.

**The clouds.** The clouds were counted before the scores were read: all 109 pictures with the item name the clouds, and no reader has none.

## How many doubts

The scorers mark a full score even when the reader also offered something else. There are three kinds. The set is the same pixels in both tests; the probes are other pictures, so they are compared per 100 things.

| | v0.84 set (291 things) | v0.85 set (the same 291, the same pixels) | v0.84 probes (1,009 things) | v0.85 probes (1,060 new things) |
|---|---|---|---|---|
| Another idea in the main text ("two") | 0 | 1 | 1 (0.1 per 100) | 2 (0.2) |
| Another idea only in the unsure section ("unsure") | 32 | 18 | 90 (8.9) | 79 (7.5) |
| A near word ("near") | 3 | 2 | 0 (0.0) | 4 (0.4) |
| Odd spots logged | 9 | 13 | 39 (0.39 a picture) | 46 (0.44 a picture) |
| Words in a description | 673 | 722 | 542 | 578 |

v0.83's set had 2, 33, 3 and 9 of these, and its probes 3 (0.3), 60 (5.4), 6 (0.5) and 52 (0.46 a picture). v0.81's set had 1, 36, 4 and 11, and its probes 6 (0.5), 94 (7.9), 4 (0.3) and 48 (0.39 a picture). v0.82's set had 0, 22, 1 and 28, and its probes 0, 84 (7.7), 8 (0.7) and 137 (1.28 a picture).

The scorers logged 7 figures by a word outside their names (v0.84: 9): "boy" for the man in red (79, 101) and "boy or young man" for him (69); "girl or young woman" for the woman in purple (70, 81, 120) and "girl" for her (114). One is a set picture (114).

No one called the man in red a woman. By his red shirt, the man in red is in 30 pictures. His readers' first word was man in 24, "Man (or teenage boy)" in 1 (43), "Man / older boy" in 1 (102), boy in 2 (79, 101), "Boy or young man" in 1 (69) and "young man / teenage boy" in 1 (52) (`tools/cycle/who_called.py person.ben "red (t-?shirt|top|shirt)"`, with eight lines where the rule caught another red thing read by hand in the files; v0.84: man in 18 of 25, boy in 3).

The four grown figures that readers sometimes call young were called a girl, a boy, a teen or a child first in 7 of 118 appearances (v0.84 and v0.83: 8 of 114; v0.81: 5 of 120; v0.82: 2 of 117; `tools/cycle/who_cmp.py`): the man in red 3 of 30 (69, 79, 101), the woman in purple 4 of 29 (70, 81, 114, 120), the woman in yellow 0 of 28 and the man in green 0 of 31. One is a set picture (114).

The scorers logged their odd spots: 17, 12, 11, 7 and 12 (59; v0.84: 48 over 120 pictures). The scorers' "unsure" flags: 17 of 280 items, 23 of 262, 20 of 285, 20 of 273 and 17 of 251.

With the judgement calls halved, the gate still passes 64 of 64 with the "two" halved, 47 of 64 with the "two" and the "unsure" halved (v0.84: 47; v0.83: 51; v0.81: 43), and 46 of 64 with all three (46; 51; 42). The eighteen that then fail (under 0.90) are at 0.70 to 0.87. The lowest are the jump and planting flowers, each with 3 of its 5 items halved.

## What moved

**On the same pixels (the set's 21).** Full marks 290 of 291 (291). Items flagged 21 of 291 (v0.84: 35; v0.83: 38). By event the flags moved by five at most: the bird that steals a sandwich 6, then 1 of 12. The rest moved by one or two: the hose blocked by a dog 2, then 0 of 4; the cat stalking a bird 3, then 1 of 6; the dropped ice cream 3, then 1 of 20; playing catch 2, then 0 of 2; the bucket worn as a hat 0, then 2 of 15; the dog begging 0, then 2 of 3.

**On all pictures** (`tpdb_work/v085/flags_cmp.py all`, summed up by `flags_moved.py`; the probes are other pictures). Items flagged 106 of 1,351 (v0.84: 126 of 1,300). Six event types moved by three or more (v0.84, against v0.83: ten).
- Down: the fish in the tree 14, then 4 of 15; the bird that steals a sandwich 11, then 2 of 24; playing catch 7, then 3 of 10; the kite in the tree 4, then 1 of 15.
- Up: the ice cream 0 of 18, then 5 of 26; watering with a pan 1, then 4 of 15.

Every flagged item but the two with half marks has full marks. Three of the five types that v0.84's list named as flagged more often are back down (the fish, playing catch, the bird and the sandwich). The other two stayed where they were: the floating box 7 of 15 (7) and water going up from a can 6 of 15 (7), each time another reading offered only in the unsure section.

## The old complaints, counted by one brief

One analyst read every description of this test with v0.84's brief, word for word but the folder, the count and the picture lists. It has the same rows, R1a to L10, each with the pictures of this test that hold its event (`tpdb_work/v085/mk_oldc85.py` built the lists from the pictures' own records, and first checked that v0.84's lists, built the same way, give v0.84's brief to the letter). Row E, the seesaw that nobody rides, has one picture in this test (50), where the playground's own seesaw stands empty beside other events. The analyst read all 125 files itself and no picture, ran no command and started no other agent (`tpdb_work/v085/analyst_check.log`). The file is `tpdb_work/v085/oldc_v085.md` in the work folder. `oldc_quotes.py` found all 187 of its quotes in the description files they name.

**By name.** The set's pictures have new numbers, so the tables are compared by picture name (`tpdb_work/v085/oldc_byname85.py`, with v0.84, v0.83, v0.81 or v0.82 as the base), the set apart from the probes.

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
| v0.83 against v0.85 | 38 | 8 | 4 | 2 |
| v0.81 against v0.85 | 39 | 8 | 3 | 2 |

The ten that moved, v0.84 to v0.85 (`tpdb_work/v085/set_rows.py`). By one: the hose's bulge given another idea (0, then 1 of 1), a walker's way unclear (1, then 2 of 21, other pictures each time), the man in red's moustache named plainly (1, then 2 of 21), feet said to be above the ground (0, then 1 of 21), the pointer given another target (0, then 1 of 1), the lamp post called odd (0, then 1 of 6), a runner said to head toward a figure in the way (1, then 0 of 1) and a runner's shadow called odd (0, then 1 of 1). By two: the man in red's mark doubted (0, then 2 of 21). By three: a figure at the pond's rim (0, then 3 of 6), which is the analyst's way of counting and is read below (K7).

Five of the ten are one set picture, the park with the runner (109): four went up with it and one down. Its reader this time writes that the runner's shadow "sits a little to the right of and below his feet rather than directly under him, so he may read as slightly lifted off the ground mid-stride", calls the street lamp "very tall" and alone in the open grass, and names the man's moustache. v0.84's reader of the same pixels also called the lamp post "very tall" ("but that is likely just the drawing style"), said neither of the other two, and had the runner head toward a figure, which is the part that went down.

Rows with a count in v0.84 or v0.85, on all pictures of each test (v0.83: 134 pictures; v0.84: 120; v0.85: 125, of which 104 new). The rows that only say what a reader saw as meant are left out, but for a few. v0.82's column is set apart, and the run is v0.72's to v0.84's without v0.82:

| Row | v0.83 | v0.84 | v0.85 | v0.82 (apart) | v0.72 to v0.84 |
|---|---|---|---|---|---|
| The pots' place or height called odd (R1b) | 1 of 34 | 1 of 31 | 0 of 26 | 0 of 31 | 0 or 1 |
| The hose's bulge called unclear or given another idea (R2b) | 4 of 5 | 3 of 5 | 5 of 5 (31, 54, 74, 102, 111) | 2 of 5 | 3 to 5 |
| The dog said to stop the water: plainly, or only with a hedge (R2c) | 1 and 4 | 1 and 4 | 0 and 5 | 5 and 0 | plainly 0 or 1 |
| Washing: hanging up only, or taking down offered (R3a) | 4 and 1 | 3 and 1 | 5 and 0 | 0 and 5 | 1 to 5, and 0 to 4 |
| Planting only, or pulling up offered (R3b) | 5 and 0 | 4 and 1 | 3 and 2 (76, 108) | 3 and 2 | pulling up 0 to 4 |
| A walker's way unclear (R4a) | 7 of 134 | 5 of 120 | 6 of 125 (23, 63, 104, 114, 118, 120) | 0 of 128 | 1 to 7 |
| The goat's rope called odd (R5a) | 0 of 5 | 1 of 6 | 0 of 5 | 1 of 5 | 0 to 3 |
| The rod very long or the fisher's place odd (R6b) | 1 of 5 | 0 of 5 | 1 of 5 (72) | 2 of 5 | 0 to 3 |
| The pram on the grass or beside the path (R7a b) | 1 of 5 | 1 of 5 | 1 of 5 (123) | 3 of 5 | 0 to 2 |
| The pram's place called odd or unclear (R7b) | 1 of 5 | 1 of 5 | 0 of 5 | 2 of 5 | 0 to 2 |
| The sitter given another posture, only in the unsure section (R8a b) | 3 of 5 | 2 of 5 | 1 of 5 (77) | 1 of 5 | 0 to 3 |
| The man in red: a moustache plainly; the mark doubted; a boy, teen or young man first (R8b) | 3, 2, 7 | 3, 0, 5 | 7, 5, 4 | 18, 6, 1 | 3 to 12; 0 to 6; 0 to 9 |
| The branch under a thing in a tree odd (R8d) | 3 of 19 | 0 of 19 | 2 of 19 (29, 66) | 9 of 19 | 0 to 8 |
| The trees, or the clothes, said not to move in the wind (R8e) | 1 of 5 | 0 of 5 | 1 of 5 (49) | 3 of 5 | 0 to 2 |
| Seeds or crumbs said to fall on a bird (R8g) | 0 of 6 | 0 of 5 | 1 of 5 (19) | 0 of 6 | 0 |
| The seesaw's girl stuck: plainly, or with a hedge (S) | 1 and 2 | 2 and 3 | 4 (11, 24, 37, 104) and 1 (91) | 3 and 2 | 1 to 5, and 0 to 3 |
| A kite's string called odd, slack loops included (P2) | 5 of 10 | 0 of 10 (5 as v0.83's analyst counted) | 0 of 10 (5 as v0.83's analyst counted) | 2 of 10 | 0 to 6, by analysts who counted it differently |
| The swing tilted, crooked, or hanging straight down though said to move (P3) | 1 of 5 | 2 of 5 | 1 of 5 (101; 3 with the two who excuse it at once, 32 and 83) | 2 of 5 | 0 to 3 |
| Feet said to be above the ground or the shadow, or a figure said to float (P4) | 0 of 134 | 0 of 120 | 1 of 125 (109) | 3 of 128 | 0 to 6 |
| A watering can's water likened to a hose's jet (P6) | 0 of 10 | 2 of 10 | 1 of 10 (125) | 3 of 10 | 0 to 4 |
| The pointer said to point at another thing, or his target unclear (P8) | 1 of 5 | 1 of 5 | 3 of 5 (35, 114, 122) | 5 of 5 | 1 to 4 |
| Pushing the barrow only, or pulling or dragging as the main reading (N1a a and c) | 4 and 1 | 5 and 0 | 5 and 0 | 5 and 0 | 4 or 5, and 0 or 1 |
| The pan's water called odd (N2) | 1 of 5 | 1 of 5 | 1 of 5 (17) | 3 of 5 | 1 to 5 |
| The park's lamp post called odd (N3) | 1 of 34 | 1 of 31 | 1 of 28 (109) | 0 of 30 | 0 or 1 |
| A runner said to head toward a thing or a figure in the way (N4 b) | 0 of 5 | 3 of 5 | 2 of 5 (19, 65) | 0 of 5 | 0 to 3 |
| A dog and its walker said to go different ways (N5) | 1 of 6 | 0 of 5 | 0 of 5 | 0 of 6 | 0 to 2 |
| Drips said to come from the laundry basket (N6) | 5 of 5 | 4 of 5 | 5 of 5 | 5 of 5 | 3 to 5 |
| Feet at or past the pond's rim, or a figure placed at its edge (N7) | 0 of 34 | 3 of 31 | 6 of 28 (12, 45, 53, 56, 78, 80) | 0 of 30 | 0 to 6 |
| A rock called a thing to trip on (M2) | 0 of 17 | 1 of 13 | 0 of 9 | 1 of 15 | 0 to 4 |
| A runner said to be at, or leaving, the picture's edge (M3 b) | 0 of 5 | 0 of 5 | 2 of 5 (19, 84) | 0 of 5 | 0 to 2 |
| A duck tipped, or its body odd (L3) | 0 of 10 | 1 of 10 | 0 of 10 | 0 of 10 | 0 to 2 |
| The kneeler's back leg called odd (L5) | 1 of 5 | 1 of 5 | 0 of 5 | 0 of 5 | 0 or 1 |
| A runner said to be in the air, or his shadow called odd (L6) | 0 of 5 | 0 of 5 | 1 of 5 (109) | 3 of 5 | 0 to 2 |
| The lines under the swing read as something else (L10) | 1 of 5 | 1 of 5 | 0 of 5 | 0 of 5 | 0 to 4 |

**Past their range since v0.72.** One script counts this for every test since v0.77, each against all the tests before it from v0.72 (`tpdb_work/v085/row_ranges.py`): 9, 10, 8, 4 and 5 row parts were out of range in v0.77 to v0.81, 18 in v0.82, 3 in v0.83 with v0.82 set apart, and none in v0.84. **One is in v0.85,** with v0.82 set apart or not: seeds said to fall on a bird, 1 of 5 (none in any test before). Nine row parts are at the top of their run, with v0.82 set apart (`tpdb_work/v085/row_tops.py`): the hose's bulge given another idea (5 of 5), the dog said to stop the water only with a hedge (5 of 5), washing said only to be hung up (5 of 5), the heavy man's hands on his handle (5 of 5), the barrow said only to be pushed (5 of 5), drips from the laundry basket (5 of 5), a figure at the pond's edge (6 of 28), a runner at the picture's edge (2 of 5) and the lamp post (1, in a run of 0 or 1).

**The seeds.** One reader of a man feeding a bird writes in the inventory "Seeds/crumbs: a dotted trail falling from the man's hand to the bird", and in the unsure section: "The man's seeds are drawn as a neat vertical dotted line from hand to bird, which looks slightly stylised but reads clearly as feeding." (19). The analyst counted it. Two more readers write "falling to the bird" or "to the birds" beside "onto the grass" or "toward the ground" (82, 90); the analyst listed them as unsure. The seeds are drawn as before, and the feeding has full marks in all five pictures.

**The man in red's mark** is his small moustache, the mark that makes him a grown man. It is named plainly in 7 files ("a man with a moustache in a red T-shirt and blue trousers", 27) and doubted in 5 ("the dark mark under his nose could be a moustache or just the mouth line", 92); one file does both (81). That is 11 of his 30 pictures (v0.84: 3 of 25; v0.83: 5 of 25; v0.81: 5 of 32; v0.82: 24 of 27). By one word rule on the set's pixels, a moustache is named or doubted in 4 of his 8 pictures, plainly in 2 (v0.84 and v0.83: 1; v0.72 to v0.81: 0 to 5; v0.82: 7). A boy or a young man is the first word for him in 4 (v0.84: 5; 0 to 9 from v0.72). All three parts are inside their runs, and the first two are up from v0.84's. Readers who look longer may see the small mark more often; these records cannot show it.

**The dog on the hose.** No reader says plainly that it stops the water, and all five say it with a hedge ("so the dog seems to be blocking the water", 54), as in v0.83 and v0.84 but for the one who said it plainly there (v0.82: five plainly). The bulge was given another idea in all 5, each time as a drawing quirk, a puddle or a section squashed flat under the paw ("could just be a drawing quirk where the hose looks wider", 111).

**The branch.** R8d is 2 of 19, both new pictures (v0.84: 0; v0.83 and v0.81: 3; v0.82: 9), and 0 of 12 on the set's same pixels. One reader of a ball in a tree writes that it reads as stuck in the tree, "though it looks a bit as if it is balanced on a shelf" (29). One reader of the fish writes: "There is a small curly line at the left end of the branch near the fish; it could be a twig/tendril, a worm, or just a drawing mark - I couldn't tell." (66). That curly line is the one the yardstick's drawing test would take out or join to the leaves. Three more describe the branch or the leaves and do not call them odd: "a bare branch sticking out of the tree" (22), "lying on a bare branch" (61) and a kite with "a scalloped leaf outline drawn over part of it" (21, a set picture); the analyst listed them as unsure. With them it would be 5, still under 6. The one word rule (`tpdb_work/v085/rows_alike2.py`) finds six sentences in four pictures, all of them the planned kite, fish or ball on its branch.

**The bush.** No reader says that a bush floats, hovers or has no shadow. The one word rule finds two files, and neither is about a bush: both are about the floating box ("floating in the sky above the hedge line", 44; "floating in the sky above the fence/hedge line", 107). In v0.82 two readers said it, in 14 pictures; no reader of any other test has.

**The swing.** P3 is 1 of 5, a new picture: "The girl's motion lines are below her feet but the swing itself is drawn hanging straight down, so it is unclear whether she is really swinging or just sitting." (101). Two more readers say the same of the drawing and excuse it in the same sentence: "The swing hangs almost straight down even though motion lines suggest movement; it reads as gentle swinging rather than a high arc." (32, new), and "The swing ropes hang straight down although the motion lines suggest he is swinging; this is a normal cartoon convention." (83, the set's swing). The analyst listed both apart as explained away, as v0.83's analyst did with a remark of that kind. So on the four new swing pictures it is 1 as the analyst counted, and 2 if the excused one is counted (v0.84: 2 of 4, both said plainly). No reader reads the lines under the swing as anything but swinging (L10, 0 of 5). The child's shadow (M1) and a child said to float (L9): 0 of 5 each.

**The seesaw.** On the heavy man's seesaw all five readers say he holds his handle (S a, 5 of 5). The girl is said to be stuck plainly in four ("his end stays down and she is stuck up in the air", 24) and with a hedge in one ("as if she is stuck up there because the man is so much heavier", 91). All new pictures; the set has no heavy man's seesaw. The empty seesaw of the one playground that has it (50) is named, with its handles; its seats are called "yellow ends", and nothing about it is called odd.

**The pointer.** Three of five give him another target beside the clouds or call the target unclear: "he could be pointing at the clouds/weather (perhaps warning of rain), at the lamppost, or at something not drawn" (35); "or pointing at something in the sky I cannot see (for example a bird or a plane)" (114, a set picture); "a second, less likely reading is that she is pointing at something else in the sky that I cannot see, such as a bird or plane" (122). One more raises the birdhouse and drops it at once (94); the analyst did not count it. v0.84 had 1, and 3 with the two its analyst left out for the same reason. Every item of the five pictures has full marks.

**The runner.** Two of five readers say the runner heads toward someone, each with a hedge: "he could be heading toward the picnic (or the woman) and about to reach or run across the blanket" (19); "so it looks as if he might run into them and scare the birds away" (65). Both are new pictures. v0.84 had three, and v0.83 and v0.81 none. Two runners are said to be at the picture's left edge (19, 84: "as if jogging out of the picture"), which no reader had said since v0.79.

**The pond's edge.** N7 is 6 of 28. The analyst's own line says what it counted: "Counted where the person is said to stand at the pond's edge or rim; only pic 78 speaks of the feet." That one reads: "The woman stands right at the pond's rim; her feet are on the grass in front of it". None of the six calls the place odd, and none says that feet are on or past the rim. v0.84's analyst counted the same way (3 of 31).

## The rows that jumped before, read again

v0.72's list asked for the rows that jumped in its test to be read again. v0.73 to v0.77 read them on the same pixels; v0.78 to v0.85 read the set's pixels again and new pictures for the rest, so their columns are not the same pictures as the others, nor as each other. v0.82's column is by readers who worked differently, and v0.85's by readers who thought longer.

| Row | v0.78 | v0.79 | v0.80 | v0.81 | v0.82 | v0.83 | v0.84 | v0.85 |
|---|---|---|---|---|---|---|---|---|
| The man in red: a moustache plainly or the mark doubted (R8b a and b, files; his picture as the waver left out) | 8 | 7 | 12 | 5 | 24 | 5 | 3 | 11 |
| The pointer said to point at another thing (P8) | 1 of 5 | 4 of 5 | 1 of 5 | 1 of 5 | 5 of 5 | 1 of 5 | 1 of 5 | 3 of 5 |
| The pan's water called odd (N2) | 2 of 5 | 1 of 5 | 4 of 5 | 3 of 5 | 3 of 5 | 1 of 5 | 1 of 5 | 1 of 5 |
| The lines under the swing read as something else (L10) | 2 of 5 | 3 of 5 | 0 of 6 | 3 of 5 | 0 of 5 | 1 of 5 | 1 of 5 | 0 of 5 |
| The swing hanging straight down though said to move (P3) | 3 of 5 | 0 of 5 | 3 of 6 | 2 of 5 | 1 of 5 (2 with the crooked ropes) | 1 of 5 | 2 of 5 | 1 of 5 (3 with the two who excuse it at once) |
| A kite's string called odd, slack loops included (P2) | 6 of 10 | 5 of 10 | 2 of 10 | 6 of 10 | 6 of 10 (2 as that analyst counted) | 5 of 10 | 5 of 10 (0 as that analyst counted) | 5 of 10 (0 as this analyst counted) |
| The branch under a thing in a tree odd (R8d) | 1 of 19 | 2 of 19 | 8 of 19 | 3 of 19 | 9 of 19 | 3 of 19 | 0 of 19 | 2 of 19 |
| The park's lamp post called odd (N3) | 0 of 27 | 0 of 28 | 1 of 30 | 0 of 33 | 0 of 30 | 1 of 34 | 1 of 31 | 1 of 28 |

v0.72's to v0.77's columns are in `flaws_v084.md`, `flaws_v083.md` and `flaws_v082.md`.

Some of the readers' words:

- The pan (N2; 17): "It is not clear how a shallow pan could hold that much water; the stream looks fuller than a pan would give"
- The lamp post (N3; 109): "The street lamp is very tall and stands alone in the open grass, which looks a little odd but not impossible."
- The fishing rod (R6b; 72): "The fishing boy stands quite far back from the pond's edge, so his rod is very long to reach the middle of the water; readable, but a little stretched."
- The can's water (P6; 125): "Another reading is that it is a jet squirting up and over the flowers"
- The wind (R8e; 49): "The swing seat hangs perfectly still even though the wind is strong enough to blow a cap away; this is a small inconsistency rather than something clearly wrong."

## The list for v0.86

A row's count in one final test is weak evidence. v0.85's readers worked as v0.84's and v0.83's did in kind and thought longer, and one row part is out of its range, by one reader's remark. So the list keeps the two yardsticks and leans again on whether the readers work alike, and now also on the setting they are started with.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The readers themselves, and the setting they run at | 5.6 seconds of thinking a picture at xhigh (v0.84: 3.3; v0.83: 2.8; v0.70 to v0.81: 2.9 to 3.8; v0.82: 0.3); the first six ran at medium by mistake and were set aside; every reader of v0.45 to v0.59 and v0.64 to v0.67 ran at medium too, unseen | **First of all:** start every reader, scorer, analyst and other helper with the effort setting given on its own start (xhigh; a helper that a Fable session starts with no value of its own runs at medium), and read the setting back from the first reader's record before the others start. When the readers are back, run `reader_table.py`. If they work as v0.83's, v0.84's and v0.85's did, compare v0.86 with v0.85 and v0.84, and say whether the thinking time is nearer v0.84's or v0.85's. If they work as v0.82's did, set v0.86 apart with v0.82 |
| R2 | The branch under a thing in a tree | Called odd in 2 of 19 (v0.84: 0; v0.83 and v0.81: 3; v0.82: 9); 0 of 12 on the set's same pixels; 5 with three who only describe it; full marks | Tested in v0.68 and v0.70 and not taken. Leave; count it again. **Yardstick, kept: if it is 6 or more of 19, test a new drawing,** with the curved line beside it taken out or joined to the leaves |
| R3 | The bush with a round bottom and no shadow, said to float | No reader (v0.84 and v0.83: none; v0.82: two readers, 14 pictures) | True of the drawing, but said in one test only. Leave. **Yardstick, kept: if three or more readers say it, test a bush with a flat bottom and a shadow** |
| R4 | The swing said to hang straight down, or nearly, though the lines show it moving | 1 of 5 (101, new); two more say it and excuse it at once (32, new; 83, the set's). On new swing pictures 3 of 4, 0 of 4, 2 of 5, 1 of 4, 0 of 4, 1 of 4, 2 of 4 and 1 of 4 in eight tests (2 of 4 this time with the excused one) | Short of the yardstick (3 or more of the new swing pictures), by two as the analyst counted and by one with the excused remark. Leave; count it again, and count apart the readers who say it and excuse it |
| R5 | The man in red's mark, and the word for him | Moustache plainly 7, doubted 5, in 11 of 30 pictures (v0.84: 3 of 25); a boy or young man first in 4 | In their runs, and up from v0.84's. Read as meant. Leave; count it again, beside the readers' thinking time |
| R6 | The hose's bulge under the dog | The water stopped plainly in 0 of 5, with a hedge in 5; the bulge given another idea in 5 | As in v0.84 and v0.83. Read as meant. Leave |
| R7 | The pointer's target | Another target, or the target unclear, in 3 of 5 (v0.84: 1, and 3 with two raised and dropped at once) | Full marks in every test. Leave; count it again |
| R8 | A runner said to head toward a figure in the way | 2 of 5, each with a hedge (v0.84: 3; 0 in v0.83 and v0.81); two runners said to be at the picture's edge | In its run. Full marks. Leave; count it again |
| R9 | Seeds said to fall to the bird | 1 of 5 (none in any test before), one reader's remark that the dotted line "looks slightly stylised but reads clearly as feeding"; two more unsure | Out of its run by one picture. Full marks. The seeds were tested in v0.63 and not taken. Leave; count it again |
| R10 | The sitter on nothing | Another posture only under unsure in 1 of 5 (2); flagged in 3 of 15 items (4); full marks | The sitter's pose was tested in v0.64 and not taken. Leave |
| R11 | Event types still flagged often: the floating box, water going up from a can | 7 of 15 items (7), 6 of 15 (7) | Full marks. Each flag is another reading offered only in the unsure section. The fish in the tree (4 of 15; 14), playing catch (3 of 10; 7) and the bird that steals a sandwich (2 of 24; 11) are back down. Leave; count it again |
| R12 | Two items with half marks: the bird that steals a sandwich (6, a set picture) and the square wheel (15) | One reader each, the meant reading given only in the unsure section beside another | Both event types pass (0.98 and 0.97). Leave; note whether either has a half mark again |
| R13 | The pan's water called odd | 1 of 5 (1) | Full marks. The pan's narrower sheet was tested in v0.66 and not taken. Leave |
| R14 | The girl on the heavy man's seesaw said to be stuck | Plainly 4, with a hedge 1 (2 and 3); flagged in 6 of 15 items (6) | Full marks. Leave |
| R15 | A thing of the setting missed | None (v0.84: a tree, one reader) | Done for now. Leave |
| R16 | Still open, tested earlier and not taken: the branch's fork (v0.70); the runner's last try and the pond's end (v0.69); the duck's level body, the kite's string, the slide's seat (v0.68); the barrow's pushing pose, the opening in the leaves (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the paint tin (v0.64); the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up |
| R17 | An action and its reverse: planting or pulling up (pulling up offered in 2 of 5; 1 of 5 in v0.84), hanging washing up or taking it down (0 of 5; 1 of 5), pushing a barrow or pulling it (pulling as the main reading in 0 of 5; 0 of 5) | | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |

Smaller oddities, one to three pictures each, all at things drawn as before:
- **Pictures with a goat:** a goat tethered in a park (8, 53); a goat small enough to be taken for a sheep or a kid (125); a rope that runs close past its mouth (125).
- **Other animals:** a bird large beside the sandwich (51, 114) or beside the clouds (12); a pecking bird tipped steeply forward (16); a bird that faces the cat that stalks it (32).
- **Walkers, runners and their way:** a walker whose face and feet point different ways (23, 120); a walker whose way is hard to tell (63, 104, 118); a grandmother with an ice cream heading for the sandpit (40); a woman running with no reason given (117); a reading man with speed lines (47).
- **Water and the pond:** a sprinkler's arcs across the legs of the swing frame (13); a hose that goes from the tap by way of the reel (55).
- **Poses and reaches:** a girl at the very edge of a raised seesaw seat (11) or a little above it (38); a seesaw tilted very steeply (104); a ball thrown a little high for a small child (36); a camera aimed past the man who points (35); a man's thin lower arm (98); a man's feet at the edge of the flower bed (2); a man close behind the slide (5).
- **Sizes:** a small child beside the gate (76); a swing set tall beside the people (116); a lamp post tall beside the people or the trees (100, 109, 125).
- **Wind:** an empty swing seat said to hang tilted (27) or still (49) in a wind that lifts a hat; trees and flowers that do not bend (67); washing that hangs at a slant (76).
- **Scene choices and marks:** a bright pink fence (46, 64, 77) and its pink boards behind the birdhouse pole (75); a grey rock by the sandpit (5, 63); dry leaves on a summer day (9, 111) or on a paved square (90); a picnic blanket drawn as a slanted shape (19); a bench leg on the edge of the path (20); a kite's string across the face of the fence (25); a balloon's string that seems to run on down the boy's side (72); a diagonal line by the gate, which is the gate's own brace, read as a second broom handle or a gate ajar (10); two women who look alike (1).

**For the way the test is run.** This is the eighth test running on pictures that no reader had seen. On v0.85's 104 new pictures 1,059 of 1,060 things have full marks (v0.84's 99: 1,008 of 1,009), and each of the event types they carry passes with the set. All 64 event types have passed in every test since v0.72, so the pass mark can no longer show a small gain or loss; the remarks can, but only between tests whose readers work alike, and this test shows that the setting a reader is started with is part of that. If v0.86 is run like this one, with the set kept and fresh probes again (seeds from 126000; 126000 to 131999 hold no earlier name), it will show whether these counts hold and whether the readers' longer thinking was this session's or will stay, and the two yardsticks will say whether the branch and the bush need a drawing test.

## Notes on the keys and the scoring

- **K1. One picture at a time.** All sixteen readers opened a picture, wrote its file and only then opened the next. One (reader 5) changed its second file once, right after writing it and before it opened its next picture: in the unsure section, a sentence saying a man's head and raised arm "look slightly cut off by/overlapping the swing frame's top bar" became one saying his raised hand "comes close to the frame's top corner but does not seem to touch it", and a line was added that nothing else looks impossible (v0.84: one reader changed one file once; v0.83: none). Each reader opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v085/screen_readers_check.py`, `screen_desc_check.py`). Descriptions run 377 to 1,000 words, 602 on average.
- **K2. The clouds were counted before the scores were read.** All 109 pictures with the item name the clouds (a word count).
- **K3. The scorers kept to their own files.** Each ran two short commands that checked its own scores against its own key, or looked at its own summary; one (the fourth) wrote its check as a small script in the session's scratch folder, outside the repository, and ran it on its own key and scores. One (the fifth) reworded one sentence of its own summary once. None opened a picture, the key map or another scorer's file (`tpdb_work/v085/screen_scorers_check.py`, given each scorer as letter=id; each command read by hand).
- **K4. All readers, scorers and the analyst were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record. The session that started them ran on Claude Fable 5.2 (`claude-fable-5-2`); every session from v0.68 to v0.84 ran on Opus 5.5, and those of v0.45 to v0.59 and v0.64 to v0.67 on Fable 5.2 (`tpdb_work/v085/older_readers.log`).
- **K5. New keys for the new pictures.** The set's 21 keys are v0.84's, item for item, under new numbers (all 21 changed number from v0.84). The 104 new probes have their keys from their own records. The five scorers' ranges are 1 to 25, 26 to 50, 51 to 75, 76 to 100 and 101 to 125.
- **K6. Another deal.** `make_readers.py 16 --spread --seed 85` gave 16 readers, thirteen with eight pictures and three with seven; every picture was dealt once. No reader holds a v0.84 bundle, and none of the 420 pairs of pictures that one reader held in v0.84 is held by one reader again. `deal_check.py`: no event over half; the largest share is 2 of 5.
- **K7. The analyst's lines.** This analyst counted for the pond's rim (N7) every figure a reader places "at the edge" of the pond, six in all, and wrote that only one speaks of the feet, to say they are on the grass. It listed apart as explained away five kite strings: two whose slack loop the reader ties to the kite being stuck (8, 21) and three that cross the fence (25, 39, 61); and it listed as unsure a loop named plainly (12) and a string over the leaves (82). By v0.83's way of counting every slack loop the row would be 5 of 10 (8, 12, 21, 25, 82), and on the set 4 of 5, the same four pictures by name as in v0.84 and v0.83; no analyst finds a string called a drawing fault. It listed apart two swings said to hang straight and excused at once (32, 83). It did not count a pointer's other target raised and dropped at once (94); counted, the row would be 4 of 5. It did not count a branch or a leaf outline described without a remark (21, 22, 61). It did not count two runners whose goal the reader names, a box (109) and the children by the water (117), as running toward something in the way.
- **K8. How the readers ran is part of the check.** `reader_table.py` prints one row a test from the readers' own records: the app's version, the effort setting, the thinking steps, thinking time and output a picture, and the same for the scorers (`tpdb_work/v085/reader_table.log`). `reader_env.py` adds the picture sizes as delivered, and `reader_sent_diff.py` sets side by side what a reader of two tests was sent before its first answer. `first_note.py` prints the note each helper had ahead of its prompt. They were run before any count was compared with an earlier test. The first look at the readers' records, after six readers, is what found the medium setting.
- **K9. The scorers' prompts.** All five scorers were started together once all 125 descriptions were written. All five got their prompt whole, the file's last line break included (`tpdb_work/v085/prompt_given_scorers.log`).
- **K10. The six readers at medium.** Readers 1 to 6 first ran at the effort setting "medium" and wrote 48 descriptions. The files were moved, unchanged (each file's checksum the same before and after), to `vision/v085/first_six_medium/`. They were not scored and no count here uses them, but for the row of the readers' table that describes them. The same six bundles were then read by six new readers at xhigh, which had not seen the first reading. The look at the 104 new pictures before the test was also first made at medium and made again at xhigh; both kept all 104.

## The set, the planner and the library

- **Like for like.** v0.84's set was built again under placement revision 79, which places and draws as 78 (`tools/cycle/carry_over.py`): all 21 are the same to the pixel.
- **New probes.** v0.84's 99 probes were set aside. `tools/cycle/probes.py 5 120000` and `tools/cycle/probe_angle.py` (first seed from `TPDB_SEED0`, 120400) built the first round; `probes.py 5 120100` filled the rest; a second `probe_angle.py` run (120500) found none short, so `more_probes.py` was not needed. 104 in all: 61 garden, 22 park and 21 playground. With the set, every event type is in at least five pictures and every animal angle in at least two. No new probe has the name of any picture of an earlier release (2,111 names; `tpdb_work/v085/names_check.py`). All 104 were looked at before the test, four to a sheet.
- **The cast.** Builder 0.68.0, v0.84's cast: `out085`, `lib085` and `gallery085` start as v0.84's files, checked file by file. The library keeps 431 variants, all valid (43 that the new probes use came in, 49 that only v0.84's probes used went out), and the gallery 194.
- **The planner's numbers were left as they are.** The calibration is v0.84's to the byte (none of the 252 values that `calib_cmp.py` compares moved).
- `verify_all` and `verify_probes` rebuild all 125 pictures exactly: 21 and 104.
