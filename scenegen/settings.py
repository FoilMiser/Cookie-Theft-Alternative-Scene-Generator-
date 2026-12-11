"""Four deliberately generic settings: a back garden, a park, a pedestrian street and a playground.

Each setting is a fixed layout of drawn features plus the slots the generator fills:
  walk       rectangles where a standing character's ground point may go
  blocked    rectangles (per feature) where ground points may not go
  anchors    named places templates attach to (seats, perches, the clothesline, tree canopies, water)
  entities   features that can be scored as content items, with accepted names and a key word
  fillers    optional unscored objects used to hold visual clutter inside the tier band
Features are optional where a template may need them (a swing, a clothesline, a pond) and
switched on only when a template asks for them or the clutter band needs them.

z order: everything standing on the ground is drawn in order of its ground y (painter's order),
so characters and features interleave correctly; flat things (sky, lawn, path, pond) come first.
"""
import math

from . import draw as D
from .draw import C, sz

SETTINGS = ("garden", "park", "street", "playground")


def E(text, accepted, key, kind="entity"):
    return {"text": text, "accepted": accepted, "key": key, "kind": kind}


# v0.31 bench (isolation_v031.md): how far left and down the reel stands (where it was, "partly overlapping the edge of the flower bed"; 24 left and none down, "the reel overlaps the step slightly")
REEL31 = (16, 16)
REEL30 = "B"   # the reel when nobody has the hose: O a stub, B the end hanging with its nozzle on (and none when somebody has it)
TAP62 = (250.0, 690.0)   # v0.62 (TAPALL): the middle of the tap's plate, as templates.BlockedHose.TAP61


class SettingInstance:
    def __init__(self, sid, sky):
        self.id = sid
        self.sky = sky
        self.elements = []
        self.anchors = {}
        self.walk = []
        self.blocked = []
        self.entities = {}
        self.filler_slots = []
        self.features = set()
        self.horizon = 600
        self.soft = []          # ground features nobody should stand in or just in front of (flower beds, blankets)

    def add(self, eid, label, svg, z, role="setting", bbox=None, entity=None, blocked=None):
        self.elements.append({"id": eid, "label": label, "svg": svg, "z": z, "role": role, "bbox": bbox, "kind": "svg"})
        if entity:
            self.entities[eid] = dict(entity, element=eid)
        if blocked:
            self.blocked.append(tuple(blocked))
        return eid

    def filler(self, sid, x, y, label, fn, blocked=None, needs=None):
        """Register an optional filler; fn(x, y) -> (svg, bbox); needs(scene) -> bool says whether it makes sense here."""
        self.filler_slots.append({"id": sid, "x": x, "y": y, "label": label, "fn": fn, "blocked": blocked, "needs": needs})

    # ground helpers -------------------------------------------------------
    def in_soft(self, x, y):
        return any(r[0] <= x <= r[2] and r[1] <= y <= r[3] for r in self.soft)

    def walkable(self, x, y, margin=0):
        if not any(r[0] + margin <= x <= r[2] - margin and r[1] <= y <= r[3] for r in self.walk):
            return False
        if self.in_soft(x, y):
            return False
        return not any(r[0] <= x <= r[2] and r[1] <= y <= r[3] for r in self.blocked)


DARK_SCALE = {"value": 1.0}
TIER61 = {"value": 0}      # v0.61: the tier of the picture being built, while planner.realize builds its setting (0 otherwise)


def sky_layer(S, sky, horizon, sun_at=(1450, 120), clouds=((640, 120, 0.7), (900, 160, 0.55)), dark=((600, 115, 1.05), (850, 90, 1.0), (1035, 150, 0.75))):
    k = DARK_SCALE["value"]
    if k != 1.0:
        mx = sum(x for x, _, _ in dark) / len(dark)
        dark = tuple((mx + (x - mx) * k, y * (0.6 + 0.4 * k), s * k) for x, y, s in dark)
    col = C["sky"] if sky == "clear" else C["sky_dull"]
    S.add("sky", "Sky", D.rect(-10, -10, D.W + 20, horizon + 30, col, 0, 0), -100, "background")
    if sky == "clear":
        S.add("sun", "Sun", D.sun(*sun_at), -99, "setting", (sun_at[0] - 95, sun_at[1] - 95, sun_at[0] + 95, sun_at[1] + 95),
              entity=E("It is a sunny day", ["sun", "sunny", "sunshine", "nice day", "sunny day"], "sun"))
        S.add("clouds_white", "Small white clouds", "".join(D.puff(x, y, s, C["white"]) for x, y, s in clouds), -98, "setting",
              (min(x for x, _, _ in clouds) - 90, 40, max(x for x, _, _ in clouds) + 90, 220),
              entity=E("There are a few white clouds", ["clouds", "white clouds", "a few clouds", "fluffy clouds"], "clouds"))
    else:
        S.add("clouds_dark", "Dark clouds rolling in", "".join(D.puff(x, y, s, C["cloud_dark"]) for x, y, s in dark), -98, "scored",
              (min(x for x, _, _ in dark) - 120, 20, max(x for x, _, _ in dark) + 120, 230),
              entity=E("Dark clouds are coming", ["dark clouds", "storm clouds", "clouds", "cloudy", "storm", "gray clouds"], "clouds"))
        S.anchors["dark_clouds_box"] = (min(x for x, _, _ in dark) - 90, 40, max(x for x, _, _ in dark) + 90, 200)


# ======================================================================= garden
LAUNDRY57_DEG = 21.0     # v0.57 (WINDLINE): how far the hem of the washing is carried in a hat's gust, as an angle from the pegs (28 before)


def laundry_svg(blow=0, lines=True, short=False, drip=False):
    """The jeans and the striped towel pegged on the garden line. blow (v0.14, -1 or 1): swung out with a gust, the hems
    lifted and carried downwind, with short wind lines past them (hanging straight down in a gust that blew a hat away,
    "the washing on the line is not moving at all"). v0.15: a fraction of that for a breeze (a kite flying beside
    washing that hung straight down: "the kite flies high (needs wind) but the washing hangs straight down"), and
    lines=False leaves out the wind lines."""
    if not blow:
        laundry = ""
        x0 = 652
        # v0.63 (the scene's switch TROUSERS63; vision/flaws_v062.md O5: "the trousers hang at a slant ... because the line rises towards the post",
        # 4 pictures): "B" the waistband level, at the line's height under the trousers' middle, and their two pegs on it, each still over the
        # line; the legs and the hems as they were. "O": v0.62's, the waistband along the sloping line. (In a gust, below, they blow as before.)
        trousers63 = _sw63("TROUSERS63") != "O"
        if trousers63:
            wy63 = line_y(x0 + 29)
            laundry += D.poly([(x0, wy63), (x0 + 58, wy63), (x0 + 60, line_y(x0) + 120), (x0 + 36, line_y(x0) + 120),
                               (x0 + 29, line_y(x0) + 40), (x0 + 22, line_y(x0) + 120), (x0 - 2, line_y(x0) + 120)], C["blue"])
        else:
            laundry += D.poly([(x0, line_y(x0)), (x0 + 58, line_y(x0 + 58)), (x0 + 60, line_y(x0) + 120), (x0 + 36, line_y(x0) + 120),
                               (x0 + 29, line_y(x0) + 40), (x0 + 22, line_y(x0) + 120), (x0 - 2, line_y(x0) + 120)], C["blue"])

        def peg_y63(px):
            return (line_y(x0 + 29) if trousers63 and px in (656, 704) else line_y(px)) - 9
        if short:
            # v0.21: the jeans alone, so the person pinning up a shirt has no towel behind her head ("a yellow shirt on the
            # line behind the woman's head can read as part of her clothing")
            for px in (656, 704):
                laundry += D.rect(px - 3, peg_y63(px), 7, 16, C["wood_light"], 1, D.OW * 0.6)
            if drip:
                # v0.38 (revision 36): wet like the shirt being pinned up beside them ("Only the white T-shirt drips. The jeans are dry, which is a
                # little odd", two design tests of four)
                hem = line_y(x0) + 120
                laundry += D.drop(x0 + 11, hem, forming=True) + D.drop(x0 + 48, hem + 14) + D.drop(x0 + 12, hem + 26)
            return laundry
        x0 = 724
        laundry += D.rect(x0, line_y(x0 + 25) - 2, 52, 92, C["yellow"], 3)
        for k_ in range(3):
            laundry += D.line(x0 + 4, line_y(x0 + 25) + 20 + k_ * 24, x0 + 48, line_y(x0 + 25) + 20 + k_ * 24, C["red"], 6)
        for px in (656, 704, 728, 772):
            laundry += D.rect(px - 3, peg_y63(px), 7, 16, C["wood_light"], 1, D.OW * 0.6)
        return laundry
    tan = math.tan(math.radians(28))
    # v0.57 (the scene's switch WINDLINE; vision/flaws_v056.md O5): the washing in a hat's gust hangs straight from its pegs and sweeps out
    # downwind toward the hem, a cloth and not a board. It was sheared as a whole, 28 degrees from the pegs down: "the clothes point
    # right/downward at a steep angle, which is a little odd for clothes pegged to a line" (v0.56's picture 95). The hem is carried
    # three quarters as far as it was (LAUNDRY57_DEG), so the old box still holds it. The kite's breeze (lines=False) is as it was
    curve57 = bool(lines) and abs(blow) == 1 and _sw57("WINDLINE") != "O"
    tan57 = math.tan(math.radians(LAUNDRY57_DEG))

    def sw(px, py, top):
        d = py - top
        if curve57:
            return (px + blow * d * tan57 * (max(d, 0.0) / 120.0) ** 0.5, top + d * 0.84)
        return (px + blow * d * tan, top + d * 0.84)

    def cloth57(pts, tops):
        """A polygon's corners carried by sw; under WINDLINE each edge in eight steps, since sw then bends a straight edge."""
        if not curve57:
            return [sw(px, py, t) for (px, py), t in zip(pts, tops)]
        out, n = [], len(pts)
        for i in range(n):
            (ax, ay), (bx, by), ta, tb = pts[i], pts[(i + 1) % n], tops[i], tops[(i + 1) % n]
            out += [sw(ax + (bx - ax) * k / 8, ay + (by - ay) * k / 8, ta + (tb - ta) * k / 8) for k in range(8)]
        return out
    laundry = ""
    x0 = 652
    jeans = [(x0, line_y(x0)), (x0 + 58, line_y(x0 + 58)), (x0 + 60, line_y(x0) + 120), (x0 + 36, line_y(x0) + 120),
             (x0 + 29, line_y(x0) + 40), (x0 + 22, line_y(x0) + 120), (x0 - 2, line_y(x0) + 120)]
    laundry += D.poly(cloth57(jeans, [line_y(px) if i < 2 else line_y(x0) for i, (px, py) in enumerate(jeans)]), C["blue"])
    x0 = 724
    top = line_y(x0 + 25) - 2
    towel = [(x0, top), (x0 + 52, top), (x0 + 52, top + 92), (x0, top + 92)]
    laundry += D.poly(cloth57(towel, [top] * 4), C["yellow"])
    for k_ in range(3):
        yy = line_y(x0 + 25) + 20 + k_ * 24
        a, b = sw(x0 + 4, yy, top), sw(x0 + 48, yy, top)
        laundry += D.line(a[0], a[1], b[0], b[1], C["red"], 6)
    for px in (656, 704, 728, 772):
        laundry += D.rect(px - 3, line_y(px) - 9, 7, 16, C["wood_light"], 1, D.OW * 0.6)
    if not lines:
        return laundry
    # two short wind lines blowing past the washing
    sg = 1 if blow > 0 else -1
    for gx, gy in (((700, 372), (770, 352)) if blow > 0 else ((770, 372), (700, 352))):
        L = 46
        laundry += f'<path d="M {D.P(gx, gy)} q {sg * L / 2:.1f} -8 {sg * L:.1f} 0 t {sg * L:.1f} -10" fill="none" stroke="{C["white"]}" stroke-width="4.5" stroke-linecap="round" stroke-opacity="0.95"/>'
    return laundry


def line_y(x):
    t = (x - 630) / 320
    return (1 - t) ** 2 * 396 + 2 * (1 - t) * t * 440 + t * t * 396


def _rev():
    from . import scene as _SCN
    return _SCN.PLACEMENT_REV


def _sw56(name):
    """v0.56's switch NAME for the record being built (scene.sw56)."""
    from . import scene as _SCN
    return _SCN.sw56(name)


def _sw57(name):
    """v0.57's switch NAME for the record being built (scene.sw57)."""
    from . import scene as _SCN
    return _SCN.sw57(name)


def _sw58(name):
    """v0.58's switch NAME for the record being built (scene.sw58)."""
    from . import scene as _SCN
    return _SCN.sw58(name)


def _sw59(name):
    """v0.59's switch NAME for the record being built (scene.sw59)."""
    from . import scene as _SCN
    return _SCN.sw59(name)


def _sw60(name):
    """v0.60's switch NAME for the record being built (scene.sw60)."""
    from . import scene as _SCN
    return _SCN.sw60(name)


def _sw61(name):
    """v0.61's switch NAME for the record being built (scene.sw61)."""
    from . import scene as _SCN
    return _SCN.sw61(name)


def _sw62(name):
    """v0.62's switch NAME for the record being built (scene.sw62)."""
    from . import scene as _SCN
    return _SCN.sw62(name)


def _sw63(name):
    """v0.63's switch NAME for the record being built (scene.sw63)."""
    from . import scene as _SCN
    return _SCN.sw63(name)


def _sw64(name):
    """v0.64's switch NAME for the record being built (scene.sw64)."""
    from . import scene as _SCN
    return _SCN.sw64(name)


def _sw65(name):
    """v0.65's switch NAME for the record being built (scene.sw65)."""
    from . import scene as _SCN
    return _SCN.sw65(name)


def _sw66(name):
    """v0.66's switch NAME for the record being built (scene.sw66)."""
    from . import scene as _SCN
    return _SCN.sw66(name)


def _sw67(name):
    """v0.67's switch NAME for the record being built (scene.sw67)."""
    from . import scene as _SCN
    return _SCN.sw67(name)


def _sw68(name):
    """v0.68's switch NAME for the record being built (scene.sw68)."""
    from . import scene as _SCN
    return _SCN.sw68(name)


def _sw69(name):
    """v0.69's switch NAME for the record being built (scene.sw69)."""
    from . import scene as _SCN
    return _SCN.sw69(name)


def _sw70(name):
    """v0.70's switch NAME for the record being built (scene.sw70)."""
    from . import scene as _SCN
    return _SCN.sw70(name)


# v0.45 (revision 43; bench round 1): SLIDE45 "B": the slide's ladder is the frame's own end, in the frame's red, its near rail running on up into the
# hand rail over the deck (draw.slide ladder3); "O" as revision 42, a slate ladder leaning across the red upright ("drawn in front of/beside the red
# frame", "slightly separate from/behind the red frame", "slanted and separate from the frame": three of six readers)
SLIDE45 = "B"  # v0.45 bench (vision/isolation_v045.md): B
# v0.50 (revision 47; my look at the design tests): SEESAW50 "B": an empty seesaw has the grab bars that a ridden one has under templates.SEAT50
# (draw.seesaw `arch`); "O" the T handles of revision 46, which a picture with both would show side by side with the grab bars of another
SEESAW50 = __import__("os").environ.get("TPDB_SEESAW50", "B")
# FOOT45 "B" (design test 3): the bird table's post stands in a tuft of grass blades; "O" as revision 42, a flat dark oval at its foot ("The green
# patch at the base of the birdhouse pole is unexplained (could be a small bush or a drawing artefact)")
FOOT45 = "B"  # v0.45 design tests (vision/design_tests_v045.md): B



def swing_frame(dx, w_=0, side=False):
    """v0.61 (the scene's switch SWING "C"; vision/flaws_v060.md O2): side=True, the same frame seen from its end: a near A and a far A with
    the beam running back between them, for a child who swings along the picture.
    The garden's swing frame, its box and the ground its feet keep clear. v0.35 (revision 33): w_ px wider on the side away from the
    path, for a seat swung out that way; the Swing template redraws the frame so when it swings a child ("The swing ropes hang straight
    down (at rest) even though motion lines suggest movement"). Widened on both sides, a leg stood on the path again ("seems to stand on
    or right at the edge of the paved path"), which v0.15 had moved it off."""
    if side:
        # the beam's middle over the standing seat's place, (1234 + dx, 472)
        c_ = 1234 + dx
        # (the far A to the left, where the garden's lines recede to; with it to the right the near A's leg crossed the child)
        far = [(c_ - 22 - 78, 826), (c_ - 22, 461), (c_ - 22 + 78, 826)]
        near = [(c_ + 22 - 86, 866), (c_ + 22, 483), (c_ + 22 + 86, 866)]
        sw = D.stroke(D.poly_d(far), C["slate"], 11) + D.stroke(D.poly_d([near[1], far[1]]), C["slate"], 12) + D.stroke(D.poly_d(near), C["slate"], 12)
        return sw, (far[0][0] - 8, 452, near[2][0] + 8, 874), (far[0][0] - 30, 760, near[2][0] + 22, 930)
    sw = D.stroke(D.poly_d([(1098 + dx - w_, 845), (1140 + dx - w_, 468)]), C["slate"], 12) + D.stroke(D.poly_d([(1176 + dx - w_, 845), (1140 + dx - w_, 468)]), C["slate"], 12)
    sw += D.stroke(D.poly_d([(1292 + dx, 845), (1330 + dx, 468)]), C["slate"], 12) + D.stroke(D.poly_d([(1368 + dx, 845), (1330 + dx, 468)]), C["slate"], 12)
    sw += D.stroke(D.poly_d([(1130 + dx - w_, 470), (1340 + dx, 470)]), C["slate"], 13)
    return sw, (1090 + dx - w_, 460, 1378 + dx, 850), (1070 + dx - w_, 760, 1400 + dx, 930)


# v0.67 (the scene's switch SWINGSIDE; vision/flaws_v066.md R4): the garden's swing frame seen from its END, for a child who swings along
# the picture (templates.Swing.side67): ONE plain A, its two legs spread on the ground on one line, and the beam's end a round cap where
# they meet. (v0.61's side view, swing_frame side=True, drew a near A and a far A with a short beam running back between them: "The swing
# frame is drawn at an angle and looks narrow", "a very short top bar", 6 of its 8 readers.) END67_W is half the A's width on the ground.
# (Not taken: SWINGSIDE's default is "O"; 23 of 24 readings called this frame odd or incomplete, templates.Swing.SIDE67.)
END67_W = float(__import__("os").environ.get("TPDB_END67_W", "92"))


def swing_end67(ax, w=None):
    """The frame as SVG, its box and the ground its feet keep clear; `ax` is where the beam is, across."""
    w = END67_W if w is None else w
    top, foot = 470, 845
    sw = D.stroke(D.poly_d([(ax - w, foot), (ax, top), (ax + w, foot)]), C["slate"], 12)
    sw += D.circ(ax, top, 10, C["slate"])
    return sw, (ax - w - 10, 456, ax + w + 10, 853), (ax - w - 30, 760, ax + w + 22, 930)


# v0.68 (the scene's switch SWINGOUT; vision/flaws_v067.md R10): the garden's swing frame turned three-quarters, for a child swung out along
# the view (templates.Swing.out68). The same frame as swing_frame's (a top bar on two A-ends, slate), turned TURN68["turn"] degrees about its
# middle, so that the bar's length still shows and the A-ends are seen at an angle: the bar runs from the far A-end (higher, behind the
# child) down to the near one, each A's legs part along the way the seat swings. A point (u across, v toward the viewer, h up, in picture
# px at the frame's depth) is drawn at (gx + u, gy + dv v - h): dv is how much of a depth shows on the ground (the cast's camera looks
# 10 degrees down, sin 10 = 0.17). (v0.61's side view, a near and a far A with a short beam: "drawn at an angle and looks narrow", 6 of 8;
# v0.67's end view, one A: "no crossbar" 21 of 24.)
TURN68 = dict(turn=40, bar=270, spread=50, dv=0.2)     # (its box as wide as the standing frame's, within a pixel on either side)
TURN68.update(__import__("json").loads(__import__("os").environ.get("TPDB_SWINGOUT68_F", "{}")))


def swing_turned68(gx, foot, top, side=-1, P=None):
    """The turned frame: its far part (the far A and the bar) and its near A as SVG, its box, the ground its feet keep clear, the projection
    (u, v, h) -> picture, the bar's direction b and the swing's forward direction f (both (u, v)), the ground line under the bar's middle and the
    bar's height over it. `side`: the way, across, that the seat swings forward (-1 left); the near A-end is then on the other side. The
    nearest foot stands on `foot` (the standing frame's feet line, so that the frame keeps to the ground the garden gave it), the bar's middle
    is at `top`."""
    P = dict(TURN68, **(P or {}))
    t = math.radians(P["turn"])
    dv = P["dv"]
    f = (side * math.sin(t), math.cos(t))
    b = (math.cos(t), -side * math.sin(t))
    if b[1] < 0:
        b = (-b[0], -b[1])                 # b points to the near end
    gy = foot - dv * (P["bar"] / 2 * b[1] + P["spread"] * abs(f[1]))
    H = gy - top

    def proj(u, v, h):
        return (gx + u, gy + dv * v - h)
    ends = []
    for e in (-1, 1):                      # the far end, then the near end
        cu, cv = e * P["bar"] / 2 * b[0], e * P["bar"] / 2 * b[1]
        apex = proj(cu, cv, H)
        feet = [proj(cu + g * P["spread"] * f[0], cv + g * P["spread"] * f[1], 0) for g in (1, -1)]
        ends.append((apex, feet))
    (fa, ff), (na, nf) = ends
    over = 10.0 / math.hypot(na[0] - fa[0], na[1] - fa[1])
    bar = [(fa[0] - over * (na[0] - fa[0]), fa[1] - over * (na[1] - fa[1])), (na[0] + over * (na[0] - fa[0]), na[1] + over * (na[1] - fa[1]))]
    far = D.stroke(D.poly_d([ff[0], fa, ff[1]]), C["slate"], 11.5) + D.stroke(D.poly_d(bar), C["slate"], 13)
    near = D.stroke(D.poly_d([nf[0], na, nf[1]]), C["slate"], 12.5)
    xs = [q[0] for q in ff + nf + bar]
    ys = [q[1] for q in ff + nf + bar]
    box = (min(xs) - 9, min(ys) - 9, max(xs) + 9, max(ys) + 9)
    return far, near, box, (min(xs) - 30, 760, max(xs) + 22, 930), proj, b, f, gy, H


def path_edges(left, right, y0=640, y1=1010, step=10):
    """Sample two cubic Bezier edges of a winding path into (y, left x, right x) rows."""
    def pts(c):
        out = []
        for i in range(121):
            t = i / 120
            out.append(tuple((1 - t) ** 3 * c[0][k] + 3 * (1 - t) ** 2 * t * c[1][k] + 3 * (1 - t) * t * t * c[2][k] + t ** 3 * c[3][k] for k in (0, 1)))
        return out

    def x_at(curve, y):
        best = min(curve, key=lambda q: abs(q[1] - y))
        return best[0]
    L, R = pts(left), pts(right)
    return [(y, x_at(L, y), x_at(R, y)) for y in range(y0, y1 + 1, step)]


def on_path(anchor, x, y, margin=0.0):
    """True if (x, y) lies on a path whose anchor carries sampled edges (v0.8)."""
    rows = anchor.get("edges") if anchor else None
    if not rows:
        return True
    row = min(rows, key=lambda r: abs(r[0] - y))
    if abs(row[0] - y) > 15:
        return False
    return row[1] + margin <= x <= row[2] - margin


DB61_Y = float(__import__("os").environ.get("TPDB_DB61_Y", "790"))      # v0.61 (DOORBENCH "B"): the depth of the bench on the lawn (928 by the house)
DB61_X = float(__import__("os").environ.get("TPDB_DB61_X", "1010"))     # and its middle, across, where there is no clothesline and no swing


def fence_flat62():
    """v0.62 (the scene's switch FENCETOP; vision/flaws_v061.md O3): the garden's fence with level boards and a flat rail along their tops, for a
    picture in which an animal stands on it. Everything else is the fence of build_garden, board for board."""
    fence = ""
    for x in list(range(310, D.W + 10, 46)):
        if not (1440 <= x < 1560):
            fence += D.rect(x, 444, 44, 171, C["wood_light"], 0, D.OW * 0.8)
    fence += D.rect(300, 480, 1140, 16, C["wood"], 2, D.OW * 0.8) + D.rect(300, 565, 1140, 16, C["wood"], 2, D.OW * 0.8)
    fence += D.rect(1560, 480, 60, 16, C["wood"], 2, D.OW * 0.8) + D.rect(1560, 565, 60, 16, C["wood"], 2, D.OW * 0.8)
    for bx in (1560, 1600):
        fence += D.rect(bx, 444, 44, 171, C["wood_light"], 0, D.OW * 0.8)
    # (the rail in the boards' own colour: in the darker brown of the lower rails the painted boards under it no longer stood off in grey,
    # compose.grey_check, and v0.61's picture 04 was refused)
    fence += D.rect(300, 438, 1140, 13, C["wood_light"], 2, D.OW * 0.8) + D.rect(1560, 438, 60, 13, C["wood_light"], 2, D.OW * 0.8)
    fence += D.rect(1442, 432, 116, 183, C["wood"], 4) + D.line(1442, 432, 1558, 615, D.OUT, 4) + D.circ(1540, 525, 7, C["charcoal"])
    return fence


BUSHWALL63_DX = float(__import__("os").environ.get("TPDB_BUSHWALL63_DX", "32"))      # v0.63 (BUSHWALL): how much further right the garden's left bush stands
DOOR63 = (112, 300)        # v0.63 (DOOR63): the house door's width and height (v0.62: 90 by 215, shorter than the people)


def can_rose63(ax, ay, bx, by):
    """v0.63 (the scene's switch CANROSE): the rose on the idle watering can's spout, which runs from (ax, ay) to its end (bx, by): a short cone
    that widens from the spout to a flat round face across it."""
    L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L
    nx, ny = -uy, ux
    c0x, c0y = bx - ux * 2, by - uy * 2
    c1x, c1y = bx + ux * 5, by + uy * 5
    cone = [(c0x + nx * 5, c0y + ny * 5), (c1x + nx * 9, c1y + ny * 9), (c1x - nx * 9, c1y - ny * 9), (c0x - nx * 5, c0y - ny * 5)]
    return D.poly(cone, C["gray"], D.OW * 0.8) + D.ell(c1x, c1y, 2.6, 9, C["gray"], D.OW * 0.8, rot=math.degrees(math.atan2(uy, ux)))


LINE64_FOOT = float(__import__("os").environ.get("TPDB_LINE64_FOOT", "662"))      # v0.64 (LINECLEAR "B"): where the washing line's posts meet the grass (v0.63: 705)
POTS64_Y = 648.0           # v0.64 (POTS "B"): the depth of the front flower pot, at the fence's foot (v0.63: 700, on the open lawn)


def build_garden(features, sky):
    S = SettingInstance("garden", sky)
    S.horizon = 600
    S.features = set(features)
    sky_layer(S, sky, 600)
    S.add("ground", "Lawn", D.rect(-10, 600, D.W + 20, 410, C["grass"], 0, 0), -90, "background")
    S.add("tree_line", "Trees beyond the fence", D.tree_line(452, step=64), -96, "background", (-10, 380, 1610, 455))
    # tree behind the fence
    tsvg, tinfo = D.tree(420, 450, 0.92, trunk_h=150)
    S.add("tree", "Tree behind the fence", tsvg, 440, "setting", tinfo["bbox"], entity=E("There is a tree", ["tree", "trees"], "tree"))
    S.anchors["tree"] = tinfo
    if "feeder" in features and _rev() >= 13:
        # v0.15: the bird table stands on the lawn, its post down to the grass in front of the fence (its post ran down
        # behind the fence: "the birdhouse pole disappears behind the fence; unclear which garden it is in"); by the
        # fence on the right (beside the gate when the swing set stands there; never over the flower bed, where it stood in
        # the way of the water and the people at the bed)
        fx = 1405 if "swing" in features else 1245
        f = D.stroke(D.poly_d([(fx, 652), (fx, 352)]), C["wood"], 9) + D.rect(fx - 27, 330, 54, 26, C["wood_light"], 3)
        f += D.poly([(fx - 35, 332), (fx, 305), (fx + 35, 332)], C["roof"]) + D.line(fx - 23, 360, fx + 23, 360, D.OUT, 4)
        # a round entrance hole and a little perch peg under it (a plain box on a post could be "a garden lamp or lantern")
        f += D.circ(fx, 342, 6.5, C["charcoal"]) + D.line(fx - 7, 352, fx + 7, 352, C["wood"], 3)
        if _rev() >= 43 and FOOT45 == "B":
            # revision 43 (settings.FOOT45): grass blades round the post's foot
            # (no outlines: outlined, blades this thin were all outline, a ring of black spikes)
            f += D.ell(fx, 656.5, 19, 6.5, C["grass_dark"], 0)
            for dx, h, lean in ((-15, 12, -7), (-10, 20, -5), (-5, 15, -1), (5, 17, 2), (10, 22, 5), (15, 12, 8), (0, 12, 0)):
                f += (f'<path d="M {D.P(fx + dx - 4, 655)} Q {D.P(fx + dx + lean * 0.4 - 1.5, 655 - h * 0.6)} {D.P(fx + dx + lean, 655 - h)} '
                      f'Q {D.P(fx + dx + lean * 0.5 + 2.5, 655 - h * 0.5)} {D.P(fx + dx + 4, 655)} Z" fill="{C["grass_dark"]}"/>')
        else:
            f += D.ell(fx, 652, 16, 5, C["grass_dark"], 0)
        S.add("feeder", "Bird table on a post", f, 652, "setting", (fx - 40, 300, fx + 40, 656),
              entity=E("There is a bird feeder", ["bird feeder", "feeder", "birdhouse", "bird house", "bird table"], "feeder"),
              blocked=(fx - 22, 636, fx + 22, 668))
        S.anchors["feeder_perch"] = (fx + 5, 331, 652)       # x, y, depth y for scale
    elif "feeder" in features:
        f = D.stroke(D.poly_d([(1245, 440), (1245, 352)]), C["wood"], 8) + D.rect(1218, 330, 54, 26, C["wood_light"], 3)
        f += D.poly([(1210, 332), (1245, 305), (1280, 332)], C["roof"]) + D.line(1222, 360, 1268, 360, D.OUT, 4)
        S.add("feeder", "Bird feeder on a pole", f, 441, "setting", (1205, 300, 1285, 440),
              entity=E("There is a bird feeder", ["bird feeder", "feeder", "birdhouse", "bird house"], "feeder"))
        S.anchors["feeder_perch"] = (1250, 331, 440)       # x, y, depth y for scale
    fence = ""
    x = 310
    while x < D.W + 10:
        if not (1440 <= x < 1560):
            fence += D.poly([(x, 440), (x + 22, 428), (x + 44, 440), (x + 44, 615), (x, 615)], C["wood_light"], D.OW * 0.8)
        x += 46
    fence += D.rect(300, 480, 1140, 16, C["wood"], 2, D.OW * 0.8) + D.rect(300, 565, 1140, 16, C["wood"], 2, D.OW * 0.8)
    fence += D.rect(1560, 480, 60, 16, C["wood"], 2, D.OW * 0.8) + D.rect(1560, 565, 60, 16, C["wood"], 2, D.OW * 0.8)
    for bx in (1560, 1600):
        fence += D.poly([(bx, 440), (bx + 22, 428), (bx + 44, 440), (bx + 44, 615), (bx, 615)], C["wood_light"], D.OW * 0.8)
    fence += D.rect(1442, 432, 116, 183, C["wood"], 4) + D.line(1442, 432, 1558, 615, D.OUT, 4) + D.circ(1540, 525, 7, C["charcoal"])
    S.add("fence", "Wooden fence with a gate", fence, 615, "setting", (300, 428, 1610, 615), entity=E("There is a fence", ["fence", "wooden fence", "gate"], "fence"))
    S.anchors["fence_top"] = {"y": 437, "x0": 340, "x1": 1420, "depth": 612}
    # v0.58 (templates.PlayCatch._rail_clear58, the scene's switch CATCHRAIL): the fence's two rails as they are drawn above, top and bottom of
    # each and the stretches they run over (not the gate). Read by that rule only; it draws nothing
    S.anchors["fence_rails"] = {"bands": ((480, 496), (565, 581)), "spans": ((300, 1440), (1560, 1620))}
    # v0.59 (templates.PlayCatch._foot_clear59, the scene's switch CATCHFOOT): the fence's foot line, where its boards and its gate meet the
    # grass, and the stretch it runs over. Read by that rule only; it draws nothing
    S.anchors["fence_foot"] = {"y": 615, "spans": ((300, 1620),)}
    S.anchors["balloon_max_y"] = 265      # a loose balloon's string ends well above the fence top, not on it
    S.anchors["no_float"] = [(1442, 432, 1558, 615)]      # the gate: nothing hangs in the air in front of it
    S.anchors["gate_knob"] = (1540, 525)                  # revision 34: no head beside it (it read as "a hair bun", twice)
    house =D.rect(-10, 230, 320, 545, C["wall"], 0) + D.poly([(-20, 238), (340, 238), (250, 120), (-20, 120)], C["roof"])
    # v0.61 (the scene's switch GLASS; vision/flaws_v060.md O6): "B", under the storm clouds the window is the grey of that sky. "O": always blue
    pane_ = C["sky_dull"] if sky != "clear" and _sw61("GLASS") != "O" else C["sky"]
    house += D.rect(40, 320, 100, 110, pane_, 4) + D.line(90, 320, 90, 430) + D.line(40, 375, 140, 375)
    # v0.61 (the scene's switch TAP; vision/flaws_v060.md R3): in a garden with the hose reel the door stands 55 units further from the wall's
    # corner, so that the tap above the reel has a plain stretch of wall to itself. "O": the door where it was
    dd_ = -55 if "hose_reel" in features and _sw61("TAP") != "O" else 0
    # v0.63 (the scene's switch DOOR63; vision/flaws_v062.md O10: "the house door is very small and low compared with the size of the house wall",
    # 2 pictures): "B" the door DOOR63 wide and tall, its handle's side and its foot where they were, the handle at half its height and the step as
    # much wider than the door as before. "O": v0.62's 90 by 215
    if _sw63("DOOR63") != "O":
        w63_, h63_ = DOOR63
        house += (D.rect(265 + dd_ - w63_, 775 - h63_, w63_, h63_, C["blue"], 4) + D.circ(250 + dd_, 775 - h63_ / 2, 6, C["yellow"]) +
                  D.rect(250 + dd_ - w63_, 765, w63_ + 30, 16, C["gray"], 2))
    else:
        house += D.rect(175 + dd_, 560, 90, 215, C["blue"], 4) + D.circ(250 + dd_, 670, 6, C["yellow"]) + D.rect(160 + dd_, 765, 120, 16, C["gray"], 2)
    S.add("house", "Back of the house", house, 781, "setting", (-10, 120, 340, 781),
          entity=E("It is the back yard of a house", ["house", "home", "backyard", "back yard", "yard", "garden"], "house"),
          blocked=(-10, 600, 335, 800))
    path = D.flat(D.poly_d([(1448, 615), (1556, 615), (1560, 1010), (1250, 1010)], True), C["path"])
    path += f'<path d="M 1448 615 L 1250 1010 M 1556 615 L 1560 1010" fill="none" stroke="{D.OUT}" stroke-width="{D.OW * 0.8}"/>'
    STONES = [(1500, 660, 26), (1470, 740, 32), (1440, 830, 38), (1405, 935, 44)]
    if _rev() >= 8:
        # v0.10: a paved path, its slabs' joints across it (a giant fork sweeping among stepping stones
        # read as digging, and a stone showed behind a lying dog's back)
        STONES = []
        for jy in (668, 728, 798, 880, 972):
            xl = 1448 + (1250 - 1448) * (jy - 615) / 395 + 3
            xr = 1556 + 4 * (jy - 615) / 395 - 3
            path += D.line(xl, jy, xr, jy, C["path_edge"], 2.5 + (jy - 615) / 160)
    for (sx, sy, rx) in STONES:
        path += D.ell(sx, sy, rx, rx * 0.35, C["path_edge"], D.OW * 0.6)
    S.add("path", "Stone path to the gate" if _rev() < 8 else "Paved path to the gate", path, -80, "setting", (1250, 615, 1560, 1000))
    S.anchors["path"] = {"x0": 1300, "x1": 1540, "y0": 660, "y1": 990,
                         # v0.10: the stepping stones (revision 8 keeps animals and the swept dust off them)
                         "stones": [(sx - rx, sy - rx * 0.35, sx + rx, sy + rx * 0.35) for sx, sy, rx in STONES],
                         # v0.8: the path's real edges (y, left x, right x), so "on the path" means on it
                         "edges": [(y, 1448 + (1250 - 1448) * (y - 615) / 395, 1556 + 4 * (y - 615) / 395) for y in range(620, 1011, 10)]}
    S.walk = [(330, 650, 1560, 992)]
    # v0.64 (the scene's switch LINECLEAR; vision/flaws_v063.md R2: "unclear whether she stands in front of or behind the hanging clothes", 2
    # pictures; a raker who "could look partly behind" a post; a thrown ball over a post's foot). Whoever hangs the washing is drawn over the
    # line and the clothes, and her hands reach the line only where her shoes stand 11 to 21 units higher in the picture than the posts' feet,
    # which is behind the posts. "B": the posts meet the grass at LINE64_FOOT, higher than her feet, and the line, the posts and the clothes
    # lie at that depth (anchor z64: templates.HangLaundry); the line, the clothes and every figure stay where they were. With it the anchor
    # line_posts64, for the rule that keeps other figures and a thrown ball off the posts (templates._posts_clear64). "C": the rule alone, the
    # posts as v0.63 drew them. "O": v0.63's posts and no rule. (What the placement rules keep clear of is left as it was, so that nobody
    # moves for the shorter posts alone: the ground at the posts' old feet, the element's box, and its mask, which is v0.63's drawing.)
    # ("R": as "B", and the raker's wish is a rule, templates.Rake.)
    lc64_ = _sw64("LINECLEAR") if "clothesline" in features else "O"
    if lc64_ in ("B", "R"):
        cl = D.rect(624, 390, 13, LINE64_FOOT - 390, C["wood"], 3) + D.rect(944, 390, 13, LINE64_FOOT - 390, C["wood"], 3)
        cl += D.rect(608, 384, 45, 11, C["wood"], 3) + D.rect(928, 384, 45, 11, C["wood"], 3)
        cl += f'<path d="M 630 396 Q 790 440 950 396" fill="none" stroke="{D.OUT}" stroke-width="3.5"/>'
        S.add("clothesline", "Clothesline", cl, LINE64_FOOT, "setting", (608, 384, 973, 705), blocked=(600, 680, 660, 730))
        S.elements[-1]["mask_svg"] = (D.rect(624, 390, 13, 315, C["wood"], 3) + D.rect(944, 390, 13, 315, C["wood"], 3) +
                                      D.rect(608, 384, 45, 11, C["wood"], 3) + D.rect(928, 384, 45, 11, C["wood"], 3) +
                                      f'<path d="M 630 396 Q 790 440 950 396" fill="none" stroke="{D.OUT}" stroke-width="3.5"/>')
        S.blocked.append((920, 680, 980, 730))
        S.anchors["clothesline"] = {"x0": 650, "x1": 930, "fn": line_y, "depth": 705, "z64": LINE64_FOOT}
    elif "clothesline" in features:
        cl = D.rect(624, 390, 13, 315, C["wood"], 3) + D.rect(944, 390, 13, 315, C["wood"], 3)
        cl += D.rect(608, 384, 45, 11, C["wood"], 3) + D.rect(928, 384, 45, 11, C["wood"], 3)
        cl += f'<path d="M 630 396 Q 790 440 950 396" fill="none" stroke="{D.OUT}" stroke-width="3.5"/>'
        S.add("clothesline", "Clothesline", cl, 705, "setting", (608, 384, 973, 705), blocked=(600, 680, 660, 730))
        S.blocked.append((920, 680, 980, 730))
        S.anchors["clothesline"] = {"x0": 650, "x1": 930, "fn": line_y, "depth": 705}
    if lc64_ != "O":
        S.anchors["line_posts64"] = {"x": ((624, 637), (944, 957)), "y0": 384, "y1": LINE64_FOOT if lc64_ in ("B", "R") else 705}
    if "laundry" in features and "clothesline" in features:
        short = _rev() >= 19 and "laundry_short" in features
        drip = short and _rev() >= 36
        laundry = laundry_svg(short=short, drip=drip)
        if drip and _sw61("PEG") != "O":
            # v0.61 (PEG; vision/flaws_v060.md O18): the jeans' first drop a plain one ("an odd shape, like a small spout or tag")
            hem_ = line_y(652) + 120
            laundry = laundry.replace(D.drop(663, hem_, forming=True), D.drop(663, hem_ + 10))
        S.add("laundry", "Clothes hanging on the line", laundry, LINE64_FOOT + 1 if lc64_ in ("B", "R") else 706, "setting", ((650, 396, 715, 548) if drip else (650, 396, 715, 520)) if short else (650, 396, 780, 560),
              entity=E("Clothes are hanging on the line", ["clothes", "laundry", "washing", "clothesline", "clothes line", "towel", "pants"], "laundry"))
    if "swing" in features:
        # v0.15: the frame stands 55 px further from the path (its right legs stood on the paving: "the swing set's legs
        # stand on the paved path rather than the grass")
        dx = -55 if _rev() >= 13 else 0
        sw, sbb, sbl = swing_frame(dx)
        S.add("swing", "Swing set", sw, 846, "setting", sbb,
              entity=E("There is a swing set", ["swing", "swings", "swing set"], "swing"), blocked=sbl)
        S.anchors["swing"] = {"seat": (1234 + dx, 772), "rope_top": ((1205 + dx, 476), (1262 + dx, 476)), "depth": 846, "seat_w": 84}
        empty = D.line(1205 + dx, 476, 1205 + dx, 772, D.OUT, 4) + D.line(1262 + dx, 476, 1262 + dx, 772, D.OUT, 4) + D.rect(1192 + dx, 768, 84, 13, C["red"], 3)
        S.add("swing_seat", "Empty swing seat", empty, 845, "setting", (1190 + dx, 470, 1278 + dx, 782))
    if "flowers" in features:
        fb, bb = D.flowerbed(445, 800, 1.0)
        S.add("flowers", "Flower bed", fb, 836, "setting", bb, entity=E("There is a flower bed", ["flowers", "flower bed", "flowerbed", "garden"], "flowers"),
              blocked=(300, 755, 590, 850))
        S.anchors["flowers"] = {"center": (445, 780), "bbox": bb, "stand_left": (610, 820), "stand_right": (290, 830), "depth": 836}
        S.soft.append((bb[0] - 30, bb[3] - 20, bb[2] + 30, bb[3] + 90))
    if "hose_reel" in features:
        rd_, ry_ = (-REEL31[0], REEL31[1]) if _rev() >= 29 else (0, 0)
        reel = D.rect(282 + rd_, 800 + ry_, 40, 70, C["charcoal"], 4) + D.circ(302 + rd_, 820 + ry_, 30, C["hose"])
        reel += "".join(f'<circle cx="{302 + rd_}" cy="{820 + ry_}" r="{r}" fill="none" stroke="{D.OUT}" stroke-width="2"/>' for r in (24, 18))
        reel += D.circ(302 + rd_, 820 + ry_, 9, C["gray"])
        if _rev() < 28 or REEL30 == "O":
            reel += D.hose_path([(326, 834), (350, 866), (330, 868)], 0.9)
        # v0.62 (the scene's switch TAPALL; vision/flaws_v061.md R1): "B" the wall tap of v0.61's stopped hose (draw.wall_tap61) beside every reel,
        # its hose hanging to the reel; the reel stays where it is. "C" that, and no reel and no tap in a garden where nobody uses the hose: the
        # two hose templates draw them (templates._reel62). "O": the tap only where BlockedHose draws it
        tap62 = _sw62("TAPALL") if _sw61("TAP") != "O" else "O"
        n62_ = len(S.elements)
        if tap62 != "O":
            tsvg_, tbb_ = D.wall_tap61(*TAP62, 302 + rd_, 848 + ry_ - 40)
            S.add("tap", "Tap on the wall, its hose feeding the reel", tsvg_, 781.5, "background", tbb_)
        S.add("hose_reel", "Hose reel", reel, 870 + ry_, "setting", (274 + rd_, 792 + ry_, 330 + rd_, 870 + ry_), blocked=(260 + rd_, 790 + ry_, 340 + rd_, 890 + ry_))
        if tap62 == "C":
            S.reel62 = S.elements[n62_:]
            del S.elements[n62_:]
        if _rev() >= 28 and REEL30 != "O":
            # revision 28: the end of the hose hangs off the reel with its nozzle on, and goes when someone has the hose ("only a short stub of hose joined to nothing"; "a short second stub of hose curls by the reel")
            # (as short as the old stub, "more like a stub or a hook than a usable length of hose": so a loose coil of it on the grass)
            tail = D.hose_path([(326 + rd_, 834 + ry_), (352 + rd_, 858 + ry_), (360 + rd_, 882 + ry_), (366 + rd_, 904 + ry_), (392 + rd_, 900 + ry_)], 0.9)
            tail += D.poly([(391 + rd_, 894 + ry_), (392 + rd_, 906 + ry_), (420 + rd_, 903 + ry_), (420 + rd_, 899 + ry_)], C["yellow"], D.OW * 0.6)
            S.add("hose_tail", "End of the hose", tail, 871 + ry_, "setting", (326 + rd_, 830 + ry_, 422 + rd_, 912 + ry_), blocked=(340 + rd_, 860 + ry_, 424 + rd_, 914 + ry_))
            if tap62 == "C":
                S.elements.pop()            # (no reel, no loose end; the ground stays kept clear, so that nobody moves)
        S.anchors["hose_reel"] = (302 + rd_, 848 + ry_)
    if "bench" in features:
        # slim back slats on posts above a deeper seat (seat and back drawn alike read as a picnic table)
        b = D.rect(52, 806, 9, 56, C["wood"], 2) + D.rect(219, 806, 9, 56, C["wood"], 2)
        b += D.rect(44, 808, 192, 9, C["wood_light"], 3) + D.rect(44, 828, 192, 9, C["wood_light"], 3)
        b += D.poly([(46, 852), (234, 852), (240, 860), (40, 860)], C["wood"], D.OW * 0.8)
        b += D.rect(40, 858, 200, 15, C["wood_light"], 3)
        b += D.rect(55, 873, 14, 55, C["wood"], 2) + D.rect(212, 873, 14, 55, C["wood"], 2)
        # v0.61 (the scene's switch DOORBENCH; vision/flaws_v060.md O15): "O" the bench in front of the house, over the width of its door. "B" the
        # bench on the lawn, off the house: in the middle of the lawn where there is no clothesline, on the swing's side where there is one and
        # no swing, and where it was when both are there. DB61_Y is its depth and DB61_X its middle. (Nearer the flower bed, at 760, the thief's
        # rule keeps people a step away from the bench, and the planter at the bed was placed on no seed of twelve for 5; at 1010 on 4)
        # In a tier-4 garden the bench stays at the house: on the lawn it takes the room that the people need (v0.58's set, under which v0.60's
        # tier-4 garden was built, placed on 6 seeds of 8 with the bench at the house and on none of 8 with it on the lawn)
        db61 = _sw61("DOORBENCH") if TIER61["value"] < 4 else "O"
        cx61 = None
        if db61 == "B":
            cx61 = (DB61_X if "swing" not in features else 900) if "clothesline" not in features else 1140 if "swing" not in features else None
        if cx61 is not None:
            k_ = sz(DB61_Y) / sz(928)
            bx0_, by0_ = cx61 - 100 * k_, DB61_Y - 122 * k_
            bb_ = (bx0_, by0_, cx61 + 100 * k_, DB61_Y)
            svg_ = f'<g transform="translate({cx61:.1f} {DB61_Y:.1f}) scale({k_:.4f}) translate(-140 -928)">{b}</g>'
            S.add("bench", "Garden bench", svg_, DB61_Y, "setting", bb_, entity=E("There is a bench", ["bench", "seat"], "bench"),
                  blocked=(bb_[0] - 20, DB61_Y - 30, bb_[2] + 20, DB61_Y + 64))
            S.anchors["bench"] = {"seat_y": DB61_Y - 67 * k_, "x0": cx61 - 70 * k_, "x1": cx61 + 70 * k_, "depth": DB61_Y, "front_y": DB61_Y + 40, "away61": True}
        else:
            S.add("bench", "Garden bench", b, 928, "setting", (40, 806, 240, 928), entity=E("There is a bench", ["bench", "seat"], "bench"),
                  blocked=(20, 820, 260, 992))
            S.anchors["bench"] = {"seat_y": 861, "x0": 70, "x1": 210, "depth": 928, "front_y": 960}
    # filler slots
    # v0.15: the bushes stand on the lawn in front of the fence (drawn just behind its foot, only their lower half showed
    # below the boards: "looks cut off ... its top half hidden by the fence though it is on the lawn side")
    by_ = 648 if _rev() >= 13 else None
    # (v0.63, the scene's switch BUSHWALL; vision/flaws_v062.md O10: "the bush ... looks cut off by the house wall", 2 pictures. "B": the left bush
    # BUSHWALL63_DX units further from the house, clear of its wall. "O": where it was, its end behind the wall)
    bx63_ = 360 + (BUSHWALL63_DX if _sw63("BUSHWALL") != "O" else 0)
    S.filler("bush_left", bx63_, by_ or 615, "Bush", lambda x, y: (D.bush(x, y, 0.9), (x - 70, y - 60, x + 70, y + 30)))
    S.filler("bush_mid", 1010, by_ or 612, "Bush", lambda x, y: (D.bush(x, y, 0.85), (x - 66, y - 56, x + 66, y + 28)))
    # by the fence, off the path (pots standing on the stepping stones read as odd)
    # v0.64 (the scene's switch POTS; vision/flaws_v063.md, smaller oddities: "two potted plants stand on their own in the middle of the lawn",
    # picture 50): "B" the two pots at the fence's foot, the front one at POTS64_Y, the other 20 units behind it as before, and the ground they
    # keep clear moved with them. "O": v0.63's, 52 units further out on the lawn
    # v0.65 (the scene's switch POTLINE; vision/flaws_v064.md R1: "the right one seems slightly raised, as if on the fence rail or just further
    # back", pictures 65 and 67; the pot 20 units behind stood with its rim's top at 580, right under the lower rail's foot at 581): "B" both
    # pots stand on one line, POTS64_Y, 33 units in front of the fence's foot, 8 units of grass between their rims; the slot, its box and the
    # ground it keeps clear are v0.64's, so the same pictures have pots and nothing else moves. "O": v0.64's, one pot 20 units behind
    if _sw65("POTLINE") != "O" and _sw64("POTS") != "O":
        S.filler("pots", 1130, POTS64_Y, "Flower pots", lambda x, y: (D.pot(x - 2, y, C["grass_dark"]) + D.pot(x + 62, y, "#4fae4a"), (x - 30, y - 90, x + 90, y)),
                 (1090, POTS64_Y - 50, 1230, POTS64_Y + 20))
    elif _sw64("POTS") != "O":
        S.filler("pots", 1130, POTS64_Y, "Flower pots", lambda x, y: (D.pot(x, y, C["grass_dark"]) + D.pot(x + 60, y - 20, "#4fae4a"), (x - 30, y - 90, x + 90, y)),
                 (1090, POTS64_Y - 50, 1230, POTS64_Y + 20))
    else:
        S.filler("pots", 1130, 700, "Flower pots", lambda x, y: (D.pot(x, y, C["grass_dark"]) + D.pot(x + 60, y - 20, "#4fae4a"), (x - 30, y - 90, x + 90, y)), (1090, 650, 1230, 720))
    # (revision 50, templates BARROWCOL: the plain barrow's tub in the square-wheeled barrow's colour, so that a garden's barrow is one barrow)
    S.filler("wheelbarrow", 920, 975, "Wheelbarrow", lambda x, y: D.wheelbarrow(x, y, 1.0, both=_rev() >= 7, bracket=_rev() >= 10, low=_rev() >= 15, stand=_rev() >= 18,
                                                                                **({"tray": C["red"]} if _sw56("BARROWCOL") != "O" else {})), (890, 940, 1080, 990))
    # (v0.61, the scene's switch SHADE of sw61; vision/flaws_v060.md O19: the can had no shadow beside a barrow that has one, pictures 72 and 78. "B": one under it)
    # (v0.63, the scene's switch CANROSE; vision/flaws_v062.md O4: "the spout is a plain thick tube with no sprinkler head", 3 pictures. "B": a rose
    # at the spout's end, in the grey of the rose on the cans that people hold, castlib.actions.up_water_can, can_rose63. "O": the plain tube)
    S.filler("watering_can", 1210, 960, "Watering can", lambda x, y: ((D.shadow(x - 4, y, 66) if _sw61("SHADE") != "O" else "") +
                                                                       D.poly([(x - 25, y - 55), (x + 25, y - 55), (x + 20, y), (x - 20, y)], C["teal"]) +
                                                                       D.stroke(D.poly_d([(x - 22, y - 35), (x - 60, y - 60)]), C["teal"], 8) +
                                                                       (can_rose63(x - 22, y - 35, x - 60, y - 60) if _sw63("CANROSE") != "O" else "") +
                                                                       D.stroke(f"M {x - 15} {y - 55} Q {x} {y - 82} {x + 18} {y - 55}", C["teal"], 6),
                                                                       (x - 73, y - 84, x + 28, y) if _sw63("CANROSE") != "O" else (x - 66, y - 84, x + 28, y)), (1150, 930, 1250, 975),
             # revision 6: not a second can beside someone watering with one (two cans read as odd)
             # (revision 18: nor beside the frying pan; revision 19: nor beside a hose, "both a hose and an unused watering can")
             needs=lambda sc: _rev() < 6 or not any(t.id in (("water_flowers", "water_upward", "pan_watering", "hose_water", "blocked_hose", "sprinkler_package") if _rev() >= 19
                                                           else ("water_flowers", "water_upward", "pan_watering") if _rev() >= 18
                                                           else ("water_flowers", "water_upward")) for t in sc.templates))
    # v0.7: kibble in the bowl, so it reads as a pet's bowl and not a red disc or a frisbee
    S.filler("dog_bowl", 1100, 968, "Dog bowl", lambda x, y: (D.ell(x, y, 30, 11, C["red"]) + D.ell(x, y - 6, 24, 6, "#8a2a2a", D.OW * 0.6)
                                                         + "".join(D.circ(x + dx, y - 7 + dy, 3.4, C["wood"], D.OW * 0.35) for dx, dy in ((-12, 0), (-5, -2), (3, 1), (10, -1), (-8, 2), (6, -3), (14, 1))),
                                                         (x - 32, y - 14, x + 32, y + 12)), (1070, 950, 1130, 985),
             # revision 19: and only beside one ("a full food bowl with no pet near it", "far from the dog")
             needs=lambda sc: any(f.startswith(("animal.dog", "animal.cat")) for f in sc.fams) and
                              (_rev() < 19 or any(a.family.startswith(("animal.dog", "animal.cat")) and not a.m["variant"].get("airborne")
                                                  and abs(a.X - 1100) < 260 and abs(a.Y - 968) < 170 for a in sc.assets.values())))
    if "clothesline" in features:
        S.filler("basket", 890, 708, "Laundry basket", lambda x, y: D.laundry_basket(x, y), (840, 690, 945, 720))
    return S


# ======================================================================= park
def build_park(features, sky):
    S = SettingInstance("park", sky)
    S.horizon = 520
    S.features = set(features)
    sky_layer(S, sky, 520, sun_at=(1430, 110), clouds=((520, 120, 0.65), (860, 90, 0.5)), dark=((520, 110, 1.05), (800, 80, 1.0), (1040, 140, 0.75)))
    S.add("hills", "Hills in the distance", D.hills(440), -97, "setting", (-10, 360, 1610, 560),
          entity=E("There are hills in the distance", ["hills", "hill", "mountains", "countryside"], "hills"))
    S.add("tree_line", "Trees in the distance", D.tree_line(540), -96, "background", (-10, 440, 1610, 545))
    S.add("ground", "Grass", D.rect(-10, 520, D.W + 20, 490, C["grass"], 0, 0), -90, "background")
    path = D.flat("M 1040 1010 C 1100 860 1300 760 1200 640 C 1150 580 1180 545 1220 522 L 1262 522 C 1240 548 1220 585 1262 640 C 1380 770 1220 880 1240 1010 Z", C["path"])
    path += f'<path d="M 1040 1010 C 1100 860 1300 760 1200 640 C 1150 580 1180 545 1220 522 M 1262 522 C 1240 548 1220 585 1262 640 C 1380 770 1220 880 1240 1010" fill="none" stroke="{D.OUT}" stroke-width="{D.OW * 0.8}"/>'
    S.add("path", "Path", path, -80, "setting", (1040, 520, 1330, 1000), entity=E("There is a path", ["path", "walkway", "trail", "footpath", "sidewalk"], "path"))
    S.anchors["path"] = {"x0": 1100, "x1": 1260, "y0": 640, "y1": 990, "edges": path_edges(
        ((1040, 1010), (1100, 860), (1300, 760), (1200, 640)), ((1240, 1010), (1220, 880), (1380, 770), (1262, 640)))}
    S.add("pond", "Pond", D.pond(470, 650, 330, 78, bank=_sw56("BANK") != "O"), -70, "setting", (130, 560, 810, 730),
          entity=E("There is a pond", ["pond", "lake", "water"], "pond"))
    S.blocked.append((100, 560, 840, 800))     # keep feet well clear of the water's edge
    S.anchors["pond"] = {"center": (470, 650), "rx": 330, "ry": 78,
                         "swim": [(300, 640), (420, 672), (560, 628), (660, 662), (380, 612), (250, 676), (520, 700)],
                         "shore": [(860, 700), (850, 745), (95, 740), (700, 835), (560, 840), (360, 840)]}
    # just in front of the water: anyone standing here has their legs over the pond and looks as if wading
    S.soft.append((140, 728, 800, 852))
    tsvg, tinfo = D.tree_with_branch(1400, 760, sz(760), side=-1, smooth=_rev() >= 6)
    S.add("tree", "Big tree", tsvg, 760, "setting", tinfo["bbox"], entity=E("There is a big tree", ["tree", "trees", "big tree"], "tree"),
          blocked=(1350, 730, 1450, 800))
    S.blocked.append((1250, 560, 1570, 760))      # behind the big tree, where the canopy would hide a person
    S.anchors["tree"] = tinfo
    t2, i2 = D.tree(110, 575, sz(575) * 0.85, trunk_h=130)
    S.add("tree_small", "Small tree", t2, 575, "setting", i2["bbox"], blocked=(70, 555, 150, 600))
    S.anchors["tree_small"] = i2
    if "no_lamp" not in features:       # (revision 50, LADDER: the planner leaves the lamp post out of the ladder's park)
        ls, li = D.lamp(930, 640, sz(640), 520)
        S.add("lamp", "Lamp post", ls, 640, "setting", li["bbox"], entity=E("There is a lamp post", ["lamp post", "lamp", "street light", "light post", "lamppost"], "lamp"),
              blocked=(905, 620, 955, 660))
        S.anchors["lamp_top"] = (li["top"][0], li["top"][1] + 2, 640)
    S.walk = [(30, 560, 1570, 992)]
    if "bench" in features:
        s = sz(830)
        bs, bi = D.bench(1080, 830, s, 210)
        S.add("bench", "Park bench", bs, 830, "setting", bi["bbox"], entity=E("There is a park bench", ["bench", "park bench", "seat"], "bench"),
              blocked=(bi["bbox"][0] - 20, 800, bi["bbox"][2] + 20, 900))
        S.anchors["bench"] = {"seat_y": bi["seat_y"], "x0": bi["x0"], "x1": bi["x1"], "depth": 830, "front_y": 880, "back_y": bi["bbox"][1] + 8}
    if "flowers" in features:
        fb, bb = D.flowerbed(300, 900, sz(900), n=7, rx=115)
        S.add("flowers", "Flower bed", fb, 936, "setting", bb, entity=E("There are flowers", ["flowers", "flower bed", "flowerbed"], "flowers"),
              blocked=(160, 840, 440, 950))
        S.anchors["flowers"] = {"center": (300, 870), "bbox": bb, "stand_left": (500, 930), "stand_right": (110, 930), "depth": 936}
        S.soft.append((bb[0] - 30, bb[1] + 40, bb[2] + 30, 1000))
    if "blanket" in features:
        # (revision 50, PICNIC: the blanket half as large again, so that the sitter and the basket are on it; a sitter is about 200
        #  units wide and the blanket was 240: "half off the blanket", a reviewer of two pictures of two and a reader)
        bl, bb = D.blanket(660, 880, sz(880) * (1.5 if _sw56("PICNIC") != "O" else 1.0))
        S.add("blanket", "Picnic blanket", bl, -60, "setting", bb, entity=E("There is a picnic blanket", ["blanket", "picnic", "picnic blanket"], "picnic"))
        S.anchors["blanket"] = {"spots": [(600, 885), (720, 870)], "bbox": bb}
        if _sw56("PICNIC") != "O":
            # (and nobody of the pond stands on the larger blanket or right behind it: the shore's places there are left out)
            S.anchors["pond"]["shore"] = [q for q in S.anchors["pond"]["shore"]
                                          if not (bb[0] - 40 <= q[0] <= bb[2] + 40 and bb[1] - 20 <= q[1] <= bb[3] + 40)]
        S.soft.append((bb[0] - 10, bb[1] - 10, bb[2] + 10, bb[3] + 40))
    if _sw62("BUSHPOND") != "O":
        # v0.62 (BUSHPOND; vision/flaws_v061.md O7: the left bush overlaps the pond, pictures 69 to 71). "B": smaller and to the left, on the same
        # ground, its right end 17 short of the pond's bank; the box stays v0.61's, so every filler is tested as before. "O": v0.61's
        S.filler("bush_l", 60, 640, "Bush", lambda x, y: (D.bush(x - 17, y + 6, 0.62), (x - 62, y - 52, x + 62, y + 26)))
    else:
        S.filler("bush_l", 60, 640, "Bush", lambda x, y: (D.bush(x, y, 0.8), (x - 62, y - 52, x + 62, y + 26)))
    S.filler("bush_r", 1540, 650, "Bush", lambda x, y: (D.bush(x, y, 0.8), (x - 62, y - 52, x + 62, y + 26)))
    S.filler("bush_b", 860, 560, "Bush", lambda x, y: (D.bush(x, y, 0.6), (x - 46, y - 40, x + 46, y + 20)))
    S.filler("bin", 978, 652, "Bin", lambda x, y: (D.bin_(x, y, sz(y)), (x - 32 * sz(y), y - 82 * sz(y), x + 32 * sz(y), y)), (950, 630, 1010, 670))
    S.filler("rock", 840, 960, "Rock", lambda x, y: D.rock(x, y), (790, 935, 890, 985))
    S.filler("bush_f", 1590, 960, "Bush", lambda x, y: (D.bush(x, y, 0.9), (x - 70, y - 60, x + 70, y + 30)), (1520, 920, 1600, 995))
    S.filler("bin_p2", 30, 980, "Bin", lambda x, y: (D.bin_(x, y, sz(y)), (x - 32 * sz(y), y - 82 * sz(y), x + 32 * sz(y), y)), (0, 945, 65, 995))
    return S


# v0.66 (LAMPSKY; vision/flaws_v065.md R6, picture 82: a worker who points at the storm clouds "or at the lamppost top"; the lamp post's head
# lies on his pointing line, under the clouds' foot). "B": when the storm pointer of a park picture is placed and his line is known
# (templates.RainComing.place, _rain_lamp66), a lamp post whose head is within LAMP66_DEG degrees of the line is moved to the first of
# LAMP66_SPOTS whose head is that far off it and where nothing stands (beyond the pond's left end, its head against the open sky left of
# the clouds), or left out where none is. The pointer and everything placed before him keep their places; the lamp post's old place stays
# closed to the figures placed after. "O": the lamp post stays (build_park's, above).
# Tried and taken out: (1306, 652), the other side of the path. The post stands behind the big tree there, hidden from 345 to 575 by the
# canopy with its head above it, and is no longer a thing to find (7 of 12 seeds took that place when it was first in the list).
LAMP66_SPOTS = ((240, 552),)
LAMP66_DEG = 30.0


def park_lamp66(S, spot):
    """LAMPSKY: the park's lamp post moved to spot (x, its foot's y), or taken out of the picture and of the things to find (spot None)."""
    S.elements = [e for e in S.elements if e["id"] != "lamp"]
    S.anchors.pop("lamp_top", None)
    if spot is None:
        S.entities.pop("lamp", None)
        return
    x, y = spot
    ls, li = D.lamp(x, y, sz(y), 520)
    S.add("lamp", "Lamp post", ls, y, "setting", li["bbox"], blocked=(x - 25, y - 20, x + 25, y + 20))
    S.anchors["lamp_top"] = (li["top"][0], li["top"][1] + 2, y)


# ======================================================================= street
GLASS61 = "#c9d2d8"      # v0.61 (GLASS): the shops' panes under the storm clouds (the sky there is C["sky_dull"], #b9c4cc)


def build_street(features, sky):
    S = SettingInstance("street", sky)
    S.horizon = 600
    S.anchors["balloon_max_y"] = 255      # a loose balloon's string ends above the shop awnings
    S.features = set(features)
    # (revision 50, SUN: the street's sun 32 units lower, whole inside the picture; its rays were cut by the top edge in all seven
    #  street pictures of v0.55 that have a sun)
    sky_layer(S, sky, 600, sun_at=(1470, 112) if _sw56("SUN") != "O" else (1470, 80), clouds=((620, 70, 0.55), (980, 50, 0.45)), dark=((520, 70, 0.95), (820, 50, 0.9), (1100, 80, 0.7)))
    # v0.61 (the scene's switch GLASS; vision/flaws_v060.md O6): "B", under the storm clouds the shops' panes are grey, a little lighter than
    # that sky, as they are a little lighter than the blue one. "O": always light blue
    pane_ = GLASS61 if sky != "clear" and _sw61("GLASS") != "O" else None
    bld = D.facade(-10, 380, 170, 600, C["wall"], C["roof"], awning=C["red"], door_at=0.70, glass=pane_)
    bld += D.facade(380, 760, 240, 600, C["wall2"], C["teal"], awning=None, door_at=0.35, windows=2, glass=pane_)
    bld += D.facade(760, 1180, 130, 600, C["wall3"], C["slate"], awning=C["green"], door_at=0.62, windows=2, glass=pane_)
    bld += D.facade(1180, 1610, 205, 600, C["wall4"], C["purple"], awning=C["orange"], door_at=0.25, windows=2, glass=pane_)
    # v0.10: the shop awnings (revision 8 keeps an upward stream and flying birds clear of them)
    S.anchors["awnings"] = [(-18, 450, 394, 484), (752, 450, 1194, 484), (1172, 450, 1624, 484)]
    S.add("buildings", "Row of shops", bld, -95, "setting", (-10, 116, 1610, 600),
          entity=E("It is a street with shops", ["shops", "stores", "buildings", "street", "town", "city", "shop"], "shops"))
    pav = D.rect(-10, 600, D.W + 20, 410, C["paving"], 0, 0)
    for yy in (640, 690, 750, 820, 900, 990):
        pav += D.line(-10, yy, D.W + 10, yy, C["paving_line"], 2.5)
    for xx in range(-1200, 2900, 160):
        # lines converging on the vanishing point (800, -402)
        t0 = (600 + 402) / 1402.0
        x_top = 800 + (xx - 800) * t0
        pav += D.line(x_top, 600, xx, 1000, C["paving_line"], 2.5)
    pav += D.rect(-10, 596, D.W + 20, 10, C["gray"], 0, D.OW * 0.6)
    S.add("ground", "Paved street", pav, -90, "background", (-10, 596, 1610, 1000),
          entity=E("They are on a sidewalk", ["sidewalk", "pavement", "street", "plaza", "road"], "sidewalk"))
    ts, ti = D.tree_with_branch(300, 800, sz(800), side=1, smooth=_rev() >= 6)
    ts = ts + D.tree_planter(300, 806, sz(800))
    S.add("tree", "Street tree", ts, 800, "setting", ti["bbox"], entity=E("There is a tree", ["tree", "trees"], "tree"), blocked=(230, 770, 370, 830))
    S.blocked.append((170, 630, 430, 800))        # behind the tree
    S.anchors["tree"] = ti
    ls, li = D.lamp(1120, 700, sz(700), 540)
    S.add("lamp", "Street lamp", ls, 700, "setting", li["bbox"], entity=E("There is a street lamp", ["lamp post", "lamp", "street light", "light post", "lamppost"], "lamp"),
          blocked=(1090, 680, 1150, 720))
    S.anchors["lamp_top"] = (li["top"][0], li["top"][1] + 2, 700)
    S.walk = [(30, 630, 1570, 992)]
    if "stall" in features:
        st, si = D.fruit_stall(1400, 720, sz(720))
        S.add("stall", "Fruit stand", st, 720, "setting", si["bbox"], entity=E("There is a fruit stand", ["fruit stand", "fruit", "market", "stall", "fruit stall", "market stall"], "fruit"),
              blocked=(si["bbox"][0], 640, si["bbox"][2], 745))
        S.anchors["stall"] = si
    if "bench" in features:
        s = sz(770)
        bs, bi = D.bench(760, 770, s, 210)
        S.add("bench", "Bench", bs, 770, "setting", bi["bbox"], entity=E("There is a bench", ["bench", "seat"], "bench"),
              blocked=(bi["bbox"][0] - 20, 740, bi["bbox"][2] + 20, 830))
        S.anchors["bench"] = {"seat_y": bi["seat_y"], "x0": bi["x0"], "x1": bi["x1"], "depth": 770, "front_y": 820, "back_y": bi["bbox"][1] + 8}
    if "bicycle" in features:
        bk, bb = D.bicycle(540, 690, sz(690), rack=True, wide=_rev() >= 10)
        S.add("bicycle", "Parked bicycle", bk, 690, "setting", bb, entity=E("There is a bicycle", ["bike", "bicycle", "cycle"], "bike"), blocked=(bb[0] - 10, 630, bb[2] + 10, 712))
    if "flowers" in features:
        S.add("flowers", "Flower planter", D.planter(1000, 660, sz(660)), 660, "setting", (1000 - 64 * sz(660), 600, 1000 + 64 * sz(660), 660),
              entity=E("There are flowers", ["flowers", "flower box", "planter", "plants"], "flowers"), blocked=(920, 640, 1080, 680))
        S.anchors["flowers"] = {"center": (1000, 630), "bbox": (930, 600, 1070, 660), "stand_left": (1150, 690), "stand_right": (860, 690), "depth": 660,
                                "soil_y": 660 - 46 * sz(660) + 5}      # the top of the box, where the stream lands
        S.soft.append((910, 660, 1090, 720))
    S.filler("planter_a", 640, 640, "Planter", lambda x, y: (D.planter(x, y, sz(y)), (x - 64 * sz(y), y - 80 * sz(y), x + 64 * sz(y), y)), (570, 625, 710, 660))
    S.filler("bin_s", 1240, 930, "Bin", lambda x, y: (D.bin_(x, y, sz(y), C["slate"]), (x - 32 * sz(y), y - 82 * sz(y), x + 32 * sz(y), y)), (1205, 900, 1275, 950))
    S.filler("cafe", 160, 930, "Café table and chairs", lambda x, y: D.cafe_table(x, y, sz(y)), (60, 890, 260, 955))
    S.filler("pot_s", 1540, 950, "Flower pot", lambda x, y: (D.pot(x, y, C["grass_dark"], sz(y)), (x - 30, y - 90, x + 30, y)), (1505, 910, 1570, 970))
    if _rev() >= 35:
        # revision 35: 50 px nearer the viewer, so the stall's leg ends on the paving behind the crate's lid (moved in from the picture's edge by
        # revision 15, the lid sat at the foot of the leg: "It looks slightly as though the leg is standing on it")
        S.filler("crates", 1560, 810, "Crates", lambda x, y: (D.crate(x - 20, y, sz(y) * 0.8)[0], (x - 60, y - 80, x + 40, y)), (1500, 780, 1590, 830))
    else:
        S.filler("crates", 1560, 760, "Crates", lambda x, y: (D.crate(x - 20, y, sz(y) * 0.8)[0], (x - 60, y - 80, x + 40, y)), (1500, 730, 1590, 780))
    S.filler("planter_b", 860, 645, "Planter", lambda x, y: (D.planter(x, y, sz(y)), (x - 64 * sz(y), y - 80 * sz(y), x + 64 * sz(y), y)), (790, 630, 930, 665))
    S.filler("cafe_b", 480, 960, "Café table and chairs", lambda x, y: D.cafe_table(x, y, sz(y)), (380, 925, 580, 990))
    S.filler("bin_b", 120, 700, "Bin", lambda x, y: (D.bin_(x, y, sz(y), C["green"]), (x - 32 * sz(y), y - 82 * sz(y), x + 32 * sz(y), y)), (85, 670, 155, 720))
    S.filler("pot_s2", 60, 980, "Flower pot", lambda x, y: (D.pot(x, y, "#4fae4a", sz(y)), (x - 30, y - 90, x + 30, y)), (30, 945, 95, 995))
    S.filler("bike_rack", 1000, 975, "Parked bicycle", lambda x, y: D.bicycle(x, y, sz(y), col=C["red"], rack=True, wide=_rev() >= 10), (900, 940, 1100, 995))
    return S


# ======================================================================= playground
# v0.63 (the scene's switch TRUNK; vision/flaws_v062.md O10: "the tree trunk ends in a flat edge on the grass, so it looks placed on top of the
# ground", v062 pic_88; also 65): the big tree's trunk, a rectangle with rounded corners, stood on the grass on a flat foot. "B": the foot flares
# out a little into the ground (`flare` units each side, from `up` units above the foot) over a soft shadow. "O": v0.62's.
TRUNK63 = dict(flare=9.0, up=22.0)


def _trunk_foot63(x, base_y, s, tw):
    """v0.63 (TRUNK): the flared foot of a trunk tw wide standing at (x, base_y), drawn over the trunk's bottom, and a shadow under it."""
    f_, u_ = TRUNK63["flare"] * s, TRUNK63["up"] * s
    svg = f'<ellipse cx="{x:.1f}" cy="{base_y + 1:.1f}" rx="{tw / 2 + f_ + 10 * s:.1f}" ry="{6 * s:.1f}" fill="{D.OUT}" fill-opacity="0.18"/>'
    l0, r0 = (x - tw / 2, base_y - u_), (x + tw / 2, base_y - u_)
    l1, r1 = (x - tw / 2 - f_, base_y), (x + tw / 2 + f_, base_y)
    d_ = (f"M {D.P(*l0)} Q {D.P(l0[0], base_y - 3 * s)} {D.P(*l1)} L {D.P(*r1)} Q {D.P(r0[0], base_y - 3 * s)} {D.P(*r0)}")
    svg += f'<path d="{d_} Z" fill="{C["wood"]}" stroke="none"/>'
    svg += f'<path d="{d_}" fill="none" stroke="{D.OUT}" stroke-width="{D.OW:.1f}" stroke-linejoin="round" stroke-linecap="round"/>'
    return svg


def build_playground(features, sky):
    S = SettingInstance("playground", sky)
    S.horizon = 560
    S.features = set(features)
    sky_layer(S, sky, 560, sun_at=(240, 110), clouds=((760, 110, 0.6), (1080, 80, 0.5)), dark=((560, 100, 1.0), (840, 75, 1.0), (1100, 130, 0.75)))
    S.add("tree_line", "Trees behind the playground", D.tree_line(560, step=66), -96, "background", (-10, 470, 1610, 565))
    S.add("ground", "Grass", D.rect(-10, 560, D.W + 20, 450, C["grass"], 0, 0), -90, "background")
    # revision 14: the railing as tall as a real one at its depth, about 0.85 m (drawn 0.4 m tall, a woman standing at it
    # was "drawn about four times the fence height, looming over the hedge")
    rtop = 618 - 0.85 * D.ppm(616) if _rev() >= 14 else 560
    rail = D.railing(rtop, 618, mids=(0.36, 0.68) if _rev() >= 14 else None)
    S.add("fence", "Railing around the playground", rail, 618, "setting", (-10, rtop - 6, 1610, 618),
          entity=E("There is a railing around the playground", ["fence", "railing", "playground fence"], "fence"))
    S.anchors["fence_top"] = {"y": rtop - 4, "x0": 60, "x1": 1540, "depth": 616}
    # v0.58 (templates.PlayCatch._rail_clear58): the railing's lower rails as draw.railing draws them, 8 units deep at the shares `mids` of its
    # height (its top bar is fence_top's line). Read by that rule only; it draws nothing
    S.anchors["fence_rails"] = {"bands": tuple((rtop + (618 - rtop) * f_, rtop + (618 - rtop) * f_ + 8) for f_ in ((0.36, 0.68) if _rev() >= 14 else (0.55,))),
                                "spans": ((-10, 1610),)}
    # v0.59 (templates.PlayCatch._foot_clear59, the scene's switch CATCHFOOT): the railing's foot line, where its posts meet the grass. Read by
    # that rule only; it draws nothing
    S.anchors["fence_foot"] = {"y": 618, "spans": ((-10, 1610),)}
    tsvg, tinfo = D.tree_with_branch(1460, 700, sz(700), side=-1, smooth=_rev() >= 6)
    if _sw63("TRUNK") != "O":
        tsvg += _trunk_foot63(1460, 700, sz(700), tinfo["trunk_w"])      # (v0.63, TRUNK) the box is the same
    S.add("tree", "Big tree", tsvg, 700, "setting", tinfo["bbox"], entity=E("There is a big tree", ["tree", "trees", "big tree"], "tree"),
          blocked=(1410, 670, 1510, 730))
    S.blocked.append((1300, 620, 1610, 700))      # behind the big tree
    S.anchors["tree"] = tinfo
    S.walk = [(30, 630, 1570, 992)]
    if "slide" in features:
        sl, si = D.slide(230, 720, sz(720), f=1, ladder2=_rev() >= 10, ladder3=_rev() >= 43 and SLIDE45 == "B")
        S.add("slide", "Slide", sl, 720, "setting", si["bbox"], entity=E("There is a slide", ["slide", "playground slide", "slide"], "slide"),
              blocked=(si["bbox"][0] - 10, 630, si["bbox"][2] + 10, 750))     # on and behind the slide
        S.anchors["slide"] = si
    if "swing" in features:
        s = sz(690)
        x0, x1, top = 640, 900, 690 - 300 * s
        # v0.61 (SWINGFRAME; vision/flaws_v060.md O3): "B" the frame narrow enough for its one seat, with about the gap on each side of the
        # seat that the garden's has ("The swing frame has only one swing in the middle of a wide frame", v060 pic_32). "C" the wide frame
        # with two seats. "O": v0.60's
        f61 = _sw61("SWINGFRAME")
        if f61 == "B":
            x0, x1 = 770 - 84, 770 + 84
        sw = D.stroke(D.poly_d([(x0 - 30 * s, 690), (x0, top)]), C["slate"], 11 * s) + D.stroke(D.poly_d([(x0 + 30 * s, 690), (x0, top)]), C["slate"], 11 * s)
        sw += D.stroke(D.poly_d([(x1 - 30 * s, 690), (x1, top)]), C["slate"], 11 * s) + D.stroke(D.poly_d([(x1 + 30 * s, 690), (x1, top)]), C["slate"], 11 * s)
        sw += D.stroke(D.poly_d([(x0 - 8, top + 2), (x1 + 8, top + 2)]), C["slate"], 12 * s)
        S.add("swing", "Swing set", sw, 690, "setting", (x0 - 40, top - 8, x1 + 40, 692), entity=E("There is a swing set", ["swing", "swings", "swing set"], "swing"),
              blocked=(x0 - 50, 630, x1 + 50, 760))
        seat = (770, 690 - 95 * s)
        S.anchors["swing"] = {"seat": seat, "rope_top": ((seat[0] - 28 * s, top + 6), (seat[0] + 28 * s, top + 6)), "depth": 690, "seat_w": 76 * s}
        empty = D.line(seat[0] - 28 * s, top + 6, seat[0] - 28 * s, seat[1], D.OUT, 3.5) + D.line(seat[0] + 28 * s, top + 6, seat[0] + 28 * s, seat[1], D.OUT, 3.5)
        empty += D.rect(seat[0] - 38 * s, seat[1] - 4, 76 * s, 11, C["red"], 3)
        if f61 == "C":
            # two seats, each in the middle of its half of the room between the inner legs at the seat's height
            seats61, empty = (seat[0] - 54, seat[0] + 54), ""
            for cx_ in seats61:
                empty += D.line(cx_ - 28 * s, top + 6, cx_ - 28 * s, seat[1], D.OUT, 3.5) + D.line(cx_ + 28 * s, top + 6, cx_ + 28 * s, seat[1], D.OUT, 3.5)
                empty += D.rect(cx_ - 38 * s, seat[1] - 4, 76 * s, 11, C["red"], 3)
            S.add("swing_seat", "Empty swing seats", empty, 689, "setting", (seats61[0] - 40 * s, top, seats61[1] + 40 * s, seat[1] + 8))
        else:
            S.add("swing_seat", "Empty swing seat", empty, 689, "setting", (seat[0] - 40 * s, top, seat[0] + 40 * s, seat[1] + 8))
    if "seesaw" in features:
        # revision 6: an empty seesaw rests with one end on the ground (level, it read as balanced on air)
        from . import scene as _SCN
        if _sw65("SEESAWSEAT") != "O":
            # v0.65 (SEESAWSEAT; vision/flaws_v064.md, picture 102: "The seesaw shows only handles, no seats drawn"): the empty seesaw was a bare
            # plank with two handles, while a ridden one has had a yellow seat with a back on each end since v0.57 (templates SEAT). "B": the
            # same seat on each end of the empty one (draw.seesaw `seat57`), and its handles 22 units in from where they stood, at the pad's
            # inner end, as a ridden seesaw's are (draw.SEESAW_IN28). The plank, its tilt, the pivot and the box the planner is given are as
            # they were (the low end's seat back is drawn 7 units past that box, inside the strip that is blocked for standing), and a seesaw
            # with riders is drawn by its template, which does not read this drawing. "O": v0.64's
            ss, si = D.seesaw(1185, 860, sz(860), tilt=-math.degrees(math.asin(82 / 212)), seat57=True, inset=D.SEESAW_IN28,
                              **({"arch": (True, True)} if SEESAW50 == "B" else {}))
        else:
            ss, si = D.seesaw(1185, 860, sz(860), tilt=-math.degrees(math.asin(82 / 212)) if _SCN.PLACEMENT_REV >= 6 else 0.0,
                              **({"arch": (True, True)} if _SCN.PLACEMENT_REV >= 47 and SEESAW50 == "B" else {}))
        S.anchors["seesaw"] = {"cx": 1185, "base_y": 860, "depth": 860}
        S.add("seesaw", "Seesaw", ss, 860, "setting", si["bbox"], entity=E("There is a seesaw", ["seesaw", "see-saw", "teeter-totter"], "seesaw"),
              blocked=(si["bbox"][0] - 20, 790, si["bbox"][2] + 20, 900))
    if "sandbox" in features:
        sb, si = D.sandbox(400, 935, sz(935))
        S.add("sandbox", "Sandbox", sb, -60, "setting", si["bbox"], entity=E("There is a sandbox", ["sandbox", "sandpit", "sand pit", "sand"], "sand"))
        S.anchors["sandbox"] = si
        S.soft.append((si["bbox"][0] - 10, si["bbox"][1] - 10, si["bbox"][2] + 10, 1000))
    if "bench" in features:
        s = sz(680)
        bs, bi = D.bench(1170, 680, s, 200)
        S.add("bench", "Bench", bs, 680, "setting", bi["bbox"], entity=E("There is a bench", ["bench", "seat"], "bench"),
              blocked=(bi["bbox"][0] - 20, 630, bi["bbox"][2] + 20, 740))
        S.anchors["bench"] = {"seat_y": bi["seat_y"], "x0": bi["x0"], "x1": bi["x1"], "depth": 680, "front_y": 728, "back_y": bi["bbox"][1] + 8}
    S.filler("bush_pl", 1330, 640, "Bush", lambda x, y: (D.bush(x, y, 0.75), (x - 58 * 0.75 * 1.2, y - 50, x + 58, y + 24)))
    S.filler("bin_pl", 560, 650, "Bin", lambda x, y: (D.bin_(x, y, sz(y)), (x - 32 * sz(y), y - 82 * sz(y), x + 32 * sz(y), y)), (530, 630, 590, 670))
    # in from the corners (a ball and a rock in the very corners looked dropped there by nobody)
    # (from revision 5 no ball lies on the grass with nobody playing with it)
    S.filler("ball_pl", 1470, 930, "Ball on the grass", lambda x, y: (D.ball(x, y - 18, 18, C["yellow"]), (x - 20, y - 38, x + 20, y + 2)), (1440, 905, 1505, 950),
             needs=lambda sc: __import__("scenegen.scene", fromlist=["PLACEMENT_REV"]).PLACEMENT_REV < 5)
    S.filler("rock_pl", 150, 940, "Rock", lambda x, y: D.rock(x, y, 0.8), (110, 915, 200, 960))
    S.filler("bush_pl2", 40, 650, "Bush", lambda x, y: (D.bush(x, y, 0.8), (x - 62, y - 52, x + 62, y + 26)))
    # revision 6: in the sandbox, not on the grass beside it (three readers saw toys "left behind")
    from . import scene as _SCN
    if _SCN.PLACEMENT_REV >= 6:
        S.filler("pail_pl", 500, 912, "Sand pail and spade", lambda x, y: D.sand_pail(x, y, 0.85), None,
                 needs=lambda sc: "sandbox" in sc.features and not any(t.id == "sandbox" for t in sc.templates))
    else:
        S.filler("pail_pl", 640, 985, "Sand pail and spade", lambda x, y: D.sand_pail(x, y, 1.0), (610, 960, 690, 995),
                 needs=lambda sc: "sandbox" in sc.features and not any(t.id == "sandbox" for t in sc.templates))
    return S


BUILDERS = {"garden": build_garden, "park": build_park, "street": build_street, "playground": build_playground}

# features each setting can offer, and which are on by default
FEATURES = {
    "garden": {"default": {"flowers"}, "optional": {"feeder", "clothesline", "laundry", "swing", "hose_reel", "bench", "flowers"}},
    "park": {"default": set(), "optional": {"bench", "flowers", "blanket"}},
    "street": {"default": {"stall"}, "optional": {"stall", "bench", "bicycle", "flowers"}},
    "playground": {"default": {"slide"}, "optional": {"slide", "swing", "seesaw", "sandbox", "bench"}},
}


def build(sid, features=(), sky="clear"):
    return BUILDERS[sid](set(features) | FEATURES[sid]["default"], sky)
