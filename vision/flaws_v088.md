# v0.88: what the final blind test found (the work list for v0.89)

Sixteen readers described 124 pictures: the set's 21 and 103 probes (test pictures). The 103 probes are new, built on new seeds under names that no earlier set picture or probe had, so no reader of any test had seen them. Five scorers marked the descriptions. The instructions are v0.87's, word for word but the folder, the count and the pictures dealt.

**One thing was drawn again: the hands, on all ten people.** v0.87's people had a mitten with a line or two on it, shaped view by view. v0.88's have one hand, modelled once in 3D with four fingers and a thumb, and used for every pose, every view and every person (`assets/hand_model/`). Only the hands, the arms that carry them and two things they hold (a spade and a book, held elsewhere) changed. The animals are v0.87's files, byte for byte.

**Twenty pictures were read again after the test.** Three hands were wrong in the drawing. 19 of the pictures were mended, and one was replaced (51: its full park no longer placed on its seed with the mended hand, so it is another park with the same events). Two were found from the readers' words straight after the test and mended on Sam's word ("Fix both spots"). The third was found later, while this list was written, and was mended without asking first. **Two of the three came in with the new hands:** v0.87 showed a fist on the seesaw's bar and a closed mitten at the strings. The third, at the hip, was in v0.87 too, a little shorter. All twenty pictures went to fresh readers, and the last reading is the one that counts:

| What was wrong | Pictures | Who had said so | After the mend |
|---|---|---|---|
| The child at the low end of a seesaw at play had its hands on its knees, where the bar comes down | 5 (3, 27, 38, 56, 83) | one reader, in 2 of them | "holding the handle" in 5 of 5, as before; nobody doubts the grip now |
| A sliver of the far hand beside the hip of whoever waters the plants, seen from the side | 10 (10, 15, 28, 33, 45, 62, 65, 86, 107, 112) | two readers, in 2 of them | named by nobody |
| The hand that holds the strings of the two balloons a child still has was open | 5, all of the set (29, 51, 55, 60, 117) | one reader, in 1 of them | the strings are held in the child's hand in 5 of 5, as before; nobody doubts the grip now |

No score hangs on the second readings: the first readings of these pictures had full marks too (157 of 157 and 99 of 99 items). The first readings are kept in the test records.

## In short

- **Full marks on everything: 1,347 of 1,347.** The set has 290 of 290 and the new probes 1,057 of 1,057. All 64 event types pass, every one at 1.00, and so do all 19 pairs of animal event and angle.
- **With the three hands mended, the new hands did no harm to what the pictures say.** No reader calls a hand misshapen, a finger odd or a thumb wrong. What they remarked on is what a hand was doing, and three of those remarks led to a mend (above). Whether the hands look good is for Sam's eye; no reader of v0.86, the last test before Sam named the hands, had called the mittens a fault either.
- **The readers are another model, and they worked as v0.82's did.** They are Claude Opus 5.6; v0.87's and the tests before it that are compared here were read by Opus 5.5. They took 0.56 thinking steps and 0.3 seconds a picture (v0.87: 1.13 and 3.6; v0.82: 0.48 and 0.3). So the counts of remarks are not compared with v0.87's directly. For that, v0.87's own 21 set pictures were read again by today's model: the control.
- **They remark far more, and the control says that is mostly the reader.** Odd spots a picture went from 0.48 to 1.65 (1.56 by the first readings of the twenty pictures: a reader with few pictures writes more). On the 19 set pictures that both releases hold, v0.87's readers named 0.63 a picture; today's readers name 1.79 on the very same old pictures, and 1.95 on v0.88's.
- **One yardstick is met: the branch under a thing in a tree has earned a drawing test in v0.89.** It is called odd in 10 of 19 (6 starts a test). It is no worse than it was: today's readers call it odd in 5 of v0.87's old pictures where v0.87's readers named 1. **The bush with no shadow is one reader short.** Two of the test's sixteen readers say it, in 8 pictures (three readers start a test); two more say it in the small readings after the test. Both remarks are true of the drawings.
- **The scorers flagged more doubts:** 122 "unsure", 9.1 per 100 items (v0.87: 7.1). With the full marks that stand beside another reading in the main text halved, all 64 types still pass. With every judgement call halved, 42 pass (v0.87: 50).
- **A grown figure called young first:** once in 112 (v0.87: 9 of 117). The woman in purple, whom 6 of 21 files called so first in v0.87, is called so first in none of 23 (one says "woman or girl", 65).

## The hands, and what the test can say about them

Every person in every picture is drawn again. The set was carried over with the new people (`tools/cycle/carry_over.py`): 17 of its 21 pictures keep their plan, their cast and their places; two keep their plan and stand in new places (`T3_street_s7133`, `T4_street_s663004`); and two no longer place on their old seed and became other pictures with the same events (`T4_playground_s675004` is now `T4_playground_s708004`, and `T4_park_s669004` is now `T4_park_s674004`). A hand that is a few pixels longer or shorter moves a figure's outline, and a full picture is searched again from there.

**The readers' words about hands, all read by hand** (`tpdb_work/v088/hands_words.py`). Beside the three mended cases, those that doubt what a hand does:
- "her two hands are close together and it is a little unclear which one holds it" (42): the dog walker's near hand is closed on the leash, and the free far hand hangs right beside it.
- "The boy's pointing hand is small and his arm is aimed up and to the left" (78).
- "The boy's hands: one hand is clearly on the reel, and the other is hard to see behind it." (48).
- The washing line: "one hand has a finger pointing up past the line, so it is not quite clear whether she is holding the peg, the shirt sleeve or the line itself" (5); "one finger pointing up above the line" (101); a third is not sure which thing she handles (115).
- The watering can: "the grip looks a little awkward but is readable" (10, at the first reading; not said after the mend).
- The hand round the empty cone looks for a moment like a brown scoop (73); a hose and its nozzle "look slightly disconnected" at the hand (31).
- Hands that are hard to see or have no clear task: 51 (at the waist), 92 and 98.

None of these calls a hand badly drawn. Two are worth an eye: the dog walker's two hands, so close that they look like a pair, and the finger over the washing line, which two readers name.

**How the open hand slipped through.** A pose with no line in the table of hand jobs keeps the hand it had, and nothing warned of it. The session had looked at every person in every picture before the test and passed over it, and its report after the test did not name it, though one reader had: "The child's hand on the balloon strings looks open, so the strings seem to rest at the fingers and not to be gripped" (60). All 49 poses that the pictures use were then listed with the hands that have no job. The other such hands are meant to be open or free: they wave, point, reach, throw, catch or hang.

**What the hands still need is Sam's to say.** Sam has said "They look right" of the thumbs (2026-12-21) and of the two reading poses (2026-12-22), and has not said it of the hands in the whole pictures.

## The control: today's reader on v0.87's pictures

Three fresh readers and one scorer, the same model and prompts as the test, on v0.87's 21 set pictures as they were. 19 of them are in both sets by name (`tpdb_work/v088/ctrl88.py`).

| 19 set pictures | v0.87's pictures, v0.87's readers | v0.87's pictures, today's readers | v0.88's pictures, today's readers |
|---|---|---|---|
| Full marks | 240 of 241 | 241 of 241 | 240 of 240 |
| Odd spots a picture | 0.63 | 1.79 | 1.95 |
| Judgement calls per 100 items | 9.1 | 10.4 | 12.9 |
| Words a description | 665 | 699 | 760 |

In the first step the reader, the scorer and the analyst are another model; in the second the drawings change. Chance has its share in both. The second step is partly the way the pictures were dealt: three of the 19 were read last by readers who had one picture each, and such a reader writes more. Before that reading, the same count on the 20 pictures shared then was 1.65 odd spots, 12.1 calls and 705 words.

The old complaints, by one analyst for the test and one for the control, on the pictures that both sets hold; rows where the three differ by two or more:

| Row | v0.87's screen | The same old pictures, today's readers | v0.88 |
|---|---|---|---|
| The branch under a thing in a tree called odd | 1 | 5 | 6 |
| The man in red's moustache named plainly | 1 | 6 | 7 |
| His mark under the nose doubted | 2 | 0 | 0 |
| A lamp post called odd | 0 | 3 | 1 |

## The old complaints, counted by one brief

One analyst read all 124 files with v0.87's brief, word for word but the folder, the count and the picture lists (`tpdb_work/v088/oldc_brief_v088.txt`). It read before the five balloon pictures were read again; the session read those five itself, and no count below changes. Of the 207 quotes in its table 202 are in the files as they stand and 5 in the first readings (`vision/v088/first/`). Only rows that moved, or that the last list asked to count again:

| Row | v0.82 | v0.83 | v0.84 | v0.85 | v0.86 | v0.87 | v0.88 |
|---|---|---|---|---|---|---|---|
| The branch under a thing in a tree called odd | 9 of 19 | 3 of 19 | 0 of 19 | 2 of 19 | 5 of 19 | 4 of 19 | **10 of 19** |
| The dog on the hose said plainly to stop the water | 5 of 5 | 1 of 5 | 1 of 5 | 0 of 5 | 1 of 5 | 1 of 5 | 5 of 5 |
| Taking the washing down offered beside hanging it up | 5 of 5 | 1 of 5 | 1 of 5 | 0 of 5 | 1 of 5 | 0 of 5 | 4 of 5 |
| Pulling the flower up offered beside planting it | 2 of 5 | 0 of 5 | 1 of 5 | 2 of 5 | 2 of 5 | 1 of 5 | 3 of 5 |
| The pointer at another thing, or his target unclear | 5 of 5 | 1 of 5 | 1 of 5 | 3 of 5 | 0 of 5 | 1 of 5 | 4 of 5 |
| The rod very long, or the fisher's place odd | 2 of 5 | 1 of 5 | 0 of 5 | 1 of 5 | 0 of 5 | 1 of 5 | 4 of 5 |
| The pan's water odd | 3 of 5 | 1 of 5 | 1 of 5 | 1 of 5 | 4 of 5 | 1 of 5 | 3 of 5 |
| The kite's string odd | 2 of 10 | 5 of 10 | 0 of 10 | 0 of 10 | 6 of 10 | 3 of 10 | 5 of 10 (each time: it passes in front of the fence) |
| The watering can low, hidden, or its water a jet | 3 of 10 | 0 of 10 | 2 of 10 | 1 of 10 | 3 of 10 | 5 of 10 (1 by the line before) | 1 of 10 |
| A lamp post called odd | 0 of 30 | 1 of 34 | 1 of 31 | 1 of 28 | 2 of 32 | 3 of 29 | 4 of 28 |
| Someone at the very edge of the pond | 0 of 30 | 0 of 34 | 3 of 31 | 6 of 28 | 7 of 32 | 5 of 29 | 0 of 28 (2 by the line of v0.84 to v0.87: 9, 51) |
| A walker's direction unclear | 0 of 128 | 7 of 134 | 5 of 120 | 6 of 125 | 8 of 135 | 5 of 121 | 0 of 124 |
| Nothing else moves in the wind | 3 of 5 | 1 of 5 | 0 of 5 | 1 of 5 | 1 of 5 | 2 of 5 | 3 of 5 |
| A swing that hangs straight though it moves | 2 of 5 | 1 of 5 | 2 of 5 | 1 of 5 | 2 of 5 | 2 of 5 | 0 of 5 |
| The hose's bulge unclear, or read as something else | 2 of 5 | 4 of 5 | 3 of 5 | 5 of 5 | 2 of 5 | 4 of 5 | 0 of 5 |

In four of these rows (the branch, the hose, the washing and the walker) v0.88 stands with v0.82 and apart from the five tests between. The rows on the pond's edge and the watering can moved at least partly because an analyst drew the line elsewhere, so they are no sign either way. That is one more sign that the reader moved the counts and not the drawings. Every one of these events has full marks.

## The list for v0.89

What v0.89 draws is for Sam to set. The readers' counts say only which rows have earned a test.

| Row | What | How many | Next |
|---|---|---|---|
| R1 | The hands | No reader calls one misshapen; three hands that were wrong are mended | **For Sam's eye first**, in the whole pictures. To look at: the dog walker's free hand right beside the one on the leash (42); the finger over the washing line (5, 101); the small pointing hand (78). After any new pose, list the poses that leave a hand without a job |
| R2 | "Other issues" in the drawings | Sam's words of 2026-12-18; not yet named | Sam names them |
| R3 | The bush with a round bottom and no shadow | Said to float or sit above the grass, or to look like a cut-out, by two of the test's sixteen readers in 8 pictures (11, 23, 53, 76, 80, 81, 94, and 86 at its first reading), and by two more in the small readings (15, 117). v0.82: two readers, 14 pictures | **One reader short of the yardstick (three of the test's own readers).** True of the drawing, and said in two tests now, so it is Sam's to choose: test a bush with a flat bottom and a shadow, or leave it |
| R4 | Other things without a shadow, while people, animals, one big tree and some things (the seesaw, the wheelbarrow, the watering can, a ball) have one | The slide, the swing set, the sandpit, the bin, the bench, the rock, the lamp and the pots: 19 pictures, by a loose word rule | True of the drawing. If R3's shadow is tested, think of these too, in the style of the shadows already there; one for the bush alone would leave the rest standing out more |
| R5 | The branch under a thing in a tree | 10 of 19: on top of the leaves, stuck on, a shelf, a notch in the leaves | **The yardstick is met (6): test a new drawing.** Two were tested before and not taken (v0.68, v0.70). The control has 5 of 12 on the old pictures, so set the new branch against the old one with today's readers, never against v0.87's count |
| R6 | A bush behind a bench that seems to sit on its back | 6 pictures (10, 26, 34, 45, 92, 123), 4 readers | New. The bush's foot is hidden by the bench. A placing rule could keep a bush from standing right behind a bench |
| R7 | The keys of a carried picture | Three set pictures ask other things of the setting than in v0.87 (`T1_street_s6131`, `T3_garden_s8113`, `T3_street_s7133`) | **Still a decision for Sam:** leave the choice to the planner, as now, or pin a carried picture's items to the last release's |
| R8 | What a helper is sent about the work folder | The list of changed files reached every helper; it named the cast's builder, the renderer, the drawings' checker and the packing script, and no drawing | **Still a question for Sam:** a commit on this computer before the test would empty the list |
| R9 | The readers | Claude Opus 5.6, 0.3 seconds of thinking a picture | Compare v0.89 with v0.88. If the model changes again, read the last release's set again with the new one first |
| R10 | The dustpan beside the heap | Nobody holds it: 3 readers (62, 74, 123), two of them with its handle in the air; hard to make out: 2 (52, 106) | New. Lay it flat, or put it in a hand |
| R11 | The notch at the top of the giant fork's handle | 2 readers (52, 123), "almost like a spanner end" | New, and true of the drawing. Round the handle's end |
| R12 | The park's lamp post | 4 of 28: three stand on the grass away from the path (54, 71, 108), one is very tall (16) | Over its range a third time running. Look at where it may stand |
| R13 | The pan that pours more than it could hold | 3 of 5 (32, 59, 93) | Full marks. A narrower sheet was tested in v0.66 and not taken. Leave |
| R14 | The kite's string in front of the fence | 5 of 10, called odd by the brief's line and by no reader's own word | Leave |
| R15 | An action and its reverse: planting or pulling up, hanging up or taking down; the pointer's target | 3, 4 and 4 of 5, each under "unsure" only | A still picture cannot tell them apart. A note for the pilot's scoring |
| R16 | Rows back in their ranges: a walker's direction, the pond's edge, the watering can's water, the woman in purple, the man in red's mark | 0, 0, 1 of 10, 0 of 23; the moustache is now named in 22 of 25 | Leave |
| R17 | Still open, tested earlier and not taken | As in `flaws_v087.md` R24 | Leave, unless a new idea comes up |

Smaller remarks, two to five pictures each, at things drawn as before: a market stall with nobody serving (14, 89, 114); a goat in a town park (21, 61, 73, 111); swept leaves with no tree they came from (6, 55, 74, 94); a path with one lopsided side (45, 101, 110); a dark smudge on the birdhouse (40, 85, 106); a sandwich that takes a moment to make out (29, 117); an upturned bucket that could be a tall hat (29, 51, 73, 87, 117).

## Notes on the test and the scoring

- **K1. The model.** Every reader, scorer and analyst was Claude Opus 5.6 (`claude-opus-5-6`) at the effort setting xhigh, read back from each one's own record. The app was version 2.1.354.
- **K2. What a reader was sent.** Against v0.87's readers: five lines of the standing instructions differ (what the app says of the model, nothing about pictures) and twenty lines of the tools' own texts; a paragraph on working through the shell is new, and a short note on slow commands is gone. The app again puts a note ahead of the work with Sam's last words: "They look right" and "Start the blind test" for the test, "Fix both spots" for the second reading, and none of Sam's words for the third. No drawing, event or finding is named in what they were sent.
- **K3. One picture at a time.** Each reader opened only its own pictures. No two descriptions are near copies. Words a description: 324 to 1,269, 628 on average.
- **K4. The deal.** Sixteen readers with seven or eight pictures each. No reader holds a v0.87 bundle. The second reading had five readers with three pictures each, the third five readers with one each, and each had one scorer.
- **K5. The clouds** are named in all 108 pictures that ask for them.
- **K6. A habit of the readers.** Files that say nothing floats or passes through anything: 19 of 124, 15% (v0.87: 53%; v0.82: 12%).
- **K7. The analyst's lines.** It counted a remark that calls a thing odd and then plausible, and listed apart a remark that ends in a normal reading. For the kite's string it counted five that pass in front of the fence, which no reader calls odd. It set apart a figure said to stand at the pond's edge (9), which the analysts of v0.84 to v0.87 counted.
- **K8. Judgement calls.** Six full marks stand beside another reading in the main text (1, 3, 23, 56, 83, 106), 13 are for a near word, and 122 stand beside a reading offered only under "unsure".

## The set, the planner and the library

- **Placement revision 81, as in v0.87.** The scenes' code changed in two places, both for the hands: whoever rides the low end of the seesaw at play has a pose of its own (`seesaw_ride`), and so has whoever wheels a barrow (`walk_barrow`).
- **New probes:** 65 garden, 22 park and 16 playground, on seeds from 138000. With the set, every event type is in at least five pictures and every animal angle in at least two.
- **The planner's numbers were left as they are,** as in every release that carried its set. 31 of the 252 measured values moved by 0.002 or more, the largest by 0.03.
- `verify_all` rebuilds the set's 21 pictures exactly, and `verify_probes` the 103 probes.
