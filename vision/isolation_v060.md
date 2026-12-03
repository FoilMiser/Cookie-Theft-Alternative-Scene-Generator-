# v0.60 isolation bench

Sam's brief was "go for v0.60". The work list is `flaws_v059.md`. This file covers the drawings that were read blind before they went into scenes.

## How it was done

- **Every new drawing has a switch.** `O` is v0.59's drawing. Scene switches are `scene.sw60(NAME)`; cast switches are `TPDB_<NAME>60`.
- **The test pictures are v0.59's own.** Each was built again with one drawing changed and nothing else moved (`tools/cycle/bench_build.py`).
- **One round, 144 readings.** Eighteen readers looked at eight pictures each. A reader is a fresh agent that gets the screen's reader prompt and its eight pictures, and nothing else.
- **A reader sees each thing in one drawing only.** So a reader cannot compare the old drawing with the new one.
- **Four analysts counted the answers.** None of them saw a picture. Their briefs, counts and quotations are in `isolation_v060/digest/`.
- **Two columns show the old drawing.** `O` was read by this bench's readers, so it is the fair comparison. `S` is v0.59's own screen. Its readers wrote shorter texts with fewer doubts (see `flaws_v060.md`), so it stands beside the others and is never added to `O`.

## Result

| Row | What was drawn | Readings | Taken |
|---|---|---|---|
| R3, the child stuck on the seesaw | B: a frightened face. C: the same face, and one hand holds the handle | 12 each of O, B, C | **B** |
| R2, the jump | B: a leap with one knee up. C: a wide star | 12 each of O, B, C | **C** |
| R1, the stalking cat | B: a lower creep | 18 each of O, B | **B** |
| O4, the stopped hose | B: a pool under the nozzle. C: a tap on the house wall | 12 each of O, B, C | **C** |

## R3: the child stuck on the heavy seesaw

Readers could not tell whether v0.59's child was happy or afraid. B keeps her pose and changes only the face: raised inner brows, wide eyes, and a small mouth with the corners down. C adds a hand on the handle and stretches the other arm out.

| | S (5) | O (12) | B (12) | C (12) |
|---|---|---|---|---|
| A fear word with no doubt | 0 | 0 | **9** | 8 |
| A happy word beside it | 5 | 8 | **1** | 0 |
| Stuck, said plainly | 3 | 6 | **10** | 4 |
| Stuck, said at all | 5 | 12 | 11 | 12 |
| She might fall or slide off | 1 | 8 | 6 | **0** |
| She holds the handle | 3 | 0 | 0 | **12** |
| She does not hold the handle | 0 | 12 | 12 | 0 |
| Her arm could be pointing | 0 | 0 | 0 | 12 |
| It could be ordinary play | 1 | 0 | 2 | 4 |

- O: "or could be excited and calling "whee". Her face reads more as alarmed than happy to me."
- B: "She is stretching both arms out in front of her towards the old man and looks worried, as if she wants to come down or be helped."
- C: "The girl: she could be frightened and asking to be let down, or pointing at the man."

**B is taken.** It nearly removes the happy reading and says "stuck" most plainly. C fixes the grip and the fall, but every reader thinks the arm could be pointing, and only 4 of 12 say plainly that she is stuck. **What is left:** with B she still holds nothing, and half of the readings say she might fall.

## R2: the jump for joy

Readers of v0.59's jump added that the child could be cheering or waving. B has one knee up and the other leg back. C has both arms and both legs spread wide.

| | S (3) | O (12) | B (12) | C (12) |
|---|---|---|---|---|
| A jump is said | 3 | 12 | 12 | 12 |
| A jump, and no other reading beside it | 2 | 1 | 4 | **8** |
| Cheering beside it | 1 | 11 | 2 | 3 |
| Waving beside it | 1 | 4 | 1 | 0 |
| Running beside it | 0 | 0 | 5 | 0 |
| Playing beside it | 0 | 2 | 1 | 4 |
| Floating | 0 | 0 | 0 | 0 |
| Called high, very high or quite high | 0 | 0 | 10 | 7 |

- O: "The boy could be jumping for joy, cheering or waving; nothing above him explains it."
- B: "The girl could be jumping for joy, playing or running; nothing shows why she is so pleased."
- C: "A boy in a yellow shirt and orange shorts is jumping up in the air with his arms and legs spread, laughing."

**C is taken.** Three of C's four second readings come from one picture. **What it costs:** the child is higher off the ground, and 7 readings of 12 say so. Nobody on the bench called that floating, but in the screen three readings of five used the word (see `flaws_v060.md`).

## R1: the cat that stalks a bird

The doubt was "or just walking". B creeps lower, with its head level with its back. A third drawing, a cat gathered to pounce, was made and not read: on a fence its paws are hidden, it moves other things, and it looks like a dog's play bow.

| | S (4) | O (18) | B (18) |
|---|---|---|---|
| A stalking word with no doubt anywhere | 0 | 7 (6 of 9 readers) | **12 (9 of 9)** |
| Any doubt of what the cat does | 3 | 8 (6 readers) | **3 (3 readers)** |
| Walking, as a doubt | 3 | 4 (3 readers) | **1** |
| Crouching, said in the description or the inventory | 3 | 18 | 18 |
| Going after the bird, in any words | 4 | 18 | 18 |

- O: "The cat could be stalking the bird, or just walking low along the fence."
- B: "Right, back, on top of the fence: grey cat crouched low, facing right, stalking the bird."

**B is taken.** All three doubts about B come from the street picture, where the old cat has three as well. With B a stalking word is in the inventory in 15 of 18 readings and never in the free description.

## O4: the stopped hose

The old drawing has drips and a small puddle at the hose's reel, to show that the water is on. Eight readings of 12 use the word "leak" for that, six of them only as a possibility. It is a second fault beside the dog that stands on the hose.

| | S (4) | O (12) | B (12) | C (12) |
|---|---|---|---|---|
| The dog stands on the hose | 4 | 12 | 12 | 12 |
| The dog said plainly to stop the water | 1 | 9 | 9 | 10 |
| The same, and the word "leak" nowhere | 0 | 2 | 7 | **10** |
| Water at the reel (drips or a puddle) | 4 | 12 | 0 | 0 |
| The word "leak" for it | 4 | 8 | 0 | 0 |
| The tap is named | 0 | 6 | 1 | **12** |
| The person might be drinking | 0 | 2 | 2 | 5 |
| The tap's place looks odd | | | | 2 |

- O: "The drips at the reel could be a leak or a dripping tap."
- B: "The puddle could be from the dripping nozzle or from earlier watering, as it is not right below the nozzle."
- C: "The hose is swollen just behind the dog's feet and thin after them, so the dog is blocking the water."

In B, two readings (one reader) offer a leak for the pool under the nozzle. **C is taken:** what it gains is that no leak is named. **What it costs:** "drinking" comes up in five readings of 12 (two of 12 before, which may be chance), and some readers find the tap's place odd: "The tap stands right at the corner of the house, partly over the door frame, and is attached to nothing very clear." In the screen four readings of five find the tap's place odd, two of them at the corner of the wall, all in the unsure section.

## Not read

- **Forced sets.** A forced set whose two templates claim the same thing is now refused at once. It is a check in the planner, not a drawing.
- **The box and the birds (`ONEBIRD`).** A rule that keeps the floating box away from other birds was written and left off. No reader has been confused, and the rule cuts the plans that hold the box from 51 to 20 of 1,200.
- **The kite's string for every figure.** In no record does a figure stand within 14 units of the string; the closest is 40. Nothing to mend.
- **The wind.** Nothing was drawn. The marks of wind away from the cap are there because earlier readers said that only the hat moved.
- **Grown figures called young.** Left again: it needs a bench of faces, which is a release of its own.

## What the numbers cannot show

Each drawing was read by six readers (nine for the cat), two readings each, and most readers wrote much the same twice. A gap of one or two readers is chance. The differences that led to a choice here are between 3 and 9 readings wide, and for the jump and the hose they hold for most readers of an arm.
