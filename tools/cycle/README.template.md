# TPDB v0.69: the same pictures, read again by fresh readers

TPDB makes cartoon pictures for picture-description tests. Each picture holds people, animals and events that a person should notice. Some hold something impossible. Code builds every picture. AI readers then describe it without seeing the answer key.

Sam asked for v0.69, working from the list in `vision/flaws_v068.md`.

**What is new**

- **Nothing in the pictures.** Two new placings were tested blind and neither was kept. The set and the 110 probes (test pictures) are v0.68's, built again under placement revision 63, and all 131 are the same to the pixel.
- **So the final test is a repeat.** Each reader had the very pictures of v0.68's reader with the same number. Only the readers, the scorers and the day are new. The test shows how far two tests of the same pictures differ.

**Tested and not taken.** Each new placing has a switch, and both switches are off:

- **The runner's last try set off the bench's line.** In v0.68's test one reader offered that the runner in picture 112 could look as if he leaps over the bench behind which he runs. The runner's rule leaves that one picture as v0.66 placed it. Fresh readers of v0.68's placing, in 112 and five new pictures, offered a bench idea in 4 readings of 18 (in 112 alone, 2 of 3). A last try that takes the first spot off the bench's line lowered that to 3 (a leap or a run into the bench named: 2, then 0), and put a rock just behind the runner in 6. Planning the picture anew lowered it by none, and set the runner against the pond's edge.
- **A figure at the pond's end set clear of the pond.** In v0.68's test 7 of 37 park pictures had a figure said to stand at the pond's rim. Most are fishers and bread throwers, whose event is at the pond; the doubt was real in two, where an ice-cream eater stands at the pond's end, and the new place moves only those two. Fresh readers of the old place, in those two and four new pictures, said so once in 18 readings, so the test could not show a repair. The new place drew it five times, and set the figure very close to the lamp post in nine readings.

Looked at and left (`vision/flaws_v069.md` says why): the barrow said to be pulled, the man in red's mark under the nose, the hose's bulge and the can beside the pan's waterer. Left, as the list proposed: the wind that moves only the hat, the duck's inference, an action and its reverse, and the drawings that earlier releases tested.

**Kept by Sam's decision:** the frightened face of the girl on the seesaw.

__INTRO_RESULT__

Everything is built by code and can be built again. The cast is modeled and posed in Blender (Blender 5.2.3 LTS), and the generator in `scenegen/` puts the scenes together in SVG. From v0.24 the whole cycle also runs on Windows with an installed Blender (`RUNBOOK.md`, Setup).

Source and release history: https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator- (each release is one commit; `RUNBOOK.md` there says how a release is made).

## What the readers made of the same pictures

"Drawing test" is the blind test of single drawings. "Final test" is the blind test of all 131 pictures. The final test's counts come from the readers' own files, read by one analyst per test with the same brief (`vision/flaws_v069.md`), but for the last three rows, which are scores. The drawing test's counts are its own analysts' (`vision/isolation_v069.md`).

| What v0.68's test found | v0.69's test, on the same pixels |
|---|---|
| The runner close behind a bench, read as leaping over it, in 1 of 7 pictures (112) | **Again in 112**, 1 of 7: "Reading 2: he is jumping over the bench". Two new last tries were tested and not taken |
| A figure at the pond's rim in 7 of 37 park pictures, most of them fishers and bread throwers at the pond | 4 of 37, none of them a picture the new place moves. A new place was tested and not taken |
| The man at the square-wheeled barrow said to pull it (58) | **Pushed** in 5 of 5 pictures. No drawing changed. The reader of 58 first wrote that he could be walking while looking back, and took it out |
| The man in red's mark under the nose doubted in 7 files | 6. In the wave picture he is called a woman again, with a mark "that could be read as a mouth or as a small moustache" |
| The seesaw's girl called stuck plainly in 1 of 5 pictures, with a hedge in 4 | Plainly in 4, with a hedge in 1 |
| The branch under a thing in a tree called odd in 1 of 18 pictures | 5 of 18 |
| A swing that hangs straight though it moves, in 1 of 6 | 4 of 6 |
| Event types that pass: 64 of 64, 63 at 1.00 | **64 of 64**, 63 at 1.00. The ducks and the bread read 0.967 again, from a half mark in another picture |
| 1,351 of 1,352 things with full marks | **1,344.** Seven of the others are the white clouds, which one reader left out of seven of its eight pictures |
| The set: 0.998 over 291 items | **0.995 over 291 items.** The duck's half mark and one cloud |

**How to read this table.** Nothing was drawn again, so every change in it is the readers' or, in the last three rows, the scorers'. Of 76 rows of old complaints, 42 have the same count in both tests and 34 differ, five by three pictures or more (the seesaw's girl among them). Two analysts who counted v0.68's descriptions with the same rows differ in four rows, by one picture each, so the counting adds little. A change of three or four pictures in one final test is no evidence by itself. That is why each new drawing or placing is first tested on its own, with three readings a picture in each arm.

## The drawing tests

Each reader was a fresh agent. The record is `vision/isolation_v069.md`.

- **One round:** 90 readings by 18 readers. Two rows of six pictures: the runner row (v0.68's picture 112 and five new ones) and the pond row (v0.68's 92 and 101 and four new ones). A new picture was built as v0.68 places it and kept only if it shows the row's fault, by a test the generator itself can run. Which pictures to take was written down before any reader saw one.
- **Each reader saw five pictures:** three of the runner row, all in one arm, and two of the pond row, both in one arm. The arms of the two rows were crossed, three readers to each pair, so each row has 18 readings an arm, three a picture.
- **The old placing was read again** beside the new ones, by the same kind of readers (Claude Opus 5.5).
- **The rule was written down before any answer was read,** the same as v0.68's: a new placing is kept if its remark falls by three readings or more, in more than one picture, and its harm rises by less. If the old placing draws the remark in fewer than three readings, the test cannot show a repair. The runner's remark fell by one and by none, and harm rose in both arms. The pond's could not be shown, and its remark rose.
- **Analysts who never saw a picture** counted the answers. They were not told which arm was the new one.
- **The check of what a reader sees at its start was not run before this test,** as it was before v0.68's. It was looked at afterwards (nothing named a drawing) and run later that day, before the set was carried over; it was not run again just before the final test's readers started.
- **What the tests cannot show.** Each row has 18 readings an arm, three a picture, and remarks run by reader. A gap of one or two cannot be told from chance. Most remarks sit in the unsure section, so the counts depend on how much a reader writes there.

__DESIGN_TESTS__

## Placement revision 63

Every record stores the placement revision it was made with. v0.69 pictures use revision 63. The header comment of `scenegen/scene.py` says what each rule does and what it costs.

Revision 63 places as revision 62 does. Neither placing tested was taken, and their switches are in the source and off (`RUNLAST` and `PONDEND` in `scene.sw69`).

The cast is v0.68's (builder 0.68.0). The library and the gallery are v0.68's files, checked one by one: 427 variants and 194 renders.

A v0.68 record rebuilds with the v0.68 package, and a v0.69 record with v0.69's.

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
| `assets/cast/out069/` | The 18 `.blend` families, their render configs and `cast_catalog.json`: v0.68's cast, the same files (builder 0.68.0) |
| `assets/cast/lib069/` | Every variant the generated scenes and probes use: v0.68's renders, the same files (427) |
| `assets/cast/gallery069/` | v0.68's gallery renders, the same files: every action the templates use, every animal pose, lineups, expressions (__GALLERY_N__, all pass the validator) |
| `scenegen/` | The generator (0.69.0, placement revision 63; v0.69's switches are `scene.sw69` and `SW69_DEFAULT`, v0.68's `scene.sw68` and `SW68_DEFAULT`, v0.67's `scene.sw67` and `SW67_DEFAULT`, v0.66's `scene.sw66` and `SW66_DEFAULT`, v0.65's `scene.sw65` and `SW65_DEFAULT`, v0.64's `scene.sw64` and `SW64_DEFAULT`, v0.63's `scene.sw63` and `SW63_DEFAULT`, v0.62's `scene.sw62` and `SW62_DEFAULT`, v0.61's `scene.sw61` and `SW61_DEFAULT`, v0.60's `scene.sw60` and `SW60_DEFAULT`, v0.59's `scene.sw59` and `SW59_DEFAULT`, v0.58's `scene.sw58` and `SW58_DEFAULT`, v0.57's `scene.sw57` and `SW57_DEFAULT`, v0.56's `scene.sw56` and `SW56_DEFAULT`); `draw.py` holds the square wheel's three bench drawings (`SQUARE_STYLE20`), the barrow's two bench legs (`LEG23`), the riders' bench offsets (`RIDE24`), the bench values of `BARROW_SHADOW25`, `BIRD25` and `PAW25`, the swept heap's two drawings (`SWEEP26`) the bicycle's two wheels (`WHEEL27`), the fallen ice cream's three drawings (`SPLAT28`), the seesaw's inset (`SEESAW_IN28`) and its handle raised with a rider (`up`), the swing's three bench drawings (`SWING35`), the long box (`long_box`), the hose through its points (`hose_through`) and its end over a figure (`hose_tail`), the laundry basket's bundles drawn as cloth (`laundry_basket`, `cloth`) and a water drop (`drop`); `library.py` the shadow's two (`SHADOW28`), the sleeper's wider one (`SHADOW29`) and a figure turned about a point (`Placed.rot`, the child on a swung seat); `difficulty.py` (the item model, `zipf`, `aoa`); `norms/aoa_kuperman2012.tsv` (the AoA excerpt); `cairo_compat.py` (cairosvg on the pycairo wheel's cairo where the system has none); `reach.py` lists the poses the templates can ask for |
| `scenes/` | The v0.69 set: SVG, colour PNG, grayscale PNG, thumbnail and JSON record per picture |
| `probes/` | Probe pictures that put every template in front of the readers at least three times; screened, not part of the set |
| `site/` | The showcase page |
| `vision/` | The isolation bench (`isolation_bench.py`, `isolation_v012.md` to `isolation_v069.md` and their rounds; none in v0.21 or v0.37), flaw lists (`flaws_v04.md` to `flaws_v069.md`), the test-retest (`retest_v09.md`, `v09_retest/`), the design tests (`fork_tests_v08.md`, `design_tests_v09.md` to `design_tests_v061.md`), screen tools and prompts (`screen_prompts.md`, `remark_topics.py`), the keys, descriptions and scores of all sixty-six screens (v0.4 to v0.69) and of v0.60's set read again (`v060r/`), the review of v0.55's pictures that v0.56's list comes from (`review_v055/`), `screen_summary.json`, `gate.json` |
| `combos.json`, `calibration.json` | Combination counts; measured inference difficulty per template (also the planner's priors) |
| `garden/` | The v0.3 Garden prototype, kept for comparison |
| `RUNBOOK.md`, `tools/` | How each release is made, step by step, and the scripts that set up, build, search, verify, prune and screen a release; from v0.47 `tools/cycle/forced_cell.py` builds a cell from forced template sets and `tools/cycle/yield_set.py` counts how often a forced set places, with a rule's switch at each of its values; new in v0.48, the helper scripts that earlier releases kept in a scratch folder: `probe_angle.py`, `more_probes.py`, `iso_t4_wide.py`, `merge_iso.py`, `gate_yaw.py`, `strict_count.py` and `who_called.py`; and from v0.50 `tools/cycle/age_scenes.py`, which builds pictures of the last screen again with trial casts and counts what their figures are called; and from v0.51 `tools/cycle/extra_probes.py`, which forces probes for a carrier that the counts by template do not see; and from v0.52 `tools/cycle/fig_pairs.py`, which makes the sheets and prompts of a blind bench of two drawings of the same figures, and `tools/cycle/who_build.py`, which builds the last screen's pictures again with a trial cast; and from v0.53 `tools/cycle/bench_build.py`, `bench_prepare.py` and `bench_tally.py`, a bench in whole scenes that asks two questions of one set of readers, `tools/cycle/calib_cmp.py`, which counts what moved between two calibrations, and `tools/cycle/crops.py`, which cuts named elements out of built pictures onto a sheet; and from v0.54 `tools/cycle/pixcmp.py`, which says which pictures of a folder are another folder's to the pixel, `tools/cycle/who_pose.py`, which counts what a screen's readers called a figure by its pose, and `tools/cycle/retest.py` (v0.53's), which compares the scores of the pictures that came back with the last screen's; and from v0.55 `tools/cycle/sit_screen.py`, which prints what two screens' readers doubted about the seated figures of the same pictures ; and from v0.56 `tools/cycle/bench_round2.py` and `bench_tally2.py`, a bench's second round and its readers' lines (`tools/cycle/fig_pairs.py` and `fig_pairs_tally.py` are v0.56's own); and from v0.57 `tools/cycle/carry_over.py`, which builds every record of the last release again under the new revision from its own regeneration data for a like-for-like release, `tools/cycle/t4_cell_iso.py`, which searches for a tier-4 cell together with its isomorph, and `tools/cycle/retest.py`, which compares two screens item for item by group of pictures (the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` are v0.57's own: the last screen's reading as an arm, and from v0.58 a reader with a row's pictures in one arm only in both rounds); and from v0.64 `tools/cycle/fix_summary.py` is run after a carry-over too, as `carry_over.py` copies the last release's `showcase_summary.json` |
| `requirements.txt`, `.gitignore`, `.gitattributes` | The Python packages (Pillow pinned, as it changes every embedded asset) and the repository's settings |

## How to run

```bash
python -m venv .venv && source tools/env.sh      # from Git Bash on Windows too
pip install -r requirements.txt                  # the cast needs Blender 5.2.3 LTS: installed, or pip install bpy==5.2.3 on Python 3.13

python assets/cast/build_cast.py assets/cast/out069                 # build the cast (under a minute)
cd assets/cast && python gapcheck.py out069 person.kai && cd ../..  # check one character's poses for parts that come apart
python -m scenegen.generate --tier 3 --setting playground --seed 7 --out scenes
python -m scenegen.generate --from-record __REBUILD_EXAMPLE__ --out tpdb_work/check   # exact rebuild
python -m scenegen.reach --out reach.json                          # the poses the templates can ask for

python -m scenegen.batch showcase --out scenes
python -m scenegen.calibrate --out calibration.json
python -m scenegen.difficulty --check-aoa <the original Kuperman et al. file>   # compare the bundled AoA rows
python -m scenegen.combos --out combos.json
TPDB_TRIP48=O python vision/isolation_bench.py tpdb_work/bench tpwN_1 tpwN_2   # one template alone, cropped (here with revision 44's trip)
python vision/prepare_screen.py scenes,probes vision/v069   # then describe and score: vision/screen_prompts.md
bash tools/cycle/summarize.sh                               # add the screen to vision/screen_summary.json
python vision/gate.py vision/v069 scenes,probes
python -m scenegen.site --scenes scenes --gallery assets/cast/gallery069 --old-gallery <v0.68 renders of the same variants> \
    --combos combos.json --screen vision/screen_summary.json --out site
python3 package_release.py 0.69 --single   # the release as one zip, tpdb_v0.69.zip
```

The release is one zip, `tpdb_v0.69.zip`, about __ZIP_MB__ MB. Google Drive does not virus-scan a file over 100 MB, so it asks to confirm the download ("can't scan this file for viruses"); the file downloads as normal after that. `package_release.py` checks, file by file, that the zip holds every file of the release. Without `--single` it writes the same release as zip parts under 50 MB each, with the README and the set's pictures beside them, for browsing in Drive.

Exact rebuilds hold within a release: a v0.63 record rebuilds with the v0.63 package. They also depend on Pillow, pinned in `requirements.txt`: Pillow 13 resamples RGBA differently from 12, and every embedded asset changes. A different cairo moves a few pixels by one level and leaves the SVG identical. Renders from an installed Blender differ from the Linux module's only in sub-pixel anti-aliasing on the outlines, with identical anchors and geometry, so the library mixes the two.

## Known limits

- The weights are still the spec's starting values: every predicted completeness is a placeholder
  until the pilot fit.
- The blind screen used AI readers. It is a filter for illegible drawing; the pilot with people
  remains the test of difficulty.
- __LIMITS__
- The cast is a stand-in. Final character art would replace the models; rigs, poses, faces,
  anchors and manifests carry over.
