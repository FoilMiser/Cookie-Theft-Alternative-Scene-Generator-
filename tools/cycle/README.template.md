# TPDB v0.75: no fence gap behind a man's head

TPDB makes cartoon pictures for picture-description tests. Each picture holds people, animals and events that a person should notice. Some hold something impossible. Code builds every picture. AI readers then describe it without seeing the answer key.

Sam asked for v0.75, working from the list in `vision/flaws_v074.md`, and chose to try its one open row: the man in red who waves in picture 103, called a woman, or a person, in every test since v0.63.

**What is new**

- **No fence gap hangs from a head.** In 103 the man stands at the garden fence with his head at the tops of the boards. The dark gap between two boards started behind his hair and came out under the back of his head, beside his neck, where a ponytail would hang. Readers wrote "hair tied back" and called him a woman. Placement revision 69 moves a person in the garden who waves, carries a box, walks a dog, points at dark clouds or sits on nothing sideways, the shortest way and at most 40 units, when a gap hangs from their head like that. Their event moves with them, and the picture must still pass the generator's last tests.
- **Tested first, on whole pictures.** Fresh readers read 103 and five new garden pictures with the same fault, each built with v0.74's placing and with the new one: 36 readings, three a picture in each arm. With v0.74's placing the man was called a woman, or his hair tied back, in 7 of 18 readings, in four of the six pictures. With the new placing, in none. Kept by the rule written before the test, which lets a harm rise by less than the remark falls. Sam's brief asked that nothing else get worse, and one thing did: remarks on his place against the fence or a pole rose from 2 to 7 readings of 18 (from 1 to 3, leaving out the lines that take the idea back). Sam was told and kept it.
- **One picture changes.** Of the release's 149 pictures only 103 moves: its waver stands 10 units to one side. The other 148 are v0.74's to the pixel, and every picture keeps its number. In the final test 103's reader called him "Man waving ... brown hair, red T-shirt".

Looked at and left (`vision/flaws_v075.md` says why): the man in red's mark under the nose; the pointer's target; the swing, with full marks and no doubt in all six of its pictures; the hose's bulge; the branch under a thing in a tree; the runner by the bench; a figure at the pond's rim; the slide in 122, given two readings once. Left, as the list proposed: the wind that moves only the hat, the barrow, the pan's water, an action and its reverse, and the drawings that earlier releases tested.

**Kept by Sam's decision:** the frightened face of the girl on the seesaw.

__INTRO_RESULT__

Everything is built by code and can be built again. The cast is modeled and posed in Blender (Blender 5.2.3 LTS), and the generator in `scenegen/` puts the scenes together in SVG. From v0.24 the whole cycle also runs on Windows with an installed Blender (`RUNBOOK.md`, Setup).

Source and release history: https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator- (each release is one commit; `RUNBOOK.md` there says how a release is made).

## What the readers made of the man at the fence and the rest

"Drawing test" is the blind test of whole pictures built twice, once with each placing. "Final test" is the blind test of all 149 pictures; 148 are v0.74's to the pixel, and the tests are compared by picture name. The final test's counts come from the readers' own files, read by one analyst per test with the same brief (`vision/flaws_v075.md`), but for the last three rows, which are scores. The drawing test's counts are its own analyst's (`vision/isolation_v075.md`).

| What v0.74 and its tests found | v0.75's tests |
|---|---|
| The man in red who waves (103) called a woman in 10 of the 12 tests from v0.63 to v0.74, and a person in 2 | Drawing test: called a woman or his hair tied back in 7 of 18 readings with v0.74's placing, 0 of 18 with the new one. Final test: "Man waving ... brown hair, red T-shirt" |
| His place against the fence or a pole remarked on in 2 of 18 readings (drawing test, v0.74's placing) | 7 of 18 with the new placing, four of them taken back in the same sentence. Final test: "very close to the fence, between the birdhouse pole and the boy" |
| The man in red's mark under the nose named plainly or doubted in 12, 12, 6 and 17 files (v0.71 to v0.74) | 13 files, on the same pixels |
| The pointer said to point at another thing in 2 of 5 pictures | 2 of 5, each only in the unsure section |
| The pan's water called odd in 4 of 5 pictures | 4 of 5 |
| A rock called a thing to trip on in 0 of 22 pictures | 4 of 22, two of them as one reading of two |
| Event types that pass: 64 of 64, all at 1.00 | **64 of 64**, 63 at 1.00. The slide reads 0.90, from one half mark in 122 |
| 1,536 of 1,536 things with full marks | **1,533.** One reader left the white clouds out of two gardens (63, 64), and 122's slide has a half mark |
| The set: 1.00 over 291 items | **1.00 over 291 items** |

**How to read this table.** Only one picture was placed again, and only the man's own rows are the placing's. They rest on the drawing test, where each of six pictures was read three times in each arm; the final test adds one reading of 103. Every other change is the readers', the deal's, the counting's (each test had its own analyst) or, in the last three rows, the scorers'. Of 79 rows of old complaints, counted on the 131 pictures that v0.71 to v0.74 had, 42 have the same count in v0.74's test and v0.75's, and 37 differ, three by three pictures or more. One of the 37 is 103's own row (a mark at a waver's mouth, 1 to 0). A change of three or four pictures in one final test is no evidence by itself. That is why each new drawing or placing is first tested on its own, with three readings a picture in each arm.

## The drawing tests

Each reader was a fresh agent. The record is `vision/isolation_v075.md`.

- **One round:** 36 readings by 12 readers. Six garden pictures: 103 and five new ones, each built with v0.74's placing and with the new one. A new picture was kept only if a short-haired man in it hangs a fence gap from his head, by the survey's test; in all six the man is the man in red, waving. Which pictures to take was written down before any reader saw one.
- **Each reader saw three pictures,** all in one arm, and no scene twice: 18 readings an arm, three a picture.
- **The old placing was read again** beside the new one, by the same kind of readers (Claude Opus 5.5).
- **The rule was written down before any answer existed,** the same as v0.69's: a new placing is kept if its remark falls by three readings or more, in more than one picture, and its harm rises by less. The remark fell by seven, in four pictures; the harm rose by one reading (by six, counted kind by kind). Sam's brief asked that nothing else get worse; by that measure, remarks on his place against the fence or a pole rose from 2 to 7 of 18.
- **An analyst who never saw a picture** counted the answers from a tally of the readers' lines (Claude Opus 5.5, by its own record). It was not told which arm was the new one. All 155 of its quote lines were found word for word in the readers' files.
- **The check of what a reader sees at its start** was run before the drawing test and again before the final test's readers started. Nothing named a drawing. Before the final test the git status it was shown listed 103's changed files by their scene name, which a reader cannot tie to a blind number.
- **What the test cannot show.** Three readings a picture and arm is few. Each reader saw one arm only, so a reader's habits and the arm cannot be told apart: the man's open mouth, drawn the same in both arms, was named once with the old placing and nine times with the new. Of the seven readings that placed him against the fence or a pole with the new placing, four take the idea back and three come from one reader. In 103 the move takes him 10 pixels nearer the bird-feeder pole.

__DESIGN_TESTS__

## Placement revision 69

Every record stores the placement revision it was made with. v0.75 pictures use revision 69. The header comment of `scenegen/scene.py` says what each rule does and what it costs.

Revision 69 places as revision 68 does, but for one rule (`SEAM` at `B` in `scene.sw75`): in the garden, a person who waves, carries a box, walks a dog, points at dark clouds or sits on nothing is moved sideways, the shortest way and at most 40 units, when their outline hides the top of a fence gap and lets it out first between eye level and the chest. The gap is read with one unit of the board's outline on each side. Where no move passes the generator's tests, the person stays. Of the 149 pictures, only 103 moves. v0.70's switches (`scene.sw70`) act unchanged: the swing has no shadow (`SWINGSHADE` at `B`), and the fork in the branch is in the source and off (`TREEFORK`).

The cast is v0.74's (builder 0.68.0). The gallery is v0.74's files, checked one by one: 194 renders. The library is v0.74's 435 variants, checked one by one.

A v0.74 record rebuilds with the v0.74 package, and a v0.75 record with v0.75's.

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
| `assets/cast/out075/` | The 18 `.blend` families, their render configs and `cast_catalog.json`: v0.74's cast, the same files (builder 0.68.0) |
| `assets/cast/lib075/` | Every variant the generated scenes and probes use: v0.74's renders, the same files (435) |
| `assets/cast/gallery075/` | v0.74's gallery renders, the same files: every action the templates use, every animal pose, lineups, expressions (__GALLERY_N__, all pass the validator) |
| `scenegen/` | The generator (0.75.0, placement revision 69; v0.75's switch is `scene.sw75` and `SW75_DEFAULT`, v0.70's switches are `scene.sw70` and `SW70_DEFAULT`, v0.69's `scene.sw69` and `SW69_DEFAULT`, v0.68's `scene.sw68` and `SW68_DEFAULT`, v0.67's `scene.sw67` and `SW67_DEFAULT`, v0.66's `scene.sw66` and `SW66_DEFAULT`, v0.65's `scene.sw65` and `SW65_DEFAULT`, v0.64's `scene.sw64` and `SW64_DEFAULT`, v0.63's `scene.sw63` and `SW63_DEFAULT`, v0.62's `scene.sw62` and `SW62_DEFAULT`, v0.61's `scene.sw61` and `SW61_DEFAULT`, v0.60's `scene.sw60` and `SW60_DEFAULT`, v0.59's `scene.sw59` and `SW59_DEFAULT`, v0.58's `scene.sw58` and `SW58_DEFAULT`, v0.57's `scene.sw57` and `SW57_DEFAULT`, v0.56's `scene.sw56` and `SW56_DEFAULT`); `draw.py` holds the square wheel's three bench drawings (`SQUARE_STYLE20`), the barrow's two bench legs (`LEG23`), the riders' bench offsets (`RIDE24`), the bench values of `BARROW_SHADOW25`, `BIRD25` and `PAW25`, the swept heap's two drawings (`SWEEP26`) the bicycle's two wheels (`WHEEL27`), the fallen ice cream's three drawings (`SPLAT28`), the seesaw's inset (`SEESAW_IN28`) and its handle raised with a rider (`up`), the swing's three bench drawings (`SWING35`), the long box (`long_box`), the hose through its points (`hose_through`) and its end over a figure (`hose_tail`), the laundry basket's bundles drawn as cloth (`laundry_basket`, `cloth`) and a water drop (`drop`); `library.py` the shadow's two (`SHADOW28`), the sleeper's wider one (`SHADOW29`) and a figure turned about a point (`Placed.rot`, the child on a swung seat); `difficulty.py` (the item model, `zipf`, `aoa`); `norms/aoa_kuperman2012.tsv` (the AoA excerpt); `cairo_compat.py` (cairosvg on the pycairo wheel's cairo where the system has none); `reach.py` lists the poses the templates can ask for |
| `scenes/` | The v0.75 set: SVG, colour PNG, grayscale PNG, thumbnail and JSON record per picture |
| `probes/` | Probe pictures that put every template in front of the readers at least five times (three until v0.71); screened, not part of the set |
| `site/` | The showcase page |
| `vision/` | The isolation bench (`isolation_bench.py`, `isolation_v012.md` to `isolation_v075.md` and their rounds; none in v0.21, v0.37 or v0.71 to v0.74), flaw lists (`flaws_v04.md` to `flaws_v075.md`), the test-retest (`retest_v09.md`, `v09_retest/`), the design tests (`fork_tests_v08.md`, `design_tests_v09.md` to `design_tests_v061.md`), screen tools and prompts (`screen_prompts.md`, `remark_topics.py`), the keys, descriptions and scores of all seventy-two screens (v0.4 to v0.75) and of v0.60's set read again (`v060r/`), the review of v0.55's pictures that v0.56's list comes from (`review_v055/`), `screen_summary.json`, `gate.json` |
| `combos.json`, `calibration.json` | Combination counts; measured inference difficulty per template (also the planner's priors) |
| `garden/` | The v0.3 Garden prototype, kept for comparison |
| `RUNBOOK.md`, `tools/` | How each release is made, step by step, and the scripts that set up, build, search, verify, prune and screen a release; from v0.47 `tools/cycle/forced_cell.py` builds a cell from forced template sets and `tools/cycle/yield_set.py` counts how often a forced set places, with a rule's switch at each of its values; new in v0.48, the helper scripts that earlier releases kept in a scratch folder: `probe_angle.py`, `more_probes.py`, `iso_t4_wide.py`, `merge_iso.py`, `gate_yaw.py`, `strict_count.py` and `who_called.py`; and from v0.50 `tools/cycle/age_scenes.py`, which builds pictures of the last screen again with trial casts and counts what their figures are called; and from v0.51 `tools/cycle/extra_probes.py`, which forces probes for a carrier that the counts by template do not see; and from v0.52 `tools/cycle/fig_pairs.py`, which makes the sheets and prompts of a blind bench of two drawings of the same figures, and `tools/cycle/who_build.py`, which builds the last screen's pictures again with a trial cast; and from v0.53 `tools/cycle/bench_build.py`, `bench_prepare.py` and `bench_tally.py`, a bench in whole scenes that asks two questions of one set of readers, `tools/cycle/calib_cmp.py`, which counts what moved between two calibrations, and `tools/cycle/crops.py`, which cuts named elements out of built pictures onto a sheet; and from v0.54 `tools/cycle/pixcmp.py`, which says which pictures of a folder are another folder's to the pixel, `tools/cycle/who_pose.py`, which counts what a screen's readers called a figure by its pose, and `tools/cycle/retest.py` (v0.53's), which compares the scores of the pictures that came back with the last screen's; and from v0.55 `tools/cycle/sit_screen.py`, which prints what two screens' readers doubted about the seated figures of the same pictures ; and from v0.56 `tools/cycle/bench_round2.py` and `bench_tally2.py`, a bench's second round and its readers' lines (`tools/cycle/fig_pairs.py` and `fig_pairs_tally.py` are v0.56's own); and from v0.57 `tools/cycle/carry_over.py`, which builds every record of the last release again under the new revision from its own regeneration data for a like-for-like release, `tools/cycle/t4_cell_iso.py`, which searches for a tier-4 cell together with its isomorph, and `tools/cycle/retest.py`, which compares two screens item for item by group of pictures (the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` are v0.57's own: the last screen's reading as an arm, and from v0.58 a reader with a row's pictures in one arm only in both rounds); and from v0.64 `tools/cycle/fix_summary.py` is run after a carry-over too, as `carry_over.py` copies the last release's `showcase_summary.json` |
| `requirements.txt`, `.gitignore`, `.gitattributes` | The Python packages (Pillow pinned, as it changes every embedded asset) and the repository's settings |

## How to run

```bash
python -m venv .venv && source tools/env.sh      # from Git Bash on Windows too
pip install -r requirements.txt                  # the cast needs Blender 5.2.3 LTS: installed, or pip install bpy==5.2.3 on Python 3.13

python assets/cast/build_cast.py assets/cast/out075                 # build the cast (under a minute)
cd assets/cast && python gapcheck.py out075 person.kai && cd ../..  # check one character's poses for parts that come apart
python -m scenegen.generate --tier 3 --setting playground --seed 7 --out scenes
python -m scenegen.generate --from-record __REBUILD_EXAMPLE__ --out tpdb_work/check   # exact rebuild
python -m scenegen.reach --out reach.json                          # the poses the templates can ask for

python -m scenegen.batch showcase --out scenes
python -m scenegen.calibrate --out calibration.json
python -m scenegen.difficulty --check-aoa <the original Kuperman et al. file>   # compare the bundled AoA rows
python -m scenegen.combos --out combos.json
TPDB_TRIP48=O python vision/isolation_bench.py tpdb_work/bench tpwN_1 tpwN_2   # one template alone, cropped (here with revision 44's trip)
python vision/prepare_screen.py scenes,probes vision/v075   # then describe and score: vision/screen_prompts.md
bash tools/cycle/summarize.sh                               # add the screen to vision/screen_summary.json
python vision/gate.py vision/v075 scenes,probes
python -m scenegen.site --scenes scenes --gallery assets/cast/gallery075 --old-gallery <v0.74 renders of the same variants> \
    --combos combos.json --screen vision/screen_summary.json --out site
python3 package_release.py 0.75 --single   # the release as one zip, tpdb_v0.75.zip
```

The release is one zip, `tpdb_v0.75.zip`, about __ZIP_MB__ MB. Google Drive does not virus-scan a file over 100 MB, so it asks to confirm the download ("can't scan this file for viruses"); the file downloads as normal after that. `package_release.py` checks, file by file, that the zip holds every file of the release. Without `--single` it writes the same release as zip parts under 50 MB each, with the README and the set's pictures beside them, for browsing in Drive.

Exact rebuilds hold within a release: a v0.63 record rebuilds with the v0.63 package. They also depend on Pillow, pinned in `requirements.txt`: Pillow 13 resamples RGBA differently from 12, and every embedded asset changes. A different cairo moves a few pixels by one level and leaves the SVG identical. Renders from an installed Blender differ from the Linux module's only in sub-pixel anti-aliasing on the outlines, with identical anchors and geometry, so the library mixes the two.

## Known limits

- The weights are still the spec's starting values: every predicted completeness is a placeholder
  until the pilot fit.
- The blind screen used AI readers. It is a filter for illegible drawing; the pilot with people
  remains the test of difficulty.
- __LIMITS__
- The cast is a stand-in. Final character art would replace the models; rigs, poses, faces,
  anchors and manifests carry over.
