# Scores summary, set d (pic_75 to pic_98)

Coverage check: all 261 items in keys_d.json across the 24 pictures have exactly one score in scores_d.json. None is missing and none is invented (checked by script against the key).

## Mean score by item type

| Type | Items | Mean |
|---|---|---|
| entity | 156 | 0.962 |
| action | 77 | 1.000 |
| inference | 16 | 1.000 |
| contradiction_notice | 6 | 1.000 |
| contradiction_explain | 6 | 1.000 |
| **all** | **261** | **0.977** |

## Items scored 0, 0.5 or misread

All six are 0, all on the same item: "There are a few white clouds".

| Pic | Id | Target | What the describer said |
|---|---|---|---|
| pic_87 | i08 | There are a few white clouds | Says sunny; no clouds anywhere |
| pic_88 | i08 | There are a few white clouds | Says sunny; no clouds anywhere |
| pic_89 | i03 | There are a few white clouds | Says sunny; no clouds anywhere |
| pic_90 | i05 | There are a few white clouds | Says sunny; no clouds anywhere |
| pic_91 | i05 | There are a few white clouds | Says sunny; no clouds anywhere |
| pic_92 | i04 | There are a few white clouds | Says sunny; no clouds anywhere |

No item was scored 0.5 or misread.

## Judgement calls (score 1 with a call)

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_78 | i06 | unsure | "Looks about to trip over it." The unsure section says she could be walking past the box. |
| pic_79 | i03 | unsure | Dog begging for the ice cream. The unsure section adds "simply sitting up alert". |
| pic_80 | i02 | unsure | Eating ice cream. The unsure section says it could just be held at mouth level. |
| pic_83 | i06 | unsure | Sitting on thin air is stated only in the unsure section, with squatting as the other reading (leaning toward the invisible seat). |
| pic_83 | i07 | unsure | Same as i06: "no bench, chair or box under him", only in the unsure section. |
| pic_86 | i02 | two | The free description says the bird is "next to (or pecking at)" the sandwich. The inventory says "about to take it". |
| pic_86 | i03 | unsure | The inventory has the bird about to take the sandwich. The unsure section gives stealing or "just lying there", and says "the woman doesn't notice either way". |
| pic_86 | i16 | unsure | A bucket on his head. The unsure section adds "or a strange grey hat". |
| pic_87 | i05 | unsure | Ready to catch. The unsure section adds "raised defensively". |
| pic_92 | i02 | unsure | Ready to catch. The unsure section adds "slightly defensive". |
| pic_94 | i01 | unsure | Planting. The unsure section adds "or pulling it out". |
| pic_95 | i03 | unsure | Hoping for ice cream. The unsure section adds "just sitting up looking around". |
| pic_97 | i04 | unsure | The hose is squashed, which is why there is no water. The unsure section says the hose could just be lying under the dog's feet. |
| pic_98 | i01 | unsure | Reaching for the hat. The unsure section adds "or waving". |

## Items with a word under "who"

| Pic | Id | Describer's word | Item's names |
|---|---|---|---|
| pic_91 | i03 ("A man is waving") | woman | man, guy, father, dad, person |

## Unintended oddities

Only 4 of the 24 pictures have one, and none is about an animal.

**Object looks pasted onto the tree (3)**
- pic_86: the ball in the tree sits on a short branch sticking out of the foliage and looks slightly pasted on.
- pic_87: the fish sits on a short branch sticking out of the foliage outline, like a cut-out pasted onto the tree.
- pic_88: the ball sits on a short branch sticking out of the tree's outline and looks a little pasted on.

**Scene physics inconsistent (1)**
- pic_98: there are strong wind lines, but nothing else (trees, other people's clothes) seems affected by the wind.

**About animals, counted by angle:** none (0 for profile, 0 for three-quarter front).
