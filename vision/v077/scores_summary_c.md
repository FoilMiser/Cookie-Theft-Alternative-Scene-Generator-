# Scores summary, set C (pic_51 to pic_75)

Scored from desc_pic_51.md to desc_pic_75.md against keys_c.json. Results are in scores_c.json.

**Completeness check:** keys_c.json has 290 items across 25 pictures. scores_c.json has exactly one score for each of them, with matching ids (i01 up to the last id in each picture). No item is missing and none is invented. A script compared the output with the item ids and types read from the key. It also checked that call is null on every score other than 1, that who is null on every item that is not an action, and that no picture lists more than three unintended oddities.

## Mean score by item type

| Item type | Items | Sum | Mean |
|---|---|---|---|
| entity | 164 | 164 | 1.00 |
| action | 78 | 78 | 1.00 |
| inference | 16 | 16 | 1.00 |
| contradiction_notice | 16 | 16 | 1.00 |
| contradiction_explain | 16 | 16 | 1.00 |
| **all** | **290** | **290** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every one of the 290 items scored 1.

## Items given a call (26: 24 "unsure", 2 "near")

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_52 | i03 | unsure | The free description calls the fish in the tree strange. Only the unsure section offers "an ornament or toy". |
| pic_52 | i04 | unsure | Same as i03: the ornament or toy reading would mean nothing is impossible. |
| pic_53 | i03 | unsure | The free description has the water "flowing up instead of down". Only the unsure section offers "a spray arcing out". |
| pic_56 | i05 | unsure | The free description says "Strangely" a fish is in the tree. Only the unsure section offers something put there ("a joke or a bird's catch"). |
| pic_56 | i06 | unsure | The free description says "impossible since fish live in water". The joke or bird's-catch reading is only in the unsure section. |
| pic_58 | i04 | unsure | The free description says she is "about to trip over it". Only the unsure section offers her "about to walk just past it". |
| pic_59 | i02 | unsure | The free description says the dog is "as if asking to go for a walk". Only the unsure section offers "simply carrying the lead around". |
| pic_59 | i04 | unsure | The free description says "Something impossible is in the tree". Only the unsure section offers "a toy or ornament". |
| pic_59 | i05 | unsure | Same as i04, for the explanation. |
| pic_61 | i07 | unsure | The free description says the wheel "looks oddly square". Only the unsure section offers "a drawing quirk". |
| pic_62 | i04 | unsure | The free description has him "sitting on thin air". Only the unsure section offers him "drawn in the wrong place" (meant to be on the bench). |
| pic_66 | i03 | unsure | The free description calls the square wheel "the one odd detail". Only the unsure section offers "a stylised drawing of a wheel". |
| pic_66 | i04 | unsure | Same as i03, for the explanation. |
| pic_68 | i03 | unsure | The free description and inventory say fish. Only the unsure section offers "an orange leaf/fruit" or a toy fish. |
| pic_68 | i04 | unsure | The free description says the fish in the tree is "impossible in real life". The toy, leaf or fruit reading is only in the unsure section. |
| pic_68 | i05 | unsure | Same as i04, for the explanation. |
| pic_69 | i03 | unsure | The free description says "Because the man is much heavier, the seesaw is stuck". Only the unsure section offers "mid-bounce". |
| pic_71 | i02 | unsure | The free description says "This is the odd thing". Only the unsure section offers "a garden fork/rake drawn oddly". |
| pic_71 | i03 | unsure | Same as i02, for the explanation (a giant dinner fork instead of a broom). |
| pic_73 | i02 | unsure | The free description says "The strange part is the water". Only the unsure section offers "a thin bent cane or stick". |
| pic_73 | i03 | unsure | Same as i02, for the explanation (the water curves upward). |
| pic_74 | i09 | unsure | The free description says the red balloon "has escaped" while the child reaches for it. Only the unsure section says it "may belong to someone else". |
| pic_75 | i02 | unsure | The free description says the odd thing is sweeping with a fork. Only the unsure section offers "a strangely drawn rake". |
| pic_75 | i03 | unsure | Same as i02, for the explanation. |
| pic_57 | i10 | near | The describer says "her pink ice cream lies splattered on the ground", with an empty cone and "spilled". That she dropped it is implied, not said. |
| pic_74 | i03 | near | The duck is "swimming quickly towards the trail of bread pieces". The intention is shown by where it swims; eating is not said. |

How I applied the calls: I gave a call only when the other reading would not itself earn the item. Where the other reading is also an accepted phrasing, I gave no call and recorded it in the note. Examples are the dog "just lying with its eyes shut" or "resting" (pic_51 i01, pic_55 i02, pic_65 i03), the man "dragging the barrow" (pic_61 i05), and the "garden fork", which is still a fork instead of a broom (pic_64 i03). The same goes for the man "heading out before the rain" while still walking the dog on a lead (pic_51 i02). For a notice item I also gave no call when the describer says it looks odd under either reading (pic_53 i02, pic_61 i06, pic_62 i03, pic_64 i02, and the bucket and newspaper-dog items in pic_57 and pic_74).

## Items with a word under "who"

None. In every action item, the describer's first word for the figure is among the item's names. Three near cases were left blank under the rule:
- pic_65 i02 and pic_71 i01 (names: man, guy, father, dad, person): the describer said "young man or teenage boy". The first word, "young man", is a man, so who is blank.
- pic_56 i01 (names: woman, lady, mother, mom, person): the describer said "woman (or older girl)". The first word is "woman", so who is blank.

## Unintended oddities (8, in 6 pictures)

**Size or scale (3)**
- pic_60: the girl looks noticeably smaller than the boy on the same seesaw, at a similar distance (possible scale mismatch).
- pic_62: the girl catching looks much smaller than the boy throwing, though they are at a similar distance.
- pic_65: the lamp post looks very tall next to the people (maybe perspective).

**Pose or direction (3)**
- pic_61: the legs of the man pushing the wheelbarrow could be read as walking left while the barrow is pushed right.
- pic_67: the child's throwing hand points away from the pond, so the crumb heads over grass, not into the water.
- pic_67: the man eating ice cream faces right, but his spread legs could be walking either way.

**Scene logic or props (2)**
- pic_63: painting the brown fence bright pink looks unusual, possibly a mistake.
- pic_63: the pink paw-print trail starts beside the paint tray rather than in it.

**About animals, by angle:** profile 0, three-quarter front 0. None of the oddities is about how an animal is drawn. The pic_63 paw-print trail is part of the dog's story, not its drawing, so it is not counted by angle.

Pictures with no unintended oddity: pic_51 to pic_59, pic_64, pic_66, and pic_68 to pic_75 (19 pictures). Many describers wrote "nothing floats or passes through anything". I left out small hedges that the describers settled themselves: the pots overlapping the fence base (pic_54), the woman overlapping the washing line (pic_55), the sweeping boy in front of the stall leg (pic_57), the man's face turned away from his hands (pic_70), and the angle of the watering can (pic_73).
