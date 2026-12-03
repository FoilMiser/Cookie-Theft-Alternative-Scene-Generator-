# TPDB v0.60: four drawings made clearer and read blind; all 64 templates through the gate, read a fifty-seventh time

TPDB makes cartoon pictures for picture-description tests. Each picture holds people, animals and events that a person should notice, and some hold something impossible. Code builds every picture, and fresh AI readers describe it without seeing the answer key.

Sam's brief for v0.60 was "go for v0.60": the work list of `vision/flaws_v059.md`.

Every new drawing sits behind a switch whose other value is v0.59's. Each was read blind in whole pictures before it went into scenes.
- **The child stuck on the seesaw** has a frightened face.
- **The jump for joy** is a wide star.
- **The stalking cat** creeps lower.
- **The stopped hose** has a tap on the house wall. The drips at the reel, which many readers thought a possible leak, are gone.
- **A forced set** whose two templates claim the same thing is refused at once.
- **Written and switched off:** a rule that keeps the floating box away from other birds. No reader has been confused, and the rule would remove more than half of the plans that hold the box.

**Most of the release is unchanged.** The planner's settings were left as they were. Every v0.59 record was built again. Of 139 pictures 122 are the same to the pixel, and 17 were drawn again or moved.

__INTRO_RESULT__

Everything is built by code and can be built again: the cast is modeled and posed in Blender (Blender 5.2.3 LTS), and the generator in `scenegen/` composes the scenes in SVG. From v0.24 the whole cycle also runs on Windows with an installed Blender (`RUNBOOK.md`, Setup).

Source and release history: https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator- (each release is one commit; `RUNBOOK.md` there says how a release is made).

## What changed, and what the readers made of it

| v0.59, and what its screen found | v0.60 |
|---|---|
| The child on the heavy seesaw: both arms out, a wide mouth that could be joy or fear | **A frightened face.** A happy word in 1 bench reading of 12 (8 with the old face). A fear word with no doubt in 9 (none before). In the screen five of five say worried, scared, frightened or upset. Two of five say she is stuck (one of them "seems stuck"), and v0.59's readers said it in five of five. On the bench, with the same readers, "stuck" rose from 6 of 12 to 10, so the screen's fall may be the readers. She still holds nothing |
| The jump for joy: read as cheering or waving | **A wide star.** A jump with no other reading beside it in 8 bench readings of 12 (1 with the old drawing). In the screen five of five say she or he jumps, and nobody says waving. The cost: cheering is offered once, dancing twice and floating three times, each in the unsure section |
| The stalking cat: "or just walking" | **A lower creep.** A stalking word with no doubt in 12 bench readings of 18 (7 with the old drawing). In the screen 1.00 in four pictures, with one doubt |
| The stopped hose: water at the reel, which 8 readings of 12 call a possible leak | **A tap on the wall, no drips.** The dog is said plainly to stop the water and no leak is named in 10 bench readings of 12 (2 with the old drawing; without the test for a leak, 10 and 9). In the screen no reading has a leak. The cost: four readings of five find the tap's place odd, two of them at the corner of the wall |
| The legibility gate, 64 of 64 | **64 of 64.** 62 templates read 1.00; `lost_balloon` reads 0.976 and `seesaw_heavy` 0.967 |
| The set, 0.977 over all items | **0.998, on the same 21 pictures.** The rise is the clouds and trees: these readers left none out |

## The readers of this screen were different

122 pictures did not change, and their readings did. On them the readers wrote 473 words a picture (342 in v0.59) and left out no setting item (29). The scorers gave 107 `unsure` flags (58) and logged 184 oddities (31). A drawing cannot cause that. The version of the model behind the `opus` setting is not recorded, and it has most likely changed.

So **item scores compare with earlier releases; counts of doubts, oddities and remarks do not.** On the unchanged pictures 1,227 of 1,257 items kept their score, and 29 of the other 30 are clouds or trees that are now named.

## The bench

Each reader was a fresh agent given the screen's reader prompt and eight pictures. The record is `vision/isolation_v060.md`.
- **One round, 144 readings,** by eighteen readers. A reader sees each thing in one drawing only, so it cannot compare.
- **The old drawing was read beside the new ones,** by the same kind of readers.
- **Four analysts who never saw a picture** counted the rows from the readers' own lines (`vision/isolation_v060/digest/`).
- **What the bench cannot show.** Each drawing was read by six readers (nine for the cat). A gap of one or two readers is chance.

__DESIGN_TESTS__

## Placement revision 54

Every record stores the placement revision it was made with. v0.60 pictures use revision 54. The header comment of `scenegen/scene.py` gives each rule, with what the readers wrote and what it costs:
- the stopped hose has a tap on the house wall (`SEEP`);
- a forced set whose two templates claim the same thing is refused at once;
- the box and the birds (`ONEBIRD`) is written and off.

The cast is v0.59's with three poses drawn again (builder 0.60.0; switches `TPDB_SCARED60`, `TPDB_JUMP60` and `TPDB_STALK60` in `castlib`, where `O` builds v0.59's). **The library keeps v0.59's renders** for every other pose.

**A correction.** The check of kept renders in v0.57 to v0.59 compared outlines only, so it missed colour changes inside an outline and reported three or four pixels of difference. On full colour the kept files differ only in the renderer's noise: 45 of 796 files in v0.58 (389 pixels in all), 46 of 812 in v0.59 (494) and 46 of 794 in v0.60 (398). Nobody can see that. Pictures were always compared on full colour, so "the same to the pixel" is true of every picture that is called so.

A v0.59 record rebuilds with the v0.59 package, and a v0.60 record with v0.60's.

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
| `assets/cast/castlib/` | Cast library: `core.py`, `face.py`, `people.py`, `actions.py` (79 actions), `animals.py`, `specs.py`; v0.29 added the dogs' `sleep_paws`, `sleep_paws_turn` and `sit_wait` and the duck's `swim_eat` and `swim_look`, v0.30 draws nothing new, v0.31 widens the vest, v0.32 carries a box on the whole forearm, v0.33 draws nothing new, v0.34 gives the woman in yellow long hair (and, off, a dress across the lap seated), v0.35 draws nothing new, v0.36 draws the grandfather's moustache and sits the bucket higher, v0.37 and v0.38 draw nothing new in the cast, v0.39 redraws the cast: the seams where parts overlap, feet and ankles, the mid-section, the man in red's age, the quadrupeds' legs, paws and builds, and every animal at four angles, v0.40 redraws the reach for a blown hat, the hose held in two hands and the goat's graze, v0.41 folds the begging dog's forelegs, v0.42 redraws the goat, the dogs, the trousers' waist, the shoes and the woman in yellow's hair, v0.43 lays the reading dog down and redraws the dogs' legs, the goat's horns and beard and the two women's heads, v0.44 sits the reading dog up in reading glasses, redraws the cats' ears, the goat's beard and the dogs' noses, gives props colours of their own and redraws the run, the sand spade, the nozzle's inspection, the call from the seesaw and the content face, v0.45 enlarges the ice cream, redraws the camera, the shoes' soles, the trowel, the paint roller, the carried box and the kite's reel, turns the hose inspector's head to the viewer and hides the swimming duck's legs, v0.46 draws the whole cast again: a heavier outer line and two flat tones, no added neck under the three smaller heads, higher necklines, fuller sleeves, no wrist seam, the vest's bands on the vest, a plain wire for the glasses, a smoother moustache and a line mouth on a dark line of its own, and v0.47 draws the cast's anatomy again: sloped shoulders, tapered arms and legs with their joints, a thumb, a wedge shoe on a sole, a skirt that turns with the thighs, a nose with no line round it, a three-quarter side view, glasses as flat rings, the cardigan's V and buttons, a wider moustache in two halves, the animals' eyes, markings, tails and paws, and the weak actions (the walk, the run, the sit on the ground, the reading dog's pose of its own, the dog on the hose, the peck and the stalk), and v0.48 draws the heads, faces and hair again (an egg head with a jaw and a chin, a smaller and lower face with a plain line for a mouth, hair cut along a curve with a parting, a face of its own for a side view, one flat tone, a tee to the hips, feet turned out) and every animal's body and limbs (the dogs' and cats' bodies, joints, skulls and tails, the cats' eyes, the goat's barrel, legs and face), and v0.49 draws every person's head again (a jaw down to a corner and a rounded chin wider than the neck, a shape for each kind of person in `core.HEAD49_SHAPES`, the neck a part of its own), with a wider moustache and the ice cream at the mouth; v0.55 draws the lower body of a seated figure in stiff pieces; and v0.56 draws twelve poses again and adds `hold_bike`, `throw_bread` and the songbirds' `tug`, each behind a switch `TPDB_<NAME>56` |
| `assets/cast/gapcheck.py` | Finds body parts that come apart in any pose |
| `assets/cast/render_set.py` | Renders a list of variants |
| `assets/cast/out060/` | The 18 `.blend` families (builder 0.60.0), their render configs and `cast_catalog.json` |
| `assets/cast/lib060/` | Every variant the generated scenes and probes use: v0.59's renders for the poses that were not drawn again, and renders from `out060` for the three that were |
| `assets/cast/gallery060/` | Gallery renders: every action the templates use, every animal pose, lineups, expressions (__GALLERY_N__, all pass the validator) |
| `scenegen/` | The generator (0.60.0, placement revision 54; v0.60's switches are `scene.sw60` and `SW60_DEFAULT`, v0.59's `scene.sw59` and `SW59_DEFAULT`, v0.58's `scene.sw58` and `SW58_DEFAULT`, v0.57's `scene.sw57` and `SW57_DEFAULT`, v0.56's `scene.sw56` and `SW56_DEFAULT`); `draw.py` holds the square wheel's three bench drawings (`SQUARE_STYLE20`), the barrow's two bench legs (`LEG23`), the riders' bench offsets (`RIDE24`), the bench values of `BARROW_SHADOW25`, `BIRD25` and `PAW25`, the swept heap's two drawings (`SWEEP26`) the bicycle's two wheels (`WHEEL27`), the fallen ice cream's three drawings (`SPLAT28`), the seesaw's inset (`SEESAW_IN28`) and its handle raised with a rider (`up`), the swing's three bench drawings (`SWING35`), the long box (`long_box`), the hose through its points (`hose_through`) and its end over a figure (`hose_tail`), the laundry basket's bundles drawn as cloth (`laundry_basket`, `cloth`) and a water drop (`drop`); `library.py` the shadow's two (`SHADOW28`), the sleeper's wider one (`SHADOW29`) and a figure turned about a point (`Placed.rot`, the child on a swung seat); `difficulty.py` (the item model, `zipf`, `aoa`); `norms/aoa_kuperman2012.tsv` (the AoA excerpt); `cairo_compat.py` (cairosvg on the pycairo wheel's cairo where the system has none); `reach.py` lists the poses the templates can ask for |
| `scenes/` | The v0.60 set: SVG, colour PNG, grayscale PNG, thumbnail and JSON record per picture |
| `probes/` | Probe pictures that put every template in front of the readers at least three times; screened, not part of the set |
| `site/` | The showcase page |
| `vision/` | The isolation bench (`isolation_bench.py`, `isolation_v012.md` to `isolation_v060.md` and their rounds; none in v0.21 or v0.37), flaw lists (`flaws_v04.md` to `flaws_v060.md`), the test-retest (`retest_v09.md`, `v09_retest/`), the design tests (`fork_tests_v08.md`, `design_tests_v09.md` to `design_tests_v060.md`), screen tools and prompts (`screen_prompts.md`, `remark_topics.py`), the keys, descriptions and scores of all fifty-three screens, the review of v0.55's pictures that v0.56's list comes from (`review_v055/`), `screen_summary.json`, `gate.json` |
| `combos.json`, `calibration.json` | Combination counts; measured inference difficulty per template (also the planner's priors) |
| `garden/` | The v0.3 Garden prototype, kept for comparison |
| `RUNBOOK.md`, `tools/` | How each release is made, step by step, and the scripts that set up, build, search, verify, prune and screen a release; from v0.47 `tools/cycle/forced_cell.py` builds a cell from forced template sets and `tools/cycle/yield_set.py` counts how often a forced set places, with a rule's switch at each of its values; new in v0.48, the helper scripts that earlier releases kept in a scratch folder: `probe_angle.py`, `more_probes.py`, `iso_t4_wide.py`, `merge_iso.py`, `gate_yaw.py`, `strict_count.py` and `who_called.py`; and from v0.50 `tools/cycle/age_scenes.py`, which builds pictures of the last screen again with trial casts and counts what their figures are called; and from v0.51 `tools/cycle/extra_probes.py`, which forces probes for a carrier that the counts by template do not see; and from v0.52 `tools/cycle/fig_pairs.py`, which makes the sheets and prompts of a blind bench of two drawings of the same figures, and `tools/cycle/who_build.py`, which builds the last screen's pictures again with a trial cast; and from v0.53 `tools/cycle/bench_build.py`, `bench_prepare.py` and `bench_tally.py`, a bench in whole scenes that asks two questions of one set of readers, `tools/cycle/calib_cmp.py`, which counts what moved between two calibrations, and `tools/cycle/crops.py`, which cuts named elements out of built pictures onto a sheet; and from v0.54 `tools/cycle/pixcmp.py`, which says which pictures of a folder are another folder's to the pixel, `tools/cycle/who_pose.py`, which counts what a screen's readers called a figure by its pose, and `tools/cycle/retest.py` (v0.53's), which compares the scores of the pictures that came back with the last screen's; and from v0.55 `tools/cycle/sit_screen.py`, which prints what two screens' readers doubted about the seated figures of the same pictures ; and from v0.56 `tools/cycle/bench_round2.py` and `bench_tally2.py`, a bench's second round and its readers' lines (`tools/cycle/fig_pairs.py` and `fig_pairs_tally.py` are v0.56's own); and from v0.57 `tools/cycle/carry_over.py`, which builds every record of the last release again under the new revision from its own regeneration data for a like-for-like release, `tools/cycle/t4_cell_iso.py`, which searches for a tier-4 cell together with its isomorph, and `tools/cycle/retest.py`, which compares two screens item for item by group of pictures (the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` are v0.57's own: the last screen's reading as an arm, and from v0.58 a reader with a row's pictures in one arm only in both rounds) |
| `requirements.txt`, `.gitignore`, `.gitattributes` | The Python packages (Pillow pinned, as it changes every embedded asset) and the repository's settings |

## How to run

```bash
python -m venv .venv && source tools/env.sh      # from Git Bash on Windows too
pip install -r requirements.txt                  # the cast needs Blender 5.2.3 LTS: installed, or pip install bpy==5.2.3 on Python 3.13

python assets/cast/build_cast.py assets/cast/out060                 # build the cast (under a minute)
cd assets/cast && python gapcheck.py out060 person.kai && cd ../..  # check one character's poses for parts that come apart
python -m scenegen.generate --tier 3 --setting playground --seed 7 --out scenes
python -m scenegen.generate --from-record __REBUILD_EXAMPLE__ --out tpdb_work/check   # exact rebuild
python -m scenegen.reach --out reach.json                          # the poses the templates can ask for

python -m scenegen.batch showcase --out scenes
python -m scenegen.calibrate --out calibration.json
python -m scenegen.difficulty --check-aoa <the original Kuperman et al. file>   # compare the bundled AoA rows
python -m scenegen.combos --out combos.json
TPDB_TRIP48=O python vision/isolation_bench.py tpdb_work/bench tpwN_1 tpwN_2   # one template alone, cropped (here with revision 44's trip)
python vision/prepare_screen.py scenes,probes vision/v060   # then describe and score: vision/screen_prompts.md
bash tools/cycle/summarize.sh                               # add the screen to vision/screen_summary.json
python vision/gate.py vision/v060 scenes,probes
python -m scenegen.site --scenes scenes --gallery assets/cast/gallery060 --old-gallery <v0.59 renders of the same variants> \
    --combos combos.json --screen vision/screen_summary.json --out site
python3 package_release.py 0.60 --single   # the release as one zip, tpdb_v0.60.zip
```

The release is one zip, `tpdb_v0.60.zip`, about __ZIP_MB__ MB. Google Drive does not virus-scan a file over 100 MB, so it asks to confirm the download ("can't scan this file for viruses"); the file downloads as normal after that. `package_release.py` checks, file by file, that the zip holds every file of the release. Without `--single` it writes the same release as zip parts under 50 MB each, with the README and the set's pictures beside them, for browsing in Drive.

Exact rebuilds hold within a release: a v0.59 record rebuilds with the v0.59 package. They also depend on Pillow, pinned in `requirements.txt`: Pillow 13 resamples RGBA differently from 12, and every embedded asset changes. A different cairo moves a few pixels by one level and leaves the SVG identical. Renders from an installed Blender differ from the Linux module's only in sub-pixel anti-aliasing on the outlines, with identical anchors and geometry, so the library mixes the two.

## Known limits

- The weights are still the spec's starting values: every predicted completeness is a placeholder
  until the pilot fit.
- The blind screen used AI readers. It is a filter for illegible drawing; the pilot with people
  remains the test of difficulty.
- __LIMITS__
- The cast is a stand-in. Final character art would replace the models; rigs, poses, faces,
  anchors and manifests carry over.
