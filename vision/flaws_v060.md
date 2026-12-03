# v0.60 blind screen: what it found (the work list for v0.61)

Eighteen readers described the release's 139 pictures (21 in the set, 118 probes) and six scorers marked the descriptions. The prompts are v0.59's, unchanged (`screen_prompts.md`). Nothing was mended or read again after the screen, so every number here is the first and only count.

## In short

- **All 64 templates pass the gate.** Of 1,469 items, 1,467 have full marks and two have half. None was missed or misread.
- **The readers changed, so counts of doubts and oddities cannot be compared with earlier screens.** The next section says how we know.
- **Four things were drawn again:** the frightened child on the seesaw, the jump, the stalking cat and the stopped hose. All four were read blind first (`isolation_v060.md`).
- **Two of them brought something new to mend:** the jump is too high above its shadow, and the tap stands too close to the corner of the wall.

## The readers changed

122 of the 139 pictures are v0.59's to the pixel, and 115 of them are v0.58's too. These 115 were read by three sets of readers, with very different results:

| The same 115 pictures, read for | v0.58 | v0.59 | v0.60 |
|---|---|---|---|
| Words in a description | 331 | 341 | **474** |
| Setting items left out (clouds, trees) | 14 | 26 | **0** |
| Doubts in the unsure section (`unsure` flags) | 39 | 54 | **103** |
| Another reading in the description or the inventory (`two` flags) | 1 | 1 | **13** |
| Oddities logged by the scorers | 17 | 30 | **178** |

On all 122 the change from v0.59 to v0.60 is the same: 342 to 473 words, 29 to 0 items left out, 58 to 107 `unsure` flags and 31 to 184 oddities.

A picture that did not change cannot be read so differently because of its drawing. The readers changed, and the scorers may have changed with them. The readers and scorers are Claude agents on the `opus` setting. The version behind that setting is not recorded, and it has most likely changed between v0.59 (November 21) and v0.60 (December 3). Remarks per picture have moved like this before: 4.7 to 6.4 in v0.5 to v0.9, 5.1 to 5.9 in v0.24 to v0.30, 2.3 to 3.3 from v0.40 to v0.59, and 5.1 now. What follows from this:

- **What still compares:** item scores. On those 122 pictures 1,227 of 1,257 items kept their score. Of the other 30, 29 are clouds or trees that are now named.
- **What does not compare:** flags, oddities, remarks, the strict count, and how grown figures are named. v0.60 starts a new baseline for all of them.
- **The bench is safe.** Its readers are of the same kind for every arm, and the old drawing was read again beside the new ones.

## Headline (the 21 pictures of the set)

| | v0.56 | v0.57 | v0.58 | v0.59 | v0.60 |
|---|---|---|---|---|---|
| Things | 0.943 | 0.926 | 0.953 | 0.944 | 1.00 |
| Actions | 0.996 | 1.00 | 1.00 | 1.00 | 1.00 |
| Inferences | 1.00 | 1.00 | 1.00 | 0.983 | 0.983 |
| Contradictions | 0.982 | 1.00 | 1.00 | 1.00 | 1.00 |
| All items | 0.975 | 0.971 | 0.982 | 0.977 | 0.998 |
| Misread items (of 277) | 0 | 0 | 0 | 0 | 0 |
| Readers' remarks per picture (all pictures) | 2.73 | 2.47 | 2.37 | 2.45 | 5.08 |
| Oddities per picture of the set | 0.7 | 0.6 | 0.0 | 0.2 | 1.9 |

The rise in things is the clouds and trees, which these readers never leave out. It is not a better drawing.

**The two items under full marks:**
- **The lost balloon** (pic_20, a picture that did not change): the reader wrote "reaches up sadly as a blue balloon floats away" and never said that the boy let go.
- **The heavy seesaw's inference** (pic_129): "She may be asking to be let down, or may be about to fall off." Nothing is said about the man's weight.

**The gate.** 62 templates read 1.00, `lost_balloon` 0.976 (7 pictures) and `seesaw_heavy` 0.967 (5 pictures). Each template was read in at least three pictures. All 19 (template, angle) pairs pass.

**What the full marks rest on.** The scorers flagged 146 full marks as judgement calls: 16 `two`, 124 `unsure` and 6 `near`. With `two` halved, 61 of the 64 pass (`hang_laundry` 0.75, `ducks_swimming` 0.875, `ducks_bread` 0.889). With `unsure` halved as well, 36 pass. Those are the new readers' doubts; v0.59's numbers were 63 and 51.

**Grown figures called young.** One action of the whole screen has a word outside its names ("young man or boy", pic_47). The hand count is 0 of 124, after 7 of 124 in v0.58 and in v0.59.

## The four things that were drawn again

| | The bench (new drawing against old, same readers) | In the screen |
|---|---|---|
| The child on the seesaw (`seesaw_heavy`) | A happy word 1 of 12 (old 8); a fear word with no doubt 9 (old 0) | Five of five readings say worried, scared, frightened or upset. One offers a happy reading in the unsure section: "or reaching in excitement" (129); one offers play (60). Two of five say "stuck" (34 plainly, 97 "seems stuck"); v0.59's readers said it in five of five, once only in the unsure section. On the bench, with the same readers, "stuck" said plainly rose from 6 of 12 to 10, so the fall may be the readers and not the drawing |
| The jump | A jump with nothing beside it 8 of 12 (old 1) | Five of five say she or he jumps or leaps, and nobody says waving. In the unsure sections cheering is offered once (120), dancing twice (88, 120) and floating three times (21, 94, 120) |
| The cat (`cat_stalks_bird`) | A stalking word with no doubt 12 of 18 (old 7) | 1.00 in four pictures. One doubt: "or just walking low; stalking seems most likely" (110) |
| The stopped hose (`blocked_hose`) | The dog said plainly, and no leak named, 10 of 12 (old 2). The dog alone, leak or no leak, 10 (old 9) | 1.00 in five pictures. No leak in any of them. The tap's place is found odd in four (74, 84, 99, 109), all in the unsure section |

Also in the code: a forced set whose two templates claim the same thing is refused at once, and a rule that keeps the floating box away from other birds is written and switched off.

## The v0.61 list: what reads least well

| | Template | v0.60 | What the readers wrote | For v0.61 |
|---|---|---|---|---|
| R1 | `seesaw_heavy` | 0.967 | "She may be asking to be let down, or may be about to fall off." (129) | She looks frightened now. Two of five readings say "stuck"; see above for why that may be the readers. Give her a hold on the handle without the pointing arm that lost on the bench. Every one of the five says she is not holding on |
| R2 | `jump` | 1.00 | "The girl is quite far above her shadow, so she looks as if she is floating a little." (120) | Lower the jump. Keep the star. The gap under the feet is 35 to 43 pixels; the old drawing had 25 to 31 |
| R3 | `blocked_hose` | 1.00 | "The tap seems to stand in the air next to the corner of the house, held up by the hose, rather than fixed on the wall." (74) | Move the tap in from the corner, and draw the plate that fixes it to the wall. The bulge is also read as a fitting (38, 74, 84, 99) |
| R4 | `ducks_bread`, `ducks_swimming` | 1.00 | "Duck (or white goose)" (27) | Five of the 16 `two` flags are a duck or a goose (27, 56, 67, 92, 138). Draw the duck smaller, or with a duck's colours |
| R5 | `hang_laundry` | 1.00 | "The man at the washing line could be hanging clothes up or taking them down; because they are dripping wet, hanging them up is more likely." (23) | Three `two` flags (3, 39, 57). The drips and the full basket already answer the question. Leave |
| R6 | `lost_balloon` | 0.976 | "reaches up sadly as a blue balloon floats away" (20) | One reading of seven. Leave |

## Oddities

The scorers logged 214 (40 in the set, at most three a picture) in 115 of the 139 pictures. The readers notice far more than before, so most of these are old drawings. Some (the goat, the pink fence, the cap) came up in earlier screens too. The count is of logged oddities. These come up in three pictures or more:

| | Pictures | What the readers wrote | For v0.61 |
|---|---|---|---|
| O1 | 7 | The thief bird or its sandwich is too big, in all six of its pictures (20, 35, 50, 81, 90, 131). Another bird is too big in 124 | Draw all of them smaller |
| O2 | 6 | The swing moves sideways along its bar while the child faces us (40, 43, 51, 59, 78, 105) | Draw the swing from the side, or turn the frame |
| O3 | 6 | The swing does not fit its wide frame: off the middle (72, 78), one seat only (32, 129, 135), ropes bunched in the middle (43) | Narrow the frame, or hang a second seat |
| O4 | 5 | The seesaw has a handle at one end only (34, 60, 89, 97, 129; logged in four, 97 is in the reader's text) | Draw the second handle |
| O5 | 5 | The pram's wheels do not touch its body: a gap and no axle (44, 58, 121, 135, 138) | Draw the axle. A short job |
| O6 | 5 | The house window is blue under a grey sky (24, 71, 83, 117, 133) | Tint the glass with the sky. A short job |
| O7 | 5 | The duck's wake lines run over the sand (42, 56, 67, 92, 138) | Cut them at the water's edge. A short job |
| O8 | 5 | The wheelbarrow's shadow lies beside its wheel (1, 45, 107, 111, 134) | Put it under the wheel. A short job |
| O9 | 5 | A goat tied up in a park is unusual (19, 48, 70, 112, 115) | As in the last four screens. Leave, or give it a farm |
| O10 | 5 | The slide's end stops above the ground (12, 34, 116), or the child sits on its edge (12, 31, 87) | Draw the foot of the slide on the ground |
| O11 | 4 | A pink fence (40, 61, 101, 103) | Paint it another colour |
| O12 | 4 | A cap that does not suit the woman who runs after it (11, 43, 46, 118) | Give the blown hat to a person it suits |
| O13 | 4 | An unreadable mark where a hidden arm or hand would be (2, 4, 5, 8; a fifth reader, 75, describes one too) | Look at them large |
| O14 | 4 | A pile of leaves with no tree that shed them (1, 17, 22, 103) | Leave, or put it under a bare tree |
| O15 | 3 | A bench in front of the house door (50, 81, 131) | Keep the bench off the door. A short job |
| O16 | 3 | A dog whose eyes look closed (79, 120, 126 are logged; ten more readers write it of an awake dog) | Look at the dog's eyes large |
| O17 | 3 | The picnic blanket's stripes stick out past its edge (29, 70, 77) | Clip them. A short job |
| O18 | 4 | What the hands at the washing line hold (3, 23, 106, 127) | Draw a peg in the second hand |
| O19 | 4 | A thing with no shadow (44, 72, 78, 121) | Draw the shadow. A short job |
| O20 | 3 each | A pram that crosses the path (44, 121, 138); a hole hidden by the spade (23, 55, 134); a bird hard to read (21, 30, 124); an arm that does not point at the ball (25, 45, 128); hands hard to see at the seesaw's handle (32, 54, 135) | Look at each before drawing |

Eleven of these are mistakes in a drawing that a person being tested could take for the planned contradiction. That makes them the best part of the list: they are cheap, and each touches many pictures.

## Notes on the keys and the scoring

- **K1. Record the model version.** The screen prompts name only `opus`. Write down the version with every screen, so that a change of readers is known and not guessed.
- **K2. Read v0.60's set a second time** before comparing it with v0.61. Two readings by the same version show how much readers differ by chance.
- **K3. Do not gate on flags or oddities.** They count what the reader notices and what the scorer hears.
- **K4. The key gives one angle where a picture holds two birds or two dogs.** Four scorers could not tell which angle in the key belonged to the animal an oddity was about (20, 30, 62, 136).

## Placement, priors and the library

- **Like for like, a fourth time.** Every v0.59 record was built again under placement revision 54. Of 139 pictures 122 are the same to the pixel and 17 were drawn again or moved with their own templates. No picture was added or lost.
- **The priors were left again.** The calibration moved in 2 of its 252 numbers, both the stalking cat's. At least seven planner numbers now wait to be updated. **v0.61 should build a new set and take them.** Four releases in a row have read the same plans, so they show what a mend did and not what the generator does on new plans.
- **The library was kept,** except for the three poses that were drawn again.
- **A check was wrong in v0.57, v0.58 and v0.59.** It compared two renders by their outlines only, so it missed colour changes inside them and reported a few single pixels. The true numbers, with the redrawn poses left out: v0.58 differs from v0.57 in 45 of 796 files (389 pixels in all, at most 51 in one file), v0.59 from v0.58 in 46 of 812 (494; 65), and v0.60 from v0.59 in 46 of 794 (398; 51). That is the renderer's noise and nobody can see it. Pictures were always compared by their full colours, so that claim holds.
