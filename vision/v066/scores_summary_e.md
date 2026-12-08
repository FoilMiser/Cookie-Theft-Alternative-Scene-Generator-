# Scores summary (set e, pic_99 to pic_123)

Completeness check: all 25 pictures and all 247 items in keys_e.json have exactly one score in scores_e.json. No item is missing and none is invented. A script checked the item ids per picture against the key.

## Mean score by item type

| Type | Items | Mean |
|---|---|---|
| entity | 146 | 1.00 |
| action | 73 | 1.00 |
| inference | 12 | 1.00 |
| contradiction_notice | 8 | 1.00 |
| contradiction_explain | 8 | 1.00 |
| **all** | **247** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every item scored 1.

Some items scored 1 leave out part of the target. Each matched an accepted phrasing, so no call was recorded:
- pic_116 i04: the girl holding balloons and reaching up is described, but "upset" is not stated.
- pic_119 i01: the grandfather on the low end of the seesaw is described, but "looking up at the child" is not stated.
- pic_119 i02: the girl stuck up in the air is described as worried, but "calling out" is not stated.

## Items given a "call"

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_99 | i03 | unsure | The free description says the water flows upward. The unsure section raises a second reading (the stream coming down onto the can) and then rejects it. |
| pic_100 | i03 | unsure | The free description says the cat is stalking the bird. The unsure section says it could just be walking along the fence. |
| pic_100 | i06 | unsure | The free description says the boy is about to trip over the box. The unsure section says he may have just passed it. |
| pic_113 | i01 | unsure | The free description says the man is drinking from a cup. The unsure section says his expression could mean laughing or sneezing. |
| pic_115 | i03 | unsure | The free description says the wind blew the cap off. The unsure section says he could have thrown it. |

No "two" or "near" calls.

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_106 | i02 | boy (or young man) | man, guy, father, dad, person |
| pic_107 | i01 | boy | man, guy, father, dad, person |
| pic_110 | i04 | boy (or young man) | man, guy, father, dad, person |

In all three, an adult man in a red T-shirt and blue jeans was called a boy. For pic_104 i04 the describer wrote "a man (or older boy)". The first word is in the names, so "who" is null.

## Unintended oddities, grouped by kind

**Unused props that make the scene look odd (2)**
- pic_104: an unused watering can stands right behind the man who waters with a frying pan.
- pic_105: an unused watering can stands just behind the man who waters with a frying pan.

**Objects with no clear purpose (1)**
- pic_113: a box stands on the pavement with no clear purpose.

**Pose or motion that looks exaggerated (1)**
- pic_120: the boy's jump is unusually high for a simple jump.

**About animals: 0.** No oddity was reported about any animal, so there is no count by angle. In pic_106 the describer also saw a second, grey bird on top of the floating box, but did not call it wrong.

Small hedges were left out as instructed: the bench partly on the path (pic_110), the slide slightly short for its ladder (pic_116), the man's shadow a bit detached (pic_107), and the woman overlapping the pond outline (pic_123).
