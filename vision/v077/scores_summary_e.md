# v0.77 scores, key set e (pic_101 to pic_125)

Scored from desc_pic_101.md to desc_pic_125.md against keys_e.json. Full scores are in scores_e.json.

Completeness check: every picture in keys_e.json (25) is in scores_e.json, and each has exactly its keyed items (i01 up to the last id, 277 items in all). No item is missing and none is invented. The file parses as JSON. A "call" appears only on scores of 1, and a "who" only on action items.

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| entity | 167 | 1.00 |
| action | 77 | 1.00 |
| inference | 17 | 1.00 |
| contradiction_notice | 8 | 1.00 |
| contradiction_explain | 8 | 1.00 |
| **all** | **277** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1. All 8 planted contradictions were noticed and explained: the ladder leaning on nothing (pic_101), sitting on nothing (pic_106, pic_119, pic_120), the dog reading a newspaper (pic_115, pic_119), the bucket worn as a hat (pic_115) and the fish in the tree (pic_124).

## Items given a "call" (18: 1 "two", 17 "unsure", 0 "near")

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_111 | i02 woman eating an ice cream | two | The free description says "eating", but the inventory gives "licking/looking at" side by side, and the unsure section repeats it as either/or |
| pic_102 | i01 grandmother reaching up for the hat | unsure | The unsure section also offers her "tossing or waving" the hat |
| pic_102 | i03 the wind blew the hat off | unsure | Same: tossing or waving the hat is offered only in the unsure section |
| pic_104 | i02 girl eating an ice cream | unsure | The unsure section says the ice cream could be mistaken for a flower she is smelling |
| pic_106 | i02 dog begging beside the bench | unsure | The unsure section also offers the dog "simply sitting up" |
| pic_106 | i03 the dog wants the food | unsure | Same alternative (simply sitting up) |
| pic_108 | i02 the dog wants to go for a walk | unsure | The unsure section also offers the dog having just come back from a walk and waiting to be let in |
| pic_110 | i02 package left on the path | unsure | The unsure section says the parcel could be on the lawn beside the path |
| pic_115 | i02 bird pulling bread off the sandwich | unsure | The unsure section also offers the bird "just standing beside it" |
| pic_115 | i03 the bird is stealing while the man reads | unsure | Same alternative (just standing beside the sandwich) |
| pic_115 | i04 girl reaching up for a balloon | unsure | The unsure section also offers her "simply waving" (upset is also not said) |
| pic_116 | i02 bird pulling bread off the sandwich | unsure | The unsure section also offers the sandwich just lying open, with the bird about to peck |
| pic_116 | i03 the bird is stealing while the teenager reads | unsure | The unsure section also offers "simply a curious bird" rather than a thief |
| pic_117 | i01 child on the bench eating an ice cream | unsure | The unsure section says the child may be just holding the cone up |
| pic_117 | i02 dog begging beside the bench | unsure | The unsure section also offers "just sitting up to be friendly/play" |
| pic_117 | i03 the dog wants the food | unsure | Same alternative (friendly or play) |
| pic_122 | i03 the man is heavier, so the girl is stuck | unsure | The unsure section also offers the man holding her up on purpose as a game |
| pic_124 | i03 a fish in the tree, but fish live in water | unsure | The unsure section also offers "a fish someone put on a shelf in the tree" |

## Items with a word under "who" (3)

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_107 | i01 a dog is playing | puppy | The item has no "names" list; its accepted phrasings name it "dog" |
| pic_111 | i02 a woman is eating an ice cream | girl or young woman | woman, lady, mother, mom, person |
| pic_121 | i01 a woman is digging | girl or young woman | woman, lady, mother, mom, person |

Note on pic_107: because the item has no "names" list, I treated "dog" from its accepted phrasings as its name. I recorded "puppy" under "who" rather than as a "near" call, to match how a man called a boy is handled.

## Unintended oddities (14 in 10 pictures)

Pictures with none: 101, 102, 103, 107, 108, 109, 110, 111, 115, 116, 118, 120, 122, 123, 124.

**Things in trees look placed by hand or the wrong size (3)**
- pic_104: the bird's branch is a straight bare stick jutting out past the leaves. It looks stuck-on rather than grown from the tree [bird, profile]
- pic_105: the ball sits balanced on top of a small branch stub outside the leaves, as if on a shelf
- pic_125: the ball in the street tree looks a bit large for the branch it rests on

**A figure's age is unclear (3)**
- pic_113: unclear whether the gardener is a man or an older boy. The dark mark by his mouth could be a moustache or a tongue poking out
- pic_119: unclear whether the man in red holding the hose is a man or an older boy
- pic_121: unclear whether the digger is a girl or a young woman. She is small next to the house but wears an adult-looking dress

These three are the man-or-boy or girl-or-woman doubts that the describer raised in the unsure section. pic_111 ("girl or young woman") and pic_116 ("man (or older boy)") also name a figure two ways, but only in passing, so they are not counted here.

**Contact and placement (3)**
- pic_114: the empty seesaw's low end may not quite touch the ground
- pic_117: the man stands very close to the pond's edge. He seems to be on the grass, but the placement is tight
- pic_112: the paint roller's handle seems to go behind or into the boy's hand at a slightly awkward angle

**Scale (2)**
- pic_104: the lamp post is unusually tall compared with the bench and the girl
- pic_121: the cat looks quite large compared with the fence planks [cat, profile]

**An object that is unclear in identity or whose it is (2)**
- pic_104: the small pink ice cream held to her face could be mistaken for a flower she is smelling
- pic_119: an open tin of pink paint stands next to the boy, far from the woman painting, so it is unclear whose it is

**Unusual but possible content (1)**
- pic_106: a goat tied up in a city-style park is a little unusual, though not impossible [goat, profile]

**Oddities about animals, by angle (3 in all)**
- profile: 3 (bird in pic_104, cat in pic_121, goat in pic_106)
- three-quarter front: 0

No dog or duck drew an oddity.
