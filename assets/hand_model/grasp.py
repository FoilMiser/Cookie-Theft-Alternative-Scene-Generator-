"""Closing the hand on a thing. Works in the hand's own frame (hand_model.py) on simple solids for the digits and a distance function for
the thing, so it is quick, has no view in it, and gives the same hand for the same thing every time."""
import math

from mathutils import Quaternion, Vector

import hand_model as H

FINGERS = H.FINGERS


# ------------------------------------------------------------------ distances (negative inside)
def rod(p, axis, r):
    p, a = Vector(p), Vector(axis).normalized()

    def d(q):
        v = q - p
        return (v - a * v.dot(a)).length - r
    return d


def ball(c, r):
    c = Vector(c)
    return lambda q: (q - c).length - r


def plate(c, normal, half):
    """An endless flat thing of half thickness `half`."""
    c, n = Vector(c), Vector(normal).normalized()
    return lambda q: abs((q - c).dot(n)) - half


def solid(objs, M):
    """Closed mesh objects as they stand in the scene, seen from the hand's frame M (hand -> world)."""
    import bpy
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get()
    s = abs(M.to_3x3().determinant()) ** (1 / 3)
    inv = M.inverted()
    trees = []
    for o in objs:
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        W = inv @ o.matrix_world
        me.calc_loop_triangles()
        V = [W @ v.co for v in me.vertices]
        T = [tuple(t.vertices) for t in me.loop_triangles]
        if W.to_3x3().determinant() < 0:
            T = [(a, c, b) for a, b, c in T]
        if T:
            trees.append(BVHTree.FromPolygons(V, T))
        e.to_mesh_clear()

    def d(q):
        best = 9.0
        for t in trees:
            loc, nor, _, dist = t.find_nearest(q)
            if loc is None:
                continue
            best = min(best, -dist if (q - loc).dot(nor) < 0 else dist)
        return best
    return d


def either(*fs):
    return lambda q: min(f(q) for f in fs)


# ------------------------------------------------------------------ the hand as capsules
def radii(cage, n):
    f, i = n.rsplit("_", 1)
    i = int(i)
    if f == "thumb":
        r = cage.q["thumb"]["r"]
        return r[i - 1], r[i]
    r = cage.q["finger"][f]["r"]
    return ((r[0], r[1]), (r[1], (r[1] + r[2]) / 2), ((r[1] + r[2]) / 2, r[2]))[i - 1]


def seg_ends(cage, pose, n):
    h, t, _ = cage.bones[n]
    R, p = pose[n]
    r0, r1 = radii(cage, n)
    v = R @ (t - h)
    if n.endswith("_3"):
        v = v * ((v.length - r1) / v.length)      # the capsule's round end is the finger's tip
    return p, p + v, r0, r1


def palm_capsules(cage):
    out = []
    for f in FINGERS:
        x, y = cage.q["finger"][f]["mcp"]
        out.append((Vector((x * 0.80, 0.014, 0.0015)), Vector((x, y - 0.006, 0.0)), 0.0205, 0.0150))
    return out


def seg_seg(a0, a1, b0, b1):
    """Nearest points of two segments: distance and the two parameters."""
    u, v, w = a1 - a0, b1 - b0, a0 - b0
    a, b, c, d, e = u.dot(u), u.dot(v), v.dot(v), u.dot(w), v.dot(w)
    D = a * c - b * b
    s = 0.0 if D < 1e-12 else max(0.0, min(1.0, (b * e - c * d) / D))
    t = (b * s + e) / c if c > 1e-12 else 0.0
    if t < 0 or t > 1:
        t = max(0.0, min(1.0, t))
        s = max(0.0, min(1.0, (b * t - d) / a)) if a > 1e-12 else 0.0
    return (w + u * s - v * t).length, s, t


def cap_gap(A, B):
    d, s, t = seg_seg(A[0], A[1], B[0], B[1])
    return d - (A[2] + (A[3] - A[2]) * s) - (B[2] + (B[3] - B[2]) * t)


def sdf_gap(A, sdf, n=5):
    m = 9.0
    for i in range(n):
        s = i / (n - 1)
        m = min(m, sdf(A[0].lerp(A[1], s)) - (A[2] + (A[3] - A[2]) * s))
    return m


# ------------------------------------------------------------------ fingers
LIMIT = dict(index=(88, 100, 64), middle=(90, 102, 66), ring=(92, 102, 66), little=(94, 100, 64))
TOGETHER = dict(index=-6.5, middle=-2.0, ring=3.0, little=8.0)


def close_fingers(cage, sdf, start=(0, 6, 4), lean=TOGETHER, limit=LIMIT, tol=0.0008, step=2.0, digits=FINGERS, pose=None, palm=True):
    """Each finger bends at the knuckle until it meets the thing (or the palm, or its limit), then at the middle joint, then at the end one."""
    P = dict(pose or H.POSES["rest"])
    pc = palm_capsules(cage) if palm else []
    ax = H.cage_axes(cage)
    for f in digits:
        ang = list(start[f] if isinstance(start, dict) else start)
        lm = limit[f] if isinstance(limit, dict) else limit
        names = [f"{f}_{i}" for i in (1, 2, 3)]

        def gap(a):
            q1 = Quaternion(ax[names[0]]["bend"], math.radians(a[0])) @ Quaternion(ax[names[0]]["lean"], math.radians(lean[f]))
            q2 = Quaternion(ax[names[1]]["bend"], math.radians(a[1]))
            q3 = Quaternion(ax[names[2]]["bend"], math.radians(a[2]))
            po = H.fk(_Only(cage, names), dict(zip(names, (q1, q2, q3))))
            S = [seg_ends(cage, po, n) for n in names]
            g = min(sdf_gap(s, sdf) for s in S)
            for s in S[1:]:
                for c in pc:
                    g = min(g, cap_gap(s, c) + 0.001)
            return g
        # it starts clear of the thing: a tapered one (a cone, a cup) is wider at one finger than at the next
        while gap(ang) < -tol and ang[0] > -30:
            ang[0] -= step
        for rnd in range(3):
            moved = False
            for j in range(3):
                while ang[j] + step <= lm[j]:
                    t = list(ang)
                    t[j] += step
                    if gap(t) < -tol:
                        break
                    ang = t
                    moved = True
            if not moved:
                break
        P[f] = (ang[0], ang[1], ang[2], lean[f])
    return P


class _Only:
    """A cage with some of its bones, for a quick look at one digit."""

    def __init__(self, cage, names):
        self.bones = {n: cage.bones[n] for n in names}
        self.q = cage.q


# ------------------------------------------------------------------ thumb
T_LO = (-34, -15, -40, -4, -6)
T_HI = (22, 90, 65, 55, 74)
THUMB = ("thumb_1", "thumb_2", "thumb_3")


def _nm(f, x0, step, it=260):
    """Nelder and Mead's downhill simplex."""
    n = len(x0)
    S = [list(x0)] + [[x0[j] + (step[j] if j == i else 0) for j in range(n)] for i in range(n)]
    F = [f(x) for x in S]
    for _ in range(it):
        o = sorted(range(n + 1), key=F.__getitem__)
        S, F = [S[i] for i in o], [F[i] for i in o]
        if F[-1] - F[0] < 1e-9:
            break
        c = [sum(S[i][j] for i in range(n)) / n for j in range(n)]
        r = [2 * c[j] - S[-1][j] for j in range(n)]
        fr = f(r)
        if fr < F[0]:
            e = [3 * c[j] - 2 * S[-1][j] for j in range(n)]
            fe = f(e)
            S[-1], F[-1] = (e, fe) if fe < fr else (r, fr)
        elif fr < F[-2]:
            S[-1], F[-1] = r, fr
        else:
            k = [(c[j] + S[-1][j]) / 2 for j in range(n)]
            fk_ = f(k)
            if fk_ < F[-1]:
                S[-1], F[-1] = k, fk_
            else:
                for i in range(1, n + 1):
                    S[i] = [(S[0][j] + S[i][j]) / 2 for j in range(n)]
                    F[i] = f(S[i])
    i = min(range(n + 1), key=F.__getitem__)
    return S[i], F[i]


def solve_thumb(cage, pose, targets, sdf=None, near=(0, 30, 20, 15, 20), ease=0.02, touch=0.0, lo=T_LO, give=0.8):
    """The thumb to its targets [(bone 2 or 3, part of its length, point, weight)], clear of the fingers, the palm and the thing. `near` is
    the thumb it leans to; touch: how strongly its end piece is drawn onto the thing's surface; give: how far, in mm, it may press into the
    fingers (skin gives, and nobody sees what it covers)."""
    others = H.fk(cage, H.joint_turns(cage, pose))
    caps = [seg_ends(cage, others, f"{f}_{i}") for f in FINGERS for i in (1, 2, 3)]
    pc = palm_capsules(cage)
    only = _Only(cage, THUMB)

    def cost(x):
        c = 0.0
        y = []
        for v, l0, hi in zip(x, lo, T_HI):
            if v < l0:
                c += ((l0 - v) / 6) ** 2
            elif v > hi:
                c += ((v - hi) / 6) ** 2
            y.append(max(l0, min(hi, v)))
        tr = {k: v for k, v in H.joint_turns(cage, dict(pose, thumb=tuple(y))).items() if k in THUMB}
        po = H.fk(only, tr)
        S = [seg_ends(cage, po, n) for n in THUMB]
        for i, s, pt, w in targets:
            A = S[i - 1]
            d = A[0].lerp(A[1], s) - pt
            if isinstance(w, tuple):        # a weight for each direction
                c += sum(k * (v * 1000 / 4) ** 2 for k, v in zip(w, d))
            else:
                c += w * (d.length * 1000 / 4) ** 2
        for A in S[1:]:
            for B in caps:
                g = cap_gap(A, B) * 1000
                if g < -give:
                    c += (g + give) ** 2 * 1.5
            for B in pc:
                g = cap_gap(A, B) * 1000
                if g < -2:
                    c += (g + 2) ** 2 * 0.4
        if sdf:
            for j, A in enumerate(S):
                g = sdf_gap(A, sdf, 4) * 1000
                if g < -0.8:
                    c += (g + 0.8) ** 2 * 2.0
            if touch:
                g = sdf_gap(S[2], sdf, 4) * 1000
                c += touch * g * g
        for v, m in zip(y, near):
            c += ease * ((v - m) / 10) ** 2
        return c
    best = None
    for s0 in (near, (0, 45, 40, 20, 30), (-20, 60, 45, 25, 45), (-15, 25, 15, 10, 15)):
        x, fx = _nm(cost, s0, (10, 12, 12, 10, 14))
        x, fx = _nm(cost, x, (5, -6, 6, -5, 6), 160)
        if best is None or fx < best[1]:
            best = (x, fx)
    x = tuple(round(max(l0, min(hi, v)), 1) for v, l0, hi in zip(best[0], lo, T_HI))
    return dict(pose, thumb=x), best[1]


def over_fingers(cage, pose, first="index", second="middle", at=0.6, soft=0.002):
    """Targets for a thumb that closes over the folded fingers, as on a fist: its middle joint beside the first finger, not under it; its end
    joint at the corner of that finger's front; its tip across the front, toward the next finger."""
    po = H.fk(cage, H.joint_turns(cage, pose))
    rt = cage.q["thumb"]["r"]
    out = []
    for f, u, w, r, dx in ((first, 0.0, 0.6, rt[2], 0.009), (second, 1.0, 1.0, rt[3], 0.006)):
        A = seg_ends(cage, po, f + "_2")
        R, _ = po[f + "_2"]
        out.append((3, u, A[0].lerp(A[1], at) + R @ Vector((0, 0, -1)) * (A[2] + r - soft) + Vector((dx, 0, 0)), w))
    A = seg_ends(cage, po, first + "_3")
    out.append((2, 0.0, Vector((max(A[0].x, A[1].x) + A[2], 0.031, 0.027)), 0.5))
    return out


def beside(cage, pose, f="middle"):
    """Targets for a thumb laid along the fist's side, its tip forward (the pointing hand)."""
    po = H.fk(cage, H.joint_turns(cage, pose))
    rt = cage.q["thumb"]["r"]
    A = seg_ends(cage, po, f"{f}_1")
    B = seg_ends(cage, po, f"{f}_2")
    side = Vector((1, 0, 0))
    return [(3, 1.0, A[1] + side * (A[3] + rt[3]) * 0.95 + Vector((0, -0.008, -0.002)), 1.0),
            (3, 0.0, B[0].lerp(B[1], 0.9) + side * (A[3] + rt[2]) * 0.95 + Vector((0, 0.000, -0.010)), 0.4)]


# ------------------------------------------------------------------ whole hands
_CACHE = {}


def fist(cage):
    P = H.POSES["fist"]
    P, _ = solve_thumb(cage, P, over_fingers(cage, P), near=(10, 50, 20, 30, 55), give=9)
    return P


def chin(cage):
    P = H.POSES["chin"]
    A = seg_ends(cage, H.fk(cage, H.joint_turns(cage, P)), "index_3")
    P, _ = solve_thumb(cage, P, [(3, 1.0, A[1] + Vector((0.004, -0.008, 0.017)), 1.0)], near=(6, 46, 12, 18, 28), ease=0.1, give=4)
    return P


def point(cage):
    P = dict(H.POSES["fist"], index=(0, 3, 2, -4))
    P, _ = solve_thumb(cage, P, beside(cage, P), near=(-20, 30, 20, 15, 10))
    return P


def seat_of(r):
    """Where a round thing of radius r lies in the palm: (along the hand, out of the palm)."""
    y = 0.040 + 1.22 * min(r, 0.042)
    return y, 0.0165 + r * (1.0 if r < 0.03 else 0.97)


def round_hold(cage, r, sdf=None, thumb="auto", axis=(1, 0, 0), limit=LIMIT):
    """The hand closed round a rod, a cup or a ball of radius r lying in its seat. axis: which way a plain rod lies across the palm. sdf: the
    thing itself, when it is not a plain rod."""
    y, z = seat_of(r)
    c = Vector((0.0, y, z))
    plain = rod(c, axis, r)
    P = close_fingers(cage, sdf or plain, limit=limit)
    if thumb == "auto":
        thumb = "over" if r < 0.0115 else "round"
    if thumb == "over":
        P, e = solve_thumb(cage, P, over_fingers(cage, P), sdf or plain, near=(10, 50, 20, 25, 45), give=5)
    elif thumb == "along":
        t = c + Vector((0.052, 0.006, -0.35 * r))
        d = Vector((0, -0.45, 0.89))
        P, e = solve_thumb(cage, P, [(3, 1.0, Vector((0.070, y, z)) + d * (r + 0.011), 1.0)], sdf or plain, near=(8, 30, 20, 5, 5), touch=0.05)
    else:
        # round the other side, in the fingers' own plane and as far as it reaches: only where it lies across the hand is asked for
        P, e = solve_thumb(cage, P, [(3, 1.0, Vector((0.020, 0, 0)), (0.8, 0, 0)), (3, 0.0, Vector((0.026, 0, 0)), (0.5, 0, 0))], sdf or plain,
                           near=(18, 78, 0, 14, 26), ease=0.30, touch=0.25, lo=(-34, 38, -25, 5, 10))
    return P


def flat_hold(cage, half, sdf=None, reach=0.030, spread=TOGETHER, z=None, tip=None):
    """A book, a card, a box's rim: the fingers flat behind it, the thumb on its front. half: half its thickness; tip: where the thumb's end lies
    on it (across the hand, along it)."""
    z0 = 0.0125 + half if z is None else z
    f = sdf or plate((0, 0, z0), (0, 0, 1), half)
    P = close_fingers(cage, f, start=(0, 2, 2), limit=(30, 22, 16), lean=spread, palm=False)
    tx, ty = tip or (0.036, 0.055 + reach * 0.5)
    P, e = solve_thumb(cage, P, [(3, 1.0, Vector((tx, ty, z0 + half + 0.0112)), 1.0)], f, near=(6, 40, 30, 6, 10), touch=0.1)
    return P
