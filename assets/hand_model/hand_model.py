"""One hand for the TPDB cast: a single jointed mesh, used for every pose and every view.

The hand is modelled once, in its own frame, and posed with bones; nothing in here knows about a camera.

    x  toward the thumb        y  along the hand, wrist to finger tips        z  out of the palm

Measures are metres of a standard grown figure; `k` (PersonCtx.k) scales them to a person.
See README.md beside this file for how to use it.
"""
import math

import bpy
import bmesh
from mathutils import Matrix, Quaternion, Vector

FINGERS = ("index", "middle", "ring", "little")
DIGITS = FINGERS + ("thumb",)

# ------------------------------------------------------------------ the hand's measures
# mcp: the knuckle joint (x, y); seg: the three bones' lengths; r: half width at the root, the middle joint and the tip;
# fan: degrees the finger leans toward the thumb as modelled (the fingers just clear each other)
SHAPE = dict(
    finger=dict(
        index=dict(mcp=(0.0305, 0.0650), seg=(0.0350, 0.0235, 0.0215), r=(0.0116, 0.0112, 0.0102), fan=7.0),
        middle=dict(mcp=(0.0102, 0.0680), seg=(0.0385, 0.0265, 0.0220), r=(0.0118, 0.0114, 0.0104), fan=2.0),
        ring=dict(mcp=(-0.0102, 0.0655), seg=(0.0355, 0.0250, 0.0215), r=(0.0115, 0.0111, 0.0101), fan=-3.0),
        little=dict(mcp=(-0.0295, 0.0600), seg=(0.0285, 0.0195, 0.0195), r=(0.0106, 0.0101, 0.0092), fan=-9.0),
    ),
    web=0.0150,         # from the knuckle joint to where the fingers part
    depth=0.94,         # a finger's half depth as a part of its half width
    # rows of the palm, wrist to knuckles: (y, half width, half depth of the back, half depth of the palm side, 0 oval .. 1 the fingers' own layout)
    palm=((-0.0190, 0.0170, 0.0170, 0.0170, 0.0), (-0.0095, 0.0275, 0.0275, 0.0275, 0.0), (0.0030, 0.0305, 0.0295, 0.0295, 0.0),
          (0.0205, 0.0350, 0.0230, 0.0262, 0.35), (0.0440, 0.0408, 0.0184, 0.0222, 0.85), (0.0540, 0.0420, 0.0168, 0.0190, 1.0)),
    wrist=0.0300,       # the forearm's half width at the wrist the first three rows are drawn for; Cage(wrist=...) fits them to another
    knuckle=(0.0148, 0.0150),       # half depth of back and palm at the knuckle joints
    # the thumb: cmc: its root joint; fan, rise: how far each of its three bones leans off the hand's length and out of the palm, degrees (the
    # first goes well out to the side, the other two turn back up beside the hand); r: half width at the root, the two joints and the tip;
    # gap: how far the skin between it and the index keeps off the palm's side
    thumb=dict(cmc=(0.0200, 0.0130, 0.0025), fan=(50.0, 34.0, 38.0), rise=(8.0, 8.0, 7.0), seg=(0.0360, 0.0290, 0.0250), r=(0.0160, 0.0141, 0.0127, 0.0112),
               gap=0.0010, rows=(2, 4)),
)

SUB = 2             # subdivision levels of the finished surface
OCT = 1.0 / 0.902   # an eight-sided ring drawn in by the subdivision, let out again


def _oval(ang, w, hb, hp, p=2.0):
    c, s = math.cos(ang), math.sin(ang)
    e = 2.0 / p
    return (w * math.copysign(abs(c) ** e, c), (hp if s > 0 else hb) * math.copysign(abs(s) ** e, s))


class Cage:
    """The hand's cage: vertices, quads, bone weights and the bones, in the hand's own frame."""

    def __init__(self, shape=SHAPE, wrist=None):
        self.q = shape = dict(shape)
        if wrist:
            f = wrist / shape["wrist"]
            shape["palm"] = tuple((y, w * (f if i < 3 else (1 + (f - 1) * 0.4 if i == 3 else 1)), hb * (f if i < 3 else 1), hp * (f if i < 3 else 1), b)
                                  for i, (y, w, hb, hp, b) in enumerate(shape["palm"]))
        self.V, self.F, self.W = [], [], []
        self.bones = {}         # name -> (head, tail, parent)
        self._bones()
        self._build()

    def v(self, co, **w):
        self.V.append(Vector(co))
        t = sum(w.values())
        self.W.append({n: x / t for n, x in w.items() if x > 0})
        return len(self.V) - 1

    # -------------------------------------------------------------- bones
    def _bones(self):
        for f in FINGERS:
            q = self.q["finger"][f]
            a = math.radians(q["fan"])
            d = Vector((math.sin(a), math.cos(a), 0))
            p = Vector((*q["mcp"], 0))
            par = "hand"
            for i, ln in enumerate(q["seg"]):
                n = f"{f}_{i + 1}"
                self.bones[n] = (p.copy(), p + d * ln, par)
                p, par = p + d * ln, n
        q = self.q["thumb"]
        p = Vector(q["cmc"])
        par = "hand"
        for i, ln in enumerate(q["seg"]):
            n = f"thumb_{i + 1}"
            a, e = math.radians(q["fan"][i]), math.radians(q["rise"][i])
            d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
            self.bones[n] = (p.copy(), p + d * ln, par)
            p, par = p + d * ln, n

    # -------------------------------------------------------------- mesh
    def _tube(self, ring, centers, frame, last):
        """Rings of eight on from `ring`, then a round cap. centers: (point, half width, half depth, weights)."""
        ux, uz = frame
        for c, rw, rd, w in centers:
            new = []
            for i in range(8):
                a = math.radians(45 * i)
                new.append(self.v(c + ux * (math.cos(a) * rw * OCT) + uz * (math.sin(a) * rd * OCT), **w))
            for i in range(8):
                j = (i + 1) % 8
                self.F.append((ring[i], ring[j], new[j], new[i]))
            ring = new
        tip, w = last
        c = self.v(tip, **w)
        for i in range(0, 8, 2):
            self.F.append((c, ring[i], ring[i + 1], ring[(i + 2) % 8]))

    def _build(self):
        q = self.q
        fg = [q["finger"][f] for f in FINGERS]
        dep = q["depth"]
        # the nine columns across the hand, thumb side first: a corner, the index's middle, the web, the middle finger's middle, ...
        xs = [g["mcp"][0] for g in fg]
        rr = [g["r"][0] for g in fg]
        webx = [(xs[i] - rr[i] + xs[i + 1] + rr[i + 1]) / 2 for i in range(3)]
        cols = [xs[0] + rr[0] * 0.74, xs[0], webx[0], xs[1], webx[1], xs[2], webx[2], xs[3], xs[3] - rr[3] * 0.74]
        side_t, side_l = xs[0] + rr[0] * 1.04, xs[3] - rr[3] * 1.04
        half = (side_t - side_l) / 2
        mid = (side_t + side_l) / 2
        owner = [("index",), ("index",), ("index", "middle"), ("middle",), ("middle", "ring"), ("ring",), ("ring", "little"), ("little",), ("little",)]

        def layout(i):
            """Ring vertex i of 20: (kind, column). Back 0..8 thumb side to little side, 9 the little side, palm 10..18 back again, 19 the thumb side."""
            if i <= 8:
                return "b", i
            if i == 9:
                return "l", None
            if i <= 18:
                return "p", 18 - i
            return "t", None

        def lay_xz(i, w, hb, hp):
            kd, c = layout(i)
            s = w / half
            if kd == "t":
                return (half * s, 0.0)
            if kd == "l":
                return (-half * s, 0.0)
            x = (cols[c] - mid) * s
            edge = {0: 0.74, 8: 0.74, 1: 0.97, 7: 0.97}.get(c, 1.0)
            return (x, (-hb if kd == "b" else hp) * edge)

        def ring_angle(i):
            # back thumb corner first; evenly round the oval, z negative on the back
            return math.radians(-18 - 18 * i)

        rows = []
        for y, w, hb, hp, b in q["palm"]:
            row = []
            for i in range(20):
                ox, oz = _oval(ring_angle(i), w, hb, hp)
                lx, lz = lay_xz(i, w, hb, hp)
                row.append([Vector((ox + (lx - ox) * b + mid * b, y, oz + (lz - oz) * b)), {"hand": 1.0}])
            rows.append(row)
        # the knuckle joints' row, bent to the arc of the knuckles
        kb, kp = q["knuckle"]
        row = []
        for i in range(20):
            kd, c = layout(i)
            x, z = lay_xz(i, half, kb, kp)
            own = ("index",) if kd == "t" else ("little",) if kd == "l" else owner[c]
            y = sum(q["finger"][f]["mcp"][1] for f in own) / len(own)
            w = {"hand": 0.5}
            for f in own:
                w[f + "_1"] = 0.5 / len(own)
            row.append([Vector((x + mid, y, z)), w])
        rows.append(row)
        # the thumb's ball: the palm's thumb side carried along by the thumb's first bone
        a, b = q["thumb"]["rows"]
        for r in range(a - 1, b + 2):
            if r >= len(rows):
                break
            on = a <= r <= b
            for i, wt in ((19, 0.6), (0, 0.45), (18, 0.6), (17, 0.4), (16, 0.2), (1, 0.2)):
                wt = wt if on else wt * (0.35 if r > b else 0.06)        # the wrist's own line stays put
                p, w = rows[r][i]
                rows[r][i][1] = {**{n: x * (1 - wt) for n, x in w.items()}, "thumb_1": wt}
        ids = [[None if (i == 19 and a < r < b) else self.v(p, **w) for i, (p, w) in enumerate(row)] for r, row in enumerate(rows)]
        # the wrist end: a round cap inside the forearm
        c = self.v((0, q["palm"][0][0] - 0.004, 0), hand=1)
        for i in range(0, 20, 2):
            self.F.append((c, ids[0][i], ids[0][(i + 1) % 20], ids[0][(i + 2) % 20]))
        for r in range(len(ids) - 1):
            for i in range(20):
                j = (i + 1) % 20
                if a <= r < b and (i == 18 or i == 19):
                    continue        # the thumb grows out here
                self.F.append((ids[r][i], ids[r][j], ids[r + 1][j], ids[r + 1][i]))
        top = ids[-1]

        # ---- fingers
        web = q["web"]
        base = {}

        def at(f, s):
            h, t, _ = self.bones[f + "_1"]
            return h + (t - h).normalized() * s
        shared = {}
        for i in range(3):
            f, g = FINGERS[i], FINGERS[i + 1]
            m = (at(f, web) + at(g, web)) / 2
            x = m.x
            y = m.y
            w = {f + "_1": 0.42, g + "_1": 0.42, "hand": 0.16}
            hz = (rr[i] + rr[i + 1]) / 2 * dep
            shared[i] = (self.v((x, y - 0.0040, -hz * 0.80), **w), self.v((x, y - 0.0020, 0), **w), self.v((x, y + 0.0005, hz * 0.84), **w))
        for i, f in enumerate(FINGERS):
            r = rr[i]
            c = at(f, web)
            h, t, _ = self.bones[f + "_1"]
            d = (t - h).normalized()
            ux = Vector((d.y, -d.x, 0))
            uz = Vector((0, 0, 1))
            w1 = {f + "_1": 1.0}

            def rim(deg):
                an = math.radians(deg)
                return self.v(c + ux * (math.cos(an) * r * OCT) + uz * (math.sin(an) * r * dep * OCT), **w1)
            # ring of eight from the thumb side toward the palm: 0 thumb side, 2 palm, 4 little side, 6 back
            ring = [None] * 8
            ring[2], ring[6] = rim(90), rim(270)
            if i == 0:
                ring[0], ring[1], ring[7] = rim(0), rim(45), rim(315)
            else:
                B, M, P = shared[i - 1]
                ring[7], ring[0], ring[1] = B, M, P
            if i == 3:
                ring[3], ring[4], ring[5] = rim(135), rim(180), rim(225)
            else:
                B, M, P = shared[i]
                ring[5], ring[4], ring[3] = B, M, P
            base[f] = ring
            seg = q["finger"][f]["seg"]
            r0, r1, r2 = q["finger"][f]["r"]
            L1, L2, L3 = seg
            org = h

            def pt(s):
                return org + d * s

            def rad(s):
                if s <= L1:
                    return r0 + (r1 - r0) * s / L1
                return r1 + (r2 - r1) * min(1.0, (s - L1) / (L2 + L3 * 0.5))
            j = 0.0062
            s1, s2, s3 = L1, L1 + L2, L1 + L2 + L3
            stops = [(web + 0.0050, {1: 1}), ((web + 0.0050 + s1 - j) / 2, {1: 1}), (s1 - j, {1: 1}), (s1, {1: 1, 2: 1}), (s1 + j, {2: 1}),
                     (s2 - j, {2: 1}), (s2, {2: 1, 3: 1}), (s2 + j, {3: 1})]
            rings = [(pt(s), rad(s), rad(s) * dep, {f"{f}_{n}": x for n, x in w.items()}) for s, w in stops]
            for back, kk in ((0.0085, 1.0), (0.0040, 0.84), (0.0008, 0.52)):
                rings.append((pt(s3 - back), r2 * kk, r2 * dep * kk, {f + "_3": 1.0}))
            self._tube(ring, rings, (ux, uz), (pt(s3 + 0.0002), {f + "_3": 1.0}))
            # knuckle row to the finger's root
            cb = 1 + 2 * i
            lo = [19 if i == 0 else None, None, None, None, 9 if i == 3 else None, None, None, None]
            back = [top[cb - 1], top[cb], top[cb + 1]]
            palm = [top[18 - (cb - 1)], top[18 - cb], top[18 - (cb + 1)]]
            # back: ring 7 (thumb corner), 6, 5 (little corner)
            self.F.append((back[0], back[1], ring[6], ring[7]))
            self.F.append((back[1], back[2], ring[5], ring[6]))
            self.F.append((palm[1], palm[0], ring[1], ring[2]))
            self.F.append((palm[2], palm[1], ring[2], ring[3]))
            if i == 0:
                self.F.append((top[19], top[0], ring[7], ring[0]))
                self.F.append((top[18], top[19], ring[0], ring[1]))
            if i == 3:
                self.F.append((top[8], top[9], ring[4], ring[5]))
                self.F.append((top[9], top[10], ring[3], ring[4]))

        # ---- thumb
        tq = q["thumb"]
        B = [self.bones[f"thumb_{i}"] for i in (1, 2, 3)]
        D = [(t - h).normalized() for h, t, _ in B]
        L1, L2, L3 = tq["seg"]
        r0, r1, r2, r3 = tq["r"]
        ring = [ids[b][19], ids[b][18], ids[a + 1][18], ids[a][18], ids[a][19], ids[a][0], ids[a + 1][0], ids[b][0]]

        # the palm's edge on the thumb's side, and up along the index
        edge = [(rows[r][19][0].y, rows[r][19][0].x) for r in range(len(rows))] + [(at("index", web).y, at("index", web).x + rr[0])]

        def side(y):
            for (y0, x0), (y1, x1) in zip(edge, edge[1:]):
                if y <= y1:
                    return x0 + (x1 - x0) * max(0.0, (y - y0) / (y1 - y0))
            return edge[-1][1]
        root = [self.V[i].copy() for i in ring]

        def station(i, s, rw, w, turn=0.0, free=(1, 1, 1)):
            """A ring of eight round bone i, s along it. turn: how far its plane has gone over to the next bone's; free: how far it has come from
            the palm's side to the thumb's own round: toward the index, front and back, outer side."""
            T = D[i].lerp(D[min(i + 1, 2)], turn).normalized()
            U = (Vector((0, 1, 0)) - T * T.y).normalized()          # toward the index
            N = T.cross(U)
            if N.z < 0:
                N = -N
            c = B[i][0] + D[i] * s
            out = []
            for k in range(8):
                an = math.radians(45 * k)
                p = c + U * (math.cos(an) * rw * OCT) + N * (math.sin(an) * rw * dep * OCT)
                f = free[0] if k in (0, 1, 7) else free[1] if k in (2, 6) else free[2]
                p = root[k].lerp(p, f)
                if k in (0, 1, 7):
                    p.x = max(p.x, side(p.y) + tq["gap"])       # the skin between thumb and index stays outside the palm
                out.append(self.v(p, **{f"thumb_{n}": x for n, x in w.items()}))
            return out
        rings = [station(0, 0.0170, r0, {1: 1}, 0, (0.10, 0.45, 0.80)), station(0, 0.0260, (r0 + r1) / 2, {1: 1}, 0, (0.35, 0.80, 1)),
                 station(0, L1 - 0.0055, r1, {1: 1}, 0.2, (0.75, 1, 1)), station(0, L1, r1 * 1.01, {1: 1, 2: 1}, 0.5),
                 station(1, 0.0065, r1 * 0.95, {2: 1}), station(1, L2 * 0.52, (r1 + r2) / 2 * 0.93, {2: 1}),
                 station(1, L2 - 0.0060, r2 * 0.99, {2: 1}, 0.2), station(1, L2, r2 * 1.01, {2: 1, 3: 1}, 0.5), station(2, 0.0065, r2 * 1.01, {3: 1}),
                 station(2, L3 - 0.0100, r3 * 1.03, {3: 1}), station(2, L3 - 0.0046, r3 * 0.86, {3: 1}), station(2, L3 - 0.0009, r3 * 0.52, {3: 1})]
        for new in rings:
            for i in range(8):
                j = (i + 1) % 8
                self.F.append((ring[i], ring[j], new[j], new[i]))
            ring = new
        c = self.v(B[2][0] + D[2] * (L3 + 0.0002), thumb_3=1.0)
        for i in range(0, 8, 2):
            self.F.append((c, ring[i], ring[i + 1], ring[(i + 2) % 8]))


# ------------------------------------------------------------------ frames
def rest_frame(sd, wrist, k):
    """The hand's own frame to the figure at rest: the arm hangs, the palm faces the thigh, the thumb is in front. Mirrored for the left."""
    sg = 1 if sd == "L" else -1
    x, y, z = Vector((0, -1, 0)), Vector((0, 0, -1)), Vector((-sg, 0, 0))
    M = Matrix((x * k, y * k, z * k)).transposed().to_4x4()
    M.translation = Vector(wrist)
    return M


# ------------------------------------------------------------------ bones and mesh in Blender
def add_bones(arm, sd, M, parent, cage):
    """The finger bones on an armature that has a hand bone already."""
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.data.edit_bones
    for n, (h, t, par) in cage.bones.items():
        b = eb.new(f"{n}_{sd}")
        b.head, b.tail = M @ h, M @ t
        # the bone's x axis is the bend's axis on both hands, so a finger curls by a turn about its own x in Blender's viewport too
        ax = (M.to_3x3() @ Vector((0, 0, 1)))
        b.align_roll(ax)
        b.parent = eb[parent if par == "hand" else f"{par}_{sd}"]
    bpy.ops.object.mode_set(mode="OBJECT")
    for n in cage.bones:
        arm.pose.bones[f"{n}_{sd}"].rotation_mode = "QUATERNION"


def make_mesh(name, sd, M, cage, arm, hand_bone, material, sub=SUB):
    flip = M.to_3x3().determinant() < 0
    me = bpy.data.meshes.new(name)
    faces = [tuple(reversed(f)) if flip else f for f in cage.F]
    me.from_pydata([M @ v for v in cage.V], [], faces)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me)
    bm.free()
    for i, wd in enumerate(cage.W):
        for b, w in wd.items():
            n = hand_bone if b == "hand" else f"{b}_{sd}"
            (ob.vertex_groups.get(n) or ob.vertex_groups.new(name=n)).add([i], w, "REPLACE")
    # how fine the drawn line is, 0 at the wrist (as the arm's) to 1 from the middle of the palm on: fine_lines reads it
    g = ob.vertex_groups.new(name=FINE)
    for i, v in enumerate(cage.V):
        thumb = max((w for n, w in cage.W[i].items() if n.startswith("thumb")), default=0.0)
        t = max(0.2 + 0.8 * (v.y / 0.055), thumb)
        g.add([i], max(0.0, min(1.0, t)), "REPLACE")
    ob.parent = arm
    m = ob.modifiers.new("Armature", "ARMATURE")
    m.object = arm
    m.use_deform_preserve_volume = True
    s = ob.modifiers.new("Subsurf", "SUBSURF")
    s.levels = s.render_levels = sub
    for p in me.polygons:
        p.use_smooth = True
    if material:
        me.materials.append(material)
    return ob


def slim_forearm(skin, wrist, axis, k):
    """The forearm runs on into the old mitten; draw its end in so that it stays inside this hand (whose wrist is a round joint)."""
    a = Vector(axis).normalized()
    inv = skin.matrix_world.inverted()
    n = 0
    for v in skin.data.vertices:
        p = skin.matrix_world @ v.co - Vector(wrist)
        s = p.dot(a)
        if s > 0.002 * k and (p - a * s).length < 0.06 * k and s < 0.08 * k:
            f = 1 - 0.45 * min(1.0, s / (0.016 * k))
            v.co = inv @ (Vector(wrist) + a * min(s, 0.030 * k) + (p - a * s) * f)
            n += 1
    return n


# ------------------------------------------------------------------ the drawn line
FINE = "FineLine"
LINE = dict(inner=0.58, outer=0.50)     # the line on the hand as a part of the figure's own line: inside the hand, and round it


def _no_specks(short=0.020, join=0.003):
    """Nodes that take away the dots and ticks on a hand's skin where a fold only just shows. Strokes that meet in the picture (within
    `join`, whatever their depth) count as one run, and a run goes only when all of it together is shorter than `short`: a line is often several short strokes end to end, and
    judging them one by one would cut holes in it."""
    g = bpy.data.node_groups.get("TPDB_HAND_SPECKS")
    if g:
        return g
    g = bpy.data.node_groups.new("TPDB_HAND_SPECKS", "GeometryNodeTree")
    g.is_modifier = True
    g.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    g.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, L = g.nodes, g.links

    def math_(op, x, y):
        m = N.new("ShaderNodeMath")
        m.operation = op
        for i, v in enumerate((x, y)):
            if isinstance(v, (int, float)):
                m.inputs[i].default_value = v
            else:
                L.new(v, m.inputs[i])
        return m.outputs[0]
    src, dst = N.new("NodeGroupInput"), N.new("NodeGroupOutput")
    length = N.new("GeometryNodeSplineLength").outputs["Length"]
    fine = N.new("GeometryNodeInputNamedAttribute")
    fine.data_type = "FLOAT"
    fine.inputs["Name"].default_value = FINE
    cu = N.new("GeometryNodeGreasePencilToCurves")
    cu.inputs["Layers as Instances"].default_value = False
    L.new(src.outputs[0], cu.inputs[0])
    wire = N.new("GeometryNodeCurveToMesh")
    L.new(cu.outputs[0], wire.inputs["Curve"])
    # everything laid flat on the picture's plane, as the camera looks
    cam = N.new("GeometryNodeObjectInfo")
    L.new(N.new("GeometryNodeInputActiveCamera").outputs[0], cam.inputs["Object"])
    look = N.new("FunctionNodeRotateVector")
    look.inputs["Vector"].default_value = (0, 0, 1)
    L.new(cam.outputs["Rotation"], look.inputs["Rotation"])
    pos = N.new("GeometryNodeInputPosition").outputs[0]
    deep = N.new("ShaderNodeVectorMath")
    deep.operation = "PROJECT"
    L.new(pos, deep.inputs[0])
    L.new(look.outputs[0], deep.inputs[1])
    flat = N.new("ShaderNodeVectorMath")
    flat.operation = "SUBTRACT"
    L.new(pos, flat.inputs[0])
    L.new(deep.outputs[0], flat.inputs[1])
    lay = N.new("GeometryNodeSetPosition")
    L.new(wire.outputs[0], lay.inputs["Geometry"])
    L.new(flat.outputs[0], lay.inputs["Position"])
    runs = N.new("GeometryNodeMergeByDistance")
    runs.inputs["Distance"].default_value = join
    L.new(lay.outputs[0], runs.inputs["Geometry"])
    ends = N.new("GeometryNodeInputMeshEdgeVertices")
    edge = N.new("ShaderNodeVectorMath")
    edge.operation = "DISTANCE"
    L.new(ends.outputs["Position 1"], edge.inputs[0])
    L.new(ends.outputs["Position 2"], edge.inputs[1])
    total = N.new("GeometryNodeAccumulateField")
    total.data_type, total.domain = "FLOAT", "EDGE"
    L.new(edge.outputs["Value"], total.inputs["Value"])
    L.new(N.new("GeometryNodeInputMeshIsland").outputs["Island Index"], total.inputs["Group ID"])
    longer = N.new("GeometryNodeDeleteGeometry")
    longer.domain = "EDGE"
    L.new(runs.outputs[0], longer.inputs["Geometry"])
    L.new(math_("LESS_THAN", total.outputs["Total"], short), longer.inputs["Selection"])
    near = N.new("GeometryNodeProximity")
    near.target_element = "EDGES"
    L.new(longer.outputs[0], near.inputs[0])
    L.new(flat.outputs[0], next(i for i in near.inputs if "Position" in i.name))
    at = N.new("GeometryNodeFieldOnDomain")         # point by point, then the stroke's mean
    at.data_type, at.domain = "FLOAT", "POINT"
    L.new(near.outputs["Distance"], at.inputs[0])
    little = math_("LESS_THAN", length, short)
    alone = math_("GREATER_THAN", at.outputs[0], join * 0.7)
    hand = math_("GREATER_THAN", fine.outputs["Attribute"], 0.05)
    out = N.new("GeometryNodeDeleteGeometry")
    out.domain = "CURVE"
    L.new(src.outputs[0], out.inputs["Geometry"])
    L.new(math_("MULTIPLY", math_("MULTIPLY", little, hand), alone), out.inputs["Selection"])
    L.new(out.outputs[0], dst.inputs[0])
    return g


def fine_lines(scene=None, inner=None, outer=None):
    """Call after render_assets.setup_outline: the line thins from the wrist to the fingers. A finger is 9 px wide in a release render and the
    figure's outer line 9.5 px; at that weight spread fingers are four black bars."""
    if not any(FINE in o.vertex_groups for o in bpy.data.objects if o.type == "MESH"):
        return          # an animal, a prop, a figure without these hands
    for name, f in (("TPDB_LINEART", inner or LINE["inner"]), ("TPDB_LINEART_SIL", outer or LINE["outer"])):
        gp = bpy.data.objects.get(name)
        if gp is None or gp.modifiers.get("HandFine"):
            continue
        la = next(m for m in gp.modifiers if m.type == "LINEART")
        if FINE not in gp.vertex_groups:
            gp.vertex_groups.new(name=FINE)
        la.source_vertex_group = FINE
        la.vertex_group = FINE
        la.use_output_vertex_group_match_by_name = True
        t = gp.modifiers.new("HandFine", "GREASE_PENCIL_THICKNESS")
        t.vertex_group_name = FINE
        t.use_uniform_thickness = False
        t.thickness_factor = f
        n = gp.modifiers.new("HandSpecks", "NODES")
        n.node_group = _no_specks()


# ------------------------------------------------------------------ poses
# Degrees. A finger: (knuckle, middle joint, end joint, lean toward the thumb). thumb: (out: away from the index in the palm's plane,
# over: across in front of the palm, twist, middle joint, end joint).
def _pose(i, m, r, l, t):
    return dict(index=i, middle=m, ring=r, little=l, thumb=t)


POSES = dict(
    model=_pose((0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0, 0)),
    # open, the fingers apart (waving, catching, reaching for something); each a little more bent than the last, so that edge on they still part
    open=_pose((-1, 5, 3, 5), (4, 8, 5, 1), (10, 11, 7, -3), (17, 14, 8, -6), (4, 0, 0, 2, 4)),
    # open, the fingers together (clapping, a palm laid on something flat)
    flat=_pose((2, 3, 2, -6), (0, 3, 2, -2), (1, 3, 2, 3), (3, 4, 2, 8), (-12, 0, 0, 6, 6)),
    # hanging, or doing nothing
    rest=_pose((16, 20, 12, -6), (19, 24, 14, -2), (22, 27, 15, 3), (25, 28, 16, 8), (-16, 14, 10, 10, 12)),
    # hanging in a run, a kick: half closed
    loose=_pose((48, 62, 34, -6), (52, 66, 36, -2), (54, 68, 36, 3), (56, 66, 34, 8), (-8, 42, 30, 18, 26)),
    # laid over a knee, a hip, an arm
    drape=_pose((12, 14, 8, -5), (12, 16, 9, -2), (13, 17, 9, 2), (15, 17, 9, 6), (0, 6, 5, 6, 8)),
    # about to take something
    reach=_pose((14, 22, 12, 1), (16, 26, 14, 0), (18, 28, 15, 0), (22, 30, 16, 0), (6, 34, 24, 8, 14)),
    # a palm held up with something small on it
    offer=_pose((8, 16, 10, -4), (12, 20, 12, -2), (14, 22, 13, 2), (18, 24, 14, 5), (2, 22, 14, 6, 10)),
    # a hollow hand (at the mouth, calling)
    cup=_pose((26, 24, 14, -6), (26, 26, 15, -2), (28, 28, 15, 3), (30, 28, 15, 8), (-4, 34, 24, 10, 14)),
    # first finger and thumb on something small, the others following
    pinch=_pose((44, 42, 22, -4), (40, 40, 22, -2), (34, 36, 20, 2), (28, 32, 18, 5), (2, 58, 38, 14, 18)),
    # leaning on the ground
    plant=_pose((-26, 6, 4, 4), (-28, 6, 4, 1), (-28, 6, 4, -3), (-26, 6, 4, -7), (6, 0, 0, 2, 4)),
    # a loose fist under the chin
    chin=_pose((40, 74, 42, -6), (58, 78, 46, -2), (64, 80, 46, 3), (68, 78, 46, 8), (9.6, 64.7, 16.2, -1.0, 14.3)),
    # closed on nothing, and the first finger out of it (solved once by grasp.py: the thumb lies over the fingers; along their side)
    fist=_pose((82, 98, 62, -7), (86, 100, 64, -2), (88, 100, 64, 3), (90, 98, 62, 8), (14.7, 55.0, 36.7, 18.6, 64.8)),
    point=_pose((0, 3, 2, -4), (86, 100, 64, -2), (88, 100, 64, 3), (90, 98, 62, 8), (19, 35, -1, 55, 20)),
)


def cage_axes(cage):
    """For every digit bone: the axes of its turns in the hand's own frame: bend (toward the palm), lean (toward the thumb), along."""
    out = {}
    for n, (h, t, _) in cage.bones.items():
        y = (t - h).normalized()
        if n.startswith("thumb"):
            z = Vector((0, 0, 1))
            U = (Vector((0, 1, 0)) - y * y.y).normalized()
            out[n] = dict(along=y, U=U)
        else:
            z = Vector((0, 0, 1))
            out[n] = dict(along=y, bend=y.cross(z).normalized(), lean=Vector((0, 0, -1)))
    return out


def joint_turns(cage, pose):
    """The pose as one turn (a quaternion in the hand's own frame, about the bone's head, relative to its parent) for every digit bone."""
    ax = cage_axes(cage)
    out = {}
    for f in FINGERS:
        a, b, c, lean = pose[f]
        A = ax[f + "_1"]
        # the lean goes on before the bend, about the palm's normal: closing, the fingers draw in beside each other
        out[f + "_1"] = Quaternion(A["bend"], math.radians(a)) @ Quaternion(A["lean"], math.radians(lean))
        out[f + "_2"] = Quaternion(ax[f + "_2"]["bend"], math.radians(b))
        out[f + "_3"] = Quaternion(ax[f + "_3"]["bend"], math.radians(c))
    o, over, tw, b, c = pose["thumb"]
    T = ax["thumb_1"]["along"]
    z = Vector((0, 0, 1))
    y = Vector((0, 1, 0))
    # the thumb's own bend is toward the index and into the palm
    side = ax["thumb_1"]["U"]
    pad = (side * 0.80 + (z - T * T.z).normalized() * 0.45).normalized()
    T2 = ax["thumb_2"]["along"]
    pad = (pad - T2 * pad.dot(T2)).normalized()
    bend = T2.cross(pad).normalized()
    q1 = Quaternion(y, math.radians(-over)) @ Quaternion(z, math.radians(-o)) @ Quaternion(T, math.radians(tw))
    out["thumb_1"] = q1
    out["thumb_2"] = Quaternion(bend, math.radians(b))
    out["thumb_3"] = Quaternion(bend, math.radians(c))
    return out


def fk(cage, turns):
    """Every digit bone's posed matrix in the hand's own frame, as (rotation, head), rotation relative to the model."""
    out = {}
    for n, (h, t, par) in cage.bones.items():
        if par == "hand":
            R, p = Quaternion(), h.copy()
        else:
            Rp, pp = out[par]
            R, p = Rp, pp + Rp @ (h - cage.bones[par][0])
        out[n] = (R @ turns[n], p)
    return out


def apply_turns(arm, sd, M, turns):
    """Put the turns on the armature's finger bones (their parent's place does not matter: a pose bone's own rotation is relative to it)."""
    B = M.to_3x3()
    flip = B.determinant() < 0
    for n, q in turns.items():
        pb = arm.pose.bones[f"{n}_{sd}"]
        ax, an = q.to_axis_angle()
        # in the figure at rest: the axis carried by the frame; a mirrored frame turns the other way
        a = (B @ ax).normalized() * (-1 if flip else 1)
        rest = pb.bone.matrix_local.to_3x3()
        pb.rotation_quaternion = Quaternion(rest.inverted() @ a, an)
        pb.location = (0, 0, 0)
        pb.scale = (1, 1, 1)
