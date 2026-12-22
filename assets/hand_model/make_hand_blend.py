"""Build hand.blend: the two hands by themselves on short forearms, to open, turn round and pose in Blender. Every shape of hand_model.POSES and a
few grips are in it as actions, marked as assets (Asset Browser, or the action list of the Dope Sheet), one keyframe each, both hands.

    blender -b --factory-startup -P make_hand_blend.py -- <out.blend>
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get("TPDB_ASSETS") or os.path.dirname(HERE)
sys.path[:0] = [HERE, ASSETS, os.path.join(ASSETS, "cast")]

import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

import grasp as G  # noqa: E402
import hand_model as H  # noqa: E402
from castlib import core  # noqa: E402

NOTE = """The TPDB hand

One mesh a hand (HandMesh_R, HandMesh_L), one armature, 15 finger bones a hand: index_1 (knuckle), index_2 (middle joint), index_3 (end joint),
and so on; thumb_1 is the thumb's root in the palm.

To pose: select the armature, Ctrl+Tab for Pose Mode, pick a finger bone, R X X and move the mouse: a finger curls about its bone's own x.
Ready shapes: Dope Sheet > Action Editor > the action list (fist, point, open, rest, grip_rod_15mm ...), or the Asset Browser of this file.
The mesh is built by hand_model.py; change the measures there (SHAPE), not here, or the characters will not follow.
"""


def main(out):
    core.reset_scene()
    root = core.link(bpy.data.objects.new("ROOT", None))
    bones, wr = {}, {}
    for sd, sg in (("L", 1), ("R", -1)):
        w = wr[sd] = Vector((sg * 0.09, 0, 0))
        bones["forearm_" + sd] = (w + Vector((0, 0, 0.20)), w, None)
        bones["hand_" + sd] = (w, w + Vector((0, 0, -0.075)), "forearm_" + sd)
    rig = core.Rig(root, bones)
    cage = H.Cage()
    mat = core.mat("skin1")
    M = {}
    for sd in "LR":
        w = wr[sd]
        M[sd] = H.rest_frame(sd, w, 1.0)
        H.add_bones(rig.arm, sd, M[sd], "hand_" + sd, cage)
        H.make_mesh("HandMesh_" + sd, sd, M[sd], cage, rig.arm, "hand_" + sd, mat)
        el = w + Vector((0, 0, 0.21))
        sk = core.skin_object("Forearm_" + sd, [el, el.lerp(w, 0.28), w, w + Vector((0, 0, -0.04))], [(0, 1), (1, 2), (2, 3)],
                              [x * 1.14 for x in (0.041, 0.044, 0.028, 0.022)], "skin1", rig, [{"forearm_" + sd: 1}] * 4)
        H.slim_forearm(sk, w, (0, 0, -1), 1.0)
    shapes = {("model_straight" if n == "model" else n): p for n, p in H.POSES.items()}
    for mm in (5, 10, 15, 25, 40):
        shapes[f"grip_rod_{mm}mm"] = G.round_hold(cage, mm / 1000)
    r = 0.040
    y, z = G.seat_of(r)
    shapes["grip_ball_40mm"] = G.round_hold(cage, r, G.ball((0, y, z), r))
    shapes["hold_book"] = G.flat_hold(cage, 0.006)
    for n, p in shapes.items():
        for sd in "LR":
            H.apply_turns(rig.arm, sd, M[sd], H.joint_turns(cage, p))
        rig.key_pose(n)
        a = bpy.data.actions[n]
        a.use_fake_user = True
        a.asset_mark()
    ad = rig.arm.animation_data or rig.arm.animation_data_create()
    ad.action = bpy.data.actions["rest"]
    if getattr(ad, "action_slot", None) is None and getattr(ad.action, "slots", None):
        ad.action_slot = ad.action.slots[0]
    rig.arm.show_in_front = True
    t = bpy.data.texts.new("READ ME")
    t.write(NOTE)
    bpy.context.scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out), compress=True)
    print("SAVED", out, len(shapes), "shapes")


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--") + 1])
