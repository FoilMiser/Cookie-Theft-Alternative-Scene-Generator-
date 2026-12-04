# Scores summary, set A (pic_01 to pic_25)

Scorer: Claude Opus 5.5 (claude-opus-5-5).

Completeness check: done by hand, picture by picture, against keys_a.json. All 25 pictures and all 249 items have exactly one score. None is missing and none is invented.

Items per picture: 01: 8, 02: 13, 03: 7, 04: 24, 05: 9, 06: 9, 07: 12, 08: 14, 09: 9, 10: 8, 11: 10, 12: 10, 13: 10, 14: 8, 15: 9, 16: 7, 17: 10, 18: 9, 19: 10, 20: 8, 21: 11, 22: 9, 23: 8, 24: 8, 25: 9.

## Mean score by item type

| Type | Items | Mean score |
|---|---|---|
| entity | 159 | 1.00 |
| action | 64 | 1.00 |
| inference | 10 | 1.00 |
| contradiction_notice | 8 | 1.00 |
| contradiction_explain | 8 | 1.00 |
| all | 249 | 1.00 |

24 of the 249 scores of 1 are judgement calls, listed below.

## Items scored 0, 0.5 or misread

None.

## Items with a call (24: 22 unsure, 2 near, 0 two)

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_02 | i04 | unsure | Water going up is plainly said and called impossible. The unsure section adds that it could be read as a fountain-like jet. |
| pic_02 | i07 | unsure | Kite stuck in the tree. The unsure section adds that it could be flying just in front of the tree. |
| pic_04 | i01 | unsure | Man looks into the hose nozzle. The unsure section adds that he could be about to drink from it. |
| pic_04 | i03 | near | "Only a drip comes out" stands for "no water". The words "no water" come only in the unsure section. |
| pic_04 | i15 | unsure | Boy sits on nothing at all. The unsure section adds that it could be a missing seat. |
| pic_05 | i03 | unsure | Waters with a cooking pan. The unsure section adds saucepan or large ladle. |
| pic_07 | i01 | unsure | Woman looks at the hose nozzle. The unsure section adds that she could be about to drink from it. |
| pic_07 | i02 | unsure | Dog stands on the hose. The unsure section adds that it could be standing just in front of it. |
| pic_07 | i03 | near | "Only a drip of water is coming out" stands for "no water". The words "no water" come only in the unsure section. |
| pic_08 | i02 | unsure | Dog sits up begging. The unsure section adds that it could be just sitting up and sniffing. |
| pic_08 | i03 | unsure | Dog begs for the ice cream. The unsure section adds that it could be just sniffing toward the woman. |
| pic_08 | i04 | unsure | Fish. The unsure section adds a fish-shaped toy or decoration. |
| pic_08 | i06 | unsure | Fish on a branch, where it does not belong. The unsure section adds a toy, or floating in front of the tree. |
| pic_11 | i01 | unsure | Woman hangs up washing. The unsure section adds that she could be taking it down. |
| pic_12 | i03 | unsure | Wooden box or crate. The unsure section adds a wooden block. |
| pic_12 | i05 | unsure | Box floats with nothing holding it up. The unsure section adds that it could be falling. |
| pic_15 | i03 | unsure | Cat is about to pounce on the bird. The unsure section adds that it could be crouching to play. |
| pic_15 | i05 | unsure | Boy jumps, very happy. The unsure section adds dancing or a star jump. |
| pic_19 | i01 | unsure | Man pours water on the flowers. The unsure section adds that he could be emptying out leftover water. |
| pic_19 | i03 | unsure | Waters with a pan like a frying pan. The unsure section adds a large ladle or a round shovel. |
| pic_21 | i02 | unsure | Dog sits up begging. The unsure section adds that it could be just doing a trick. |
| pic_21 | i03 | unsure | Dog begs for the ice cream. The unsure section adds that it could be just doing a trick. |
| pic_22 | i05 | unsure | Cat walks along the fence. The unsure section adds that it could be standing still with one paw lifted. |
| pic_25 | i01 | unsure | Man hangs up laundry. The unsure section adds that he could be taking it down. |

## Items with a word under "who"

None. Every figure's first word is among its item's names.

## Unintended oddities (21)

Hard to make out (5):
- pic_04: grey bar behind the reading man's book (probably the doorstep) first looks like something he is holding or resting on
- pic_12: small skin-coloured bit near the boy's hip, probably his other hand
- pic_23: the goat's head, rope, collar and legs overlap, so its front is a little hard to make out [goat, three-quarter front]
- pic_25: the man's far hand, the peg and the shirt's edge overlap, so it is hard to see what the hand holds
- pic_25: the rake head overlaps the woman's feet, so it is hard to see where the rake touches the ground

Odd shape or drawing (5):
- pic_08: tree trunk bends sideways into the fish's branch with nothing going straight up
- pic_09: book's pages face the viewer as well as the woman
- pic_12: swing ropes attached to the front of the top bar, swing's shadow in front of the frame
- pic_16: carriage quite small next to the man, side seems cut away
- pic_23: the path's far end stops with a flat edge and looks cut off

Tool on the wrong surface (3):
- pic_01: broom used on the grass, could be read as sweeping the lawn
- pic_05: broom used on the grass, a rake would be more normal
- pic_25: rake used on a paved path

Hose reel not joined to a tap (2):
- pic_01
- pic_17

Roller may not reach the fence (2):
- pic_04: woman stands well in front of the fence
- pic_08: old man stands in front of the fence

Odd place or height (2):
- pic_15: jumping boy very high, shadow overlaps the cafe table, could look as if floating above it
- pic_16: carriage points sideways across the path, man still on the grass

Odd situation (2):
- pic_18: unclear whom the older man waves at; nobody is clearly looking back
- pic_23: a goat in a park is a little unusual [goat, three-quarter front]

Oddities about animals, by angle:

| Angle | Count | Which |
|---|---|---|
| three-quarter front | 2 | goat, pic_23 (front hard to make out; unusual in a park) |
| profile | 0 | |
