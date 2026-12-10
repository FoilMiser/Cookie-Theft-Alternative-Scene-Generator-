# v0.67: what the final blind test found (the work list for v0.68)

Sixteen readers described 127 pictures: the set's 21 and 106 probes (test pictures). Five scorers marked the descriptions. The readers' and the scorers' instructions are v0.66's, word for word. Nothing was mended after the test, and nothing was read again.

A picture's number in this file is v0.67's unless it says otherwise. Four probes are new, so most pictures have other numbers than in v0.66 (K5), and every comparison with v0.66 below was made by the picture's name.

## In short

- **62 of 64 event types pass. Two fail**, the first to fail after ten tests in a row in which all passed (v0.57 to v0.66). The heavy man on the seesaw reads 0.867 and the wave 0.833. Both are in pictures that are v0.66's to the pixel, where both had full marks.
- **The seesaw fails on one reader.** One reader held three of the event's five pictures. In two it read the girl up high as ordinary play: "Nothing looks wrong or about to happen beyond the seesaw going up and down" (105). In the third (10) it gave the man's weight as the reason his end is down, a full mark. Its two zeros are the event's only marks under full. The readers' pictures were dealt by the order of their names, and nothing checked how an event fell among them; `tools/cycle/deal_check.py` now does (K7).
- **The wave fails on one half mark.** It is read in three pictures only, so one half mark takes it under 0.9. The reader of picture 88 has the woman raise her fist, "waving or knocking". In both its poses the raised hand is drawn closed, like a fist.
- **1,314 of 1,319 things to find have full marks** (v0.66: 1,273 of 1,284). None was misread. The five others are the two seesaw inferences, the wave's half mark, the bird thief's inference (16, a zero where v0.64 to v0.66 gave a half mark) and one white cloud (115).
- **The set has 289 of 291.** Its two items are the bird thief's and the wave's.
- **The pictures are v0.66's to the pixel.** All 123 that v0.66 read were built again under the new placing revision and came out the same. The four new probes are the runner's rule at work, and they have full marks (35 of 35). No figure changed: the cast is v0.63's, file for file.
- **No reader ties a runner to a bench** (0 of 7 pictures). But the one picture that drew that remark in three tests running (34, v0.66's 69) is the same to the pixel and drew no remark this time either. So the final test cannot show the rule; the drawing test is what it rests on (`vision/isolation_v067.md`).
- **The barrow is pushed in all five pictures.** In the one where the man goes right (45, v0.66's 42), the readers of v0.65's and v0.66's tests had him pull it, and v0.64's offered pulling beside pushing. This reader of the same pixels: "walking and pushing a red wheelbarrow". Nothing in that picture changed, so this is a change of reader, not of drawing.
- **Two oddities were named by two readers each:** a child on the slide who seems to hover above the chute (26, 100), and a duck drawn tilted, read as "a duck that has tipped over" (54) or as "tipping over" (37). Both are plain at picture size. They are rows R3 and R4 of the list.
- **Readers differ more than drawings do.** In the 123 pictures that did not change, 1,273 items had full marks in v0.66 and 1,279 have them now, and the odd spots that the scorers logged went from 20 to 35.

## Headline (the 21 pictures of the set)

| | v0.63 (same set, mended again) | v0.64 (same set, three small repairs) | v0.65 (same set, three small repairs) | v0.66 (same set, two small repairs) | v0.67 (same set, the same pixels) |
|---|---|---|---|---|---|
| Things | 1.00 | 0.990 | 1.00 | 0.990 | 1.00 |
| Actions | 1.00 | 1.00 | 1.00 | 1.00 | 0.996 |
| Inferences (what is about to happen, and why) | 1.00 | 0.986 | 0.971 | 0.971 | 0.971 |
| Contradictions | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 1.00 | 0.995 | 0.997 | 0.993 | 0.995 |
| Things to find | 291 | 291 | 291 | 291 | 291 |
| Misread | 0 | 0 | 0 | 0 | 0 |

The set's two items under full marks are the bird thief's inference in the large playground (picture 16) and the wave in the large street (88). All 21 pictures of the set are v0.66's to the pixel. The large playground's inference had a half mark in v0.64, v0.65 and v0.66.

**The gate.** 62 of 64 event types pass, 61 of them at 1.00; `bird_steals` passes at 0.952. `seesaw_heavy` (0.867, 15 items in 5 pictures) and `wave` (0.833, 3 items in 3 pictures) fail. Every type was read in at least three pictures. All 19 pairs of animal event and angle pass, each in at least two pictures.

## The five items under full marks

**The seesaw (10, 27, 31, 100, 105).** A heavy man sits on the low end and a child is up high. The items are the man on his end, the girl "stuck up in the air", and the inference that his weight keeps her there. The second reader had three of the five pictures (10, 100, 105). In none of the three is the girl said to be stuck, and the scorers marked all three as a near word. In two the reader gives no cause: "The girl on the seesaw looks slightly worried or surprised, or neutral" (100), and "Nothing looks wrong or about to happen beyond the seesaw going up and down" (105). Both inferences have zero. In the third the reader gives the weight as the reason the man's end is down, and the inference has a full mark (10). The other two pictures, read by two other readers, have all their items. In v0.66 the five were read by five readers: all 15 items had full marks, and every reader said the girl was stuck, four of them with a hedge. All five pictures are v0.66's to the pixel.

**The wave (88).** A woman in a purple top raises one arm, with motion marks at the hand. The fifteenth reader: "standing with one arm raised, fist up, with motion lines (waving or knocking)", and in the unsure section "could be waving to someone or knocking". A half mark. v0.66's reader of the same pixels had the wave, flagged for a doubt. The event has three items, one a picture, so the half mark takes it to 0.833. In another of the three pictures (94) the waving man in red is called a woman, "brown hair in a ponytail", and his wave is a full mark; v0.66's reader of that same picture called him a woman too. By a look at picture size (`tpdb_work/v067/wave88.png`, `wave94.png`), the raised hand is closed like a fist in both poses (the woman's and the man's), and the man's hair behind his ear could be taken for a ponytail.

**The bird thief (16).** The sixth reader has a bird "pecking at a sandwich lying on the bench" and nothing more: no theft, no owner who does not notice. Zero for the inference. v0.66's, v0.65's and v0.64's readers of this picture had a half mark at it. The picture is v0.64's to the pixel.

**The clouds (115).** "There are a few white clouds" is a thing to find in 112 pictures; the readers name a cloud in 111. The fourth reader left them out of one of its seven. The clouds were counted before the scores were read (`tpdb_work/v067/cloud_check.py` in the work folder).

## How many doubts

The scorers mark a full score when the reader also offered something else. There are three kinds.

| | v0.66 (1,284 things) | v0.67 (1,319 things) |
|---|---|---|
| Another idea in the main text ("two") | 1 | 1 |
| Another idea only in the unsure section ("unsure") | 64 (5.0%) | 60 (4.5%) |
| A near word ("near") | 6 | 7 |
| Odd spots logged | 20 | 38 |
| A figure called by a word outside its names | 10 | 10 |
| Words in a description | 394 | 412 |

With the one "two" halved, 62 of 64 types pass, as at the gate. With the 60 "unsure" halved as well, 48 pass (v0.66: 52).

The seven near words: the girl on the seesaw not said to be stuck, three times by one reader (10, 100, 105); the square wheel named only in the unsure section, as "a square-ish frame", two items of one picture (45); a hose with "only a small drip" where the item says no water comes (47); and a bird that pecks at the sandwich and is not said to steal it (119).

**The 123 pictures that are the same to the pixel, and the 4 that are new:**

| | v0.66 | v0.67 |
|---|---|---|
| **123 unchanged pictures:** full marks | 1,273 of 1,284 | 1,279 of 1,284 |
| doubts of all three kinds | 71 | 68 |
| odd spots | 20 | 35 |
| words in a description | 394 | 412 |
| **4 new probes:** full marks | | 35 of 35 |
| doubts of all three kinds | | 0 |
| odd spots | | 3 |

All five items lost are in the unchanged pictures. The odd spots there went from 20 to 35 though no pixel changed. Two of the five scorers logged 26 of the 38 (12 and 14; in v0.66 no scorer logged more than 5). So two scorers logged most of the rise; the counts cannot split it between the readers and the scorers.

## What moved though nothing was drawn again

Nothing in v0.66's 123 pictures was drawn again. By the scorers' flags (items of the event flagged for another idea or a near word, or under full marks):

| | v0.66 | v0.67 |
|---|---|---|
| The floating box | 7 of 15 items | 1 of 15 |
| Bread for the ducks | 4 of 15 | 1 of 15 |
| The sitter with no seat | 4 of 9 | 2 of 9 |
| The figure about to trip | 3 of 9 | 1 of 9 |
| Pointing at the rain clouds | 2 of 15 | 0 of 15 |
| The ice cream | 3 of 17 | 0 of 17 |
| The square-wheeled barrow | 1 of 15 | 5 of 15 |
| The ice cream that falls | 1 of 20 | 4 of 20 |
| The pan that waters the flowers | 2 of 15 | 4 of 15 |
| Water that goes up from the can | 1 of 9 | 3 of 9 |
| The lost balloon | 2 of 15 (and one half mark) | 4 of 15 |
| The dog on the hose | 7 of 20 (and three half marks) | 6 of 20 |
| The heavy man on the seesaw | 5 of 15 | 5 of 15 (and two zeros) |

By the readers' own files (the next section), in the same pictures:

| | v0.66 | v0.67 |
|---|---|---|
| A walker's way called unclear, or the body and the stride said to point different ways | 0 of 123 pictures | 6 of 123 |
| The barrow pulled, as the main reading | 1 of 5 | 0 of 5 |
| A pointing figure: another target in the sky offered | 3 of 5 | 5 of 5 |
| The girl on the seesaw said to be stuck, with or without a hedge | 5 of 5 | 2 of 5 |
| A moustache named plainly for the man in red | 7 of the 28 files that describe him | 9 of 28 |
| Planting read with no other idea | 3 of 5 | 2 of 5 |
| Hanging the washing read with no other idea | 4 of 5 | 5 of 5 |
| A kite's string called odd | 2 of 8 | 3 of 8 |
| The woman in the purple top called a girl first (`who_cmp.py`) | 3 of 23 | 2 of 23 |
| The man in the red shirt called young first (`who_cmp.py`) | 5 of 29 | 5 of 29 |

So a rise or fall of this size between two tests is what readers and scorers do, and the final test alone cannot show a repair of that size. This holds for both of this release's own questions: the barrow that is no longer pulled and the runner who is no longer tied to the bench are both in pictures that did not change.

The moustache answers a question that v0.66 left open. There the seven pictures with a moustache named were all the pictures of the man in red that four of the sixteen readers had, and the same seven had it named in v0.65, so it could go with the picture or with the batch it is read in. Now it is named in nine pictures, by six readers, and only three of the nine are among v0.66's seven. So it goes with the reader more than with the picture.

Ten action items have a word for the figure that is not among its names: a woman called a girl (1, 73), a man called a boy or "boy (or young man)" (4, 9, 23, 53, 71, 74), a teenager called "man (or older boy)" (63), and a man called a woman (94, as in v0.66). Of the four grown figures that are sometimes read young, 7 of 108 were called young first by `who_cmp.py`'s rule (v0.66: 8 of 104). The rule's pattern missed the words "purple short-sleeved top" in two pictures; it now allows a word for the sleeves, and v0.66's count is the same with it (K8).

## The old complaints, counted in both tests by one brief

One analyst per test read every description of that test with the same brief, and counted the pictures where the reader says the thing. Neither analyst saw a picture. Their files are `tpdb_work/v067/oldc_v066.md` and `oldc_v067.md` in the work folder; the brief is `mk_oldc67.py` there. Its rows R1a to N7 are v0.66's brief, word for word; four rows (M1 to M4) are new with v0.67's drawing test. A row's pictures were found by the records, so each test has its own numbers. The first column is this release's analyst's count of v0.66's files, and may differ from `flaws_v066.md` by a picture where the two analysts drew a line differently (K6).

| | Drawn again in v0.67? | v0.66, readers' files | v0.67, readers' files |
|---|---|---|---|
| The barrow: pushed, with no other idea | No (the pushing pose was tested and not taken) | 4 of 5 | **5 of 5** |
| The barrow: pulled, as the main reading | No | 1 of 5 (42) | **0 of 5**; the same picture is 45 |
| The pusher's posture called odd | No | 0 of 5 | 0 of 5; "slightly stiff; nothing clearly wrong" (45) |
| A runner: a leap over a bench or a run into it offered | **Yes** (the runner's rule, on 4 new pictures) | 1 of 3 (69) | **0 of 7**; 69 is 34 now |
| A runner said to run toward a tree, or at the picture's edge | Yes | 0 of 3 | 0 of 7 |
| A runner's speed lines said to start at another thing | Yes | 0 of 3 | 0 of 7 |
| Another figure or thing near the runner said to stand oddly | Yes | 0 of 3 | 0 of 7 |
| A rock said to be a thing to trip on | No | 2 of 20 | 1 of 21 (71) |
| A swing that hangs still though it is said to move | No (the swing seen from its side was tested and not taken) | 2 of 6 (2, 81) | 1 of 6 (106) |
| The swing's shadow called odd | No | 0 of 6 | 1 of 6 (84, "slightly detached") |
| The branch in a tree looks odd | No (the opening in the leaves was tested and not taken) | 4 of 17 (43, 86, 87, 88) | 3 of 18 (13, 16, 39), none the same picture |
| A child on the slide said to hover above it, or another figure to float | No | 0 of 123 | **2 of 127** (26, 100) |
| Which way a walker goes is unclear | No | 0 of 123 | 6 of 127 (43, 44, 71, 74, 98, 101) |
| ... or a walker's foot or shoe called odd | No | 0 of 123 | 2 of 127 (71, 74, one reader) |
| A pointing figure: another target in the sky offered | No | 3 of 5 (52, 78, 82) | 5 of 5 (30, 36, 43, 57, 67) |
| ... the lamp post offered as the target | No | 0 of 5; 82's reader names it ("or past the lamppost") | 0 of 5; the same picture (57) names no lamp post |
| A lamp post's place or size called odd | No | 0 of 34 | 0 of 36 |
| A pram's or its pusher's place off the path remarked on | No | 2 of 6 (76, 118) | 2 of 6, the same two pictures (25, 15) |
| ... with the word odd | No | 0 of 6 | 1 of 6 (15, "slightly odd but plausible") |
| The man at the seesaw: hands on the handle | No | 4 of 5 | 5 of 5 |
| ... the girl said to be stuck, plainly | No | 1 of 5 | 1 of 5, the same picture |
| ... the girl said to be stuck, only with a hedge | No | 4 of 5 | 1 of 5 (31) |
| The man in red: a moustache named plainly | No | 7 of 28 | 9 of 28 |
| ... the mark under his nose doubted | No | 0 of 28 | 1 of 28 (107) |
| ... his first word is boy or young man | No | 6 of 28 | 6 of 28 |
| A kite's string called odd | No | 2 of 8 (6, 23) | 3 of 8 (24, 28, 38) |
| The goat's rope: its shape or path called odd | No | 0 of 4 | 1 of 4 (73) |
| The fisher's place called odd | No | 0 of 3 | 1 of 3 (32) |
| The hose's path by the holder's legs called unclear | No | 0 of 5 | 1 of 5 (21) |
| The dog on the hose stops the water: said plainly | No | 0 of 5 | 2 of 5 |
| Planting read with no other idea | No | 3 of 5 | 2 of 5 (45, 52) |
| Hanging the washing read with no other idea | No | 4 of 5 | 5 of 5 |
| The pan's water called odd | No | 1 of 5 (57) | 0 of 5 |
| The wind moves nothing else | No | 1 of 5 (98) | 1 of 5 (101), the same picture |
| A figure's feet at the pond's rim, or in the water | No | 1 of 34 (60) | 0 of 36 |

These rows did not move: the flower pots are named in 22 of 22 pictures in both tests and their place is remarked on in none; the floating box is a box, never a block, 5 of 5; seeds fall on a bird in none; the paint tin, the roller's head, the garden tap and a dog that goes another way than its walker are called odd in none; the empty seesaw is named in 1 of 1; drips at the laundry basket are named (4 of 5, then 5 of 5) and called odd in none.

Four rows were counted again from the quotes, as the two analysts drew a line differently. At the pointing figure v0.67's analyst set apart three readers who offer that the figure may point at something else in the sky and add that only the clouds can be seen, or that they are the plain target; v0.66's analyst counted such a remark. The row counts another target offered at all. In 30 (v0.66's 78) the reader of each test wrote nearly the same sentence. At the runner v0.66's analyst set apart picture 69, whose reader offers a leap or a run into the bench and adds "but he seems to be behind it"; the row counts a leap offered at all, as `flaws_v066.md` did. At the pram v0.67's analyst counted 15, whose reader says "slightly odd but plausible", as a place called odd; the table gives it on both rows: the place remarked on, and the place called odd. At the sitter with no seat v0.67's analyst counted "a missing chair" as no other idea for the posture, which is the brief's rule, and v0.66's counted a seat left out as one; the table leaves that row out. The walkers' rows and the slide's are new readings in pictures that are the same to the pixel; v0.66's reader of picture 26's pixels (v0.66's 117) saw the child above the chute and waved it off: "Her body sits slightly above the slide surface; reads as sliding, not floating".

**The runner (32, 34, 41, 79, 110, 121, 122).** In the three pictures that v0.66 had, nothing changed. Picture 34 is v0.66's 69, drawn by the rule's last try, which is v0.66's own place for him; three tests running, a reader of it offered a leap over the bench or a run into it. This reader: "running to the right across the grass behind the bench", with no doubt. So the remark came and went on the same pixels. The rule's four pictures, where it brought the runner forward, have full marks. In one of them (122) the bench stands in the picture, and the reader has the woman "running to the left along/next to the path", with no doubt. In another (79) the reader has the runner on the path, and in the unsure section: "he could be read as mid-leap with both feet off the ground, or just mid-stride". That is the reading the drawing test called off the ground (10 of 24 readings, then 2), and it comes from his shadow: "The man's shadow is a wide patch under and slightly behind him". The same reader finds his body "slightly twisted (torso facing the viewer while legs run left)".

**The barrow (45).** The man at the square-wheeled barrow goes right in this one picture. v0.64's, v0.65's and v0.66's readers had him pull it, or face away from it. This reader of the same pixels: "walking and pushing a red wheelbarrow", and in the unsure section "his posture is slightly stiff; nothing clearly wrong". The square wheel is named only there: "The wheelbarrow's wheel is drawn as a square-ish frame, which looks a little odd for a wheel." So the scorer flagged the wheel's two items as near words. The drawing test had shown the same with v0.66's drawing: on six new pictures where he goes right, 24 of 24 readings had him push (`vision/isolation_v067.md`). The scorers' flags on this event rose from 1 to 5 of 15 items, all on the wheel, in pictures that did not change. One reader finds the barrow's strut "touches the ground while she is pushing, so it may be dragging" (48).

**The slide (26, 100).** A child slides down. "The girl appears to sit slightly above the chute surface rather than clearly on it" (26), and "slightly in the air above the chute in places; mostly seems seated on it" (100), by two readers. By a look at picture size (`tpdb_work/v067/look_slide.png`), the child sits a clear gap above the chute in both: the seat and the legs are above its top edge. The slide is the setting of a third picture, where a reader finds that "the top of the slide joins the frame a little oddly" (83).

**The duck (37, 54).** "The duck is drawn tilted, almost lying on its side with its head low" (54), and "its body seems tilted with the head dipped forward; it could be read as dabbling/eating crumbs or as tipping over" (37), by two readers, both in pictures of the set. By a look at picture size (`tpdb_work/v067/look_duck.png`), the duck that reaches for the bread (`swim_look`) tips its whole body forward, tail up, rather than bending its neck. v0.66's reader of the same pixels (its 50) found the duck swimming "tail-first".

**The walkers.** Six pictures, four readers: "his body leans forward but his legs look like they could be striding either way" (43), the walking man's "head and cone face left while his stride (legs and feet) seems to point to the right" (44), the boy's "walking direction is unclear" with his "stride and shoes look like they point in different directions" (71), and his "shoes seem to point in different directions" (74), by one reader, the older woman's "walking direction is a little unclear (her body faces forward-left while her legs stride)" (98), and a man who "walks forward-left but his body faces slightly sideways" (101). v0.66's readers of the same six pictures said none of it.

**The kicker (41, 42).** A boy kicks a ball. "The kick looks slightly odd: the boy seems to be kicking the ball backwards with his heel, away from the direction he is facing" (41, one of the rule's new probes), and "his body and face are turned to the right, but his kicking leg is stretched out behind him to the left where the ball is" (42). One reader, the ninth, wrote both. v0.66 had one reader find a kicker who faces left with the ball at his right foot (its 21).

## The list for v0.68

| | What | Pictures | For v0.68 |
|---|---|---|---|
| R1 | The heavy man on the seesaw fails the gate (0.867). One reader had three of its five pictures and read the girl up high as ordinary play in two of them (100, 105); in the third (10) it gave the man's weight as the reason, a full mark | 3 of 5 (10, 100, 105), one reader; 15 of 15 in v0.66 on the same pixels | Deal the readers so that none holds more than two pictures of one event (`deal_check.py`). Read the five pictures again with fresh readers, one picture each, before any drawing changes. If the girl is again not said to be stuck, look at what besides her face says she cannot get down; the face stays (Sam's decision of 2026-12-03) |
| R2 | The wave fails the gate (0.833): one half mark in three items. "waving or knocking" (88); the waving man called a woman (94, in both tests) | 2 of 3 | Draw the waving hand open, with spread fingers, in both poses, and read it on the bench. Add probes of the wave, so that the event is read in more than three pictures |
| R3 | A child on the slide who seems to hover above the chute | 2 of 3 (26, 100), two readers; seen and waved off in v0.66 | Plain at picture size. Set the child's seat on the chute's top edge |
| R4 | A duck drawn tilted, read as "a duck that has tipped over" (54) | 2 pictures (37, 54), two readers, both in the set | Plain at picture size: the duck that reaches for the bread tips its body. Keep the body level and bend only the neck |
| R5 | A kicker who faces away from the ball and seems to kick it back with his heel | 2 of 7 (41, 42), one reader; one more in v0.66 | Look at the kick pose's facing against the ball's side |
| R6 | A walker whose body and stride seem to point different ways | 6 of 127, four readers; 0 in v0.66 on the same pixels | Readers, not the drawing. Look at the walk poses' feet at picture size; keep the row in the brief |
| R7 | A kneeling figure whose back leg stretches far behind: "could read as kneeling or as half-lying" (97) | 2 of 5 planting pictures (52, 97), two readers | Look at the kneel pose's lower legs |
| R8 | A kite's string that loops slack on the ground although the kite is held | 3 of 8 called odd (24, 28, 38); two more name the loop and call it fine for a stuck kite (3, 75) | Look at the loop. A string that runs straight to the stuck kite may say "stuck" as well |
| R9 | The branch that holds a thing in a tree, now the bird's: "flat, shelf-like" (16), "pasted-on looking" (39); a fish "on a branch (or a little shelf)" (13) | 3 of 18; 4 of 17 in v0.66, none the same picture | The opening in the leaves lost its test: it was read as a cut-out. A lead from that test: leaves drawn over the ball, with no darker patch behind it |
| R10 | A swing that hangs straight down though its motion lines say it moves (106); its shadow "slightly detached" (84) | 2 of 6 | The swing seen from its side lost its test: its frame was called odd. Leads from that test: a child swung out on a frame with its top bar and both ropes; the shadow |
| R11 | The runner's rule is taken, and its reach is small. The final test cannot show it: the picture that drew the remark is the same to the pixel and drew none this time | 0 of 7 tied to a bench | Leave the rule. One of its pictures drew "mid-leap with both feet off the ground" from the runner's shadow (79): look at that shadow |
| R12 | An action and its reverse: planting or pulling up (3 of 5), all in the unsure section | 3 | A still picture cannot tell them apart. Leave. A note for the pilot's scoring |
| R13 | Still open, tested and not taken: the barrow's pushing pose, the opening in the leaves, the swing seen from its side (v0.67); the pan's narrower sheet (v0.66); the planter's empty pot, the goat's rope, the roller's frame, the rod's butt (v0.65); the sitter's pose, the mark under the nose, the paint tin (v0.64); the wind, the floating box, the seeds (v0.63) | | Leave, unless a new idea comes up. The wind that moves nothing but the hat was named in the same picture in both tests (101, v0.66's 98) |

Smaller oddities, one picture each: a hose with "two strands near him", so that "It is unclear which end is the nozzle end" (21, the picture whose dog v0.66's reader put beside the hose); a goat's rope that "crosses in front of the goat's front legs on its way to the stake" (73); a fisher who "stands quite far back from the pond on dry grass" (32); a barrow "drawn quite small" (47) and one whose strut may be dragging (48); a roller held above the boy's natural reach, with his head turned to the dog (80); a kicking leg that crosses the other (84); a woman whose upper body overlaps the pond's near edge (85); a girl's arms "a little low/short for the ball's height" (90); a wide empty stretch of grass (105); a pile of leaves on a path with no tree near (124); a bird box on a very tall post (49); a red bird with its head down that "might also read as a bird lying on its side" (79). A goat in a park is called unusual once (37); the goat is one of the park's events.

Not in the list any more: the barrow that seems pulled (R1 of v0.66's list: 0 of 5 now, on the same pixels, and 0 of 24 in the drawing test with v0.66's drawing), the runner at the bench (R2 there: taken, as R11 here), the lamp post beside the pointing worker (R7 there: no reader names it now), the dog "beside the hose" (R8 there: its picture now has the dog on the hose and full marks) and the pan's long stream (R6 there: 0 of 5 now, one reader calls it a cartoon convention).

## Notes on the keys and the scoring

- **K1. One picture at a time.** Fifteen of the sixteen readers opened a picture, wrote its file and only then opened the next. The fourth wrote its last file, then tidied one sentence of it; it opened no picture after. Each opened only its own pictures. No two descriptions by one reader are near copies (`tpdb_work/v067/screen_readers_check.py`, `screen_desc_check.py`).
- **K2. The clouds were counted before the scores were read, by reader.** 111 of 112 pictures with the item name a cloud, and no reader names none.
- **K3. All five scorers ran one short script to check their item ids against their key** (the fifth ran a second, to check its file parses). Each read only its own key and its own scores, and none opened a picture or the key map. One mended a doubled brace in its own scores file by hand (`tpdb_work/v067/screen_scorers_check.py`; its picture ranges were v0.66's and are now taken from the key files).
- **K4. All readers and scorers were Claude Opus 5.5** (`claude-opus-5-5`), read from each one's own record. The session itself ran on another model, and so did the two analysts. Do not compare odd-spot counts or word counts across tests: compare a test's readers' files with the last one's, counted by one brief, as above.
- **K5. A picture's blind number comes from its name.** The four new probes' names sort among the others, so most pictures have other numbers than in v0.66. Compare two tests by name (`key_map.json` of each), never by number.
- **K6. Two analysts with one brief drew the line differently on four rows:** the pointing figure, the runner at the bench, the pram and the sitter with no seat. In three of them the reader offers a thing and lessens it in the same breath ("but only clouds are visible", "but he seems to be behind it", "slightly odd but plausible"). A row could say how such a remark counts. Where a row's counts differ, read both analysts' quotes before the numbers go into a table.
- **K7. The readers' pictures are dealt by the order of their names,** and one reader held three of the seesaw's five. Its readings are the event's only marks under full, and they fail it. Four events had more than half their pictures with one reader (the seesaw 3 of 5, the ball in the tree 3 of 4, watering with the hose 2 of 3, the drink on the bench 2 of 3). `tools/cycle/deal_check.py` prints such events after `make_readers.py`; run it before the readers start.
- **K8. `who_cmp.py`'s clothes patterns missed the words "purple short-sleeved top" in two pictures,** and printed that it found no line for them. A word for the sleeves may now stand between the colour and the garment. v0.66's count is the same with the new pattern.

## The set, the planner and the library

- **Like for like.** v0.66's set and probes were built again under placement revision 61 (`tools/cycle/carry_over.py`). All 123 pictures are the same to the pixel (21 of the set, 102 probes); their records differ only by the version and the revision.
- **Four new probes show the runner's rule at work.** They were picked from dry runs by a rule, not by looks: for each of four sets of seeds, the first seed on which the rule's first or second try moves a runner who, under v0.66's placing, stood farther back than the line the rule keeps him in front of. For the fourth set the rule asked as well that under v0.66's placing he stood above the bench.
- **No figure changed.** The cast and the gallery are v0.63's files under the new name, and the builder's version stays 0.63.0. The library is v0.66's with five variants more (425), for the new probes' figures.
- **The planner's numbers were left as they are.** None of the calibration's 252 numbers moved by 0.002 or more.
- `verify_all` and `verify_probes` rebuild all 127 pictures exactly: 21 and 106.
