# v0.77 picture-description scores, set a (pic_01 to pic_25)

Scored from desc_pic_01.md to desc_pic_25.md against keys_a.json. Full per-item scores are in scores_a.json.

## Completeness check

keys_a.json lists 244 items across the 25 pictures. scores_a.json has exactly 244 scored items: every item id from the key (i01 up to each picture's last id) has one score. No item is missing and none is invented. The file was read back after writing and parsed as valid JSON.

## Mean score by item type

| Item type | Items | Mean score |
|---|---|---|
| entity | 153 | 1.00 |
| action | 62 | 1.00 |
| inference | 9 | 1.00 |
| contradiction_notice | 10 | 1.00 |
| contradiction_explain | 10 | 1.00 |
| **All** | **244** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1. All 10 planted contradictions were noticed and explained: the frying pan used for watering (pic_02, 04, 11, 20), the free-standing ladder (pic_07), the floating box (pic_09, 19, 25) and the square wheel (pic_13, 17). All 9 inferences were stated.

## Items given a "call" (14)

| Pic | Item | Call | Why |
|---|---|---|---|
| pic_03 | i03 no water coming out | unsure | The free description says plainly that no water is coming out. The unsure section suggests the blue mark at the nozzle could be a drip, meaning only a trickle. |
| pic_09 | i05 box floating, nothing holding it up | unsure | The free description and inventory say it is floating with nothing under it. The unsure section adds that it could be flying or falling, or a drawing error. |
| pic_16 | i06 teen will trip over the box | unsure | The free description says "looks about to trip over it". The unsure section says it could be a near miss. |
| pic_16 | i10 dog is playing | unsure | The free description describes a playful bow. The unsure section says the bow could be a reaction to the cat. |
| pic_19 | i05 box floating, nothing holding it up | two | The free description gives "nothing holding it up" but then sets "as if it is floating, or else it is in the middle of falling". |
| pic_20 | i03 watering with a frying pan | unsure | "Frying pan or saucepan" counts as one reading. The unsure section adds that it could be a scoop or ladle. |
| pic_21 | i01 grandfather on the low end, looking up at the child | near | The describer says he sits on the low end but never says he looks up at the girl. The unsure section says he "does not seem to notice". |
| pic_21 | i02 girl stuck in the air, calling out | near | She is described as stuck high in the air and "worried or surprised", but calling out is not mentioned. |
| pic_23 | i01 woman hanging up laundry | unsure | The describer says the person is pegging up wet laundry. The unsure section says they could be taking it down. |
| pic_24 | i02 child holding balloons, reaching up, upset | unsure | The free description says "worried or upset". The unsure section says the child could be concentrating, or reaching for a balloon still within reach. |
| pic_24 | i03 balloon floating up into the sky | unsure | The free description says the balloon "has floated away above them". The unsure section says it is unclear how high it is. |
| pic_24 | i04 child let go of a balloon | unsure | The free description says it "seems to have just escaped". The unsure section says the child could be reaching for a balloon still within reach. |
| pic_25 | i03 bird pulling bread off the sandwich | unsure | The free description says the bird is "pecking at it or about to steal it" (both readings fit the target). The unsure section says it could be just standing beside the sandwich. |
| pic_25 | i04 bird stealing while the man reads | unsure | The free description says the man "does not seem to notice". The unsure section says the sandwich might have been put out for the birds. |

Calls by kind: 11 unsure, 1 two, 2 near.

## Items with a word under "who" (4)

| Pic | Item | Describer's word | Item's names |
|---|---|---|---|
| pic_01 | i03 (grandmother on the bench with a drink) | older man | grandmother, grandma, old woman, older woman, lady, woman |
| pic_03 | i01 (woman holding the hose) | girl or young woman | woman, lady, mother, mom, person |
| pic_08 | i02 (woman eating ice cream) | girl or young woman | woman, lady, mother, mom, person |
| pic_11 | i01 (man watering with the pan) | boy or young man | man, guy, father, dad, person |

In pic_23 the figure is called "a person", which is among the names, so it has no "who" entry. The describer did say the gender is unclear.

## Unintended oddities (7, across 7 pictures)

**An unused watering can stands beside the person watering with a pan (4).** In all four pictures the describer presents this as part of what looks wrong.
- pic_02: an unused teal watering can stands on the grass right beside the man, and the describer calls it "the main oddity".
- pic_04: an unused teal watering can sits just behind the man.
- pic_11: an unused green watering can sits right next to his feet.
- pic_20: an unused teal watering can stands just behind the woman.

**Figures overlapping each other or with unclear depth (2)**
- pic_14: the running man overlaps the bench. His feet and shadow sit just above the bench back, so at a glance he seems to be leaping over it.
- pic_24: the escaped red balloon hangs in front of the fence rather than clearly up in the sky, so it is unclear how high it is.

**A pose or direction that looks unnatural (1)**
- pic_15: the kicking child faces left while the kicking foot and ball are out behind him to the right. The describer calls the kick direction "a little confusing" and "a bit unnatural".

**About animals (0).** None of the oddities was about an animal, so the count is 0 for both profile and three-quarter front. Two small hedges about animals were left out under the rules:
- pic_03: it is not clear whether the dog's front or back paws are on the hose [dog, profile].
- pic_08: the goat's rope could be read as wrapped round its front leg [goat, three-quarter front].
