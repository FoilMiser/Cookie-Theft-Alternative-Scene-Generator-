"""Put the hand on a finished character of the cast (a family's .blend and .json from build_cast.py) and work every pose's hands out again.

    blender -b --factory-startup -P fit_cast.py -- <cast_dir> <family> <out_dir> [pose,pose ...]
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get("TPDB_ASSETS") or os.path.dirname(HERE)
sys.path[:0] = [HERE, ASSETS, os.path.join(ASSETS, "cast")]

import bpy  # noqa: E402
import numpy as np  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

import grasp as G  # noqa: E402
import hand_jobs  # noqa: E402
import hand_model as H  # noqa: E402
from castlib.core import Rig, nrm, upd  # noqa: E402

PALM = Vector((0.0, 0.050, 0.014))      # the middle of a hand that holds nothing
OLD = ("fing", "palm", "thumb", "wfing", "wpalm", "wthumb", "index")


def is_old(name):
    p = name.split("_")[-1]
    return any(p.startswith(o) for o in OLD) and p[-1:] in "0123456789LR"


class Fitter:
    def __init__(self, arm, cfg, k):
        self.arm, self.cfg, self.k = arm, cfg, k
        self.rig = Rig.__new__(Rig)
        self.rig.arm = arm
        self.notes, self.moved, self.elbow = [], [], None
        if arm.animation_data:
            arm.animation_data.action = None
        self.rig.reset()
        self.fit()

    # ---------------------------------------------------------- the hands on the figure at rest
    def fit(self):
        arm, k = self.arm, self.k
        skin = bpy.data.objects["Skin"]
        self.M0, self.cage = {}, None
        wr = {sd: arm.data.bones[f"hand_{sd}"].head_local.copy() for sd in "LR"}
        dg = bpy.context.evaluated_depsgraph_get()
        e = skin.evaluated_get(dg)
        me = e.to_mesh()
        rs = []
        for v in me.vertices:
            p = e.matrix_world @ v.co - wr["L"]
            if abs(p.z) < 0.012 * k and math.hypot(p.x, p.y) < 0.06 * k:
                rs.append((math.hypot(p.x, p.y) + 0.10 * p.z * -1))
        e.to_mesh_clear()
        self.wrist = (sum(rs) / len(rs)) / k if rs else H.SHAPE["wrist"]
        self.cage = H.Cage(wrist=self.wrist * 0.99)
        mat = bpy.data.objects["Hand_L"].material_slots[0].material
        g = skin.vertex_groups.get(H.FINE) or skin.vertex_groups.new(name=H.FINE)
        for v in skin.data.vertices:
            d = min(((skin.matrix_world @ v.co) - wr[sd]).length for sd in "LR")
            g.add([v.index], max(0.0, 0.2 * (1 - d / (0.05 * k))), "REPLACE")
        for sd in "LR":
            M = self.M0[sd] = H.rest_frame(sd, wr[sd], k)
            H.add_bones(arm, sd, M, f"hand_{sd}", self.cage)
            H.make_mesh(f"HandMesh_{sd}", sd, M, self.cage, arm, f"hand_{sd}", mat)
            H.slim_forearm(skin, wr[sd], (0, 0, -1), k)
        # the scenes draw ropes, leashes and handles at the anchor hand_X_grip: it rides on a bone of its own, which every pose keys to the middle
        # of what the hand holds
        self.old_grip = {}
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode="EDIT")
        for sd in "LR":
            b = arm.data.edit_bones.new(f"grip_{sd}")
            b.head = self.M0[sd] @ PALM
            b.tail = self.M0[sd] @ (PALM + Vector((0, 0.02, 0)))
            b.parent = arm.data.edit_bones[f"hand_{sd}"]
            b.use_deform = False
        bpy.ops.object.mode_set(mode="OBJECT")
        upd()
        for sd in "LR":
            arm.pose.bones[f"grip_{sd}"].rotation_mode = "QUATERNION"
            o = bpy.data.objects[f"ANCHOR_hand_{sd}_grip"]
            self.old_grip[sd] = o.matrix_world.translation.copy()
            o.parent = None
            o.matrix_parent_inverse = Matrix.Identity(4)
            o.matrix_world = Matrix.Translation(arm.data.bones[f"grip_{sd}"].head_local)
            upd()
            self.rig.attach(o, f"grip_{sd}")
        upd()

    def old_grip_now(self, sd):
        pb = self.arm.pose.bones[f"hand_{sd}"]
        return pb.matrix @ pb.bone.matrix_local.inverted() @ self.old_grip[sd]

    def set_grip(self, sd, p):
        pb = self.arm.pose.bones[f"grip_{sd}"]
        M = pb.matrix.copy()
        M.translation = Vector(p)
        pb.matrix = M
        upd()

    # ---------------------------------------------------------- poses
    def read(self, name):
        act = bpy.data.actions.get(name)
        if act is None:
            return None
        ad = self.arm.animation_data or self.arm.animation_data_create()
        ad.action = act
        if getattr(ad, "action_slot", None) is None and getattr(act, "slots", None):
            ad.action_slot = act.slots[0]
        for pb in self.arm.pose.bones:
            if pb.name.split("_")[0] in H.DIGITS + ("grip",):
                pb.rotation_quaternion = (1, 0, 0, 0)
                pb.location = (0, 0, 0)
        bpy.context.scene.frame_set(1)
        ch = {pb.name: (pb.location.copy(), pb.rotation_quaternion.copy(), pb.scale.copy()) for pb in self.arm.pose.bones}
        ad.action = None
        return ch

    def write(self, ch):
        for pb in self.arm.pose.bones:
            pb.location, pb.rotation_quaternion, pb.scale = ch[pb.name]
        upd()

    def key(self, name):
        old = bpy.data.actions.get(name)
        if old:
            bpy.data.actions.remove(old)
        self.rig.key_pose(name)

    def frame(self, sd):
        """The hand's own frame as it is posed now: hand -> figure."""
        pb = self.arm.pose.bones[f"hand_{sd}"]
        return pb.matrix @ pb.bone.matrix_local.inverted() @ self.M0[sd]

    def axes(self, sd, y, z):
        """x, y, z of a hand that points along y and turns its palm to z (as near as y lets it)."""
        y = nrm(y)
        z = Vector(z)
        z = nrm(z - y * z.dot(y))
        x = y.cross(z) * (1 if sd == "R" else -1)
        return x, y, z

    def set_hand(self, sd, W, y, z):
        """The wrist to W by the arm, the hand turned to its frame."""
        E = self.rig.head(f"forearm_{sd}")
        S = self.rig.head(f"upper_arm_{sd}")
        hint = Vector(self.elbow) if self.elbow else E - (S + self.rig.head(f"hand_{sd}")) / 2
        if hint.length < 0.004:
            hint = Vector((0, 0.5, -0.3))
        if W is not None:
            miss = self.rig.ik2(f"upper_arm_{sd}", f"forearm_{sd}", W, hint)
            if miss > 0.004 * self.k:
                self.notes.append(f"{self.cur} {sd}: {miss * 100:.1f} cm out of reach")
        x, y, z = self.axes(sd, y, z)
        pb = self.arm.pose.bones[f"hand_{sd}"]
        M = Matrix((x * self.k, y * self.k, z * self.k)).transposed().to_4x4()
        M.translation = self.rig.head(f"hand_{sd}")
        P = M @ self.M0[sd].inverted() @ pb.bone.matrix_local
        pb.matrix = P
        upd()
        pb.location = (0, 0, 0)
        pb.scale = (1, 1, 1)
        upd()
        fa = self.rig.bone_dir(f"forearm_{sd}")
        bend = math.degrees(math.acos(max(-1, min(1, fa.dot(y)))))
        if bend > 65:
            self.notes.append(f"{self.cur} {sd}: wrist bent {bend:.0f}")
        return self.frame(sd)

    def fingers(self, sd, pose):
        H.apply_turns(self.arm, sd, self.M0[sd], H.joint_turns(self.cage, pose))

    # ---------------------------------------------------------- things
    def parts(self, names):
        return [o for o in (bpy.data.objects.get(f"PROP_{self.cur}_{n}") for n in names or ()) if o]

    def verts(self, objs):
        return np.array([tuple(self.world[o.name] @ v.co) for o in objs for v in o.data.vertices])

    def round_part(self, objs, near):
        """Axis, a point on it by `near`, and the radius there, of a rod, a cone or a bent tube."""
        P = self.verts(objs)
        d = np.linalg.norm(P - np.array(near), axis=1)

        def fit(Q):
            # a short wide thing's own axis is not its longest: the axis about which its points are roundest
            c = Q.mean(0)
            vt = np.linalg.svd(Q - c, full_matrices=False)[2]
            best = None
            for v in vt:
                t = (Q - c) @ v
                rad = np.linalg.norm(Q - c - np.outer(t, v), axis=1)
                A = np.stack([np.ones(len(t)), t], 1)
                co = np.linalg.lstsq(A, rad, rcond=None)[0]
                err = np.abs(A @ co - rad).mean() / max(1e-6, rad.mean())
                if best is None or err < best[0] - 0.02:
                    best = (err, v, co)
            return best + (Q, c)
        best = fit(P)
        self.bent = bent = best[0] > 0.12
        if bent:
            # bent (a hose, a handle, a string): only the piece in the hand
            for w in (0.10, 0.06):
                L = P[d < w * self.k]
                if len(L) >= 20:
                    f = fit(L)
                    if f[0] < best[0] - 0.02:
                        best = f
        err, a, co, Q, c = best
        t0 = float((np.array(near) - c) @ a)
        t = (Q - c) @ a
        t0 = max(t.min() + 0.005, min(t.max() - 0.005, t0))
        # as wide as it is under the wider of the hand's two sides
        r = max(0.003, float(co[0] + co[1] * t0) + (min(abs(co[1]), 0.5) * 0.026 * self.k if not bent else 0.0))
        return Vector(a), Vector(c + a * t0), r

    # ---------------------------------------------------------- jobs
    def rod(self, sd, j, g, ball=False):
        objs = self.parts(j.get("part"))
        if ball:
            P = self.verts(objs)
            c = Vector((P.min(0) + P.max(0)) / 2)
            r = float((P.max(0) - P.min(0)).max() / 2)
            a = None
        elif objs:
            a, c, r = self.round_part(objs, g)
            if j.get("axis"):
                a = nrm(j["axis"])
        else:
            a, c, r = nrm(j["axis"]), self.point(j["at"], sd, g) + Vector(j.get("by", (0, 0, 0))), None
        r = (j["r"] if j.get("r") else r / self.k)
        yy, zz = G.seat_of(r)
        if j.get("apart"):
            c = c + a * j["apart"]
        if j.get("up"):
            c = c + a * (j["up"] * self.k * (1 if a.dot(Vector(j["thumb"])) >= 0 else -1))
        E = self.rig.head(f"forearm_{sd}")
        for _ in range(4):
            if ball and j.get("side"):
                y = nrm(j["y"])
                x, y, z = self.axes(sd, y, -Vector(j["side"]))
            else:
                th = Vector(j["thumb"])
                x = a * (1 if a.dot(th) >= 0 else -1) if a else nrm(th)
                y = Vector(j["y"]) if j.get("y") else c - E
                y = nrm(y - x * y.dot(x))
                z = x.cross(y) * (1 if sd == "R" else -1)
                y = self.slant(x, y, z, c - E)
            W = c - (y * yy + z * zz) * self.k
            M = self.set_hand(sd, W, y, z)
            E = self.rig.head(f"forearm_{sd}")
        sdf = None
        # a bent thing is taken as the straight piece of it that lies in the hand, or the outer fingers catch on the bend
        if objs and (ball or not self.bent):
            sdf = self.sdf(objs, M)
            if not ball:
                ax = (M.inverted().to_3x3() @ a).normalized()
                near = G.rod(M.inverted() @ c, ax, r * 0.9)
                f = sdf
                sdf = lambda q: min(f(q), near(q))
        ax = tuple((M.inverted().to_3x3() @ a).normalized()) if a else (1, 0, 0)
        pose = G.round_hold(self.cage, r, sdf=sdf, thumb=j.get("lay", "auto"), axis=ax)
        self.fingers(sd, pose)
        # what it closes on, or the middle of the fist when the arm did not reach
        q = self.frame(sd) @ Vector((0, yy, zz))
        if ball:
            return self.frame(sd) @ Vector((0, yy, 0.0165))
        return c if (q - c).length < 0.01 * self.k else q

    @staticmethod
    def slant(x, y, z, fa, free=35.0, most=32.0):
        """A rod may lie aslant across the palm: where the wrist would bend more than `free` degrees, the hand turns about the line out of its
        palm toward the forearm's own line, `most` degrees at the farthest."""
        fa = nrm(fa)
        bend = math.degrees(math.acos(max(-1, min(1, fa.dot(y)))))
        s = math.degrees(math.atan2(fa.dot(x), fa.dot(y)))
        lim = min(most, max(0.0, bend - free))
        s = math.radians(max(-lim, min(lim, s)))
        return nrm(y * math.cos(s) + x * math.sin(s))

    def sdf(self, objs, M):
        inv = M.inverted()
        trees = []
        from mathutils.bvhtree import BVHTree
        rays = [Vector(v).normalized() for v in ((0.31, 0.87, 0.38), (-0.72, 0.21, 0.66), (0.44, -0.35, -0.83))]
        for o in objs:
            W = inv @ self.world[o.name]
            o.data.calc_loop_triangles()
            T = [tuple(t.vertices) for t in o.data.loop_triangles]
            if W.to_3x3().determinant() < 0:
                T = [(a, c, b) for a, b, c in T]
            V = [W @ v.co for v in o.data.vertices]
            n = {}
            for p in o.data.polygons:
                for e in p.edge_keys:
                    n[e] = n.get(e, 0) + 1
            lo, hi = (Vector([f(v[i] for v in V) for i in range(3)]) for f in (min, max))
            trees.append((BVHTree.FromPolygons(V, T), all(c == 2 for c in n.values()), lo, hi))

        def inside(t, q):
            v = 0
            for r in rays:
                p, n = q, 0
                while n < 40:
                    loc, _, _, _ = t.ray_cast(p, r)
                    if loc is None:
                        break
                    n += 1
                    p = loc + r * 1e-5
                v += n % 2
            return v >= 2

        def d(q):
            # near an edge the nearest face's own direction does not tell inside from outside: a closed thing is asked by counting its walls
            best = 9.0
            for t, closed, lo, hi in trees:
                loc, nor, _, dist = t.find_nearest(q)
                if loc is None:
                    continue
                if closed:
                    neg = all(lo[i] <= q[i] <= hi[i] for i in range(3)) and inside(t, q)
                else:
                    neg = (q - loc).dot(nor) < 0
                best = min(best, -dist if neg else dist)
            return best
        return d

    def point(self, at, sd, g):
        sg = 1 if sd == "L" else -1
        if at == "grip":
            return g
        if at == "seat":
            return bpy.data.objects["ANCHOR_seat"].matrix_world.translation.copy()
        if at == "middle":
            m = (self.g0["L"] + self.g0["R"]) / 2
            return Vector((0, m.y, m.z))
        if at == "box":
            P = self.verts(self.parts(("box",)))
            return Vector((sg * 0.105 * self.k, P[:, 1].min(), P[:, 2].min()))
        if at == "elbow":           # the other arm's
            return self.rig.head(f"forearm_{'R' if sd == 'L' else 'L'}").copy()
        if at.startswith("top:"):
            P = self.verts(self.parts((at[4:],)))
            return Vector(P[P[:, 2] > P[:, 2].max() - 0.012 * self.k].mean(0))
        if at.startswith("side:"):
            P = self.verts(self.parts((at[5:],)))
            c = (P.min(0) + P.max(0)) / 2
            return Vector((P[:, 0].max() if sg > 0 else P[:, 0].min(), c[1], c[2]))
        o = bpy.data.objects.get(f"ANCHOR_{at}@{self.cur}")
        return self.world[o.name].translation.copy() if o else g

    def flat(self, sd, j, g):
        """A cover or a card: the plate nearest the hand; the hand comes in over its nearest edge, fingers behind, thumb on the reader's side.
        With `edge` it is the first of the parts, and where on it is given (hand_jobs)."""
        if j.get("edge"):
            return self.flat_at(sd, j)
        best = None
        for o in self.parts(j["part"]):
            P = self.verts([o])
            c = P.mean(0)
            _, s, vt = np.linalg.svd(P - c, full_matrices=False)
            n = Vector(vt[2])
            half = float(np.abs((P - c) @ vt[2]).max())
            u, v = Vector(vt[0]), Vector(vt[1])
            hu, hv = float(np.abs((P - c) @ vt[0]).max()), float(np.abs((P - c) @ vt[1]).max())
            q = g - Vector(c)
            pu, pv = max(-hu, min(hu, q.dot(u))), max(-hv, min(hv, q.dot(v)))
            d = (q - u * pu - v * pv).length
            if best is None or d < best[0]:
                best = (d, Vector(c), n, half, u, v, hu, hv, pu, pv)
        _, c, n, half, u, v, hu, hv, pu, pv = best
        eye = self.rig.tail("head")
        if n.dot(eye - c) < 0:
            n = -n
        E = self.rig.head(f"forearm_{sd}")
        y = c - E
        y = nrm(y - n * y.dot(n))
        # the edge the hand comes over: back from the hand's place along -y to the plate's rim
        o = c + u * max(-hu * 0.75, min(hu * 0.75, pu)) + v * max(-hv * 0.75, min(hv * 0.75, pv))
        back = min(((hu * (1 if y.dot(u) < 0 else -1) - (o - c).dot(u)) / -y.dot(u)) if abs(y.dot(u)) > 1e-3 else 9,
                   ((hv * (1 if y.dot(v) < 0 else -1) - (o - c).dot(v)) / -y.dot(v)) if abs(y.dot(v)) > 1e-3 else 9)
        rim = o - y * back
        h = half / self.k
        z0 = 0.0130 + h
        W = rim - (y * j.get("deep", 0.052) + n * z0) * self.k
        M = self.set_hand(sd, W, y, n)
        self.fingers(sd, G.flat_hold(self.cage, h, z=z0))

    def flat_at(self, sd, j):
        """An open book's cover by its foot or its outer side: `along` that edge (-1 to 1: outward on the foot, up on the side), the hand turned
        `lean` degrees from square to the edge (outward on the foot, up on the side), so that it goes on from the forearm. "back": from the
        side too, but the whole hand behind the covers, `deep` from the edge to the wrist's far side (negative: that far in)."""
        c, o = (Vector(self.verts(self.parts((n,))).mean(0)) for n in j["part"])
        P = self.verts(self.parts(j["part"][:1]))
        vt = np.linalg.svd(P - np.array(c), full_matrices=False)[2]
        hu, hv, half = (float(np.abs((P - np.array(c)) @ v).max()) for v in vt)
        u, w, n = (Vector(v) for v in vt)
        u = u if u.z > 0 else -u
        w = w if w.dot(c - o) > 0 else -w
        n = n if n.dot(self.rig.tail("head") - c) > 0 else -n
        t, a, deep = j["along"], math.radians(j["lean"]), j.get("deep", 0.052)
        if j["edge"] == "foot":
            rim, y = c - u * hu + w * (hv * t), u * math.cos(a) + w * math.sin(a)
        else:
            rim, y = c + w * hv + u * (hu * t), u * math.sin(a) - w * math.cos(a)
        h = half / self.k
        z0 = 0.0130 + h
        M = self.set_hand(sd, rim - (y * deep + n * z0) * self.k, y, n)
        if j["edge"] == "back":
            # the open hand under it: the fingers follow both covers over the spine, the thumb lies beside them
            f = self.sdf(self.parts(j["part"]), M)
            self.fingers(sd, G.close_fingers(self.cage, f, start=(-6, 2, 2), limit=(40, 30, 20), pose=H.POSES["flat"], palm=False))
            return
        tip = j.get("tip")
        self.fingers(sd, G.flat_hold(self.cage, h, z=z0, tip=(tip[0], deep + tip[1]) if tip else None))

    def do(self, sd, j, g):
        d = j["do"]
        self.elbow = j.get("elbow")
        if d in ("rod", "ball"):
            return self.rod(sd, j, g, d == "ball")
        if d == "flat":
            return self.flat(sd, j, g)
        if d == "arm":
            return self.on_arm(sd, j)
        fa = self.rig.bone_dir(f"hand_{sd}")
        if d == "pose":
            y = Vector(j["y"]) if j.get("y") else fa
            z = Vector(j["palm"]) if j.get("palm") else self.frame(sd).to_3x3() @ Vector((0, 0, 1))
            self.set_hand(sd, self.rig.head(f"hand_{sd}") + Vector(j["shift"]) * self.k if j.get("shift") else None, y, z)
            self.fingers(sd, H.POSES[j["pose"]])
            return None
        x, y, z = self.axes(sd, j["y"], j["z"])
        p = self.point(j["at"], sd, g) + Vector(j.get("shift", (0, 0, 0))) * self.k
        ox, oy, oz = j["on"]
        W = p - (x * ox + y * oy + z * oz) * self.k
        M = self.set_hand(sd, W, y, z)
        pose = H.POSES[j["pose"]]
        if j.get("close"):
            f = self.sdf(self.parts(j["close"]), M)
            pose = G.close_fingers(self.cage, f, start=(-6, 2, 2), limit=(70, 75, 45), pose=pose, palm=False)
            if j.get("thumb_on", True):
                pose, _ = G.solve_thumb(self.cage, pose, [], f, near=pose["thumb"], ease=0.05, touch=0.02)
        self.fingers(sd, pose)

    def on_arm(self, sd, j):
        """The hand laid round the other arm above its elbow, the arms folded. t: how far down that arm; over: how far off it (one forearm
        passes before the other)."""
        o = "L" if sd == "R" else "R"
        S, E = self.rig.head(f"upper_arm_{o}"), self.rig.head(f"forearm_{o}")
        a = nrm(E - S)
        c = S.lerp(E, j["t"])
        r = 0.036
        x, y, z = self.axes(sd, j["y"], Vector(j["palm"]) - a * Vector(j["palm"]).dot(a))
        W = c - (y * 0.058 + z * (0.0165 + r + j.get("over", 0))) * self.k
        M = self.set_hand(sd, W, y, z)
        inv = M.inverted()
        f = G.rod(inv @ c, (inv.to_3x3() @ a).normalized(), r)
        pose = G.close_fingers(self.cage, f, start=(-4, 2, 2), limit=(60, 62, 40), pose=H.POSES["drape"], palm=False)
        self.fingers(sd, pose)

    def old_shape(self, A, sd):
        """What the hand it replaces was in this pose: ("open", palm) or ("point", palm) or None."""
        c = {}
        for n in self.cfg["poses"][A].get("show", []):
            if is_old(n) and (n.endswith(sd) or n[:-1].endswith(sd)):
                o = bpy.data.objects[n]
                P = np.array([tuple(self.world[n] @ v.co) for v in o.data.vertices])
                c[n.split("_")[-1].lstrip("w")] = Vector(P.mean(0))
        if f"palm{sd}" in c:
            y = self.rig.bone_dir(f"hand_{sd}")
            x = c[f"thumb{sd}"] - c[f"palm{sd}"]
            x = nrm(x - y * x.dot(y))
            return "open", x.cross(y) * (1 if sd == "R" else -1)
        if any(q.startswith("index") for q in c):
            return "point", None
        return None

    def pose(self, A):
        self.cur = A
        main, twin = self.read(A), self.read(A + "__p")
        self.write(main)
        show = [bpy.data.objects[n] for n in self.cfg["poses"][A].get("show", [])]
        for o in show:
            o.hide_viewport = False
        upd()
        anc = [o for o in bpy.data.objects if o.name.startswith("ANCHOR_") and o.name.split(".")[0].endswith("@" + A)]
        self.world = {o.name: o.matrix_world.copy() for o in show + anc}
        self.g0 = {sd: self.old_grip_now(sd) for sd in "LR"}
        # what the hands carry stays where the pose had it, but for the few things of hand_jobs.MOVED
        if A in hand_jobs.MOVED:
            by = Vector(hand_jobs.MOVED[A]) * self.k
            for o in show + anc:
                if o.parent_type == "BONE" and o.parent_bone.split("_")[0] in ("hand", "forearm"):
                    self.world[o.name] = Matrix.Translation(by) @ self.world[o.name]
            self.g0 = {sd: g + by for sd, g in self.g0.items()}
        jobs = {sd: hand_jobs.job(A, sd, self.long_sleeve) for sd in "LR"}
        if all(j and j["do"] == "rod" and j.get("at") == "grip" for j in jobs.values()):
            # two hands on one bar lie side by side with half a hand's room between them: closer, the two fists read as one row of eight fingers
            ax = nrm(jobs["L"]["axis"])
            gap = (self.g0["L"] - self.g0["R"]).dot(ax)
            wide = 0.090 * self.k
            if abs(gap) < wide and ((self.g0["L"] - self.g0["R"]) - ax * gap).length < wide:
                s = (hand_jobs.APART * self.k - abs(gap)) / 2 * (1 if gap >= 0 else -1)
                jobs["L"]["apart"], jobs["R"]["apart"] = s, -s
                jobs["R"]["axis"] = tuple(ax)
        for sd in "RL":
            j = jobs[sd]
            old = self.old_shape(A, sd)
            if j is None and old:
                shape, palm = old
                if shape == "point":
                    palm = Vector((-0.9 if sd == "L" else 0.9, 0, -0.45))
                j = dict(do="pose", pose=shape if shape == "point" else hand_jobs.OPEN.get(A, "open"), palm=palm)
            if j is None:
                j = dict(do="pose", pose="rest")
            held = self.do(sd, j, self.g0[sd])
            self.set_grip(sd, held if held is not None else self.frame(sd) @ PALM)
            self.moved.append((A, sd, j["do"], ((held if held is not None else self.frame(sd) @ PALM) - self.g0[sd]).length / self.k))
        for o in show + anc:
            if o.parent_type == "BONE" and o.parent_bone.split("_")[0] in ("hand", "forearm"):
                W = self.world[o.name]
                o.parent = None
                o.matrix_parent_inverse = Matrix.Identity(4)
                o.matrix_world = W
                upd()
                self.rig.attach(o, self.par[o.name])
        tip = bpy.data.objects.get(f"ANCHOR_fingertip_L@{A}")
        if tip:
            tip.matrix_world = Matrix.Translation(self.rig.tail("index_3_L"))
            upd()
        self.key(A)
        if twin:
            now = {pb.name: (pb.location.copy(), pb.rotation_quaternion.copy(), pb.scale.copy()) for pb in self.arm.pose.bones}
            for n in now:
                if n.split("_")[0] in H.DIGITS + ("grip",) or n[:-2] in ("upper_arm", "forearm", "hand"):
                    twin[n] = now[n]
            self.write(twin)
            self.key(A + "__p")
        for o in show:
            o.hide_viewport = True
        self.rig.reset()

    def finish(self):
        """The hands this one replaces go, from the file and from the family's config."""
        gone = {o.name for o in bpy.data.objects if o.name.startswith("PROP_") and is_old(o.name)} | {"Hand_L", "Hand_R", "Thumb_L", "Thumb_R"}
        for n in gone:
            o = bpy.data.objects.get(n)
            if o:
                bpy.data.objects.remove(o)
        for p in self.cfg["poses"].values():
            p["show"] = [n for n in p.get("show", []) if n not in gone]
            p["hide"] = [n for n in p.get("hide", []) if n not in gone]
            p["props"] = [n for n in p.get("props", []) if not is_old("_" + n)]
        for key in ("prop_objects", "hideable_objects"):
            if key in self.cfg:
                self.cfg[key] = [n for n in self.cfg[key] if n not in gone]


def fit_catalog(cast, out):
    """cast_catalog.json without the parts of the old hands, and with the poses of hand_jobs.SAME."""
    p = os.path.join(cast, "cast_catalog.json")
    if os.path.exists(p):
        c = json.load(open(p))
        for a in c["actions"].values():
            a["props"] = [n for n in a.get("props", []) if not is_old("_" + n)]
        for new, (src, less, what) in hand_jobs.SAME.items():
            c["actions"][new] = dict(c["actions"][src], description=what, tags=[t for t in c["actions"][src]["tags"] if t != "dog"], prop_anchors=[],
                                     props=[n for n in c["actions"][src]["props"] if n not in less])
            for f in c["families"].values():
                if src in f["poses"] and new not in f["poses"]:
                    f["poses"].insert(f["poses"].index(src), new)
        json.dump(c, open(os.path.join(out, "cast_catalog.json"), "w"), indent=1)


def same_poses(cfg):
    """The poses of hand_jobs.SAME, from the ones they are made of: the action (and its side view's) copied, the props they have no use for left out."""
    for new, (src, less, _) in hand_jobs.SAME.items():
        if src not in cfg["poses"]:
            continue
        for end in ("", "__p"):
            a = bpy.data.actions.get(src + end)
            old = bpy.data.actions.get(new + end)
            if old:
                bpy.data.actions.remove(old)
            if a:
                b = a.copy()
                b.name = new + end
                b.use_fake_user = True
        p = json.loads(json.dumps(cfg["poses"][src]))
        p["action"] = new
        if p.get("action_profile"):
            p["action_profile"] = new + "__p"
        p["show"] = [n for n in p.get("show", []) if n not in {f"PROP_{src}_{x}" for x in less}]
        p["props"] = [n for n in p.get("props", []) if n not in less]
        cfg["poses"][new] = p


def main(cast, fam, out, only=None):
    bpy.ops.wm.open_mainfile(filepath=os.path.join(cast, fam + ".blend"))
    cfg = json.load(open(os.path.join(cast, fam + ".json")))
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    for pb in arm.pose.bones:
        pb.rotation_mode = "QUATERNION"
    ln = arm.data.bones["hand_L"].length
    from castlib.specs import PEOPLE
    child = PEOPLE[fam]["age"] == "child"
    k = ln / (0.055 / 0.66 if child else 0.075)
    same_poses(cfg)
    f = Fitter(arm, cfg, k)
    # (people.build_person's own rule)
    f.long_sleeve = PEOPLE[fam].get("top") in ("long", "hoodie", "cardigan") or PEOPLE[fam].get("sleeves") == "long"
    f.par = {o.name: o.parent_bone for o in bpy.data.objects if o.parent_type == "BONE"}
    for A in sorted(cfg["poses"]):
        if only and A not in only:
            continue
        f.pose(A)
    f.notes = list({n.rsplit(":", 1)[0] + n.split(":", 1)[1].strip(" 0123456789."): n for n in f.notes}.values())
    f.finish()
    os.makedirs(out, exist_ok=True)
    if only:
        cfg["poses"] = {a: p for a, p in cfg["poses"].items() if a in only}
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(out, fam + ".blend")), compress=True)
    json.dump(cfg, open(os.path.join(out, fam + ".json"), "w"), indent=1)
    far = sorted((m for m in f.moved if m[3] > 0.045), key=lambda m: -m[3])
    if os.environ.get("HAND_MOVES"):
        print("MOVES", json.dumps([(a, s, d, round(x * 100, 1)) for a, s, d, x in far]))
    for n in f.notes:
        print("NOTE", n)
    print("FITTED", fam, "k", round(k, 3), "wrist", round(f.wrist, 4), len(cfg["poses"]), "poses")


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    main(a[0], a[1], a[2], a[3].split(",") if len(a) > 3 else None)
    if len(a) < 4:
        fit_catalog(a[0], a[2])
