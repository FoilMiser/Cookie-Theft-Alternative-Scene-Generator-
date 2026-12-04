# Scores summary, set b (pic_26 to pic_50), v0.63

Inputs: desc_pic_26.md to desc_pic_50.md and keys_b.json. Output: scores_b.json.

## Completeness check

All 25 pictures in keys_b.json were scored, 301 items in total. Each item got exactly one score. No item is missing and none was invented. The ids in scores_b.json match the key picture by picture:

| pic | items | pic | items | pic | items |
|---|---|---|---|---|---|
| pic_26 | 14 | pic_35 | 15 | pic_44 | 8 |
| pic_27 | 14 | pic_36 | 14 | pic_45 | 9 |
| pic_28 | 9 | pic_37 | 9 | pic_46 | 7 |
| pic_29 | 11 | pic_38 | 11 | pic_47 | 11 |
| pic_30 | 25 | pic_39 | 13 | pic_48 | 11 |
| pic_31 | 11 | pic_40 | 11 | pic_49 | 25 |
| pic_32 | 10 | pic_41 | 12 | pic_50 | 11 |
| pic_33 | 8 | pic_42 | 10 | | |
| pic_34 | 13 | pic_43 | 9 | **total** | **301** |

## Mean score by item type

| type | items | mean score |
|---|---|---|
| entity | 166 | 1.00 |
| action | 83 | 1.00 |
| inference | 24 | 1.00 |
| contradiction_notice | 14 | 1.00 |
| contradiction_explain | 14 | 1.00 |
| **all** | **301** | **1.00** |

## Items scored 0, 0.5 or misread

None. Every one of the 301 items scored 1. The judgement calls below show where those 1s were least certain.

## Items given a "call" (35)

### "two": another reading set beside the target in the free description or inventory (1)

| pic | id | why |
|---|---|---|
| pic_28 | i01 | dog sleeping: "lies flat ... eyes shut ... either asleep or cowering" |

### "near": near wording, or the target only partly said (5)

| pic | id | why |
|---|---|---|
| pic_30 | i03 | inference that the bird is stealing while he reads: only "while a blue bird ... is pecking at his sandwich"; it never says "stealing" or "he doesn't notice" |
| pic_34 | i03 | no water: "hardly any water is coming out; only a drop or two drips" |
| pic_39 | i03 | no water: "only a drop or two of water comes out" |
| pic_44 | i03 | inference that the grandfather is heavier: "the heavier man being down and the small girl being up is what you would expect"; it never says she is stuck |
| pic_49 | i03 | inference that the duck came for the bread: "swimming quickly towards a line of bread pieces"; the intent is implied, not stated |

### "unsure": the target is plain, and another reading appears only in the unsure section (29)

| pic | id | why |
|---|---|---|
| pic_26 | i03 | no water; unsure: maybe a tiny drop at the nozzle |
| pic_26 | i04 | dog blocking the water; unsure: the bulge could just be a kink or loop |
| pic_26 | i07 | box is wrong; unsure: could be read as sitting on a far hedge (rejected) |
| pic_26 | i08 | box floating; same far-hedge reading |
| pic_27 | i02 | dog wants a walk; unsure: or simply sitting by the door with its lead |
| pic_27 | i05 | fish in the tree; unsure: could be a toy or ornament |
| pic_28 | i04 | boy pointing at the sky; unsure: could be pointing at the tree or calling to the man |
| pic_30 | i06 | girl let go of the balloon; unsure: the balloon could belong to someone else |
| pic_30 | i13 | bucket as a hat; unsure: "could be read as a silly hat" |
| pic_32 | i03 | wind blew the hat off; unsure: not certain the cap was on his head |
| pic_34 | i04 | dog blocking the water; unsure: or just a flat or kinked bit of hose |
| pic_35 | i02 | bird at the sandwich; unsure: could be just standing beside it |
| pic_35 | i03 | bird stealing while he reads; same just-standing reading |
| pic_35 | i06 | woman will trip over the box; unsure: the motion lines could mean she is walking away |
| pic_36 | i04 | cat about to catch the bird; unsure: or just walking along the fence |
| pic_36 | i06 | wheelbarrow is wrong; unsure: unless a wheel seen from a strange angle |
| pic_36 | i07 | square wheels; same strange-angle reading |
| pic_39 | i04 | dog blocking the water; unsure: or just a flattened bit of hose |
| pic_40 | i03 | wheelbarrow is wrong; unsure: or a wheel drawn at an angle |
| pic_40 | i04 | square wheels; same drawn-at-an-angle reading |
| pic_41 | i02 | woman reaching for the hat; unsure: or she threw it up |
| pic_41 | i04 | wind blew the hat off; same thrown reading |
| pic_43 | i02 | wheelbarrow is wrong; unsure: could be a square block under the barrow |
| pic_43 | i03 | square wheels; same block reading |
| pic_45 | i02 | sweeping tool is wrong; unsure: could be a garden rake drawn oddly |
| pic_45 | i03 | giant fork; same rake reading |
| pic_48 | i01 | man reaching for the hat; unsure: or he tossed it up himself |
| pic_48 | i03 | wind blew the hat off; same tossed reading |
| pic_49 | i15 | bucket as a hat; unsure: "could be read as a silly hat" |

## Items with a word under "who" (1)

| pic | id | describer's word | item's names |
|---|---|---|---|
| pic_40 | i01 | boy | man, guy, father, dad, person |

The man sweeping was called "a boy in a red T-shirt and blue trousers". The action itself was right.

I counted "elderly man" (pic_36 i05, pic_37 i01, pic_39 i01, pic_41 i01) and "elderly woman" (pic_39 i05) as within the names, because each is a plain synonym of "old man" or "older woman". They are not listed under "who". "Young woman" (pic_35 i04), "small boy" (pic_35 i09), "little girl" and "small girl" were treated the same way.

## Unintended oddities (9, in 8 of 25 pictures)

Grouped by kind:

- **Unclear overlap, hose in front of or behind a leg (2)**
  - pic_34: the upright part of the hose runs along the woman's dress or leg, and it is hard to tell which side it is on
  - pic_39: the same, for the man's leg
- **Wind cues missing or ambiguous (2)**
  - pic_41: windy enough to blow a hat away, yet no clothes, hair or flowers look windblown
  - pic_32: the swing's ropes are not parallel and the seat is tilted; read as wind, but could look like a crooked drawing
- **Figure not grounded (1)**
  - pic_38: the runner's feet are slightly above his shadow, so he may look as if hovering
- **Motion cue ambiguous (1)**
  - pic_35: the walking woman's motion lines leave her direction unclear, towards the box or away from it
- **Animal behaviour (1)**
  - pic_36: the bird faces the cat and does not seem to have noticed it [bird, profile]
- **Mildly unusual placement or casting, "not impossible" (2)**
  - pic_44: an adult on a children's seesaw is "a little unusual"
  - pic_50: two potted plants stand alone in the middle of the lawn, "a slightly odd place"

Oddities about animals, counted by angle:

| angle | count | where |
|---|---|---|
| profile | 1 | pic_36 bird |
| three-quarter front | 0 | none |

No describer reported anything about an animal's drawing, such as legs, heads or posture, as wrong.
