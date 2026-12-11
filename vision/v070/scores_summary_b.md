# Scores summary, set b (pic_27 to pic_52)

Scored from desc_pic_27.md … desc_pic_52.md against keys_b.json. Per-item scores, evidence and calls are in scores_b.json.

## Completeness check

- keys_b.json has 26 pictures and 304 items. scores_b.json has the same 26 pictures and 304 items.
- Every item has exactly one score. No item is missing and none was invented: the ids in each picture run i01 to the key's last id, in key order.
- Checked with a script run on scores_b.json only (item types copied by hand from keys_b.json). The script also confirmed that every call is on a score of 1 and that "who" is only used on action items.

## Mean score by item type

| Item type | Items | Mean score |
|---|---:|---:|
| entity | 179 | 1.00 |
| action | 82 | 1.00 |
| inference | 19 | 1.00 |
| contradiction_notice | 12 | 1.00 |
| contradiction_explain | 12 | 1.00 |
| **all items** | **304** | **1.00** |

All 12 planted contradictions (pic_27, 29, 31, 32, 35, 36, 37, 48, 49) were both noticed and explained.

## Items scored 0, 0.5 or misread

None. Every item scored 1.

The weakest credits are two inference items, both marked "near" below (pic_27 i03 and pic_44 i03). Under a stricter rule for inferences they would be 0.5.

## Items given a call (22)

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_27 | i03 (duck has come to eat the bread) | near | The duck is said to swim "towards" the bread, and the woman tosses bread "towards the duck". That it is coming to eat is implied by the direction, never said. |
| pic_27 | i09 (child let go of a balloon) | unsure | The free text and inventory say "escaped red balloon". The unsure section adds that it could be someone else's balloon drifting past. |
| pic_29 | i07 (girl with empty cone, upset) | unsure | The free text says "looking upset". The unsure section says the hand to her mouth could be her licking her fingers. |
| pic_30 | i01 (man hanging up laundry) | unsure | The free text says "hanging wet washing". The unsure section says he could be taking it down. |
| pic_31 | i05 (box floating, nothing holding it up) | two | The free text itself gives two readings: "floating (or possibly falling)". |
| pic_35 | i06 (fish in tree, should be in water) | unsure | The free text says "not where a fish should be". The unsure section offers a fish-shaped ornament (less likely). |
| pic_36 | i02 (bird pulling bread off sandwich) | unsure | The free text says "grabbing his sandwich". The unsure section says the bird could be eating crumbs beside the sandwich. |
| pic_36 | i03 (bird stealing while man reads) | unsure | The free text says "which he does not seem to notice". The unsure section offers the same crumbs-beside-the-sandwich reading. |
| pic_36 | i07 (child with empty cone, upset) | unsure | The free text says "as if crying". The unsure section says the child could be wiping their nose or mouth. |
| pic_37 | i02 (dog wants a walk) | unsure | The free text says "as if asking to be taken for a walk". The unsure section says the dog could be holding a toy rope. |
| pic_37 | i05 (fish in tree, should be in water) | unsure | The free text says "out of water". The unsure section says it could be a toy or ornament. |
| pic_38 | i01 (grandmother reaching for hat) | unsure | The inventory says her arm is stretched up towards the hat. The unsure section says she may have tossed it (less likely). |
| pic_38 | i03 (wind blew the hat off) | unsure | The free text says "windy day" and "has just blown off". The unsure section has the same tossed-it alternative. |
| pic_40 | i03 (going to trip over the box) | unsure | The free text says she is "about to walk into or trip over the box". The unsure section says she could step over it or stop. |
| pic_41 | i02 (dog begging beside the bench) | unsure | The free text says "in a begging pose". The unsure section says the dog could simply be sitting up looking at her. |
| pic_41 | i03 (dog wants the food) | unsure | The free text says "seems to want the ice cream". The unsure section offers the same simply-sitting-up reading. |
| pic_43 | i02 (dog standing on the hose) | unsure | The free text says "standing right on top of the hose". The unsure section says the dog could be beside or over the hose. |
| pic_43 | i03 (no water coming out) | unsure | The free text says "as if no water is coming out". The inventory notes a mark that is "possibly a drip", and the unsure section says it could be a trickle. |
| pic_43 | i04 (dog blocking the water) | unsure | The free text says the dog's paws seem to be "pinching it shut". The unsure section says the dog could be just beside the hose. |
| pic_44 | i03 (duck has come to eat the bread) | near | The duck swims "towards a few pieces of bread", and the child "appears to be feeding the duck". Eating is implied, not said. |
| pic_49 | i03 (sweeping with a giant fork) | unsure | The free text says "huge silver dinner fork". The unsure section says it could be read as a garden fork. |
| pic_52 | i03 (man eating an ice cream) | unsure | The free text says "as if licking or eating it". The unsure section says he could just be holding it near his face. |

## Items with a word under "who" (2)

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_37 | i07 (dog walking away from the paint) | puppy | No names list; the accepted phrasings say "dog" |
| pic_41 | i02 (dog begging beside the bench) | puppy | No names list; the accepted phrasings say "dog" |

Both are animal action items with no "names" list, so I compared the word with the accepted phrasings. In both pictures the white dog with brown spots is called a puppy.

No person was named outside an item's names. The nearest case is pic_52 i03: the describer says "a young man (or older boy)". The first word, "young man", is within "man", so "who" was left empty; this one is listed below as an oddity instead.

## Unintended oddities (7, in 7 pictures)

Grouped by kind:

- **Figure identity unclear (2)**
  - pic_47: the person hanging the washing could be read as a woman or a man. The free text says only "a person".
  - pic_52: the man eating an ice cream could be read as a teenager or a young adult ("young man (or older boy)").
- **Spatial or action mismatch (1)**
  - pic_44: the child throws to the left, but the floating bread is in the pond behind her to the right. The throw does not line up with the bread.
- **Scale (1)**
  - pic_45: the pram looks fairly small and low for the woman's height (not impossibly so).
- **Drawing artefact (1)**
  - pic_29: the branch holding the ball sticks out sideways and looks slightly pasted on.
- **Scene logic or season (1)**
  - pic_41: brown autumn leaves on the path look out of place in a summery scene whose only tree is far away and fully green.
- **Unusual but possible (1)**
  - pic_35: the fence being painted bright pink looks unusual (though not impossible).

**Oddities about animals: 0.** None of the oddities is about an animal, so there is nothing to count by angle (profile: 0, three-quarter front: 0).

19 of the 26 pictures have no unintended oddity.

The describer also raised the following points but judged them fine, so they are not listed above:
- figures overlapping a pond edge in pic_38, pic_42 and pic_44 (each read as standing in front of the pond);
- the paint roller looking slightly off the fence in pic_35;
- the bin overlapping the railings in pic_50;
- the sweeper standing at the edge of the path in pic_41;
- the child's sex and age in pic_51, which the describer settled as "looks like a girl".
