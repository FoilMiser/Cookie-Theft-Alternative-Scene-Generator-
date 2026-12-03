# v0.59 blind screen: what it found (the work list for v0.60)

The v0.59 screen read the set's 21 pictures and 118 probes with the readers' prompt of v0.48 and the scorers' prompt of v0.58, both unchanged (`screen_prompts.md`). There were eighteen readers, thirteen of eight pictures and five of seven, and six scorers, five of 23 pictures and one of 24. Nothing was mended, swapped or read again after the screen: every number here is the first and only count.

v0.59's brief was Sam's: "Go for v0.59", the list of `flaws_v058.md`. Each drawing was read blind before it went into scenes, in v0.58's own pictures built again (144 readings in one round, a reader's pictures of a thing all of one arm); `isolation_v059.md` has the bench. What came of it:
- **the heavy seesaw's child** leans to the man over the handle and holds both arms out to him, with a wider open mouth;
- **the floating box** is level and has a small bird at rest on its top. The level box alone, which the list had asked for, had been the drawing in v0.41 and had lost;
- **the two owners** (the barrow's pusher, the bicycle's owner) stand on walkable ground and keep off a flown kite's string as it is drawn; **the thrown ball** keeps off the fence's foot line; **a forced set** that holds the stopped hose beside the frying pan no longer stops the build;
- **read and not taken:** new arcs for the sprinkler's water, which read no better than the old. **Written, priced and not taken:** a rule that keeps a swing and the washing out of the blown cap's way.

**A like-for-like release a third time.** The planner's priors were left as they were and every record of v0.58 was built again under revision 53 from its own regeneration data (`tools/cycle/carry_over.py`). Of v0.58's 138 pictures, 127 came back to the pixel, the whole set among them; ten probes were drawn again or moved, each with its own templates (the five heavy seesaws, four floating boxes and the park whose barrow stood by a kite's string); one probe was replaced, a floating box under the sun where the bird would have touched a ray, by the same three templates on another seed; and one probe with the box in a park was added. The library was kept: v0.58's files for every pose that was not drawn again, after a render of all of them from the new cast had differed only in the renderer's noise (46 of 812 files, 494 pixels in all; the check of the time compared outlines only and reported four pixels of two variants).

## Headline (the 21 pictures of the set)

| | v0.55 (21) | v0.56 (21) | v0.57 (21) | v0.58 (21) | v0.59 (21) |
|---|---|---|---|---|---|
| Things | 0.954 | 0.943 | 0.926 | 0.953 | 0.944 |
| Actions | 1.00 | 0.996 | 1.00 | 1.00 | 1.00 |
| Inferences | 0.953 | 1.00 | 1.00 | 1.00 | 0.983 |
| Contradictions | 0.946 | 0.982 | 1.00 | 1.00 | 1.00 |
| All items | 0.972 | 0.975 | 0.971 | 0.982 | 0.977 |
| Misread items | 1 of 286 | 0 of 277 | 0 of 277 | 0 of 277 | 0 of 277 |
| Readers' remarks per picture (all screened pictures) | 2.44 | 2.73 | 2.47 | 2.37 | 2.45 |
| Oddities per picture, as logged by the scorers | 0.4 (at most 2) | 0.5 (at most 2) | 0.3 (at most 2) | 0.1 (at most 2) | 0.3 (at most 2) |

The set is v0.58's to the pixel, so this is a second reading of the same 21 pictures by other readers. Seven of its 277 items are under full marks: the clouds, left out in six pictures (14, 20, 35, 88, 136, 137), and one half mark on an inference, the cat on the fence in the tier-4 garden's isomorph (137). R1.

The scorers logged four oddities in the set's 21 pictures and 35 in the 118 probes, 0.3 a picture over all 139 (v0.58: one and 19 in 138, 0.1). The prompt's sentence on oddities is unchanged and 127 of the pictures are the same, so the rise is the scorers' and the readers': two scorers logged eleven each and one nine, and the other three two or three. K3.

Across all 139 pictures, 1,435 of the 1,469 scored items had full marks (v0.58: 1,442 of 1,458), and none was misread. The 34 under full marks:
- **Thirty on the clouds and three on a tree,** all zeros on setting items that a reader left out. Three readers left the clouds out of all or all but one of their pictures (22 of the 30), and one of them left out the three trees. v0.58 had fifteen such zeros and v0.57 forty. It is a reader's habit and not a drawing's fault.
- **The cat's inference, one half mark** (137): "- The cat on the fence could be stalking the bird or just walking." The picture is v0.58's to the pixel and read in full then. R1.

The scorers gave five, two, nine, one, one and sixteen under full marks, of 243, 259, 241, 222, 243 and 261.

**The gate.** All 64 templates pass, as in v0.57 and v0.58. Sixty-three read 1.00 and one is under it, `cat_stalks_bird` at 0.958 on twelve items in four pictures. `seesaw_heavy`, at 0.967 in v0.58, reads 1.00 on fifteen items in five pictures. Every template was judged in at least three pictures (11 in three, 11 in four, 15 in five, 15 in six, 5 in seven, 2 in eight, and one each in nine, eleven, twelve, seventeen and twenty-two). All 19 (template, angle) pairs pass (`v059/gate_yaw.json`).

**What the full marks rest on.** The scorers flagged 82 full marks as judgement calls (15, 12, 14, 8, 13 and 20), for 70 in v0.58:
- **4 where the free description or the inventory sets another reading beside the target** (`two`; v0.58: 3): the jumping child twice (21: arms up, cheering or waving, and no jump said; 120: the same, with jumping offered as well), the heavy seesaw's child once (60: "with her mouth open as if surprised or calling out") and the frying pan once (65, a frying pan or a saucepan). The floating box, which had two in v0.58, has none. With these halved 63 of the 64 templates pass: `jump` falls to 0.8 on its five items. R2.
- **72 where the description gives the target plainly and the unsure section offers another reading** (`unsure`; v0.58: 58). By template: the kite in the tree seven; the lost balloon six; the heavy seesaw four; three each for the washing, the floating box, the begging dog, the thief bird, the ball in the tree, the stopped hose, the fish in the tree, the fork and the ice cream; and smaller counts. With `two` and `unsure` halved together, 51 of the 64 pass (55 in v0.58), and the thirteen under 0.9 are `hang_laundry` 0.75, `jump` 0.8, `kite_in_tree` 0.806, `balloon`, `dog_wants_walk`, `fish_in_tree`, `seesaw_heavy` and `sweep_fork` 0.833, `lost_balloon` 0.857, `cat_stalks_bird`, `dog_begs` and `feed_birds` 0.875 and `water_upward` 0.889.
- **6 on a near word or a target partly said** (`near`; v0.58: 9): the thief bird three times (about to take), the giant fork once (a giant garden fork), the ice cream once (held, not said to be eaten) and the heavy seesaw's man once (his looking up not said). With all 82 halved, 49 of 64 pass (v0.58: 54).

The six scorers flagged `unsure` 13, 12, 9, 8, 12 and 18 times. On 127 pictures that are the same to the pixel the count rose from 58 to 72: the flags are the scorers' own. K1.

## What the screen says of the cast

- **The grown figures.** The scorers wrote a word under `who` for eight actions in seven pictures: a man called a boy four times (eating an ice cream, 52; carrying a bag, 95; 108; looking into the hose's nozzle, 109) and a woman called a girl four times (71, 75, 84, 109). By the first inventory line that names each figure's clothes, the four grown figures are called by a young name first in 7 of their 124 pictures, as in v0.58: the woman in purple in 4 of 29, the man in the red shirt in 3 of 29, the woman in the yellow dress in none of 34, the man in green in none of 32. It is the same two figures in the fifth screen running. O1.
- **The child on the heavy seesaw.** Two oddities are logged of her, where v0.58 had none of any seesaw: her legs dangle to the side and she looks insecurely seated (60), and her arms reach past the handle (89). R3.
- **Every animal's item has full marks but the cat's inference.** Nine oddities were logged with an animal in them: a goat in a park and its rope, four times in three pictures; a bird large beside a sandwich, a bird's wing, a bird's branch drawn over the leaves, a duck's wake on the sand and a puppy small enough to be a toy. v0.58 had five.
- **No oddity is about the bird on the box,** in six pictures.

## The v0.58 list

`R` rows were at the gate or its edge; the counts in brackets are items and pictures.

| v0.58's row | The bench | In v0.59's screen |
|---|---|---|
| R1: the heavy seesaw's child, not said to be stuck in two pictures of five (0.967) | Both arms held out, leaning: stuck or kept up in 17 readings of 18 and by six readers of six, for 11 of 18 and four of six | **`seesaw_heavy` 1.00** (15, 5). "Stuck" stands in the description in four pictures of five and in the unsure section of the fifth: "A large man in a green shirt and beige trousers sits on the low end, which is down on the ground, so the girl is stuck up in the air." (34). Six calls, one `two`. R3 |
| R2: the floating box, "floating/falling" in the description itself in two pictures of five | Level, with a bird at rest on it: floats with no falling reading in 16 readings of 18, for none of 22 | **`floating_box` 1.00** (18, 6) with no `two` and three `unsure`. No reading of the six has it falling: "Up in the sky, above the fence, a cardboard box floats in mid-air with a small grey bird sitting on it — it has no support and this looks impossible." (22). R4 |
| R2: the other seven strict-count templates | Left | Hedges of the unsure section again, 72 in all. K1 |
| R3: the wheeled barrow's leftovers, and the owners' rules | Not read. The owners already passed a figure's rules; a walkable ground point and the kite's string as drawn were added | `square_wheel` 1.00 (33, 11). Of the six wheeled barrows the wheel is wrong in the description in four and only in the unsure section in two, both one reader's (107, 111). In the park that moved no reader puts the string near the pusher; one finds the kite far away for its string (111). O6 |
| O1: grown figures called young first | Not drawn | 7 of 124 for 7 of 124. O1 |
| O3: the wind moves the cap and nothing else | A rule written and not taken | Three remarks in three pictures (11, 64, 118). O3 |
| O5: the sprinkler's spray lands short | New arcs: a doubt in 2 readings of 18, for none of 18 fresh readings of the old drawing | Not taken. No scorer logged it in the seven pictures; one reader has the arcs passing through a swing's frame (53). O5 |
| O2, O4, O6, O7 | Left | The goat four times, the seep at the hose's reel three times, the clouds and trees 33 times |
| K1, K2: both flags and the `who` field kept | | 4, 72 and 6; eight words under `who`, seven by the hand count. K1, K2 |
| K3: "calling out" in the child's item | The drawing now says it: offered by six bench readers of six | "calling out" or "calling" in four of the five readings, each beside surprised or alarmed |
| Not done: a forced set that stopped the build; the fence's foot line | Both done | `play_catch` 1.00 (12, 6), no flag |

## A second reading of 127 pictures, and a first of ten

**The 127 that are v0.58's to the pixel.** 1,296 of 1,340 items have the score they had, 14 are higher and 30 lower. Forty-three of the 44 are the clouds or a tree; the other is the cat's inference, a full mark then and a half now. Apart from the setting items, a fourth set of fresh readers and scorers moved one item of 1,340.

**The ten that were drawn again or moved.** 100 of 102 matched items have the score they had. One is higher: the heavy seesaw's inference in the playground that had v0.58's half mark (89), in full now. One is lower, the clouds (`tools/cycle/retest.py`).

## After the screen

Nothing was mended, swapped or read again. The count is the first and only one.

## What reads least well (the v0.60 list)

| | Template | v0.59 | What the readers wrote | For v0.60 |
|---|---|---|---|---|
| R1 | `cat_stalks_bird` | 0.958 (12 items, 4 pictures); 0.875 with its `unsure` flags halved | "- Top of fence, centre: grey cat creeping along toward the bird." (137) | One reader of four sets walking beside stalking, in a picture that is v0.58's to the pixel and read in full there. The doubt is not new: in v0.57, with the kite's child drawn another way, the cat's two items also had full marks, and the scorer flagged both as standing beside another reading. Two more of the four carry an `unsure` flag. Look at the cat on a fence's top large: a walk along a rail and a stalk differ by the crouch and the lowered head. Bench a lower crouch only if the next screen has it again; one half mark in four readings is within a reader |
| R2 | `jump` | 1.00 (5 items, 5 pictures); 0.8 with its two `two` flags halved | "- Girl in pink dress, front centre-right: both arms up in the air, smiling, as if cheering or jumping." (120) | The only template that the strict count takes under 0.9. In two pictures of five the child with both arms up is cheering or waving and the jump is not said or is one of three. Measure how far the feet are off the ground and whether a ground shadow shows the gap, in the five pictures, before drawing |
| R3 | `seesaw_heavy`, the child | 1.00 (15 items, 5 pictures); 0.833 with `two` and `unsure` halved | "- The girl could be happily up in the air or alarmed at being stuck; her open mouth and outstretched arms could be read either way (excited, or asking to be let down)." (89) | She is said to be stuck now. What the new child brings is in every unsure section: the wide mouth is delight or fear (17 bench readings of 18, all five of the screen), and she no longer holds the handle ("- Her arms reach past the seesaw handle rather than clearly gripping it, so she may not be holding on.", 89). The mouth is `TPDB_STUCK59_P`'s `mouth`: bench the pose with the calling face's own mouth, and with worried brows, a reader in one arm only |
| R4 | `floating_box` | 1.00 (18 items, 6 pictures) | "One reading: the box is far away behind the fence on something hidden; but nothing supports it, so it reads as floating." (15) | No falling reading is left. A hidden support (four) or a mistake of the drawing (four) is offered in the unsure section of all six pictures. Leave. Not read: the level box without the bird; a street's box, which keeps v0.58's drawing; a picture that also holds a perched or a stalked bird |

## Unintended oddities

Grade A is a remark in five or more pictures, or one that touches what a figure is; B in three or four; C in one or two.

| | Grade | What the readers wrote | Pictures | For v0.60 |
|---|---|---|---|---|
| O1 | A | Grown figures called young first, 7 of 124: the woman in purple a girl in four of her 29 pictures, the man in the red shirt a boy in three of his 29 | 52, 71, 75, 84, 95, 108, 109 | The fifth screen at about one picture in twenty, on the same two figures. It costs no mark. A drawing of the two is the mend, and a bench of faces is a release of its own: it is the largest thing left on this list |
| O2 | B | A goat tethered in a park is unusual; its rope hard to follow | 48, 70, 112 | As in the last three screens. Left |
| O3 | B | The wind moves one cap and nothing else; a sunny sky in a strong wind; a swing that hangs tilted | 11, 64, 118 | Three pictures of the cap's five. A rule of place cannot reach it (`isolation_v059.md`): the wind is drawn across the whole picture on purpose. What would: fewer marks of wind away from the cap. Look before drawing |
| O4 | B | Water at the hose reel: a leak, a puddle | 38, 99, 109 | Three pictures now, for two. The seep is the cue that the tap is on. Look at whether a wet patch under the tap would say it better than a puddle at the reel |
| O5 | C | The sprinkler's arcs pass through a swing's frame and read as hoops or wires | 53 | One picture. The arcs' own drawing was benched and left |
| O6 | C | A picnicker's face and legs (4); a red cap on an older woman (46); a balloon's string merged with the hand (49) or hard to follow (104); a boy over the pond's edge (56); a pink fence (61); a watering can cut off at its base (69); a walker's direction (73) or twisted pose (75); a child above the slide's chute (87); a bicycle over its owner's legs (88); a woman at the bench's end (90); a roller's handle (101); the barrow's shape (107); a kite far for its string (111); jeans on one peg (132) | as given | None is in two pictures |
| O7 | C | Notes for the pilot: the setting's clouds and trees are left out by some readers and named by others (33 zeros; 15 in v0.58, 40 in v0.57) | 33 items | None for the drawing. The pilot's scoring should say whether setting items count |

## Keys and scoring

| | What | For v0.60 |
|---|---|---|
| K1 | The `unsure` flag rose from 58 to 72 on pictures of which 127 are the same to the pixel, and the six scorers gave 8 to 18 | It counts the readers' hedges as the scorers hear them. Keep it, report it, and do not gate on it or compare it between screens |
| K2 | The `who` field has eight words and the hand count seven: "girl or woman" is a word outside the names to the scorer and a grown name to the hand count | Keep both for one more screen, then retire `tools/cycle/who_cmp.py` |
| K3 | The scorers logged 39 oddities for 20, with the same sentence in the prompt and 127 pictures unchanged; two scorers logged eleven each | An oddity count compares scorers, not releases. Say so wherever two screens stand side by side |
| K4 | The strict count by `two` alone moved from 64 to 63 on a template nobody touched, by two flags of four | It is a count of four. Report the flags by template, as here, beside the number |

## Placement, priors and the library

Revision 53 (`scenegen/scene.py`, its header comment). All sixteen cells and all five isomorphs are v0.58's to the pixel.

- **The priors were left** for the third release. The calibration measured with the new cast under revision 53 moved in 7 of its 252 numbers, the floating box's four and the heavy seesaw's three. By it the floating box's prior would move (its salience term from -0.38 to -0.31) beside the five that v0.58's calibration would move, and `pan_watering`'s still has no second cue. A release that builds a new set should take all seven (`tools/cycle/calib_cmp.py`, `set_prior.py`).
- **The library was kept**, not rendered again: `lib059` is `lib058`'s files without the pose that was drawn again. A render of every one of v0.58's variants from the new cast, as a check, differed from the kept files in the renderer's noise (46 of 812 files, 494 pixels in all, at most 65 in one file; the check of the time reported four pixels of two variants, because it compared outlines only).
- **A third like-for-like release** reads the same pictures a third and fourth time. It shows what a mend did and how much two sets of readers differ; it does not show the generator on new plans. v0.56 was the last new set.
- **Not done:** the gap between a kite's string as tested and as drawn holds for every figure placed after a flown kite, not only the two owners. Nothing keeps the box with its bird out of a picture that holds a perched bird, the thief bird or the stalked bird. A forced set with two templates that share a claim on one thing fails after fourteen layouts a seed where it could be refused at once.
