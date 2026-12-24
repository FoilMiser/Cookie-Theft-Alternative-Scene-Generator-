# TPDB v0.89: four small drawings put right

TPDB makes cartoon pictures for picture-description tests. Each picture holds people, animals and events that a person should notice. Some hold something impossible. Code builds every picture. AI readers then describe it without seeing the answer key.

v0.88 gave everyone new hands. v0.89 is a small release: it mends four places where a drawing did not look like the real thing.

**What is new**

- **The dustpan** beside a swept heap lies flat on the paving, open to the heap. Before, it stood tilted with nobody holding it, and readers wondered about it.
- **The giant fork** that somebody sweeps with has a whole handle. Before, a grown sweeper's shirt cut a notch out of its upper end.
- **The yellow dress** covers the bent knee when its wearer runs or digs. Before, a patch of bare skin came through the cloth.
- **The far sleeve at a book.** Whoever sits or stands with a book in long sleeves now holds the cover from below. Before, the end of the sleeve showed as a dark blob or a thick dark edge under the book.
- **The rest is v0.88's.** 20 of the set's 21 pictures are v0.88's to the pixel. The other one, `T3_street_s7133`, has the new dustpan and fork.
- **All 64 event types pass.** 1,365 of 1,366 things to find have full marks, and no reader doubts any of the four mended places.
- **One drawing was tried and not taken.** The branch under a thing in a tree was drawn anew in three forms, and each was tested blind against the old one. None met the rule that was set before the first test, so v0.88's tree stays (`vision/isolation_v089.md`).
- **New probes (test pictures).** v0.88's 103 were set aside and 106 new ones were built, on new seeds, under names that no earlier set picture or probe had.
- **The test records are a release of their own,** as from v0.83: `tpdb_records_v0.89.zip`, for the GitHub release `records-v0.89`; `vision/RECORDS.md` lists them all.

**Still to mend.** The readers' remarks led to four more small faults, all in v0.88's drawings too: the child on the slide sits on its near edge and not down inside it; the painted dog has one paw's paint on its shin or beside its foot; the garden hose meets the hand from below, apart from its nozzle; and the old man's far sleeve makes a small loop at the broom. They head the list for v0.90 (`vision/flaws_v089.md`). The first is an old one: four other places for the child were tried in earlier releases, and none was taken.

**What the readers cannot say** is whether a drawing looks good. The bare knee was in ten pictures of earlier tests, and no reader named it. The dark sleeve end was in five pictures of v0.88's test and nobody named it there; one reader of v0.82 had, and it was passed over. Both were found by looking. That stays a matter for the eye.

**Kept by Sam's decision:** the frightened face of the girl on the seesaw, and the branch in the tree.

__INTRO_RESULT__

Everything is built by code and can be built again. The cast is modeled and posed in Blender (Blender 5.2.3 LTS), and the generator in `scenegen/` puts the scenes together in SVG. From v0.24 the whole cycle also runs on Windows with an installed Blender (`RUNBOOK.md`, Setup).

Source and release history: https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator- (each release is one commit; `RUNBOOK.md` there says how a release is made).

## What the readers made of the new pictures

The test read 127 pictures: the set's 21 and 106 new probes. The readers are the same AI model as v0.88's, at the same setting. Twenty of the set's pictures did not change, so whatever moves on them is the reading and not the drawing.

| The 20 set pictures that did not change | v0.88's readers | v0.89's readers |
|---|---|---|
| Things with full marks | 274 of 274 | 274 of 274 |
| Judgement calls per 100 items | 12.4 | 10.9 |
| Odd spots a picture | 1.95 | 1.40 |

| All pictures | v0.87 | v0.88 | v0.89 |
|---|---|---|---|
| Event types that pass | 64 of 64, all at 1.00 | 64 of 64, all at 1.00 | **64 of 64**, 63 at 1.00 |
| Things with full marks | 1,321 of 1,322 | 1,347 of 1,347 | **1,365 of 1,366** |
| The new probes | 1,031 of 1,031 | 1,057 of 1,057 | 1,075 of 1,076 |
| A grown figure called young first | 9 of 117 | 1 of 112 | 2 of 114 |
| Odd spots a picture | 0.48 (another reader model) | 1.65 | 1.02 |

**How to read these tables.** The odd spots fell from 1.65 to 1.02 a picture, but they also fell on pictures that are the same to the pixel. So part of the fall is the readers', and it is no proof that the drawings are better. What the test does show is that the four mends did no harm: the mended places draw no doubts. One analyst counted the old complaints from the readers' own files, with v0.88's brief (`vision/flaws_v089.md`).

## The drawing tests

One drawing was tested alone, three times: the branch under a ball, a kite, a fish or a bird in a tree. Each time 16 fresh readers read the same 17 pictures: eight read them with the old tree and eight with the new, 34 readings of each. The rule: at least six fewer remarks on the branch, and nothing else worse.

| The new tree | Remarks on the branch, old and new | What else rose | Rule |
|---|---|---|---|
| With a shaded part inside the crown | 22 and 9 of 34 | the shaded part named as an opening or a hole: 14 | not met |
| The same, with a softer edge | 17 or 18 and 10 or 11 of 34 | the same: 13; the fish called very large: 3 | not met |
| With no shaded part | 14 and 12 or 13 of 34 | nothing | not met |

Two counters read every text apart from each other; where they differ, both numbers are given. The third try was the last. The four drawings that did change had no such test: Sam saw each one before and after, and the final test is their check for harm.

__DESIGN_TESTS__

## Placement revision 82

Every record stores the placement revision it was made with. v0.89 pictures use revision 82: the flat dustpan takes more paving than the old one. The header comment of `scenegen/scene.py` says what each rule does and what it costs.

The cast is builder 0.71.0. Ten people were built again; the animals are v0.88's files. Each new drawing has a switch that brings the old one back: `TPDB_FORK89=O` (the fork), `TPDB_SKIRT89=O` (the dress) and `TPDB_SLEEVE89=O` (the sleeve) when a person is built, and `PANFLAT` in `scene.sw89` (the dustpan) when a picture is.

A v0.88 record rebuilds with the v0.88 package, and a v0.89 record with v0.89's.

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
| `assets/hand_model/` | The cast's hand: the model with its bones (`hand.blend`, `hand_model.py`), the grip that closes on a thing (`grasp.py`), the table of what each hand does (`hand_jobs.py`), and the script that puts it on a character (`fit_cast.py`). Its `README.md` says how to pose it |
| `assets/cast/gapcheck.py` | Finds body parts that come apart in any pose |
| `assets/cast/render_set.py` | Renders a list of variants |
| `assets/cast/out089/` | The 18 `.blend` families, their render configs and `cast_catalog.json` (builder 0.71.0): the ten people built again with v0.89's three mends, and the eight animal families, v0.88's files |
| `assets/cast/lib089/` | Every variant the generated scenes and probes use (442): 380 of people and 62 of animals. 395 are v0.88's files, 37 are new to the library and 10 are drawn again |
| `assets/cast/gallery089/` | v0.88's gallery renders, with two of people drawn again (the giant fork and the seated reader): every action the templates use, every animal pose, lineups, expressions (__GALLERY_N__, all pass the validator) |
| `scenegen/` | The generator (0.89.0, placement revision 82; its switches are `scene.sw89` and `SW89_DEFAULT`: `PANFLAT`, on, and `BOWER`, the tree that was not taken, off; v0.87's switch is `scene.sw87` and `SW87_DEFAULT`; v0.75's switch is `scene.sw75` and `SW75_DEFAULT`, v0.70's switches are `scene.sw70` and `SW70_DEFAULT`, v0.69's `scene.sw69` and `SW69_DEFAULT`, v0.68's `scene.sw68` and `SW68_DEFAULT`, v0.67's `scene.sw67` and `SW67_DEFAULT`, v0.66's `scene.sw66` and `SW66_DEFAULT`, v0.65's `scene.sw65` and `SW65_DEFAULT`, v0.64's `scene.sw64` and `SW64_DEFAULT`, v0.63's `scene.sw63` and `SW63_DEFAULT`, v0.62's `scene.sw62` and `SW62_DEFAULT`, v0.61's `scene.sw61` and `SW61_DEFAULT`, v0.60's `scene.sw60` and `SW60_DEFAULT`, v0.59's `scene.sw59` and `SW59_DEFAULT`, v0.58's `scene.sw58` and `SW58_DEFAULT`, v0.57's `scene.sw57` and `SW57_DEFAULT`, v0.56's `scene.sw56` and `SW56_DEFAULT`); `draw.py` holds the square wheel's three bench drawings (`SQUARE_STYLE20`), the barrow's two bench legs (`LEG23`), the riders' bench offsets (`RIDE24`), the bench values of `BARROW_SHADOW25`, `BIRD25` and `PAW25`, the swept heap's two drawings (`SWEEP26`) the bicycle's two wheels (`WHEEL27`), the fallen ice cream's three drawings (`SPLAT28`), the seesaw's inset (`SEESAW_IN28`) and its handle raised with a rider (`up`), the swing's three bench drawings (`SWING35`), the long box (`long_box`), the hose through its points (`hose_through`) and its end over a figure (`hose_tail`), the laundry basket's bundles drawn as cloth (`laundry_basket`, `cloth`) and a water drop (`drop`); `library.py` the shadow's two (`SHADOW28`), the sleeper's wider one (`SHADOW29`) and a figure turned about a point (`Placed.rot`, the child on a swung seat); `difficulty.py` (the item model, `zipf`, `aoa`); `norms/aoa_kuperman2012.tsv` (the AoA excerpt); `cairo_compat.py` (cairosvg on the pycairo wheel's cairo where the system has none); `reach.py` lists the poses the templates can ask for |
| `scenes/` | The v0.89 set: SVG, colour PNG, grayscale PNG, thumbnail and JSON record per picture |
| `probes/` | Probe pictures that put every template in front of the readers at least five times (three until v0.71); screened, not part of the set. v0.89's 106 are new, on new seeds, under names that no earlier set picture or probe had |
| `site/` | The showcase page |
| `vision/` | The isolation bench (`isolation_bench.py`, `isolation_v012.md` to `isolation_v075.md` and `isolation_v089.md`, and their rounds; none in v0.21, v0.37, v0.71 to v0.74 or v0.76 to v0.88), flaw lists (`flaws_v04.md` to `flaws_v089.md`), the test-retest (`retest_v09.md`, `v09_retest/`), the design tests (`fork_tests_v08.md`, `design_tests_v09.md` to `design_tests_v061.md`), screen tools and prompts (`screen_prompts.md`, `remark_topics.py`) and `screen_summary.json`. Its subfolders are not in this package or in git: they are zips on the GitHub releases named `records-v0.XX`, which `vision/RECORDS.md` lists (v0.89's goes up as `records-v0.89`). They hold the keys, descriptions and scores and each screen's `gate.json` of all eighty-six screens (v0.4 to v0.89), v0.60's set read again (`v060r/`), the review of v0.55's pictures that v0.56's list comes from (`review_v055/`), the benches' rounds and the design tests' pictures |
| `combos.json`, `calibration.json` | Combination counts; measured inference difficulty per template (also the planner's priors) |
| `garden/` | The v0.3 Garden prototype, kept for comparison |
| `RUNBOOK.md`, `tools/` | How each release is made, step by step, and the scripts that set up, build, search, verify, prune and screen a release; from v0.47 `tools/cycle/forced_cell.py` builds a cell from forced template sets and `tools/cycle/yield_set.py` counts how often a forced set places, with a rule's switch at each of its values; new in v0.48, the helper scripts that earlier releases kept in a scratch folder: `probe_angle.py`, `more_probes.py`, `iso_t4_wide.py`, `merge_iso.py`, `gate_yaw.py`, `strict_count.py` and `who_called.py`; and from v0.50 `tools/cycle/age_scenes.py`, which builds pictures of the last screen again with trial casts and counts what their figures are called; and from v0.51 `tools/cycle/extra_probes.py`, which forces probes for a carrier that the counts by template do not see; and from v0.52 `tools/cycle/fig_pairs.py`, which makes the sheets and prompts of a blind bench of two drawings of the same figures, and `tools/cycle/who_build.py`, which builds the last screen's pictures again with a trial cast; and from v0.53 `tools/cycle/bench_build.py`, `bench_prepare.py` and `bench_tally.py`, a bench in whole scenes that asks two questions of one set of readers, `tools/cycle/calib_cmp.py`, which counts what moved between two calibrations, and `tools/cycle/crops.py`, which cuts named elements out of built pictures onto a sheet; and from v0.54 `tools/cycle/pixcmp.py`, which says which pictures of a folder are another folder's to the pixel, `tools/cycle/who_pose.py`, which counts what a screen's readers called a figure by its pose, and `tools/cycle/retest.py` (v0.53's), which compares the scores of the pictures that came back with the last screen's; and from v0.55 `tools/cycle/sit_screen.py`, which prints what two screens' readers doubted about the seated figures of the same pictures ; and from v0.56 `tools/cycle/bench_round2.py` and `bench_tally2.py`, a bench's second round and its readers' lines (`tools/cycle/fig_pairs.py` and `fig_pairs_tally.py` are v0.56's own); and from v0.57 `tools/cycle/carry_over.py`, which builds every record of the last release again under the new revision from its own regeneration data for a like-for-like release, `tools/cycle/t4_cell_iso.py`, which searches for a tier-4 cell together with its isomorph, and `tools/cycle/retest.py`, which compares two screens item for item by group of pictures (the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` are v0.57's own: the last screen's reading as an arm, and from v0.58 a reader with a row's pictures in one arm only in both rounds); and from v0.64 `tools/cycle/fix_summary.py` is run after a carry-over too, as `carry_over.py` copies the last release's `showcase_summary.json` |
| `requirements.txt`, `.gitignore`, `.gitattributes` | The Python packages (Pillow pinned, as it changes every embedded asset) and the repository's settings |

## How to run

```bash
python -m venv .venv && source tools/env.sh      # from Git Bash on Windows too
pip install -r requirements.txt                  # the cast needs Blender 5.2.3 LTS: installed, or pip install bpy==5.2.3 on Python 3.13

python assets/cast/build_cast.py assets/cast/out089                 # build the cast (under a minute)
cd assets/cast && python gapcheck.py out089 person.kai && cd ../..  # check one character's poses for parts that come apart
python -m scenegen.generate --tier 3 --setting playground --seed 7 --out scenes
python -m scenegen.generate --from-record __REBUILD_EXAMPLE__ --out tpdb_work/check   # exact rebuild
python -m scenegen.reach --out reach.json                          # the poses the templates can ask for

python -m scenegen.batch showcase --out scenes
python -m scenegen.calibrate --out calibration.json
python -m scenegen.difficulty --check-aoa <the original Kuperman et al. file>   # compare the bundled AoA rows
python -m scenegen.combos --out combos.json
TPDB_TRIP48=O python vision/isolation_bench.py tpdb_work/bench tpwN_1 tpwN_2   # one template alone, cropped (here with revision 44's trip)
python vision/prepare_screen.py scenes,probes vision/v089   # then describe and score: vision/screen_prompts.md
bash tools/cycle/summarize.sh                               # add the screen to vision/screen_summary.json
python vision/gate.py vision/v089 scenes,probes
python -m scenegen.site --scenes scenes --gallery assets/cast/gallery089 --old-gallery <v0.88 renders of the same variants> \
    --combos combos.json --screen vision/screen_summary.json --out site
python3 package_release.py 0.89 --single   # the release as one zip, tpdb_v0.89.zip
python3 package_release.py 0.89 --records  # this release's test records, tpdb_records_v0.89.zip (vision/RECORDS.md)
```

The release is one zip, `tpdb_v0.89.zip`, about __ZIP_MB__ MB. Google Drive does not virus-scan a file over 100 MB, so it asks to confirm the download ("can't scan this file for viruses"); the file downloads as normal after that. `package_release.py` checks, file by file, that the zip holds every file of the release. Without `--single` it writes the same release as zip parts under 50 MB each, with the README and the set's pictures beside them, for browsing in Drive.

Exact rebuilds hold within a release: a v0.63 record rebuilds with the v0.63 package. They also depend on Pillow, pinned in `requirements.txt`: Pillow 13 resamples RGBA differently from 12, and every embedded asset changes. A different cairo moves a few pixels by one level and leaves the SVG identical. Renders from an installed Blender differ from the Linux module's only in sub-pixel anti-aliasing on the outlines, with identical anchors and geometry, so the library mixes the two.

## Known limits

- The weights are still the spec's starting values: every predicted completeness is a placeholder
  until the pilot fit.
- The blind screen used AI readers. It is a filter for illegible drawing; the pilot with people
  remains the test of difficulty.
- __LIMITS__
- The cast is a stand-in. Final character art would replace the models; rigs, poses, faces,
  anchors and manifests carry over.
