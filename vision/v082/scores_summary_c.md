# Scores, set c: pic_53 to pic_78

## Mean score by item type

| Type | Items | Mean score |
|---|---|---|
| entity | 159 | 1.00 |
| action | 93 | 1.00 |
| inference | 18 | 1.00 |
| contradiction_notice | 15 | 1.00 |
| contradiction_explain | 15 | 1.00 |
| all | 300 | 1.00 |

**Completeness check.** The 26 pictures hold 300 items, and each has exactly one score: none is missing and none is invented. I counted the items of each picture by hand from keys_c.json. A short script then read scores_c.json only and compared its ids with those counts.

## Items scored 0, 0.5 or misread

None. Of the 300 scores of 1, 27 were judgement calls (next section).

## Items given a call

"two": 0. "unsure": 24. "near": 3.

| Pic | Item | Type | Call | Why |
|---|---|---|---|---|
| pic_53 | i02 | action | unsure | the child's raised arm could also be read as waving |
| pic_55 | i16 | contradiction_explain | unsure | the bucket could at a glance be a tall grey hat or a chef's hat |
| pic_55 | i18 | action | unsure | the box could be a large paper parcel |
| pic_60 | i04 | contradiction_explain | unsure | the giant fork could perhaps be a garden fork |
| pic_61 | i01 | action | unsure | the woman's raised arm could be waving at someone |
| pic_62 | i04 | contradiction_explain | unsure | sitting on nothing could be a half-squat |
| pic_62 | i06 | action | unsure | the child could be pointing at the tree or at something out of sight |
| pic_64 | i03 | inference | unsure | the cat could be just stretching or playing |
| pic_64 | i05 | action | unsure | the child could be doing a star jump |
| pic_65 | i04 | contradiction_explain | unsure | the giant fork could perhaps be a garden fork |
| pic_65 | i06 | action | unsure | the woman could be pointing at something out of sight or calling to the girl |
| pic_66 | i05 | contradiction_explain | unsure | a box under the barrow is raised as another reading and turned down |
| pic_67 | i01 | action | unsure | the man could be drinking from the hose |
| pic_67 | i03 | action | near | "only a drop comes out", "almost no water"; the target is no water |
| pic_69 | i01 | entity | unsure | the box could for a moment be a bird house or bird table without its post |
| pic_71 | i01 | entity | unsure | the fish could at first glance be an orange bird or a fruit, or be a toy fish |
| pic_73 | i01 | action | unsure | the T-shirt could be coming down, not going up |
| pic_73 | i04 | action | near | "only a drop of water is coming out"; the target is no water |
| pic_73 | i08 | contradiction_explain | unsure | the giant fork could for a moment be a garden fork or rake |
| pic_74 | i11 | contradiction_explain | unsure | the giant fork could at a quick glance be a garden fork or a rake |
| pic_75 | i01 | action | unsure | the baby could for a moment be a doll or a ball with a face |
| pic_76 | i04 | action | unsure | the bits by the duck could be small stones or eggs |
| pic_76 | i11 | action | unsure | the goat could be sniffing the path |
| pic_77 | i02 | action | unsure | the dog could be standing just behind the hose |
| pic_77 | i03 | action | near | "only a drop of water is coming out"; the target is no water |
| pic_77 | i05 | entity | unsure | the fish could be a toy, an ornament or an odd orange bird |
| pic_78 | i01 | action | unsure | the seedling could be coming out, not going in |

How I applied the calls:

- A doubt about one thing is counted once, on the item that names the thing. A doubt about the fork sits on the "explain" item and not on "notice" or "sweeping". A doubt about the fish sits on the fish item, and one about the bread on the throwing item.
- "Reaches or points up" (pic_67 i06) got no call, because both verbs are accepted phrasings.
- pic_66 i05 is the closest of the "unsure" calls: the describer says the wheel is "clearly square" and names the box only to turn it down.

## Items with a word under "who"

| Pic | Item | Describer's word | The item's names |
|---|---|---|---|
| pic_53 | i01 | person | teenager, teen, boy, girl, kid, young person |
| pic_59 | i03 | person | teenager, teen, boy, girl, kid, young person |
| pic_73 | i01 | boy or young man | man, guy, father, dad, person |

- In pic_53 and pic_59 "a person" is a neutral word, not a wrong one. It is listed because "person" alone is not among the teenager's names. Both inventories say "boy or young man".
- pic_75 i02 is "a man or boy" and pic_78 i01 is "a boy or young man". The first word is among the names in both, so "who" is null.

## Unintended oddities, grouped by kind (28)

**Two things run together or seem joined (8)**
- pic_56: the water seems to come out of the orange flower, because the end of the spout is lost against the petals
- pic_62: the child's pointing arm comes close to the sitting man's head, so the two seem to be together
- pic_66: the flower in the kneeling woman's hand runs together with the yellow flower behind it
- pic_67: the bird-house post and the pink boards behind it run together
- pic_67: the cat is directly above the raking woman's head, so they look close together [cat, profile]
- pic_67: the bench overlaps the bottom of the house door and seems to stand in front of the doorstep
- pic_72: the man's supporting hand is hidden, so he seems to reach into the basket or hold the bottle
- pic_78: the seedling overlaps the flowers behind it, so the hands and plant are hard to pick out

**Something does not fit the story (6)**
- pic_61: the flowers lean in the wind, but the trees, bulrushes and clothes do not move
- pic_64: the bird faces the cat but does not seem to see it [bird, profile]
- pic_66: no wind lines, though the kite is flying
- pic_69: a small bird sits calmly on the floating box as if on an ordinary perch, with no legs to be seen
- pic_74: the woman waves, but at nobody who can be seen
- pic_78: a pile of dry leaves, but no other fallen leaves and a fully green tree

**Cut off in a straight line (4)**
- pic_55 and pic_58: the hedge is cut off along the top rail, with sky right down to the rail in places
- pic_59 and pic_72: the watermelon slice stands flat side up, level with the back edge of the blanket

**Size or body drawn oddly (4)**
- pic_60: a brown patch at the edge of the digging man's T-shirt, perhaps an odd join with his arm
- pic_75: the man with the ice cream looks rather large for how far back he is
- pic_75: the baby's head could be taken for a doll or a ball with a face
- pic_77: the flying bird has one small leg hanging down and is drawn large next to the sun [bird, profile]

**A branch that looks stuck on (3)**
- pic_55: the bird's branch has a curved line round it, like a notch cut in the tree
- pic_71: the fish's branch looks like a shelf stuck on the front of the tree
- pic_74: the ball's branch looks stuck on to the tree

**Hovering, pasted on or standing unheld (3)**
- pic_57: the bushes have rounded bottoms and no shadows, and seem to hover over the grass
- pic_60: the dustpan stands tilted, handle up, with nobody holding it
- pic_72: the man looks slightly pasted on top of the blanket

### Oddities about animals, by angle

| Angle | Count | Which |
|---|---|---|
| profile | 3 | pic_64 bird, pic_67 cat, pic_77 bird |
| three-quarter front | 0 | |
| no angle in the key | 1 | pic_69 bird on the floating box |

The key for pic_69 lists no animals, and no item there is about a bird, but the describer plainly reports one on top of the box.

Pictures with no oddity listed: pic_53, 54, 63, 65, 68, 70, 73, 76.

### Left out as hedges about small details

- The seedling tray overlaps the edge of the flower bed, so it could stand on soil or grass (pic_60, 66, 78).
- A gaze or finger is not exactly on its target (pic_53, 62, 65).
- A small dark mark on a man's face could be a moustache or an open mouth (pic_54, 55; pic_56 is similar).
- pic_67 had a fourth, cut by the limit of three: the dog's glasses could be taken for dark markings round its eye [dog, profile].
