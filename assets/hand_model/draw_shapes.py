"""Open hand.blend and draw its shapes in the cast's own line style: blender -b -P draw_shapes.py -- hand.blend outdir i/n"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get("TPDB_ASSETS") or os.path.dirname(HERE)
os.environ["TPDB_PPM"] = "900"
sys.path[:0] = [HERE, ASSETS, os.path.join(ASSETS, "cast")]
blend, out, part = sys.argv[sys.argv.index("--") + 1:][:3]
import math
import bpy
from mathutils import Matrix, Vector
import hand_model as H
import render_assets as RA
i, n = map(int, part.split("/"))
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(blend))
out = os.path.abspath(out); os.makedirs(out, exist_ok=True)
root = bpy.data.objects["ROOT"]; arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
for o in bpy.data.objects:
    if o.name.endswith("_L") and o.type == "MESH":
        o.hide_render = True
        o.hide_viewport = True
sc = bpy.context.scene
RA.setup_render(sc, 8); cam = RA.setup_camera(sc); RA.setup_light(sc)
RA.setup_outline(sc, root, 5.5 * 1.6, 9.5 * 1.6, True)
RA.to_cel({s.material for o in RA.asset_objects(root) for s in o.material_slots}, shadow=1.0, light=1.0)
H.fine_lines(sc)
size = 0.27
sc.render.resolution_x = sc.render.resolution_y = int(size * 900); cam.data.ortho_scale = size
names = sorted(a.name for a in bpy.data.actions)
for a in names[i::n]:
    act = bpy.data.actions[a]; arm.animation_data.action = act; arm.animation_data.action_slot = act.slots[0]; sc.frame_set(1)
    for v, turn in (("back", -60), ("thumb", 10), ("palm", 75)):
        c0 = Vector((-0.09, 0, -0.05))
        R = Matrix.Rotation(math.radians(turn), 4, "Z") @ Matrix.Rotation(math.pi, 4, "Y") @ Matrix.Translation(-c0)
        root.matrix_world = R; bpy.context.view_layer.update()
        cam.location = cam.matrix_world.to_3x3().col[2] * 5
        sc.render.filepath = os.path.join(out, f"{a}__{v}.png"); bpy.ops.render.render(write_still=True)
