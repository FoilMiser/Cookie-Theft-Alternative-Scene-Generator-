# TPDB release runbook

How each release from v0.12 to v0.60 was made, written so that a fresh session can make the next one (v0.61) from this
repository (https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator-; clone it to start, then put the test records back as "Test records" below says). The README describes the package; this file describes the work. The scripts named here are in
`tools/cycle/`, and the work list for the next release is the newest `vision/flaws_v0XX.md`.

## Standing rules (from Sam)

- Colour first; the grayscale PNG is derived.
- Generic settings: no text, logos or brands anywhere in a picture.
- No cartoon emote symbols (no hearts, sweat drops, question marks over heads). Poses carry the meaning, not faces.
- Contradictions are physical, biological or functional (a square wheel, a fish in a tree, watering with a frying pan).
- Exact rebuilds within a release: every record rebuilds pixel for pixel with that release's package.
- Keep finding the weakest visuals and refining them one at a time, each read blind on its own before it goes into scenes.
- A release is one zip (`python3 package_release.py 0.XX --single`), sent to Sam, and pushed to GitHub when done.

## Setup

```bash
python -m venv .venv
source tools/env.sh                  # activates .venv, sets TPDB_VER and TPDB_WORK (repo/tpdb_work, ignored by git), UTF-8 text
pip install -r requirements.txt      # Linux without an installed Blender: also pip install bpy==5.2.3 (Python 3.13)
```

`source tools/env.sh` comes first in every new shell. It works from Git Bash on Windows too, where `python build_cast.py`
and `render_set.py` re-run themselves inside the installed Blender (`assets/blender_run.py`; set `TPDB_BLENDER` if it is
not under Program Files) and cairosvg draws through the cairo in the pycairo wheel (`scenegen/cairo_compat.py`).

`tools/cycle/cfg.py` reads `TPDB_VER`, from which the scripts derive TAG=024 and PREV=023, and `TPDB_WORK`. More CPU cores
help most with the tier-4 seed searches and the Blender renders; two cores were enough but slow (a tier-4 street search
can take hours).

## Test records

The test records are the files in the subfolders of `vision/`: each screen's key, descriptions and scores (`vision/v0XX/`),
the isolation benches (`vision/isolation_v0XX/`), the design tests and their pictures. From v0.83 git leaves them out
(`.gitignore`: `vision/*/`), and so does the release zip; the files directly in `vision/` (flaw lists, summaries, screen
tools) stay. They are kept as zips on GitHub releases, and `vision/RECORDS.md` lists each zip with its size and SHA-256:
`tpdb_records_to_v0.82.zip` (release `records-v0.82`) holds all of them up to v0.82, and each later release adds
`tpdb_records_v0.XX.zip` (release `records-v0.XX`) with its own new records.

- After cloning, download the zips into the repository's root and unpack them there, oldest first; each file goes back to its
  own place under `vision/`. Keep the zips there (`.gitignore` leaves them out): `package_release.py --records` reads them.
  Several scripts read the last screen's folder or every earlier `gate.json` (`vision/fill_readme.py`, `tools/cycle/who_cmp.py`,
  `check_quotes.py`, `strict_count.py`, `make_readers.py`), and `fill_readme.py` stops if a `gate.json` is missing.
- Never check out an older commit or branch in this folder and come back: those commits track the records, so git writes
  them over the ignored copies, and coming back deletes them from disk. Read an old file with `git show <commit>:<path>`, or
  check the commit out in a separate `git worktree`.
- After the last packaging, `python3 package_release.py 0.XX --records` writes `tpdb_records_v0.XX.zip`: every record file that
  no earlier records zip holds with the same bytes, checked file by file. Add its row to `vision/RECORDS.md` before the
  release commit. On Sam's yes, put the zip on its own GitHub release `records-v0.XX` with the GitHub CLI (`gh`, signed in
  from v0.84; on this computer call it by its full path, `C:/Program Files/GitHub CLI/gh.exe`, as Git Bash does not find it):
  `gh release create records-v0.XX tpdb_records_v0.XX.zip --repo FoilMiser/Cookie-Theft-Alternative-Scene-Generator- --title
  "TPDB test records, v0.XX" --notes-file <notes>`. Then download GitHub's copy into a new, empty folder and check its size and
  SHA-256 against ours. The browser tool takes 10 MB at most, so it is not the way.

## The cycle

Each step names its script. Keep the previous release's folders (`scenes`, `probes`, `site`) untouched until the swap in
step 7, and build the new release beside them in `scenes<TAG>`, `probes<TAG>`, `site<TAG>`,
`assets/cast/{out,lib,gallery}<TAG>`.

### 1. Read the work list

`vision/flaws_v0<PREV>.md` lists what the last screen's readers misread or half-read (R rows) and the oddities they
reported (O rows), each with a proposed fix. Sort them into drawing changes (go to the bench, step 2) and placement
changes (a new placement revision, step 3).

### 2. Drawing changes: the isolation bench

- Cast drawings live in `assets/cast/castlib/` (Blender, `bpy`): `actions.py` (poses and props), `animals.py`, `people.py`
  (bodies, hair, faces). Scene drawings (settings, props drawn in SVG) live in `scenegen/draw.py` and `scenegen/settings.py`.
- Put each candidate drawing behind a switch so the release cast is unchanged until a winner is chosen. v0.23 used
  environment variables (`TPDB_PAN`, `TPDB_BEG`, `TPDB_HEAD` in castlib) and module flags (`draw.SQUARE_STYLE20`,
  `draw.LEG23`); keep the old drawings reachable, and record in a comment which bench chose which variant.
- Build a bench cast per variant set: `cd assets/cast && TPDB_PAN=D python build_cast.py <WORK>/bench/out_b1`; seed a bench
  library from the current one minus the changed families' files; then add bench cases to `vision/isolation_bench.py`
  (`BENCH` dict: setting, seed, forced templates, what to crop) and run
  `BENCH_CAST=<out> BENCH_LIB=<lib> python vision/isolation_bench.py <WORK>/bench/r1 case1 case2 ...`.
- `tools/cycle/iso_round.py <bench_dir> vision/isolation_v<TAG>/round1 <WORK>/isop <tag> case1 case2 ...` shuffles the
  crops into `iso_NN.png`, writes `map.json`, and writes one reader prompt per two crops (never two takes of the same
  thing for one reader). Give each prompt to a fresh reader (a subagent) that sees only its images.
- When the brief is about how a figure looks (v0.48 the faces, v0.49 the head), judge the drawing before any event: trials of one family built
  alone and rendered at 800 px per metre (`TPDB_PPM`), sheets of heads with a row at scene size under them, and blind reviewers who compare two
  drawings at a time, each pairing in both orders. A sheet of more than two rows is ranked by a row's place (Lessons, v0.49).
  `python tools/cycle/fig_pairs.py ROUND A_DIR B_DIR A_NAME B_NAME [SETS.json]` makes the sheets of such a bench from two folders of renders (v0.52's own, with its
  six sets of four views and its prompt written in: edit them): each set twice, one drawing above and then the other, the map outside the folder; and
  `fig_pairs_tally.py ROUND` counts the choices by set and order. A set whose choice follows the row in every round is a toss-up (Lessons, v0.52).
  The two scripts as they now stand are v0.56's: `fig_pairs.py ROUND A_DIR B_DIR A_NAME B_NAME SETS.json`, the sets a JSON file of views with captions that say who a figure
  is and not what it does, since the review asks what each figure is doing in each row before it asks for faults and a choice (`RENDER_LIST=path` writes the sets' views as a
  render list). Read every review's list of the new row's faults and mend by round (Lessons, v0.55).
- A posture that bends a joint far is drawn in stiff pieces shown only in that posture (v0.55, the seated lower body: `people.build_seat55`, `core.lathe`,
  `build_cast.SEATED55`); the standing objects are not touched, so every other variant stays the last release's file. `tools/cycle/bench_build.py SB names`
  builds the last screen's pictures again with the trial cast, `bench_prepare.py` deals them both ways to twelve readers (one question, three pictures of each
  arm a reader), and `bench_tally.py` prints each reader's lines on the sitters.
- After any change to the body's hull, build with `TPDB_HULLCHECK=1` and compare each family's vertex count with the last build's; then look at every
  figure standing at four angles. The hull can break at the shoulders for one figure of ten (Lessons, v0.52).
- A cast that changes every figure is read in whole scenes as well: `tools/cycle/who_build.py ARM pic,pic` builds the last screen's pictures again from their own
  records with a trial cast (v0.52's own, its arms and paths written in), and `age_scenes.py prepare` and `tally` deal and count them.
- A drawing of the scene and a trial cast can share one bench in whole scenes (v0.53): `tools/cycle/bench_build.py ARM pic,pic` builds the last screen's pictures
  again with a scene switch made to act at the records' own revision (`templates.WHEEL53_REV`) or with a trial cast; `bench_prepare.py` deals both questions to one set
  of readers, a reader's two pictures of the scene's thing both of one arm; `bench_tally.py` counts who a figure is called and where a thing is named. Count the last
  screen by reader before building a bench for a naming fault, and look at a trial figure large first (Lessons, v0.53).
- Count the last screens by pose as well (v0.54): `python tools/cycle/who_pose.py 053 person.ben "red (t-?shirt|shirt|top|tee)" 053` prints every picture of a
  figure with its pose, its reader and what the reader called it. v0.54's bench (the three `bench_*.py` as they now stand: edit them) asked three questions of
  twelve readers, two pictures of each a reader, both of one arm, and the three questions' arms crossed, so that a reader's habit shows across the questions;
  `bench_extra.py` and `bench_search.py` build pictures for a bench with the last release's code when the screen has too few. `python tools/cycle/pixcmp.py A B`
  says which pictures of folder A are folder B's to the pixel.
- A list of many rows is benched in whole pictures row by row (v0.56; the three `bench_*.py` as they now stand, and `bench_round2.py` with `bench_tally2.py`). Every drawing of
  the scene goes behind `scene.sw56(NAME)`, which is `O` for a record older than the revision; `TPDB_REV56=49 TPDB_ONLY56=<names>` makes the drawings act in the last screen's own
  records and nothing else. `bench_build.py ARM pics [SLICE/OF]` builds each picture on its own record's plan only (arm B the new drawings, C the alternatives, L one drawing
  alone in the picture where the fault was found, O a check); `bench_prepare.py` takes up to four pictures for every row of the list, those first that serve the most rows, and
  deals arm O to one reader, the others to two, and new pictures built under the new revision (arm F, which are the design tests) to two; `bench_tally.py` writes each reading's
  own lines on a row's words. Analysts who never see a picture, told the arms and the intended reading, count each row from those files (the briefs are kept in
  `vision/isolation_v056/digest/`); read their closing paragraph against the tally when a number surprises, and count the gate's rows again yourself. What the round leaves open
  goes to a second round on the same seeds, each scene in every arm and each reader with each scene once (Lessons, v0.56).
- A short list is benched the same way, with the last screen's own reading as an arm (v0.57; the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` as they now stand).
  The scene's switch is `scene.sw57(NAME)`, and `TPDB_REV57=50 TPDB_ONLY57=<names>` makes the drawings act in the last screen's records. The arms are written into
  `bench_build.py` (`ARMS`: the environment, the cast, the poses that cast draws anew, the library's name); `bench_prepare.py` names its pictures by row (`ROWS`) and deals a
  fresh reading of each picture as the last release drew it (arm O) beside the screen's own (arm S, which `bench_tally.py` prints from `vision/v<PREV>`), two readings of
  each new drawing and three of an older one; new pictures are built on one seed with the new drawing and with the old (arms F and G). Count a naming fault by reader as
  well as by arm before deciding, and in the round that follows give a reader pictures of one arm only (Lessons, v0.57).
- From its first round a bench gives a reader a row's pictures in one arm only (v0.58; the three `bench_*.py`, `bench_round2.py` and `bench_tally2.py` as they now stand).
  `bench_prepare.py` deals fifteen readers eight pictures each: two of every row that has three arms and one of every row that has two, the arms crossed between the rows
  (reader i has row r in arm (i + r) mod 3), so that a reader's habit is one reader's count in one arm and shows across the rows. `bench_tally.py` writes a row by arm and
  then by reader. The analysts' briefs are files (`vision/isolation_v<TAG>/digest/brief_common.md` and one a row): classes of which a reading falls into exactly one, every
  count by reading and by reader, the readers' words for each class, and a closing paragraph on what the numbers cannot show. The second round sets two drawings of a row
  against each other with sixteen readers, two for each combination of arms, and the drawing that the last release had is one of the two wherever a new one has not beaten
  it (Lessons, v0.58). The switch is `scene.sw58(NAME)`, and `TPDB_REV58=51 TPDB_ONLY58=<names>` makes the drawings act in the last screen's records.
- A short list can be benched in ONE round when each row's second new drawing is a control for the first (v0.59; the three `bench_*.py` as they now stand).
  `bench_prepare.py` deals eighteen readers eight pictures each (three of a row with three arms, two of a row with two; `ROWS` and `ARM_OF`), six readers an
  arm, a row's pictures all in one arm. The seesaw's child was read as the last release drew her, leaning with both arms out, and upright with both arms out
  (does the lean read as tipping off?); the floating box tilted, level with a bird, and tilted with the bird (does the bird alone do it?). The switch is
  `scene.sw59(NAME)`, and `TPDB_REV59=52 TPDB_ONLY59=<names>` makes the drawings act in the last screen's records (v0.60: `scene.sw60`, `TPDB_REV60=53`, `TPDB_ONLY60`). A picture in which the new drawing
  touches something by chance (the sun's ray at the bird's beak) is left out of the bench and looked for again in the carry-over.
- `python tools/cycle/crops.py OUT.png [SCALE] NAME:substr[:pad] ...` cuts named elements out of built pictures onto one sheet (`CROP_DIRS` for other folders):
  the flagged pictures of the last screen at full size, before anything is drawn.
- The age bench, whenever heads, proportions or marks of age change, reads whole scenes (v0.50). Build each trial cast into its own folder
  (`TPDB_AGE50=M python build_cast.py <WORK>/age/out_M`), give each a library that starts as a copy of the last one minus the changed
  families, and build the picked pictures of the last screen again from their own records with it (`G.regenerate(lib, record, out)`:
  the same seed and the same forced set). Then `python tools/cycle/age_scenes.py prepare vision/isolation_v<TAG>/who <WORK>/maps/who_map.json
  <picks.json> O=scenes,probes M=<folder> ...` deals the pictures to readers, eight each, two of every cast and no picture
  twice, with the screen's own reader prompt, and `age_scenes.py tally <out> <map>` counts by `who_cmp.py`'s rule how each grown figure
  was called. The first arm is the last release's own pictures: it must show the fault the screen showed, or the bench measures nothing.
  The cut-out bench of v0.48 and v0.49 (`age_bench.py`, `age_tally.py`: strips of four small figures) sits at its ceiling and is kept
  only for what a reader names on a face.
- When the screen's fault is a reading of who does what to whom, bench it in the pictures that failed (v0.51, the game of catch). `tools/cycle/ws_build.py ARM pic,pic`
  builds the last screen's pictures again from their own records with a trial cast and, for one arm, a scene switch made to act at the record's own revision
  (`templates.CATCH51_REV`); `ws_prepare.py` deals the arms to readers with the screen's own prompt, the map kept outside the folder; `ws_tally.py catch` prints by arm
  every sentence on the event. The three are v0.51's own, with its picks, arms and paths written in: edit them. Give a reader one picture of a pair of people, or count
  by reader as well as by arm: a reader who has two pictures of the same people carries the reading from one to the other (Lessons, v0.51).
- `python tools/cycle/qcheck.py <doc.md> [folders]` looks up every quotation of a document in the readers' own files while it is being written.
- Write `vision/isolation_v<TAG>.md`: each case, what was tested, what the readers said (quotes), which variant wins.
  Make the winners the defaults, bump `BUILDER_VERSION` in `assets/cast/build_cast.py` if the cast changed, then
  `python build_cast.py out<TAG>`; copy `lib<PREV>` to `lib<TAG>` minus the changed families' files (they re-render on
  demand); copy `gallery<PREV>` to `gallery<TAG>`, delete the changed variants and re-render them with
  `render_set.py out<TAG> gallery<TAG> <list.json> 16`; validate with `cd assets && python validate_assets.py cast/gallery<TAG>`
  and move the `validation_report.json` it writes out of the folder.

### 3. Placement changes: a new placement revision

- `scenegen/scene.py`: bump `PLACEMENT_REV`, add a header comment for the new revision (what the readers saw, what the
  rule does), and gate every new rule on `PLACEMENT_REV >= N` so older records still rebuild. Per-template rules live in
  `scenegen/templates.py`, planner rules in `scenegen/planner.py`.
- Point `scenegen/library.py` (`CAST_DIR`, `LIB_DIR`) at `out<TAG>`/`lib<TAG>` and bump `GENERATOR_VERSION` in
  `scenegen/planner.py`.

### 4. Design tests (whole scenes)

`tools/cycle/design_tests.py <WORK>/t<TAG> [park23405,...]` builds the test scenes listed in its `jobs` (edit them:
each forces the changed templates among others). Copy the pictures to `vision/design_tests_v<TAG>/test_N.png`, give each
to a fresh reader with `tools/cycle/prompts/reader_template.txt` (one picture), and write
`vision/design_tests_v<TAG>.md`. When a reading shows a new problem, add a rule, rebuild that scene and read it again
(round 2).

### 5. Calibrate, then build the set

```bash
python tools/cycle/calib_wrap.py      # -> <WORK>/calibration<TAG>.json
python tools/cycle/calib_cmp.py $TPDB_WORK/calibration$PREV.json $TPDB_WORK/calibration$TAG.json   # what moved by 0.002 or more, the README's count
python tools/cycle/set_prior.py       # rewrites the PRIOR block in scenegen/planner.py; then `git diff scenegen/planner.py`: a prior on a rounding edge can
                                      # change on a move of 0.001 (Lessons, v0.54). New priors change the planner's draw on cells that do not hold the
                                      # templates they belong to, and the probes follow the set: decide first whether the release is like for like
                                      # (Lessons, v0.55)
cp $TPDB_WORK/calibration$TAG.json calibration.json
bash tools/cycle/build_set.sh         # showcase pass into scenes<TAG>, then searches for missing tier 1-3 cells
python tools/cycle/carry_over.py scenes scenes$TAG; python tools/cycle/carry_over.py probes probes$TAG   # INSTEAD of the showcase pass and the probe passes, in a
                                      # like-for-like release (v0.57): every record of the last release built again under the new revision from its own
                                      # regeneration data (SAME, DRAWN, MOVED, OTHER or FAILED in <OUT>/carry_over.json). The priors are left (run set_prior.py
                                      # on a copy of planner.py to say which would move); only the FAILED cells are searched for, and probes are added by
                                      # extra_probes.py for the templates that changed. An isomorph is built again from its source's new record
                                      # After it, still run probe_angle.py 2 and probes.py 3 (step 6) on the carried set: a cell that comes back OTHER, on a
                                      # new seed, can turn an animal to another angle (v0.63's tier-4 playground took one of the two side-on bird thieves)
python tools/cycle/items_same.py scenes scenes$TAG    # after a carry-over with a changed cast (v0.87): every picture whose scored items changed; say each
bash tools/cycle/t4_search.sh street <previous street base seed> 400000   # one per tier-4 cell still missing
python tools/cycle/yield_set.py 6 playground 6043 3 '<forced set as JSON>'   # does a forced set place and land in the band? (seconds)
python tools/cycle/forced_cell.py street 4 v047street 430752,447752        # a cell from a forced set, when the free search has failed
python tools/cycle/isos.py 0,1,2,3 isomorph_summary_a.json   # tier 2-3 isomorphs; ISO_X=1 or ISO_Y=1 try more seeds (edit GROUPS_X/Y)
python tools/cycle/iso_t4.py 6111,7111,8111,9111,10111      # the tier-4 isomorph
python tools/cycle/iso_t4_wide.py 164111,38111,94111,...    # when that finds none: only the pairs that can build (edit `pairs`), last release's seed first
python tools/cycle/merge_iso.py                             # the part summaries into scenes<TAG>/isomorph_summary.json, each entry checked
python tools/cycle/fix_summary.py                           # scenes<TAG>/showcase_summary.json written again from the records. Run it after a carry-over too:
                                                            # carry_over.py copies the last release's summary and rewrites only renamed rows (v0.64)
                                                            # After a carry-over merge_iso.py has no part summaries to merge: check the copied
                                                            # isomorph_summary.json against the records instead ($TPDB_WORK/v065/iso_refresh.py, v0.65)
TPDB_EDGE49=O python tools/cycle/iso_one.py T4_park_s728923 street 164111 $TPDB_WORK/iso_o   # one isomorph call with a switch off: is a new rule what stops a search?
```

- The previous release's base seeds are in its `scenes/showcase_summary.json` (`base_seed`). Try those first for tier 4.
- Exactly one picture per (setting, tier) and five isomorphs. If two searches both add a cell, move the extra out.
- Merge the isomorph summaries into `scenes<TAG>/isomorph_summary.json`, then edit `OPEN`, `FORCED` and `NOTES` in
  `tools/cycle/fix_summary.py` and run it. `FORCED` is the cells built from a forced set; each needs its reason in `NOTES`
  and its set, with the history, in `forced_cell.py`'s `SETS`.
- Look at every picture. Anything wrong: a new rule (record it in the revision's header comment and the README), then
  rebuild what it touches and check the other pictures still rebuild identically.

### 6. Probes, verification, library

```bash
python tools/cycle/probes.py 3          # probes<TAG>: every template in at least three screened pictures; must end "SHORT {}"
python tools/cycle/probes_fix.py NAME [seed]   # rebuild one probe with the same templates (SETTING=park to move it)
python tools/cycle/probe_angle.py 2     # every angle an animal template is drawn at in at least two screened pictures; must end "SHORT {}"
python tools/cycle/more_probes.py       # the templates probes.py gave up, forced in small groups (edit GROUPS and NEED_T); must end "SHORT {}"
python tools/cycle/extra_probes.py 51700 garden:square_wheel,sprinkler_package,rake park:square_wheel,fly_kite   # probes forced whatever the counts say: a carrier
                                        # the passes cannot count (the wheelbarrow, where three square wheels of four were bicycles)
python tools/cycle/verify_all.py scenes<TAG>   # every record rebuilt and compared; writes <WORK>/variants_used.json
python tools/cycle/verify_probes.py probes<TAG>      # (both take the folder: without it they verify nothing and print "0 identical")
python tools/cycle/prune_lib.py               # lib<TAG> keeps only the variants the set and probes use
cd assets && python validate_assets.py cast/lib<TAG>   # then move validation_report.json out of the library
python -m scenegen.combos --out combos.json
```

Look at every probe too. Then swap: `scenes -> scenes_v<PREV>`, `probes -> probes_v<PREV>`, `scenes<TAG> -> scenes`,
`probes<TAG> -> probes`.

### 7. The blind screen and the gate

```bash
python vision/prepare_screen.py scenes,probes vision/v<TAG>   # blind/pic_NN.png, keys.json, key_map.json
python tools/cycle/make_readers.py 11 --spread   # <WORK>/v<TAG>prompts/reader_1..11.txt (7-8 pictures each: pictures / 8, rounded up)
python tools/cycle/make_scorers.py 1-22,23-44,45-66,67-87   # scorer_a..d.txt and keys_a..d.json (four near-equal parts; no ranges gives three)
```

- With more than 99 pictures the blind names sort as text, so `make_readers.py` gives the second reader pictures 9, 10 and 100 to 105; scorers take ranges by number.
- From v0.68 `--spread` deals the pictures again before the prompts are written: with a fixed seed it swaps pictures between readers until no reader holds
  more than two pictures of one event, nor more than half of them; each reader keeps the number of pictures it would have had. Without it the deal goes by name.
- Then `python tools/cycle/deal_check.py` (from v0.67): it prints every event of which one reader holds more than half the pictures (and at least two). With
  `--spread` it prints none; if it prints one, deal again before the readers start, or say in the record that the event rests on that reader.
- Give each reader prompt, verbatim, to a fresh reader (a subagent with no other context); it writes
  `vision/v<TAG>/desc_pic_NN.md`. When a scorer's pictures are all described, give it its scorer prompt; it writes
  `scores_<a|b|c>.json` and `scores_summary_<a|b|c>.md`. Readers and scorers must never see the code, the keys (readers)
  or the pictures (scorers).
- From v0.57 the key lists the names an action item's figure may be called by (`names`, from `vision/prepare_screen.py`), and the scorer's prompt asks for a flag beside
  each score, `"call": "two"` (a score of 1 with another reading beside the target), `"near"` (a near word or a target partly said) or `null`; `strict_count.py` reads the
  flags from `scores.json` and no longer holds lists sorted by hand.
- Merge `scores_a/b/c.json` into `vision/v<TAG>/scores.json`, then `bash tools/cycle/summarize.sh` and
  `python vision/gate.py vision/v<TAG> scenes,probes`.
- Then the three counts beside the gate: `python tools/cycle/gate_yaw.py vision/v<TAG> scenes,probes` (the gate per template and angle, and the
  animal oddities by angle); `python tools/cycle/strict_count.py` (fill its two lists from the scorers' judgement calls first); and
  `python tools/cycle/who_called.py person.ana purple` for each grown figure (what the readers called it: a woman or a girl, a man or a boy), and
  `python tools/cycle/who_cmp.py` for the count of the four grown figures called young first, this screen beside the last by one rule.
- Write `vision/flaws_v<TAG>.md` (headline table, what the earlier list became, the gate table, the R rows and O rows for
  the next release), update `vision/limits.txt` (it fills the README's Known limits) and add the release's line to
  `vision/screen_prompts.md`.

### 8. Publish

- README: rewrite the fixed text of `tools/cycle/README.template.md`; copy
  `vision/readme_v0<PREV>_text.json` to `readme_v<TAG>_text.json` and rewrite its keys (intro, design, screen, redrawn,
  gate, inspection, calib, zip_mb); update the version strings in `vision/fill_readme.py`; run it.
- Showcase page: update `scenegen/site.py` (`PREV, CUR`, `REDRAWN_NOTES`, `WEAK_NOTES`, `SCREEN_NOTE`, `FIXES`; the next list is every
  template under 0.9 and, from v0.47, every one that fails the gate) and
  `scenegen/site_template.html` (version strings, the screens list `VS`, the intro paragraph), then
  `python -m scenegen.site --scenes scenes --gallery assets/cast/gallery<TAG> --old-gallery assets/cast/gallery<PREV> --combos combos.json --screen vision/screen_summary.json --out site<TAG>`.
  `site<TAG>/index.html` is a whole document with a doctype, which the publishing route requires (since v0.31; before that the old route put the skeleton round it).
  Publish to the page (https://claude.ai/artifact/6affEGUfuZyCQNoguG5dnL, slug `2d310fee-c012-4eea-b09a-cd0405c4c225`) through the `claude-artifacts` tools: read `guide` topic `pages` first, take
  `base_version` from `get_artifact`, then `publish_files` with `files` as `{as, path}` and `remove` for what is gone, for the files that `python tools/cycle/site_patch.py site<PREV> site<TAG>` lists. A publish changes only the files it names.
  To compare with what is live, use `list_files`. The live page from v0.30 and before differs from `git archive`'s `index.html` by that skeleton.
- Spec doc ("TPDB Difficulty Model Spec", https://claude.ai/artifact/3fdacwmfKaN4YRePWLrddF): two tabs since v0.48. The first,
  "Spec and current release", holds the spec, a paragraph that points to the second tab, the sections of the releases from v0.48 on,
  then "Open decisions" and "References". The second, "Release history, v0.5 to v0.47", holds the older sections and is close to the
  service's limit of 20,000 blocks a tab, so nothing is added to it. Add the new release's section to the first tab, after the last
  paragraph of the previous release's section and in the same shape, through the docs connector (`update` on that tab's body node,
  engine `prose`, an `insert` after that block). Its screen table has the last five screens only; the columns from v0.4 are in the
  table of the v0.47 section, in the history tab. The tools do not move blocks between tabs: a tab's content is sent inline, and
  `export` gives a tab back as markdown to check it against.
- `python tools/cycle/lf.py`, then `python3 package_release.py 0.XX --single` (it checks the zip file by file); set `zip_mb` in the text JSON to the size,
  refill the README and package again. Send the zip to Sam. Then write the release's records zip with `--records`
  ("Test records" above).
- GitHub (https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator-): the working folder is the clone. Work on a
  `v0.XX` branch; when the release is packaged, remove what the zip leaves out (`git rm` the previous `lib`, `out` and
  `gallery` folders; their files stay in history), squash onto `main` as one commit "TPDB v0.XX: scene generator, cast, set,
  probes, blind screens" with a short body, and push.

## Lessons

- Kill background jobs by PID (`ps | grep | awk | xargs kill`); `pkill -f <pattern>` can match and kill your own shell.
- Variant ids contain dots: strip the known suffix (`.mask.png`, `.json`, `.png`), never split on `.` (an early prune
  moved the whole library).
- Seed searches for one cell must stop when the cell exists (`search_open.py` does); otherwise two searches add two.
- Long jobs: run them in the background with a long timeout and check their logs; a tier-4 street search can need dozens
  of seeds of up to 40 casts each.
- A rule that changes where events go changes what the planner picks for every seed, so pictures from the last release
  rarely come back; the tier-4 cells sometimes do, on their old seed.
- Readers report oddities freely; a fix for one picture's reading must be read again in a whole scene before the set is
  built, and the scores are at the ceiling, so the screen is a filter for illegible drawing, not a measure of difficulty.
- Parallel bench runs need an output folder each: `isolation_bench.py` writes `<OUT>/_scenes/<name>.png`, the same seed gives
  the same name, and two runs into one folder crop each other's pictures. Look at every crop before giving it to a reader.
- Exact rebuilds depend on Pillow (`requirements.txt` pins it): Pillow 13 resamples RGBA differently from 12, and every
  embedded asset changes. A different cairo moves a few pixels by one level and leaves the SVG identical.
- Look at a new drawing yourself before spending readers on it; two of the first v0.24 candidates did not survive that. But trust the
  reading over the eye: the seesaw riders that looked best on the v0.24 bench read worst.
- Run two things in one message only if the second does not depend on the first: a broken `set_prior.py` and the set build went out
  together, and the build ran on stale priors. Stopping a background job can leave its children running on Windows, and a job that can't
  be stopped can be waited out: then delete what it wrote.
- `wave` needs someone to wave at, so it cannot be probed alone; force it with other events.
- `package_release.py` says nothing and keeps the old zip if one exists: delete it first, and check for "VERIFY OK". RUNBOOK.md ships in
  the zip, so edit it before the last packaging. Then extract the zip to a clean folder and rebuild a few records from there.
- The tier-4 searches take far less than hours on 12 threads: run one per cell side by side, then several per cell for the slow ones.
- Compare the oddity row with care: scorers differ in how much they log (`vision/flaws_v024.md`). The readers' remarks can be counted
  directly from `desc_pic_NN.md`, and a control reader on the previous release's pictures tells readers from pictures.
- From v0.25 the scorer prompt caps "unintended" at three per picture, so the logged row no longer compares across that line, and
  `summarize_screen.py` records the remarks row for every screen. Use `--add` (`summarize.sh` does), which keeps the earlier screens.
- When an object reads as something thin or small, look first at which way it faces: the bag and the roller both showed their narrow edge
  to a figure in profile, and turning them did what no amount of redrawing had.
- A template this release did not touch can still fall under the gate. Read what the readers wrote, and weigh it against the retest's
  five templates of variance, before calling it a regression or noise.
- Before packaging, run `python tools/cycle/check_quotes.py`: it looks for every quotation in the new prose in what the readers and
  scorers wrote. Then check each count against its file too, without `head` or a remembered number: v0.25's first draft said "5 in six"
  for three in six and two in seven, and took a count from the v0.24 screen as its own.
- Write Python patches with the Write tool, not a heredoc, which turned `\n` into real newlines. Keep a release's patches in `tpdb_work/`.
- A count of what readers wrote needs its negatives taken out. The remarks counter took "Nothing is floating ..." bullets for remarks, and a published
  11% rise was 5%. When a counter is fixed, recount every screen, say what the published figures were, and recheck anything derived from them (the v0.24 control went from 15% to 18%).
- A bench that reads one thing alone does not read it against its neighbours in the library. The fan of bristles was chosen with one reader's "broom or rake" on the
  table, and the heap of leaves gave it `rake`'s other cue: the screen's one misread. When a redraw adds a cue, read it beside the template that already has that cue.
- Writes to the exFAT drive fail now and then with `OSError 22`, and the file is intact: `tpdb_work/psub.py` retries.
- The tier-4 isomorph can take hundreds of tries (676 in v0.26): run several seed lists side by side from the start. `iso_t4.py` stops each as soon as one exists.
  Two lists can finish together: keep the one in `isomorph_summary.json` and move the other out.
- When a tier-4 cell has not come after a dozen seeds, force a template set that placed in an earlier release before running more (`forced` in `build_one`; the record keeps it, so it rebuilds exactly).
  Forced, the v0.24, v0.25 and v0.26 playground sets each placed within seconds where 219 free seeds had placed nothing: the difficulty is in the sets the planner draws, not the room. Say so in `fix_summary.py`.
  v0.32's street went the same way: 39 free seeds failed under revision 30, and v0.31's set, forced on v0.31's seed, placed in 12 s. Run two or three forced lists beside the free
  search (`tools/cycle/forced_cell.py`, from v0.47; v0.32's was a scratch file); they can finish together, so move the extras out and keep the one whose picture reads best.
- A pose set at render time is overwritten when the renderer re-evaluates the action. To change a pose for one view, bake a twin action (`__p`, `Poser.build`), and let `render_assets.py` choose it.
- Parallel runs may render into one library. `Library.ensure` now renders aside into `.render_<pid>` and moves the files in with the manifest last; before that, two runs left "image file is truncated".
- Look closely at crops before drawing anything: the walkers' feet did point the right way, the hose did reach the fist, and what was wrong (the eye on the head's outline) was on nobody's list.
- When a release's helper scripts are made from the last release's by substitution, replace the bare version too (`0.32` as well as `v0.32` and `032`):
  v0.32's packaging script first called `package_release.py 0.31`, and only the packager's refusal to overwrite `tpdb_v0.31.zip` caught it. Grep the new scripts for the old number.
- Read the validator's last line every release. v0.31's library passed 338 of 350, the 12 split riders failing on their names alone, and no one wrote it down; v0.32 found it,
  widened the schema to the `~` suffix, and then found six pieces failing the ground rule that a far leg alone cannot meet. Either is a check that has stopped checking.
- When the gate's one failure is on a picture that came back identical, read the retest before redrawing. Two releases running (`jump` in v0.31, `blocked_hose` in v0.32) the
  failure was the retest's moves downward, on a picture whose items had full marks the time before. Bench it if the readers' words point at the drawing; otherwise watch.
- A bench win can fail to show in whole pictures. Shorter legs took the bench from eight remarks to three, on four cut-outs a side, and did not move the screen. `python vision/remark_topics.py vision/v<PREV> vision/v<TAG>` compares what two screens remark on, roughly; read the hits.
- `package_release.py` keeps a zip that is already there, so delete `tpdb_v<this release>.zip` to rebuild it, after looking at it, and never with a pattern. Earlier zips stay.
- Other apps can hold most of the memory (15 GB here): eight side-by-side runs ran Blender and cairo out of memory ("render failed", `MemoryError`). Keep it to about five, and fewer while a library is still filling. When a run dies of it, look at what else stopped, and rerun.
- To find out why something will not place, take the search's own filters off. Twelve rounds of testing one change at a time on the tier-4 playground told nothing, because each failure named whichever template came last. What told it was to try 226 random sets with `require_band=False`, keep the records of the five that placed, and read what they had in common, including their features and their content counts (`tools/cycle/try_sets.py`). Then the cause was a loop: short of the tier's things, plans went back for the fixtures that took the ground.
- Three rules that each do nothing can do it together. Test them singly and together, on the same seeds, and say which you did: `TIER4_MUST`, `TIER4_NO_SCENERY` and the railing's limit placed 0, 0 and 0 of 12, and 2 of 12 together. Say too when a picture's seed came from such a test.
- A fix can move a reading it was not aimed at. Shadows from the footprint took the remarks away, and the sleeping dog, not otherwise changed, fell under the gate, perhaps because a wide oval had been saying "lying down". When a template you did not draw falls, look at what you drew round it, then at whether the readers' words differ at all: on `ducks_bread` they did not, and the scorers did.
- A shadow drawn at the ground point can vanish under a body that reaches below it. Look at a whole sheet of poses, not one, before spending readers. The same look stopped a ball with two bands that looked like a target.
- `probes.py` tries templates in crowded groups, the garden first, and gives up after three failures. When it ends SHORT, force the short ones in small groups in a setting that suits them, with `build_one(..., forced=..., require_band=False)`, and mark each record `"probe": true`.
- After the set is built, any later change to shared drawing means rebuilding every record, not only new ones: `tools/cycle/rebuild_set.py` does it in place, the pictures before the isomorphs that read them. Refresh `isomorph_summary.json` from the records afterwards, and run `fix_summary.py` before the folder swap, as it reads `scenes<TAG>`.
- A rule can have a cliff. The ladder's margin from a lamp at 240 or 200 units placed none of 8 seeds, in every combination tried, and at 160 it placed 7 or 8. Try a new rule on a few seeds at several values before the set, not after a search has failed.
- Count what a drawing costs in placement as well as what it buys in reading. The trip's long box took its meaning item from 0.75 to 1.00, and the tier-4 cells from 80 failed seeds to 166, the trip being what those failures name most. And look at where the pictures that passed came from: its five were all street pictures.
- A full gate is not the end of the reading. v0.20 and v0.23 also read 64 of 64, and the next screens read 61 and 63. Read what full marks rest on: the unsure sections, and any rule a scorer writes down (v0.29's scorer c listed 18 hedged credits). Compare it with how the last screen's scorers marked the same kind of sentence before saying the drawing did it or the scorers did.
- A hit in `remark_topics.py` is not yet a remark on the topic: v0.29's "hose's bulge" held a skirt that bulges, and "feet overlapping" a bird on a lamp. Read the hits before writing a row, and check a superlative against every earlier `gate.json` before writing it.
- A figure's prop and a drawn line need a joint, and a joint is a drawing like any other. The hose in the fist belongs to the figure and the hose on the ground to the scene. A butt-capped piece over the join hid the gap and read as a sleeve, in one picture of three. It went from the bench to the set unread on its own, and that is why the screen found it. Give the last change a bench round too.
- A bench can test a thing and find nothing. The lifted heel, read two ways, had nothing to choose between them, and keeping it saved re-rendering every walker. Write that down as a result.
- Do not chain `;` after a command that can fail with `OSError 22` on this drive: `tpdb_work/psub.py` for patches, which retries and is safe to re-run, and `cd ... || exit 1` in scripts. One patch stopped midway and the commands after it ran from the wrong folder.
- Count again before writing "all" or "two of four". Three counts in this release's bench and design notes were wrong on first writing, and one reached a status message: the trip is in three of six design tests, not four. Recount from the files, by script where you can.
- A release that changes little leaves most of the set identical to the pixel, and then the screen is a retest as well. Compare with `git`-free hashes (`tpdb_work/retest30.py` did it): v0.30's 19 identical pictures gave 223 of 230 items the same, and showed a half mark and a keyword row to be noise. Do this whenever pictures come back, and do not read a move on such a picture as anything but the readers.
- A test with `require_band=False` does not test the search. Forced that way, every width of the box placed 40 of 40 and 24 of 24, and that says nothing about what fails with the band on. It told me that only after the run.
- Look at a release's scripts before running them, above all one that deletes. A `sed` from `t028` to `t029` turned `out028` into `out029`, and `finish_tree` would have removed this release's cast. The script now checks the folders it keeps. Likewise a patch that matches a line by a substring can land on a longer line with more indent: anchor it on the newline.
- A side test running beside a build shares its library. A variant rendered on demand by two runs at once kept one run's image and the other's manifest, and validation caught `sha256 mismatch` on one goat. The picture was right and only the hash stale. Validate after pruning, as the runbook says, and read a failure there before going on.
- A bench's switches need setting for the new names as well as the new drawings: the flags in `isolation_bench.py` go by name prefix, and new cases took the old obstacle and the old duck. A mirrored figure swaps its hands' anchors, so choose a fist by what it is near. Look at every crop before spending readers: that caught all three.
- "A larger job" is a claim, so price it. A rider cut in two was left in v0.27 for being one, and stayed on the list for four releases. It took a mask by bone weights at render time, a pose name with `~near` or `~far` and no change to the cast. Frame the camera before cutting, so that the pieces register.
- A fix can have two halves, and either alone reads as nothing. Drawing the far leg behind the plank read no better, and raising the riders read worse in v0.24. Together the children sit on the plank. And look at what an old decision rested on: v0.24's rested on one cut-out each.
- What a figure draws that is not an object goes in with role `background`. As `setting`, the far leg entered the object count and the final checks, every layout failed, and a bench's forty-seed loop ran for eleven minutes saying nothing. When a bench case runs long, dump the stack (`tpdb_work/dbg31.py`, `faulthandler`) and do not wait.
- Moving a thing off one neighbour can land it on another. The reel, 24 units off the flower bed, "overlaps the step slightly". Read the second neighbour too.
- Look at a file's keys before merging it. `isomorph_summary.json` is keyed `A` and `B`, and a merge by `name` kept the first file and dropped the tier-4 entry, without a word. Print what came out, and count it.
- Stop when a remark has outlived every drawing. "Stiff" has been said of every hose held at the waist since v0.25 and costs no marks, and a seventh curve would not end it. Say so, and take it off the list.
  The seesaw man went the same way in v0.32: turned away, or both legs behind the plank, and every reader of each still doubted his seat (legs out was set aside on looking).
- A remark can be about the thing next to it. "Hovering slightly" was said of the girl raised onto the plank, and lowering her found nothing on the bench; what
  the readers said instead, 7 times in 15, was that her fists sat above the handle, which the raise had left where it was. Raising the handle with her ended it. Read
  every line a cut-out draws, not only the ones about the case.
- A bench's switches are module values, and one process runs many cases. `isolation_bench.py` set each by name prefix with a default for names that matched none,
  and many defaults were older drawings, so new cases would have drawn v0.30's seesaw. It now restores the release's value of every switch before each case.
  When adding a switch, check what a case that does not name it gets. And never cut the old cases to make room: the v0.32 patch first dropped every case since v0.23.
- A bench case's name must be new. v0.32 named three cases `ridO_1` to `_3`, as v0.31 had, and when v0.31's cases were put back further down the dict, the
  later entries won without a word: the file as committed ran v0.31's cases under v0.32's names. v0.33 renamed v0.31's (`ridO31_1` to `_3`), and the bench
  now refuses a name used twice. Look at a round's cut-outs before trusting its write-up: v0.32's round 1 had run before the cases were put back, and its
  pictures were v0.32's own.
- A template's exclusive tags are claims, not features. Revision 31 asked whether the wind was drawn by asking whether any template claimed `wind`,
  and the kite, a thing stuck in a tree, the storm pointer and the floating box claim it only to keep away from the wind template; so it also kept a hose
  out of pictures with no wind. To ask what is drawn, ask for the template that draws it (`templates._windy`, revision 32), and keep the old test for the
  old revision so its records rebuild.
- When readers take a figure for someone else, try the head before the clothes. The woman in yellow, seated, was "a child" and "a boy"; a dress drawn
  across her lap changed none of it, and long hair changed every reading.
- A second reading can be a reason, not an aim. The storm pointer's washing was kept out of her cone in v0.34, and a reader still offered it, "to bring it in":
  what the rain will soak, not what the arm points at. Before widening a rule, read why the reader gave the other thing.
- One reader can empty a row. v0.34's ninth reader named nothing in the sky, and seven of the screen's eleven items under full marks are its clouds.
  Look at who wrote a run of misses before taking it for the pictures.
- A change can undo an old fix next to it. v0.35 widened the swing frame on both sides for the swung seat, and the first design test found its leg on
  the path, which v0.15 had moved it off. Before widening or moving a setting element, read the comments on it and on what stands beside it.
- Change a shared setting element from the template that needs it. Drawn wider for every swing set, the frame left an empty seat off the middle of its
  beam and moved the tier-4 garden round it; redrawn by the swing template when it swings a child (`settings.swing_frame`), the set came back identical.
- A figure turned in the picture must be turned in every check too: its box, its anchors and its mask (`library.Placed.rot`; `compose.asset_mask`
  draws a turned figure through its SVG). Keep the unturned path byte for byte, so older records rebuild.
- A spec is not a drawing. The grandfather's spec has given him a moustache since the cast's first build, and no render ever showed it: every expression
  hides each face part it does not name (`face.py`), and none named it. Before reasoning from what a character is meant to wear, look at a render of it.
- A cue that reads in one pose can misread in another. The bold moustache said the grandfather's age under the bucket, at three-quarters, and in profile
  stood out from his face like "something held in his mouth"; read a cast change in every view the character is drawn in, the profiles above all.
- A rule about a drawn thing must measure the drawing. Revision 34 kept the gate's knob 16 px off a box drawn round the face's eyes and mouth; the sweeper it
  was written for stands in profile, his face turned from the gate, and the back of his hair still covered the knob, 8 px past the box. His picture came back
  identical and read as a bun a third time. Rebuild the picture that asked for a rule, and look at it, before the design tests.
- Taking a thing out of a picture moves what is left. With the washing off the line, the storm pointer placed beside the fork sweeper and stood on his
  dustpan, which no rule keeps feet off. Look at every picture a rule changed, not only at the thing the rule is about.
- A cue added for one reading can outlive its need. The stuck rider's kick arcs went in at v0.16, when readers of her without them saw nothing wrong; by
  v0.32 she called out and held a raised handle, the arcs drew "hovering slightly above the plank", and without them every bench reader had her stuck.
  Bench the cue's absence as a case of its own.
- A gate written in a class body (`sky = "clear" if PLACEMENT_REV >= 30 else None`) is read when the module is imported, not when a record is rebuilt, so it changes
  what an older revision's records rebuild into: two of three v0.31 records did not rebuild under v0.32's code, a hose under storm clouds and a street with a
  watering can under a clear sky (its planner samples sets under both skies); with the watering templates' sky put back, the street rebuilt identical to the pixel. Records rebuild
  exactly with their own release's package, which is what the standing rule promises. A rule that must leave old records alone goes in `place()` or `feasible()`.
- Rebuilding the picture a rule is for shows what the rule moves as well as whether it works. v0.37 rebuilt v0.36's picture 63 with the knob and dustpan rules
  alone, and the storm pointer, off the dustpan, now pointed up through the left post of the empty line, which no reader had yet been shown. The line came out
  of her garden before any reader saw the picture (`tpdb_work/rb37_73.py` rebuilds a probe from its record's own `regen`).
- Read the comment on a thing before leaving it half drawn. Revision 34 left the washing line empty under a storm pointer, and the planner, where it hangs washing
  on every line it draws, says why: "an empty line reads as a bare wire". The reader of her picture offered the empty line as what she pointed
  at. Revision 19 also shows the way out: it drops the line, posts and all, in the planner (revision 35 does the same for the storm pointer).
- A filler slot at the picture's edge is moved in by revision 15 until it shows whole, so where it is drawn is not where the slot says. The street's spare crate,
  set at x 1560, was drawn 30 px further in, its lid at the foot of the fruit stall's leg. Look at where a filler is drawn (its element's `bbox` in the record) before moving it.
- Before drawing a new thing, look for one already drawn. The garden has had a laundry basket since v0.4, a filler no v0.37 picture drew, and older readers had
  named it at once; v0.38's fix for the washing was that basket set at the hanger's feet. `grep` the readers' descriptions for the thing a reading lacks, too:
  "there is no laundry basket to show which" had been written in three screens.
- A second cue can tell a story of its own. The drops said the shirt was wet, and so being hung out; under it, the basket's clothes with no drop on them read dry,
  and a design test read "the dry laundry may be about to get wet". The fix was to make the story whole (everything on the line and in the basket wet), not to
  move the basket: kept from under the shirt, it had room only where the planter kneels, and the washing and a planter placed 3 of 12 where they had placed 12.
  Price a move in placement before taking it (`tpdb_work/bcost38.py` runs a forced set on twelve seeds with a switch either way).
- Trace a placement over all its tries. `build_one` tries several seeds, and the first can fail on its cast before reaching the rule (the first trace of the basket
  saw a woman too short to reach the line and nothing else); `max_tries=1` traced the wrong thing.
- A planner rule changes more than the pictures it is about. A plan re-picked in one try moves the rest of that seed's plans, and a plan changed in one try
  changes the template usage the next try plans with: keeping a perched bird from a storm pointer, re-picked, cost two set cells that show neither, and
  dropped from the plan in every setting it still cost one. Write the rule where it must fire (the garden, for the fence), and rebuild every record of the set
  before building on it (`verify_all.py` on a copy of the folder).
- A clean screen can rest on its scorers. v0.38's two scorers listed 23 full marks given to readings the reader hedged; halved, 58 of 64 templates passed, not
  64. Count them (`tpdb_work/strict38.py`) and check them against the last screen's scorers on the identical pictures before calling a template fixed.
- A clamp on a baked mesh acts on the rest pose, not the picture. The hoodie's hem was flattened below the waist, and at rest an adult's wrists hang at 0.785,
  under the hem: every long sleeve was cut off at the hem's height, and the kicker's hands floated. The people sheet had it too, unseen. Before clamping, list
  what lies past the clamp at rest (`flatten_below(..., spare=...)` keeps the vertices weighted to the named bones), and look at each bench crop at full size.
- Bench a whole cast round as two: v0.38's cast against every switch on, two cut-outs to a reader, then the losers taken back and read once more on the same
  seeds. A switch can lose for its neighbour: the belt band read as "a hoop or rubber ring" because the tucked tee above it was narrower than the waistband,
  and with the tee untucked v0.38's belt drew nothing. Twenty-two readers read round 1 in about a minute each, side by side.
- A colour edge on an animal is a line readers cut along. White legs under a brown goat read as "a sack or saddle blanket draped over a white animal"; brown
  legs moved the edge to the neck, and the white head became "a separate white ball or egg with horns", the name going from goat to "goat, antelope or deer".
  Put a coat's edge where the animal's own parts would carry it (a face blaze on a head of the body's colour, socks below the knee), and read it at 45 and 135,
  where the neck hides.
- An angle in a table is not an angle drawn: count what places. Revision 37 drew the dog walked on a lead at 45 half the time, and at 45 the lead from the
  walker's hand crossed the dog's back at every spot (1893 lead curves in 12 probes, none clear), so every such try failed and the planner moved on, and the
  set and probes held the walk only at 90. The probes stratified by angle (`tpdb_work/probe_angle39.py`) found it. Before the screen, count each
  (template, angle) in the records; one that never places is dropped by drawing it at another angle with the draw kept (`templates.UNPLACED`), so the records
  that drew the other angles rebuild as they were.
- A bench cast rebuilt in part is two casts. v0.40's first N cast was built, then the reach was redrawn and three people rebuilt, and the bench's
  windy-hat cut-outs of Ana still had the first reach, across her face. After any pose change, build the bench cast whole again, and run every case
  of it again into a fresh library.
- `render_set.py` skips a variant whose files exist. A library or gallery carried from the last release keeps its old renders of a redrawn pose
  unless those files are deleted first (v0.40's goat graze came through unchanged, by an anchored pattern that matched nothing). After rendering,
  compare a file of each redrawn variant against the last release's.
- A reader can describe the wrong picture. v0.40's reader 7 wrote picture 56's park under picture 55's name, and the scorer found it: eleven items of 15 at
  0, and the next description saying the two "look identical". Check the blind files are distinct (they were), set the wrong description aside, and read the
  picture again with a fresh reader and score it with a fresh scorer, each with the screen's own prompt cut to the one picture; drop any oddity the mix-up
  left on its neighbour.
- A pose's head aims a check. v0.41's leaning begging dog, its head tipped up 18 or 20 degrees, placed on none of 40 street seeds at 45, where v0.40's placed on the
  first: its gaze ray (`library.looks_at`) passed under the eater's food. Run every new pose's cases at every angle its template draws before the readers, and when
  one fails every seed, count which check says no (wrap `Scene.gaze_ok` and `Scene.fits` and count their answers) instead of reading the failure's last line.
- Read what every variant on the bench shares, the old one too. Round 1 of v0.41 read two new begs beside v0.40's, and the remark on all of them was the forelegs
  held out level, "like stiff rods", which neither new drawing touched. Round 2 folded the forelegs on v0.40's body and won; a choice among the round-1 variants
  would have taken a lean that bought nothing.
- A remark can go as it came. The heaps' brown leaves under green trees drew remarks in five v0.40 pictures and in none of v0.41's 93, with the heap unchanged, and
  the bench's v0.40 cases drew none either; the bench's turning trees drew fruit. Before redrawing for a remark, count it on the pictures that came back unchanged,
  and bench the old drawing beside the new.
- `isolation_bench.py` runs every case when it is given none. v0.42's first bench script picked its cases with `re.findall` on a pattern with groups, which returns
  tuples; the picker failed, the lists came back empty, and four runs set off through every case since v0.23 before they were stopped. A script that starts the
  bench now refuses an empty list (`tpdb_work/bench42_run.sh`).
- Read what a count counts before acting on it. `probes.py` ended `SHORT {'windy_hat': 1}`, the number of pictures it had, and it was read as one short: one probe
  was added where two were needed, and the screen started with `windy_hat` in two pictures.
- A rule made after the screen moves more than its target. Keeping the square wheel off the stall changed one isomorph, and with it went the fourth picture of
  `about_to_trip`, which then fell under the gate, and the third of `balloon` and `wave`. After such a rule, rebuild, count every template's pictures again, and
  replace what the change took before reading the changed picture again.
- Run the validator on a bench winner's renders before choosing it. The begging dog's rump, lower than v0.41's, failed the ground check after the bench, and the pose
  went into the set 4 cm higher than the readers had read it.
- A bench crop must show the thing at a size a reader can judge. Round 1 cut the dogs at 45 out with their whole template, the hose and the man, and nothing was said
  of their chests or legs either way; round 2 cut out the dog alone (`crop` on its element). And a redraw can trade one remark for another: the reading dog's
  shorter trunk took the "person" away and left its paper "standing upright on its own", the paws reaching less of it. When a pose changes, look at what it holds.
- A bench win can lose in whole pictures, and the cut-out is why. The reading dog lying over a paper on the ground read as reading in three of three cut-outs and in
  both design tests, and in the screen, small among other events, as a dog "lying on an open newspaper", pawing at it or tearing it, in all five pictures, with the
  screen's one misread. Read a pose that changes what a thing is doing in whole pictures before choosing it, at the size the set draws it, and a thing laid flat under
  an animal as something it may lie on.
- A head's pitch on a tipped trunk is not the angle it shows. On the begging dog's upright trunk, head pitches of 38, 22 and 12 drew nearly the same nose; only 0
  lowered it. And the lowered head placed on none of 12 seeds at 45, the gaze check counting 2772 refusals and no pass in four: at three-quarters it faced the
  viewer. Look at the renders of every value before tuning, and price the pose at every angle its template draws (`tpdb_work/place43.py` counts each check's answers).
- A rule priced in two settings can still fail in a third, or seem to. The stalking cat in profile with a gap before its bird placed 12 of 12 in the garden and the
  park, and the tier-3 playground then failed 13 base seeds, most failures naming the cat; priced in the playground's own sets, the rule changed nothing, and two
  fresh seed lists placed the cell at once. Price a rule in every setting its template draws, and read a failure log's last template as a symptom.
- A stopped job can leave a render folder in the release library. The calibration stopped by PID left `.render_6572` in `lib043`, and `prune_lib.py` reported it
  as `UNKNOWN`. Read the prune's report, look inside such a folder, and delete it before the library is validated and packaged.
- `psub.sub` cannot delete: it skips a pair whose replacement is already in the file, and a deletion's replacement is always inside the text it replaces. Delete
  with a plain replace, or keep a word of context that changes.
- A rule written for one clash can make another. The props' colour rule (`TPDB_PROP44`) turned a pink scoop cream wherever pink was near a garment's hue: pale on pale
  skin, the man in red's cone tip read as "a moustache or a chocolate smear" in two design tests, and the girl in pink's ice cream as "something small and white" in
  the screen. Check a recoloured prop against the skin and the face it sits by, and read it where the rule fires, not only where it fixes.
- A post-screen fix is a guess until it is read. The scoop put back to pink, the three pictures rebuilt and read again did no better (two half marks and a misread,
  where the first read gave three half marks): the cone was too small, not the wrong colour. Before fixing after a screen, ask what else the misreads share (here one
  child, one pose, at one size), and when the re-read comes back, report it as it is.
- Measure what a pose leaves room for before writing the scene's part of it. The reading dog's paws raised to chest height stood 126 render px above the ground (0.472
  scene px a render px at sz 1), room for a paper 0.73 times v0.42's, so the paper placed on no seed; at eye level the tan dog's left room for 1.1, the white dog's for
  0.83. Read the anchors of the render (`paw_FL`, `paw_FR`) against the ground point first. And fold every fit check into the size loop: the tilt, checked after the
  loop had chosen a size, refused every spot.
- A switch the bench sets at run time is invisible to anything read at import. A template's `exclusive` is a class attribute the planner reads, and an exclusive that
  depends on a switch must be computed when the planner asks (`templates._Ex44`, a descriptor), or the bench plans with the release's value.
- `G.regenerate` writes a probe's record without its `probe` flag, which `probes.py` adds; `summarize_screen.py` then counts the probe as a set picture (24 pictures, 317
  items, where the set is 21 and 286). After regenerating a probe, put `"probe": true` back, in its place and in the generator's format (`indent=1`, no final newline),
  and verify. And `isos.py`'s alternative lists (`ISO_X`, `ISO_Y`) are one group each, which stops at its first success: to search one source alone, call
  `build_isomorph` for it (`tpdb_work/iso44b.py`).
- Readers say what they see, and seldom what is missing. v0.45's list came half from `flaws_v044.md` and half from four reviewers who were shown v0.44's pictures and
  cut-outs and asked what was wrong with the drawing, each with a share of its own (`tpdb_work/review45/`). They named what the readers had not: a duck standing on the
  water, a picnic with no food, a hose inspector looking away from the viewer (a sign error in v0.44's pose), a box the fence's colour. Take what two or more name.
- An oddity two readers name unprompted is a work item, not a watch item. v0.44's readers twice called the reading dog's paper "floating"; it "looked fine" to the builder
  in four pictures and was left on the watch list, and in v0.45 one reader's paper "up in the air" was a misread and failed the gate at the first count.
- A scored thing drawn behind a figure may lose at most 20% of its area. The fix drew the paper under the dog's paws: at 20 and 10 px the paws hid 25% and the garden
  isomorph could not be built; at 12 and 6 they hide 17 to 18%. A record's box, occlusion and salience come from the rendering, so before calling a change "drawing only",
  run `finalize`'s checks on every picture it touches and calibrate the one template with the switch off and on (`calibrate.py --only`); if the numbers are the shipped
  ones, the calibration and the priors stand.
- Regenerate over the files after a post-screen fix (`G.regenerate`), a form A before its isomorph, then verify all records.
- A re-read rolls every item of its picture again. Of the 66 items in three pictures that the fix did not touch, 64 scored the same and two went down: picture 42's
  thief bird, full marks at the first read and two half marks at the second on nearly the same words, which took its profile row under 0.9. The second scores stand;
  report both counts, and keep the first descriptions and scores (`vision/v045/first/`).
- A prior moved after the set is built can cost cells. A late rule (`WOOD45`, the lost balloon's string above the garden fence) moved one prior by 0.02, which shifts
  `choose`'s weights: the tier-3 garden's base seed gave other templates and the tier-4 playground's seed failed, with the next 14. Settle every rule that moves a scored
  thing before the calibration the set is built from, and run `verify_all.py` straight after any `set_prior.py`.
- Test a furniture rule in every setting that has such furniture. The lost balloon's string was kept off the playground's railing after a design test (`RAIL45`), and
  lay on the garden's wooden fence in two set pictures until `WOOD45`; `settings.py` already carried the lesson for the older placement (`balloon_max_y`).
- Check the casting pools (`scenegen/combos.py`, `POOLS`) before forcing a rule on a combination: design test 4 asked for a child's ice cream beside a lost balloon and
  a slide, and the cast has two children.
- No outlines on fine shapes. The bird table's tuft drawn as thin outlined blades was a ring of black spikes; filled blades without outlines on a low mound read as
  "a tuft of grass".
- `scenes/` and `probes/` hold list-shaped JSON beside the records (the summaries): a script that globs `*.json` skips what is not a dict. A score can be the string
  `"misread"`. And `probes.py`'s `SHORT` is a count of pictures per template: 0 means the template has none at all.
- A soft warning that jumps is a finding. v0.46's first validator run passed every record, and 374 of the library's 386 carried the palette warning where
  v0.45's had 83 of 382. The colour off the palette was the line's own: Line Art's strokes were lit by the lamp and had come out at (28, 28, 34) for the
  palette's (38, 38, 46) in every release since Line Art came in, and a thin line hid it. Before calling a warning noise, measure which colour it is about.
- When a heavier line closes over a small feature, give the feature a thin edge of its own; do not take its edge away. v0.46's inner line closed over the
  line mouth ("a dark smudge"). The mouth with no edge, thickened to be seen, was the one shape in a figure with no dark edge, and a reviewer read it as
  "a cut or blood". The coloured line at v0.45's width riding on a wider dark line of its own, both kept out of Line Art, ended that reading.
- A crop that cuts a thing off what it is tied to changes what it is. Both reviewers of the woman walking the dog read the lead, which the figure's crop
  cut off from the dog, as "a thin red stick (a cane)". Cut a figure with everything it holds or is tied to, to the far end.
- When reviewers disagree about a length, take it from the model. Of one neck in one pose, one wrote "too long and too thin" and another "a little too
  thick and slightly long"; the model's own numbers said the neck that shows had gone from 8.2 cm to 3.9 cm. Report both, and do not redraw for a
  remark that the old drawing and the new one both get.
- A round folder holds only what a reviewer may see. From v0.46's round 4 the map of which picture is which lies outside the folder until the reviews
  are in (`FIG_MAP`), the prompt says not to list the folder, and the draw of "a" and "b" is balanced (`FIG_BALANCE`): round 3's coin had put v0.45's
  drawing first in eight pairs of twelve.
- `render_set.py` skips a record that is there. After part of a cast is built again, move those families' records aside by exact names before
  rendering (`tpdb_work/v046/aside_people.py`), in the library, the gallery and the bench's library alike, or the folder is two casts. Blender also
  leaves a `.blend1` beside a cast file it saves over: look for them and remove them by name before packaging.
- Study one figure before changing a cast. v0.47 drew `person.mei` at eight yaws and in a dozen poses, gave the sheets to three fresh reviewers, then
  the whole cast and the animals to four more, and listed a point only when two or more of them named it. Each fix went behind a switch of its own
  (`TPDB_<NAME>47`, whose "O" is the release before's drawing), so that the old drawing and the new could go to a reviewer as a pair.
- Measure a posed surface before redrawing it (`tpdb_work/v047/dbg_pose.py` slices one). The belly was a dent: as a leaf node inside its parent's radius it
  gave the hull only a flat end, and the shirt's front lay 3 cm inside its back. The seated skirt reached forward to 0.176 where the knee was at 0.28, so
  a reviewer saw "knees pasted on top of the skirt". Neither showed in the code; both showed in a slice.
- A shell over a body (a vest, a cardigan, a coat's markings) rides on its host's finished surface (`core.shell_over`, `TPDB_SHELL47`). Bent by weights of
  its own it is another surface wherever a joint bends far, and the top came through the cardigan at the elbows. Bind it lying on the surface and move
  it out afterwards (bound a centimetre off, vertices at the trunk's side took the inside of the arm as their nearest face); bind to a hidden
  triangulated copy smoothed to the shell's own level; and keep the rim smaller than the clearance, or Line Art draws the inner edge dashed.
- A thing that is part of a figure's own drawing is measured as a part of its host. The reading dog's newspaper is an object of the pose
  (`PROP_sit_read_*`, in `rig.pose_props`); in a scene it is an element with `part_of` and `mask_svg` that draws nothing, and `compose.measure` takes its
  mask inside the host's. A new manifest field needs its line in `assets/asset_manifest.schema.json` before the validator runs.
- A new pose changes what an old placement rule draws. After a pose a template uses is redrawn, measure that template's yield again in every setting
  before anything else (`tools/cycle/yield_set.py` with a set of one template and `BAND=0`: nothing is saved, so it answers in seconds).
- A rule that draws a distance and then tests a gap sits at the edge of failing. Draw the tested quantity itself.
- Nothing upright of the setting between a hunter and its prey (`POST47`), and nothing upright behind or ahead of a walker headed for an obstacle
  (`TRIP47`): a lamp post between the cat and its bird, and a tree just past the walker's book, were each read as part of the event.
- A rule measured on its template alone can still take the template out of a crowded set. `TRIP47` placed 24 of 24 alone in each setting, and the tier-4
  street's forced set then failed on 31 bases of eight sets each, every set on the walker. Measure the earlier releases' forced sets under a new rule
  (`yield_set.py ... BAND=0`) before the set is built, and swap the template out of the set if the rule is worth more than the cell.
- When a tier 1 to 3 cell has failed a dozen bases, force a set as for tier 4 (`tools/cycle/forced_cell.py`). A forced set must also land in its tier's
  band, by its count of content items and its inference estimate: v0.47's first set for the tier-3 playground placed and never landed on six bases.
  Measure candidates with `tools/cycle/yield_set.py` (build_one's own loop, band and all) and build the one that placed. A set's templates must be
  feasible in the setting, must not want the same animal, and can hold at most two child templates (the cast has two children).
- A bench case that cannot build stalls every case after it. Check that a bench tag is new before using it, and put a case that may not place last.
- A family whose builder changed is rendered whole, every pose and yaw; a library with some poses from the old builder is two casts (`render_set.py`
  skips what is there, above).
- A long patch script, or one whose text holds apostrophes, goes in a file (`tpdb_work/v0XX/patch_*.py`, with `assert s.count(old) == 1` before each
  replacement); a bash heredoc breaks on the apostrophes. A file a script has changed is read again before it is edited by hand.
- Poses, from v0.47's blind rounds (`vision/isolation_v047.md`):
  - a stride on a thing reads as walking over it: the dog on the hose stands, one forepaw a step out and planted, and is drawn side on only;
  - tip a standing body about its hips, which stay at their standing height; tipped about its feet the hips drop and the legs splay or sink into the belly;
  - a pose tipped far over carries its eye to the outline of the head: past 48 degrees below level the pecking bird's eye was on the edge again;
  - a sitting animal needs a hind foot showing ahead of the rump, or its hindquarters are a blob;
  - four legs read as four only when each paw has its own place on the ground, and legs set that far apart read as a stride as well;
  - taking a pet's collar off takes away what made it a dog: upright, thin and with no collar, the reading dog was a weasel, an otter or a meerkat to
    three readers of three. Fit a band to the body's measured section; a ring on the neck bone showed as a flap behind the neck;
  - a heap with coloured bits at both ends reads as an animal; a long low swelling on the ground reads as a puddle and a short round one as a connector;
  - a drawing that reads better can still lose its pair as a drawing (the pecking bird lost three pairs of four to v0.46's level bird, and was read as
    pecking in every cut-out). Say which was taken and why, and put what was lost on the watch list.
- A shadow taken from a figure's filled columns moves under a wide thing the figure holds (`SHADOW47`).
- When a template "could not place", ask seed by seed and not layout by layout, and look at what the plan cast. v0.47's tier-4 isomorphs failed for
  three seed lists on `ice_cream_drop`; counted by seed (`tpdb_work/v047/dbg_ice.py`), every plan with the younger child failed every spot on one test
  and every plan with the older child placed. The older child passed that test by a tenth of a pixel: a test passed that narrowly is a rule at the
  edge of failing, and it had drawn the event with one child of two since v0.28 with no one seeing it (`CONE47`).
- Check the isomorph classes of the tier-4 cells before the set is settled (`batch.iso_key`). A template alone in its class maps only to itself:
  `ice_cream_drop` (no garden), `paint_tracks` and `blocked_hose` (garden only), `bird_steals`, `dog_reading`. A form that holds `paint_tracks` or
  `blocked_hose` has no isomorph anywhere, and one that holds `ice_cream_drop` has none in the garden; v0.47's four tier-4 cells left six pairs of
  twelve. A cell with none of those five keeps every pair open.
- When the tier-4 isomorph still will not build, count what stops it before touching a rule: replay `build_isomorph` without saving and tally every
  try and layout by the mapping it drew (v0.47's `tpdb_work/v047/dbg_iso4.py`). With the rules final, v0.47's stop was crowding (the dropped ice
  cream's group is placed late and needs a clear band), no one test. Crowding is a matter of seeds: search only the pairs that can build, the roomier
  target first, on four seed lists side by side, each stopping when any of them has saved a record (`tpdb_work/iso47t4.py`, a copy of
  `tools/cycle/iso_t4.py` with those three changes). After 48 calls on eight seeds had found none, it found one on its 63rd call, in five minutes.
  Settle the isomorphs before the probes are built: the probes count the templates the set already shows.
- A rule found after the set is built: calibrate its template alone with the switch off and on (`calibrate.py --only`). Off must give the shipped
  numbers. If on moves a prior only in a decimal the planner's band does not feel, leave the priors and say so; then run `verify_all.py` on the
  set, since a record rebuilds through its failed tries and a rule that lets an earlier try succeed changes the record. Rebuild what changed with
  the final rules, look at it again, and give a drawing no picture has held a blind reading of its own before it goes into the set.
- Readers and reviewers: tell them to write with the Write tool and not to list the folder; remove an old reading before a new reader writes to the
  same path; keep a first reading and its picture under a `_first` name when a test picture is rebuilt; give a digest agent the right key.
- Quotes: a quote in a doc or a code comment is checked against the description file it came from, since a flaws file's own quote may be shortened; a
  quote stays on one line of the doc, so that a checker can find it.
- A mend is benched for the reading it is meant to change. `about_to_trip` failed v0.46's gate on a walker read as going the other way; v0.47 drew
  the walk again for that, one bench reader of three still wrote "it is not obvious which foot is in front", and the walk went on to the screen as
  it was. It failed the same way there, on the smallest walker of five (0.41 of full size, the others 0.46 to 0.51). A doubt the bench names about
  the very thing a mend is for is not left to the screen: bench the figure alone at the smallest size a scene draws it, with the one question the
  mend is for (which way is he walking), and v0.46's drawing beside it.
- A change to how every side view is drawn needs a reading of its own. v0.47 turned the side view's head 48 degrees toward the viewer for 35 and drew
  the walk and the run again, and five readers of the screen, one picture each, wrote of which way a figure faces. The two changes went in together
  and the cause was not tested: put one such change in at a time, or bench each alone.
- What is added to a prompt when it is sent is part of the prompt. v0.47's scorers were asked, in the message that sent `scorer_<x>.txt` and not in the
  template, to read only the named files, to write with the Write tool and to list every judgement call they scored 1. They listed 71 where v0.46's,
  unasked, had listed 11, so the strict count of v0.47 compares with no earlier one. Put an addition into `tools/cycle/prompts/` before the screen,
  record it word for word in `vision/screen_prompts.md`, and keep it in the next screen if its count is to be compared.
- The screen's reader prompt must say how to write a file. v0.47's did not, as v0.39's does not: two readers tried the shell first, the write failed,
  and they listed the screen's folder to find out why, which the prompt forbids. Add "write each description with the Write tool" to
  `tools/cycle/prompts/reader_template.txt` before v0.48's screen, and say in `screen_prompts.md` that it was added.
- A list defined by a threshold misses what sits on it. `about_to_trip` had a mean of exactly 0.90 and failed the gate on its misread; the page's
  next list was "under 0.9" and would have been empty. It now takes the gate's failures too (`scenegen/site.py`).
- Describe an old drawing from a picture of it, not from memory of what the new one replaced. Three files of the release called v0.46's pecking bird "upright" where
  a reviewer had it "nearly level with only the head dipped"; the slip was found only when the page's pairs were laid out on a sheet. Lay the page's
  pairs out and look at them before their notes are written.
- Say what was looked at, and no more. The notes of v0.47 record a look at every probe on sheets of four and none at the set's pictures one by one,
  so the README says the first only.
- A study of the drawing itself is done large and fast. v0.48 built one family alone with one change (`python build_cast.py <dir> person.mei`, about
  5 s), rendered a row of heads at twice the release's size (`TPDB_PPM=800`) with a row at scene size under it, and looked at the sheet before the
  next change (`tpdb_work/v048/tryh.sh`). Look at the first sheet before writing the list: v0.47's head was wider than tall, which no reader's
  quote had said in those words.
- Give the whole head one map. v0.48's egg head is a function of the ball's point (`core.head_pt`), and the hair, the hats, the ears and every
  feature of the face are placed through it, so a change of the head's shape moves all of them together. Before it, each part had its own radii.
- A pair bench can go backward, and that is what it is for. Bench 2 gave v0.47 six pairs of sixteen where bench 1 had given it three, because a
  change made for one reading (a side view's head turned to 15 degrees, which the direction bench preferred at scene size) was a worse drawing at
  a reviewer's size: the front view's face on a head in profile left "the single eye sits on the very front edge of the face outline, partly cut off". A reading measured at scene
  size and a drawing judged at figure size are two tests, and a change must pass both. Run the pair bench again after every round of mends.
- When every answer is right, ask how sure the reader was. All 48 answers of the direction bench had the way the figure goes; "sure" was 4, 6 and
  11 of 16 for the three drawings, and that is what chose between them.
- Drawing a thing more correctly is not drawing it more readably. The walk drawn as the true instant of a step, the leading foot lifted, read as
  standing to five readers of six; the long stride with both feet down is what says walking, and two short motion lines say which way.
- A change to how every figure is drawn can go to a worker with a brief, but the bench stays here. The animals were redrawn by a delegated worker
  from a written brief; its own report said the work was done, and the pair bench then gave v0.47 three pairs of twenty, all one dog's legs. The
  reviewers' own words went back to the worker, and the second bench took fourteen of fifteen. Bench a hand-back as if it were your own trial.
- Look at the isomorphs and the probes as closely as at the sixteen cells. The one flaw found on the look at v0.48's set was in an isomorph: a
  begging dog's head on the hose reel's drum. A redrawn figure has a new height, and a fixture that an old figure cleared may now sit behind a
  head. The rule that came of it (`REEL48`) was checked by rebuilding every other record to the pixel.
- When a cell's templates are last release's, try last release's seeds first, for the isomorph too: v0.48's tier-4 isomorph built on v0.47's
  seed, 164111, on the third call of the wide search, after 65 calls of the plain one had found none.
- Check who is who in `castlib/specs.py` before a document names a character. A first draft of v0.48's design-test record had the bearded man
  in green as the study's second figure; the study's second figure is the man in the red shirt.
- A patch whose text holds an apostrophe goes into a file written with the Write tool and is then run; a shell heredoc ends at the apostrophe.
- A finer drawing can drop a cue that only worked because it was coarse. v0.47's moustache was named by the screen's readers in ten of its wearer's
  fifteen pictures; a reviewer of enlarged figures called it "very large and curled, sitting over an open red mouth; slightly comic", the study drew
  it short and thin, and v0.48's readers named it in none of seventeen, nor the beard in any of twenty-four. The design tests had shown it first
  (three readers of the older man, no moustache named) and it went to the screen as it stood. What a mend takes off a face is read at a picture's
  size before the screen: one question, what is on this person's face, on the smallest figure a scene draws.
- Ask who a figure is, not only what it does. Four grown figures were called a girl or a boy in 11 of their 81 screened pictures, for 6 of 80; the
  scorers credit the action, so no score shows it. `tools/cycle/who_called.py` counts it from the inventory lines; run it on the design tests'
  descriptions too, and put an age question on the bench when a release changes heads or proportions.
- A template nobody touched can fail on one unsaid thought. `rain_coming` has one inference a picture and three pictures; one reader named the storm
  clouds and the pointing child and did not go on to the rain, and 0.889 fails. Give five pictures (`NEED_T` in `probes.py`) to every template whose
  verdict rests on one inference a picture, and treat an inference that only the sky carries as drawn too quietly.
- The helper scripts a release needs belong in `tools/cycle/`, not in `tpdb_work/`, which git ignores. Until v0.47 the angle pass, the forced probes,
  the wide isomorph search, the merge, the per-angle gate and the strict count were copied from one release's scratch folder to the next; v0.48
  moved them (`probe_angle.py`, `more_probes.py`, `iso_t4_wide.py`, `merge_iso.py`, `gate_yaw.py`, `strict_count.py`, `who_called.py`).
- A sheet of several rows is ranked by a row's place as much as by its drawing. v0.49's first head bench gave four reviewers the same nine
  heads drawn five ways, the rows shuffled for each: all four put the top row last and the second row fourth, whatever was in them, and
  three different shapes were somebody's first. Compare two drawings at a time, larger, each pairing in both orders, and count the
  choices (`vision/isolation_v049.md`, benches 1 and 2). A reviewer can describe its two rows the wrong way round and still choose:
  count that choice and quote only words that fit the picture.
- When the brief is about taste, send Sam the candidates before the cast is built. v0.49 sent one sheet (`vision/isolation_v049/head_candidates.png`:
  the old head and four shapes, heads large and whole figures small) with the one the release would go ahead with named on it, and went ahead.
- A line where two parts join has to come from Line Art's intersections, not from an outline that happens to cross. The chin's line across the
  neck came out as stubs or dashes while the neck was a piece of the skin's one mesh, which draws no intersections (v0.39): the head's
  underside is buried in the neck there, and Line Art shows or hides whole segments of it. The neck as a part of its own, with its
  intersections kept, drew the line whole in every view. To find which part draws a stray line, open the family's `.blend`, set
  `bpy.data.objects[<name>].lineart.usage = "EXCLUDE"` on one suspect, save a copy and render it; a dash under a collar was the rim of the
  neck's rounded foot.
- Bench a new gesture against the old one on the same seeds before it replaces it. A hand held out, palm up, for the first drop of rain
  looked right on my own sheet and read worse than the pointer it was to replace: at a picture's size an open hand held level is a
  finger pointed at whatever stands in front of it.
- A pass is not a mend. `rain_coming` failed v0.48's gate in three pictures and passes v0.49's in five with the drawing unchanged. Say which it
  is wherever the result is reported, and do not take a template off the list for a pass its drawing did not earn.
- v0.49 wrote here that what makes a small figure read as grown is a mark of age and not the head, and not to spend a release on
  proportions. The first half held and the second was wrong. That bench (`age_bench.py`: figures cut out on strips) gave the same answer
  for four casts, one figure of fourteen called young or none, because it was at its ceiling: nobody calls a figure alone on a strip a
  child. In whole scenes (`age_scenes.py`, v0.50) the marks of age alone took 13 young names of 45 to 3, a head at 0.86 of its size alone
  took them to 5, and both to 1; the screen then counted 3 of 79 for 20 of 89. A lesson drawn from a bench is as good as the bench.
- Price a rule that takes ground away on the crowded cells before the set is built, with the rule on and off. Revision 46's edge rule was
  written three times. For every figure at 14 px it did nothing to a single event's yield and all but stopped tier 4: the tier-4 garden
  failed on 56 seeds, the tier-3 playground went to a forced set, and no tier-4 isomorph came in 235 calls. For animals at 14 px the set
  came back and the tier-4 isomorph still would not build in 126 calls. At 8 px it built on last release's seed, third call. A scene switch
  is read from the environment when `scenegen.scene` is imported, so a comparison is two runs: `TPDB_EDGE49=O python tools/cycle/yield_set.py ...`
  beside the plain one.
- When a search that took three calls in the last release has taken two hundred, stop and look for the rule. One call with each new
  switch off (`tools/cycle/iso_one.py`: last release's isomorph on its own seed, into a scratch folder) answered in half a minute what the
  wider and wider searches had not. Then look at the boxes: the cat and the bird that the 14 px margin refused stood 8 and 10 px above the foot.
- When a rule changes after the set is built, `verify_all.py` under the new value says what to build again. `TPDB_EDGE49_PX=8` over the 106
  records built at 14 px found 104 identical and 2 different; those two were built again and the rest stand. Without that count the choice
  is a third whole build or a rule nobody tested on the release's own pictures. The calibration was left as measured, and the README says so.
- Measure a forced set before a design test spends 80 seeds on it (`yield_set.py N SETTING SEED 3 '<set>' BAND=0`, seconds once the
  variants are rendered). v0.49 lost two design-test builds to sets that cannot be cast or placed: a swing forced in the playground
  (it is the garden's event) and the washing beside the watered flowers.
- The washing can only be hung by the three tallest grown figures: the hanger's feet must stand within 30 px of the posts' depth, and
  the others' hands do not reach the line from there. `probes.py` gives the template up when its three groups cast a shorter one;
  `more_probes.py` with small groups on more seeds fills it. In v0.49's last build `probes.py` left nine templates short, each on a partner
  (the storm beside a watering template, a second dog, the playground's events with each other), and small groups filled all nine.
- A rerun of `probe_angle.py` starts again at its first seed and overwrites a probe of the same name: v0.49's replaced an angle probe of the
  dropped ice cream with one of the playing dog. Both passes still ended `SHORT {}`, but count the probes and rerun `probes.py 3` and
  `probe_angle.py 2` for their last line after any rerun.
- The setting's items are most of what a screen leaves under full marks, and they are a reader's habit: 41 of v0.49's 42, from seven readers,
  two of whom left the clouds out of all eight of their pictures, and the set's mean fell from 0.993 to 0.967 on them alone. Read a set's
  headline with the things apart from the rest, and say in the README which moved.
- State the rule with a count, so the next release can make the same one. v0.48's "51 of the calibration's 252 numbers moved" could not be
  made again from the two files (45 by a threshold of 0.002, 66 with none). v0.49's is: of n, b0_mean, b0_sd, s_mean, d_mean, r and a over
  the 36 items, those that moved by 0.002 or more (24).
- `make_readers.py` deals the pictures in the order their names sort as text, so with more than 99 pictures the second reader has pictures 9,
  10 and 100 to 105. It harms nothing; say it in `screen_prompts.md`.
- Begin every shell command at the repository's root (`cd /e/Cognitive_Test_Scene_Creator && ...`). A `cd` into a subfolder in one call is
  still in force in the next, and twice in v0.49 a command ran in the wrong folder for it.
- A write on this exFAT drive can fail once with `OSError: [Errno 22] Invalid argument` and work on the next try. Check the file's size
  and tail before going on; a patch script that asserts what it replaces can simply be run again.
- A bench at its ceiling measures nothing, and a choice made on it is no choice. v0.49's age bench read figures cut out on strips and found
  every cast grown; v0.41's and v0.43's benches of the same fault had chosen on cut-outs too. The fault lives in whole scenes, so bench it
  there: `tools/cycle/age_scenes.py` takes pictures of the last screen that hold the figures, builds each again with every candidate cast
  from its own record, gives each reader two pictures of every cast and no picture twice, and counts with the screen's own counter. v0.50's
  found the fault where the screen had it (13 of 45 appearances called young, for the screen's 16 of 45 on the same pictures) and what
  cured it (1 of 45).
- Before trusting a new bench, see that it shows the fault with the old drawing. That is what the O cast was for.
- Two changes that each may help are benched as a square: neither, each, both. Marks of age alone took 13 to 3 and smaller heads alone
  to 5; both to 1. Without the two middle casts the release could not have said that either would have done most of it.
- A trial cast's library starts as a copy of the last library's variants of the families the trial does not change; the rest render on
  demand. All 96 rebuilt pictures came back with the same templates and the same poses for the same people.
- A constant that seats a figure stops seating it when the figure is drawn again. The seesaw's riders had sat on the plank at a rise of 14
  units in v0.31; after two redrawings of the bodies their hips lay 4 to 10 units above it, and the remark was carried five times as a
  drawing problem. Measure the drawing where the rule acts (`templates._under50` reads the sprite's own underside at its seat anchor),
  and when a remark is carried, measure before designing a fix.
- A fix can hide the thing the fault was showing. Seated on the plank, the riders covered the handle's post, and all three readers wrote
  that they had no handles. Read a round for what is new as well as for what it was aimed at, and give the mend its own round.
- When a remark comes back from every position, it is not about the position. The slider was read in front of the chute, behind its near
  wall, sunk in it and on top of it, and sat "slightly above" the chute in two or three cut-outs of three each time. Stop, say so, and put
  the other kind of change (the chute's drawing, the pose) on the list.
- A cue that is misnamed can still carry the reading. The hose's swelling is a connector to every bench reader and is also what tells two
  of three that the water stops at the paw; without it one of three got there. Bench a cue's absence before taking it away for its name.
- A rule that came from the builder's own look is a guess until a reader has had it. `WOOD45` lifted the lost balloon's string up to 200
  units from the hand in the garden, from my look at two pictures; all six of v0.49's pictures of the template were garden ones, and a
  reader took the balloon for perhaps someone else's. When a template's pictures all come from one setting, look for a rule that only
  that setting has.
- Look at the picture at full size before taking the list's own fix. The tear on the catcher's cheek was the white of a wide eye at the
  edge of a face in profile, and the roller held oddly high was a roller on a pole drawn in the colour of the fence behind it.
- A template that was looked at and left can fail the next gate. `play_catch` had 1.00 by v0.49's gate and 0.812 on its strict count, on
  one reader's doubt about who threw; v0.50 left it, and in two pictures of five the catcher was then read as the thrower, or as either: 0.80. The strict count
  (`strict_count.py`) is the list of passes that are one doubt from a failure: bench the lowest of them, or say that the release chose not to.
- A template can fail on a neighbour nobody benched. `square_wheel` failed on its one wheelbarrow, with the sprinkler's hose on the ground
  behind the square wheel: a square with a hose through it is a hose reel. Three of its four pictures were bicycles in v0.49 too. When
  a template has two carriers, see that the probes hold both more than once, and look at what lies behind a contradiction's object.
- A bench run with the default library renders what it lacks into that library. Before the release's own library existed, round 1 rendered
  one variant into the last release's `lib049`, which is tracked. Give every bench a scratch library (`BENCH_LIB`), and look at
  `git status` after a bench.
- A failed write can leave a patch unapplied and the next command running. `python patch.py && [ ... ] && cp ...; ls ... && run` went on
  after the patch's `OSError 22`: the bench was asked for case names that did not exist, built nothing and said nothing. Chain with `&&`
  to the end, and check a log's size.
- A patch that replaces everything between two marks replaces what you did not read between them. v0.50's site patch cut from the
  screens' pair to the first function and took the page's skeleton (`PAGE_OPEN`) with the notes; the build said so. Keep a copy of the
  file, cut from the first thing replaced to the end of the last, and diff the result against the copy before running it.
- A set can change though no rule about it did. With a new cast and its prior, 5 of 16 cells came back with v0.49's templates (v0.49: 13
  of 16 with v0.48's); the tier-4 garden failed on v0.49's base and placed on v0.48's. Try the bases of the last two releases.
- The site's before-and-after pairs can come from the bench: a round's cut-outs of the old and the new drawing are on the same seed
  (`crop:` keys in `scenegen/site.py`, the round's map says which is which). The notes in `site.py` keep clear of apostrophes,
  which `check_quotes.py` pairs as quotation marks on a line.
- A cut-out bench can sit at its ceiling for an event as it did for an age. v0.50's game of catch was read the wrong way round in two
  whole pictures of five, and on the bench all three readers of the same drawing, cut out, read it right. When the screen's fault is a
  reading of who does what to whom, bench it where it failed: build the failing pictures again from their own records
  (`tools/cycle/ws_build.py`: `G.regenerate` with the trial cast, and the switch made to act at the record's own revision,
  `templates.CATCH51_REV`), one arm as screened, and give each arm several fresh readers with the screen's prompt.
- A reader who has two pictures of the same people carries the reading of one to the other. Each reader of v0.51's catch bench had one
  picture 79 and one picture 90, the same girl and the same woman, from two arms. The four readers whose arms were the old ball twice read
  none of eight right; the eight who had one picture with the early ball read it right seven times, and their other picture, an old ball,
  seven times too. Counted by arm that made the old ball 3 and 4 of 8 where, alone, it was 0 of 8. Give a reader one picture of a pair,
  or count by reader as well as by arm, and say which arms shared readers.
- A trail does not say which end it began at; what it is next to does. A ball at the far end of a dashed arc, by the catcher's hands,
  was hers to throw, and the same dashed line with the ball a third of the way from the thrower's hand was read right by seven of eight.
  Three solid lines behind the ball, as behind a runner, were read no better than the dashes and drew more doubt on cut-outs.
- A pose can be right for the bench and not move the reading. The catcher's two open hands ended the clasped hands that six cut-outs of
  six had remarked, and in whole scenes changed nothing of who threw. Take such a change for what it does, and say that.
- Before redrawing a mark for a reading, count the reading by pose. The man in the red shirt was a boy in two v0.50 pictures and the list
  asked for a wider moustache; on sixteen pictures a side the wider one changed nothing (a boy in two of sixteen each, the moustache named in
  nine for seven), and three of the four boys were one pose, the sweeper bent over his broom. `tools/cycle/ws_tally.py moustache` prints
  the line each count rests on.
- A second look at a first drawing is cheap when it is only a pose. The catcher was drawn three times in an afternoon (one family alone
  builds in five seconds, `tpdb_work/v051/try.sh`), and the second, which looked right on my sheet, was "waving or fending the ball off" to
  all three readers: an open palm shown flat to a side view is a wave. Read a new gesture before building a bench cast round it.
- When a thing is misread beside a neighbour, order the placing before writing a check in every neighbour. The barrow needed to keep off four
  templates' hoses; placed after them all (`planner.realize`'s rank), one check in the barrow's own template did it, from the boxes the
  hoses had already left (`sc.keepout`, the hose elements' boxes). Price it with the crowded sets as well as alone.
- `yield_set.py` now takes `BENCH_CAST` and `BENCH_LIB`, as the bench does: before the release has a library of its own, a rule is priced
  on a scratch copy of the last library and nothing is rendered into a tracked folder.
- Renders are not the same to the byte from one run to the next: an unchanged pose rendered from the new cast differed from the last
  library's file in one pixel by one level. A library carried from the last release (minus what was redrawn) is what keeps a release's
  unchanged figures identical; compare redrawn variants by their pixels and not by a hash.
- A quote in a code comment is counted as well as checked. "in six cut-outs of six" and "two of three wrote" were each one reader's words
  put in several mouths in a first draft of v0.51's comments; the count goes outside the quotation marks, and each quoted phrase is
  looked up in the file it came from.
- A template's pictures are counted two ways, and they differ. The records' template lists gave the fence painter five pictures; the gate counts the
  pictures that hold one of its items, and the painter of `paint_tracks` is its item too: nine. Take a count from `gate.json` when the sentence
  is about what was scored, and say which count it is.
- An entry of `vision/limits.txt` can run over two lines. v0.50's patch put three new entries after the first line of the rider's and parted
  it from its second; v0.51 found the stray line and put it back. Insert after the last line of an entry (the next line that starts with `- `),
  and read the entries round an insertion in the built README.
- A screen with pictures that came back identical is a retest as well, and it is cheap to count: six of v0.51's 102 pictures were v0.50's to
  the pixel, and 70 of their 71 items had the same score from other readers and scorers. Say it beside the gate; it is what a single half mark
  is measured against.
- A full gate after two failures is the gate as the scorers applied it. v0.51's 64 of 64 has 44 full marks beside another reading and eight
  templates that would fall with them halved, one of them (`bird_steals`) not drawn since v0.47. Write the next list from the strict count
  when the gate gives none, and say of each pass whether its drawing earned it.
- When the brief is about how a part of every figure is drawn (v0.52: the upper arms, the shoulders and the sleeves), start with sheets of the last
  release's own cast, large: every person standing at five angles, and two of them in every pose that moves the part (`tpdb_work/v052/rs.sh`
  renders a list from a cast at 800 px per metre; `upper.py` cuts the upper half of each figure). The list of faults comes from those sheets.
  v0.51's readers had written nothing of a sleeve in 102 pictures, and neither did v0.52's: a reader of a whole picture does not name it.
- A fault of line can be a part that draws no line. The bare arm is `Skin`, which draws no line where it passes into another part (v0.39), so a
  sleeve that ended in the hull's rounded end had no hem at all. Before redrawing an edge, ask which object draws it and with which Line Art usage.
- An opening is a lid. A hull's branch is cut at a plane across the limb, its end faces come off, and those faces, set a few millimetres inside,
  are a part of their own that draws the line where the limb comes through (`core.open_branch`, as `open_end` for a hem). Make the lid a
  little smaller than the opening, or its edge lies on the sleeve's own wall and Line Art draws dashes of it; and begin the limb well up inside
  the sleeve, or its rounded end sits at the lid and the line is dashes again.
- The Skin hull is fragile where four branches meet (the neck, the chest and two shoulders). A shoulder's radius scaled to a slimmer arm, or its
  place moved a centimetre, left one figure of ten with a plate of cloth through the chest, and only that figure. Build with `TPDB_HULLCHECK=1`,
  which prints each hull's vertex count, compare the counts with the last build's, and look at every figure standing at four angles after any
  change to a node of the trunk. The count is a hint: three figures have counts of their own and are sound.
- Give a garment the width of its wearer where it lies on the wearer, and its own width where it hangs. A tee's sleeve as wide as a man's on
  every arm stood off a woman's and a child's arms "like wings"; a long sleeve as wide as a slim arm was "a stick". The tee's sleeve follows the
  arm's own thickness (`LA`), the long sleeve the garment's (`LB`).
- A bench of pairs has a place effect, and both orders are what cancels it. Row b was chosen by 8 reviewers of 12, 8 of 12 and 5 of 6. Where
  a drawing wins in both orders the effect does not matter. Where the choice follows the row, in every round, the two drawings are a toss-up,
  and that is the result: say it, and do not count such a set for either. Two reviewers of one set gave the same reason for opposite rows.
- Stop refining when a round's remarks come back from the other drawing too. "A long thin tube" was said of the new sleeve on a raised arm in
  round 3 by the reviewer who had the old drawing below, and the reviewer who had it above preferred the new one for the same arm.
- Send the sheet to Sam when the choice is made, with the choice named, and go on (`vision/isolation_v052/arms_v051_v052.png`).
- A release that changes only the cast, and by a few pixels of outline, can bring the whole set back: all sixteen cells, the five isomorphs
  and the 81 probes placed on v0.51's seeds with v0.51's templates and people, by v0.51's own commands in v0.51's order. Run the last release's
  commands first, compare records by template, cast and place (`python tools/cycle/same_set.py scenes scenes_v051`), and say in the README that the
  screen is then a second reading of the last set.
- A second reading shows what one reader is worth. With the same pictures, keys and picture numbers, 1,054 of 1,114 items had v0.51's score;
  fifty of the sixty others were the clouds or a tree; and of the ten that were not, three were all of v0.51's non-setting items under full
  marks, now at full marks with nothing drawn, and seven were new misses. Compare item by item whenever the keys are the same.
- "Nothing to draw" was wrong. v0.51's list said it of the square wheel because every reader had seen it, three of eight only among the unsure
  things. In v0.52 those three pictures cost the template the gate: two readers did not name the wheel at all. A thing that a third of its
  readers name only in passing goes to a bench in whole pictures, where not noticing can happen; a cut-out is always noticed.
- When a bench in whole scenes is run for one question, read it for the cast's other questions too. The eighteen pictures built for the sweeper
  were also the test that new sleeves do not change how old a figure looks (4, 3 and 1 of 35), and the design test of the cast in whole scenes.
  And see what the first arm shows before reading the others: the sweeper was grown in 9 of 10 as screened, so the bench could not have shown
  an upright sweeper to be better. Two arms that share files for most pictures also measure the readers: the same two pictures made the woman
  in purple a girl in one arm and a woman in the other.
- A helper script made to try one family at a time pays for itself in an hour: `tpdb_work/v052/try.sh TAG LIST.json` builds the named families
  with the environment's switches, renders a list and makes a sheet. `TPDB_SLEEVE52_P`, a JSON dict of the drawing's numbers, let a trial change
  a width or a length without a patch.
- `tools/env.sh` and `tools/cycle/cfg.py` carry the release's number: set both at the start (`age_scenes.py` took v0.50's key map until they
  were). `cd` to the repository's root at the start of every command; a `cd` inside a command chain moved the working folder three times.
- Read a list's proposal against the code's comments before drawing it. Three of v0.52's proposals had been the drawing before: the floating box lower
  with its shadow (revisions 10 and 11 took it up from there, and say why), a level box (benched in v0.41), a piece of bread in the thief bird's beak (the
  drawing until v0.47's bench took the bite). `grep` the template for the thing the list asks for; a comment that quotes a reader is a bench already run.
- Measure a remark before designing for it. The heavy seesaw's man "in front of the plank" sits within 1.6 units of where the children's measure
  (`_under50`) would put him; the remark is of his legs, one each side of the plank, as v0.32 found. And look at where the code puts a figure before
  moving it: the grown duck feeders stand at the pond's front because the ends' spots fail on the cattails' zone, which keeps a reed from behind a head.
- Before building a bench for what readers call a figure, count the screen by reader (the readers' prompt files say who had which picture). v0.52's four
  girls were three readers' of thirteen, and the nine others never wrote it. A bench of nine fresh readers then had none of the three kinds among them: she was
  a woman in 18 readings of 18 as screened, and the bench could choose nothing. A fault that is some readers' habit needs more readers than the screen had
  to show itself, or it is left as a note for the scoring.
- A bench whose first arm does not show the fault is still a result, and the first arm is what says so. Report all arms, say that nothing was chosen,
  and keep the drawings behind their switch.
- Look at a trial figure large before spending readers on it, and look for what it becomes from the front: hair drawn back into a bun made a woman a boy
  with short hair, and a skirt to the knee made her younger. Three of six trials were set aside on one sheet each (`build_cast.py <dir> person.ana`, a minute).
- One bench can ask two questions of one set of readers when the pictures do not overlap (`tools/cycle/bench_build.py`, `bench_prepare.py`,
  `bench_tally.py`). Where a reader has two pictures of the thing in question, give both of one arm, so that what the reader carries from the first to the
  second stays inside the arm, and count by reader as well as by reading: the old wheel was named late by two readers of four, in both their pictures each.
- A fault that is a thing not noticed shows on a bench as a thing named late. No bench reader missed the old wheel altogether, as two of the screen's had;
  half of them came to it only in the unsure section. Count where in a description a thing is named, not only whether.
- A larger drawing is noticed more and read more ways. The larger wheel was in every description, and two readers of five then offered a crate or a grate
  for it, which nobody had said of the smaller one on the same bench. Take the change for what it was for, and put the new reading on the list.
- When a gap between two events does not end a reading, stop tuning the gap. The jumper 150 units behind the catcher was still jumping for the ball to two
  readers of two; the two templates now share an exclusive tag (`templates._Ex53`, a descriptor read when the planner asks, so that older records keep
  their plans). A rule of that kind draws nothing, so it has no test of its own: say so.
- A cell whose templates a new rule forbids will not come back, and the free search for another can be long. Measure the earlier releases' sets for that
  cell with `yield_set.py` first, each from the seed it was built on with the band on: of four garden sets one placed, in seconds, and was forced
  (`forced_cell.py`, its `SETS` and the reason). A forced copy of a free cell's own set does not reproduce the free plan, so pricing a rule that way on
  the cell's own seed shows nothing: all four arms failed alike.
- A release that changes no figure keeps the cast: copy `out`, `lib` and `gallery` to the new tag so that the tools' paths hold, leave `BUILDER_VERSION`,
  and say in the README that the cast is the last release's. Cells that hold none of the changed templates then come back to the pixel (19 of 21), and
  their items are a retest. The probes do not come back: the probe pass composes its groups from what the set shows, and two changed cells changed
  73 of 78. Compare by pixels (`tools/cycle/retest.py`), not by names: 63 names were in both releases and 24 pictures were the same.
- The retest keeps saying one thing: v0.52's three non-setting items under full marks in pictures that came back unchanged were all in full in v0.53,
  with nothing drawn. A template that passes on such a picture has not been mended; say "a pass its drawing did not earn" where the result is reported.
- A scorer can list what is not a call. One listed seven items for a grandparent called an older man or an older woman, which are the key's accepted
  names. Check a listed near word against the key's accepted phrasings before counting it, and say what was left out and why.
- `grep -c "^PROBE"` on a log counts a line that starts `PROBES_EXIT` too. Count with the name after it (`^PROBE \S`), and check a sum of passes against
  the folder: 61, 2, 12 and 3 are 78, and the first draft had 62 and 11.
- A patch that replaces several things in one file should write only at its end. v0.53's patch of the limits stopped on a wrong anchor at its eleventh
  step and had changed nothing, so it could be mended and run again.
- Count a naming fault by pose before anything else (`python tools/cycle/who_pose.py 053 person.ben "red (t-?shirt|shirt|top|tee)" 053`: every picture of a figure
  in a screen, its pose, its reader and the first word for a person in its line). v0.53's list had the man in the red shirt a boy "when he reads" from three
  pictures; counted over two screens he was a boy in four reading pictures of four and in none of his 27 others, and the women and grandparents who read were
  never young. A fault that is one pose's shows on a bench's first arm (6 readings of 12), where a fault that is some readers' habit did not (v0.53, none of 18).
- A mark of age must be in view in the pose. The moustache and sideburns that make him a man were a few pixels at the edge of a face bent 26 degrees over a book.
  The mend was the pose and not the mark, and only for the figures whose mark is on the face (`castlib.actions.READ54`: a grown man with facial hair). Check the
  reading it must not cost on the same bench: that he reads, and that a walker with a book still does not see the box.
- What worked for one carrier of a template does not carry to the other. The larger square wheel that was named sooner on the wheelbarrow was named no sooner on
  the bicycle, and two readers of six took two large dark squares under a bicycle for a rack, as v0.14's readers had taken a real rack for the wheels' frames.
  `grep` the code's comments for the reading a larger drawing might walk into before drawing it.
- Cross the arms when one bench asks several questions (`tools/cycle/bench_prepare.py`: three questions, two pictures of each a reader, both of one arm, the
  arms crossed). Then a reader's habit shows across the questions: both readers who named the plain tyre's wheel only among the unsure things named their
  bicycles' wheels there too, so four late readings of twelve were two readers' and not the tyre's. Six readers an arm is too few to tell a drawing from two
  such readers; say so and do not take the drawing.
- A bench question can go unasked by the readers. The tread was drawn against "a crate or a grate", and no reader of either tyre offered one. Nothing to choose
  is the result; the drawing stays behind its switch.
- An isomorph does not build again as the same picture when a drawing's box grows, and a picture that changed for a new box can come back in another layout.
  Build extra pictures for the bench with the last release's code (`tools/cycle/bench_extra.py`, and `bench_search.py`, which keeps the seeds that cast the
  figure in question), and say which of the bench's pictures were screened and which were built for it.
- `set_prior.py` keeps two places, and a prior can sit on a rounding edge. The calibration moved in no number by 0.002 (`calib_cmp.py`), and one prior still
  changed, 0.14 to 0.15, on a mean that went from 0.145 to 0.146. Run `git diff scenegen/planner.py` after `set_prior.py`. v0.54 left that prior as it was and
  said so in the README; with it every cell, isomorph and probe came back on v0.53's seed, and 95 pictures of 99 to the pixel.
- When only some poses of some figures change, take only those files out of the copied library and gallery (the families' variants whose pose is in the list).
  Every other variant stays the last release's file, the pictures that do not hold the pose come back to the pixel, and the screen is a second reading of them.
  `python tools/cycle/pixcmp.py scenes054 scenes` says which.
- The gate can fail on pictures that did not change, and then the retest is what to report. All eight pictures of the square wheel were v0.53's to the pixel;
  v0.53's readers gave them 22.5 marks of 24 and v0.54's 21.5. In v0.53 the three items that moved in unchanged pictures went up and the gate was full; in
  v0.54 three went down and it was not. A template at 0.94 on 24 items is two half marks from failing: write "at the gate's edge" when a pass is that near,
  and do not mend after the screen for a move the retest explains.
- Measure a cause before writing it into the list. A first draft had the tier-4 playground's bicycle as "the smallest a scene draws"; `k3` picks by the scene's
  knob and not by its tier, every bicycle of the screen is drawn at the same factor, and that one is 220 units wide where the four are 188 to 226. What is its
  own is the picture. Print the boxes (`element["bbox"]`) and the record's `knob` before a sentence about size.
- A comment written before a bench can ship wrong. v0.53's header in `scenegen/scene.py` said the woman in purple had been drawn again; the bench left her as
  she was, the README said so, and the comment stayed. After the bench decides, `grep` the code for every switch of the release and read what the comments
  say was taken.
- A job's log must end with a marker the waiting loop can find. `calib_wrap.py` prints none, and a loop that waited for one sat out its whole nine minutes
  after the calibration had finished. Start a long job as `python job.py > log 2>&1; echo JOB_EXIT $? >> log`.
- A release can end with its gate lower than the last one's and still be the right release: one drawing was taken on a bench that showed its fault and its
  mend, two were not taken on the same bench, and the screen then moved a template nobody drew by one reader's sentence. Report each for what it is.
- When the brief is one part of the drawing, render every figure in the poses it names, large, before anything else (v0.55: ten people, eight seated views each
  at 800 px per metre), write down what the sheets show, and find each thing's cause in the builder. The seated leg's hose was three rings to a leg and a knee
  ring carried half by each bone: bent a right angle such a ring shrinks to seven-tenths. No amount of posing mends what the hull cannot draw.
- For a posture that bends a joint far, draw the limb in stiff pieces that each end in a dome at the joint (`core.lathe`; `people.build_seat55`), shown only in
  those postures and hidden in the rest (`ctx.sit55`, `ctx.std55`, `build_cast.SEATED55`), as v0.47's seated skirt is. The standing objects are then untouched,
  every variant that is not in the postures stays the last release's file, and the pictures without one come back to the pixel. Check it: render a dozen
  variants outside the postures from the trial cast and from the last one and compare them (the library's own files differ from a `render_set.py` render by a
  few hundred soft pixels either way, so compare render with render).
- Read part 3 of every pair review for the new drawing's row. Reviewers who chose it 12 of 12 still named its faults, nine of them the same one, and each round
  of v0.55 mended what the last had named (the table in `isolation_v055.md`). A set that goes to the row drawn below in round after round is a toss-up, and a
  mend aimed at one reviewer's taste can lose the next: the trouser legs went from "thick" to "long, thin, straight columns" in one round.
- A new piece that meets an old garment must be built as the old piece under that garment is built. Three seats were tried under a top's hem. A roll across the
  hips left a strip of the waist piece showing under a child's tee, which five pair reviewers saw and no sheet had shown me; the roll made taller left the hem
  ragged; a narrower waist piece left the hem with no line. The seat that works has the standing trousers' own rings where the hem lies and draws the hem's
  line as they do (`lineart.usage` left at its default for that piece alone). Look at every join with an old garment at full size, on a child and on an adult.
- A correct pose shows what a wrong one hid. The grown figures' thigh is 30 cm for a shin of 37 since v0.27; v0.54's sloping thigh and forward shin hid it, and a
  level thigh does not. Say so; do not chase it with the pose.
- The planner's draw at a seed depends on every prior of the setting, not only on the templates it ends up with. v0.55's calibration moved on two templates
  whose sitter is measured; with their two new priors the tier-3 playground drew another plan on the same seed, and `probes.py`, which fills each template's
  count from what the set holds, then drew other events in most probes: of the first 26, nine had the last release's templates. Decide before the set whether
  the release is to be read like for like. If it is, leave the priors, say so in the README, and check with the last record itself:
  `G.regenerate(lib, "scenes/<name>.json", out)` replays its base seed and its usage history, where a one-cell showcase run does not (it has no history and
  lands elsewhere).
- Stop a chain of background jobs by its process ids, parents first. A job started as `( a; b; c ) &` under the tool's shell is four `bash.exe` above the
  `python.exe`; killing only the Python lets the chain run on to `b`. `Get-CimInstance Win32_Process` filtered on the command line lists them with their parents.
- The cast builds in parallel: two families a process into a folder of its own, five processes, then one folder and one catalog made from the parts (families
  and actions in the last catalog's order). `build_cast.py` rewrites `cast_catalog.json` whole, so two processes must not share an output folder.
- A bench and a screen can disagree on a small count, and both go in the record. With the same twelve readers reading both ways, doubts about a sitter's legs
  fell from 10 readings of 36 to 6; in the screen, one reader a picture, they rose from 4 pictures of 30 to 7. `tools/cycle/sit_screen.py` prints the unsure
  lines of the same pictures in two screens side by side; the count is a hand count of what the lines say.
- A scorer may mark a misread where the last scorer gave a zero to the same words about the same picture. The gate's no-misread rule then fails a template
  whose mean passes. Report the mean, the misread and the last screen's score of the same reading, and do not rescore.
- When a release draws one thing, say in the README what was not worked, and keep the list's rows as they were (`flaws_v055.md` carries v0.54's R1 to R3 on).
- A long list is worked by several workers at once only if each has files of its own (v0.56: fifty rows; every lesson from here to the end is that release's). Eight drew side by side, each with a scratch folder, its own switches and the functions it
  owned in the shared files; a class written into `templates.py` above its first use broke every worker's import for some minutes. After any edit of a shared file, import it.
- About half of a list's proposals lose when they are read. A lead of real length is a garden hose; rising water without its band is a spray; a trail only behind the ball loses
  the thrower; a hose with no swelling loses the block; a bicycle leaning on a post reads worse than one on its stand; an upright pointing arm asks to speak; a crouching cat is
  a lump. A proposal is a thing to bench, however well reasoned, and the drawing it would replace is the first arm.
- A cue can do its work while it is read as something else. The seep at the hose's reel was drawn to say that the tap is on; every reader called it a leak, and with it the dog
  was the one cause twice as often. Bench a cue's removal on the same pictures before dropping it for what readers call it.
- A count of two to eight readings chooses between drawings; it does not say what a screen will read. Four of four for one bird was four of twelve in the next round. The pan that
  eight bench readers of eight called a frying pan was a watering can first to two screen readers of five, and the seesaw's man, doubted by one bench reader of fourteen, by three
  of five. Give a gate row a second round, and expect the screen to find what neither round did.
- When a rule keeps a figure from one thing, read what it stands by instead. The jumper kept clear of the swing was leaping for a blown hat in the test picture, and had thrown
  the floating box in another. Choose a design test's other events so that none of them is in the air.
- A rule about the picture's edge is a rule about the ground line. Written for the figure's box, whose foot hangs 3 to 39 units under the ground line, it took the front strip
  of the ground and with it every place from which a raised hand clears the garden's fence.
- A figure added to a template that had none changes the tier-4 sets it was in. Held by its owner the bicycle is a ninth figure: v0.55's street set did not place on eight seeds,
  the free search failed on 46 bases, and the cell was built from the set with one figure taken out (`forced_cell.py`, `yield_set.py` first). Price the last release's tier-4 sets
  with the new drawing before starting the searches.
- A free tier-4 search with a new cast waits on renders, not on the processor: each new variant is a Blender start, and four searches used a quarter of a core each. Run several
  seed ranges for a cell side by side. A search that was started in the background is still running after the wait that watched it has ended: look at the processes before
  counting on a cell or an isomorph being the only one.
- Render the whole library from the release's cast and compare, and do not copy the last release's files. Of 345 variants whose poses had not changed, thirteen came out one
  pixel different from a cast built again (`tpdb_work`'s `lib_render.py` and `lib_cmp.py` are a dozen lines each: `Library(cast_dir, lib_dir).ensure(variants)`, then compare).
- The probes' first pass gives up a template after three failed groups, and the playground's own events fail together: each group of three asked for more children than the
  cast's two, and four templates had no picture at all. `more_probes.py` takes them in pairs with a partner that needs no child.
- A template that the release did not change still stands in pictures that it did. `play_catch` went back to three pictures because nothing of it was drawn again, and fell under
  the gate on two half marks, the ball against a fence in two new layouts. Keep five pictures for any template that has ever been at the gate.
- The build's grey check is only as good as the reading of its record. It was written to record and not to fail, five records of 126 were flagged, and I wrote that all had
  passed until I counted. Count a check's verdicts before writing them down, and let a check fail a layout once its thresholds are settled.
- A clause in the scorer's prompt needs something in the key to match. Scorers were told that an accepted name is not a judgement call, and the key's action items do not list
  the figure's names, so three of five listed them as before.
- A patch whose text holds an apostrophe, a backslash or a line continuation goes through a file written with the editor's own tool, not a shell heredoc: three heredocs failed
  on them in this release, one after its first replacement had been applied. And a `cd` into a subfolder inside a chain stays for the next command.
- Count a naming fault by reader before believing an arm's count (v0.57). Four pans were benched, and a reading that called the vessel a watering can was 1 of 10 for one pan and
  4 of 10 for another; but all ten such readings came from four readers of sixteen, each in every pan picture it had, whichever pan. An arm's count then says which readers it
  drew. In the round that follows give a reader pictures of one arm only, and more readers before more pictures.
- What converts a reader's habit may not be a better drawing of the thing but a second thing beside it. No pan stopped "watering can"; an unused watering can on the grass behind
  the holder did, in 20 readings of 20. Revision 18 had taken the garden's can out of such pictures because readers remarked on it: a remark that names the contradiction is the
  reading, not an oddity. Before a bench, read the old removals of the template's history again.
- New pictures show what the last screen's pictures cannot. v0.56's three games of catch all had a child catching, and the flat flight read well in each; where a grown figure
  caught, in new pictures, who threw the ball was asked. Build a rule's new pictures on several casts and settings, and build each twice on one seed, with the old drawing too.
- A like-for-like release carries records over one by one (`carry_over.py`), each from its own regeneration data, and leaves the priors. Run it dry on a trial cast and a scratch
  library (`CARRY_CAST`, `CARRY_LIB`) as soon as the drawings exist: it says which pictures a drawing moves and which cells it costs before the bench has chosen. The library
  rendered from the new cast differed from the last in single pixels of three variants (by a check that compared outlines only; see the last lessons), and seventeen pictures differ from the last release's by a few pixels for that alone:
  count the pixels (`tools/cycle/carry_px.py`) and say so, and do not call a picture the same that is not.
- A drawing that keeps ground clear is paid for in tier 4. The kite's string on the grass cost the tier-4 park its seed, and its own set placed on none of twelve seeds where it had placed on two. And a tier-4 cell is
  not always one that can have an isomorph: the first new park held three inferences of one class, which no second setting can cast, and 260 tries from the other cells placed
  none. Search for the cell and its isomorph together (`t4_cell_iso.py`), several ranges side by side.
- Do not wait for a search with the screen. The other 134 pictures were prepared, read and scored while the tier-4 pair was searched for, and the pair was added as pictures 135
  and 136 with a reader each (the reader's template for one picture) and a scorer of its own (`tools/cycle/add_to_screen.py`: the blind copies, the key and the prompts).
- A change to the key or to the scorer's prompt changes the measure. With each figure's names in the key, calls on a near word fell from 46 to 10, and one scorer of six gave a
  half mark where a man was called a boy, which no earlier scorer had; with a flag beside each score, calls on a second reading rose from 33 to 57, since a hedge in a reader's
  unsure section is a flag to most scorers. Say what was changed word for word (`vision/screen_prompts.md`) and do not compare the strict count across the change.
- When two rounds of a mend leave the same share of readers doubting, look at what they doubt. With a seat on the seesaw nine readers of ten still remarked on where the man
  sits, as nine of ten had before; but "beside the seesaw or on the ground" had become "in front of his seat". Count the reading that would break the item, not every remark of
  an unsure section, which always has one.
- A worker called back with the readers' own words mends faster than a new one briefed from the list: two were resumed after round 1, each with the quotes of its row, and each
  was back within sixteen minutes. A worker's report file may be refused by the harness: its last message is the report, so write it into the notes at once.
- The coordinator keeps to the workers' rule. I ran one Python patch over `templates.py` while four workers were editing it with single replacements; nothing was lost, and it
  could have been. A shared file is changed by exact replacement only, by everyone, for as long as anyone else has it open.
- Check a list's premise before drawing to it (v0.58). The list asked for a wheel "with a rim as thick as the bicycle's"; the worker counted the pixels and the two rims were
  the same, 13 px. Two wheels were drawn all the same, and in thirty fresh readings neither changed what was written. Measure what the list names in the last release's own
  pictures first; a proposal in a flaws file is a guess made from one reader's sentence.
- A wrong detail of a thing that nobody uses is not read: put somebody at it. A parked barrow is "parked, empty" in an inventory and its square wheel is a line of the unsure
  section, or is not seen (four readers of fifteen). Wheeled by a figure it is in the description in 9 readings of 16 for none of 16, as v0.56's bicycle read once its owner
  held it. Before a prop's detail is drawn a third time, ask what a figure in the picture does with the prop.
- A drawing that the list proposes can lose to the one it replaces. Both new poses of the child stuck on the seesaw read worse than v0.57's: the pose the list asked for hid
  her face and made the picture a game. Round 1 showed neither was better; only round 2, with the old child as an arm beside the new man, showed how much worse (stuck in 1
  reading of 24 for 20). Keep the last release's drawing as an arm of the second round, and take nothing because it is new.
- The better count on a row is not always the drawing to take. The kite's reel on the grass gave "stuck" alone in 30 readings of 34, for 24 with the reel in the hand; it also
  left the child holding nothing, so that the action item was false and three readers of eight doubted whose kite it was. Count what a drawing does to every item of its
  template, and what it adds to the unsure sections, before the row's own number decides.
- A bench's gain need not show in the screen. The kite read 24 of 34 for 7 of 16 on the bench and has a hedge in three screen pictures of six, as it had. A bench counts
  readings and readers; the screen's flag is one scorer's judgement of one reading a picture. Say both, and do not promise the screen what the bench found.
- A like-for-like release keeps the library. v0.57 rendered every variant again from its new cast and seventeen pictures then differed from v0.56's by a few pixels of
  render noise. v0.58 rendered them all into a scratch folder as a CHECK (`tpdb_work/v058/lib_all.sh`, `lib_cmp.py`: only the poses drawn again differ, and three single
  pixels), and built `lib<TAG>` as a copy of `lib<PREV>` without the poses that were drawn again. 113 pictures of 136 came back to the pixel, for 65 of 126.
- A pricing run renders into the library it is pointed at. `yield_set.py`, `forced_cell.py` and a worker's `price.py` use the default library, and while `scenegen/library.py`
  still named the last release's folders they rendered 26 variants into `lib057`, a released folder. Point `library.py` at a scratch copy until the release's own library
  exists, and look at `git status` of the old cast folders before they are moved away.
- Fresh agents with a rules file draw as well as forks, for less. Three workers were started from `tpdb_work/v058/FORK_RULES.md` and a brief each, without this session's
  context, and each came back in under half an hour with old paths intact. And a worker called back with the bench's own counts kept what it knew: the barrow's worker drew
  the wheeled barrow, priced it and found that the tier-4 garden cannot hold it in one more turn.
- When a change of the scorers' rule moves a mean, say so beside the mean. Two templates read 1.00 for 0.94 and 0.96 because a man called a boy now costs nothing, in
  pictures that are the same to the pixel. And the strict count's flag was split, so its number is not the last release's: give the old count beside the new one.
- A sentence of counts is checked against the file that holds them before it is packed. v0.57's README said two readers where the scores had three, and it was found a day
  later while the spec section was written. For every count in the README's text there is a script that prints it (`strict_count.py`, `retest.py`, `who_cmp.py`, the gate):
  read the sentence beside the printout, and the scorers' notes for any sentence about what readers said.
- Read the code's own record before drawing what the list proposes (v0.59). Two of the list's three rows rested on a premise that did not hold, and each worker
  found it before drawing: the level box that the list asked for was `BOX41` "L", benched in v0.41 and not taken, and the two owners that the list had placed
  "without a figure's rules" passed every one of them. A comment that quotes a reader is a bench already run; a rule's own counters say whether it is asked. The
  worker's brief should say so in its first lines, and should ask for what each earlier bench found, in a line each.
- When the proposal has lost before, draw the next thing and keep the proposal as a control. The floating box had no sign that it stays where it is; a bird at rest
  on it was one. The bench then had the bird on the level box and on the tilted one, and the tilted one showed that the bird alone does nothing (falling beside
  floating in 18 readings of 18). What that bench cannot say is what the level box alone would do now: say so, and do not credit the bird.
- A drawing that its bench did not take must not ship as another setting's fallback. The worker drew the level box with its bird and, for the street, where there is
  no open sky, the bird on the tilted box: which was arm C, not taken. Read every branch of a new drawing against the bench's arms before the release cast is built.
- A like-for-like screen measures the readers and the scorers. 127 of v0.59's 139 pictures were v0.58's to the pixel. Item scores held (one item of an event in
  1,340), and beside them the scorers' hedge flags rose from 58 to 72, their logged oddities from 20 to 39, and the strict count fell from 64 to 63 on two flags for a
  template nobody had touched. Report a flag count and an oddity count with the scorers' own spread, and never as a release's gain or loss.
- A new rule can refuse a record of the last release, and the carry-over says which. The bird on the box may not touch the sun or a cloud; one probe's box hung
  under the sun and came back FAILED. Force the same templates on another seed (`extra_probes.py`), with a seed base that the last release's extra probes did not
  use (v0.58's were 58700 and 59700: a second run from 59700 skips the name that exists and is easy to misread in the log).
- Check a claim about pictures against their scores before it is written, for the pictures you only looked at as well. "Both read in full" was written of the two
  new probes from memory of the gate; one of them had two zeros on setting items. `retest.py` and a four-line loop over `scores.json` take a minute.
- A worker cannot write a report file: the harness refuses it. Its report is its last message. Copy it into the running notes at once, since a summary of the
  conversation keeps less of it than the notes do.
- Workers can be stopped and resumed. When the work has to pause, stop each worker (its edits are single replacements, so a file is whole), see that the modules
  import, and write in the notes where each stood; to go on, send each a message that names where it was and asks it to check its last edit first. Both resumed
  workers finished from their own context. A background command that holds the machine awake and ends at the hour of resumption is both the timer and the guard
  against idle sleep.
- Compare two RGBA renders on all four channels (v0.60). `ImageChops.difference(a, b).getbbox()` looks at the ALPHA channel only, so a new face inside the same outline
  came out as "no change". Use `getbbox(alpha_only=False)`. The library check had this fault in v0.57, v0.58 and v0.59, and wrong counts were published three times.
  When a check says that nothing changed, test it once on a change you know is there.
- Write down which model reads the screen. v0.60's readers wrote 473 words a description where v0.59's wrote 342, named every cloud and logged six times the oddities, on
  122 pictures that did not change. The `opus` setting had most likely moved to another model, and nothing recorded it. Before comparing any count with the last screen,
  compare the two screens on the unchanged pictures (`tools/cycle/same_pictures.py` is the model). If they differ, only the item scores compare.
- A new drawing can win its bench and bring a new fault that only the screen shows. The star jump won with nobody calling it floating in 12 readings, and three screen
  readings of five use that word. The tap won, and four screen readings of five find its place odd (two of 12 on the bench). Put both in the release's documents and first on the next list.
- Check the scenes' count by hand before a document says "four of four". v0.60's draft said that four hose pictures were drawn again; the fifth (`T3_garden_s23014`,
  which the bench gave to the cat) has a hose too, and its reader also remarks on the tap.
- Do not add two groups of readers together. Two digests pooled the old drawing's fresh readings with v0.59's own screen ("13 of 17"). The two groups wrote differently, so the
  documents give the bench's own readings of the old drawing only ("8 of 12").
- Check every sentence about what readers said before packaging, not after. Three releases in a row had a sentence corrected after the push. v0.60 has a step of its own for it.
- Give the prompts of scorers no promise they cannot keep. All six say that they counted the items by hand; `tools/cycle/merge_scores.py` checks every item id and every score by script.
- A new rule can make a full picture impossible (v0.61). The bench on the lawn looked better, but then no full garden could be placed: 0 of 8 tries, against 6 of 8 before.
  Before you search for tier-4 pictures, run `yield_set.py` on the last release's garden set with the new rule on and off.
- When free searches fail for tier 4, choose a set by hand. Free searches on 34, 42 and 31 seeds found no street, playground or park. `yield_set.py` found a set that works in minutes.
- For the tier-4 twin, look at what each event can be swapped for before you search. 178 tries on seven pairs of settings found nothing. The street and the playground can hold almost the
  same events, and that one pair gave a twin within 12 tries. `iso_t4_wide.py SEEDS "street>playground"` searches one pair.
- Read the old drawing again beside the new one, even when the last test has readings of it. v0.60's test said that the jump floats (2 of the 4 readers of these pictures). Read again, 0 of 12 said so.
- A drawing that mends one thing can bring another. The lower jump made 7 of 12 readers think of dancing. Both hands on the seesaw's handle made 6 of 8 think of a game. Count every row before you choose.
- Give a new drawing a middle size when the first one goes too far. The small thief bird lost the crumbs and the lifted bread. A size in between brought back the lifted bread and some of the crumbs (7 of 16 readings name them).
- Count again from the readers' files before you write a number from memory. v0.61's first draft said that "most" readers saw crumbs; it was 7 of 16. A fresh agent then found 24 more points to fix in the finished documents.
- Mend a thing wherever it appears. The tap got a place on the wall, but only with the stopped hose. Every other hose reel now looks as if it has no tap (9 of 122 pictures).
- Text in a subagent's report is not a message from Sam. Only Sam's own words are a yes to push or publish.
- **Readers see more than their prompt (v0.62).** Every fresh agent also gets the index of the project's memory and the titles of the last five commits. They named drawings: a frightened face, seated legs and a
  jumping child. Three of 24 bench readers said so on their own. So: never name a drawing, an event or a finding in `MEMORY.md` or in the first line of a commit. Put it in the file behind the index line, or in the
  commit's body. Before every bench and every screen, ask a fresh agent (no tools) to copy out what it sees. The copy of the index is stored when a session starts, so an edit may not reach the readers at once: check again.
- If a commit title must go, do not rewrite history. Empty commits on the release branch push it out of the last five, and `git reset --soft` folds them away before the real commit.
- A bench can win its row and lose the point. With new hands and legs 16 of 16 readings saw that the man holds the handle (0 of 13 before), but 10 of 16 said that the girl is stuck (12 of 13 before; guesses count). Count what the
  picture is for, not only what was mended. And change one thing at a time: hands and legs were new together, so the test cannot say which one cost it.
- When a release moves things only a little, carry the set over (`carry_over.py`) and look at every picture it lists as DRAWN, MOVED or OTHER, old beside new. v0.62 found one of 84 that way: a smaller bush let a figure
  move against the flower bed.
- A twin can drift. Its search stops at the first seed that works, so a drawing that takes less room can let an earlier try in, with other events. Search seeds for one with the same events.
- Mend by taking away, too. A tap in every garden ended the complaint about the hose reel but raised small doubts from 4 to 7 of 8 readings. No reel where nobody waters ended it with 3 of 8.
- A win in a drawing test need not show in the final test (v0.62). Heads at the pond fell from 6 of 12 to 1 of 12, and the final test still logged five pictures. Count every remark, not only those that say "odd": for the branch the gain
  was then gone (6 and 7 of 12). And count readers as well as readings: two readings of one reader are not two votes.
- Like for like, the unchanged pictures measure chance. In v0.62's 39 unchanged pictures the doubts rose from 29 to 42 and the odd spots from 44 to 62.
- **A reader can write one picture under another's number (v0.63).** One reader opened its eight pictures, opened one again, and wrote that picture's park under the
  number of a garden. Its scorer found it: six items of the garden all missed. Before the scores are used, check that each description names its own key's setting.
  Mend it by keeping the slip as a file of its own, giving the picture alone to a fresh reader with the same prompt cut to that picture, and to a fresh scorer.
  Take out of the other picture's scores any remark the slip caused ("looks identical to").
- Run the angle probe after a carry-over too (v0.63). It was left out, and `gate_yaw.py` found after the screen that one angle was read in one picture only. A probe
  built for it (`$TPDB_WORK/v063/angle_fix.py`) was read and scored alone and added to the screen. Doing it before the screen is cheaper.
- A delete pattern for library files must also take the rider pieces (`~near`, `~far`). v0.63's first pass left the old pieces of a redrawn figure, and five probes
  were built with the old drawing. Comparing them with the bench's own pictures found it; they were rebuilt before the screen.
- A picture read alone is described at greater length (about 800 words, against about 485 in a group of eight). Leave such pictures out when words are compared.
- **The day can matter more than the repair (v0.63).** In the final test the odd spots fell by 91% in the 24 unchanged pictures and by 86% in the changed ones.
  A fall that the unchanged pictures share cannot be credited to a repair. A rise against the day can be (the seesaw man's hands on his handle: 0 of 5
  pictures, then 4 of 5).
- **A release whose test takes no figure keeps the cast, and proves it (v0.64).** All three cast drawings lost their blind test, so the cast, the library and the
  gallery are v0.63's files under the new tag and `BUILDER_VERSION` stays. The switches stay in the source at "O". Check that "O" still builds the last cast:
  build the cast from the new source into a scratch folder, compare the `.json` values (`$TPDB_WORK/v064/castjson_cmp.py`; the bytes differ in layout), render the
  last library again from it and compare by pixels (`lib_all.sh`, `lib_cmp.py`, `lib_noise.py`). v0.64: 721 of 812 files the same, 91 differ by 1 to 57 pixels of
  the renderer's noise, no mask and no size differs (`$TPDB_WORK/v064/lib_cmp.log`, `lib_noise.log`: keep both outputs).
- **The set's summary went stale in three releases (v0.60, v0.62, v0.63).** `carry_over.py` copies the last release's `showcase_summary.json` and rewrites only renamed
  rows, and `fix_summary.py` was not run after it: 2, 6 and 8 of 16 rows held older numbers than their records (`$TPDB_WORK/v064/summary_stale.py` reads each
  release's commit). Nothing reads the file, and the records were right. Run `fix_summary.py` after every carry-over (step 5).
- **A filler does not see an event's prop (v0.64).** The flower pots, moved to the fence's foot, came up right behind the painter's tin in one probe. The tin's
  role is "prop": `add_fillers` looked at scored things, the setting's own drawings, other fillers and kept zones. Revision 58 adds props. Only looking at every
  carried picture found it; no reader had seen that picture yet.
- **A forced set is the whole plan (v0.64).** `build_one(forced=...)` draws nothing beside what the set names. A set with one contradiction alone has too little
  content for tier 3, and every seed ends "estimate out of band ... pc~None". For pictures that only have to show one figure, force a whole small plan (a module,
  the event, two more events) and say in the write-up if the band was not asked (`require_band=False`).
- **Readers and scorers keep their model when the session's model changes (v0.64).** The session ran on another model than v0.57 to v0.63. Readers and scorers
  were started with the Agent tool's `model: "opus"`, and each one's own record was read for the model that answered (`$TPDB_WORK/v064/bench_readers_check.py`).
  Workers, analysts and the claims audit ran on the session's model. Say in the README which model read.
- **One sentence keeps a reader to one picture at a time (v0.64, K1 of v0.63).** "Take the pictures one at a time: open one picture, write its file, and only then
  open the next." All 24 readers of the bench did so (read, write, read, write in their records).
- **The first commit on a branch can set off git's housekeeping.** The empty commit that opens a release branch started `git gc --auto`: `.git` went from 12.0 GiB
  (41 packs, 39,443 loose files) to one pack of 2.89 GiB in some minutes. Let it finish; then `git fsck --connectivity-only`.
- **Old scratch folders can be gone.** `tpdb_work/v038` to `v061`, old zips, builds and cast copies were cleared from E: on 2026-12-04 (they are in the backup on
  C:). A `tools/cycle` script that names one of them is an old bench's own; `pixcmp.py` now writes into `$TPDB_WORK`.
- The app can refuse a keep-awake request. It holds the machine awake during a turn anyway; long jobs run in the background and report when they end.
- **Count the readers who name no cloud before the scores are read (v0.64).** Two of sixteen readers left the white clouds out of every one of their pictures that
  has them: 13 of the screen's 15 items under full marks, and one of the set's two (the other is the same reader's half mark). The habit is known (v0.57 to v0.59) and had been absent for four screens. A loop over the descriptions
  whose key has the cloud item, by reader, says so in a second. Do not read such a reader's pictures again: say whose the zeros are, and that the same pictures had
  full marks in the last screen where they are the same to the pixel.
- **The one-at-a-time sentence came with shorter descriptions (v0.64).** 385 words for 488 (482 without the two pictures that v0.63 read alone), with the same
  pictures but for three small repairs. Most likely it is the sentence: the drawing test's files, written with it, have 422 words for 500 in v0.63's. But word
  counts have moved between screens with no change of prompt, so say "came with", not "made". Word counts and odd-spot counts do not compare across that change.
  Two readers still went back to a file of their own (an Edit after the Write): that is no breach, but `$TPDB_WORK/v064/screen_readers_check.py` prints
  "readers not one picture at a time: 2" for it, so read the order it prints and say what the edit was (`reader_edits.py`).
- **Put rows whose drawing did not change into the old-complaints brief (v0.64).** The same brief on both screens' descriptions (`$TPDB_WORK/v064/mk_oldc.py`) had
  rows for the four drawings that lost their test. They moved as far as the repairs: the walk 4 of 123 pictures to 2, the doubted mark 8 of 28 files to 3, the
  sitter's other posture 3 of 3 pictures to 2, the paint tin 1 of 9 to 0. Other sources moved as much with no new drawing: the scorers' flags on the sitter (9 of
  9 items to 1) and a woman called a girl first (0 of 22 to 6, `who_cmp.py`). So the screen alone cannot show a repair of that size. Credit a repair on the
  drawing test, where both drawings are read in one round (the washing line: 4 of 12 readings, then 0 of 12), and say whether the screen agrees (the washing
  line: 3 of 5, then 0) or does not (the hose: 2 of 5 before and after, one reader each time). Do not put a rise down to the readers where the picture was drawn
  again (the washing taken down: 0 of 5 pictures to 4, and 3 of 10 readings to 6 in the drawing test). A claims audit by a fresh agent found these points.
- **A scorer may check its own output with one line of script (v0.64).** Three of five did, reading their own key and their own scores. `screen_scorers_check.py`
  lists such a call as BAD; read the command before calling it a breach.
- **The screen's helper scripts of v0.64 are in `$TPDB_WORK/v064`,** as they name this session's transcripts: `screen_ready.py` (which scorer ranges are fully
  described), `screen_desc_check.py` (sections, own setting, near copies, words), `screen_readers_check.py` and `screen_scorers_check.py` (model and files from each
  agent's own record), `cmp62.py` (two screens by carry-over verdict) and `mk_oldc.py` (the analysts' brief).
- **Keep a removal out of a build command.** A removal of a path outside the project is refused by the app's own check, and the refusal stops the whole command.
- **A rule's last try leaves a picture behind (v0.65).** The pram's rule looks for a place on the path, then for one clear of it,
  and tries the old rule last so that no picture is lost. One probe was drawn by that last try and stayed v0.64's to the pixel. The final test's one remark
  on a pram's place that its reader does not wave off is on that picture (v0.64's reader of the same pixels had none). When a rule falls back to the old
  one, list the pictures it draws that way before the screen (the carry-over calls them SAME, which hides them), and deal them anew or name them in the
  write-up.
- **A rule for one figure can push another into the fault it mends (v0.65).** In one test scene the pram's rule moved a standing man half onto the path's
  edge, and both readers of that picture said so. Look at the whole picture after a placement rule, not only at the figure the rule is for.
- **A fresh reader may not see the old fault at all (v0.65).** No reader of the bench called a part of the empty seesaw missing, the roller's head loose or
  the rod's grip odd with the old drawing (0 of 12 each; one reader of v0.64's screen had). There a new drawing can only lose. Say before the test what else
  counts as a gain (the seesaw: readers name its seats), and do not keep a drawing on a fault that nobody named.
- **One side count in some 200 will split by chance (v0.65).** The fisher's place was named in the unsure section in 10 of 12 readings of the old rod and
  2 of 12 of the new, and the two drawings differ by 13 to 26 pixels that show nowhere at picture size. Before a split is credited to a drawing, look at how
  far the two arms' pictures differ.
- **The blind numbers come from the names (v0.65).** One probe came back on another seed and so has another name. `vision/prepare_screen.py` sorts the
  names and shuffles them with a fixed seed, so the twelve park pictures between that probe's old and new place in the sorted list got other numbers than
  in v0.64. Set two screens against each other by name: `cmp62.py` does, and
  `$TPDB_WORK/v065/mk_oldc65.py` finds each row's pictures from the records (by template or element), so each test's brief has its own numbers.
- **Two analysts with one brief can apply a row differently (v0.65).** One counted a bulge of the hose as "another idea" where the other did not, they
  differed on what counts as naming the lamp post, and one counted a remark on the pram's place that its reader waves off ("minor") where the other set two
  such remarks apart ("harmless", "reads as normal"). The claims audit found the third: the write-ups had a fall from 3 of 6 pictures to 1 that one rule
  does not give. All three rows were counted again from the analysts' quotes by one rule, and the record says so. Give every
  row of the brief one example that counts and one that does not.
- **Every scorer ran a script, and one wrote its score file with one (v0.65).** All five checked their item ids with one line that read their own key and
  their own scores. One typed its notes for each item into a script that read the key for the ids and wrote a draft into a scratch folder; the scorer read the
  draft and wrote the score file itself, with two entries other than the draft's. Its marks are its own; read each command in the record before calling it a breach, and say in the write-up what was done.
- **The page's template holds two paragraphs written by hand (v0.65).** "What is new" and "What the final test found" in `scenegen/site_template.html` are
  each release's own text. The second kept v0.64's numbers and was found only in the preview. After the page is built, search `index.html` for the last
  release's item totals.
- **The last screen's column in a drawing test's table is not a rate (v0.65).** The pictures built again for the bench are picked because their readers
  remarked: the pots' six of 23 gave "4 of 6", and over all 23 the same rule gives 4 of 23, the fresh readers' own rate. Say under the table how each
  row's pictures were chosen.
- **Say that a repair "shows" only past the test's own margin (v0.65).** The write-ups called 2 of 12 against 0 of 12 a repair that shows, a few lines
  from "a gap of one or two is chance". Where both tests point one way and neither is past its margin, say that. Count a waved-off remark ("minor",
  "harmless") the same way in both tests, and name the rule beside each count when two tests count differently.
- **The README template lost two placeholders at v0.60** (`__INSPECTION__`, `__CALIB_NOTE__`), so those two text pieces printed nowhere in v0.60 to
  v0.64. They are back in v0.65's. After `fill_readme.py`, check that every key of the text JSON has left a trace in the README.
- **The screen's helper scripts of v0.65 are in `$TPDB_WORK/v065`:** those of v0.64 under the same names, `cloud_check.py` (the readers who name no cloud,
  before the scores are read), `iso_refresh.py` and `mk_oldc65.py`.
- **Write each bench row's remark and its harm down before any description is read (v0.66).** The runner's remark fell from 7 of 24 readings to none,
  and by that count alone the rule would have been kept. The rule written beforehand also named a harm (another thing said to stand oddly or in the
  runner's way), and that rose from none to 7. A fall with a harm of its size is not a gain, so the rule was not taken. Without the harm on paper first
  it would not have been counted.
- **A rule that only refuses a place can change the whole picture (v0.66).** In four of the runner's five test scenes the rule found him no place, the plan
  was given up and the scene was planned anew: the runner came to the foreground, and in one he runs at a flower bed. Such a row compares whole pictures,
  not one moved figure. Before the bench, list for each pair whether both arms kept one plan, and say in the write-up where they did not.
- **Keep what a lost row shows on the side (v0.66).** With the runner in the foreground no reader offered a jump, a leap or a hover (0 of 19 readings,
  for 12 of 24 where he stands farther back). That is a lead and not a result, as those pictures differ in more than his depth. It is the next thing to try, and it came from a row that lost. Write such a finding into the next list
  at once.
- **A gain of one reading does not hold in the screen (v0.66).** The lean of the barrow's pusher was kept on 2 of 18 readings against 1 of 18, and the
  bench's three readers of the one picture it was for all had him push. The screen's reader of that picture has him pull the barrow again. The write-up
  called the gain small and within chance, and it was. Give each row's rule a least fall (three readings or more, and in more than one picture) before
  a drawing is kept on it, and where a drawing is kept on less, say that the screen may not agree.
- **Read the cloud count by reader, not its last line (v0.66).** `cloud_check.py` ended with "readers with none: []" while one reader had named a cloud
  in 1 of its 7 pictures. Six of the screen's eleven items under full marks are that reader's clouds. The script should also print every reader under half.
- **After a rule loses its last try, a record of the last release can fail to build, and the carry-over says which (v0.66).** `carry_over.py` called one
  probe FAILED: the picture that the pram's last try had drawn. A new probe with the same events took its place (`tools/cycle/probes.py` printed
  `SHORT {}` afterwards, and `probe_angle.py` too). Its name sorts elsewhere, so six pictures have other blind numbers; compare by name.
- **A `cd` inside a compound command moves the session's folder (v0.66).** Commands that went into `assets` and into the work folder left the next
  command there. Start every command with a `cd` to the repository's root.
- **Look at the System log for disk events during a build, and check again what was written (v0.66).** The stick logged one retried operation (provider
  "disk", id 153) while the set was built. Nothing was lost: the cast folders matched v0.65's by hash, the pictures that the carry-over calls SAME were
  v0.65's files, `verify_all.py` and `verify_probes.py` passed after the event and `git fsck` was clean. No repair was run; that is Sam's to decide.
- **Every scorer again ran one short script, in one command (v0.66).** Each compared its item ids with its key and printed its means, reading only its own key and its
  own scores (`$TPDB_WORK/v066/scorer_cmds.py` prints each command in full). `screen_scorers_check.py` flags any such call; read the command before
  calling it a breach.
- **The screen's helper scripts of v0.66 are in `$TPDB_WORK/v066`:** those of v0.65 under the same names, `mk_oldc66.py` (the old complaints, with seven
  new rows), `screen_detail.py` (every item under full marks, every call, name word and odd spot, with what the same picture had in the last screen),
  `flags_cmp.py` (the scorers' flags by event, two screens side by side) and `scorer_cmds.py`.
- **Quote a reader's sentence to its end before a count rests on it (v0.66).** The record cut one remark on a pusher on the grass before "; he is not near
  enough to the water to seem in danger" and said that the reader says no more of it. The claims audit found it. A row like "not waved off" needs the whole
  sentence, and where it can be counted both ways the record gives both.
- **A cause is not in the count (v0.66).** The audit found three causes stated where only a difference was seen: the pusher's stride, the runner's depth and a
  moustache that "goes with the picture" (the same readers' batches hold those pictures in both screens). Write what the readers wrote, and call the rest a lead.
- **The README template's stretch before the screen's section holds two fill-in marks (v0.66).** `__INSPECTION__` and `__CALIB_NOTE__` were dropped when that
  stretch was written anew, as in v0.60. After `fill_readme.py`, check that every key of the text file left a trace in the README.
- **A row decided on the least fall its rule takes hangs on single hedged lines (v0.67).** The runner's remark fell from 4 readings to 1, the least the rule
  took. One reader of the new placing wrote of two pictures that the speed lines could read as coming from the bench ("could briefly read as coming from the bench", in one of them), and the analyst left both
  unsure; counted, they would have failed the row. Before any description exists, write into the row how a line counts that offers the remark and takes it
  back in one sentence, and give the brief one such example.
- **Name a catch-all in a row's harm (v0.67).** Any thing that only the new arm's readers call a hazard or odd. A rock "someone might trip on" (4 readings
  for none) stood outside the runner's harm as it was written.
- **Read the old drawing alone on new pictures before a repair for one picture's remark (v0.67).** The barrow's row spent 48 readings to learn that v0.66's
  drawing draws no such remark on six new pictures: the remark lives in one picture. A dozen readings of the old drawing first would have shown it.
- **A repair that takes one detail away and adds another will have the new detail named and doubted (v0.67).** The opening in the leaves was named in 19
  of 24 readings and doubted in 14. Prefer a repair that adds no new shape; where one is added, the harm row must name it (it did, and it decided the row).
- **A rule that keeps the old place as its last try changes no old picture (v0.67).** So the carry-over is SAME throughout, and without probes of its own the
  final test would read nothing the rule drew. Build its own probes, picked by a rule written down (the first seed on which the rule's own try moved him), not by looks. Count on new seeds
  how often the rule's own tries place him and how often the last try does (`$TPDB_WORK/v067/rule_probe_try.py`). Of 35 park seeds with the bench under
  him and the feeder placed first (the drawing test's pair search), the rule brought the runner forward in 6; of the new probes' fourth set, in 1 of 5.
- **This shell's `tail` takes `-n N`, not `-N` (v0.67).** A chain with `&&` after a failed `tail` skips the rest without a word (a library comparison was
  skipped once), and a background command that ends in a failed `tail` reports "failed" though its jobs ended well. Read the jobs' own JOB_EXIT lines, and
  check that each log a chain should write exists.
- **Take a check script's picture ranges from the keys (v0.67).** `screen_scorers_check.py` had v0.66's ranges written in it, and its first run flagged all
  five scorers. The ranges are in `keys_<x>.json`.
- **Count how the pictures are dealt (v0.67).** The readers get their pictures by the order of the names, and one reader held three of the seesaw's five
  pictures. It read the girl up high as ordinary play in two of them, and those two zeros failed the event, in pictures that had full marks in v0.66. Step 7
  now runs `tools/cycle/deal_check.py` after `make_readers.py`.
- **A clothes pattern misses a sleeve word (v0.67).** `who_cmp.py`'s "purple top" did not match "purple short-sleeved top" and printed "no line" twice. It
  now allows a sleeve word. When it prints "no line", read the lines.
- **Odd spots rise with the scorers, not only the drawings (v0.67).** In the 123 pictures that did not change, the scorers' odd spots went from 20 to 35,
  and two of the five scorers logged 26 of the 38. Count odd spots by scorer before a rise is read as the drawings'.
- **The session's model changed mid-release (v0.67).** At Sam's ask the session moved to Opus 5.5 after the screen, as Sam's Fable usage had run out. Readers, scorers
  and bench readers were Opus 5.5 throughout; the workers, the bench's four analysts and the two old-complaints analysts ran on the session's earlier
  model (Claude Fable 5.2); the claims audit ran on Opus 5.5. Say in the record which model did what.
- **The screen's helper scripts of v0.67 are in `$TPDB_WORK/v067`:** those of v0.66 under the same names, `mk_oldc67.py` (the old complaints, with four new
  rows), `cmp62.py` (the two screens by name), `byname.py` (the blind numbers of two screens, by name, with each picture's reader) and `qcheck.py`
  (every quotation of a record, looked up in the descriptions and scores of two screens).
- **Deal the pictures apart (v0.68).** `make_readers.py --spread` gave the seesaw's five pictures to five readers, and all 15 items had full marks on the
  pixels whose two zeros failed it in v0.67, when one reader held three. Before that, the five pictures were read again by fifteen fresh readers, one
  picture each, under a rule written first (stuck in 12 or more of 15): 14 of 15. Read a failed event's own pictures again before any drawing changes.
- **A repair can be read on its own pictures and new probes at once (v0.68).** The open hand changed three pictures; four probes picked by a rule (the
  first seed on which the wave and a partner event of the drawing test placed) took the wave from three pictures to seven, so one half mark no longer
  decides the event.
- **Remarks on unchanged pictures come and go with the readers (v0.68).** On 124 pictures that are v0.67's to the pixel, four remarks of v0.67's list
  drew none (the slide's hover, the tipped duck, the kicker, the kneeler), the walker's fell from 7 to 1, and two remarks of v0.66 came back in one picture each (the runner by
  the bench, the barrow pulled). This test's readers wrote 567 words a description (410) and offered 94 second readings (58). Put a remark on the list
  when it is named in two tests or in the drawing test, and say so beside it.
- **Look up a quotation's figure before a record names it (v0.68).** The drawing test's picture 94 and the final test's picture 105 are one man (by name,
  in both key maps); a first draft called them two men. Compare pictures of two tests by name only.
- **`who_cmp.py`'s pattern for the woman in yellow missed a sleeve word (v0.68).** "yellow short-sleeved dress" and "yellow sleeveless dress" printed "no
  line" in seven files. The pattern now allows a sleeve word, as v0.67 did for the woman in purple; the earlier screen's count is the same with it.
- **A rule for a trial drawing stays only if it changes nothing without it (v0.68).** `templates.DUCKFIT68` mends the bread's arc for the trial duck. With
  the release's duck, five pictures built with it in place were identical to v0.67's to the pixel, and `verify_all` and `verify_probes` rebuilt all 131.
- **The screen's helper scripts of v0.68 are in `$TPDB_WORK/v068`:** those of v0.67 under the same names (with v0.68's picture ranges and this session's
  transcript), `mk_oldc68.py` (the old complaints, with seven new rows, L1 to L7), `prior_would_move.py` and `iso_refresh.py`.
- **A release may take nothing (v0.69).** Both placings tested failed the rule, so the switches stay at `O`, revision 63 places as revision 62, and
  the carry-over is SAME for all 131 records. Carry the cast over as copies (`out069`, `lib069`, `gallery069` = v0.68's, checked by md5, file by file),
  bump `GENERATOR_VERSION` but not `BUILDER_VERSION`, and still run the whole cycle: verify, calibration (the same bytes), prune, validate, combos.
- **The same pictures and the fixed seed deal the same bundles (v0.69).** `make_readers.py --spread` gave 17 of 17 readers v0.68's reader's very
  pictures. That made the final test a clean repeat, and a measure of chance: of 76 rows of old complaints, 42 kept their count and 34 moved, five by
  three pictures or more, both ways. Say so beside any count that moved; to read the same pictures with other bundles, change the seed.
- **Count the counting too (v0.69).** A second analyst counted the last release's descriptions with the same rows (`oldc_brief_v<PREV>.txt` under the new
  brief): 72 of 76 rows the same, four by one picture. `oldc_cmp.py` sets the counts side by side by row (until the audit it read only the
  row ids with a digit, 67 of 76, and left out the seesaw's; one analyst writes R4a where another writes R4 (a): read its unmatched rows), and `oldc_quotes.py` looks up every quote in its
  own description file (a quote cut with "..." piece by piece).
- **Run the blind check before the bench, not after (v0.69).** It was left out before v0.69's drawing test, looked at afterwards, and run once
  before the carry-over, but not again just before the screen's readers. Put it first in the bench's own steps, and run it again just before the screen.
- **A reader's mended line can touch a complaint (v0.69).** The thirteenth reader took out of a file it had just written that the barrow's man "could
  also be read as him walking while looking back". The one-at-a-time order held, and the analysts count the file as it stands; but read every Edit in
  the readers' records (`screen_readers_check.py` prints the order; the Edit's old and new text is in the record) and say what it changed.
- **`screen_scorers_check.py` takes letter=id pairs (v0.69)**, not a comma list as the readers' check does. Any shell command a scorer runs is listed as
  BAD: read each one and say which files it touched (v0.69: only the scorer's own scores, summary and key).
- **Start long jobs in the background with their own shell (v0.69).** `scenegen.combos` started with `&` inside a foreground command was cut off when
  that shell closed (exit 120); run on its own it ended with exit 0 and the repo's values.
- **The screen's helper scripts of v0.69 are in `$TPDB_WORK/v069`:** those of v0.68 under the same names (with this session's transcript), `cmp63.py`,
  `mk_oldc69.py` (the old complaints, with one new row, L8), `oldc_quotes.py`, `oldc_cmp.py`, and the drawing test's `new_pairs.py` and `bench_prepare.py`.
- **A drawing that takes a thing away needs its harm set down with care (v0.70).** SWINGSHADE `B` takes the swing's shadow out. A reader calls a
  missing thing odd only if it looks for it, so the drawing test's "a shadow said to be missing" (0 of 18) shows that no reader did, not that none
  would. Two things follow. Add a row for the missing thing to the final test's old complaints (v0.70: L9), so the whole set is counted. And write
  down before any answer which new readings of what stays count as harm: v0.70's catch-all counted only what is called odd, wrong, unclear or a
  hazard, and five readings of the motion lines as "decoration" or bouncing, counted beside the rule, would have kept the old drawing had they
  counted as harm (`isolation_v070.md` says so; L10 counts them in the final test).
- **A part added to a scored thing goes in its own element (v0.70).** The ball's second arm, first drawn inside the ball's scored drawing, made the
  grey check read it as part of the ball, and two pictures were planned anew. Drawn as its own background element just above the ball's drawing,
  every picture kept its plan. Before the bench, rebuild the row with the switch alone and check with `regen.py` that templates, cast and places are
  the same, and with `pixsame.py` that only the changed part's box differs.
- **Look at a new part where the picture is small (v0.70).** The fish's arm, first at the branch's outer end, stood at the crown's edge and once in
  the sky, and turned upright it read as a post. Moved to the inner end, it leans into the leaves.
- **Check the names `patch_base.py` writes (v0.70).** The previous release's script moved on by one left two names one release behind (a flaw
  list and a library folder). Grep for the old tag after it runs.
- **`prompt_given.py` takes an ids-only file (v0.70).** The scorers' ids file holds letter=id: `cut -d= -f2` first. The scorers' prompt files end in
  a newline that is not sent (v0.67 to v0.70); the rest is word for word.
- **`cmp64.py` reads the carry-over's verdicts from the work folder (v0.70):** copy `scenes/carry_over.json` and `probes/carry_over.json` to
  `$TPDB_WORK/v070/carry_scenes.json` and `carry_probes.json` after the carry-over.
- **The page shows a drawing of the scene before and after with a `crop:` entry in `FIXES`** (`old.png@x0,y0,x1,y1>new.png@x0,y0,x1,y1`; v0.70 cuts
  the swing out of v0.69's and v0.70's picture 118). The old picture must still be on disk when the page is built (`probes_v069`).
- **The screen's helper scripts of v0.70 are in `$TPDB_WORK/v070`:** those of v0.69 under the same names (with this session's transcript), `cmp64.py`,
  `mk_oldc70.py` (the old complaints, with two new rows, L9 and L10, both on the swing's six pictures), and the drawing test's `bench_prepare.py`.
- **When nothing is drawn, change the deal (v0.71).** `tools/cycle/make_readers.py --spread --seed N` deals the pictures; the default, 68, gives
  v0.68 to v0.70's deals again (check: with the default, the prompts are the last release's byte for byte but the folder). v0.71 used 71: no reader
  had the last test's bundle, and the old complaints moved about as much as with the same bundles (46 of 78 rows the same, against 42 of the same 78), so the
  deal adds nothing that can be seen beside the readers' own chance. To compare drawings, keep the seed.
- **Read a row that splits one figure two ways by its sum (v0.71).** R8b (a) and (b) (the man in red's mark named plainly or doubted) and S (c) and
  (d) (the seesaw's girl stuck plainly or with a hedge) moved by three to six pictures each between two tests of the same pixels, while their sums
  moved by one at most. One file can sit in both of R8b's columns (v0.70's picture 3): count files, not ticks.
  And two analysts can file one picture two ways (105, whose reader calls the man in red "a woman": v0.70's analyst counted it, v0.71's
  did not). Check the rows that moved most against the readers' own files.
- **Full marks on every item leave the score no room (v0.71).** 1,352 of 1,352: a better drawing can no longer raise the score. Only the drawing
  test, the scorers' flags and odd spots, and the old complaints can show it.
- **The check scripts take an ids-only file in reader order (v0.71).** Writing `N=id` lines is fine for the record, but `prompt_given.py` and
  `screen_readers_check.py` need the ids alone: `cut -d= -f2` (keep the numbered copy). `gate_yaw.py` needs its arguments
  (`vision/v071 scenes,probes`); `summarize.sh` takes none.
- **`oldc_quotes.py` reads a count in a quote line as a picture (v0.71).** Row E has one picture (20), and the analyst wrote "(a) 1/1: ..." under
  "### E (picture 20)": the script looked in picture 1 and missed both quotes. Look up such misses by hand (`grep -il` over the descriptions).
- **The screen's helper scripts of v0.71 are in `$TPDB_WORK/v071`:** those of v0.70 under the same names (with this session's transcript),
  `mk_oldc71.py` (v0.70's brief, word for word but the folder) and `cmp64.py` (copy `scenes/carry_over.json` and `probes/carry_over.json` to
  `$TPDB_WORK/v071/carry_scenes.json` and `carry_probes.json` first).
- **New probes on a carried folder need seeds of their own (v0.72).** `tools/cycle/probes.py NEED FIRST_SEED` takes the first seed as an option
  now; the default, 23000, gives the earlier passes again. The carried probes use seeds 23001 to 40601, so v0.72 ran `probes.py 5 72000` (new
  names from 72001). Then `probes.py 3 72000` and `probe_angle.py 2` on the full folder must build nothing (SHORT {}).
- **New probes renumber every picture (v0.72).** `prepare_screen.py` numbers the pictures anew, so the old pictures keep their pixels but not their
  numbers. Compare two tests by name through each test's `key_map.json`: `cmp72.py`, `flags_cmp.py old|new` and `oldc_byname72.py` do. The
  old-complaints brief's picture lists must be rebuilt for the new numbers; `mk_oldc72.py` checks that the last test's lists rebuild its brief
  letter for letter and that each row's old pictures are the last test's by name.
- **Read a row's own words when its count jumps (v0.72).** P2 asks for a kite string "called odd"; this test's analyst counted six strings: four that
  readers only described (slack or looping, or passing the fence) and two that they called odd. Report the count by the row's words, and say both.
- **A remark that comes back in one picture test after test: look at the picture as well as the drawing, and at the record further back (v0.72).**
  The man in red who waves was called a woman, or a person, in ten tests running (v0.63 to v0.72), mostly with his hair tied back, and the lists
  filed it as a word for the figure, under the wave and then under the mark under his nose. A crop of the figure in the picture beside its
  library drawing showed a fence seam behind his neck, running down from the back of his hair. But v0.61's and v0.62's readers called the same
  figure, in the same place, a man with a moustache, so the seam is at most a cue. It was not tried.
- **The scorers' ranges are set by hand in `screen_scorers_check.py` (v0.72).** Its `RNG` holds each scorer's first and last picture; six scorers
  over 149 pictures took 1-25, 26-50, 51-75, 76-100, 101-125 and 126-149. Check it against `make_scorers.py`'s split before the scorers start.
- **The screen's helper scripts of v0.72 are in `$TPDB_WORK/v072`:** those of v0.71 under the same names, `mk_oldc72.py`, `cmp72.py`,
  `flags_cmp.py` and `oldc_byname72.py` (copy `scenes/carry_over.json` and `probes/carry_over.json` to `$TPDB_WORK/v072/carry_scenes.json`
  and `carry_probes.json` first).
- **A second reading of the same pictures (v0.73).** When a list asks whether a jump holds, carry every picture to the pixel, add no probe and
  deal again with a new seed (`make_readers.py 19 --spread --seed 73`). With no new probe, `prepare_screen.py` gives every picture its old
  number and the keys the same values, so the scorers' prompts are the last test's but the folder. The two tests are still compared by name
  (`cmp73.py`, `flags_cmp.py`, `oldc_byname73.py`); `cmp73.py` also reports how many pictures changed their number (0 here).
- **Check the analyst's quotes by hand where the script cannot find them (v0.73).** `oldc_quotes.py` files a quote under the first picture
  number on its line, and it does not undo escaped quote marks. Look each missing quote up with `grep -F` in the picture it names; all six
  that it missed this time were there.
- **Two analysts may draw a row's line differently (v0.73).** v0.73's analyst counted jumpers said to be in the air under P4, and fishers
  placed well back from the pond under R6b where the reader called it fine; v0.72's did neither. v0.72's and v0.73's analysts both counted
  slack kite strings under P2; v0.71's did not. Before calling a row's jump a finding, read its quotes against the row's own words.
- **The screen's helper scripts of v0.73 are in `$TPDB_WORK/v073`:** those of v0.72 under the same names, `mk_oldc73.py`, `cmp73.py`,
  `flags_cmp.py` and `oldc_byname73.py`.
- **A third reading of the same pictures (v0.74).** A jump that held in a second test may still be chance: the pointer's target ran 4, 4
  and then 2 of 5. Three readings of the same pixels give the size of chance: a row of old complaints moves by up to seven pictures
  between two tests, and a sum over files (the man in red's mark) by eleven. A fourth reading would measure the same again, so the next
  test that should move a row is one where something was drawn or placed. Before comparing a sum across tests, check that each analyst
  put the same pictures in it: v0.73's analyst counted the waver's own picture under the man in red's mark, the others did not.
- **A reader may reword the file it has just written (v0.74).** The prompt allows a change before the next picture is opened.
  `screen_readers_check.py` lists each reader's writes, edits and reads; check by hand that an edit comes before the next picture's read,
  and note it in the list's K1.
- **Scorers may run their checks from the session's scratch folder (v0.74).** `screen_scorers_check.py` flags every command as outside;
  read each by hand and check that it touches only the scorer's own files.
- **The screen's helper scripts of v0.74 are in `$TPDB_WORK/v074`:** those of v0.73 under the same names (`flags_cmp.py` now sets v0.73
  beside v0.74), and `copy_cast.py`, `mk_oldc74.py`, `cmp74.py`, `oldc_byname74.py`, `who_split.py` (the who-words picture by picture, old
  pictures and new) and `analyst_check.py` (the analyst's calls and the session's model, from their own records).
- **`gate_yaw.py` also writes (v0.74).** Besides printing, it rewrites `vision/v0XX/gate_yaw.json`. An audit brief that calls the count
  scripts read-only should leave it out.
- **A reader may change an earlier file after it opens the next picture (v0.75).** `screen_readers_check.py` shows it as an E after the next
  R. Read the edit: if the next picture could have caused it (v0.75: the same boy's cap, seen again), put the file back to the reader's own
  first write, taken from its record, before any score exists. Check that the first write plus the edit gives the file the reader left, and
  keep the edited copy outside the folder the scorers read.
- **Count the clouds by sky clouds (v0.75).** `cloud_check.py` matches the word, so "a little dust cloud" passed for a white cloud. A
  scorer found it. Leave out dust, smoke, steam, spray, mist and water clouds when the count is read.
- **A placing rule for one picture can be tested on new pictures (v0.75).** 103's fault was in one picture of the release, and the rule asks
  for a fall in more than one. New pictures were built until five more showed the same fault by a survey's test, picked by a rule written
  down before any reader saw one (a fixed order, the first in which only the man moves, no two alike). Searches for the man in red alone kept
  4 pictures in 372 builds; widening them to every short-haired man of the garden kept the same four, and running two searches further gave
  the fifth (all five the man in red). Take such counts from the search logs, not from a note written while the searches ran.
- **A rule's keep-clear zones can stop the figure it is moving (v0.75).** 103's waver could not move at first: its own wave zone blocked
  every place. Zones that the figure's own event already overlaps (round the figure, a box or a dog) are no longer held against its move.
- **A rule that reads a thin gap must read its edges (v0.75).** Read at its middle only, a fence gap still came out beside the neck after
  some moves. Read it with one unit of the board's outline on each side, then check the moved picture by eye before any reader sees it.
- **The screen's helper scripts of v0.75 are in `$TPDB_WORK/v075`:** those of v0.74 under the same names, `mk_oldc75.py`, `cmp75.py`,
  `flags_cmp.py`, `oldc_byname75.py` and `who_split.py`; the bench's own are `new_pairs.py`, `seam_survey.py`, `band_try.py`,
  `bench_prepare.py`, `bench_tally.py` and `bench_blind_check.py`.
- **`who_called.py` takes the first line that holds the clothes word (v0.76).** With "red" it caught an older woman's red camera strap
  and a woman's red shoes, and counted "woman" twice for the man in red. Give the word with its garment (`"red (t-?shirt|top|shirt)"`) and
  read the lines with `full` before a count goes into a write-up.
- **Compare an analyst's row with the last one's line before reading a jump (v0.76).** The kite's string went from 5 to 0 because this
  analyst did not count slack strings; counted the earlier way it was the same five pictures. Read the row's quotes and "apart" lines in both
  files before a row that moved by three or more goes into the list.
- **The screen's helper scripts of v0.76 are in `$TPDB_WORK/v076`:** those of v0.75 under the same names, with `mk_oldc76.py`, `cmp76.py`
  and `oldc_byname76.py` for v0.75's three. `gate_yaw.py` is `tools/cycle/gate_yaw.py`, not under `vision/`.
- **Tell the old-complaints analyst to read the files itself (v0.77).** The first analyst given the brief started five forks of itself
  (Agent, `subagent_type: "fork"`), about thirty files each, and merged their notes. `analyst_check.py` shows it as Agent calls and as
  fewer than 149 description files read. Every table counts one analyst per test, so that count was set aside and a second analyst was
  given the pointer prompt with one sentence more: "Do all the reading yourself: start no other agent and no fork." Put that sentence in
  the pointer prompt from the start. Before another analyst starts, move a set-aside result file and its scratch files out of its reach.
- **Two counts of the same files measure the counting (v0.77).** The forked count and the second analyst's agreed on 75 of 79 rows, the
  other four by one or two pictures; between two tests on the same pixels 42 to 50 rows keep their count. A row that moves by three or
  more between tests is the readers, or an analyst's line that the quotes show (`oldc_cmp.py A.md B.md` sets two counts side by side).
- **The screen's helper scripts of v0.77 are in `$TPDB_WORK/v077`:** those of v0.76 under the same names, with `mk_oldc77.py`, `cmp77.py`
  and `oldc_byname77.py` for v0.76's three. The set-aside count is `oldc_v077_forks.md`, its forks' notes are in `oldc_forks_parts/`, and
  `oldc_forks_vs_second.log` sets the two counts side by side. `forks_check.py` reads the forks' own records (model, files, pictures).
- **Fresh probes, when the list says leave (v0.78).** Keep the set and carry it over as usual; move the old probes aside with the swap
  and build new ones on new seeds: `tools/cycle/probes.py 5 SEED` (`SEED` is the first seed - 1), then
  `TPDB_SEED0=<a later block> tools/cycle/probe_angle.py` for the animal angles, so that they do not start on probes.py's seeds
  (v0.78: `probes.py 5 78000` and `TPDB_SEED0=78400 probe_angle.py 2`, then 78100 and 78500; `more_probes.py` reads `TPDB_SEED0` too). `build_one` tries seed,
  seed+1000, ..., seed+5000, so a probe's name is the seed that placed and the names run well past the first seed: v0.78's started at
  78001 and its names end at s83104, so the next fresh set starts at 84001. Check the new names against every earlier `scenes*`,
  `probes*` folder and key map before the screen (`$TPDB_WORK/v078/names_check.py`), and look at every new picture, four to a sheet
  (`sheets.py`).
- **`probes.py` can run out of rounds (v0.78).** Its first pass (80 rounds) left 13 event types short, the seesaw at none because its
  child groups found no free child. A second pass from another seed counts the probes already in the folder and fills the rest. Run
  `probe_angle.py` after each pass and check that it reports `SHORT {}`.
- **New probes change the comparisons (v0.78).** The set keeps its pixels but not its blind numbers, so compare it by name; compare the
  probes as rates (per 100 items, per picture). Build the old-complaints brief's picture lists from the records of the new test
  (`mk_oldc78.py`, through `$TPDB_WORK/v070/mk_oldc70.py`), after checking that the same code rebuilds the last brief to the letter; a
  row with no picture says "Pictures: none." The scorer check (`screen_scorers_check.py`) holds the scorers' ranges in `RNG`: set them
  to this test's `make_scorers.py` ranges, and give it letter=id arguments. Give `screen_readers_check.py` a `-` for each reader not
  being checked, so that the others keep their numbers.
- **The screen's helper scripts of v0.78 are in `$TPDB_WORK/v078`:** those of v0.77 under the same names, with `mk_oldc78.py`,
  `cmp78.py` and `oldc_byname78.py` for v0.77's three, and `names_check.py`, `sheets.py` and `build.sh` for the fresh probes.
- **A second fresh set of probes (v0.79).** Run as v0.78's, from `$TPDB_WORK/v079/build.sh`: `probes.py 5 84000`, then
  `TPDB_SEED0=84400 probe_angle.py 2`, then `probes.py 5 84100` and `TPDB_SEED0=84500 probe_angle.py 2`. The first pass left 16 event
  types short again (the seesaws, the sandbox and the slide at none); the second filled them, and the last `probe_angle.py` reported
  `SHORT {}` with nothing to add. The names end at s88034, and no earlier probe has a seed from 90000 to 95999 (the one earlier name there, v0.19's
  T4_street_s91001, is a tier-4 street, which no probe's name can be), so the next fresh set starts at 90001.
- **A row that rises on new pictures is read on a second set before anything is drawn (v0.79).** Write the condition into the list
  before the test, in numbers (v0.78's: a drawing test only if 3 or more of the new swing pictures have it). v0.78's swing had it in 3 of
  4; v0.79's new swing pictures had it in none, so nothing was drawn.
- **Tiles that touch on a contact sheet can look like one picture (v0.79).** A person seen twice on a sheet was two tiles side by side.
  Before calling a person or a thing doubled, open the picture alone and check its record.
- **The screen's helper scripts of v0.79 are in `$TPDB_WORK/v079`:** those of v0.78 under the same names, with `mk_oldc79.py`,
  `cmp79.py` and `oldc_byname79.py` for v0.78's three. `screen_scorers_check.py` has this test's ranges in `RNG`. `quotes_flaws.py FILE`
  looks up every quote of a write-up in the descriptions and scores of this test and the last, before `check_quotes.py` runs.
- **A third fresh set of probes, and the washing line by hand (v0.80).** Run as v0.79's, from `$TPDB_WORK/v080/build.sh`:
  `probes.py 5 90000`, `TPDB_SEED0=90400 probe_angle.py 2`, `probes.py 5 90100`, `TPDB_SEED0=90500 probe_angle.py 2`. The first pass
  left 19 event types short (five at none: the two seesaws, the sandbox, the slide and the washing line). The second filled all but the
  washing line, whose three groups all failed (the washing line not placed, or no scene cast), and the set has no washing line of its own. So `more_probes.py`, with its v0.49
  garden groups left as they are, built its five (`TPDB_SEED0=90600`, `$TPDB_WORK/v080/more.sh`), each on its group's first seed. Draw
  the contact sheets only after the last builder has ended. The names end at s94051; no earlier picture has a seed from 96000 to 101999,
  so the next fresh set starts at 96001.
- **A row can move because the counting moved (v0.80).** Before a rise or a fall is written as the readers' or the pictures', read the
  analyst's quotes for the row and the lines it listed apart. v0.80's analyst counted a slack kite string only where the reader calls it
  odd; v0.79's counted every slack loop a reader describes. The row fell from 5 to 2 of 10 with the slack string described as often as
  before. Note in K7 which way each analyst went wherever the brief leaves a choice.
- **Count from the gate, and check a history before writing it (v0.80).** The records list the fence painter as an event in 5
  pictures, but the gate counts the type in 11: the six pictures of the dog's paint tracks hold a painter too, whose items carry the
  fence painter's tag. So the types in exactly five are 51 by `gate.json` and 52 by the records' event lists. Take such counts from
  `gate.json`. A claim that a screen is the first or the most of anything is read against the earlier READMEs' text
  (`vision/readme_v0*_text.json`) before it is written: every item at full marks had happened in v0.63, v0.71 to v0.74 and v0.77.
- **The screen's helper scripts of v0.80 are in `$TPDB_WORK/v080`:** those of v0.79 under the same names, with `mk_oldc80.py`,
  `cmp80.py` and `oldc_byname80.py` for v0.79's three, and `quotes_flaws.py` set to this test and the last. `screen_scorers_check.py`
  has this test's ranges in `RNG`. This time the scorers' prompt files were sent with their last newline, which v0.67 to v0.79 left off:
  `prompt_given.py` says WORD FOR WORD when it is sent, and DIFFERS only by the file's last newline when it is not.
- **A fourth fresh set of probes, and the windy hat by hand (v0.81).** Run as v0.80's, from `$TPDB_WORK/v081/build.sh`:
  `probes.py 5 96000`, `TPDB_SEED0=96400 probe_angle.py 2`, `probes.py 5 96100`, `TPDB_SEED0=96500 probe_angle.py 2`. The first pass
  left 35 event types short (four at none: the two seesaws, the sandbox and the slide). The second filled all but the windy hat, left
  in one picture: each of its groups lost to a partner. `more_probes.py` (`TPDB_SEED0=96600`, its groups as they are,
  `$TPDB_WORK/v081/more.sh`) built two in the park; its street group failed eight seeds on the sweep and its garden group eight on the
  rake. `extra_probes.py 96700` with the two park groups that had worked built the last two on fresh seeds. The names end at
  s101026; no earlier picture has a seed from 102000 to 107999, so the next fresh set starts at 102001.
- **Copy the carry-over record before the comparison (v0.81).** `cmp81.py` reads the set's carry-over verdicts from
  `$TPDB_WORK/v081/carry_scenes.json`, which is `carry_over.py`'s `carry_over.json` in the new scenes folder (after the swap,
  `scenes/carry_over.json`). The v0.70 lesson asks for this copy and v0.80 made it by hand, but `build.sh` does not, so
  v0.81's first run stopped. Put the copy in `build.sh`, right after the carry-over.
- **Look at the picture when an item is under full marks (v0.81).** v0.81's one item under full marks is a setting item, "There is
  a tree", which no gate counts: `flags_cmp.py all` and `flags_cmp.py probes` show it as `setting ... 1 under 1`. Read the description,
  then look at the picture before writing it as the reader's miss or the drawing's; here the tree stands plainly behind the house.
- **The screen's helper scripts of v0.81 are in `$TPDB_WORK/v081`:** those of v0.80 under the same names, with `mk_oldc81.py`,
  `cmp81.py` and `oldc_byname81.py` for v0.80's three, and `quotes_flaws.py` set to this test and the last. `screen_scorers_check.py`
  has this test's ranges in `RNG`; it flags every shell command a scorer runs, so read each by hand (this time two scorers ran their count
  from the session's scratch folder, one with a check script it wrote there). `oldc_quotes.py` looks a quote up in the first picture
  its line names, so a quote the analyst gives as "e.g. 27" after a list that starts with 18 shows as not found: read it by hand.
- **Check how the readers ran before comparing two tests (v0.82).** The model's name, the effort setting and the prompts can be the same and the
  readers can still work in another way. v0.82's thought 0.3 seconds a picture, where v0.70 to v0.81 had 2.9 to 3.8, on a newer version of
  the app; 18 parts of fifteen side rows left their range at once, some on the set's same pixels. When the readers are back, run
  `reader_table.py 70 83` in `$TPDB_WORK/v082` (first and last test): one row a test with the app's version, the effort setting, and the
  thinking steps, thinking time and output a picture. `reader_env.py` adds the picture sizes, and `reader_sent_diff.py` sets side by side
  what a reader of each test was sent before its first answer. All three read the agents' own records; set the folder at their top to this
  session's. If the readers ran differently, the marks still compare, but no side count is credited to a drawing, a placing or a picture,
  and the write-up says so first.
- **Count a jumped row by one rule over many tests (v0.82).** When an analyst's row jumps, count its words with one script over every test since
  v0.72, the set's same pixels apart (`rows_alike.py`, `rows_alike2.py`). No analyst is in that count, so a jump that stays on the set's pixels is the readers'.
  Read the lines a rule leaves out: the first rule for the man in red's moustache dropped lines with "grey" in them, and with them the man
  under the grey bucket. Read the hits too: the rule for a bush that floats had found boxes and balloons over hedges in every earlier test.
- **Take each row's range from a script (v0.82).** `row_ranges.py` in `$TPDB_WORK/v082` prints every row part's count in v0.72 to v0.82 from the analysts'
  own tables, and the parts that left the range of the tests before. v0.82's first write-up took its ranges by eye, left two cells blank and so
  counted twelve rows where there were fifteen. Run it, with the last number in its two `range` calls moved up, before any "past its range" is written.
- **A fifth fresh set of probes (v0.82).** Run as v0.81's, from `$TPDB_WORK/v082/build.sh`, which now copies the carry-over record itself:
  `probes.py 5 102000`, `TPDB_SEED0=102400 probe_angle.py 2`, `probes.py 5 102100`, `TPDB_SEED0=102500 probe_angle.py 2`. That left only the
  windy hat short, at four; `more_probes.py` (`TPDB_SEED0=102600`, `more.sh`) built one in the park at its first try. The names end at
  s106049; no picture of any release has a seed from 108000 to 113999, so the next fresh set starts at 108001.
- **The screen's helper scripts of v0.82 are in `$TPDB_WORK/v082`:** those of v0.81 under the same names, with `mk_oldc82.py`, `cmp82.py` and
  `oldc_byname82.py` for v0.81's three. `port82.py` moves the version names up one; counts that belong to one release (the probes and
  the pictures) are then set by hand. `screen_readers_check.py` takes all reader ids as one argument joined by commas; given with spaces it
  checks only the first. Keep the scorers' ids in the files in the order a to e, or `prompt_given.py` says DIFFERS. New:
  `scorer_cmds.py` prints each command and edit of an agent, for the reading by hand.
- **Compare with the last test whose readers worked alike (v0.83).** v0.83's readers worked as v0.70 to v0.81's had, on v0.82's app version, and,
  by one word rule, the rows that jumped in v0.82 came back within their old range (by the analysts' counts all but two, now under it).
  What set v0.82's readers apart is not known. So v0.83 was compared with v0.81, and v0.82 was set apart, not taken as a new
  baseline. Run `reader_table.py 70 <this test>` (in `$TPDB_WORK/v082`) as soon as the readers are back, and pick the base from it. The scripts
  that set two tests side by side take the base as an argument: `cmp83.py 81|82`, `flags_cmp.py MODE 81|82` and `oldc_byname83.py 81|82`;
  `row_ranges.py` prints the newest test's out-of-range line twice, with the set-apart test in the run and without it. The analysts' tables
  must label a row alike for these scripts: v0.83's analyst wrote `R4a` where v0.81's wrote `R4 (a)`, so that row was counted by hand.
- **Give a prompt file's text whole (v0.83).** The scorers' prompt files end with a line break. Two of v0.83's scorers were first given the
  text without it. They were stopped by id before they wrote anything (their records show reads only) and started again with the
  whole text. Run `prompt_given.py` right after starting the scorers, and stop and restart any that got less.
- **A sixth fresh set of probes (v0.83).** Run as v0.82's, from `$TPDB_WORK/v083/build.sh`: `probes.py 5 108000`, `TPDB_SEED0=108400
  probe_angle.py 2`, `probes.py 5 108100`, `TPDB_SEED0=108500 probe_angle.py 2`. That left only the windy hat short, at three;
  `more_probes.py` (`TPDB_SEED0=108600`, `more.sh`) built two. The names end at s113009. No picture of any release has a seed from 114000 to
  116999; the two names from 117000 to 125999 (s117095, s121279) are tier 4, so a tier-3 probe at their seeds gets another name. The next fresh set
  starts at 114000, and `names_check.py` catches any clash.
- **The screen's helper scripts of v0.83 are in `$TPDB_WORK/v083`:** those of v0.82 under the same names, with `mk_oldc83.py`, `cmp83.py` and
  `oldc_byname83.py` for v0.82's three. New: `sample_marks.py` draws marks at random (and takes every "near" and "two") and prints each beside
  the two sentences of its description that share the most words with it, for the reading by hand. With the records out of git, these scripts
  read the earlier tests' folders from disk: unpack the records zips first (Test records, above), and read v0.82's probes from `probes_v082/`
  after the swap.
- **Compare with the last tests whose readers worked alike (v0.84).** v0.84's readers worked as v0.83's did, so v0.84 was compared with
  v0.83 and v0.81, and v0.82 stays set apart. The side-by-side scripts take the base as an argument, now with v0.83 first: `cmp84.py
  83|81|82`, `flags_cmp.py MODE 83|81|82` and `oldc_byname84.py 83|81|82`; `row_ranges.py` prints each test's out-of-range line with the
  set-apart test in the run and without it. v0.84's analyst labelled the walker's row `R4(a)` (v0.81's `R4 (a)`,
  v0.83's `R4a`), so it was read by hand against v0.83.
- **A row can move with the analyst (v0.84).** On the set's same pixels a kite's string went from 4 to 0 of 5 because v0.84's analyst
  listed apart or left uncounted the slack loops that v0.83's counted; counted v0.83's way it is 4 of 5, the same four pictures. Before a row's move is taken, read its
  quotes in both tables (`oldc_v0XX.md`, "Quotes by row" and "Unsure cases"), and give a row that analysts count two ways both ways.
- **Start each scorer when its range is described (v0.84).** Count `desc_pic_*.md` against each scorer's range and start
  those whose ranges are complete. In v0.84 the check found four complete and one a file short; the four were started at once and the
  fifth once its range was complete. All five
  got their prompt whole (`prompt_given.py`, run on each as soon as it starts).
- **A seventh fresh set of probes (v0.84).** Run as v0.83's, from `$TPDB_WORK/v084/build.sh`: `probes.py 5 114000`, `TPDB_SEED0=114400
  probe_angle.py 2`, `probes.py 5 114100`, `TPDB_SEED0=114500 probe_angle.py 2`. None was left short, so `more_probes.py` was not needed.
  The names end at s119009. From 120000 to 125999 one name has a seed (s121279, tier 4, so a tier-3 probe at that seed gets another name),
  and none from 126000 to 131999 (`$TPDB_WORK/v084/next_seeds.py`). The next fresh set starts at 120000, and `names_check.py` catches any clash.
- **The screen's helper scripts of v0.84 are in `$TPDB_WORK/v084`:** those of v0.83 under the same names, with `mk_oldc84.py`, `cmp84.py` and
  `oldc_byname84.py` for v0.83's three. New: `port84.py` copies a script of the last release one version up and prints every line it
  changed, for reading before it runs; `next_seeds.py` lists the seeds that names already use. Unpack the records zips first (Test records,
  above), and read v0.83's probes from `probes_v083/` after the swap.
- **Give every helper its effort setting, and read it back (v0.85).** v0.85's session ran on Claude Fable 5.2. Under it an Opus helper
  started without an effort value ran at `medium`, not at the session's `xhigh`: the first six readers took 0.48 thinking steps a picture
  and wrote 402 words a description (1.14 and 602 at `xhigh`). The audit found that every reader of v0.45 to v0.59 and v0.64 to v0.67 had run at `medium` the same way, under sessions on Fable 5.2 (`$TPDB_WORK/v085/older_readers.py` lists every test's readers by setting, with the session's model). So put the effort (`xhigh`) and the model (`opus`) on every start of a
  reader, scorer, analyst, auditor, look or blind-check agent. When the first readers are back, and before more than five have run, run
  `$TPDB_WORK/v085/early_table.py 1,2` (`reader_table.py`'s own table on those readers): the effort line must say `xhigh` and the steps
  must be near 1.1. If not, stop the rest, move the files written so far to a subfolder of the screen's folder (checksums before and
  after; they stay in the records), ask Sam, and have the same bundles read by new readers.
- **Readers at one setting can still differ (v0.85).** At `xhigh`, v0.85's readers spent 5.6 seconds thinking on a picture where v0.84's
  spent 3.3, on the same instructions, tools and prompt. `per_reader.py` prints the spread reader by reader, and `first_note.py` the note
  each helper had ahead of its prompt: in v0.85 a copy of the user's last words to the session, in v0.82 to v0.84 "At this point Claude was
  answered or interrupted ...", so it changes from test to test. Write down what it held. A count that is up from the last test is then given with that caution.
- **Compare with the last tests whose readers worked alike (v0.85).** The side-by-side scripts take the base as an argument, now with
  v0.84 first: `cmp85.py 84|83|81|82`, `flags_cmp.py MODE 84|83|81|82` and `oldc_byname85.py 84|83|81|82`. New, each reading those logs:
  `flags_moved.py` (the event types whose flags moved), `set_rows.py` (how many of the set's row parts moved), `row_tops.py` (the row
  parts at the top or the bottom of their run), `rows_table.py` (every row across the tests, for the findings table) and
  `analyst_table.py` (the analysts' own steps, time and output). v0.83's analyst wrote `R4a` where the others write `R4 (a)`, so that row
  is still read by hand against v0.83.
- **An eighth fresh set of probes (v0.85).** Run as v0.84's, from `$TPDB_WORK/v085/build.sh`: `probes.py 5 120000`, `TPDB_SEED0=120400
  probe_angle.py 2`, `probes.py 5 120100`, `TPDB_SEED0=120500 probe_angle.py 2`. None was left short, so `more_probes.py` was not needed.
  The names run from s120004 to s125056. From 126000 to 131999 no name has a seed, and from 132000 to 137999 one has (s134299, tier 4)
  (`$TPDB_WORK/v085/next_seeds.py`). The next fresh set starts at 126000, and `names_check.py` catches any clash.
- **The screen's helper scripts of v0.85 are in `$TPDB_WORK/v085`:** those of v0.84 under the same names, with `mk_oldc85.py`, `cmp85.py` and
  `oldc_byname85.py` for v0.84's three, and `port85.py` for `port84.py`. Unpack the records zips first (Test records, above), and read
  v0.84's probes from `probes_v084/` after the swap.
- **Note the app's version with every test (v0.86).** Between v0.85 and v0.86 the app that runs the helpers went from 2.1.347 to 2.1.352.
  The prompt was the same but the folder, the count and the pictures. The standing instructions the app gives a helper were another text,
  the tool texts changed, the note ahead of the prompt had a new lead-in, and the memory index's frame, the list of tools on offer and the
  connectors' instructions changed too. `reader_table.py` prints the version on each line; `reader_sent_diff.py` sets one
  reader's record beside a reader's of the test before, line by line; `first_note.py` prints the note (its rule on line 13 names the
  lead-in, so widen it when the app's wording changes: it printed "(no copied words)" for every helper until then). Run all three when the
  first five readers are back. Run `reader_sent_diff.py` with `python -I -X utf8` and read its log to the end: under `-I` python takes the
  console's code page whatever `PYTHONIOENCODING` says, and v0.86's first log stopped partway at a character it could not print, which the
  audit found. `note_words.py` looks for the note's own words in everything the helpers wrote. If the version moved, say so in the findings, and treat a side count that is up by one picture as counted
  under another app: count it again before anything is drawn for it.
- **A yardstick missed by one is missed, and is said so (v0.86).** The branch under a thing in a tree was called odd in 5 of 19 pictures
  where 6 start a drawing test. Read each counted remark in its file, look at one of the pictures, and write down what the readers' words
  are about (here three of the five were a straight bar read as a plank or shelf, which the yardstick's own test would not touch) and
  which of them the analyst marked as borderline. `branch_set.py` shows whether the same set pictures drew the remark in earlier tests.
  Do not start the drawing test on a near miss; tell Sam plainly that it is one short, so Sam can decide.
- **Say where the analyst drew its lines, from the analysts' own tables (v0.86).** Each test has its own analyst. One row moved this time
  partly by the counting, the kite's string: v0.83's analyst counted slack loops only, v0.84's and v0.85's listed them apart as explained,
  and v0.86's counted four loops named plainly, a string by the fence and one close to a child. `p2_loops.py` counts the slack loop by
  one word rule beside the analysts (5 of 10 in each test from v0.81). The pointer and the pond's edge were counted as before: a
  pointer's other target raised and ruled out is listed apart by every analyst since v0.83, and a figure placed at the pond's edge is
  counted since v0.84. Before writing that an analyst drew a line differently, read the earlier analysts' tables
  (`$TPDB_WORK/v0NN/oldc_v0NN.md`): v0.86's first write-up had this wrong for the pointer and for the kite's string, and the audit found
  it. `row_ranges.py` prints the parts out of range on two footings, with v0.82 counted in and with it set apart; quote the one the
  findings' runs use (set apart: eight in v0.86, seven with v0.82 counted in). `set_rows.py` shows the set's rows that moved.
  v0.86's analyst also kept running notes by shell commands in the session's scratch folder; `analyst_check.py` lists them, and each is
  read by hand (`analyst_cmds.log`) to see that it touches only its own notes and table.
- **A ninth fresh set of probes (v0.86).** Run as v0.85's, from `$TPDB_WORK/v086/build.sh`: `probes.py 5 126000`, `TPDB_SEED0=126400
  probe_angle.py 2`, `probes.py 5 126100`, `TPDB_SEED0=126500 probe_angle.py 2`. One event type was left short (the hat in the wind, in
  two pictures of five), so `more_probes.py` ran twice (`$TPDB_WORK/v086/more.sh`, `TPDB_SEED0=126600`, then `126800`) and built three
  more, and `TPDB_SEED0=126900 probe_angle.py 2` then built nothing. The names run from s126004 to s130007. From 132000 to 137999 one
  name has a seed (s134299, tier 4), and from 138000 to 149999 none has (`$TPDB_WORK/v086/next_seeds.py`). The next fresh set starts at
  132000, and `names_check.py` catches any clash.
- **The screen's helper scripts of v0.86 are in `$TPDB_WORK/v086`:** those of v0.85 under the same names, with `mk_oldc86.py`, `cmp86.py` and
  `oldc_byname86.py` for v0.85's three, and `port86.py` for `port85.py`. New, each reading only: `r12_check.py` (the last test's half
  marks, looked up again), `gate_under.py` (the templates and items under 1), `names_of.py` (a blind number's picture and planned events),
  `odd_spots.py` (the scorers' odd spots with set or new), `habit.py` (a readers' habit by a written rule), `branch_set.py`, and for the
  findings file `quotes_pairs.py` (every quote looked up, the marks paired in order), `quotes_where.py` (each quote in the picture the
  file names) and `carried_check.py` (the figures carried over from the last findings file). Added after the audit: `p2_loops.py` (the
  kite's slack loop by one word rule, six tests; `p2_loops_show.py` prints the sentences), `note_words.py` (the note's own words in the
  helpers' writing) and `sync_site.py` (the root copy of the page brought level after a rebuild). Unpack the records zips first (Test
  records, above), and read v0.85's probes from `probes_v085/` after the swap.
- **Level counts do not say that nothing needs drawing (v0.87).** v0.86's findings ended "by the yardsticks nothing is drawn for v0.87".
  Sam then looked at the pictures and named three things no reader of v0.86 had called a fault: paw prints facing the wrong way, humps on the
  animals' backs, and the hands. The readers say what a picture shows and what puzzles them; they pass over a drawing that is clumsy
  but clear. So write "the readers' counts start no drawing test", never "nothing needs drawing", and when a list would hold no
  drawing work, send Sam the gallery sheets and ask what Sam sees before planning the release.
- **A drawing that goes in on Sam's eye (v0.87).** The paw prints and the animals' backs had no reader's count for a drawing test to
  move, so there was none, and the README says so. What was done in its place: each change sits behind a switch whose old value gives
  the released pixels again (`TPDB_TRACKS87=O` for the scene's drawing, which a record of the earlier revision also gets, and
  `TPDB_BACK87=O` for the cast; both checked to the pixel before anything else; `TPDB_REV87=80` is the other way round, the new
  drawing in an earlier record, for the old-beside-new sheets); Sam was sent the old-beside-new sheets and said to release the two; then the final test was read as a check for harm with two scripts of the
  session's own, `drawn_cmp.py` (the items about the redrawn families, last test beside this one, the set by name) and
  `backs_words.py` (what readers wrote about the thing in both tests, every hit read by hand). Say in the findings that this shows no
  harm and cannot show a gain.
- **Build again only the families that change (v0.87).** The same cast code does not give the same pixels twice in a few views of the
  people. So the new cast folder is a copy of the last one (`mk_out87.py`, md5 read back) with only the changed families built into it
  (`build_cast.py <out> <family> ...` keeps the catalog and rewrites those entries), and `mk_cast_dirs.py` copies the library and the
  gallery and marks the changed families' renders to be drawn again. Blender leaves a `.blend1` backup for each file it saves over;
  move those out before the folder is compared or packaged.
- **A redraw can change what a carried picture holds and what it asks (v0.87).** A figure whose outline moves by a few pixels can tip
  a rule of the planner. In v0.87 one street picture gained a rubbish bin (its slot was 3 pixels inside a zone the stalking cat keeps
  clear, and is now 3 outside), and two pictures' keys ask two other things of the setting each (`planner.finalize` picks them from
  every item's measured size). `carry_over.py` reports plan, cast and places; it called all three pictures drawn again and no more.
  So after every carry-over with a changed cast: run `tools/cycle/items_same.py <old scenes> scenes`, make the old-beside-new sheets
  (`carry_look.py`), look at every region that differs in every picture, and tell Sam each thing that came or went. New hands will
  move every person's outline, so expect more of these.
- **Stop a fix that does not converge (v0.87).** The hands were reshaped view by view, pose by pose, for many rounds, each round
  mending what Sam had named and breaking something else, until Sam said the work was getting worse and asked for one model of a
  hand used for everything. After two or three rounds of small fixes on one drawing that do not settle, stop and tell Sam that the
  approach may be the fault, and put the alternative on the table. The parked work is in `$TPDB_WORK/v087/hands_parked/`; it is not
  in the release and is not to be built on.
- **What a helper is sent can also lose a part (v0.87).** Under app 2.1.353 no helper got the note with the session's last message
  that 2.1.352 put ahead of every prompt; the standing instructions and the tool texts were the same to the line. `note_of.py <id>
  ...` reads from each helper's own record whether a note stood ahead of its prompt, with the app's version, the model and the
  effort setting. The list of changed files still reaches every helper, and in a release that draws something it names the code
  files that changed (in v0.87 `assets/cast/build_cast.py` and `assets/cast/castlib/animals.py`). Say in the findings which file names a helper saw; a local commit before the test would empty the list, and
  that is Sam's to allow.
- **A tenth fresh set of probes (v0.87).** Run as v0.86's, from `$TPDB_WORK/v087/build.sh`: `probes.py 5 132000`, `TPDB_SEED0=132400
  probe_angle.py 2`, `probes.py 5 132100`, `TPDB_SEED0=132500 probe_angle.py 2`. The second round left nothing short, so
  `more_probes.py` was not needed. 100 probes; the names run from s132004 to s137106. From 138000 to 143999 no name has a seed. The
  next fresh set starts at 138000, and `names_check.py` catches any clash.
- **The screen's helper scripts of v0.87 are in `$TPDB_WORK/v087`:** those of v0.86 under the same names, with `mk_oldc87.py`,
  `cmp87.py` and `oldc_byname87.py` for v0.86's three. New, each reading only: `note_of.py`, `early_table.py` (the reader table for
  the first readers back, given as `N=id` lines), `drawn_cmp.py`, `backs_words.py`, `hands_words.py`, `carry_look.py`,
  `keys_same.py` and `keys_diff.py` (a screen's keys beside the last one's, by picture name), `r4_83.py` (two rows that v0.83's
  table names otherwise) and `per_reader.py`. Three take arguments that are easy to get wrong: `oldc_quotes.py <table> <screen
  folder>`, `screen_scorers_check.py` with one `letter=id` for each scorer, and `merge_scores.py vision/v087 abcde`. `set_rows.py`
  reads the `oldc_byname87_base*.log` files, so run `oldc_byname87.py` for every base first.
- **When the readers' model changes, read the last set again first (v0.88).** v0.88's helpers ran as Claude Opus 5.6, v0.87's as 5.5. The odd spots a picture
  went from 0.48 to 1.65, and several old complaints jumped. The control settled it: `mk_control.py` builds a screen of the last release's 21 set pictures
  (`vision/v188`, three readers, one scorer, the same prompts), and `ctrl88.py` prints the three columns: old pictures and old readers, old pictures and new
  readers, new pictures and new readers. Compare the first two for the reader and the last two for the drawing. Run it whenever `reader_table.py` shows
  another model or a jump in the thinking time.
- **Read the scorers' and readers' small remarks one by one, before the report (v0.88).** Every mark was full, and Sam had been told that both hand spots were mended.
  Then one sentence in one description turned out to name a third: an open hand where strings are held, in five set pictures. It had been in the
  records since the first scores. So list every remark that touches what the release drew (`hands_words.py`, `hand_remarks.png`), look at each place enlarged,
  and only then say what is left.
- **A pose without a line in `hand_jobs.JOBS` keeps an open hand, and nothing warns (v0.88).** When a hand is to hold something that the scene draws (strings, a leash,
  a bar), the pose needs a job with `at="grip"` or `at="seat"`. List the poses in use that leave a hand without a job after every change of the cast.
- **How a mend after the test is done (v0.88).** Keep the old files (`pre5/`, `pre6/`). Change the table, try one person (`fit_cast.py`, six seconds), put the hands on all
  ten (`build_cast.py --hands`), and compare every pose of every person, old and new (`f6_acts.py`, `f7_run.py`): only the pose meant may differ. Draw
  the changed variants, build the pictures again from their own seeds (`carry_over.py scenes <out> <names>`, a mirrored twin with its source in the
  same call), and compare the items. Then fresh readers (`mk_reread.py`, `mk_reread3.py`), `merge3.py`, and every count again. Write what will be looked at into the log before a
  reader starts. A mended figure can lose its place: one full park went to another seed, after five seeds had failed.
- **Moving the hands on the cast (v0.88).** `assets/hand_model/README.md` has it all. Look at people cut out of the finished pictures and enlarged, not only
  at the gallery: the gallery has no bar, no strings and no barrow in the hands.
- **After the swap `fix_summary.py` has no folder to read (v0.88).** It reads `scenes$TAG/`. A set picture replaced later needs its row in `scenes/showcase_summary.json`
  written by the same rule (attempts = the record's attempts + 1), and its name in the key map, the keys and `carry_scenes.json`.
- **Records of helpers sit in the session that started them (v0.88).** A release that runs over two sessions has them in two folders: `reader_table.py` and `per_reader.py`
  look in both.
- **An eleventh fresh set of probes (v0.88).** 103 probes; the names run from s138005 to s142403. The next fresh set starts at 144000; check it with `names_check.py`.
- **The screen's helper scripts of v0.88 are in `$TPDB_WORK/v088`:** those of v0.87 under the same names with 88 for 87. New: `ctrl88.py`,
  `themes.py` (what readers remark on, by loose word rules; `show "<theme>"` prints the sentences), and `flags_moved.py` only read; `f7_why.py` builds into a folder of its own. `oldc_byname88.py` pairs the set by name and takes an
  analyst's table with "26 of 26" as well as "26/26".
- **A helper is shown every message of Sam's since the conversation was last shortened (v0.89).** Not the last one, nor the last two. So a message that names a drawing
  reaches every blind reader until the conversation is shortened (`/compact`), and one more plain "Yes" does not push it out; nor does starting the reader
  from another helper. Before every bench and screen, ask one fresh helper to copy out what it was sent, without opening a file (`shown.py` reads the same from the
  records). If a drawing is named, hold the readers and say so. Ask Sam for the go-ahead in words that a plain "yes" can answer.
- **The list of changed files names what a release drew (v0.89).** Two files of the hand model were hidden from it while the readers and scorers worked:
  `git update-index --skip-worktree <file>`. The files are untouched. Put them back before any commit (`--no-skip-worktree`), and check with
  `git ls-files -v | grep "^S"`, which must print nothing; a file left hidden stays out of the commit without a word.
- **Say before a drawing test how often it may be tried (v0.89).** The branch in the tree went through three forms and three tests of 16 readers. The first two mended one
  thing and brought in another, and the third met only the other half of the rule. Sam ended it by naming the third as the last. The same old
  pictures drew the remark in 22, 17 or 18, and 14 of 34 readings, so a rule that asks for six fewer is near the readers' own swing.
- **A set that carries over to the pixel is its own control (v0.89).** `carry_over.py` kept 20 of 21 pictures. `ctrl89.py` compares their two readings, old readers and
  new, on the same pictures: what moves there is the reader. No separate control screen is needed while the model stays the same.
- **Look at every person enlarged, in every pose the pictures use (v0.89).** The bare knee was in ten pictures of the tests from v0.79 to v0.87 and no
  reader named it. The dark sleeve end was named by one reader of v0.82, logged, and passed over until v0.89. So read the old logs of odd spots too. `pairs.py` lists the pose and view pairs in use; draw them all for a person whose clothes differ (the one dress below the knee, the long sleeves).
- **Look up a fault's history before proposing its mend (v0.89).** The slide's child was put down as new, with a mend that v0.50 had tried. The audit found it. `scenegen/scene.py`'s header
  and the `isolation_v0*.md` files say what was tried: search them for the thing before a row goes on the list or a mend is suggested to Sam.
- **A twelfth fresh set of probes (v0.89).** 106 probes; the names run from s144004 to s149015. The next fresh set starts at 150000; check it with `names_check.py`.
- **The screen's helper scripts of v0.89 are in `$TPDB_WORK/v089`:** those of v0.88 under the same names with 89 for 88. New: `ctrl89.py`, `shown.py` (what each helper was sent of
  Sam's words), `pairs.py`, `verify_part.py` (one part of the probes, for five runs side by side), `cast_check7.py` (which poses moved, person by person),
  `mk_bench89.py`, `mk_count89.py` and `tally89.py` (a drawing test on whole pictures: the deal, the two counters' briefs, the count). `themes.py` counts by loose words
  ("scoop" took in the ice cream), so look at the sentences before giving a number.
