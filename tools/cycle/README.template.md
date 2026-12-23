# TPDB v0.88: one hand for everyone

TPDB makes cartoon pictures for picture-description tests. Each picture holds people, animals and events that a person should notice. Some hold something impossible. Code builds every picture. AI readers then describe it without seeing the answer key.

Until now the people had mittens: a rounded hand with a line or two on it, drawn again for each view. Sam asked for one model of a hand that serves every pose. v0.88 has it, on all ten people.

**What is new**

- **The hands.** One hand, modelled once in 3D with four fingers and a thumb, and posed by its bones. It closes round a rake, a cone or a leash, holds a book by its edge, points, waves and rests. One table says what each hand does in each pose (`assets/hand_model/hand_jobs.py`); no hand is shaped for one picture or one view (cast builder 0.70.0). `assets/hand_model/README.md` says how to pose it by hand.
- **Only the hands, the arms and two things they hold changed** (a spade and a book, held elsewhere now). The animals are v0.87's files, byte for byte, and the people's bodies, faces and clothes are v0.87's.
- **The set carried over.** 17 of its 21 pictures keep their plan, their people and their places. Two keep their plan with things in new places. Two no longer fitted once a hand's outline had changed, and became other pictures with the same events.
- **Full marks on everything.** All 1,347 things to find have full marks, and all 64 event types pass, every one at 1.00. No reader called a hand misshapen.
- **Three hands that were wrong, mended and read again.** The low child on the seesaw had its hands on its knees and not on the bar; the far hand showed as a sliver at the hip of whoever waters the plants; and a hand that held balloon strings was open. Two of the three came in with the new hands; the one at the hip was in v0.87 too, a little shorter. 20 pictures went to fresh readers after the mend, with full marks again.
- **A new reader model.** The AI readers are Claude Opus 5.6; v0.87's were Opus 5.5. They think less and remark more: 1.65 odd spots a picture, against 0.48. So v0.87's own set pictures were read again by the new model, and most of that rise is there too. So it is mostly the reader's.
- **One old drawing has earned a test.** The branch under a thing in a tree was called odd in 10 of 19 pictures. A second is one reader short: two of the sixteen readers say that a bush seems to float or looks like a cut-out, for it has no shadow. Both are drawn as before, and both are on the list for v0.89 (`vision/flaws_v088.md`).
- **New probes (test pictures).** v0.87's 100 were set aside and 103 new ones were built, on new seeds, under names that no earlier set picture or probe had.
- **The test records are a release of their own,** as from v0.83: `tpdb_records_v0.88.zip`, for the GitHub release `records-v0.88`; `vision/RECORDS.md` lists them all.

**What the readers cannot say** is whether the hands look good. They describe what a picture shows, and no reader of v0.86, the last test before Sam named the hands, had called the mittens a fault either. That is for the eye.

**Kept by Sam's decision:** the frightened face of the girl on the seesaw.

__INTRO_RESULT__

Everything is built by code and can be built again. The cast is modeled and posed in Blender (Blender 5.2.3 LTS), and the generator in `scenegen/` puts the scenes together in SVG. From v0.24 the whole cycle also runs on Windows with an installed Blender (`RUNBOOK.md`, Setup).

Source and release history: https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator- (each release is one commit; `RUNBOOK.md` there says how a release is made).

## What the readers made of the new pictures

The test read 124 pictures: the set's 21 and 103 new probes. The readers were another model than v0.87's, so counts of remarks do not compare with v0.87's directly. The middle column is the bridge: v0.87's own set pictures, read again by today's model. It covers the 19 pictures that both sets hold.

| The 19 set pictures in both releases | v0.87's pictures, v0.87's readers | v0.87's pictures, today's readers | v0.88's pictures, today's readers |
|---|---|---|---|
| Things with full marks | 240 of 241 | 241 of 241 | 240 of 240 |
| Odd spots a picture | 0.63 | 1.79 | 1.95 |
| Judgement calls per 100 items | 9.1 | 10.4 | 12.9 |
| The branch under a thing in a tree called odd | 1 picture | 5 pictures | 6 pictures |
| The man in red's moustache named plainly | 1 picture | 6 pictures | 7 pictures |

| All pictures | v0.86 | v0.87 | v0.88 |
|---|---|---|---|
| Event types that pass | 64 of 64, 63 at 1.00 | 64 of 64, all at 1.00 | **64 of 64**, all at 1.00 |
| Things with full marks | 1,452 of 1,453 | 1,321 of 1,322 | **1,347 of 1,347** |
| The new probes | 1,162 of 1,162 | 1,031 of 1,031 | 1,057 of 1,057 |
| A grown figure called young first | 2 of 128 | 9 of 117 | 1 of 112 |
| Odd spots a picture | 0.48 | 0.48 | 1.65 (another reader model; 1.56 by the first readings) |

**How to read these tables.** From the first column to the second the reader changes, and with it the scorer and the analyst. From the second to the third the drawings change. Chance has its share in both: a difference of three or four pictures is no evidence by itself. v0.88's readers worked as v0.82's did (0.3 seconds of thinking a picture, against 3.6 in v0.87), and many counts stand where v0.82's stood. The counts come from the readers' own files, read by one analyst for the test and one for the control with the same brief (`vision/flaws_v088.md`).

## The drawing tests

There was none in this release. The hands went in because Sam asked for them. Each person was looked at in the finished pictures, enlarged, and the final test is their check for harm. It is no measure of a gain. The last drawing test is v0.75's (`vision/isolation_v075.md`).

__DESIGN_TESTS__

## Placement revision 81

Every record stores the placement revision it was made with. v0.88 pictures use revision 81, as v0.87's do: the rules did not change. The header comment of `scenegen/scene.py` says what each rule does and what it costs.

The cast is builder 0.70.0. The hands were put on v0.87's ten people (`build_cast.py --hands <finished cast> <new folder>`), so nothing else about them changed but where the spade and the book are held; `TPDB_HAND88=O` builds a person with the old hands. Two poses are new, each another pose with a hand's job changed: `walk_barrow` (from the dog walker's) and `seesaw_ride` (from the sitter's). The renderer thins the drawn line from the wrist to the fingertips.

A hand a few pixels longer or shorter moves a figure's outline, and the planner measures outlines. So a redrawn figure can move a full picture to another seed, and it can change which things of the setting a picture asks: `tools/cycle/items_same.py` prints every such picture, and in v0.88 there are three.

A v0.87 record rebuilds with the v0.87 package, and a v0.88 record with v0.88's.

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
| `assets/cast/out088/` | The 18 `.blend` families, their render configs and `cast_catalog.json`: v0.87's, with the hand of `assets/hand_model/` on the ten people (builder 0.70.0); the eight animal families are v0.87's files |
| `assets/cast/lib088/` | Every variant the generated scenes and probes use (458): 396 of people, drawn again or new, and 62 of animals |
| `assets/cast/gallery088/` | v0.87's gallery renders, with the 133 of people drawn again: every action the templates use, every animal pose, lineups, expressions (__GALLERY_N__, all pass the validator) |
| `scenegen/` | The generator (0.88.0, placement revision 81, with no switch of its own; v0.87's switch is `scene.sw87` and `SW87_DEFAULT`; v0.75's switch is `scene.sw75` and `SW75_DEFAULT`, v0.70's switches are `scene.sw70` and `SW70_DEFAULT`, v0.69's `scene.sw69` and `SW69_DEFAULT`, v0.68's `scene.sw68` and `SW68_DEFAULT`, v0.67's `scene.sw67` and `SW67_DEFAULT`, v0.66's `scene.sw66` and `SW66_DEFAULT`, v0.65's `scene.sw65` and `SW65_DEFAULT`, v0.64's `scene.sw64` and `SW64_DEFAULT`, v0.63's `scene.sw63` and `SW63_DEFAULT`, v0.62's `scene.sw62` and `SW62_DEFAULT`, v0.61's `scene.sw61` and `SW61_DEFAULT`, v0.60's `scene.sw60` and `SW60_DEFAULT`, v0.59's `scene.sw59` and `SW59_DEFAULT`, v0.58's `scene.sw58` and `SW58_DEFAULT`, v0.57's `scene.sw57` and `SW57_DEFAULT`, v0.56's `scene.sw56` and `SW56_DEFAULT`); `draw.py` holds the square wheel's three bench drawings (`SQUARE_STYLE20`), the barrow's two bench legs (`LEG23`), the riders' bench offsets (`RIDE24`), the bench values of `BARROW_SHADOW25`, `BIRD25` and `PAW25`, the swept heap's two drawings (`SWEEP26`) the bicycle's two wheels (`WHEEL27`), the fallen ice cream's three drawings (`SPLAT28`), the seesaw's inset (`SEESAW_IN28`) and its handle raised with a rider (`up`), the swing's three bench drawings (`SWING35`), the long box (`long_box`), the hose through its points (`hose_through`) and its end over a figure (`hose_tail`), the laundry basket's bundles drawn as cloth (`laundry_basket`, `cloth`) and a water drop (`drop`); `library.py` the shadow's two (`SHADOW28`), the sleeper's wider one (`SHADOW29`) and a figure turned about a point (`Placed.rot`, the child on a swung seat); `difficulty.py` (the item model, `zipf`, `aoa`); `norms/aoa_kuperman2012.tsv` (the AoA excerpt); `cairo_compat.py` (cairosvg on the pycairo wheel's cairo where the system has none); `reach.py` lists the poses the templates can ask for |
| `scenes/` | The v0.88 set: SVG, colour PNG, grayscale PNG, thumbnail and JSON record per picture |
| `probes/` | Probe pictures that put every template in front of the readers at least five times (three until v0.71); screened, not part of the set. v0.88's 103 are new, on new seeds, under names that no earlier set picture or probe had |
| `site/` | The showcase page |
| `vision/` | The isolation bench (`isolation_bench.py`, `isolation_v012.md` to `isolation_v075.md` and their rounds; none in v0.21, v0.37, v0.71 to v0.74 or v0.76 to v0.88), flaw lists (`flaws_v04.md` to `flaws_v088.md`), the test-retest (`retest_v09.md`, `v09_retest/`), the design tests (`fork_tests_v08.md`, `design_tests_v09.md` to `design_tests_v061.md`), screen tools and prompts (`screen_prompts.md`, `remark_topics.py`) and `screen_summary.json`. Its subfolders are not in this package or in git: they are zips on the GitHub releases named `records-v0.XX`, which `vision/RECORDS.md` lists (v0.88's goes up as `records-v0.88`). They hold the keys, descriptions and scores and each screen's `gate.json` of all eighty-five screens (v0.4 to v0.88), v0.60's set read again (`v060r/`), the review of v0.55's pictures that v0.56's list comes from (`review_v055/`), the benches' rounds and the design tests' pictures |
| `combos.json`, `calibration.json` | Combination counts; measured inference difficulty per template (also the planner's priors) |
| `garden/` | The v0.3 Garden prototype, kept for comparison |
| `RUNBOOK.md`, `tools/` | How each release is made, step by step, and the scripts that set up, build, search, verify, prune and screen a release; from v0.47 `tools/cycle/forced_cell.py` builds a cell from forced template sets and `tools/cycle/yield_set.py` counts how often a forced set places, with a rule's switch at each of its values; new in v0.48, the helper scripts that earlier releases kept in a scratch folder: `probe_angle.py`, `more_probes.py`, `iso_t4_wide.py`, `merge_iso.py`, `gate_yaw.py`, `strict_count.py` and `who_called.py`; and from v0.50 `tools/cycle/age_scenes.py`, which builds pictures of the last screen again with trial casts and counts what their figures are called; and from v0.51 `tools/cycle/extra_probes.py`, which forces probes for a carrier that the counts by template do not see; and from v0.52 `tools/cycle/fig_pairs.py`, which makes the sheets and prompts of a blind bench of two drawings of the same figures, and `tools/cycle/who_build.py`, which builds the last screen's pictures again with a trial cast; and from v0.53 `tools/cycle/bench_build.py`, `bench_prepare.py` and `bench_tally.py`, a bench in whole scenes that asks two questions of one set of readers, `tools/cycle/calib_cmp.py`, which counts what moved between two calibrations, and `tools/cycle/crops.py`, which cuts named elements out of built pictures onto a sheet; and from v0.54 `tools/cycle/pixcmp.py`, which says which pictures of a folder are another folder's to the pixel, `tools/cycle/who_pose.py`, which counts what a screen's readers called a figure by its pose, and `tools/cycle/retest.py` (v0.53's), which compares the scores of the pictures that came back with the last screen's; and from v0.55 `tools/cycle/sit_screen.py`, which prints what two screens' readers doubted about the seated figures of the same pictures ; and from v0.56 `tools/cycle/bench_round2.py` and `bench_tally2.py`, a bench's second round and its readers' lines (`tools/cycle/fig_pairs.py` and `fig_pairs_tally.py` are v0.56's own); and from v0.57 `tools/cycle/carry_over.py`, which builds every record of the last release again under the new revision from its own regeneration data for a like-for-like release, `tools/cycle/t4_cell_iso.py`, which searches for a tier-4 cell together with its isomorph, and `tools/cycle/retest.py`, which compares two screens item for item by group of pictures (the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` are v0.57's own: the last screen's reading as an arm, and from v0.58 a reader with a row's pictures in one arm only in both rounds); and from v0.64 `tools/cycle/fix_summary.py` is run after a carry-over too, as `carry_over.py` copies the last release's `showcase_summary.json` |
| `requirements.txt`, `.gitignore`, `.gitattributes` | The Python packages (Pillow pinned, as it changes every embedded asset) and the repository's settings |

## How to run

```bash
python -m venv .venv && source tools/env.sh      # from Git Bash on Windows too
pip install -r requirements.txt                  # the cast needs Blender 5.2.3 LTS: installed, or pip install bpy==5.2.3 on Python 3.13

python assets/cast/build_cast.py assets/cast/out088                 # build the cast (under a minute)
cd assets/cast && python gapcheck.py out088 person.kai && cd ../..  # check one character's poses for parts that come apart
python -m scenegen.generate --tier 3 --setting playground --seed 7 --out scenes
python -m scenegen.generate --from-record __REBUILD_EXAMPLE__ --out tpdb_work/check   # exact rebuild
python -m scenegen.reach --out reach.json                          # the poses the templates can ask for

python -m scenegen.batch showcase --out scenes
python -m scenegen.calibrate --out calibration.json
python -m scenegen.difficulty --check-aoa <the original Kuperman et al. file>   # compare the bundled AoA rows
python -m scenegen.combos --out combos.json
TPDB_TRIP48=O python vision/isolation_bench.py tpdb_work/bench tpwN_1 tpwN_2   # one template alone, cropped (here with revision 44's trip)
python vision/prepare_screen.py scenes,probes vision/v088   # then describe and score: vision/screen_prompts.md
bash tools/cycle/summarize.sh                               # add the screen to vision/screen_summary.json
python vision/gate.py vision/v088 scenes,probes
python -m scenegen.site --scenes scenes --gallery assets/cast/gallery088 --old-gallery <v0.87 renders of the same variants> \
    --combos combos.json --screen vision/screen_summary.json --out site
python3 package_release.py 0.88 --single   # the release as one zip, tpdb_v0.88.zip
python3 package_release.py 0.88 --records  # this release's test records, tpdb_records_v0.88.zip (vision/RECORDS.md)
```

The release is one zip, `tpdb_v0.88.zip`, about __ZIP_MB__ MB. Google Drive does not virus-scan a file over 100 MB, so it asks to confirm the download ("can't scan this file for viruses"); the file downloads as normal after that. `package_release.py` checks, file by file, that the zip holds every file of the release. Without `--single` it writes the same release as zip parts under 50 MB each, with the README and the set's pictures beside them, for browsing in Drive.

Exact rebuilds hold within a release: a v0.63 record rebuilds with the v0.63 package. They also depend on Pillow, pinned in `requirements.txt`: Pillow 13 resamples RGBA differently from 12, and every embedded asset changes. A different cairo moves a few pixels by one level and leaves the SVG identical. Renders from an installed Blender differ from the Linux module's only in sub-pixel anti-aliasing on the outlines, with identical anchors and geometry, so the library mixes the two.

## Known limits

- The weights are still the spec's starting values: every predicted completeness is a placeholder
  until the pilot fit.
- The blind screen used AI readers. It is a filter for illegible drawing; the pilot with people
  remains the test of difficulty.
- __LIMITS__
- The cast is a stand-in. Final character art would replace the models; rigs, poses, faces,
  anchors and manifests carry over.
