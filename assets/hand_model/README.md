# The cast's hand

One hand, modelled once in 3D and used for every pose, every view and every person: four fingers and a thumb, 15 finger bones a hand, one
smooth mesh. Nothing in here is shaped for a particular pose or a particular camera. If a hand looks wrong in a picture, change what it is
doing (`hand_jobs.py`) or the hand itself (`SHAPE` in `hand_model.py`), never the drawing of one view.

**It is in the cast from v0.88** (now `assets/cast/out089`), on all ten people.

| file | what it is |
|---|---|
| `hand.blend` | the two hands by themselves, to open and pose in Blender; 21 ready shapes are in it as actions |
| `hand_model.py` | the hand: its measures (`SHAPE`), the mesh, the bones, the ready shapes (`POSES`), the thinner drawn line (`fine_lines`) |
| `grasp.py` | closes the hand on a thing: each finger bends until it touches, then the thumb is placed |
| `hand_jobs.py` | one table: what each hand is doing in each of the 84 poses. No finger angles |
| `fit_cast.py` | swaps the old hands of a finished character for these and works out all its poses |
| `make_hand_blend.py` | builds `hand.blend` again after a change |
| `draw_shapes.py` | draws every shape in `hand.blend` in the cast's line style |
| `pictures/` | the shapes, and the cast before and after, as on 2026-12-21: before the poses changed below, and before the two new ones |

## Posing it by hand

Open `hand.blend`. Select the armature, Pose Mode, pick a finger bone and press `R` `X` `X`: a finger curls about its bone's own x.
`index_1` is the knuckle, `index_2` the middle joint, `index_3` the end joint; `thumb_1` is the thumb's root in the palm. The ready shapes are
in the Action Editor's list. The mesh is built by the script, so a change of shape belongs in `SHAPE`, not in the .blend.

## Changing what a hand does in a pose

Add or change a line in `hand_jobs.JOBS`. Directions are the figure's own: +x its left, -y ahead, +z up.

    "rake":     dict(both=dict(do="rod", part=("stick",), thumb=UP)),          # closed round a prop, the thumb's side up
    "walk_dog": dict(R=dict(do="rod", at="grip", axis=UP, r=0.008, thumb=UP)), # closed round something the scene draws
    "sit":      dict(both=dict(do="pose", pose="drape", palm=DOWN)),           # a ready shape, the palm turned down

The kinds of job are listed at the top of that file. A pose with no line keeps the open or pointing hand it had, or hangs at rest: right for a free hand, wrong for one that holds something the scene draws.
Try one pose on one person, about 6 seconds:

    TPDB_ASSETS=<repo>/assets blender -b --factory-startup -P fit_cast.py -- <cast dir> person.ben <out dir> rake

It prints a NOTE when an arm cannot reach or a wrist bends more than 65 degrees.

## What the thumb may do

`grasp.py` keeps the thumb's root bone within 72 degrees of the hand's own length (`T_HI`); a real one goes no further. Held things lie at the
base of the fingers (`seat_of`), not deep in the palm: deeper, and the thumb could only get round them by leaving the hand at the wrist. If a grip
looks wrong, look at those two first.

## How it gets into the cast

- `assets/cast/build_cast.py` puts the hands on every person it builds (`TPDB_HAND88=O` leaves the hands of v0.87 and before).
  `python build_cast.py --hands <finished cast> <new folder>` puts them on a cast that is already built, in about a minute; that is how v0.88's people
  were made from v0.87's, so nothing but the hands and the arms that carry them changed.
- `assets/render_assets.py` calls `hand_model.fine_lines` after its own outline. It thins the line from the wrist to the fingertips, and takes away dots
  and ticks on a hand that join no other line. It does nothing to a figure without these hands.
- `hand_L_grip` and `hand_R_grip` are exported as before and ride on a bone of their own (`grip_L`, `grip_R`), keyed in each pose to the middle of what the
  hand holds. Where a scene draws the held thing itself (a leash, a swing's ropes, a seesaw's or a bicycle's bar) that point is where it was.
- `hand_jobs.SAME` makes a pose out of another one that differs only at the hands: `walk_barrow` is `walk_dog` with both hands closed on a barrow's handles,
  and `seesaw_ride` is `sit` with both fists on the bar of a seesaw.
- After a change to a hand: put the hands on again, then draw every person again. The old drawings are not replaced by themselves: delete them first, and with them
  the halves of a figure on the seesaw (`pose~near`, `pose~far`).

## What was checked before it went in (2026-12-21, on v0.87's cast)

- All ten people fit without an error. Pictures of all 82 poses were looked at for `person.ben` (0, 45 and 90), `person.kai` and `person.leo`
  (45 and 90), and eight poses at 45 for the other seven. After the last change of the grips only the 46 poses it altered were looked at again,
  on those three; the eight poses of the other seven were drawn again.
- The taking away of dots was compared picture by picture on `ben` and `kai` at 45 and 90 (328 pictures) before the last change of the grips: only small ticks went, no line opened.
- Grip points, old against new, on `person.ben` and `person.kai`: 0.0 cm apart where a scene draws the held thing, 0.6 cm at most for the balloon
  and the umbrella. On the seesaw's bar the two hands lay side by side, up to 3.3 cm each way (farther apart since 2026-12-22, see below), and the middle
  between them has not moved. `fingertip_L` moved 3 to 5 cm, to the new tip.
- `validate_assets.py` on `ben`: 9 of 246 pictures fail, and the same 9 fail with the old hands (ground position, a prop outside the picture).
- Not checked: whole scenes, probes, and any reader. Sam looked three times on 2026-12-21: "very good start", then "better", each time
  naming thumbs that were off (the wide grips, the fist, the chin shape), and after the last change: "They look right", said of the thumbs.

## What was checked once it was in (v0.88, 2026-12-22)

- All ten people fit without an error, and no hand comes loose from its arm (`gapcheck.py`). The animals' files are the same bytes as v0.87's.
- All 377 drawings of people the scenes use were compared with v0.87's: they differ only at the hands and the arms that carry them.
- `validate_assets.py`: 454 of 454 drawings of the library and 194 of 194 of the gallery pass. `slide_down` had to join its list of supported poses: it
  had passed before only because the parts of the old open hands counted as held props.
- A person built from nothing (`ben`) poses the same as the one the hands were put on.
- Looked at: the 133 drawings of people in the gallery, the 75 people of the set and the 211 of the test pictures, cut out of the finished pictures
  and enlarged. The test pictures showed two grips that were wrong and are mended: the grown-up who looks up from the low end of the seesaw had both
  hands open (`seesaw_low_look` was set to lie on the knees), and whoever wheeled the barrow had one (the dog walker's pose has a free hand).
- Blind readers came after that: see "Three more after the blind test", and `vision/flaws_v088.md`.

## Eight poses changed after that (v0.88, 2026-12-22)

From a review of the pictures on the branch `hand-model`; each was still to be seen in v0.88. The arms moved, the bodies did not.

- `sand_build`: the far hand hung beside the spade. The spade stands nearer the middle now (`hand_jobs.MOVED`), so both arms reach, and the far hand holds
  the handle above the near one (`up`).
- `seesaw_high`, `seesaw_stuck`, `hold_front`: two fists that touched read as one row of eight fingers. Their middles are 20 cm apart on a grown figure
  now, not 9 (`hand_jobs.APART`). The point between them, where the scenes draw the bar, has not moved.
- `clap`, `sit_clap`: at 45 the far forearm pointed at the viewer and was a round lump. The hands are closer to the chest and the elbows out (`elbow`).
- `walk_read_open`, `seesaw_low_read`: the wrists bent as far as 91 degrees. A first change laid the near hand under the book's far corner like a tray, the
  fingers past its end and the thumb off the page. Now the near hand holds the foot of its own page, the fingers behind the cover and the thumb on the page
  (`edge="foot"`, `tip`), and the far one lies open under the back, over the spine (`edge="back"`). The book is held higher, 10 cm for the walker and 2.5 cm
  on the seesaw. The wrists bend 30 to 55 degrees.
- On all ten people these eight poses moved and no other, and none of them is out of reach or bends a wrist more than 65 degrees.

## Three more after the blind test (v0.88, 2026-12-22)

No reader of the test called a hand misshapen. A few doubted what a hand was doing, and in these three cases the drawing was at fault.

- `seesaw_ride` is new: whoever rode the low end of the seesaw at play sat in `sit`, whose hands lie on the knees, just where the bar comes down, and one reader found
  "his grip is a bit hard to make out". The scene draws that bar at one place and one size before the seat (13 cm ahead, 17 cm up), so the job is given in metres from
  the seat (`at="seat"`, `by`). `sit` itself is as it was.
- `water_plants`: the far arm hung ahead of the leg, as the figure leans, and a sliver of its hand showed beside the hip from the side. It hangs straight down
  behind the leg now (`shift`).
- `balloon_reach` had no line in `hand_jobs.JOBS`, so the hand that holds the strings of the two other balloons kept the open shape. "The child's hand on the
  balloon strings looks open, so the strings seem to rest at the fingers and not to be gripped", one reader wrote. It is closed round the strings now.
- On all ten people nothing else moved.
- The lesson: a pose with no line in the table hangs or stays open, and nothing warns of it. After adding a pose, or a thing that a scene draws into a hand, list
  the poses in use that leave a hand without a job and look at each of them.

## One more in v0.89 (2026-12-23)

- `read`, `sit_read`, for whoever wears long sleeves (Rosa, Leo and Tomas): the far elbow went out to the side, so the forearm pointed at the viewer, and all that showed of
  the sleeve was its end, a dark blob under Rosa's book and a thick dark edge on Leo and Tomas. (`walk_read_open` is as it was.) The elbow hangs down and in now, and the hand holds the cover from below by its side (`LONG89`;
  `TPDB_SLEEVE89=O` gives v0.88's). Bare forearms have no such ring and stay as they were.
- Of the same family and still to do: `sweep` on Tomas, whose far sleeve makes a small loop behind his fist (`vision/flaws_v089.md`, V4).

## What to look at first

- `dig_lift`: the far hand holds the shaft below the T handle, not the T.
- `cross_arms`, `seesaw_low`: the arms are really folded now, each hand on the other arm. The forearms moved.
- `think`: the free hand lies under the other elbow now, palm up. Before, it was inside the elbow.
- `sand_build` at 90: the near hand covers most of the far one, whose fingers show above it.
- `clap`, `sit_clap`: the hands are held a little apart, close before the chest. No scene of v0.88 uses either pose.
- `walk_read_open`, `seesaw_low_read` from straight ahead: the book hides a child's mouth. The scenes draw both from the side, where it does not.
