# Scores summary, set B (pic_30 to pic_58), v0.81

Scored from desc_pic_30.md to desc_pic_58.md against keys_b.json. Scores are in scores_b.json.

**Completeness check:** keys_b.json has 29 pictures and 317 items. scores_b.json holds exactly those 29 pictures and 317 items, one score each. Every picture's ids run in order from i01 to its last key id, with none missing and none added. The file was read back and parsed after writing.

## Mean score by item type

| Item type | Items | Mean score | Plain 1 (no call) | 1 with a call |
|---|---|---|---|---|
| entity | 186 | 1.00 | 186 | 0 |
| action | 92 | 1.00 | 75 | 17 |
| inference | 19 | 1.00 | 8 | 11 |
| contradiction_notice | 10 | 1.00 | 7 | 3 |
| contradiction_explain | 10 | 1.00 | 6 | 4 |
| **all** | **317** | **1.00** | **282** | **35** |

## Items scored 0, 0.5 or misread

None. All 317 items scored 1.

Three compound targets got a plain 1 because the describer used one of the key's accepted phrasings, although one part of the target was not mentioned:
- pic_37 i02, "A girl is stuck up in the air on the seesaw, calling out": the describer gave "stuck high up in the air" and "looks worried", but no calling out.
- pic_55 i01, "A grandfather is sitting on the low end of the seesaw, looking up at the child": the describer gave "sits on the low end" and "looks a little surprised", but no looking up at her.
- pic_55 i02, "A girl is stuck up in the air on the seesaw, calling out": the describer gave "raised up in the air", "worried or scared" and "unable to get down", but no calling out.

## Items given a "call" (35)

### "unsure" (33): the target is plain in the free description and the inventory, and another reading appears only in the unsure section

| Pic | Id | Type | Other reading in the unsure section |
|---|---|---|---|
| pic_30 | i02 | action | The bread may be a separate slice lying there, or the bird may only be about to grab it |
| pic_30 | i06 | inference | The woman could be stepping around the box |
| pic_30 | i07 | action | The dog could be resting or sulking rather than asleep |
| pic_32 | i01 | action | The man could be taking the shirt down instead of hanging it up |
| pic_35 | i01 | action | The woman could be just reacting in surprise rather than reaching for the hat |
| pic_36 | i03 | action | The dog could be crouching to grab or sniff the ball rather than inviting play |
| pic_37 | i03 | inference | The grandfather could be keeping her up on purpose rather than being too heavy |
| pic_39 | i02 | inference | The dog could simply be carrying its lead |
| pic_41 | i04 | contradiction_notice | The wheel could be a stylised spoked wheel drawn badly |
| pic_41 | i05 | contradiction_explain | The same: a stylised spoked wheel drawn badly |
| pic_43 | i01 | action | The cat could just be walking along the fence |
| pic_43 | i03 | inference | The same: the cat could just be walking, not stalking |
| pic_43 | i06 | inference | The teenager could be walking away from the box |
| pic_43 | i12 | action | The woman may just be leaning on the rake |
| pic_44 | i04 | contradiction_notice | The wheel could be badly drawn and seen at an angle |
| pic_44 | i05 | contradiction_explain | The same: a badly drawn wheel seen at an angle |
| pic_45 | i02 | action | The dog could be just sitting up and watching |
| pic_45 | i03 | inference | The same: not begging, just watching |
| pic_46 | i04 | contradiction_explain | The box could be something thrown or falling |
| pic_49 | i03 | action | The man could be just holding the cone near his mouth |
| pic_51 | i01 | action | The book could be a phone or a small box |
| pic_51 | i03 | contradiction_notice | The fish could be a fish-shaped ornament or toy |
| pic_51 | i04 | contradiction_explain | The same: an ornament or toy |
| pic_54 | i01 | action | The lead could be a rope toy |
| pic_54 | i02 | inference | The same: a rope toy, so not a walk request |
| pic_56 | i02 | action | The dog could be about to walk back toward the paint tray |
| pic_56 | i04 | inference | The same: about to walk back toward the tray |
| pic_57 | i02 | action | The bird could be just pecking crumbs |
| pic_57 | i03 | inference | The same: just pecking crumbs, not stealing |
| pic_57 | i04 | action | The girl's raised hand could be waving rather than reaching |
| pic_58 | i01 | action | The grandmother could be about to spray something rather than checking the nozzle |
| pic_58 | i02 | action | The dog may be only touching the hose, not standing on it |
| pic_58 | i04 | inference | The same: only touching the hose, so it may not be pinching it |

### "near" (1)

| Pic | Id | Type | Why |
|---|---|---|---|
| pic_47 | i03 | inference | The describer says the duck is "swimming toward the crumbs" and that the crumbs are "bread or seed for the duck". That the duck wants to eat them is implied but never said outright. |

### "two" (1)

| Pic | Id | Type | Why |
|---|---|---|---|
| pic_58 | i03 | action | The free description says "little or no water is coming out; only a tiny drip". This puts "a little water" beside the target "no water". |

## Items with a word under "who" (2)

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_52 | i02 | girl or young woman | woman, lady, mother, mom, person |
| pic_53 | i02 | boy or young man | man, guy, father, dad, person |

"Elderly man" and "elderly woman" were treated as the key's "old man / older man" and "old woman / older woman", so they get no "who" entry. This applies to pic_32 i02, pic_47 i01, pic_47 i07, pic_55 i01 and pic_57 i19. In pic_39 the describer first calls the waterer "a person", which is in the item's names, so i03 has no "who" entry. Only the unsure section mentions "a man or a teenage boy".

## Unintended oddities (11, in 8 pictures)

### Where a figure stands or overlaps (3)
- pic_31: the man stands so close to the pond that his body overlaps it in the picture. The describer reads him as standing on the grass in front of it.
- pic_45: the kite-flying boy stands so close to the gate and fence that it is unclear whether he is inside the garden.
- pic_47: the man stands well back from the pond, so his crumbs seem to fly a little far to reach the water.

### Unclear facing or orientation (3)
- pic_41: the kite-flying child is seen from the side or back, so it is hard to tell which way the child faces, or whether it is a boy or a girl.
- pic_43: the bird on the fence faces the stalking cat, so it may already have noticed it [bird, profile].
- pic_52: the play-bowing dog faces away from the only person, toward the flowers and the house, so it is unclear whom it wants to play with [dog, three-quarter front].

### Motion or wind cues that do not match (3)
- pic_35: the trees and flowers are drawn still, although the wind is strong enough to blow a hat off.
- pic_35: the wind direction is hard to read, because the wind lines sit to the right of the hat.
- pic_41: the swing hangs straight down, although motion lines show it moving.

### Awkward pose or tool grip (1)
- pic_43: the raking woman's rake crosses her body awkwardly, so she may be leaning on it rather than raking.

### An extra prop that adds to the planted oddity (1)
- pic_39: a real watering can stands unused right next to the person watering with the frying pan.

### Oddities about animals, by angle
- profile: 1 (the bird in pic_43)
- three-quarter front: 1 (the dog in pic_52)
