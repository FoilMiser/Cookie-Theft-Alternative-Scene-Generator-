# The cast's hand

One hand, modelled once in 3D and used for every pose, every view and every person: four fingers and a thumb, 15 finger bones a hand, one
smooth mesh. Nothing in here is shaped for a particular pose or a particular camera. If a hand looks wrong in a picture, change what it is
doing (`hand_jobs.py`) or the hand itself (`SHAPE` in `hand_model.py`), never the drawing of one view.

**It is not in the cast yet.** Nothing outside this folder was changed. "Putting it in" below says how.

| file | what it is |
|---|---|
| `hand.blend` | the two hands by themselves, to open and pose in Blender; 21 ready shapes are in it as actions |
| `hand_model.py` | the hand: its measures (`SHAPE`), the mesh, the bones, the ready shapes (`POSES`), the thinner drawn line (`fine_lines`) |
| `grasp.py` | closes the hand on a thing: each finger bends until it touches, then the thumb is placed |
| `hand_jobs.py` | one table: what each hand is doing in each of the 82 poses. No finger angles |
| `fit_cast.py` | swaps the old hands of a finished character for these and works out all its poses |
| `make_hand_blend.py` | builds `hand.blend` again after a change |
| `draw_shapes.py` | draws every shape in `hand.blend` in the cast's line style |
| `pictures/` | the shapes, and the cast before and after |

## Posing it by hand

Open `hand.blend`. Select the armature, Pose Mode, pick a finger bone and press `R` `X` `X`: a finger curls about its bone's own x.
`index_1` is the knuckle, `index_2` the middle joint, `index_3` the end joint; `thumb_1` is the thumb's root in the palm. The ready shapes are
in the Action Editor's list. The mesh is built by the script, so a change of shape belongs in `SHAPE`, not in the .blend.

## Changing what a hand does in a pose

Add or change a line in `hand_jobs.JOBS`. Directions are the figure's own: +x its left, -y ahead, +z up.

    "rake":     dict(both=dict(do="rod", part=("stick",), thumb=UP)),          # closed round a prop, the thumb's side up
    "walk_dog": dict(R=dict(do="rod", at="grip", axis=UP, r=0.008, thumb=UP)), # closed round something the scene draws
    "sit":      dict(both=dict(do="pose", pose="drape", palm=DOWN)),           # a ready shape, the palm turned down

The kinds of job are listed at the top of that file. A pose with no line keeps the open or pointing hand it had, or hangs at rest.
Try one pose on one person, about 6 seconds:

    TPDB_ASSETS=<repo>/assets blender -b --factory-startup -P fit_cast.py -- <cast dir> person.ben <out dir> rake

It prints a NOTE when an arm cannot reach or a wrist bends more than 65 degrees.

## What the thumb may do

`grasp.py` keeps the thumb's root bone within 72 degrees of the hand's own length (`T_HI`); a real one goes no further. Held things lie at the
base of the fingers (`seat_of`), not deep in the palm: deeper, and the thumb could only get round them by leaving the hand at the wrist. If a grip
looks wrong, look at those two first.

## Putting it in the cast

1. After `build_cast.py out<TAG>` has written a family, run `fit_cast.py` on it into the folder the release will use (all ten: about a
   minute, five side by side). It writes the family's .blend and .json and a `cast_catalog.json` without the old hands' parts. Animals are not
   touched: copy their files over.
2. In `assets/render_assets.py`, straight after the call of `setup_outline(...)`, add

       sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "hand_model"))
       import hand_model
       hand_model.fine_lines(scene)

   It thins the line from the wrist to the fingertips, and takes away dots and ticks on a hand that join no other line. Without it, spread
   fingers are nearly solid black at release size. It does nothing to a file without these hands.
3. In `package_release.py`, add `add_tree('assets/hand_model', 'assets/hand_model')`, or the zip will lack it.
4. Every picture of a person changes, so every person family has to be rendered again. A picture takes about 1.5 times as long to draw as before
   (1.22 s against 0.83 s, measured one at a time).

The scenes need no change for the hands: `hand_L_grip` and `hand_R_grip` are still exported, and now ride on a bone of their own
(`grip_L`, `grip_R`) keyed in each pose to the middle of what the hand holds. Where a scene draws the held thing itself (a leash, a
swing's ropes, a seesaw's or a bicycle's bar) that point is where it was.

## What was checked (2026-12-21, on v0.87's cast)

- All ten people fit without an error. Pictures of all 82 poses were looked at for `person.ben` (0, 45 and 90), `person.kai` and `person.leo`
  (45 and 90), and eight poses at 45 for the other seven. After the last change of the grips only the 46 poses it altered were looked at again,
  on those three; the eight poses of the other seven were drawn again.
- The taking away of dots was compared picture by picture on `ben` and `kai` at 45 and 90 (328 pictures) before the last change of the grips: only small ticks went, no line opened.
- Grip points, old against new, on `person.ben` and `person.kai`: 0.0 cm apart where a scene draws the held thing, 0.6 cm at most for the balloon
  and the umbrella. On the seesaw's bar the two hands now lie side by side, up to 3.3 cm each way, and the middle between them has not
  moved. `fingertip_L` moved 3 to 5 cm, to the new tip.
- `validate_assets.py` on `ben`: 9 of 246 pictures fail, and the same 9 fail with the old hands (ground position, a prop outside the picture).
- Not checked: whole scenes, probes, and any reader. Sam looked three times on 2026-12-21: "very good start", then "better", each time
  naming thumbs that were off (the wide grips, the fist, the chin shape), and after the last change: "They look right", said of the thumbs.

## What to look at first

- `dig_lift`: the far hand holds the shaft below the T handle, not the T.
- `sand_build`: one hand holds the spade and the other hangs beside it; the far arm is too short to reach the handle.
- `cross_arms`, `seesaw_low`: the arms are really folded now, each hand on the other arm. The forearms moved.
- `think`: the free hand lies under the other elbow now, palm up. Before, it was inside the elbow.
- `walk_read_open`, `seesaw_low_read`: the wrist under the book bends 83 to 90 degrees. It reads well at 0, 45 and 90, but the arm's own pose would be better changed.
- `seesaw_stuck`: two fists close together on one short bar make a row of eight fingers.
