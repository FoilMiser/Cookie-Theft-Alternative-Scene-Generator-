# Scores summary, set d (pic_76 to pic_100)

Scored from desc_pic_76.md to desc_pic_100.md against keys_d.json. Scores are in scores_d.json.

## Completeness check

keys_d.json has 25 pictures and 255 items. Each of the 255 items got exactly one score. No item is missing and none was added. Every picture's ids run in order from i01 with no gaps: pic_76 has 10, pic_77 9, pic_78 8, pic_79 9, pic_80 9, pic_81 6, pic_82 8, pic_83 13, pic_84 25, pic_85 11, pic_86 13, pic_87 11, pic_88 14, pic_89 8, pic_90 11, pic_91 11, pic_92 9, pic_93 8, pic_94 14, pic_95 10, pic_96 9, pic_97 8, pic_98 5, pic_99 7 and pic_100 9. The written file was parsed again afterwards to confirm these counts.

## Mean score by item type

| Item type | Items | Score 1 | Score 0.5 | Score 0 | Misread | Mean |
|---|---|---|---|---|---|---|
| entity | 158 | 158 | 0 | 0 | 0 | 1.00 |
| action | 67 | 67 | 0 | 0 | 0 | 1.00 |
| inference | 14 | 14 | 0 | 0 | 0 | 1.00 |
| contradiction_notice | 8 | 8 | 0 | 0 | 0 | 1.00 |
| contradiction_explain | 8 | 8 | 0 | 0 | 0 | 1.00 |
| **all** | **255** | **255** | 0 | 0 | 0 | **1.00** |

Every picture's mean is 1.00. Fifteen of the 255 scores of 1 were judgement calls (listed below).

## Items scored 0, 0.5 or misread

None.

## Items given a "call" (15: 13 "unsure", 2 "near")

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_83 | i02 (dog standing on the hose) | unsure | The free description and the inventory say the dog stands on the hose and flattens it. The unsure section adds that the dog could be standing next to or over the hose. |
| pic_83 | i03 (no water is coming out) | unsure | The free description says no water is coming out. The unsure section adds that the drop at the nozzle could mean a trickle is still coming out. |
| pic_83 | i04 (dog blocking the water) | unsure | The free description says the flattened hose explains why the water stopped. The unsure section offers the dog only standing next to the hose. |
| pic_84 | i03 (bird stealing the sandwich while the man reads) | unsure | The free description gives "he does not seem to notice". The unsure section offers the bird only eating crumbs from a sandwich left on the bench, which would not be his. |
| pic_86 | i03 (cat about to catch the bird) | unsure | The free description says the cat is stalking the bird and about to pounce. The unsure section offers the cat simply creeping along. |
| pic_88 | i02 (something wrong with the water from the can) | unsure | The free description says "Strangely" the water rises. The unsure section offers a sprinkler or hose jet as a second reading, which would make nothing wrong. |
| pic_88 | i03 (water going up instead of down) | unsure | Same as i02: the sprinkler or hose jet reading appears only in the unsure section. |
| pic_88 | i06 (man is going to trip over the box) | unsure | The free description says he looks about to walk into or trip over the box. The unsure section adds that he might pass beside it. |
| pic_90 | i03 (wind blew the hat off) | unsure | The free description says a gust blew the cap off. The unsure section offers that he tossed it up himself. |
| pic_91 | i03 (something wrong with the wheelbarrow) | unsure | The free description says "Oddly" the wheel is square. The unsure section offers a stand or block as the only other reading. |
| pic_91 | i04 (square wheels, could not roll) | unsure | Same stand-or-block reading, offered only in the unsure section. |
| pic_92 | i01 (cat crouching low) | unsure | The free description and the inventory say the cat is crouched low and creeping. The unsure section adds that it could be just stretching. |
| pic_92 | i03 (cat about to catch the bird) | unsure | The free description says the cat is stalking the bird and about to pounce. The unsure section offers just stretching or crawling low. |
| pic_94 | i03 (no water is coming out) | near | The describer says "only a tiny drip coming out" rather than no water, though the dog is said to be blocking the water. |
| pic_97 | i03 (grandfather heavier, so the girl is stuck) | near | The describer gives the weight difference (a heavy adult and a light child) but presents it as the expected tilt, with the man "may be about to push up and let her down". Her being stuck appears only in the unsure section. |

Some cases were not counted as calls. In each, the other reading the describer offered would still have earned the 1 through an accepted phrasing, so the score did not depend on a judgement:

- pic_82 i01 and pic_99 i01: jumping for joy, or star jumps for exercise. Both are jumping, and "jumping" is accepted.
- pic_84 i18: the cat sleeping, or lying down resting. "Cat lying down" is accepted.
- pic_86 i01: the cat stalking, or creeping along. "Cat sneaking" is accepted.
- pic_87 i03: the bird pecking at the sandwich, or lifting the top slice. "She doesn't notice" is said plainly either way.
- pic_79 and pic_95 (ladder), pic_86 (sitting on nothing), pic_94 (floating box) and pic_84 (bucket hat): each describer offered "deliberate or a drawing error" as the two readings. The thing is still reported as wrong either way.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_91 | i01 (a man is sweeping) | boy | man, guy, father, dad, person |

The following were treated as inside the names, so "who" stays null: "elderly man" (pic_77 i01, pic_90 i05 and pic_97 i01), "young man" (pic_79 i04, which also says "or older boy", and pic_80 i01), and "puppy" for the dog (pic_94 i02, which has no names list).

## Unintended oddities (7 across 5 pictures)

Grouped by kind:

- **How an animal is drawn (2)**
  - pic_92: the bird is hard to read at first. Hunched over with its head down, it looks like a blue blob until you see the beak and seeds. [bird, profile]
  - pic_90: the two birds are brightly coloured and look a bit like toy birds. [bird, profile; bird, three-quarter front]
- **Physical consistency (1)**
  - pic_90: the wind blows one man's cap off, yet the elderly man's cap, the trees and the falling seeds look undisturbed. The describer calls this slightly inconsistent.
- **How plausible an activity or set-up is (3)**
  - pic_76: the boy digs a hole in the middle of the lawn rather than in the flower bed, which the describer finds a little unusual.
  - pic_98: the girl looks very small to be flying a kite that high on her own.
  - pic_92: the market stall has no seller, which the describer finds a bit unusual.
- **How a prop or pose is drawn (1)**
  - pic_81: the watering can looks quite small, and the boy holds it close to his chest at an awkward angle.

Oddities about animals, counted by angle: profile 2 (pic_92's bird and pic_90's birds), three-quarter front 1 (pic_90's birds). pic_90's remark covers both of its birds, so it is counted under both angles. No oddity was reported about a dog or a cat.

Borderline remarks left out because the describer did not present them as wrong:

- pic_87: the girl might trip over the grey rock. This is an unintended possible event, not an oddity.
- pic_96: leaving the watering can out before rain is called "a small irony".
- Overlap or depth remarks that the describers said read fine: pic_76 and pic_100 (the washing line), pic_79 (the pond rim), pic_92 (the lamp post) and pic_93 (the washing-line posts).
- Hedges about expressions, ages or who someone is waving at.
- pic_94: the describer sees a small bird perched on the floating box. The key lists no bird for pic_94. The describer counts the bird as part of the floating-box impossibility, which is already scored (i07 and i08), so it is not listed separately.
