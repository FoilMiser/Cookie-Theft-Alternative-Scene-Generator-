# Scores summary, set c (pic_51 to pic_74)

Scored from desc_pic_51.md to desc_pic_74.md against keys_c.json. Results are in scores_c.json.

**Coverage check:** I checked every item in keys_c.json against scores_c.json. All 240 items in the 24 pictures have exactly one score. No item is missing and no id was added that is not in the key. Per picture: 51:9, 52:11, 53:10, 54:10, 55:9, 56:9, 57:10, 58:9, 59:11, 60:10, 61:10, 62:10, 63:15, 64:9, 65:5, 66:7, 67:16, 68:16, 69:12, 70:8, 71:10, 72:7, 73:8, 74:9.

## Mean score by item type

| Type | Items | Sum | Mean | Mean without pic_56 |
|---|---|---|---|---|
| entity | 147 | 146 | 0.993 | 1.000 |
| action | 65 | 62 | 0.954 | 1.000 |
| inference | 16 | 16 | 1.000 | 1.000 |
| contradiction_notice | 6 | 5 | 0.833 | 1.000 |
| contradiction_explain | 6 | 5 | 0.833 | 1.000 |
| **all** | **240** | **234** | **0.975** | **1.000** |

No item got 0.5 or "misread". All six items below 1 are in pic_56.

## Main flag: pic_56 does not match its key

desc_pic_56.md describes a park: an older woman eating ice cream, a girl holding a yellow balloon, a boy with a camera, a pond, a lamp post and a bench. The text is nearly word for word the same as desc_pic_57.md. The key for pic_56 is a back garden with a girl on a swing, a man watering flowers with a frying pan (the contradiction) and a man painting the fence. None of that is in the description. The pic_57 describer also wrote: "this picture looks the same as pic_56". So the picture shown as pic_56 was most likely the pic_57 scene, or the pictures and keys were misaligned. I scored the six missing items 0, not "misread", because the describer does not seem to have seen the keyed scene. The pic_56 picture or probe should be checked before this result is used. I did not open any picture to confirm this.

## Items scored 0, 0.5 or misread

| Pic | Id | Target | What the describer said |
|---|---|---|---|
| pic_56 | i01 | A girl is on the swing | No swing. A girl stands on the grass holding a yellow balloon. |
| pic_56 | i02 | A man is watering the flowers | No man and no watering. |
| pic_56 | i03 | Something is wrong with what the person is watering with | "Nothing looks impossible or unintentionally strange." |
| pic_56 | i04 | Watering with a frying pan instead of a watering can | No pan and no watering mentioned. |
| pic_56 | i05 | A man is painting the fence | No man and no painting mentioned. |
| pic_56 | i09 | It is the back yard of a house | Describes a park with a pond, path, lamp post and bench. No house or yard. |

## Items given a "call"

All 14 calls are "unsure". The free description and inventory state the target plainly, and only the unsure section offers another reading. There are no "two" calls and no "near" calls.

| Pic | Id | Call | Why |
|---|---|---|---|
| pic_51 | i03 | unsure | Girl points into the sky at the clouds. Unsure section: she could be pointing at the top of the swing set. |
| pic_54 | i03 | unsure | The text says cardboard box. Unsure section: it could be a birdhouse or nest box whose pole is missing. |
| pic_58 | i02 | unsure | Child looks upset or worried. Unsure section: it could be concentration while reaching. |
| pic_58 | i04 | unsure | "As if they have just let go." Unsure section: the balloon could belong to nobody and have drifted in. |
| pic_61 | i02 | unsure | Girl is "stuck up there". Unsure section: it could be simple surprise or excitement. |
| pic_62 | i02 | unsure | The dog wants a walk. Unsure section: it could just be carrying the lead around. |
| pic_67 | i05 | unsure | Child is dismayed over the dropped scoop. Unsure section: the hand at the mouth could be licking ice cream off the fingers. |
| pic_67 | i13 | unsure | Woman waves, with motion marks. Unsure section: she could be reaching toward the awning or a window. |
| pic_68 | i07 | unsure | Man is drinking in a sitting position. Unsure section: he could be squatting. |
| pic_68 | i08 | unsure | "Looks impossible." The squatting reading in the unsure section would remove the oddity. |
| pic_68 | i09 | unsure | He is "sitting on thin air". Unsure section: he could be squatting. |
| pic_69 | i01 | unsure | Woman reaches up for her hat. Unsure section: she could be waving. |
| pic_71 | i02 | unsure | Woman is apparently eating the ice cream. Unsure section: she could be just holding it near her face. |
| pic_72 | i01 | unsure | The dog holds a lead. Unsure section: it could be a rope toy. |

I gave no call in a few cases even though the unsure section had an alternative:
- The alternative was itself an accepted phrasing: "asleep or resting" in pic_64 i01 and pic_73 i01, and "box someone left" in pic_63 i08 and pic_74 i02.
- The alternative only asked whether the oddity was deliberate or a mistake, and still said nothing supports the object: pic_54 i05, pic_62 i06, pic_67 i11 and pic_70 i03.

## Items with a word under "who"

None. Every action figure was first called by one of the item's names or by a plain equivalent. The figures were called "boy" for teenagers, "older woman" or "elderly woman" for grandmothers, "older man" for grandfathers, and "small girl" or "little girl" for girls.

## Unintended oddities, grouped by kind

The describers reported 5 unintended oddities in 5 pictures. The other 19 pictures had none.

**Prop on a branch that looks stuck on (2)**
- pic_53: the branch the bird sits on looks like a single stick stuck straight out of the round canopy [bird, profile]
- pic_67: the beach ball rests on a branch drawn sticking out over the tree's leaves, which looks flat or pasted on

**Pose or direction that reads two ways (1)**
- pic_59: the ice-cream man's walking direction is unclear. His face and cone point right, but his stride could read as stepping left.

**Set element missing compared with sibling pictures (1)**
- pic_70: there is no street lamp or bench, unlike the other park pictures. The ladder stands roughly where a lamp post might be, which may be what it was meant to lean on.

**Duplicate picture (1)**
- pic_57: the picture looks identical to pic_56. See the main flag above.

**Animal oddities by angle**
- profile: 1 (bird, pic_53)
- three-quarter front: 0

No oddity was reported about a dog, duck or goat.

---

**Added after scoring (not by this scorer).** The description of pic_56 above was of the wrong picture: reader 10 wrote the park of pic_57 under pic_56 as well (its file is kept as `slip_reader10_pic56.md`). A fresh reader described pic_56 alone, with the same instructions, and a fresh scorer marked it (`scores_c56.json`, `scores_summary_c56.md`: 9 of 9 full, one "unsure"). `scores_c.json` now holds that pic_56, and pic_57's one oddity ("looks identical to pic_56"), which came from the slip, was taken out. This scorer's own file is kept in the work folder.
