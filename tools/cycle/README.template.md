# TPDB v0.67: the same pictures, and a new place for the runner; no figure changed

TPDB makes cartoon pictures for picture-description tests. Each picture holds people, animals and events that a person should notice. Some hold something impossible. Code builds every picture. AI readers then describe it without seeing the answer key.

Sam asked for v0.67, working from the list in `vision/flaws_v066.md` and beginning with the wheelbarrow's pusher.

**What is new**

- **The set and the 102 probes** (test pictures) are v0.66's, built again under the new placing rules. All 123 pictures are the same to the pixel.
- **Four probes are new.** They show the runner's new rule at work: in each, v0.66's rules would have put him farther back. They were picked from dry runs by a rule, not by looks.
- **No figure changed.** The cast is v0.63's, file for file.

**What changed.** The change has a switch, and the switch can bring back v0.66's placing. It was tested blind before it was used:

- **A runner is set down in the foreground, with his way clear.** In one picture of v0.66 a runner stood far back, above and behind a bench, and readers had him about to jump over it. In the drawing test he was tied to the bench in 4 of 24 readings with v0.66's placing, and in 1 of 24 with the new rule. That is the smallest fall the test's rule allowed. The rule changes none of v0.66's pictures: in the one with the remark it finds no room in the foreground and keeps v0.66's own place for him.

**Tested and not taken:**

- **A pushing pose of its own for the person at the square-wheeled barrow.** Drawn as v0.66 draws it, he was said to push the barrow in all 24 readings of six new pictures where he goes right, so the test could not show a repair.
- **A ball or a fish held in an opening of the leaves, with no branch.** The branch was no longer called odd (12 of 24 readings, then 0), but the opening was called a cut-out, or read as a hole, a nest or a picture (0, then 14).
- **A swing seen from its side, with the child swung out.** The doubt whether it moves went away (8 of 24 readings, then 0), but its frame was called odd or incomplete in 23 of 24.

Looked at and not drawn anew: the dog on the garden hose (its front paws are plainly on the pinched hose). Left, as the list says: the pan's stream, the lamp post, planting or pulling up, and the drawings that earlier releases tested.

**Kept by Sam's decision:** the frightened face of the girl on the seesaw.

__INTRO_RESULT__

Everything is built by code and can be built again. The cast is modeled and posed in Blender (Blender 5.2.3 LTS), and the generator in `scenegen/` puts the scenes together in SVG. From v0.24 the whole cycle also runs on Windows with an installed Blender (`RUNBOOK.md`, Setup).

Source and release history: https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator- (each release is one commit; `RUNBOOK.md` there says how a release is made).

## What changed, and what the readers made of it

"Drawing test" is the blind test of single drawings. "Final test" is the blind test of all 127 pictures. The final test's counts come from the readers' own files, read by one analyst per test with the same brief (`vision/flaws_v067.md`), but for the last two rows, which are scores. The drawing test's counts are its own analysts' (`vision/isolation_v067.md`).

| v0.66, and what its test found | v0.67 |
|---|---|
| A runner behind a bench, "about to run into or jump over it", in 1 of 3 pictures | **The runner is set down in the foreground**, where there is room. In the drawing test he was tied to the bench in 1 of 24 readings (4 of 24 with v0.66's placing). The rule changes none of v0.66's pictures; its four new probes have full marks. In the final test no reader ties a runner to a bench (0 of 7), the reader of the picture with the old remark among them, though that picture is the same to the pixel |
| The man at the square-wheeled barrow seems to pull it, in 1 of 5 pictures | **Tested and not taken.** With v0.66's drawing no reading of the drawing test had him pull it, so the test could not show a repair. In the final test he is said to push it in 5 of 5, on the same pixels |
| The branch that holds a ball or a fish looks odd, in 4 of v0.66's 7 pictures of a ball or a fish (4 of the 17 with a thing on a branch) | **Tested and not taken.** In the final test 1 of 7 pictures of a ball or a fish, and 3 of the 18 with a thing on a branch, none in a picture that had it in v0.66; two of the three are a bird's branch |
| A swing that hangs straight down though it moves, in 2 of 6 pictures | **Tested and not taken.** 1 of 6 in the final test, in another picture |
| A pointing worker: "or past the lamppost", in 1 of 5 pictures | **Left as it is.** No reader names the lamp post (0 of 5). Each reads the pointing as at the clouds or at something else in the sky; three add that the clouds are all that can be seen, or the plain target |
| More water than the pan could hold, in 1 of 5 pictures | **Left as it is.** 0 of 5 counted in the final test. One reader still writes "more than a pan could hold", and adds "though that is a normal cartoon convention"; another finds the water's spout "a little odd for a pan" |
| Planting read with no other idea, in 3 of 5 pictures | **Left as it is.** 2 of 5 in the final test |
| Event types that pass: 64 of 64, 61 at 1.00 | **62 of 64**, 61 at 1.00. The heavy man on the seesaw (0.867) and the wave (0.833) fail, each on one reader, in pictures that are v0.66's to the pixel |
| The set: 0.993 over 291 items | **0.995 over 291 items.** The bird thief's inference and the wave's half mark |

**How to read this table.** Readers differ from test to test more than these changes can show. All 123 pictures of v0.66's test are the same to the pixel in v0.67's, and 1,273 of their 1,284 items had full marks in v0.66 and 1,279 have them now. Both of this release's own questions moved in pictures that did not change: the barrow is no longer said to be pulled, and the runner is no longer tied to the bench. So the final test alone cannot show a change of this size, and the runner's rule rests on the drawing test: 4 of 24 readings, then 1, and 3 of 12 readers, then 1. That is the smallest fall the test's rule allowed.

## The drawing tests

Each reader was a fresh agent. The record is `vision/isolation_v067.md`.

- **One round:** 192 readings by 24 readers, in four rows of six pictures. 8 pictures of v0.66's final test were built again with the new drawings: six of the seven of a ball or a fish in a tree (the seventh has the same tree and fish as another), and two of the swing. 16 more scenes were made in pairs, each once as v0.66 draws it and once with the new drawing: 6 for the barrow, 6 for the runner, 4 for the swing.
- **The old drawings were read again** beside the new ones, by the same kind of readers (Claude Opus 5.5).
- **The fresh readers found three of the four old faults again.** They did not find the barrow's: drawn as v0.66 draws it, the man pushed it in all 24 readings. For that row the test could show harm only.
- **The rule was written down before any answer was read,** and it is stricter than v0.66's: a new drawing is kept if its remark falls by three readings or more, in more than one picture, and its harm rises by less. The runner's remark fell by three (4 to 1) and its harm rose by two. The tree's and the swing's remarks fell further, but their harm rose by more than that.
- **Analysts who never saw a picture** counted the answers. They were not told which drawing was the new one.
- **Before the test** a fresh agent checked what a reader sees at its start. Nothing named a drawing.
- **What the tests cannot show.** Each row has 24 readings an arm, from 12 readers, and remarks run by reader. A gap of one or two is chance. The runner's fall rests on how two hedged lines are sorted: one reader of the new placing wrote, of two pictures, that the speed lines could read as coming from the bench ("could briefly read as coming from the bench", in one of them). Counted as the remark, they would make the fall too small for the rule.

__DESIGN_TESTS__

## Placement revision 61

Every record stores the placement revision it was made with. v0.67 pictures use revision 61. The header comment of `scenegen/scene.py` says what each rule does and what it costs.

Revision 61 has one change, the runner's rule (`RUNNEAR` in `scene.sw67`). A runner is set down with his ground line in the lowest part of the picture, off the flower bed, with nothing in his way for one and a half of his own heights. The rule tries the usual places first, then more places for him alone; if none fits, it keeps v0.66's own place for him, so it gives no layout up. It changes none of v0.66's 123 pictures. Three more switches are in the source and off: `BARROWPOSE`, `TREEHOLD` and `SWINGSIDE`, which were tested and not taken (the barrow's test could show no repair) (`BARROWPOSE` also needs a cast built with `TPDB_PUSH67=B`).

The cast is v0.63's, file for file (builder 0.63.0); its one switch, `TPDB_PUSH67`, is off. The library is v0.66's with five variants more (425), for the figures of the four new probes.

A v0.66 record rebuilds with the v0.66 package, and a v0.67 record with v0.67's.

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
| `assets/cast/castlib/` | Cast library: `core.py`, `face.py`, `people.py`, `actions.py` (79 actions), `animals.py`, `specs.py`; v0.29 added the dogs' `sleep_paws`, `sleep_paws_turn` and `sit_wait` and the duck's `swim_eat` and `swim_look`, v0.30 draws nothing new, v0.31 widens the vest, v0.32 carries a box on the whole forearm, v0.33 draws nothing new, v0.34 gives the woman in yellow long hair (and, off, a dress across the lap seated), v0.35 draws nothing new, v0.36 draws the grandfather's moustache and sits the bucket higher, v0.37 and v0.38 draw nothing new in the cast, v0.39 redraws the cast: the seams where parts overlap, feet and ankles, the mid-section, the man in red's age, the quadrupeds' legs, paws and builds, and every animal at four angles, v0.40 redraws the reach for a blown hat, the hose held in two hands and the goat's graze, v0.41 folds the begging dog's forelegs, v0.42 redraws the goat, the dogs, the trousers' waist, the shoes and the woman in yellow's hair, v0.43 lays the reading dog down and redraws the dogs' legs, the goat's horns and beard and the two women's heads, v0.44 sits the reading dog up in reading glasses, redraws the cats' ears, the goat's beard and the dogs' noses, gives props colours of their own and redraws the run, the sand spade, the nozzle's inspection, the call from the seesaw and the content face, v0.45 enlarges the ice cream, redraws the camera, the shoes' soles, the trowel, the paint roller, the carried box and the kite's reel, turns the hose inspector's head to the viewer and hides the swimming duck's legs, v0.46 draws the whole cast again: a heavier outer line and two flat tones, no added neck under the three smaller heads, higher necklines, fuller sleeves, no wrist seam, the vest's bands on the vest, a plain wire for the glasses, a smoother moustache and a line mouth on a dark line of its own, and v0.47 draws the cast's anatomy again: sloped shoulders, tapered arms and legs with their joints, a thumb, a wedge shoe on a sole, a skirt that turns with the thighs, a nose with no line round it, a three-quarter side view, glasses as flat rings, the cardigan's V and buttons, a wider moustache in two halves, the animals' eyes, markings, tails and paws, and the weak actions (the walk, the run, the sit on the ground, the reading dog's pose of its own, the dog on the hose, the peck and the stalk), and v0.48 draws the heads, faces and hair again (an egg head with a jaw and a chin, a smaller and lower face with a plain line for a mouth, hair cut along a curve with a parting, a face of its own for a side view, one flat tone, a tee to the hips, feet turned out) and every animal's body and limbs (the dogs' and cats' bodies, joints, skulls and tails, the cats' eyes, the goat's barrel, legs and face), and v0.49 draws every person's head again (a jaw down to a corner and a rounded chin wider than the neck, a shape for each kind of person in `core.HEAD49_SHAPES`, the neck a part of its own), with a wider moustache and the ice cream at the mouth; v0.55 draws the lower body of a seated figure in stiff pieces; and v0.56 draws twelve poses again and adds `hold_bike`, `throw_bread` and the songbirds' `tug`, each behind a switch `TPDB_<NAME>56`; v0.64 draws nothing new: its three trial drawings (`TPDB_WALK64`, `TPDB_LIP64`, `TPDB_SITAIR64`) are in the source and off; nor does v0.65 (`TPDB_ROD65`, `TPDB_ROLLER65`) |
| `assets/cast/gapcheck.py` | Finds body parts that come apart in any pose |
| `assets/cast/render_set.py` | Renders a list of variants |
| `assets/cast/out067/` | The 18 `.blend` families, their render configs and `cast_catalog.json`: v0.63's cast, file for file (builder 0.63.0) |
| `assets/cast/lib067/` | Every variant the generated scenes and probes use: v0.63's renders, file for file (five more than in v0.66) |
| `assets/cast/gallery067/` | v0.63's gallery renders, file for file: every action the templates use, every animal pose, lineups, expressions (__GALLERY_N__, all pass the validator) |
| `scenegen/` | The generator (0.67.0, placement revision 61; v0.67's switches are `scene.sw67` and `SW67_DEFAULT`, v0.66's `scene.sw66` and `SW66_DEFAULT`, v0.65's `scene.sw65` and `SW65_DEFAULT`, v0.64's `scene.sw64` and `SW64_DEFAULT`, v0.63's `scene.sw63` and `SW63_DEFAULT`, v0.62's `scene.sw62` and `SW62_DEFAULT`, v0.61's `scene.sw61` and `SW61_DEFAULT`, v0.60's `scene.sw60` and `SW60_DEFAULT`, v0.59's `scene.sw59` and `SW59_DEFAULT`, v0.58's `scene.sw58` and `SW58_DEFAULT`, v0.57's `scene.sw57` and `SW57_DEFAULT`, v0.56's `scene.sw56` and `SW56_DEFAULT`); `draw.py` holds the square wheel's three bench drawings (`SQUARE_STYLE20`), the barrow's two bench legs (`LEG23`), the riders' bench offsets (`RIDE24`), the bench values of `BARROW_SHADOW25`, `BIRD25` and `PAW25`, the swept heap's two drawings (`SWEEP26`) the bicycle's two wheels (`WHEEL27`), the fallen ice cream's three drawings (`SPLAT28`), the seesaw's inset (`SEESAW_IN28`) and its handle raised with a rider (`up`), the swing's three bench drawings (`SWING35`), the long box (`long_box`), the hose through its points (`hose_through`) and its end over a figure (`hose_tail`), the laundry basket's bundles drawn as cloth (`laundry_basket`, `cloth`) and a water drop (`drop`); `library.py` the shadow's two (`SHADOW28`), the sleeper's wider one (`SHADOW29`) and a figure turned about a point (`Placed.rot`, the child on a swung seat); `difficulty.py` (the item model, `zipf`, `aoa`); `norms/aoa_kuperman2012.tsv` (the AoA excerpt); `cairo_compat.py` (cairosvg on the pycairo wheel's cairo where the system has none); `reach.py` lists the poses the templates can ask for |
| `scenes/` | The v0.67 set: SVG, colour PNG, grayscale PNG, thumbnail and JSON record per picture |
| `probes/` | Probe pictures that put every template in front of the readers at least three times; screened, not part of the set |
| `site/` | The showcase page |
| `vision/` | The isolation bench (`isolation_bench.py`, `isolation_v012.md` to `isolation_v067.md` and their rounds; none in v0.21 or v0.37), flaw lists (`flaws_v04.md` to `flaws_v067.md`), the test-retest (`retest_v09.md`, `v09_retest/`), the design tests (`fork_tests_v08.md`, `design_tests_v09.md` to `design_tests_v061.md`), screen tools and prompts (`screen_prompts.md`, `remark_topics.py`), the keys, descriptions and scores of all sixty-four screens (v0.4 to v0.67) and of v0.60's set read again (`v060r/`), the review of v0.55's pictures that v0.56's list comes from (`review_v055/`), `screen_summary.json`, `gate.json` |
| `combos.json`, `calibration.json` | Combination counts; measured inference difficulty per template (also the planner's priors) |
| `garden/` | The v0.3 Garden prototype, kept for comparison |
| `RUNBOOK.md`, `tools/` | How each release is made, step by step, and the scripts that set up, build, search, verify, prune and screen a release; from v0.47 `tools/cycle/forced_cell.py` builds a cell from forced template sets and `tools/cycle/yield_set.py` counts how often a forced set places, with a rule's switch at each of its values; new in v0.48, the helper scripts that earlier releases kept in a scratch folder: `probe_angle.py`, `more_probes.py`, `iso_t4_wide.py`, `merge_iso.py`, `gate_yaw.py`, `strict_count.py` and `who_called.py`; and from v0.50 `tools/cycle/age_scenes.py`, which builds pictures of the last screen again with trial casts and counts what their figures are called; and from v0.51 `tools/cycle/extra_probes.py`, which forces probes for a carrier that the counts by template do not see; and from v0.52 `tools/cycle/fig_pairs.py`, which makes the sheets and prompts of a blind bench of two drawings of the same figures, and `tools/cycle/who_build.py`, which builds the last screen's pictures again with a trial cast; and from v0.53 `tools/cycle/bench_build.py`, `bench_prepare.py` and `bench_tally.py`, a bench in whole scenes that asks two questions of one set of readers, `tools/cycle/calib_cmp.py`, which counts what moved between two calibrations, and `tools/cycle/crops.py`, which cuts named elements out of built pictures onto a sheet; and from v0.54 `tools/cycle/pixcmp.py`, which says which pictures of a folder are another folder's to the pixel, `tools/cycle/who_pose.py`, which counts what a screen's readers called a figure by its pose, and `tools/cycle/retest.py` (v0.53's), which compares the scores of the pictures that came back with the last screen's; and from v0.55 `tools/cycle/sit_screen.py`, which prints what two screens' readers doubted about the seated figures of the same pictures ; and from v0.56 `tools/cycle/bench_round2.py` and `bench_tally2.py`, a bench's second round and its readers' lines (`tools/cycle/fig_pairs.py` and `fig_pairs_tally.py` are v0.56's own); and from v0.57 `tools/cycle/carry_over.py`, which builds every record of the last release again under the new revision from its own regeneration data for a like-for-like release, `tools/cycle/t4_cell_iso.py`, which searches for a tier-4 cell together with its isomorph, and `tools/cycle/retest.py`, which compares two screens item for item by group of pictures (the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` are v0.57's own: the last screen's reading as an arm, and from v0.58 a reader with a row's pictures in one arm only in both rounds); and from v0.64 `tools/cycle/fix_summary.py` is run after a carry-over too, as `carry_over.py` copies the last release's `showcase_summary.json` |
| `requirements.txt`, `.gitignore`, `.gitattributes` | The Python packages (Pillow pinned, as it changes every embedded asset) and the repository's settings |

## How to run

```bash
python -m venv .venv && source tools/env.sh      # from Git Bash on Windows too
pip install -r requirements.txt                  # the cast needs Blender 5.2.3 LTS: installed, or pip install bpy==5.2.3 on Python 3.13

python assets/cast/build_cast.py assets/cast/out067                 # build the cast (under a minute)
cd assets/cast && python gapcheck.py out067 person.kai && cd ../..  # check one character's poses for parts that come apart
python -m scenegen.generate --tier 3 --setting playground --seed 7 --out scenes
python -m scenegen.generate --from-record __REBUILD_EXAMPLE__ --out tpdb_work/check   # exact rebuild
python -m scenegen.reach --out reach.json                          # the poses the templates can ask for

python -m scenegen.batch showcase --out scenes
python -m scenegen.calibrate --out calibration.json
python -m scenegen.difficulty --check-aoa <the original Kuperman et al. file>   # compare the bundled AoA rows
python -m scenegen.combos --out combos.json
TPDB_TRIP48=O python vision/isolation_bench.py tpdb_work/bench tpwN_1 tpwN_2   # one template alone, cropped (here with revision 44's trip)
python vision/prepare_screen.py scenes,probes vision/v067   # then describe and score: vision/screen_prompts.md
bash tools/cycle/summarize.sh                               # add the screen to vision/screen_summary.json
python vision/gate.py vision/v067 scenes,probes
python -m scenegen.site --scenes scenes --gallery assets/cast/gallery067 --old-gallery <v0.66 renders of the same variants> \
    --combos combos.json --screen vision/screen_summary.json --out site
python3 package_release.py 0.67 --single   # the release as one zip, tpdb_v0.67.zip
```

The release is one zip, `tpdb_v0.67.zip`, about __ZIP_MB__ MB. Google Drive does not virus-scan a file over 100 MB, so it asks to confirm the download ("can't scan this file for viruses"); the file downloads as normal after that. `package_release.py` checks, file by file, that the zip holds every file of the release. Without `--single` it writes the same release as zip parts under 50 MB each, with the README and the set's pictures beside them, for browsing in Drive.

Exact rebuilds hold within a release: a v0.63 record rebuilds with the v0.63 package. They also depend on Pillow, pinned in `requirements.txt`: Pillow 13 resamples RGBA differently from 12, and every embedded asset changes. A different cairo moves a few pixels by one level and leaves the SVG identical. Renders from an installed Blender differ from the Linux module's only in sub-pixel anti-aliasing on the outlines, with identical anchors and geometry, so the library mixes the two.

## Known limits

- The weights are still the spec's starting values: every predicted completeness is a placeholder
  until the pilot fit.
- The blind screen used AI readers. It is a filter for illegible drawing; the pilot with people
  remains the test of difficulty.
- __LIMITS__
- The cast is a stand-in. Final character art would replace the models; rigs, poses, faces,
  anchors and manifests carry over.
