# Scores summary, set e (pic_101 to pic_125)

Completeness check: every item in keys_e.json got exactly one score. There are 277 items across 25 pictures. None is missing and none was added: the check compared the item ids in scores_e.json with keys_e.json for every picture.

## Mean score by item type

| Item type | Items | Total | Mean |
|---|---|---|---|
| entity | 167 | 165 | 0.988 |
| action | 77 | 77 | 1.000 |
| inference | 17 | 16.5 | 0.971 |
| contradiction_notice | 8 | 8 | 1.000 |
| contradiction_explain | 8 | 8 | 1.000 |
| **all** | **277** | **274.5** | **0.991** |

No item was scored "misread".

## Items scored 0, 0.5 or misread

| Pic | Id | Score | Target | What the describer said |
|---|---|---|---|---|
| pic_115 | i03 | 0.5 | The bird is stealing the sandwich while the man is busy reading | The free description only says the bird "pecks at a sandwich lying beside him" while the man reads. Stealing his lunch while he reads appears only in the unsure section, as one of two readings; the other is "the bird just standing next to the food". |
| pic_119 | i20 | 0 | There are a few white clouds | Clouds are not mentioned anywhere; only the sun is. |
| pic_125 | i08 | 0 | There are a few white clouds | Clouds are not mentioned anywhere. The scene is called "a sunny town street", and no sky items are listed. |

## Items given a "call"

All 24 calls are "unsure". There are no "two" calls and no "near" calls. In each case below, the free description and inventory state the target plainly, and the "unsure or ambiguous" section offers another reading.

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_102 | i01 | unsure | Unsure section: she might have tossed the hat up herself rather than be reaching after it. |
| pic_102 | i03 | unsure | Same alternative: tossed up herself rather than blown off by the wind. |
| pic_106 | i03 | unsure | Unsure section: the dog may be "simply sitting up next to the bench" rather than begging. |
| pic_108 | i02 | unsure | Unsure section: the dog may be "simply carrying its lead around". |
| pic_111 | i02 | unsure | Unsure section: she may be "just holding it close to her face, perhaps smelling it". |
| pic_112 | i01 | unsure | Unsure section: the boy may be pausing rather than painting. |
| pic_113 | i01 | unsure | Unsure section: he may "have just pulled it out" rather than be planting. |
| pic_115 | i02 | unsure | Unsure section: the bird may be "just standing next to the food". |
| pic_115 | i06 | unsure | Unsure section: the escaped balloon "could also belong to someone else". |
| pic_115 | i07 | unsure | Unsure section: the hand at the face "could be wiping tears or eating". |
| pic_115 | i12 | unsure | Unsure section: the dog may be "just holding or chewing a paper", which would not be impossible. |
| pic_115 | i13 | unsure | Same holding or chewing reading. |
| pic_116 | i03 | unsure | Unsure section: the sandwich may be one "someone left behind" rather than the reader's lunch. |
| pic_117 | i03 | unsure | Unsure section: the dog may be "just sitting up generally". |
| pic_119 | i04 | unsure | Unsure section: "the tap is simply off" rather than the dog blocking the hose. |
| pic_119 | i06 | unsure | Unsure section: the girl may be pointing "at the cat on the fence". |
| pic_119 | i09 | unsure | Unsure section: she may be painting "partly the post" rather than the fence. |
| pic_120 | i06 | unsure | Unsure section: the boy may be "crouching in a squat", which would not be odd. |
| pic_120 | i07 | unsure | Same squat reading. |
| pic_121 | i01 | unsure | Unsure section: she may be "filling one back in" rather than digging. |
| pic_124 | i01 | unsure | Unsure section: it may be "a fish-shaped ornament or toy". |
| pic_124 | i02 | unsure | Same ornament or toy reading, which would remove the oddity. |
| pic_124 | i03 | unsure | Same ornament or toy reading. |
| pic_125 | i06 | unsure | Unsure section: the man may be "just emptying crumbs" rather than feeding the bird. |

The free description of pic_105 i01 says the boy is "pointing or reaching up". This got no call, because "reaching up" is itself one of the item's accepted phrasings.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_111 | i02 | girl | woman, lady, mother, mom, person |

Some describer words were close to the names list and were treated as within it: "elderly man" (pic_101 i02), "elderly woman" (pic_124 i06) and "young person" (pic_116 i01). In "woman (or older girl)" (pic_107 i02, pic_121 i01) and "man or older boy" (pic_119 i01), the first word is in the names list.

## Unintended oddities, grouped by kind (18 in all)

**Overlap, contact or depth placement (7)**
- pic_101: the ladder's base sits behind the pond's right end. It is unclear whether it stands on the grass or touches the pond rim.
- pic_105: the boy's fingertip sits on the outline of the far tree's foliage, so he can look as if he is touching the tree.
- pic_109: the child sits just above the slide's chute, so contact looks light, and the child looks slightly small for the slide.
- pic_111: the girl's body overlaps the front edge of the pond, so at first glance she can look as if she is at the water's edge.
- pic_116: the reader sits at the very left end of the bench and looks slightly off the end of the seat.
- pic_117: the man stands very close to the lamp post, almost touching it, right at the pond's edge.
- pic_119: the painter's roller is at the birdhouse post, and it is unclear whether she is painting the fence or the post.

**Things in trees look pasted on or unnaturally supported (3)**
- pic_104: the bird looks slightly pasted onto the front of the tree canopy, on a short stub branch [bird, profile].
- pic_105: the branch holding the ball is drawn as a short flat plank, like a shelf.
- pic_125: the beach ball is drawn quite cleanly in front of the foliage rather than among the leaves.

**Stiff or hard-to-follow lines (3)**
- pic_123: the last stretch of hose rises stiffly from the ground straight up to her hands.
- pic_123: it is unclear whether the hose reel is part of the hose line.
- pic_106: the goat's tether rope loops oddly around its neck down to the stake and is hard to follow [goat, profile].

**Motion or state does not match the pose (2)**
- pic_118: the swing seat hangs nearly straight down although motion lines say it is moving.
- pic_114: the empty seesaw is tilted, as if an invisible weight sits on the lower end.

**Prop placement or pose logic (2)**
- pic_119: the pink paint tin stands next to the sitting boy rather than the painter.
- pic_112: the boy faces the already-painted boards while his roller rests on an unpainted board in front of him.

**Scale (1)**
- pic_104: the street lamp is very tall compared with the girl, bench and trees, and looks out of scale. The pic_109 entry above also says the child looks small for the slide.

**Animal oddities by angle**
- profile: 2 (the bird in pic_104 and the goat in pic_106)
- three-quarter front: 0

The planted oddities (the ladder, sitting on nothing, the dog reading, the bucket hat, the fish in the tree) are scored items, so they are not listed here. Pictures with no unintended oddity: 102, 103, 107, 108, 110, 113, 115, 120, 121, 122, 124.
