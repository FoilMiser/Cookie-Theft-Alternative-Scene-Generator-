# TPDB v0.86: new test pictures a ninth time, with readers that worked as v0.84's, under a newer app

TPDB makes cartoon pictures for picture-description tests. Each picture holds people, animals and events that a person should notice. Some hold something impossible. Code builds every picture. AI readers then describe it without seeing the answer key.

Sam asked for the next version, v0.86; it works from the list in `vision/flaws_v085.md`, as the RUNBOOK says.

**What is new**

- **New probes (test pictures) a ninth time.** v0.85's test met neither of the two yardsticks for a drawing test, so no drawing changed. v0.85's 104 probes were set aside and 114 new ones were built, on new seeds, under names that no earlier set picture or probe had. No reader of any test had seen them. With the set, every event type is in at least five pictures and every animal angle in at least two.
- **The set, read a seventeenth time.** The set's 21 pictures are built again under placement revision 80 and are v0.85's to the pixel; their pixels are the same since v0.70.
- **Full marks on all but one thing.** 1,452 of the 1,453 things to find have full marks, and all 64 event types pass, 63 of them at 1.00. The one has half marks: in a set picture a duck is said to swim next to the bread, where the key says it has come to eat it. Neither of v0.85's two half marks came again. The new probes carry 59 of the 64 event types; the other five are only in the set.
- **The AI readers worked as v0.83's and v0.84's did.** v0.85's readers thought longer, and its list asked whether that would stay. It did not: these readers spent 2.8 seconds thinking on a picture, where v0.85's spent 5.6 and v0.84's 3.3. Every helper was started at the effort setting xhigh, given on its own start, and its record was read back. No bundle was read twice. So this test is compared with v0.85 and v0.84, and v0.82's side counts are set apart.
- **A newer app, and a caution with it.** The app that runs the helpers is version 2.1.352, where v0.82 to v0.85 had 2.1.347, and the standing instructions it gives a helper are another text, among other changes in what a helper is sent. The prompt is the same but the folder, the count and the pictures. Eight parts of rows of the old complaints are out of their range since v0.72, with v0.82 set apart, each by one picture (one part in v0.85; none in v0.84). The scorers' odd spots are level (0.48 a picture; 0.47 in v0.85).
- **One yardstick came close.** The branch under a thing in a tree was called odd in 5 of 19 pictures; 6 would start a drawing test (2 in v0.85; none in v0.84). Two of the five are borderline, and three readers of new pictures offer a plank, a shelf or a ledge. No reader said that a bush seems to float (three would start a test). Nothing was drawn, and both yardsticks stay on v0.87's list.
- **The test records, a release of their own.** As from v0.83, the subfolders of `vision/` (each screen's key, descriptions and scores, the benches and the design tests) are not in git or in the release zip. This release's are in `tpdb_records_v0.86.zip`, for the GitHub release `records-v0.86`; `vision/RECORDS.md` lists them all.

Looked at and left (`vision/flaws_v086.md` says why): the swing, now read on nine sets of new pictures; the man in red's small moustache, named more often again, and the word for him; the hose's bulge and the dog on it, read as meant; the pointer's target; a runner said to head toward a thing in the way; a walker's way called unclear; the park's rock, its lamp post and the pond's edge, each one picture over its range; the duck and the bread, the one item with half marks; seeds said to fall to the bird, back in its range; the sitter on nothing; the event types still flagged often (water going up, the heavy man's seesaw, the dog on the hose), 21 of their 23 flags another reading offered only in the unsure section; the pan's water; the kite's string. Left, as the list proposed: an action and its reverse, and the drawings that earlier releases tested.

**Kept by Sam's decision:** the frightened face of the girl on the seesaw.

__INTRO_RESULT__

Everything is built by code and can be built again. The cast is modeled and posed in Blender (Blender 5.2.3 LTS), and the generator in `scenegen/` puts the scenes together in SVG. From v0.24 the whole cycle also runs on Windows with an installed Blender (`RUNBOOK.md`, Setup).

Source and release history: https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator- (each release is one commit; `RUNBOOK.md` there says how a release is made).

## What the readers made of the new pictures

"Final test" is the blind test of all 135 pictures: the set's 21, v0.85's to the pixel under new numbers, and 114 new probes. The set is compared with the earlier tests by picture name; the probes are other pictures, so they are compared as rates. The counts come from the readers' own files, read by one analyst per test with the same brief (`vision/flaws_v086.md`), but for the last four rows, which are scores, the row on the four grown figures, which is `tools/cycle/who_cmp.py`'s count, and the row on the bush, which is a search for the words. There was no drawing test in this release.

| What the tests found | v0.83 | v0.84 | v0.85, by readers that thought longer | v0.86, under a newer app |
|---|---|---|---|---|
| The swing said to hang straight down though the lines show it moving | 1 of the 4 new (its ropes straight in a strong wind); not the set's swing | 2 of the 4 new; not the set's swing | 1 of the 4 new; one more new and the set's swing said so and excused at once | 1 of the 4 new, and the set's swing; one more new hedges the lines only |
| The lines under the swing read as something else | 1 of 5 | 1 of 5 | 0 of 5 | 1 of 5 |
| The dog on the hose said plainly to stop the water | 1 of 5 (4 with a hedge) | 1 of 5 (4 with a hedge) | 0 of 5 (5 with a hedge) | 1 of 5 (4 with a hedge) |
| The branch under a thing in a tree called odd | 3 of 19 | 0 of 19 | 2 of 19 | 5 of 19 (two of them borderline) |
| The pointer said to point at another thing, or his target unclear | 1 of 5 | 1 of 5 | 3 of 5 | 0 of 5 (four raise another target and rule it out) |
| A bush said to float | in no reader's file | in no reader's file | in no reader's file | in no reader's file |
| The man in red's mark under the nose named plainly or doubted | 5 files of 25 | 3 files of 25 | 11 files of 30 | 14 files of 27 |
| The man in red called a boy or a young man first, by the analyst's count | 7 files | 5 files | 4 files | 3 files |
| The four grown figures read as young first | 8 of 114 | 8 of 114 | 7 of 118 | 2 of 128 |
| A man's wave given another reading or a purpose beside it | 2 of 5 | 0 of 5 | 0 of 5 | 0 of 5 |
| A runner said to head toward a thing or a figure in the way | 0 of 5 | 3 of 5, each with a hedge | 2 of 5, each with a hedge | 2 of 5, each with a hedge |
| Event types that pass | 64 of 64, all at 1.00 | 64 of 64, all at 1.00 | 64 of 64, 62 at 1.00 | **64 of 64**, 63 at 1.00 |
| Things with full marks | 1,408 of 1,408 (1,117 of 1,117 in the new pictures) | 1,299 of 1,300 (1,008 of 1,009) | 1,349 of 1,351 (1,059 of 1,060) | **1,452 of 1,453** (1,162 of 1,162) |
| The set | 1.00 over 291 items | 1.00 over 291 items | 1.00 over 291 items (one at half marks) | 1.00 over 291 items (one at half marks) |
| Odd spots a probe picture | 0.46 | 0.39 | 0.44 | 0.45 |

**How to read this table.** The scores compare across all four tests. The other rows compare between the four with two cautions: v0.85's readers thought longer, and v0.86's ran under a newer app that gives a helper other standing instructions, so a count that is up by a picture may be the readers and not the pictures. v0.82's test, by readers who worked differently, is set apart and is not in the table. On the set's 21 pictures, the same to the pixel in all four tests, 38 of the 52 row parts that count a set picture kept their count from v0.85, 12 moved by one picture, 1 by two and 1 by more (the kite's string, which this test's analyst counted where the last two listed it apart), and the odd spots were 9, 9, 13 and 14. The probes are new pictures in each test. A change of three or four pictures in one final test is no evidence by itself. That is why each new drawing is first tested on its own, with three readings a picture in each arm.

## The drawing tests

There was none in this release: nothing new was drawn or placed. The last one is v0.75's (`vision/isolation_v075.md`). Neither of v0.85's two yardsticks for one was met; the branch came within one picture of its own.

The check of what a reader sees at its start was run before the final test's readers started. Nothing named a drawing.

__DESIGN_TESTS__

## Placement revision 80

Every record stores the placement revision it was made with. v0.86 pictures use revision 80. The header comment of `scenegen/scene.py` says what each rule does and what it costs.

Revision 80 places and draws as revision 79 does. v0.75's switch (`SEAM` at `B` in `scene.sw75`) acts unchanged. v0.70's switches (`scene.sw70`) act unchanged: the swing has no shadow (`SWINGSHADE` at `B`), and the fork in the branch is in the source and off (`TREEFORK`).

The cast is v0.85's (builder 0.68.0). The gallery is v0.85's files, checked one by one: 194 renders. The library holds the 433 variants that the set and the new probes use: 391 of v0.85's 431, the same files, and 42 rendered from the same cast for the new probes.

A v0.85 record rebuilds with the v0.85 package, and a v0.86 record with v0.86's.

__INSPECTION__

__CALIB_NOTE__

__SCREEN_SECTION__

## The generated set

__SCENES_TABLE__

__ISO_TEXT__

## How many pictures the generator can make

__COMBOS_TABLE__

## Key words, frequency and age of acquisition


Unchanged from v0.20: every item record carries its key word's Zipf frequency (f, for things and actions only) and its
age of acquisition (a, from the bundled excerpt of Kuperman, Stadthagen-Gonzalez and Brysbaert, 2012) at weight 0;
`scenegen/norms/aoa_kuperman2012.tsv` keeps the citation and source in its header and every record stores its sha256.
The licence note and what the pilot should test are in the v0.20 README section of the same name (the CC BY-NC-ND 3.0
question about shipping an excerpt; the model with AoA against the model without, pre-registered; AoA kept varying apart
from frequency when choosing the pilot's pictures). Before the pilot, check the bundled rows against the original file
(`python -m scenegen.difficulty --check-aoa <the original .xlsx or .csv>`).

## Folders

| Folder | What it holds |
|---|---|
| `assets/render_assets.py` | Renderer 0.4.0 (per-pose `hide` lists for swapped body parts; from v0.31 a pose name with `~near` or `~far` draws a figure in two pieces at its far leg, and from v0.32 `~body` and `~legs` at both legs, for the bench; from v0.46 a family's config can ask for a wider line round the figure's outer edge (`silhouette_px`), a line that takes no light (`unlit`) and cel tones of its own (`cel`); from v0.47 those tones can light a figure's trunk by its normals in the rest pose (`rest`), so the shadow's edge does not break where an arm bends the trunk's skin; from v0.48 a side view of a pose can be drawn with face states of its own (`profile_face` in the pose's config, `expression_states_profile` in the family's), and the scale is read from `TPDB_PPM`) |
| `assets/blender_run.py` | Lets the `bpy` scripts run with plain `python`, inside an installed Blender where the `bpy` module is missing |
| `assets/validate_assets.py` | Checks for every rendered variant; from v0.32 a piece of a split figure is checked by its base pose, and the manifest schema takes the `~` suffix; from v0.46 a record that carries its own cel tones is measured against those tones, and the schema takes the line's and the tones' new fields; from v0.47 the schema takes the manifest's `rest` field |
| `assets/cast/castlib/` | Cast library: `core.py`, `face.py`, `people.py`, `actions.py` (79 actions), `animals.py`, `specs.py`; v0.29 added the dogs' `sleep_paws`, `sleep_paws_turn` and `sit_wait` and the duck's `swim_eat` and `swim_look`, v0.30 draws nothing new, v0.31 widens the vest, v0.32 carries a box on the whole forearm, v0.33 draws nothing new, v0.34 gives the woman in yellow long hair (and, off, a dress across the lap seated), v0.35 draws nothing new, v0.36 draws the grandfather's moustache and sits the bucket higher, v0.37 and v0.38 draw nothing new in the cast, v0.39 redraws the cast: the seams where parts overlap, feet and ankles, the mid-section, the man in red's age, the quadrupeds' legs, paws and builds, and every animal at four angles, v0.40 redraws the reach for a blown hat, the hose held in two hands and the goat's graze, v0.41 folds the begging dog's forelegs, v0.42 redraws the goat, the dogs, the trousers' waist, the shoes and the woman in yellow's hair, v0.43 lays the reading dog down and redraws the dogs' legs, the goat's horns and beard and the two women's heads, v0.44 sits the reading dog up in reading glasses, redraws the cats' ears, the goat's beard and the dogs' noses, gives props colours of their own and redraws the run, the sand spade, the nozzle's inspection, the call from the seesaw and the content face, v0.45 enlarges the ice cream, redraws the camera, the shoes' soles, the trowel, the paint roller, the carried box and the kite's reel, turns the hose inspector's head to the viewer and hides the swimming duck's legs, v0.46 draws the whole cast again: a heavier outer line and two flat tones, no added neck under the three smaller heads, higher necklines, fuller sleeves, no wrist seam, the vest's bands on the vest, a plain wire for the glasses, a smoother moustache and a line mouth on a dark line of its own, and v0.47 draws the cast's anatomy again: sloped shoulders, tapered arms and legs with their joints, a thumb, a wedge shoe on a sole, a skirt that turns with the thighs, a nose with no line round it, a three-quarter side view, glasses as flat rings, the cardigan's V and buttons, a wider moustache in two halves, the animals' eyes, markings, tails and paws, and the weak actions (the walk, the run, the sit on the ground, the reading dog's pose of its own, the dog on the hose, the peck and the stalk), and v0.48 draws the heads, faces and hair again (an egg head with a jaw and a chin, a smaller and lower face with a plain line for a mouth, hair cut along a curve with a parting, a face of its own for a side view, one flat tone, a tee to the hips, feet turned out) and every animal's body and limbs (the dogs' and cats' bodies, joints, skulls and tails, the cats' eyes, the goat's barrel, legs and face), and v0.49 draws every person's head again (a jaw down to a corner and a rounded chin wider than the neck, a shape for each kind of person in `core.HEAD49_SHAPES`, the neck a part of its own), with a wider moustache and the ice cream at the mouth; v0.55 draws the lower body of a seated figure in stiff pieces; and v0.56 draws twelve poses again and adds `hold_bike`, `throw_bread` and the songbirds' `tug`, each behind a switch `TPDB_<NAME>56`; v0.64 draws nothing new: its three trial drawings (`TPDB_WALK64`, `TPDB_LIP64`, `TPDB_SITAIR64`) are in the source and off; nor does v0.65 (`TPDB_ROD65`, `TPDB_ROLLER65`); v0.68 draws the waving hand open (`TPDB_WAVE68`), and its trial duck (`TPDB_DUCKLOOK68`) is in the source and off |
| `assets/cast/gapcheck.py` | Finds body parts that come apart in any pose |
| `assets/cast/render_set.py` | Renders a list of variants |
| `assets/cast/out086/` | The 18 `.blend` families, their render configs and `cast_catalog.json`: v0.85's cast, the same files (builder 0.68.0) |
| `assets/cast/lib086/` | Every variant the generated scenes and probes use (433): 391 of v0.85's renders, the same files, and 42 rendered from the same cast for the new probes |
| `assets/cast/gallery086/` | v0.85's gallery renders, the same files: every action the templates use, every animal pose, lineups, expressions (__GALLERY_N__, all pass the validator) |
| `scenegen/` | The generator (0.86.0, placement revision 80, with no switch of its own; v0.75's switch is `scene.sw75` and `SW75_DEFAULT`, v0.70's switches are `scene.sw70` and `SW70_DEFAULT`, v0.69's `scene.sw69` and `SW69_DEFAULT`, v0.68's `scene.sw68` and `SW68_DEFAULT`, v0.67's `scene.sw67` and `SW67_DEFAULT`, v0.66's `scene.sw66` and `SW66_DEFAULT`, v0.65's `scene.sw65` and `SW65_DEFAULT`, v0.64's `scene.sw64` and `SW64_DEFAULT`, v0.63's `scene.sw63` and `SW63_DEFAULT`, v0.62's `scene.sw62` and `SW62_DEFAULT`, v0.61's `scene.sw61` and `SW61_DEFAULT`, v0.60's `scene.sw60` and `SW60_DEFAULT`, v0.59's `scene.sw59` and `SW59_DEFAULT`, v0.58's `scene.sw58` and `SW58_DEFAULT`, v0.57's `scene.sw57` and `SW57_DEFAULT`, v0.56's `scene.sw56` and `SW56_DEFAULT`); `draw.py` holds the square wheel's three bench drawings (`SQUARE_STYLE20`), the barrow's two bench legs (`LEG23`), the riders' bench offsets (`RIDE24`), the bench values of `BARROW_SHADOW25`, `BIRD25` and `PAW25`, the swept heap's two drawings (`SWEEP26`) the bicycle's two wheels (`WHEEL27`), the fallen ice cream's three drawings (`SPLAT28`), the seesaw's inset (`SEESAW_IN28`) and its handle raised with a rider (`up`), the swing's three bench drawings (`SWING35`), the long box (`long_box`), the hose through its points (`hose_through`) and its end over a figure (`hose_tail`), the laundry basket's bundles drawn as cloth (`laundry_basket`, `cloth`) and a water drop (`drop`); `library.py` the shadow's two (`SHADOW28`), the sleeper's wider one (`SHADOW29`) and a figure turned about a point (`Placed.rot`, the child on a swung seat); `difficulty.py` (the item model, `zipf`, `aoa`); `norms/aoa_kuperman2012.tsv` (the AoA excerpt); `cairo_compat.py` (cairosvg on the pycairo wheel's cairo where the system has none); `reach.py` lists the poses the templates can ask for |
| `scenes/` | The v0.86 set: SVG, colour PNG, grayscale PNG, thumbnail and JSON record per picture |
| `probes/` | Probe pictures that put every template in front of the readers at least five times (three until v0.71); screened, not part of the set. v0.86's 114 are new, on new seeds, under names that no earlier set picture or probe had |
| `site/` | The showcase page |
| `vision/` | The isolation bench (`isolation_bench.py`, `isolation_v012.md` to `isolation_v075.md` and their rounds; none in v0.21, v0.37, v0.71 to v0.74 or v0.76 to v0.86), flaw lists (`flaws_v04.md` to `flaws_v086.md`), the test-retest (`retest_v09.md`, `v09_retest/`), the design tests (`fork_tests_v08.md`, `design_tests_v09.md` to `design_tests_v061.md`), screen tools and prompts (`screen_prompts.md`, `remark_topics.py`) and `screen_summary.json`. Its subfolders are not in this package or in git: they are zips on the GitHub releases named `records-v0.XX`, which `vision/RECORDS.md` lists. They hold the keys, descriptions and scores and each screen's `gate.json` of all eighty-three screens (v0.4 to v0.86), v0.60's set read again (`v060r/`), the review of v0.55's pictures that v0.56's list comes from (`review_v055/`), the benches' rounds and the design tests' pictures |
| `combos.json`, `calibration.json` | Combination counts; measured inference difficulty per template (also the planner's priors) |
| `garden/` | The v0.3 Garden prototype, kept for comparison |
| `RUNBOOK.md`, `tools/` | How each release is made, step by step, and the scripts that set up, build, search, verify, prune and screen a release; from v0.47 `tools/cycle/forced_cell.py` builds a cell from forced template sets and `tools/cycle/yield_set.py` counts how often a forced set places, with a rule's switch at each of its values; new in v0.48, the helper scripts that earlier releases kept in a scratch folder: `probe_angle.py`, `more_probes.py`, `iso_t4_wide.py`, `merge_iso.py`, `gate_yaw.py`, `strict_count.py` and `who_called.py`; and from v0.50 `tools/cycle/age_scenes.py`, which builds pictures of the last screen again with trial casts and counts what their figures are called; and from v0.51 `tools/cycle/extra_probes.py`, which forces probes for a carrier that the counts by template do not see; and from v0.52 `tools/cycle/fig_pairs.py`, which makes the sheets and prompts of a blind bench of two drawings of the same figures, and `tools/cycle/who_build.py`, which builds the last screen's pictures again with a trial cast; and from v0.53 `tools/cycle/bench_build.py`, `bench_prepare.py` and `bench_tally.py`, a bench in whole scenes that asks two questions of one set of readers, `tools/cycle/calib_cmp.py`, which counts what moved between two calibrations, and `tools/cycle/crops.py`, which cuts named elements out of built pictures onto a sheet; and from v0.54 `tools/cycle/pixcmp.py`, which says which pictures of a folder are another folder's to the pixel, `tools/cycle/who_pose.py`, which counts what a screen's readers called a figure by its pose, and `tools/cycle/retest.py` (v0.53's), which compares the scores of the pictures that came back with the last screen's; and from v0.55 `tools/cycle/sit_screen.py`, which prints what two screens' readers doubted about the seated figures of the same pictures ; and from v0.56 `tools/cycle/bench_round2.py` and `bench_tally2.py`, a bench's second round and its readers' lines (`tools/cycle/fig_pairs.py` and `fig_pairs_tally.py` are v0.56's own); and from v0.57 `tools/cycle/carry_over.py`, which builds every record of the last release again under the new revision from its own regeneration data for a like-for-like release, `tools/cycle/t4_cell_iso.py`, which searches for a tier-4 cell together with its isomorph, and `tools/cycle/retest.py`, which compares two screens item for item by group of pictures (the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` are v0.57's own: the last screen's reading as an arm, and from v0.58 a reader with a row's pictures in one arm only in both rounds); and from v0.64 `tools/cycle/fix_summary.py` is run after a carry-over too, as `carry_over.py` copies the last release's `showcase_summary.json` |
| `requirements.txt`, `.gitignore`, `.gitattributes` | The Python packages (Pillow pinned, as it changes every embedded asset) and the repository's settings |

## How to run

```bash
python -m venv .venv && source tools/env.sh      # from Git Bash on Windows too
pip install -r requirements.txt                  # the cast needs Blender 5.2.3 LTS: installed, or pip install bpy==5.2.3 on Python 3.13

python assets/cast/build_cast.py assets/cast/out086                 # build the cast (under a minute)
cd assets/cast && python gapcheck.py out086 person.kai && cd ../..  # check one character's poses for parts that come apart
python -m scenegen.generate --tier 3 --setting playground --seed 7 --out scenes
python -m scenegen.generate --from-record __REBUILD_EXAMPLE__ --out tpdb_work/check   # exact rebuild
python -m scenegen.reach --out reach.json                          # the poses the templates can ask for

python -m scenegen.batch showcase --out scenes
python -m scenegen.calibrate --out calibration.json
python -m scenegen.difficulty --check-aoa <the original Kuperman et al. file>   # compare the bundled AoA rows
python -m scenegen.combos --out combos.json
TPDB_TRIP48=O python vision/isolation_bench.py tpdb_work/bench tpwN_1 tpwN_2   # one template alone, cropped (here with revision 44's trip)
python vision/prepare_screen.py scenes,probes vision/v086   # then describe and score: vision/screen_prompts.md
bash tools/cycle/summarize.sh                               # add the screen to vision/screen_summary.json
python vision/gate.py vision/v086 scenes,probes
python -m scenegen.site --scenes scenes --gallery assets/cast/gallery086 --old-gallery <v0.85 renders of the same variants> \
    --combos combos.json --screen vision/screen_summary.json --out site
python3 package_release.py 0.86 --single   # the release as one zip, tpdb_v0.86.zip
python3 package_release.py 0.86 --records  # this release's test records, tpdb_records_v0.86.zip (vision/RECORDS.md)
```

The release is one zip, `tpdb_v0.86.zip`, about __ZIP_MB__ MB. Google Drive does not virus-scan a file over 100 MB, so it asks to confirm the download ("can't scan this file for viruses"); the file downloads as normal after that. `package_release.py` checks, file by file, that the zip holds every file of the release. Without `--single` it writes the same release as zip parts under 50 MB each, with the README and the set's pictures beside them, for browsing in Drive.

Exact rebuilds hold within a release: a v0.63 record rebuilds with the v0.63 package. They also depend on Pillow, pinned in `requirements.txt`: Pillow 13 resamples RGBA differently from 12, and every embedded asset changes. A different cairo moves a few pixels by one level and leaves the SVG identical. Renders from an installed Blender differ from the Linux module's only in sub-pixel anti-aliasing on the outlines, with identical anchors and geometry, so the library mixes the two.

## Known limits

- The weights are still the spec's starting values: every predicted completeness is a placeholder
  until the pilot fit.
- The blind screen used AI readers. It is a filter for illegible drawing; the pilot with people
  remains the test of difficulty.
- __LIMITS__
- The cast is a stand-in. Final character art would replace the models; rigs, poses, faces,
  anchors and manifests carry over.
