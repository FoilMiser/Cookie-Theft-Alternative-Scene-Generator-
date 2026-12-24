"""Scene templates: simple events, inference modules and contradictions.

Every template is setting-agnostic where it can be: it names the features it needs (a bench,
flowers, a tree, a pond), casts its roles from the library, places them from the rendered
manifests, adds any drawn extras (water, a ball in a tree, paw prints) and declares its items:

  entity / action          content items (read straight off the picture)
  inference                a cause, prediction or intention, with its chain length and cues
  contradiction_notice     "something is wrong with ..."   } one contradiction = one inference unit,
  contradiction_explain    "... because ..."               } scored as two items

Item text uses the everyday name of whoever fills the role; `accepted` lists what scorers accept.
"""
import math

from . import draw as D
from . import scene as SCN
from .draw import C, sz
from .library import Placed, vid
from .scene import ADULTS, GROWN, KIDS, YOUNG, PlacementError

# events that draw a ball of their own (revision 7 keeps the trip obstacle from being a second one)
BALL_EVENTS = {"play_catch", "kick_ball", "ball_in_tree"}

ALL = ("garden", "park", "street", "playground")
PG = ("playground",)


def art(name):
    return "an" if name[0] in "aeiou" else "a"


_PRON56 = {"she": {"s": "she", "o": "her", "p": "her", "isnt": "isn't", "doesnt": "doesn't", "is": "she's"},
           "he": {"s": "he", "o": "him", "p": "his", "isnt": "isn't", "doesnt": "doesn't", "is": "he's"},
           "they": {"s": "they", "o": "them", "p": "their", "isnt": "aren't", "doesnt": "don't", "is": "they're"}}


def pron(sc, fam):
    """v0.56 (K1, switch PRON): the words for a figure in an accepted phrase, by the figure: she, he, or they for one that readers call
    either (the child, the teenager, the worker). v0.55's keys said "she doesn't notice the bird" and "he isn't watching his sandwich" of
    whoever sat on the bench, and "not looking where he's going" of a woman. Under the switch's "O" the phrases are v0.55's."""
    n = sc.name(fam)
    return _PRON56["she" if n in ("woman", "girl", "grandmother") else "he" if n in ("man", "grandfather") else "they"]


def _steal_acc56(sc, fam):
    """v0.56 (K1, switch PRON): the accepted phrases of the thief bird's inference, said of the reader on the bench as that figure is."""
    if SCN.sw56("PRON") == "O":
        return ["the bird is stealing the food", "she doesn't notice the bird", "the bird is eating her lunch", "he isn't watching his sandwich"]
    q = pron(sc, fam)
    return ["the bird is stealing the food", f"{q['s']} {q['doesnt']} notice the bird", f"the bird is eating {q['p']} lunch",
            f"{q['s']} {q['isnt']} watching {q['p']} sandwich"]


class T:
    id = "base"
    kind = "event"            # event | inference | contradiction
    settings = ALL
    needs = {}                # setting -> set of features
    sky = None                # None (any) | "clear" | "dark"
    units = 0                 # inference units
    content = 1               # content items this template adds
    uses = ()                 # setting entities it consumes as its object
    exclusive = ()            # resources it occupies (bench, swing, hose_reel, tree_canopy, ...)
    domain = None

    def __init__(self, sc):
        self.sc = sc
        self.ev = None

    @classmethod
    def feasible(cls, setting, sky):
        if setting not in cls.settings:
            return False
        if cls.sky and cls.sky != sky:
            return False
        return True

    @classmethod
    def features(cls, setting):
        n = cls.needs.get(setting, cls.needs.get("*", set()))
        return set(n)

    def bind(self):
        raise NotImplementedError

    def place(self):
        raise NotImplementedError

    # helpers
    def who(self, fam):
        return self.sc.name(fam), self.sc.names(fam)

    def act(self, fam, text, what, key, elements):
        n, names = self.who(fam)
        return self.sc.item("action", f"{art(n).capitalize()} {n} is {text}", {"who": names, "what": what}, key, elements,
                            animate=True, template=self.id, event=self.ev)

    def ent(self, text, accepted, key, elements, animate=False):
        return self.sc.item("entity", text, accepted, key, elements, animate=animate, template=self.id, event=self.ev)

    def inf(self, text, accepted, key, chain, cues, effect, elements=None):
        return self.sc.item("inference", text, accepted, key, elements or cues, chain=chain, cues=cues, effect=effect,
                            template=self.id, event=self.ev)

    def contra(self, notice, explain, accepted_n, accepted_e, key, elements, chain=1):
        self.sc.item("contradiction_notice", notice, accepted_n, key, elements, chain=0, cues=elements, effect=elements,
                     domain=self.domain, template=self.id, event=self.ev)
        self.sc.item("contradiction_explain", explain, accepted_e, key, elements, chain=chain, cues=elements, effect=elements,
                     domain=self.domain, template=self.id, event=self.ev)

    def stand_spots(self, y_range=None, x_range=None, n=80):
        return self.sc.spots(x_range, y_range, n)

    def k3(self, easy, mid, hard):
        """Pick a radical's value from the scene's difficulty knob (-1 easier, 0, +1 harder)."""
        return {-1: easy, 0: mid, 1: hard}[max(-1, min(1, self.sc.knob))] if self.kind != "event" else mid

    def face_to(self, tx):
        return lambda X, Y: 1 if tx > X else -1

    def place_with(self, eid, v, cands, want_face=None, extras=None, limit=0.12, xlimit=0.06, ground_extras=True):
        """Place v at the first candidate where it fits AND every extra it will draw fits.
        extras(p) returns a list of bboxes (or None to reject the spot); the template keeps
        whatever it computed there for drawing once the spot is accepted."""
        sc = self.sc
        for X, Y in cands:
            mirror = False
            if want_face is not None:
                w = want_face(X, Y) if callable(want_face) else want_face
                mirror = sc.mirror_for(v, w)
            p = sc.placed(v, X, Y, mirror, None, eid)
            if not sc.fits(p.bbox(), limit=limit):
                continue
            boxes = extras(p) if extras else []
            if boxes is None:
                continue
            if any(not sc.fits(bb, limit=xlimit, ignore=(eid,)) for bb in boxes):
                continue
            # revision 4: what the person draws (a stroller, a paper) keeps clear of standing structures
            # (a lamp post passed through a stroller's handle)
            if SCN.PLACEMENT_REV >= 4 and any(not sc.air_clear(bb, 6, use_exempt=True) for bb in boxes):
                continue
            # things set down on the ground must stand on open, walkable ground (not in the sandbox,
            # the flower bed or the pond)
            if ground_extras and any(not sc.S.walkable((bb[0] + bb[2]) / 2, bb[3] - 2) or sc.S.in_soft((bb[0] + bb[2]) / 2, bb[3] - 2) for bb in boxes):
                continue
            # revision 14: a walker's lane clear of other events and of standing structures
            if SCN.PLACEMENT_REV >= 14 and not sc.lanes_ok(p):
                continue
            sc.assets[eid] = p
            sc.add_lanes(p)
            return p
        return None


class _Ex56:
    """Revision 50: a template's exclusive resources with tags added when a switch of v0.56 is on (scene.sw56), read when the planner asks.
    `base` is a tuple or another descriptor of this kind. REACH: a child jumping for joy is never in a picture with a held or a lost balloon
    (beside one, the jumper was "reaching for it" to all three readers of v0.55's picture 73), each pair by a tag of its own, so that a held
    and a lost balloon still go together."""

    def __init__(self, base, tags, switch):
        self.base, self.tags, self.switch = base, tuple(tags), switch

    def __get__(self, obj, cls):
        base = self.base if isinstance(self.base, tuple) else self.base.__get__(obj, cls)
        return base + (self.tags if SCN.sw56(self.switch) != "O" else ())


def anchor_or(p, name, default):
    return p.anchor(name) if p.has_anchor(name) else default


def seg_cross(p1, p2, q1, q2):
    """Do segments p1-p2 and q1-q2 cross (used to keep two kite strings apart)?"""
    def o(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    d1, d2, d3, d4 = o(q1, q2, p1), o(q1, q2, p2), o(p1, p2, q1), o(p1, p2, q2)
    return (d1 > 0) != (d2 > 0) and (d3 > 0) != (d4 > 0)


# ============================================================================ simple events
class WalkDog(T):
    id = "walk_dog"
    key = "dog"

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.d = sc.animal(["dog"])
        self.vp = sc.need(self.p, "walk_dog", sc.rng.choice(["smile", "content", "happy"]), 90)
        self.vd = sc.need(self.d, "walk", sc.rng.choice(["happy", "neutral"]), animal_yaw(sc, self.id))

    def place(self):
        sc = self.sc
        want = sc.rng.choice([1, -1])
        ep, ed = sc.eid("walker"), sc.eid("dog")
        for X, Y in self.stand_spots(n=120):
            p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, want), eid=ep)
            if not sc.fits(p.bbox()):
                continue
            lx, ly = p.anchor("leash_end")
            d = None
            # (revision 12: the dog a little further ahead or nearer when that lets the lead clear its back)
            for gap in ((150, 185, 120) if SCN.PLACEMENT_REV >= 12 else (150,)):
                dX = X + want * gap * sz(Y)
                d = sc.placed(self.vd, dX, Y + 6, sc.mirror_for(self.vd, want), eid=ed)
                if not sc.S.walkable(dX, Y + 6) or not sc.fits(d.bbox()):
                    d = None
                    continue
                cx, cy = d.anchor("collar")
                mx = (lx + cx) / 2
                qy = max(ly, cy) + 30 * sz(Y)
                if SCN.PLACEMENT_REV >= 12:
                    # revision 12: the lead sags only as far as it can without crossing the dog's body on its way to the
                    # collar (sagging over the dog's back it "attaches around its middle/back rather than the collar")
                    qy = self.lead_sag(d, (lx, ly), (mx, cx, cy), Y)
                    if qy is None:
                        d = None
                        continue
                break
            if d is None:
                continue
            if SCN.PLACEMENT_REV >= 4:
                # the leash may not cross a pole or a tree trunk (the dog read as tied to the lamp post)
                pts = [((1 - t) ** 2 * lx + 2 * (1 - t) * t * mx + t * t * cx, (1 - t) ** 2 * ly + 2 * (1 - t) * t * qy + t * t * cy)
                       for t in [i / 16 for i in range(17)]]
                if not sc.path_clear(pts):
                    continue
            # revision 14: the ground ahead of the dog and of its walker clear of other events (a dog on a lead heading
            # straight at a woman reading her way along read as facing her, not where its owner walks)
            if SCN.PLACEMENT_REV >= 14 and not sc.lanes_ok(p, d):
                continue
            sc.assets[ep], sc.assets[ed] = p, d
            sc.add_lanes(p, d)
            leash = f'<path d="M {D.P(lx, ly)} Q {D.P(mx, qy)} {D.P(cx, cy)}" fill="none" stroke="{C["red"]}" stroke-width="{3.5 * sz(Y):.1f}"/>'
            el = sc.svg(sc.eid("leash"), "Leash", leash, Y + 7, (min(lx, cx), min(ly, cy, qy), max(lx, cx), max(ly, cy) + 30), "scored")
            self.act(self.p, "walking a dog", ["walking a dog", "walking the dog", "dog on a leash", "taking the dog for a walk"], "dog", [ep, ed, el])
            return True
        return False


def _lead_sag(self, d, hand, mid, Y):
    """Revision 12: the deepest sag (of a few) at which the lead's curve stays off the dog's body short of the collar;
    None if even a taut lead would cross it."""
    from . import compose as K
    lx, ly = hand
    mx, cx, cy = mid
    m = K.asset_mask(d, False)
    k = K.MASK_SCALE
    s = sz(Y)
    for qy in (max(ly, cy) + 30 * s, max(ly, cy) + 14 * s, max(ly, cy), (ly + cy) / 2):
        bad = False
        for i in range(1, 15):
            t = i / 16
            px, py = (1 - t) ** 2 * lx + 2 * (1 - t) * t * mx + t * t * cx, (1 - t) ** 2 * ly + 2 * (1 - t) * t * qy + t * t * cy
            if math.hypot(px - cx, py - cy) < 12 * s:
                continue
            xi, yi = int(px * k), int(py * k)
            if m[max(0, yi - 1):yi + 2, max(0, xi - 1):xi + 2].any():
                bad = True
                break
        if not bad:
            return qy
    return None


WalkDog.lead_sag = _lead_sag


def in_bed(sc, pt, deep=False):
    """Revision 18: True if pt lies well inside the soil ellipse of a garden or park flower bed (the street's planter, a
    box, keeps the earlier rule). Revision 19, deep: a can's water in the back two thirds of it (a shower ending in the
    front of the bed still landed "at the front edge of the flower bed, possibly missing the flowers")."""
    if sc.setting_id not in ("garden", "park"):
        return True
    b = sc.S.anchors["flowers"]["bbox"]
    s = (b[3] - b[1]) / 136.0
    cx, cy, rx, ry = (b[0] + b[2]) / 2, b[3] - 36 * s, (b[2] - b[0]) / 2 - 24 * s, 36 * s - 7 * s
    if deep and pt[1] > cy + 0.35 * ry:
        return False
    return ((pt[0] - cx) / rx) ** 2 + ((pt[1] - cy) / ry) ** 2 <= 1.0


def _can62(sc, p, F):
    """v0.62 (the scene's switch CANARM; vision/flaws_v061.md O8): "B" the can's body and spout drawn once more, over the forearm that hides the
    can's top and over the flowers that hide its spout. The shape is the cast's own can (castlib.actions.up_water_can), laid out from two of the
    figure's points, the fist and the spout's mouth. The fist and the handle stay the figure's. "O": the figure alone."""
    if SCN.sw62("CANARM") == "O" or "__water_plants__" not in p.v:
        return
    sp = p.anchor("spout")
    g = min((p.anchor(k) for k in ("hand_R_grip", "hand_L_grip") if p.has_anchor(k)), key=lambda q: math.hypot(q[0] - sp[0], q[1] - sp[1]))
    f = p.facing() or 1
    n_ = math.hypot(0.20, 0.13)
    c_ = complex(0.27 + 0.03 * 0.20 / n_, 0.06 - 0.03 * 0.13 / n_)       # (from the fist to the spout's mouth, in the can's own axes)
    m = complex(f * (sp[0] - g[0]), sp[1] - g[1]) / c_

    def at(y, z):
        w = m * complex(-y, -z)
        return (g[0] + f * w.real, g[1] + w.imag)
    px, py = at(0.01, -0.13)
    # (its colour: the figure's own drawing at the middle of the can)
    ix = (px - p.X) / (p.s * p.k) + p.gx
    iy = (py - p.Y) / p.k + p.gy
    im = p.lib.image(p.v)
    col = im.getpixel((int(min(max(ix, 0), im.width - 1)), int(min(max(iy, 0), im.height - 1))))
    if col[3] < 200:
        return
    col = "#%02x%02x%02x" % tuple(col[:3])
    ow = D.OW * 0.55
    d_ = 0.018
    nx, nz = 0.13 / n_, 0.20 / n_                                       # (across the spout)
    s0, s1 = (-0.07, -0.19), (-0.27, -0.06)
    svg = D.poly([at(s0[0] + nx * d_, s0[1] + nz * d_), at(s1[0] + nx * 0.012, s1[1] + nz * 0.012),
                  at(s1[0] - nx * 0.012, s1[1] - nz * 0.012), at(s0[0] - nx * d_, s0[1] - nz * d_)], col, ow)
    dy_, dz_ = -0.20 / n_, 0.13 / n_                                     # (along the spout: its rose, a short cone that widens to the mouth)
    r0, r1 = (s1[0] - dy_ * 0.005, s1[1] - dz_ * 0.005), (s1[0] + dy_ * 0.03, s1[1] + dz_ * 0.03)
    svg += D.poly([at(r0[0] + nx * 0.014, r0[1] + nz * 0.014), at(r1[0] + nx * 0.032, r1[1] + nz * 0.032),
                   at(r1[0] - nx * 0.032, r1[1] - nz * 0.032), at(r0[0] - nx * 0.014, r0[1] - nz * 0.014)], C["gray"], ow)
    svg += D.poly([at(-0.079, -0.222), at(0.101, -0.222), at(0.101, -0.043), at(-0.079, -0.043)], col, ow)
    xs = [at(y, z) for y, z in ((-0.079, -0.222), (0.101, -0.222), (0.101, -0.043), (-0.079, -0.043), r1)]
    b = (min(q[0] for q in xs) - 4, min(q[1] for q in xs) - 4, max(q[0] for q in xs) + 4, max(q[1] for q in xs) + 4)
    sc.svg(sc.eid("canfront"), "Watering can over the arm", svg, max(p.Y, F["depth"]) + 0.9, b, "background")


class WaterFlowers(T):
    id = "water_flowers"
    needs = {"*": {"flowers"}}
    uses = ("flowers",)
    # revision 19: no watering by can in a picture with a hose (a reel "unused right beside him"; with the blocked hose the
    # planner dropped the reel the hose needs)
    exclusive = ("flowers",) + (("hose_reel",) if SCN.PLACEMENT_REV >= 19 else ())
    # revision 30: no watering under storm clouds, as no washing since revision 29 ("could be read as ironic or pointless, but she does not seem to have
    # noticed the clouds", v0.31); the water going up and the pan inherit it
    sky = "clear" if SCN.PLACEMENT_REV >= 30 else None
    upward = False
    pose = "water_plants"
    stream_cap = 230.0

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, self.pose, sc.rng.choice(["focused", "content", "smile"]), 90)

    def place(self):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 32 and _windy(sc, self):
            # revision 32: nor a can or a pan pouring in the wind ("Despite the strong wind, the water from the pan falls fairly
            # straight"); revision 31 had kept only the hose out
            return False
        F = sc.S.anchors["flowers"]
        bb = F["bbox"]
        ep = sc.eid("waterer")
        sides = [("stand_left", 1), ("stand_right", -1)]
        sc.rng.shuffle(sides)
        for key, _ in sides:
            sx, sy = F[key]
            want = 1 if F["center"][0] > sx else -1
            cands = [(sx + dx, sy + dy) for dx in (0, -20, 20, -40, 40) for dy in (0, 15, -15, 30)]
            if SCN.PLACEMENT_REV >= 2:      # a step further from the bed (clear of a clothesline post)
                cands += [(sx - want * d, sy + dy) for d in (65, 90) for dy in (0, 15, 30)]
            if SCN.PLACEMENT_REV >= 5:
                # revision 5: or in front of the bed, nearer the viewer, pouring over its front edge (the
                # clothesline post beside the garden bed left no room at its side for a can or a pan held
                # out over the flowers, so with a clothesline nobody could water them)
                cands += [(sx + want * d, bb[3] + dy) for dy in (95, 110, 125) for d in (20, 40, 60, 80)]
            for X, Y in cands:
                if not sc.S.walkable(X, Y):
                    continue
                p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, want), eid=ep)
                if not sc.fits(p.bbox(), limit=0.15):
                    continue
                sp = p.anchor("spout")
                aim = p.anchor("spout_aim")
                length = self.k3(200, 150, 115) if self.upward else 150
                if not self.upward and SCN.PLACEMENT_REV >= 4:
                    # revision 4: the stream is as long as it takes to reach the soil (a fixed length
                    # carried it past the flower box onto the pavement)
                    target_y = bb[3] - 0.35 * (bb[3] - bb[1])
                    if SCN.PLACEMENT_REV >= 5 and "soil_y" in F:
                        target_y = F["soil_y"]      # the top of a raised box, not its front face
                    shortest = 60.0
                    if SCN.PLACEMENT_REV >= 5 and Y > bb[3] + 50:
                        # standing in front, the can is held about as low as the bed's front edge: a short
                        # stream onto the front of the bed
                        target_y, shortest = F.get("soil_y", bb[3] - 12), 30.0
                    cap = self.stream_cap if SCN.PLACEMENT_REV >= 6 else 230.0
                    length = max(shortest, min(cap, (target_y - sp[1]) / (0.85 * sz(Y))))
                if self.upward and SCN.PLACEMENT_REV >= 8:
                    # revision 8: one unbroken stream whose top ends in open air, clear of awnings, lamps
                    # and posts, shortened if need be (a stream reaching an awning read as dripping from it)
                    got = None
                    for L in (length, length * 0.86, length * 0.74):
                        # (v0.56, the switch UPW: the rising water in the falling water's streaks, draw.water_stream "up56")
                        st_ = D.water_stream(sp, (aim[0] - sp[0], aim[1] - sp[1]), sz(Y), L, upward=True, splash=True, solid=True,
                                             style="up56" if SCN.sw56("UPW") != "O" else None)
                        b_ = st_[1]
                        top = (b_[0] - 10, b_[1] - 16, b_[2] + 10, (b_[1] + sp[1]) / 2)
                        g_ = (top[0] - 10, top[1] - 10, top[2] + 10, top[3])
                        if sc.clear_of_setting(top, ("awnings",), 18) and \
                                sc.setting_clear(top, skip=sc.SKY_SKIP + ("buildings", "fence", "flowers", "hills", "tree_line", "clouds_white", "clouds_dark", "sun")) and \
                                not any(min(g_[2], b[2]) > max(g_[0], b[0]) and min(g_[3], b[3]) > max(g_[1], b[1])
                                        for k_, q_ in sc.assets.items() if k_ != ep for b in (q_.bbox(),)):
                            got = st_
                            break
                    if not got:
                        continue
                    stream, sbb, end = got
                    # and nobody placed later stands in it (a jumping child's feet at its top seemed its source)
                    sc.airzones.append(g_)
                else:
                    # (revision 14: from a can, a shower of drops; from a pan, a pour thinning as it falls; dashed, the water read as
                    # "chunky linked blobs, like a chain or bubbles", and drawn solid on the bench, as "a solid bent tube, hose or rod")
                    stream, sbb, end = D.water_stream(sp, (aim[0] - sp[0], aim[1] - sp[1]), sz(Y), length, upward=self.upward,
                                                      splash=SCN.PLACEMENT_REV >= 4,
                                                      style=(("pour" if self.id == "pan_watering" else "shower") if SCN.PLACEMENT_REV >= 14 else None))
                    if self.id == "pan_watering" and SCN.sw57("PANFLOW") != "O" and p.has_anchor("pour_0"):
                        # v0.57 (the switch PANFLOW, with the cast's TPDB_PAN57): the water leaves the tipped pan over its low rim as a sheet,
                        # and the holder stands beside the bed. From in front of it (revision 5's stand) the tipped pan's low rim is already at
                        # the bed's front edge: the sheet was a stub in front of the flowers and its drops fell on the grass ("F": that stand too)
                        if Y > bb[3] + 50 and SCN.sw57("PANFLOW") != "F":
                            continue
                        stream, sbb, end = _pan_sheet57(p, sz(Y), length)
                    if self.id == "pan_watering" and SCN.sw57("CANBY") != "O":
                        # v0.57 (the switch CANBY): a watering can stands unused on the grass by the holder's feet, or the holder stands elsewhere
                        self._can57 = _can_by57(sc, p, sz(Y), bb, sbb, want)
                        if self._can57 is None:
                            continue
                if not self.upward and not (bb[0] - 40 <= end[0] <= bb[2] + 40):
                    continue
                # revision 4: the water lands on the soil, not in front of the bed or on the path
                if not self.upward and SCN.PLACEMENT_REV >= 4 and not (bb[0] + 18 <= end[0] <= bb[2] - 18 and end[1] <= bb[3] - 6):
                    continue
                # revision 18: well inside the soil of a garden or park bed (at its front edge it read as "lands at the
                # front edge of the bed / on the grass rather than on the flowers")
                if not self.upward and SCN.PLACEMENT_REV >= 18 and not in_bed(sc, end, deep=SCN.PLACEMENT_REV >= 19 and self.id == "water_flowers"):
                    continue
                sc.assets[ep] = p
                sc.legib_ok.add(("flowers", ep))
                # the water lands on the flowers, so it is drawn in front of them
                _can62(sc, p, F)
                ew = sc.svg(sc.eid("water"), "Water from the can", stream, max(Y, F["depth"]) + 1, sbb, "scored")
                self.items(ep, ew)
                return True
        return False

    def items(self, ep, ew):
        self.act(self.p, "watering the flowers", ["watering the flowers", "watering the plants", "watering the garden", "watering can"], "flowers", [ep, ew])


def _reel62(sc):
    """v0.62 (the scene's switch TAPALL "C"): the reel and its tap, which settings.build_garden kept back, drawn by the template that uses the hose."""
    kept = getattr(sc.S, "reel62", None)
    if kept and not any(e_["id"] == "hose_reel" for e_ in sc.S.elements):
        sc.S.elements += kept


class HoseWater(T):
    id = "hose_water"
    settings = ("garden",)
    needs = {"garden": {"hose_reel", "flowers"}}
    exclusive = ("hose_reel", "flowers")
    uses = ("flowers",)
    sky = "clear" if SCN.PLACEMENT_REV >= 30 else None     # revision 30: see WaterFlowers

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, "hose_spray", sc.rng.choice(["content", "smile", "focused"]), 90)

    def place(self):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 31 and _windy(sc, self):
            # revision 31: no hose spraying in the wind, whose arc of water does not bend ("the wind is strong enough to blow a cap off,
            # but the hose water is not bent by it"); a rule in place(), so records of earlier revisions rebuild as they were
            return False
        _reel62(sc)
        if "hose_reel" not in sc.S.anchors:
            # v0.59: as BlockedHose.place: in a forced set beside the frying pan, the can, the upward water or the sprinkler the garden
            # has no reel (planner._plan), and the first spot that fitted stopped the build with KeyError: 'hose_reel'. Refused. (No
            # switch: without a reel this place raised or found no spot and returned False, so no record changes.)
            return False
        F = sc.S.anchors["flowers"]
        ep = sc.eid("hoser")
        cands = [(F["stand_left"][0] + dx, F["stand_left"][1] + dy) for dx in (40, 80, 120, 0) for dy in (10, 40, 70)]
        if SCN.PLACEMENT_REV >= 4:      # more room to step clear of a clothesline post
            cands += [(F["stand_left"][0] + dx, F["stand_left"][1] + dy) for dx in (160, 200, -40) for dy in (10, 40, 70, 100)]
        for X, Y in cands:
            if not sc.S.walkable(X, Y):
                continue
            p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, -1), eid=ep)
            if not sc.fits(p.bbox(), limit=0.15):
                continue
            sc.assets[ep] = p
            sc.legib_ok.add(("flowers", ep))
            rx, ry = sc.S.anchors["hose_reel"]
            hx, hy = p.anchor("hose_in")
            if SCN.PLACEMENT_REV >= 17:
                # revision 17: the hose comes up to the hand from the ground in front of the waterer, a body width from
                # the legs (run up behind the hand it passed "very tightly behind/around the old man's legs")
                s_ = sz(Y)
                hose = D.hose_path([(rx, ry), (rx + 60, Y + 40), ((rx + hx) / 2 - 30, Y + 34), (hx - 85 * s_, Y + 12), (hx, hy)], s_)
                if SCN.PLACEMENT_REV >= 25:
                    # revision 25: slack along the ground to under the fist, past it, and up in a loose hook to the end hanging from the fist (one long curve from far
                    # along the ground, it stood "like a stiff loop" and "curves up unnaturally"; straight up from the ground under the fist, it was a pole)
                    hose = D.hose_path([(rx, ry), (rx + 60, Y + 40), ((rx + hx) / 2 - 20, Y + 38), (hx - 60 * s_, Y + 46), (hx - 12 * s_, Y + 36),
                                        (hx + 34 * s_, Y + 26), (hx + 20 * s_, (Y + hy) / 2 + 26 * s_), (hx + 8 * s_, hy + 62 * s_), (hx, hy)], s_ * 0.86)
                if SCN.PLACEMENT_REV >= 27 and HOSE29 == "B":
                    # revision 27: slack waves along the ground, up in a soft curve, and down out of the fist (one tight arc and a straight rise stood "like a rigid pipe", "with no slack", "could read as a post")
                    L_ = hx - rx
                    # (the bow out in front of the body: bowed toward the body it went behind the hips, and came out "broken up", "hidden by or merged with his shirt")
                    hose = D.hose_through([(rx, ry), (rx + 42, Y + 34), (rx + L_ * 0.34, Y + 30), (rx + L_ * 0.60, Y + 44), (hx - 92 * s_, Y + 38),
                                           (hx - 22 * s_, Y + 18), (hx - 56 * s_, (Y + hy) / 2 + 14 * s_), (hx - 22 * s_, hy + 56 * s_), (hx - 2 * s_, hy + 24 * s_), (hx, hy + 6 * s_)], s_ * 0.86)
            else:
                hose = D.hose_path([(rx, ry), (rx + 60, Y + 40), ((rx + X) / 2 + 40, Y + 30), (hx + 40, hy + 120), (hx, hy)], sz(Y))
            # revision 19: the hose drawn in front of the flower bed (behind it, the bed hid a fifth of it and the event
            # could only be placed where a clothesline post pushed the waterer away from the bed)
            hang_ = None
            if SCN.PLACEMENT_REV >= 28 and HOSE29 == "B" and HOSE30 == "V":
                # revision 28: down from the fist, steep there and flattening as it reaches the ground, as a rope hangs (every rise from the ground has been named: "a stiff, nearly straight vertical section", "a rigid pipe or stand")
                s_ = sz(Y)
                nz_ = p.anchor("nozzle")
                gx_, gy_ = min((p.anchor("hand_R_grip"), p.anchor("hand_L_grip")), key=lambda q: abs(q[0] - nz_[0]) + abs(q[1] - nz_[1]))
                tx_, ty_ = hx + 0.8 * (gx_ - hx), hy + 0.8 * (gy_ - hy)
                run_ = min(190 * s_, 0.5 * (hx - rx))
                drop_ = Y + 36 - hy
                arc_ = [(hx - run_ * u_, hy + drop_ * (1 - (1 - u_) ** 3)) for u_ in (1.0, 0.72, 0.46, 0.26, 0.12, 0.04, 0.0)] + [(tx_, ty_)]
                gx0_ = arc_[0][0]
                hang_ = [(rx, ry), (rx + 42, Y + 34), (rx + (gx0_ - rx) * 0.42, Y + 30), (rx + (gx0_ - rx) * 0.76, Y + 46)] + arc_
                hose = D.hose_through(hang_, s_ * 0.86)
            hd = max(Y - 1, F["depth"] + 0.5) if SCN.PLACEMENT_REV >= 19 else Y - 1
            eh = sc.svg(sc.eid("hose"), "Garden hose", hose, hd, (rx, min(hy, ry), hx + 40, Y + 45), "scored")
            sc.S.elements = [e_ for e_ in sc.S.elements if e_["id"] != "hose_tail"]
            if SCN.PLACEMENT_REV >= 27 and HOSE29 == "B":
                # revision 27: and a short piece over the joint, in front of the figure, so the hose in the fist runs on into the hose on the ground (the two met end to end:
                # "a short thick teal section stands upright ... and appears to stop or have a gap before the longer hose continues")
                s_ = sz(Y)
                jd = f"M {D.P(hx, hy + 26 * s_)} L {D.P(hx, hy - 10 * s_)}"
                w_, o_ = 9 * s_ * 0.86, D.OW * 0.8
                join = (f'<path d="{jd}" fill="none" stroke="{D.OUT}" stroke-width="{w_ + 2 * o_:.1f}" stroke-linecap="butt"/>'
                        f'<path d="{jd}" fill="none" stroke="{C["hose"]}" stroke-width="{w_:.1f}" stroke-linecap="butt"/>')
                if hang_:
                    join = D.hose_tail(hang_, len(hang_) - 3, s_ * 0.86)
                if SCN.PLACEMENT_REV >= 28 and HOSE30 == "U":
                    # revision 28: the hose itself runs on in front of the figure and up to the fist (a square piece over the joint read as a sleeve: "seems to stop at about waist height, then the part at her hands starts again")
                    L_ = hx - rx
                    nz_ = p.anchor("nozzle")
                    # (the stub the figure holds runs from under the fist down to hose_in: on past it, or it shows above the hose's end. The fist at the nozzle: a mirrored figure swaps its hands' anchors)
                    gx_, gy_ = min((p.anchor("hand_R_grip"), p.anchor("hand_L_grip")), key=lambda q: abs(q[0] - nz_[0]) + abs(q[1] - nz_[1]))
                    join = D.hose_tail([(rx, ry), (rx + 42, Y + 34), (rx + L_ * 0.34, Y + 30), (rx + L_ * 0.60, Y + 44), (hx - 92 * s_, Y + 38),
                                        (hx - 22 * s_, Y + 18), (hx - 56 * s_, (Y + hy) / 2 + 14 * s_), (hx - 22 * s_, hy + 56 * s_), (hx - 2 * s_, hy + 24 * s_), (hx, hy + 6 * s_),
                                        (hx + 0.8 * (gx_ - hx), hy + 0.8 * (gy_ - hy))], 7, s_ * 0.86)
                sc.svg(sc.eid("hosejoin"), "Garden hose at the hand", join, Y + 1, (hx - 10, hy - 12 * s_, hx + 10, hy + 28 * s_), "background")
            nz, aim = p.anchor("nozzle"), p.anchor("nozzle_aim")
            if SCN.PLACEMENT_REV >= 4:
                # revision 4: the spray reaches the soil of the bed and is drawn in front of the flowers
                # (drawn behind them, half of it was hidden and the event never passed the rules)
                bb = F["bbox"]
                length = max(80.0, min(300.0, (bb[3] - 0.35 * (bb[3] - bb[1]) - nz[1]) / (0.85 * sz(Y))))
                got = None
                # revision 18: the jet carried on until it lands inside the bed's soil (stopped at the height of the
                # flowers, it "lands at the front edge of the bed / on the grass")
                for k_ in ((1.0, 1.12, 1.25, 1.4, 1.55) if SCN.PLACEMENT_REV >= 18 else (1.0,)):
                    st_ = D.water_stream(nz, (aim[0] - nz[0], aim[1] - nz[1]), sz(Y), length * k_, splash=True,
                                         style="jet" if SCN.PLACEMENT_REV >= 17 else None)
                    if SCN.PLACEMENT_REV < 18 or in_bed(sc, st_[2]):
                        got = st_
                        break
                if got is None:
                    sc.remove(ep, eh)       # (this spot's waterer and hose taken back)
                    continue
                stream, sbb, end_ = got
                ew = sc.svg(sc.eid("spray"), "Water spraying", stream, max(Y, F["depth"]) + 1, sbb, "scored")
            else:
                stream, sbb, _ = D.water_stream(nz, (aim[0] - nz[0], aim[1] - nz[1]), sz(Y), 260)
                ew = sc.svg(sc.eid("spray"), "Water spraying", stream, Y + 1, sbb, "scored")
            self.act(self.p, "watering the flowers with a hose", ["watering with a hose", "spraying water", "hosing the flowers", "watering the garden"], "hose", [ep, eh, ew])
            return True
        return False


PILE63_AT = (56.0, 8.0)      # v0.63 (PILE63): the swept heap's middle from the broom's tip, ahead and down, in units at scale 1 (v0.62: 34 ahead, at the feet)


class Sweep(T):
    id = "sweep"
    pose = "sweep"
    text = ("sweeping", ["sweeping", "sweeping the path", "sweeping the ground", "broom"], "sweeping")

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, self.pose, sc.rng.choice(["focused", "neutral", "content"]), 45)

    @classmethod
    def feasible(cls, setting, sky):
        # revision 6: sweeping needs a hard surface (a broom on the playground's grass read as odd)
        if SCN.PLACEMENT_REV >= 6 and setting == "playground":
            return False
        return super().feasible(setting, sky)

    def place(self):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 33 and _windy(sc, self):
            # revision 33: nor a pile swept or raked in the wind ("the wind is strong enough to blow the cap and washing sideways,
            # yet the woman's pile of leaves stays neatly in place"), as revision 32 keeps water out of it
            return False
        A = sc.S.anchors.get("path")
        cands = self.stand_spots(x_range=(A["x0"], A["x1"]), y_range=(A["y0"], A["y1"])) if A else []
        if not (SCN.PLACEMENT_REV >= 6 and A):
            cands += self.stand_spots()
        ep = sc.eid("sweeper")
        rev24 = SCN.PLACEMENT_REV >= 24 and D.SWEEP26 != "O" and type(self) is Sweep
        # v0.63 (the scene's switch PILE63; vision/flaws_v062.md R5: a broom or the leaves cover a foot, 7 pictures): "B" the heap further ahead
        # of the broom's head and down at the bristles' ends (PILE63_AT), its near end on the bristles' outer edge, so that it lies over no foot.
        # "O": v0.62's heap, 34 units ahead of the broom's tip and 6 in front of the feet, over the far foot. (The broom's head is the cast's,
        # castlib.actions.up_broom: in the sprite itself it hides most of the far shoe.)
        pile63 = SCN.sw63("PILE63") if type(self) is Sweep else "O"

        def heap_at63(q):
            tx, ty = q.anchor("broom_tip")
            s_ = sz(q.Y)
            f_ = 1 if tx > q.X else -1
            return tx + f_ * PILE63_AT[0] * s_, ty + PILE63_AT[1] * s_, s_, f_

        def heap(q):
            # revision 24: something swept, at the broom's head, on the ground (all four v0.25 pictures: "no visible rubbish or leaf
            # pile for the old man to sweep"; one reader "could be sweeping, or pausing to watch")
            if pile63 != "O":
                hx, hy, s_, f_ = heap_at63(q)
                return D.sweep_heap(hx, hy, s_, f_, D.HEAP40)
            tx, _ = q.anchor("broom_tip")
            s_ = sz(q.Y)
            f_ = 1 if tx > q.X else -1
            # (revision 37: drawn for summer, D.HEAP39; revision 38: D.HEAP40)
            if SCN.PLACEMENT_REV >= 38:
                return D.sweep_heap(tx + f_ * 34 * s_, q.Y + 6 * s_, s_, f_, D.HEAP40)
            return D.sweep_heap(tx + f_ * 34 * s_, q.Y + 6 * s_, s_, f_, D.HEAP39 if (SCN.PLACEMENT_REV >= 37 and D.HEAP39 != "A") else D.SWEEP26)
        accept = (lambda q: sc.fits(heap(q)[1], limit=0.05, ignore=(ep,))) if rev24 else None
        if rev24 and SCN.PLACEMENT_REV >= 35:
            # revision 35: and nobody's feet on the heap (the storm pointer stood on the fork sweeper's dustpan, placed after him)
            accept = (lambda q: sc.fits(heap(q)[1], limit=0.05, ignore=(ep,)) and sc.feet_clear_of(heap(q)[1], ignore=(ep,)))
        # v0.62 (the scene's switch GROUND; vision/flaws_v061.md O1: "a broom on grass"): the path's box holds grass too. "B" a wish: first a place
        # where both feet, the broom's head and the middle of the heap are on the paving (facing either way; then at points of a grid on the path,
        # which take no random draw), and only then the old places. "R" a rule: without such a place, no sweeper. "O": v0.61's
        gr62 = SCN.sw62("GROUND") if (type(self) is Sweep and A and A.get("edges")) else "O"
        face62 = sc.rng.choice([1, -1])
        p = None
        if gr62 != "O":
            from .settings import on_path

            def paved62(q):
                tx, _ = q.anchor("broom_tip")
                f_, s_ = (1 if tx > q.X else -1), sz(q.Y)
                if pile63 != "O":
                    # (v0.63, PILE63: the heap's middle where it now lies, at its own depth)
                    hx, hy = heap_at63(q)[:2]
                    xs = [q.anchor(k)[0] for k in ("foot_L", "foot_R") if q.has_anchor(k)] + [tx]
                    return all(on_path(A, x, q.Y, 2) for x in xs) and on_path(A, hx, hy, 2) and (accept is None or accept(q))
                xs = [q.anchor(k)[0] for k in ("foot_L", "foot_R") if q.has_anchor(k)] + [tx, tx + f_ * 34 * s_]
                return all(on_path(A, x, q.Y, 2) for x in xs) and (accept is None or accept(q))
            grid = [(x, y) for y in range(A["y0"] + 20, A["y1"] - 40, 30) for x in range(A["x0"], A["x1"] + 1, 20)
                    if on_path(A, x, y, 8) and sc.S.walkable(x, y) and sc.feet_free(x, y)]
            seen62 = []

            def kept62(q):
                # (v0.61's own place, the first of all, stays when the feet's middle and the broom's head are on the paving or at its very edge)
                if seen62 or not (accept is None or accept(q)) or (SCN.PLACEMENT_REV >= 14 and not sc.lanes_ok(q)):
                    return False
                seen62.append(q)
                if pile63 != "O" and not on_path(A, *heap_at63(q)[:2], -14):
                    return False        # (v0.63, PILE63: and the heap's middle, where it now lies)
                return on_path(A, q.X, q.Y, -14) and on_path(A, q.anchor("broom_tip")[0], q.Y, -14)
            p = sc.try_put(ep, self.vp, cands, want_face=face62, accept=kept62) or \
                sc.try_put(ep, self.vp, cands, want_face=face62, accept=paved62) or \
                sc.try_put(ep, self.vp, cands, want_face=-face62, accept=paved62) or \
                sc.try_put(ep, self.vp, grid, want_face=face62, accept=paved62) or \
                sc.try_put(ep, self.vp, grid, want_face=-face62, accept=paved62)
            if not p and gr62 == "R":
                return False
        if not p:
            p = sc.try_put(ep, self.vp, cands, want_face=face62, accept=accept)
        if not p:
            return False
        self.items(ep)
        if rev24:
            hs, hb = heap(p)
            sc.svg(sc.eid("sweepheap"), "What has been swept", hs, p.Y + 2, hb, "scored")
            _autumn(sc)
            if SCN.PLACEMENT_REV >= 35:
                # revision 35: a thing on the ground that no one placed later stands on
                sc.groundthings.append((hb, sc.placing))
        return True

    def items(self, ep):
        t, what, key = self.text
        self.act(self.p, t, what, key, [ep])


class Rake(T):
    id = "rake"
    settings = ("garden", "park")

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, "rake", sc.rng.choice(["focused", "neutral", "content"]), 45)

    def place(self):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 33 and _windy(sc, self):
            # revision 33: nor a pile swept or raked in the wind ("the wind is strong enough to blow the cap and washing sideways,
            # yet the woman's pile of leaves stays neatly in place"), as revision 32 keeps water out of it
            return False
        ep = sc.eid("raker")

        def pile(p):
            f = p.facing() or 1
            s = sz(p.Y)
            if p.has_anchor("rake_head"):
                rx_, ry_ = p.anchor("rake_head")
                self.pile = (rx_ + f * 46 * s, p.Y + 16 * s)
            else:
                self.pile = (p.X + f * 90 * s, p.Y + 22 * s)
            lx, ly = self.pile
            return [(lx - 60 * s, ly - 20 * s, lx + 60 * s, ly + 20 * s)]
        # v0.62 (the scene's switch GROUND; vision/flaws_v061.md O1: "a rake on a path"): "B" a wish: first a place where the feet and the pile are
        # off the path, then the old places. "R" a rule: without such a place, no raker. "O": v0.61's
        A62 = sc.S.anchors.get("path")
        gr62 = SCN.sw62("GROUND") if (A62 and A62.get("edges")) else "O"
        spots62 = self.stand_spots()
        face62 = sc.rng.choice([1, -1])
        if SCN.sw64("LINECLEAR") != "O":
            # v0.64 (the scene's switch LINECLEAR; vision/flaws_v063.md R2: the raker 12 units from a post of the washing line, "close enough
            # that it could look like she is partly behind it"): a place where the raker, behind the posts or level with them and facing
            # either way, has her box within LINE64_GAP units of a post (_posts_clear64, beside HangLaundry). "B" a wish: such places come
            # last in the list, after every other place. "R" and "C" a rule: they are left out. It takes no random draw. "O": v0.63's order
            near64 = [q_ for q_ in spots62 if not all(_posts_clear64(sc, sc.placed(self.vp, q_[0], q_[1], m_, None, ep).bbox(), feet=q_[1]) for m_ in (False, True))]
            spots62 = [q_ for q_ in spots62 if q_ not in near64] + (near64 if SCN.sw64("LINECLEAR") == "B" else [])
        p = None
        if gr62 != "O":
            from .settings import on_path

            def lawn62(q):
                boxes = pile(q)
                xs = [q.anchor(k)[0] for k in ("foot_L", "foot_R") if q.has_anchor(k)] + [q.X]
                bx = boxes[0]
                if any(on_path(A62, x, q.Y, -8) for x in xs) or any(on_path(A62, x, (bx[1] + bx[3]) / 2, -8) for x in (bx[0], (bx[0] + bx[2]) / 2, bx[2])):
                    return None
                return boxes
            p = self.place_with(ep, self.vp, spots62, want_face=face62, extras=lawn62) or \
                self.place_with(ep, self.vp, spots62, want_face=-face62, extras=lawn62)
            if not p and gr62 == "R":
                return False
        if not p:
            p = self.place_with(ep, self.vp, spots62, want_face=face62, extras=pile)
        if not p:
            return False
        s = sz(p.Y)
        lx, ly = self.pile
        leaves = ""
        for i in range(14):
            a = i * 2.4
            dx, dy = math.cos(a) * (8 + i * 3) * s, math.sin(a) * (3 + i) * s * 0.5
            pal = [C["leaf_green"], C["leaf_brown"], C["grass_dark"], C["khaki"]]
            if SCN.PLACEMENT_REV >= 37 and D.HEAP39 == "S":
                # revision 37: cut grass and a few brown leaves, as the swept heap (a pile of leaves raked "on a green summer day")
                pal = [C["leaf_green"], C["grass_dark"], C["khaki"], C["leaf_green"], C["leaf_brown"], C["grass_dark"]]
            ry_ = 5 * s
            if SCN.PLACEMENT_REV >= 38 and D.HEAP40 == "D":
                # revision 38: dry leaves, as the swept heap
                pal = [C["leaf_brown"], C["khaki"], C["tan"], C["brown"], C["wood_light"], C["khaki"]]
            elif SCN.PLACEMENT_REV >= 38 and D.HEAP40 == "G":
                # revision 38: cut grass, thin clippings
                pal = [C["leaf_green"], C["green"], C["grass_dark"], C["leaf_green"]]
                ry_ = 2.2 * s
            if SCN.PLACEMENT_REV >= 38 and D.HEAP40 == "D":
                # (revision 38: leaf-shaped, as the swept heap's dry leaves)
                leaves += D.leaf(lx + dx, ly + dy, 16 * s, 3.6 * s, a * 40, pal[i % len(pal)])
                continue
            leaves += D.ell(lx + dx, ly + dy, 9 * s, ry_, pal[i % len(pal)], D.OW * 0.5, rot=a * 40)
        el = sc.svg(sc.eid("leaves"), "Pile of leaves", leaves, p.Y + 22 * s, (lx - 60 * s, ly - 20 * s, lx + 60 * s, ly + 20 * s), "scored")
        _autumn(sc)
        self.act(self.p, "raking leaves", ["raking", "raking leaves", "rake", "cleaning up leaves", "raking grass"], "raking", [ep, el])
        return True


class Dig(T):
    id = "dig"
    settings = ("garden", "park")

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        # revision 10: bent over the spade, lifting a spadeful of earth (pose dig_lift; the upright spade
        # beside the legs read as "leaning on the spade ... tired or unwell")
        self.vp = sc.need(self.p, "dig_lift" if SCN.PLACEMENT_REV >= 10 else "dig", sc.rng.choice(["determined", "focused"]), 45)

    def place(self):
        sc = self.sc
        ep = sc.eid("digger")
        if SCN.PLACEMENT_REV >= 10:
            return self.place10(ep)

        def mound(p):
            f = p.facing() or 1
            s = sz(p.Y)
            self.m = (p.X + f * 110 * s, p.Y + 10 * s)
            mx, my = self.m
            # revision 4: a hole is dug in the grass, never in the path
            if SCN.PLACEMENT_REV >= 4 and any(sc.on_element("path", x, y) for x, y in ((mx, my), (mx - f * 66 * s, my), (p.X, p.Y))):
                return None
            return [(mx - 50 * s, my - 46 * s, mx + 50 * s, my)]
        p = self.place_with(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1]), extras=mound)
        if not p:
            return False
        s = sz(p.Y)
        mx, my = self.m
        f = p.facing() or 1
        hx_ = mx - f * 66 * s
        mound = D.ell(hx_, my + 2 * s, 34 * s, 9 * s, C["hole"], D.OW * 0.8)
        mound += D.dirt_heap(mx, my, s, 50, 46) if SCN.PLACEMENT_REV >= 25 else D.shape(f"M {D.P(mx - 50 * s, my)} Q {D.P(mx, my - 46 * s)} {D.P(mx + 50 * s, my)} Z", C["soil"])
        em = sc.svg(sc.eid("soil"), "Hole and pile of dirt", mound, p.Y + 10 * s, (min(mx - 50 * s, hx_ - 34 * s), my - 46 * s, max(mx + 50 * s, hx_ + 34 * s), my + 11 * s), "scored")
        self.act(self.p, "digging", ["digging", "digging a hole", "shoveling", "using a shovel", "spade"], "digging", [ep, em])
        return True


def _dig_place10(self, ep):
    """Revision 10: the hole right under the spade's blade, the pile of earth just beyond it."""
    sc = self.sc

    def hole(p):
        f = p.facing() or 1
        s = sz(p.Y)
        bx = p.anchor("spade")[0] if p.has_anchor("spade") else p.X + f * 90 * s
        self.h = (bx + f * 6 * s, p.Y + 6 * s)
        # v0.61 (HOLE; vision/flaws_v060.md O20): the blade hid most of the hole ("mostly hidden by the spade", pictures 23, 55, 134). "B": a hole half as
        # wide again and half as deep again, whose near half lies in front of the blade. "O": v0.60's hole
        big61 = SCN.sw61("HOLE") != "O"
        hrx, hry = (54, 16) if big61 else (36, 10)
        if big61:
            self.h = (bx + f * 4 * s, p.Y + 12 * s)
        self.hr61 = (hrx, hry)
        # (the pile overlaps the hole's far rim: set apart, it "looks a bit pasted on")
        self.m = (bx + f * (84 if big61 else 72) * s, p.Y + 8 * s)
        hx, hy = self.h
        mx, my = self.m
        if any(sc.on_element("path", x, y) for x, y in ((hx, hy), (mx, my), (p.X, p.Y))):
            return None
        box = (min(hx - hrx * s, mx - 46 * s), my - 40 * s, max(hx + hrx * s, mx + 46 * s), max(my + 10 * s, hy + hry * s) if big61 else my + 10 * s)
        # revision 18: the whole hole and pile off the path (one overlapped the path's edge)
        if SCN.PLACEMENT_REV >= 18 and not sc.setting_clear((box[0] - 10, hy - 14 * s, box[2] + 10, box[3] + 6), only=("path",)):
            return None
        # the whole hole inside the picture (at the bottom edge its near rim was cut off by the frame)
        if hy + (hry + 2) * s > D.H - 6:
            return None
        # and clear of every standing structure (a hole dug at the foot of a clothesline post "suggests the
        # post is about to be undermined")
        if not sc.setting_clear((box[0] - 20, box[1] - 10, box[2] + 20, box[3] + 10), only=HAT_STRUCT9 + ("hose_reel", "bench", "fence")):
            return None
        return [box[:3] + (my,)]
    p = self.place_with(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1]), extras=hole)
    if not p:
        return False
    s = sz(p.Y)
    hx, hy = self.h
    mx, my = self.m
    hrx, hry = self.hr61
    svg = D.ell(hx, hy, hrx * s, hry * s, C["hole"], D.OW * 0.8)
    svg += D.dirt_heap(mx, my, s, 46, 40) if SCN.PLACEMENT_REV >= 25 else D.shape(f"M {D.P(mx - 46 * s, my)} Q {D.P(mx, my - 40 * s)} {D.P(mx + 46 * s, my)} Z", C["soil"])
    bb = (min(hx - hrx * s, mx - 46 * s), my - 40 * s, max(hx + hrx * s, mx + 46 * s), my + 10 * s if hrx == 36 else max(my + 10 * s, hy + hry * s))
    em = sc.svg(sc.eid("soil"), "Hole and pile of dirt", svg, p.Y - 1, bb, "scored")
    self.act(self.p, "digging", ["digging", "digging a hole", "shoveling", "using a shovel", "spade"], "digging", [ep, em])
    return True


Dig.place10 = _dig_place10


SEEDLING56_DX = 80.0     # v0.56 (switch SEEDLING): how far along the bed from the seedling's hole the tray's middle stands, in units at scale 1
PLANTCUE65_DX = (54.0, 88.0, 122.0)     # v0.65 (switch PLANTCUE): how far from the seedling's hole, on the planter's side, the empty pot's middle lies; its places in order
PLANTCUE65_DY = 8.0                     # and how far in front of the tray's ground line it lies, clear of the planter's knees (units at scale 1)


class PlantFlowers(T):
    id = "plant_flowers"
    settings = ("garden", "park")
    needs = {"*": {"flowers"}}
    uses = ("flowers",)
    exclusive = ("flowers",)

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, "kneel_plant", sc.rng.choice(["focused", "content"]), 90)

    def place(self):
        sc = self.sc
        F = sc.S.anchors["flowers"]
        ep = sc.eid("planter")
        for key in ("stand_left", "stand_right"):
            sx, sy = F[key]
            want = 1 if F["center"][0] > sx else -1
            # revision 43 (templates.PLANT45): the planter knelt behind the bed (its stand points lie behind the bed's front edge), the trowel hidden by
            # the bed's own flowers. "B": kneeling at the bed's end and drawn in front of it, the trowel's point in the bed's bare end beyond the last
            # flower, a hole under it and a few clods beyond; the pot further along, in front of the bed, clear of the point and the hole
            new45 = SCN.PLACEMENT_REV >= 43 and PLANT45 == "B"
            def potxy(p, want=want, new45=new45):
                tx, ty = p.anchor("trowel_tip")
                s = sz(p.Y)
                if new45 and SCN.sw56("SEEDLING") != "O":
                    # (v0.56: the tray further along than the pot stood, clear of the hole and of the trowel in the far hand)
                    return tx + want * SEEDLING56_DX * s, max(p.Y + 8 * s, F["depth"] + 6 * s)
                if new45:
                    return tx + want * 52 * s, max(p.Y + 8 * s, F["depth"] + 6 * s)
                return tx + want * 30 * s, p.Y + 8 * s
            # v0.56 (switch SEEDLING; vision/flaws_v055.md C6, planting or digging up in 15 readings of seven pictures): where the one flower pot
            # stood, a tray of seedlings with one place empty, the seedling in the planter's hand (castlib.actions.KNEEL56) being that one
            tray56 = new45 and SCN.sw56("SEEDLING") != "O"
            def potbox(p, new45=new45, tray56=tray56):
                x, y = potxy(p)
                s = sz(p.Y)
                if tray56:
                    return [(x - 40 * s, y - 45 * s, x + 40 * s, y)]
                if new45:
                    return [(x - 24 * s, y - 68 * s, x + 24 * s, y)]
                return [(x - 24 * s, p.Y - 60 * s, x + 24 * s, p.Y + 8 * s)]
            cands = [(sx + dx, sy + dy) for dx in (0, 30, -30) for dy in (10, 30, -10)]
            if new45:
                bb = F["bbox"]
                sb = (bb[3] - bb[1]) / 136.0
                hx, cy = (bb[2] - bb[0]) / 2.0, bb[3] - 36 * sb
                mir = sc.mirror_for(self.vp, want)
                cands = []
                # the point's place in the bed: how far in from the end (in half widths) and how far in front of the bed's middle line
                for fx_, dy_ in ((0.17, 6), (0.12, 2), (0.22, 10), (0.17, 13), (0.10, -3)):
                    gx, gy = (bb[2] - fx_ * hx if want == -1 else bb[0] + fx_ * hx), cy + dy_ * sb
                    X, Y = sx, sy
                    for _ in range(3):
                        t = sc.placed(self.vp, X, Y, mir, None, ep).anchor("trowel_tip")
                        X, Y = X + gx - t[0], Y + gy - t[1]
                    cands.append((X, Y))
            p = self.place_with(ep, self.vp, cands, want_face=want, limit=0.2, extras=potbox, xlimit=0.3, ground_extras=False)
            if p:
                sc.legib_ok.add(("flowers", ep))
                tx, ty = p.anchor("trowel_tip")
                s = sz(p.Y)
                px_, py_ = potxy(p)
                pot = D.pot(px_, py_, C["pink"], s * 0.8)
                if tray56:
                    pot = D.seed_tray(px_, py_, s * 0.9, f=want, gap=0)[0]
                eo = sc.svg(sc.eid("pot"), "Tray of seedlings" if tray56 else "Flower pot", pot, py_, potbox(p)[0], "scored")
                if new45:
                    # drawn in front of the bed, whose own depth is its front edge
                    p.z = max(p.z, F["depth"] + 2)
                    gx_, gy_ = tx + want * 7 * s, ty + 2 * s
                    soil = D.ell(gx_, gy_, 15 * s, 5 * s, C["hole"], D.OW * 0.5)
                    for dx_, dy_, r_ in ((21, 5, 2.8), (17, -6, 2.3), (27, -1, 1.9)):
                        soil += D.ell(gx_ + want * dx_ * s, gy_ + dy_ * s, r_ * s, r_ * 0.7 * s, C["soil"], D.OW * 0.4)
                    sc.svg(sc.eid("dugsoil"), "Hole dug by the trowel", soil, p.z - 1, (gx_ - 30 * s, gy_ - 9 * s, gx_ + 30 * s, gy_ + 9 * s), "prop")
                if tray56 and SCN.sw65("PLANTCUE") != "O":
                    # v0.65 (the scene's switch PLANTCUE; vision/flaws_v064.md R3: "he could be planting it or pulling a plant up", in the unsure
                    # section of 4 of 5 pictures, with the hole, the clods and the tray of seedlings all drawn). "B": one empty flower pot lying
                    # on its side on the grass in front of the planter's knees (draw.empty_pot65), PLANTCUE65_DY in front of the tray's ground
                    # line, its mouth toward the hole: what the plant in the hands came out of. A prop, as the painter's tin is: it goes to the first of its places
                    # (PLANTCUE65_DX) that is clear of earlier figures and of standing things, and is left out where none is; the planter and
                    # the tray are placed as before. Its id takes the planter's number, so that every other id is as it was. "O": no pot.
                    # (A plant still in its pot beside the bed is what stood there up to v0.55, where the tray is now.)
                    for dx65_ in PLANTCUE65_DX:
                        cue65, cb65 = D.empty_pot65(tx - want * dx65_ * s, py_ + PLANTCUE65_DY * s, s, f=want)
                        if sc.air_clear((cb65[0] - 4, cb65[1], cb65[2] + 4, cb65[3]), 6, use_exempt=True) and sc.fits(cb65, limit=0.05, ignore=(ep,)):
                            sc.svg("emptypot_" + ep.rsplit("_", 1)[-1], "Empty flower pot lying on its side", cue65, py_ + PLANTCUE65_DY * s, cb65, "prop")
                            sc.groundthings.append((cb65, sc.placing))      # (nobody placed later stands on it, as with the basket of washing)
                            break
                self.act(self.p, "planting flowers", ["planting flowers", "planting", "gardening", "kneeling in the garden"], "planting", [ep, eo])
                return True
        return False


class Carry(T):
    id = "carry_box"
    exclusive = ("box_prop",)     # never beside a floating box: two alike boxes read as one thrown
    pose, text = "walk_box", ("carrying a box", ["carrying a box", "holding a box", "moving a box", "box"], "box")
    kinds = GROWN

    def bind(self):
        sc = self.sc
        self.p = sc.person(self.kinds)
        self.vp = sc.need(self.p, self.pose, sc.rng.choice(["neutral", "smile", "content"]), 90)

    def place(self):
        sc = self.sc
        ep = sc.eid("carrier")
        if not sc.try_put(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1])):
            return False
        t, what, key = self.text
        self.act(self.p, t, what, key, [ep])
        return True


class CarryBag(Carry):
    id = "carry_bag"
    exclusive = ()
    settings = ("street", "park")
    pose, text = "walk_bag", ("carrying a shopping bag", ["carrying a bag", "shopping", "shopping bag", "holding a bag"], "bag")


class BenchSit(T):
    id = "read_bench"
    needs = {"*": {"bench"}}
    uses = ("bench",)
    exclusive = ("bench",)
    pose, exprs = "sit_read", ("content", "focused")
    text = ("reading on the bench", ["reading", "reading a book", "sitting on the bench", "sitting and reading"], "reading")
    kinds = None

    def bind(self):
        sc = self.sc
        self.p = sc.person(self.kinds)
        self.vp = sc.need(self.p, self.pose, sc.rng.choice(self.exprs), 45)

    def seat(self, ep, frac=None, wants=(1, -1)):
        sc = self.sc
        B = sc.S.anchors["bench"]
        fr = [frac] if frac is not None else [0.3, 0.7, 0.5]
        for t in fr:
            x = B["x0"] + (B["x1"] - B["x0"]) * t
            for want in wants:
                p = sc.placed(self.vp, 0, 0, sc.mirror_for(self.vp, want), depth_y=B["depth"] + 3, eid=ep)
                p.move_anchor_to("seat", (x, B["seat_y"]))
                if sc.fits(p.bbox(), limit=0.15):
                    sc.assets[ep] = p
                    sc.legib_ok.add(("bench", ep))
                    return p
        return None

    def place(self):
        sc = self.sc
        ep = sc.eid("sitter")
        if not self.seat(ep):
            return False
        t, what, key = self.text
        self.act(self.p, t, what, key, [ep])
        return True


class DrinkBench(BenchSit):
    id = "drink_bench"
    pose, exprs = "sit_drink", ("content", "smile")
    text = ("sitting on the bench with a drink", ["drinking", "having coffee", "drinking tea", "sitting on the bench", "cup", "mug"], "drinking")


class Picnic(T):
    id = "picnic"
    settings = ("park",)
    needs = {"park": {"blanket"}}
    uses = ("blanket",)
    # revision 16: never in the same picture as the sprinkler soaking a box (the soaked box beside a picnic basket could be
    # the picnic's own, and the picnic about to be soaked)
    exclusive = ("blanket",) + (("lawn_spray",) if SCN.PLACEMENT_REV >= 16 else ())
    # v0.15 (revision 13): no picnic under storm clouds ("stormy sky but ... people are picnicking")
    sky = "clear" if SCN.PLACEMENT_REV >= 13 else None

    def bind(self):
        sc = self.sc
        self.p = sc.person(None)
        self.vp = sc.need(self.p, "sit_ground", sc.rng.choice(["happy", "content", "smile"]), 45)

    def place(self):
        sc = self.sc
        A = sc.S.anchors["blanket"]
        ep = sc.eid("picnicker")
        picnic50 = SCN.sw56("PICNIC") != "O"
        for (x, y) in (A["spots"] + A["spots"] if picnic50 else A["spots"]):
            p = sc.placed(self.vp, x, y, sc.rng.random() < 0.5, eid=ep)
            if picnic50:
                # revision 50 (PICNIC): the sitter and the basket together on the blanket, which is larger (settings): in its middle, or a
                # short way to either side of it when somebody of the pond stands behind the middle
                B_, pb_ = A["bbox"], p.bbox()
                feet_ = [p.anchor(a)[0] for a in ("foot_L", "foot_R") if p.has_anchor(a)]
                side_ = -1 if (feet_ and sum(feet_) / len(feet_) > x) else 1
                g0_, g1_ = min(pb_[0], x + side_ * 78 * sz(y) - 46 * sz(y)), max(pb_[2], x + side_ * 78 * sz(y) + 46 * sz(y))
                slack_ = max(0.0, (B_[2] - B_[0]) - (g1_ - g0_) - 50) / 2
                x = x + (B_[0] + B_[2]) / 2 - (g0_ + g1_) / 2 + sc.rng.choice([0.0, 0.0, -1.0, 1.0]) * slack_
                y = (B_[1] + B_[3]) / 2 + 0.2 * (B_[3] - B_[1])
                p = sc.placed(self.vp, x, y, p.mirror, eid=ep)
            if sc.fits(p.bbox(), limit=0.15):
                sc.assets[ep] = p
                s = sz(y)
                bx = x + (1 if not p.mirror else -1) * 95 * s
                if SCN.PLACEMENT_REV >= 9:
                    # revision 9: on the far side from the legs, clear of the feet (drawn over the shins it
                    # seemed to pass through them)
                    feet = [p.anchor(a)[0] for a in ("foot_L", "foot_R") if p.has_anchor(a)]
                    if feet:
                        fx_ = sum(feet) / len(feet)
                        side = -1 if fx_ > x else 1
                        bx = x + side * 78 * s
                bk = D.shape(f"M {D.P(bx - 34 * s, y - 40 * s)} L {D.P(bx + 34 * s, y - 40 * s)} L {D.P(bx + 26 * s, y)} L {D.P(bx - 26 * s, y)} Z", C["wood_light"])
                bk += D.ell(bx, y - 40 * s, 36 * s, 8 * s, C["wood"], D.OW * 0.8)
                # (revision 50, scene switch BASKET: the picnic's basket in the laundry basket's darker wicker, grey 131 for 161 on
                #  grass at 168; food45 below draws it)
                self.wicker = ("#b07d42", "#85592a") if SCN.sw56("BASKET") != "O" else (C["wood_light"], C["wood"])
                bk += f'<path d="M {D.P(bx - 26 * s, y - 42 * s)} Q {D.P(bx, y - 84 * s)} {D.P(bx + 26 * s, y - 42 * s)}" fill="none" stroke="{D.OUT}" stroke-width="5"/>'
                if SCN.PLACEMENT_REV >= 43 and PICNIC45 == "B":
                    return self.food45(p, ep, x, y, bx, s)
                eb = sc.svg(sc.eid("basket"), "Picnic basket", bk, y + 1, (bx - 36 * s, y - 84 * s, bx + 36 * s, y), "scored")
                self.act(self.p, "having a picnic", ["having a picnic", "picnic", "sitting on a blanket", "sitting on the grass"], "picnic", [ep, eb])
                return True
        return False

    def food45(self, p, ep, x, y, bx, s):
        """Revision 43 (templates.PICNIC45): the picnic's food. A loaf and a bottle stand in the basket, behind its front wall; and a plate with a
        slice of watermelon lies on the blanket where the sitter and the basket leave it free (with no free place there is no plate)."""
        from . import compose as K
        sc = self.sc
        lw = D.OW * 0.6
        top = y - 40 * s
        sd = 1 if bx > x else -1                  # the basket's outer side, away from the sitter
        wk_, wk2_ = getattr(self, "wicker", (C["wood_light"], C["wood"]))
        bk = D.shape(f"M {D.P(bx - 34 * s, top)} L {D.P(bx + 34 * s, top)} L {D.P(bx + 26 * s, y)} L {D.P(bx - 26 * s, y)} Z", wk_)
        bk += D.ell(bx, top, 36 * s, 8 * s, wk2_, D.OW * 0.8)
        # the loaf, leaning out of the outer end
        lx = bx + sd * 13 * s
        loaf = D.rect(lx - 8.5 * s, top - 52 * s, 17 * s, 60 * s, "#e3ac5e", 8.5 * s, lw)
        for k_ in range(3):
            loaf += (f'<path d="M {D.P(lx - 4 * s, top - (38 - 12 * k_) * s)} l {8 * s:.1f} {-5 * s:.1f}" fill="none" stroke="{C["wood"]}" '
                     f'stroke-width="{2.4 * s:.1f}" stroke-linecap="round"/>')
        bk += f'<g transform="rotate({sd * 22} {lx:.1f} {top:.1f})">{loaf}</g>'
        # the bottle, at the inner end
        tx_ = bx - sd * 13 * s
        bk += D.rect(tx_ - 3.2 * s, top - 47 * s, 6.4 * s, 18 * s, C["green"], 2 * s, lw) + D.rect(tx_ - 7.5 * s, top - 32 * s, 15 * s, 38 * s, C["green"], 4.5 * s, lw)
        bk += D.rect(tx_ - 4.2 * s, top - 51 * s, 8.4 * s, 5.5 * s, C["yellow"], 1.5 * s, lw) + D.rect(tx_ - 7.5 * s, top - 20 * s, 15 * s, 11 * s, C["cream"], 0, lw)
        # the front wall over their feet, its weave, and the handle
        bk += D.shape(f"M {D.P(bx - 36 * s, top)} A {36 * s:.1f} {8 * s:.1f} 0 0 0 {D.P(bx + 36 * s, top)} L {D.P(bx + 26 * s, y)} L {D.P(bx - 26 * s, y)} Z", wk_)
        for t_ in (0.42, 0.72):
            hw_ = (35 - 9 * t_) * s
            bk += (f'<path d="M {D.P(bx - hw_, top + 40 * s * t_)} Q {D.P(bx, top + 40 * s * t_ + 7 * s)} {D.P(bx + hw_, top + 40 * s * t_)}" fill="none" '
                   f'stroke="{wk2_}" stroke-width="{2.6 * s:.1f}"/>')
        bk += f'<path d="M {D.P(bx - 26 * s, y - 42 * s)} Q {D.P(bx, y - 84 * s)} {D.P(bx + 26 * s, y - 42 * s)}" fill="none" stroke="{D.OUT}" stroke-width="5"/>'
        bb = (bx - 46 * s, y - 96 * s, bx + 46 * s, y)
        eb = sc.svg(sc.eid("basket"), "Picnic basket with a loaf and a bottle", bk, y + 1, bb, "scored")
        els = [ep, eb]
        # the plate: on the blanket, at the place the sitter covers least
        B = sc.S.anchors["blanket"]["bbox"]
        sb = (B[2] - B[0]) / 270.0
        cx, cy = B[0] + 115 * sb, B[1] + 70 * sb
        m = K.asset_mask(p, False)
        k_ = K.MASK_SCALE
        best = None
        for dx, dy in ((95, -38), (-50, 5), (35, 2), (60, -18), (-10, -8)):
            px_, py_ = cx + dx * sb, cy + dy * sb
            pb = (px_ - 31 * sb, py_ - 25 * sb, px_ + 31 * sb, py_ + 11 * sb)
            if sc.overlap(pb, bb) > 0:
                continue
            sub_ = m[int(max(0, pb[1]) * k_):int(pb[3] * k_) + 1, int(max(0, pb[0]) * k_):int(pb[2] * k_) + 1]
            cov = float(sub_.mean()) if sub_.size else 1.0
            if cov <= 0.04 and (best is None or cov < best[0]):
                best = (cov, px_, py_, pb)
        if best:
            _, px_, py_, pb = best
            yc = py_ - 22 * sb
            pl = D.ell(px_, py_, 30 * sb, 10 * sb, C["white"], lw)
            pl += f'<ellipse cx="{px_:.1f}" cy="{py_ - 0.5 * sb:.1f}" rx="{21 * sb:.1f}" ry="{6 * sb:.1f}" fill="none" stroke="#c9ccd2" stroke-width="{1.4 * sb:.1f}"/>'
            pl += D.shape(f"M {D.P(px_ - 21 * sb, yc)} A {21 * sb:.1f} {21 * sb:.1f} 0 0 0 {D.P(px_ + 21 * sb, yc)} Z", C["green"], lw)
            pl += D.shape(f"M {D.P(px_ - 17.5 * sb, yc)} A {17.5 * sb:.1f} {17.5 * sb:.1f} 0 0 0 {D.P(px_ + 17.5 * sb, yc)} Z", "#f6f1d8", 0)
            pl += D.shape(f"M {D.P(px_ - 15.5 * sb, yc)} A {15.5 * sb:.1f} {15.5 * sb:.1f} 0 0 0 {D.P(px_ + 15.5 * sb, yc)} Z", C["red"], 0)
            pl += f'<line x1="{px_ - 21 * sb:.1f}" y1="{yc:.1f}" x2="{px_ + 21 * sb:.1f}" y2="{yc:.1f}" stroke="{D.OUT}" stroke-width="{lw:.1f}" stroke-linecap="round"/>'
            for sx_, sy_ in ((-8, 5), (0, 9), (8, 5), (-3, 3.5), (4, 3)):
                pl += f'<ellipse cx="{px_ + sx_ * sb:.1f}" cy="{yc + sy_ * sb:.1f}" rx="{1.3 * sb:.1f}" ry="{2.0 * sb:.1f}" fill="{D.OUT}"/>'
            els.append(sc.svg(sc.eid("picnicfood"), "A plate with a slice of watermelon on the picnic blanket", pl, py_ + 8 * sb, pb, "scored"))
        self.act(self.p, "having a picnic", ["having a picnic", "picnic", "sitting on a blanket", "sitting on the grass"], "picnic", els)
        return True


class FlyKite(T):
    id = "fly_kite"
    settings = ("park", "garden", "playground")
    # v0.15 (revision 13): never with the gust that blows a hat away, whose wind could blow the other way
    exclusive = ("sky_kite",) + (("wind",) if SCN.PLACEMENT_REV >= 13 else ())

    def bind(self):
        sc = self.sc
        self.p = sc.person(YOUNG)
        self.vp = sc.need(self.p, "fly_kite", sc.rng.choice(["happy", "laughing", "smile"]), 90)

    def place(self):
        sc = self.sc
        ep = sc.eid("kiteflyer")
        for X, Y in self.stand_spots(n=100):
            want = 1 if X < 800 else -1
            p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, want), eid=ep)
            if not sc.fits(p.bbox()):
                continue
            sx, sy = p.anchor("string_end")
            kx, ky = sx + want * sc.rng.uniform(260, 380), sc.rng.uniform(110, 210)
            if any(seg_cross((sx, sy), (kx, ky + 10), a, b) for a, b in getattr(sc, "strings", [])):
                continue
            # (revision 12: the tail streams downwind, away from the string, which is tied at the spars' crossing)
            # (and the kite leans into the wind, its lower point and tail away from the flyer: leaning the other way, its
            # lower spar lay along the string's last stretch)
            ksvg, kinfo = D.kite(kx, ky, 0.9, sc.rng.choice([C["yellow"], C["orange"]]), rot=-want * 20 if SCN.PLACEMENT_REV >= 12 else want * 20,
                                 wind=want if SCN.PLACEMENT_REV >= 12 else 0)   # purple is the stuck kite's colour
            if not sc.fits(kinfo["bbox"]):
                continue
            bx, by = kinfo["bridle"]
            if SCN.PLACEMENT_REV >= 4:
                # revision 4: the string and the kite keep clear of lamp posts, trees and frames (a string
                # passing the lamp head read as snagged on it)
                cx_, cy_ = (sx + bx) / 2 + want * 40, (sy + by) / 2 + 60
                pts = [((1 - t) ** 2 * sx + 2 * (1 - t) * t * cx_ + t * t * bx, (1 - t) ** 2 * sy + 2 * (1 - t) * t * cy_ + t * t * by)
                       for t in (k / 30 for k in range(3, 31))]
                kb = kinfo["bbox"]
                if not sc.air_clear((kb[0] - 8, kb[1] - 8, kb[2] + 8, kb[3] + 8), 2) or \
                        not all(sc.air_clear((qx - 6, qy - 6, qx + 6, qy + 6), 0) for qx, qy in pts):
                    continue
                # revision 11: the kite in open sky, clear of the clouds and the sun (a kite against a cloud's
                # underside seemed to hang from it)
                if SCN.PLACEMENT_REV >= 11 and not sc.setting_clear((kb[0] - 18, kb[1] - 18, kb[2] + 18, kb[1] + (kb[3] - kb[1]) * 0.45),
                                                                    only=("clouds_white", "clouds_dark", "sun")):
                    continue
                # revision 12: nor between a stalking cat and its bird
                if SCN.PLACEMENT_REV >= 12 and any(z[0] <= qx <= z[2] and z[1] <= qy <= z[3] for qx, qy in pts for z in getattr(sc, "stalk_spans", [])):
                    continue
                # revision 8: nor past anything of another event (a string beside a floating box seemed to
                # hold it up)
                if SCN.PLACEMENT_REV >= 8 and any(b[0] - 14 <= qx <= b[2] + 14 and b[1] - 14 <= qy <= b[3] + 14
                                                  for qx, qy in pts[3:] for _, b, _ in sc.scored_boxes(ignore=(ep,))):
                    continue
            sc.assets[ep] = p
            string = f'<path d="M {D.P(sx, sy)} Q {D.P((sx + bx) / 2 + want * 40, (sy + by) / 2 + 60)} {D.P(bx, by)}" fill="none" stroke="{D.OUT}" stroke-width="2.2"/>'
            ek = sc.svg(sc.eid("kite"), "Kite", (ksvg + string) if SCN.PLACEMENT_REV >= 12 else (string + ksvg), 1500, kinfo["bbox"], "scored")
            sc.strings = getattr(sc, "strings", []) + [((sx, sy), (bx, by))]
            if SCN.PLACEMENT_REV >= 13:
                # revision 13: the washing on the garden line lifts a little in the breeze that flies the kite
                from .settings import laundry_svg
                for e in sc.S.elements:
                    if e["id"] == "laundry" and e.get("svg"):
                        e["svg"] = laundry_svg(0.45 * want, lines=False)
                        b = e["bbox"]
                        e["bbox"] = (min(b[0], 620), b[1], max(b[2], 820), b[3])
            self.act(self.p, "flying a kite", ["flying a kite", "kite"], "kite", [ep, ek])
            return True
        return False


class Balloon(T):
    id = "balloon"
    settings = ("park", "street", "playground")
    # v0.13 (revision 11): never under the gust that blows a hat away (balloons hanging still beside it, "the
    # balloons, tree and awnings are unaffected by the gust")
    exclusive = _Ex56(("calm_balloon",) if SCN.PLACEMENT_REV >= 11 else (), ("jump_balloon",), "REACH")

    def bind(self):
        sc = self.sc
        self.p = sc.person(KIDS)
        pose = sc.rng.choice(["balloon", "walk_balloon"])
        self.vp = sc.need(self.p, pose, sc.rng.choice(["happy", "smile", "laughing"]), 90 if (SCN.PLACEMENT_REV >= 13 and pose == "walk_balloon") else 45)   # (revision 13: walking side on)

    def place(self):
        sc = self.sc
        ep = sc.eid("balloonkid")
        if not sc.try_put(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1])):
            return False
        self.act(self.p, "holding a balloon", ["holding a balloon", "balloon", "has a balloon"], "balloon", [ep])
        return True


class Swing(T):
    id = "swing"
    settings = ("garden",)
    needs = {"garden": {"swing"}}
    uses = ("swing",)
    exclusive = ("swing",)

    def bind(self):
        sc = self.sc
        self.p = sc.person(KIDS)
        # revision 7: facing the viewer, between the two ropes (turned three-quarters, one rope ran
        # through the child's head and the feet stuck out past the seat)
        # (v0.61, SWING "C": side on, for a swing seen from its side; v0.67, SWINGSIDE: the same)
        if SCN.sw68("SWINGOUT") == "B":
            # v0.68 (SWINGOUT "B"): three-quarters, as the frame is turned (see OUT68)
            self.vp = sc.need(self.p, "sit_swing", sc.rng.choice(["happy", "laughing", "smile"]), 45)
        else:
            self.vp = sc.need(self.p, "sit_swing", sc.rng.choice(["happy", "laughing", "smile"]),
                              90 if SCN.sw61("SWING") == "C" or SCN.sw67("SWINGSIDE") != "O" else 0 if SCN.PLACEMENT_REV >= 7 else 45)

    # v0.61 (vision/flaws_v060.md O2; the scene's switch SWING): the child faced us and swung along the beam (`swung`, below), which no swing
    # does ("the child is swinging sideways across the picture although the child faces us", v060 pic_51; six pictures).
    #   "B" the child still faces us and swings toward us, so ropes and seat are straight and even in the picture: the child and its seat are
    #   drawn as FRONT61_K nearer and FRONT61_DY higher, the ropes spread as they come, the seat's underside shows, there is a shadow on the
    #   grass in front of the frame, and short lines run down from the seat's ends. The garden's own frame, not widened.
    #   "C" the frame, the child and the swing from the side: the frame is seen from its end (settings.swing_frame side), the child in profile
    #   leans back with the ropes, SIDE61_TILT degrees out the way it faces, away from the path.
    #   "O": v0.60's.
    FRONT61_K = 150         # (B) how much nearer, in depth units
    FRONT61_DY = -42        # (B) how far up the seat is: at the top of its swing toward us, the ropes foreshortened
    SIDE61_TILT = 30        # (C) degrees
    SIDE61_AHEAD = 60       # (C) how much room nobody else may stand in ahead of the child's feet

    def forward61(self, ep, A):
        sc = self.sc
        (t1, t2) = A["rope_top"]
        lt, rt = (t1, t2) if t1[0] < t2[0] else (t2, t1)
        cx, sy = (lt[0] + rt[0]) / 2, A["seat"][1] + self.FRONT61_DY
        s0, s1 = sz(A["depth"]), sz(A["depth"] + self.FRONT61_K)
        k = s1 / s0
        for mirror in (False, True):
            p = sc.placed(self.vp, 0, 0, mirror, depth_y=A["depth"] + self.FRONT61_K, eid=ep)
            p.move_anchor_to("seat", (cx, sy - 4 * k))
            p.z = A["depth"] + 1
            if sc.fits(p.bbox(), limit=0.15):
                sc.assets[ep] = p
                break
        else:
            return False
        sc.S.elements = [e for e in sc.S.elements if e["id"] != "swing_seat"]
        sc.legib_ok.add(("swing", ep))
        left, right = sorted([p.anchor("rope_L"), p.anchor("rope_R")])
        hw, se = 42 * k, 40 * k
        ropes = D.line(lt[0], lt[1], left[0], left[1], D.OUT, 4) + D.line(left[0], left[1], cx - se, sy, D.OUT, 4.6)
        ropes += D.line(rt[0], rt[1], right[0], right[1], D.OUT, 4) + D.line(right[0], right[1], cx + se, sy, D.OUT, 4.6)
        # the seat's front edge is up: a strip of its underside shows under it
        seat = D.poly([(cx - hw, sy + 4), (cx + hw, sy + 4), (cx + hw - 5, sy + 15), (cx - hw + 5, sy + 15)], C["brown"], D.OW * 0.7)
        seat += D.rect(cx - hw, sy - 4, 2 * hw, 13, C["red"], 3)
        # under the seat's ends, down toward where it hangs at rest, farther off and smaller
        for sg in (-1, 1):
            for x0, y0, x1, y1 in ((hw - 5, 27, hw - 10, 64), (hw - 19, 32, hw - 23, 58)):
                seat += D.line(cx + sg * x0, sy + y0, cx + sg * x1, sy + y1, D.OUT, 2.6).replace("/>", ' stroke-opacity="0.7"/>')
        gy = A["depth"] + 30
        shade = f'<ellipse cx="{cx:.1f}" cy="{gy:.1f}" rx="{hw * 0.95:.1f}" ry="{hw * 0.2:.1f}" fill="{D.OUT}" fill-opacity="0.16"/>'
        sc.svg(ep + "_shade", "Shadow under the swing", shade, A["depth"] - 3, (cx - hw, gy - hw * 0.2, cx + hw, gy + hw * 0.2), "background")
        sc.svg(sc.eid("swingseat"), "Swing seat and ropes", ropes + seat, A["depth"] + 0.5, (cx - hw - 25, lt[1], cx + hw + 25, sy + 17), "setting")
        self.act(self.p, "on the swing", ["on the swing", "swinging", "playing on the swing", "sitting on a swing"], "swing", [ep])
        return True

    # v0.66 (vision/flaws_v065.md R5; the scene's switch SWINGFWD of sw66): "the swing does not look tilted, so it could also read as sitting
    # still" (v065 pic_81), "the swing hangs fairly straight down" (pic_103): 2 of 6, both the taller child. FRONT61 draws the seat 42
    # ABOVE its rest and 1.12 times as large, the ropes shorter than they hang at rest; the garden is seen from above (draw.Y_ZERO lies far
    # over the picture's top), where a thing that comes nearer goes DOWN the picture as it grows. "B": the seat FWD66["dy"] below its rest
    # at the same size, so that the ropes are longer than they could hang inside the frame and spread to the seat's ends, the child's feet
    # come just below the line of the frame's feet, and the shadow lies FWD66["shade"] in front of that line with a gap up to the feet;
    # the short lines stay under the seat's ends; the seat is a plain board (its underside, which showed for a seat seen from below, is
    # gone). The frame, its place and the ground it keeps clear (settings.swing_frame) are as they were. "O": v0.65's (forward61).
    # NOT BENCHED, and the worker who drew it would leave the default at "O": in v0.65's six pictures built again it looks like a seat
    # that hangs low on long ropes, not like one that has come forward, and its shadow lies under the filler can that stands in front
    # of the swing in three of the six. Two more tries by TPDB_SWINGFWD66_P: dy -70 (higher still: the taller child's head on the
    # fence's boards, five things of picture 81 moved) and dy 62 with shade 100 (the feet below the frame's feet: the seat's ends
    # touch the frame's inner legs, the filler can of picture 81 is not placed). The frame is drawn flat, both feet of each A on one
    # line, so the picture has no ground line to set the seat against; what is left is the cast's pose (`sit_swing`: the shins out
    # toward the viewer with the soles showing, the trunk back on straight arms), which this package did not touch.
    FWD66 = dict(k=150, dy=30, shade=62)
    FWD66.update(__import__("json").loads(__import__("os").environ.get("TPDB_SWINGFWD66_P", "{}")))

    def forward66(self, ep, A):
        sc = self.sc
        (t1, t2) = A["rope_top"]
        lt, rt = (t1, t2) if t1[0] < t2[0] else (t2, t1)
        cx, sy = (lt[0] + rt[0]) / 2, A["seat"][1] + self.FWD66["dy"]
        k = sz(A["depth"] + self.FWD66["k"]) / sz(A["depth"])
        for mirror in (False, True):
            p = sc.placed(self.vp, 0, 0, mirror, depth_y=A["depth"] + self.FWD66["k"], eid=ep)
            p.move_anchor_to("seat", (cx, sy - 4 * k))
            p.z = A["depth"] + 1
            if sc.fits(p.bbox(), limit=0.15):
                sc.assets[ep] = p
                break
        else:
            return False
        sc.S.elements = [e for e in sc.S.elements if e["id"] != "swing_seat"]
        sc.legib_ok.add(("swing", ep))
        left, right = sorted([p.anchor("rope_L"), p.anchor("rope_R")])
        hw, se = 42 * k, 40 * k
        ropes = D.line(lt[0], lt[1], left[0], left[1], D.OUT, 4) + D.line(left[0], left[1], cx - se, sy, D.OUT, 4.6)
        ropes += D.line(rt[0], rt[1], right[0], right[1], D.OUT, 4) + D.line(right[0], right[1], cx + se, sy, D.OUT, 4.6)
        seat = D.rect(cx - hw, sy - 4, 2 * hw, 13 * k, C["red"], 3)
        for sg in (-1, 1):
            for x0, y0, x1, y1 in ((hw - 5, 27, hw - 10, 64), (hw - 19, 32, hw - 23, 58)):
                seat += D.line(cx + sg * x0, sy + y0, cx + sg * x1, sy + y1, D.OUT, 2.6).replace("/>", ' stroke-opacity="0.7"/>')
        gy = A["depth"] + self.FWD66["shade"]
        shade = f'<ellipse cx="{cx:.1f}" cy="{gy:.1f}" rx="{hw * 1.05:.1f}" ry="{hw * 0.24:.1f}" fill="{D.OUT}" fill-opacity="0.16"/>'
        sc.svg(ep + "_shade", "Shadow under the swing", shade, A["depth"] - 3, (cx - hw * 1.05, gy - hw * 0.24, cx + hw * 1.05, gy + hw * 0.24), "background")
        sc.svg(sc.eid("swingseat"), "Swing seat and ropes", ropes + seat, A["depth"] + 0.5, (cx - hw - 25, lt[1], cx + hw + 25, sy + 13 * k + 2), "setting")
        self.act(self.p, "on the swing", ["on the swing", "swinging", "playing on the swing", "sitting on a swing"], "swing", [ep])
        return True

    def side61(self, ep, A):
        sc = self.sc
        from .settings import swing_frame
        d_ = -1                                # away from the path
        tilt = self.SIDE61_TILT
        pivot = (A["seat"][0], 472)
        R0 = A["seat"][1] - pivot[1]
        a_ = math.radians(tilt * d_)
        ux, uy = math.cos(a_), -math.sin(a_)   # along the seat, the way the child's thighs run (to the right in the picture)
        nx, ny = math.sin(a_), math.cos(a_)    # down the ropes, from the beam
        bx, by = pivot[0] + R0 * nx, pivot[1] + R0 * ny          # the middle of the seat's top
        p = sc.placed(self.vp, 0, 0, sc.mirror_for(self.vp, d_), depth_y=A["depth"] - 1, eid=ep)
        s = sz(A["depth"])
        # the seat board lies under the thighs, its middle under the hands, which hold the ropes
        ax, ay = p.anchor("seat")
        hx = (p.anchor("rope_L")[0] + p.anchor("rope_R")[0]) / 2
        under = _under50(sc.lib, p, p.v)
        off = hx - ax                          # (before the figure is turned) how far ahead of its seat anchor the hands are
        tx, ty = bx - off * ux - under * nx, by - off * uy - under * ny
        p.move_anchor_to("seat", (tx, ty))
        p.rot = (-tilt * d_, tx, ty)
        if not sc.fits(p.bbox(), limit=0.15):
            return False
        sw, sbb, sbl = swing_frame(-55, side=True)
        box = (min(sbb[0], p.bbox()[0] - self.SIDE61_AHEAD) - 4, sbb[1], sbb[2], sbb[3])
        if not sc.fits(box, ignore=(ep,), limit=0.02):
            return False
        sc.assets[ep] = p
        for e in sc.S.elements:
            if e["id"] == "swing":
                # (behind the child, who hides part of the far A; the near A stands clear of the child and of the ropes)
                e["svg"], e["bbox"], e["z"] = sw, sbb, A["depth"] - 4
        sc.S.blocked.append((min(sbl[0], p.bbox()[0] - self.SIDE61_AHEAD), sbl[1], sbl[2], sbl[3]))
        sc.S.elements = [e for e in sc.S.elements if e["id"] != "swing_seat"]
        sc.legib_ok.add(("swing", ep))
        hl, hr = sorted([p.anchor("rope_L"), p.anchor("rope_R")])
        near = p.anchor("rope_R") if not p.mirror else p.anchor("rope_L")
        far = p.anchor("rope_L") if not p.mirror else p.anchor("rope_R")
        hw = 20 * s
        ex0, ex1 = (bx - hw * ux, by - hw * uy), (bx + hw * ux, by + hw * uy)
        # the far rope, the near rope down to the near hand, and the board, all behind the child; the near rope from the hand on, in front
        back = D.line(pivot[0] + 7, pivot[1] - 4, far[0], far[1], D.OUT, 4) + D.line(far[0], far[1], bx + 4, by, D.OUT, 4)
        back += D.line(pivot[0] - 7, pivot[1] + 4, near[0], near[1], D.OUT, 4)
        ang = math.degrees(math.atan2(uy, ux))
        mx, my = bx + 5 * nx, by + 5 * ny
        back += f'<g transform="rotate({ang:.2f} {mx:.2f} {my:.2f})">' + D.rect(mx - hw, my - 5.5, 2 * hw, 12, C["red"], 3) + '</g>'
        front = D.line(near[0], near[1], bx - 2, by + 4, D.OUT, 4)
        arcs = ""                              # (behind the frame: the seat came through it)
        for dr, b0, b1 in ((2, tilt - 27, tilt - 10), (-18, tilt - 24, tilt - 11)):
            R_ = R0 + dr
            pts_ = [(pivot[0] + d_ * R_ * math.sin(math.radians(b)), pivot[1] + R_ * math.cos(math.radians(b))) for b in (b0, (b0 + b1) / 2, b1)]
            arcs += f'<path d="M {D.P(*pts_[0])} Q {D.P(*pts_[1])} {D.P(*pts_[2])}" fill="none" stroke="{D.OUT}" stroke-width="2.6" stroke-linecap="round" stroke-opacity="0.7"/>'
        xs = [pivot[0] - 9, pivot[0] + 9, ex0[0], ex1[0], hl[0], hr[0]]
        bb = (min(xs) - 4, pivot[1] - 6, max(xs) + 4, max(ex0[1], ex1[1]) + 14)
        sc.svg(sc.eid("swingseat"), "Swing seat and ropes", back, A["depth"] - 2, bb, "setting")
        sc.svg(ep + "_rope", "The near rope, in front of the child", front, A["depth"] + 0.6, bb, "background")
        sc.svg(ep + "_arcs", "Motion lines behind the swing", arcs, A["depth"] - 5, (pivot[0] - 0.5 * R0, pivot[1] + 0.7 * R0, pivot[0], pivot[1] + R0 + 4), "background")
        self.act(self.p, "on the swing", ["on the swing", "swinging", "playing on the swing", "sitting on a swing"], "swing", [ep])
        return True

    # v0.67 (vision/flaws_v066.md R4; the scene's switch SWINGSIDE of sw67): "the girl appears roughly still but motion lines suggest movement"
    # (v066 pic_02), "the swing could be read as moving or simply hanging still" (pic_81). From the front a swing's ropes cannot lean; from
    # its side they do. "B": the swing from its side. The frame is ONE plain A seen from its end (settings.swing_end67), SIDE67["ax"] to the
    # house's side of the old frame's middle (its foot there 29 beyond where the old frame's stood). The child in profile is swung
    # SIDE67["tilt"] degrees out, toward the path and beyond the A's leg, so that neither the child nor the rope crosses the frame; the
    # taller child's feet end 20 short of the path's edge (with the A 43 from the middle its shoes lay on that line). ONE rope shows
    # (the far one lies behind it), from the beam's end through both hands to the board under the thighs. The short arcs of
    # SIDE67["arcs"] (how far from the rope's length, and from how many degrees behind the rope to how many) trail the seat and the
    # child's back on the side they came from, in the air between the child and the leg, none under the frame.
    # SIDE67["rope"]: how much longer the rope is than the standing swing's, so that the taller child's head comes clear below the
    # fence's foot (with the standing swing's length its hair lay along that line). SIDE67["ahead"]: the room ahead of the child's
    # feet that nobody else may stand in or reach into (the frame's box when it is placed, the ground, and the air for whoever comes
    # later; v0.61's "C" had 60 and the ground only). It lies over the path's near side.
    # "C": the same drawing turned round: the A SIDE67["axc"] to the path's side of the old frame's middle (its foot there where the old
    # frame's stood) and the child swung out away from the path, over the lawn, where the lawn's bench and the child of a kite in the
    # tree stand.
    # "O": v0.66's (forward61). side61, above, is v0.61's "C" and stays as it was (a near and a far A with a short beam between them: 6
    # of its 8 readers found that frame odd, 7 the child close to its legs or hard to place against them).
    # NOT TAKEN (v0.67's test, vision/isolation_v067.md): "B" ended the doubt whether the swing moves (8 of 24 readings, then 0; "high"
    # said in 22), but its frame was called odd or incomplete in 23 of 24 ("no crossbar" in 21) and its single rope in 23. The default is
    # "O". "C" was not tested.
    SIDE67 = dict(tilt=36, rope=25, ax=72, axc=43, ahead=100, arcs=((5, 6.5, 14.5), (-30, 9, 15.5), (-64, 11, 16)))
    SIDE67.update(__import__("json").loads(__import__("os").environ.get("TPDB_SWINGSIDE67_P", "{}")))

    def side67(self, ep, A):
        sc = self.sc
        from .settings import swing_end67
        P_ = self.SIDE67
        d_ = -1 if SCN.sw67("SWINGSIDE") == "C" else 1          # "B": the child swung out toward the path; "C": away from it
        tilt = P_["tilt"]
        pivot = (A["seat"][0] - d_ * P_["axc" if d_ < 0 else "ax"], 472)
        R0 = A["seat"][1] - pivot[1] + P_["rope"]
        a_ = math.radians(tilt * d_)
        ux, uy = math.cos(a_), -math.sin(a_)   # along the seat board, from its front end to its back end
        nx, ny = math.sin(a_), math.cos(a_)    # down the rope, from the beam
        bx, by = pivot[0] + R0 * nx, pivot[1] + R0 * ny          # the middle of the board's top
        p = sc.placed(self.vp, 0, 0, sc.mirror_for(self.vp, d_), depth_y=A["depth"] - 1, eid=ep)
        s = sz(A["depth"])
        # the board lies under the thighs, its middle under the hands; the figure is turned with the rope, so both hands lie on the rope's line
        ax, ay = p.anchor("seat")
        hx = (p.anchor("rope_L")[0] + p.anchor("rope_R")[0]) / 2
        under = _under50(sc.lib, p, p.v)
        off = hx - ax                          # (before the figure is turned) how far ahead of its seat anchor the hands are
        tx, ty = bx - off * ux - under * nx, by - off * uy - under * ny
        p.move_anchor_to("seat", (tx, ty))
        p.rot = (-tilt * d_, tx, ty)
        if not sc.fits(p.bbox(), limit=0.15):
            return False
        sw, sbb, sbl = swing_end67(pivot[0])
        pb = p.bbox()
        fx0, fx1 = (pb[0] - P_["ahead"], pb[0] + 10) if d_ < 0 else (pb[2] - 10, pb[2] + P_["ahead"])      # the room ahead of the feet, across
        box = (min(fx0 - 4, sbb[0]), sbb[1], max(fx1 + 4, sbb[2]), sbb[3])
        if not sc.fits(box, ignore=(ep,), limit=0.02):
            return False
        sc.assets[ep] = p
        for e in sc.S.elements:
            if e["id"] == "swing":
                e["svg"], e["bbox"] = sw, sbb
        sc.S.blocked.append((min(sbl[0], fx0), sbl[1], max(sbl[2], fx1), sbl[3]))
        # nor may anybody placed later reach into the air ahead of the child's feet, from nearer ground (a kicker's head, in picture 81)
        sc.airzones.append((fx0, pb[1] - 20, fx1, pb[3] + 30))
        sc.S.elements = [e for e in sc.S.elements if e["id"] != "swing_seat"]
        sc.legib_ok.add(("swing", ep))
        near = p.anchor("rope_R") if not p.mirror else p.anchor("rope_L")
        hw = 20 * s
        # behind the child: the rope from the beam down to the board, and the board; in front: the rope from the near hand on down
        back = D.line(pivot[0], pivot[1], bx, by, D.OUT, 4.4)
        ang = math.degrees(math.atan2(uy, ux))
        mx, my = bx + 5 * nx, by + 5 * ny
        back += f'<g transform="rotate({ang:.2f} {mx:.2f} {my:.2f})">' + D.rect(mx - hw, my - 5.5, 2 * hw, 12, C["red"], 3) + '</g>'
        front = D.line(near[0], near[1], bx, by + 1, D.OUT, 4.4)
        arcs, axs, ays = "", [], []
        for dr, b0, b1 in P_["arcs"]:
            R_ = R0 + dr
            pts_ = [(pivot[0] + d_ * R_ * math.sin(math.radians(tilt - b0 - (b1 - b0) * i / 6)), pivot[1] + R_ * math.cos(math.radians(tilt - b0 - (b1 - b0) * i / 6)))
                    for i in range(7)]
            arcs += (f'<path d="{D.poly_d(pts_)}" fill="none" stroke="{D.OUT}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" '
                     f'stroke-opacity="0.7"/>')
            axs += [q[0] for q in pts_]
            ays += [q[1] for q in pts_]
        xs = [pivot[0], bx - hw, bx + hw, near[0]]
        bb = (min(xs) - 6, pivot[1] - 6, max(xs) + 6, by + hw * abs(uy) + 14)
        sc.svg(sc.eid("swingseat"), "Swing seat and ropes", back, A["depth"] - 2, bb, "setting")
        sc.svg(ep + "_rope", "The rope from the near hand down, in front of the child", front, A["depth"] + 0.6, bb, "background")
        if arcs:
            sc.svg(ep + "_arcs", "Motion lines behind the swing", arcs, A["depth"] - 5, (min(axs) - 2, min(ays) - 2, max(axs) + 2, max(ays) + 2), "background")
        self.act(self.p, "on the swing", ["on the swing", "swinging", "playing on the swing", "sitting on a swing"], "swing", [ep])
        return True

    # v0.68 (vision/flaws_v067.md R10; the scene's switch SWINGOUT of sw68): "the swing hangs straight down, so it could read either as swinging
    # gently or as just sitting still" (v067 pic_106); its shadow "a little below and in front of the swing, which looks fine but slightly
    # detached" (pic_84). From the front the ropes cannot lean (v0.61 "B", which is forward61, and v0.66 FWD66); from the side they do, but the
    # frame seen from its end was not taken for a swing's frame (v0.61 side61; v0.67 side67: "no crossbar" 21 of 24, one rope 23 of 24).
    # "B": the garden's frame turned three-quarters (settings.swing_turned68: the top bar and both A-ends show, the far end higher), and the
    # child three-quarters too (sit_swing at yaw 45, bind), swung OUT68["swing"] degrees forward about the bar, toward the path's side
    # (OUT68["side"] 1; -1 the lawn's) and the viewer, so that both ropes lean from the bar. Each rope runs from the bar to a hand and on to its end of the seat; the far rope and
    # the seat are behind the child, the near rope from the hand down in front. The short arcs of OUT68["arcs"] (how far from the rope's
    # length, from how many degrees behind the rope to how many) trail the seat back toward where it hangs at rest. NO SHADOW: the ground
    # under a seat swung up lies well below it and ahead, which is where v0.67's lay ("well below the seat and slightly offset", "detached":
    # 5 of 24 readings, the shadow spoken of in 11); v0.67's side view had none, and none of its 24 readings missed it or had the child float.
    # OUT68["cx"]: the bar's middle, across, from the standing seat's; OUT68["rope"]: how much longer the rope is than the standing swing's.
    # Nobody placed later stands in the air the child swings through (OUT68["ahead"], ["below"]: how far ahead of the child and below the seat).
    # "C": v0.67's swing (forward61) with no shadow, so that the shadow can be read on its own.
    # "O": v0.67's (forward61).
    OUT68 = dict(side=1, swing=45, cx=0, rope=0, half=24, thick=7, wide=9, ahead=60, below=60, arcs=((6, 6, 22), (-24, 8, 20)))
    OUT68.update(__import__("json").loads(__import__("os").environ.get("TPDB_SWINGOUT68_P", "{}")))

    def out68(self, ep, A):
        sc = self.sc
        from .settings import swing_turned68, TURN68
        P_ = self.OUT68
        side = P_["side"]                      # forward: -1 away from the path, over the lawn; 1 toward it
        gx = A["seat"][0] + P_["cx"]
        # (the nearest foot on the standing frame's feet line, the bar's middle where the standing frame's bar is)
        far, near_a, fbox, fbl, proj, b, f, gy, H = swing_turned68(gx, A["depth"] - 1, A["rope_top"][0][1] - 6, side)
        R = A["seat"][1] - A["rope_top"][0][1] + P_["rope"]
        al = math.radians(P_["swing"])
        ca, sa = math.cos(al), math.sin(al)

        def at(c, h_=0.0, w_=0.0, d_=0.0):
            # a point of the swung swing: c along the bar from its middle, h_ up the rope from the seat's top, w_ along the seat's front
            u_, v_, z_ = R * sa * f[0], R * sa * f[1], H - R * ca
            u_, v_ = u_ + c * b[0], v_ + c * b[1]
            u_, v_, z_ = u_ - h_ * sa * f[0], v_ - h_ * sa * f[1], z_ + h_ * ca
            u_, v_, z_ = u_ + w_ * ca * f[0], v_ + w_ * ca * f[1], z_ + w_ * sa
            return proj(u_, v_, z_)
        S, T = at(0), proj(0, 0, H)
        L_ = math.hypot(S[0] - T[0], S[1] - T[1])
        nx, ny = (S[0] - T[0]) / L_, (S[1] - T[1]) / L_           # down the ropes, in the picture
        lean = math.degrees(math.atan2(T[0] - S[0], S[1] - T[1]))
        p = sc.placed(self.vp, 0, 0, sc.mirror_for(self.vp, side), depth_y=gy + TURN68["dv"] * R * sa * f[1], eid=ep)
        under = _under50(sc.lib, p, p.v)
        tx, ty = S[0] - under * nx, S[1] - under * ny
        p.move_anchor_to("seat", (tx, ty))
        p.rot = (lean, tx, ty)
        p.z = A["depth"] + 1
        if not sc.fits(p.bbox(), limit=0.15) or not sc.fits(fbox, ignore=(ep,), limit=0.02):
            return False
        sc.assets[ep] = p
        for e in sc.S.elements:
            if e["id"] == "swing":
                e["svg"], e["bbox"] = far + near_a, fbox
        sc.S.blocked.append(fbl)
        # nobody placed later may stand or reach into the air the child swings through, ahead of the feet and below the seat (in a first
        # try a digger's head stood just under the seat, picture 106)
        pb = p.bbox()
        ax0, ax1 = (pb[0] - P_["ahead"], pb[2] + 10) if side < 0 else (pb[0] - 10, pb[2] + P_["ahead"])
        sc.airzones.append((ax0, pb[1] - 20, ax1, max(pb[3], S[1]) + P_["below"]))
        sc.S.elements = [e for e in sc.S.elements if e["id"] != "swing_seat"]
        sc.legib_ok.add(("swing", ep))
        hands = sorted(((p.m["anchors"][k]["depth_m"], p.pt(p.m["anchors"][k]["px"])) for k in ("rope_L", "rope_R")), key=lambda q: q[0])
        hn, hf = hands[0][1], hands[1][1]       # the near hand, the far hand
        # each rope straight through its hand along the swing's lean, from the bar's line down to the seat; the seat a board along the
        # line of the hands (the figure is turned in the picture, so its hips lie along that line, not along the bar's own slope)
        ux_, uy_ = hn[0] - hf[0], hn[1] - hf[1]
        ul_ = math.hypot(ux_, uy_)
        ux_, uy_ = ux_ / ul_, uy_ / ul_

        def meet(p0, d0, p1, d1):
            den = d0[0] * d1[1] - d0[1] * d1[0]
            t_ = ((p1[0] - p0[0]) * d1[1] - (p1[1] - p0[1]) * d1[0]) / den
            return (p0[0] + t_ * d0[0], p0[1] + t_ * d0[1])
        bar_d = (b[0], TURN68["dv"] * b[1])
        tn, tf = meet(hn, (nx, ny), T, bar_d), meet(hf, (nx, ny), T, bar_d)
        o_, th, w_ = P_["half"], P_["thick"], P_["wide"]
        e0, e1 = (S[0] - o_ * ux_, S[1] - o_ * uy_), (S[0] + o_ * ux_, S[1] + o_ * uy_)
        sf, sn = e0, e1                         # (the ropes run on from the hands to the board's ends)
        a_ = math.radians(lean)                 # the way the thighs run, forward, turned with the child
        tx_, ty_ = side * math.cos(a_), side * math.sin(a_)
        pts_ = sorted((q[0] + g * w_ * tx_ + k * th * nx, q[1] + g * w_ * ty_ + k * th * ny) for q in (e0, e1) for g in (-1, 1) for k in (0, 1))
        hull = []
        for run in (pts_, pts_[::-1]):         # (the board's outline: the hull of its eight corners, lower then upper chain)
            ch = []
            for q in run:
                while len(ch) >= 2 and (ch[-1][0] - ch[-2][0]) * (q[1] - ch[-2][1]) - (ch[-1][1] - ch[-2][1]) * (q[0] - ch[-2][0]) <= 0:
                    ch.pop()
                ch.append(q)
            hull += ch[:-1]
        top_ = [(q[0] + g * w_ * tx_, q[1] + g * w_ * ty_) for q, g in ((e0, -1), (e1, -1), (e1, 1), (e0, 1))]
        seat = D.poly(hull, C["red"], D.OW * 0.8) + D.poly(top_, C["red"], D.OW * 0.6)
        back = D.line(tf[0], tf[1], hf[0], hf[1], D.OUT, 4) + D.line(hf[0], hf[1], sf[0], sf[1], D.OUT, 4)
        back += D.line(tn[0], tn[1], hn[0], hn[1], D.OUT, 4) + seat
        front = D.line(hn[0], hn[1], sn[0], sn[1], D.OUT, 4)
        arcs, axs, ays = "", [], []
        for dr, b0, b1 in P_["arcs"]:
            Rr = R + dr
            pts_ = [proj(Rr * math.sin(math.radians(a_)) * f[0], Rr * math.sin(math.radians(a_)) * f[1], H - Rr * math.cos(math.radians(a_)))
                    for a_ in (P_["swing"] - b0 - (b1 - b0) * i / 6 for i in range(7))]
            arcs += (f'<path d="{D.poly_d(pts_)}" fill="none" stroke="{D.OUT}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" '
                     f'stroke-opacity="0.7"/>')
            axs += [q[0] for q in pts_]
            ays += [q[1] for q in pts_]
        xs = [tn[0], tf[0], hn[0], hf[0]] + [q[0] for q in hull]
        ys = [tn[1], tf[1], hn[1], hf[1]] + [q[1] for q in hull]
        bb = (min(xs) - 4, min(ys) - 4, max(xs) + 4, max(ys) + 4)
        sc.svg(sc.eid("swingseat"), "Swing seat and ropes", back, A["depth"] + 0.5, bb, "setting")
        sc.svg(ep + "_rope", "The near rope from the hand down, in front of the child", front, A["depth"] + 1.5, bb, "background")
        sc.svg(ep + "_arcs", "Motion lines behind the swing", arcs, A["depth"] + 0.4, (min(axs) - 2, min(ays) - 2, max(axs) + 2, max(ays) + 2), "background")
        self.act(self.p, "on the swing", ["on the swing", "swinging", "playing on the swing", "sitting on a swing"], "swing", [ep])
        return True

    def place(self):
        sc = self.sc
        A = sc.S.anchors["swing"]
        ep = sc.eid("swinger")
        if SCN.sw68("SWINGOUT") == "B":
            return self.out68(ep, A)            # v0.68 (SWINGOUT): see OUT68
        if SCN.sw68("SWINGOUT") == "C":
            # v0.68 (SWINGOUT "C"): v0.67's swing with no shadow (see OUT68)
            if not (SCN.sw61("SWING") == "B" and SCN.sw67("SWINGSIDE") == "O" and SCN.sw66("SWINGFWD") == "O"):
                raise ValueError("SWINGOUT C mends v0.67's own swing (forward61) only")
            ok = self.forward61(ep, A)
            if ok:
                sc.svgs.pop(ep + "_shade", None)
            return ok
        if SCN.sw67("SWINGSIDE") != "O":
            return self.side67(ep, A)           # v0.67 (SWINGSIDE): see SIDE67
        if SCN.sw70("SWINGSHADE") == "B" and SCN.sw61("SWING") == "B" and SCN.sw66("SWINGFWD") == "O":
            # v0.70 (the scene's switch SWINGSHADE of sw70; vision/flaws_v069.md R4): v0.69's swing (forward61) with no shadow. Its shadow lies
            # "well below the seat and slightly offset" (v0.67's test), "a little lower than expected" (v0.69's picture 118), "detached"; in v0.68's
            # test 5 of 18 readings called it so. v0.68's SWINGOUT "C" drew this and it was never read. "O": v0.69's (forward61, with the shadow)
            ok = self.forward61(ep, A)
            if ok:
                sc.svgs.pop(ep + "_shade", None)
            return ok
        if SCN.sw61("SWING") == "B" and SCN.sw66("SWINGFWD") != "O":
            return self.forward66(ep, A)        # v0.66 (SWINGFWD): see FWD66
        if SCN.sw61("SWING") in ("B", "C"):
            return (self.forward61 if SCN.sw61("SWING") == "B" else self.side61)(ep, A)
        sx, sy = A["seat"]
        tilt = {"S": 8, "T": 12}.get(D.SWING35, 0) if SCN.PLACEMENT_REV >= 33 else 0
        if tilt:
            # revision 33: the seat swung out about the beam, the ropes and the child with it, the motion arcs trailing back
            # toward the bottom of the swing ("The swing ropes hang straight down (at rest) even though motion lines suggest movement");
            # away from the path, where the frame is widened for it
            d_ = -1
            (t1, t2) = A["rope_top"]
            pivot = ((t1[0] + t2[0]) / 2, t1[1])
            R0 = sy - pivot[1]
            a_ = math.radians(tilt * d_)
            sx, sy = pivot[0] + R0 * math.sin(a_), pivot[1] + R0 * math.cos(a_)
        for mirror in (False, True):
            p = sc.placed(self.vp, 0, 0, mirror, depth_y=A["depth"] - 1, eid=ep)
            p.move_anchor_to("seat", (sx, sy - 4))
            if tilt:
                p.rot = (-tilt * d_, sx, sy)
            if sc.fits(p.bbox(), limit=0.15):
                sc.assets[ep] = p
                break
        else:
            return False
        if tilt:
            return self.swung(p, ep, A, sx, sy, tilt, d_, pivot, R0)
        sc.S.elements = [e for e in sc.S.elements if e["id"] != "swing_seat"]
        sc.legib_ok.add(("swing", ep))
        (t1, t2) = A["rope_top"]
        rl, rr = p.anchor("rope_L"), p.anchor("rope_R")
        left, right = sorted([rl, rr])
        # (revision 13: from the hands down to the ends of the seat, outside the hips, so the ropes show running on down to
        # the seat: tucked behind the child, they seemed to stop at the hands and the seat "looks unattached")
        se = 40 if SCN.PLACEMENT_REV >= 13 else 30
        ropes = D.line(t1[0], t1[1], left[0], left[1], D.OUT, 4) + D.line(left[0], left[1], sx - se, sy, D.OUT, 4)
        ropes += D.line(t2[0], t2[1], right[0], right[1], D.OUT, 4) + D.line(right[0], right[1], sx + se, sy, D.OUT, 4)
        seat = D.rect(sx - 42, sy - 4, 84, 13, C["red"], 3)
        if SCN.PLACEMENT_REV >= 9:
            # revision 9: two motion arcs behind the seat, along the swing's path (a still, straight swing
            # "doesn't seem to be swinging")
            d_ = sc.rng.choice([1, -1])
            pivot = ((t1[0] + t2[0]) / 2, t1[1])
            R0 = sy - pivot[1]
            for k_, (dr, a0, a1) in enumerate(((0, 9, 20), (-16, 10, 18))):
                R_ = R0 + dr
                pts_ = [(pivot[0] + d_ * R_ * math.sin(math.radians(a)), pivot[1] + R_ * math.cos(math.radians(a))) for a in (a0, (a0 + a1) / 2, a1)]
                seat += f'<path d="M {D.P(*pts_[0])} Q {D.P(*pts_[1])} {D.P(*pts_[2])}" fill="none" stroke="{D.OUT}" stroke-width="2.6" stroke-linecap="round" stroke-opacity="0.7"/>'
        sc.svg(sc.eid("swingseat"), "Swing seat and ropes", ropes + seat, A["depth"] - 2, (sx - 45, t1[1], sx + 45, sy + 10), "setting")
        self.act(self.p, "on the swing", ["on the swing", "swinging", "playing on the swing", "sitting on a swing"], "swing", [ep])
        return True

    def swung(self, p, ep, A, sx, sy, tilt, d_, pivot, R0):
        """Revision 33: the seat, its ropes and the child swung out `tilt` degrees to side d_, and the frame widened on that side."""
        sc = self.sc
        from .settings import swing_frame
        w_ = 56
        sw, sbb, sbl = swing_frame(-55, w_)
        if not sc.fits((sbb[0] - 4, sbb[1], sbb[0] + w_ + 90, sbb[3]), ignore=(ep,), limit=0.02):
            return False
        for e in sc.S.elements:
            if e["id"] == "swing":
                e["svg"], e["bbox"] = sw, sbb
        sc.S.blocked.append(sbl)
        sc.S.elements = [e for e in sc.S.elements if e["id"] != "swing_seat"]
        sc.legib_ok.add(("swing", ep))
        (t1, t2) = A["rope_top"]
        a_ = math.radians(tilt * d_)
        ca, sa = math.cos(a_), math.sin(a_)
        ux, uy = ca, -sa                       # along the seat, turned with the ropes
        rl, rr = p.anchor("rope_L"), p.anchor("rope_R")
        left, right = sorted([rl, rr])
        se = 40
        el_, er_ = (sx - se * ux, sy - se * uy), (sx + se * ux, sy + se * uy)
        lt, rt = (t1, t2) if t1[0] < t2[0] else (t2, t1)
        ropes = D.line(lt[0], lt[1], left[0], left[1], D.OUT, 4) + D.line(left[0], left[1], el_[0], el_[1], D.OUT, 4)
        ropes += D.line(rt[0], rt[1], right[0], right[1], D.OUT, 4) + D.line(right[0], right[1], er_[0], er_[1], D.OUT, 4)
        seat = f'<g transform="rotate({-tilt * d_:.2f} {sx:.2f} {sy:.2f})">' + D.rect(sx - 42, sy - 4, 84, 13, C["red"], 3) + '</g>'
        # the motion arcs trail the seat back toward the bottom of its swing
        for dr, b0, b1 in ((0, tilt - 21, tilt - 10), (-16, tilt - 19, tilt - 11)):
            R_ = R0 + dr
            pts_ = [(pivot[0] + d_ * R_ * math.sin(math.radians(b)), pivot[1] + R_ * math.cos(math.radians(b))) for b in (b0, (b0 + b1) / 2, b1)]
            seat += f'<path d="M {D.P(*pts_[0])} Q {D.P(*pts_[1])} {D.P(*pts_[2])}" fill="none" stroke="{D.OUT}" stroke-width="2.6" stroke-linecap="round" stroke-opacity="0.7"/>'
        xs = [lt[0], rt[0], el_[0], er_[0], sx - 46, sx + 46] + [pivot[0] + d_ * R0 * math.sin(math.radians(tilt - 21))]
        sc.svg(sc.eid("swingseat"), "Swing seat and ropes", ropes + seat, A["depth"] - 2, (min(xs) - 4, t1[1], max(xs) + 4, max(el_[1], er_[1]) + 14), "setting")
        self.act(self.p, "on the swing", ["on the swing", "swinging", "playing on the swing", "sitting on a swing"], "swing", [ep])
        return True


# v0.38 (revision 36, vision/flaws_v037.md R1): a basket of washing on the grass at the hanger's feet. Three screens (v0.30, v0.31, v0.37) had a reader
# who could not tell her hanging the washing out from taking it in, and the readers say what is missing: "there is no laundry basket to show which".
# The basket is the garden's filler basket (draw.laundry_basket), which the readers of v0.23 to v0.35 named at once ("Laundry basket with blue, white
# and pink clothes"). By the bench (vision/isolation_v038.md): "O" none (v0.37), "B" the basket, "W" the basket and the shirt dripping; round 2:
# "C" as "W" with the bundles drawn as cloth and the first drop forming on the hem, "D" the drops and no basket. "C" won: with no basket three
# readers of three were unsure which way the shirt went, with the basket alone two of three ("The full basket fits either reading"), and with
# the drops all six who saw them leaned to hanging out; the cloth took the bundles from "balls or cushions" (three of three) to one "hat or a ball",
# and one reader of "C" had no doubt left ("a laundry basket of clothes still to be hung").
BASKET38 = "C"


# v0.64 (the scene's switch LINECLEAR; vision/flaws_v063.md R2: "she is close enough that it could look like she is partly behind it", a raker
# 12 units from a post; "the ball sits right at the foot of the left washing-line post"): how far the box of a figure of another event keeps
# from each post of the washing line over the post's height, and how far a thrown ball's disc keeps from a post and from its foot
LINE64_GAP = float(__import__("os").environ.get("TPDB_LINE64_GAP", "36"))
LINE64_BALL = 14.0
LINE64_LEVEL = 20.0     # a figure whose ground line is this far or more below the posts' feet stands in front of the line, and the rule leaves it


def _posts_clear64(sc, box, gap=LINE64_GAP, under=0.0, feet=None):
    """v0.64 (LINECLEAR): True when `box` keeps `gap` units clear of each post of the garden's washing line (settings' anchor line_posts64,
    written only when the switch acts) beside the post, over its height and `under` units below its foot. `feet`: a figure's ground line;
    a figure that stands LINE64_LEVEL units or more in front of the posts' feet passes (it is drawn over a post, plainly in front).
    Called by Rake and PlayCatch."""
    A = sc.S.anchors.get("line_posts64")
    if A is None:
        return True
    if feet is not None and feet >= A["y1"] + LINE64_LEVEL:
        return True
    if box[3] <= A["y0"] or box[1] >= A["y1"] + under:
        return True
    return all(box[2] + gap <= x0 or box[0] - gap >= x1 for x0, x1 in A["x"])


class HangLaundry(T):
    id = "hang_laundry"
    settings = ("garden",)
    needs = {"garden": {"clothesline", "laundry"}}
    uses = ("laundry",)
    exclusive = ("clothesline",) + (("calm_laundry",) if SCN.PLACEMENT_REV >= 11 else ())   # nor with the gust
    # v0.31 (revision 29): no washing under storm clouds ("hanging the washing out, or (b) taking it down because of the coming storm")
    sky = "clear" if SCN.PLACEMENT_REV >= 29 else None

    def bind(self):
        sc = self.sc
        # revision 5: a grown-up only (the teenager cannot reach the line without floating off the ground,
        # so a picture that cast him here could never be placed)
        self.p = sc.person(ADULTS if SCN.PLACEMENT_REV >= 5 else GROWN)
        self.vp = sc.need(self.p, "hang_washing", sc.rng.choice(["focused", "content", "neutral"]), 90)

    def place_rev1(self):
        """Placement revision 1 (kept so the first v0.5 records rebuild exactly): the shirt was drawn
        behind the clothesline and the hung clothes, so this almost never passed the occlusion rule."""
        sc = self.sc
        A = sc.S.anchors["clothesline"]
        ep = sc.eid("hanger")
        for x in (860, 820, 880, 840):
            for want in (1, -1):
                p = sc.placed(self.vp, x, A["depth"], sc.mirror_for(self.vp, want), eid=ep)
                hl, hr = p.anchor("hand_L_grip"), p.anchor("hand_R_grip")
                hx = (hl[0] + hr[0]) / 2
                ty = A["fn"](hx) + 8
                p.Y += ty - (hl[1] + hr[1]) / 2
                p.set_depth(A["depth"])
                if p.Y < A["depth"] - 30 or p.Y > A["depth"] + 60 or not sc.fits(p.bbox(), limit=0.2):
                    continue
                sc.assets[ep] = p
                sc.legib_ok |= {("clothesline", ep), ("laundry", ep)}
                hl, hr = p.anchor("hand_L_grip"), p.anchor("hand_R_grip")
                x0, x1 = min(hl[0], hr[0]), max(hl[0], hr[0])
                if x1 - x0 < 46:
                    x0, x1 = x1 - 8, x1 + 50
                yt = A["fn"]((x0 + x1) / 2)
                shirt = D.poly([(x0 - 4, yt), (x1 + 4, yt), (x1 + 18, yt + 24), (x1 + 2, yt + 32), (x1 - 2, yt + 88), (x0 + 2, yt + 88), (x0 - 2, yt + 32), (x0 - 18, yt + 24)], C["white"])
                es = sc.svg(sc.eid("shirt"), "Shirt being pinned up", shirt, p.Y - 1, (x0 - 18, yt, x1 + 18, yt + 88), "scored")
                self.act(self.p, "hanging up laundry", ["hanging laundry", "hanging clothes", "hanging up the washing", "pinning clothes", "clothesline"], "laundry", [ep, es])
                return True
        return False

    @staticmethod
    def _peg61(x, y, s):
        """v0.61 (the scene's switch PEG): a clothes peg as large as the jeans' pegs, its middle at (x, y)."""
        return D.rect(x - 4 * s, y - 10 * s, 8 * s, 19 * s, C["wood_light"], 1, D.OW * 0.6)

    def basket_at(self, p, s):
        """Revision 36: the basket of washing beside the hanger's feet, measured from her drawing: on the side she faces (under the shirt) or
        else behind her heels, between the posts, on the lawn, clear of every scored thing and of others' feet. (Kept from under the dripping
        shirt, it had room only a step further along the line, and the washing and a planter placed 3 of 12 together, where they had placed
        12 of 12: its clothes drip instead, vision/design_tests_v038.md.)"""
        sc = self.sc
        from . import compose as K
        import numpy as np
        m = K.asset_mask(p, False)
        ms = K.MASK_SCALE
        r0, r1 = max(0, int((p.Y - 40 * s) * ms)), min(m.shape[0], int((p.Y + 2) * ms) + 1)
        cols = np.nonzero(m[r0:r1].any(axis=0))[0]
        if not len(cols):
            return None
        fx0, fx1 = cols.min() / ms, (cols.max() + 1) / ms
        hl, hr = p.anchor("hand_L_grip"), p.anchor("hand_R_grip")
        f = 1 if (hl[0] + hr[0]) / 2 >= p.anchor("mouth")[0] else -1
        sb = 0.9 * s
        for side in (f, -f):
            bx = fx1 + 12 * s + 54 * sb if side > 0 else fx0 - 12 * s - 54 * sb
            by = p.Y + 6 * s
            svg, bb = D.laundry_basket(bx, by, sb, cloth=BASKET38 == "C")
            if BASKET38 == "C" and SCN.sw61("PEG") != "O":
                # v0.61 (PEG): a plain drop under the sleeve's cuff, in place of the one flared at its foot
                svg = svg.replace(D.drop(bx - 19 * sb, by - 23.5 * sb, sb, forming=True), D.drop(bx - 19 * sb, by - 13 * sb, sb))
            if bb[0] < 646 or bb[2] > 936:
                continue
            if not all(sc.S.walkable(x_, by) for x_ in (bb[0], bx, bb[2])):
                continue
            if not sc.fits(bb, limit=0.04) or not sc.feet_clear_of(bb):
                continue
            return svg, bb
        return None

    def place(self):
        if SCN.PLACEMENT_REV < 2:
            return self.place_rev1()
        sc = self.sc
        A = sc.S.anchors["clothesline"]
        ep = sc.eid("hanger")
        lo, hi = 790, 936          # free stretch of line: right of the hung clothes, left of the far post

        def pose_at(x, want):
            p = sc.placed(self.vp, x, A["depth"], sc.mirror_for(self.vp, want), eid=ep)
            hl, hr = p.anchor("hand_L_grip"), p.anchor("hand_R_grip")
            p.Y += A["fn"]((hl[0] + hr[0]) / 2) + 8 - (hl[1] + hr[1]) / 2
            p.set_depth(A["depth"])
            hl, hr = p.anchor("hand_L_grip"), p.anchor("hand_R_grip")
            f = 1 if (hl[0] + hr[0]) / 2 >= p.anchor("mouth")[0] else -1
            b = p.bbox()
            s = max(0.7, min(1.3, (b[3] - b[1]) / 260))
            hx = max(hl[0], hr[0]) if f > 0 else min(hl[0], hr[0])
            xn = hx + f * 10 * s
            x0, x1 = sorted((xn, xn + f * 56 * s))
            return p, s, x0, x1

        for c in ((852, 842, 864, 876) + ((888, 900, 830) if SCN.PLACEMENT_REV >= 19 else ())):
            for want in (1, -1):
                # the hands pin the near shoulder of the shirt; the shirt hangs ahead of the person on
                # the free part of the line, clear of the face, the hung clothes and the posts
                p, s, x0, x1 = pose_at(860, want)
                p, s, x0, x1 = pose_at(860 + c - (x0 + x1) / 2, want)
                sl, sh = 18 * s, 88 * s
                b = p.bbox()
                if x0 - sl < lo or x1 + sl > hi or b[0] < 645 or b[2] > (962 if SCN.PLACEMENT_REV >= 19 else 936):
                    # (revision 19: she may stand just past the far post, so that facing back along the line her head is
                    # clear of the clothes already hung)
                    continue
                if p.Y < A["depth"] - 30 or p.Y > A["depth"] + 60 or not sc.fits(b, limit=0.2):
                    continue
                if SCN.PLACEMENT_REV >= 19:
                    # revision 19: her head clear of the clothes already hung (a yellow shirt behind her head "can read as part
                    # of her clothing")
                    lb = next((e["bbox"] for e in sc.S.elements if e["id"] == "laundry" and e.get("bbox")), None)
                    hd = SCN.head_box(p)
                    if lb is not None and min(hd[2], lb[2] + 8) > max(hd[0], lb[0] - 8) and min(hd[3], lb[3] + 8) > max(hd[1], lb[1] - 8):
                        continue
                bk = None
                if SCN.PLACEMENT_REV >= 36 and BASKET38 in ("B", "W", "C"):
                    # revision 36: the basket of washing at her feet (see BASKET38)
                    bk = self.basket_at(p, s)
                    if bk is None:
                        continue
                p.z = A["depth"] + 2          # in front of the line and the hung clothes
                if "z64" in A:
                    # v0.64 (the scene's switch LINECLEAR "B", settings.build_garden): the posts stand behind her feet, and the line and the
                    # clothes lie at the posts' depth (the anchor z64). She is drawn at the depth of her own feet, in front of them; she
                    # stands where she stood
                    p.z = max(p.Y, A["z64"] + 2)
                sc.assets[ep] = p
                yt = A["fn"]((x0 + x1) / 2)
                shirt = D.poly([(x0 - 4 * s, yt), (x1 + 4 * s, yt), (x1 + sl, yt + 24 * s), (x1 + 2 * s, yt + 32 * s), (x1 - 2 * s, yt + sh),
                                (x0 + 2 * s, yt + sh), (x0 - 2 * s, yt + 32 * s), (x0 - sl, yt + 24 * s)], C["white"])
                pegs = "".join(D.rect(x - 2 * s, yt - 4 * s, 4 * s, 9 * s, C["wood_light"], 1, D.OW * 0.6) for x in (x0 + 2 * s, x1 - 2 * s))
                # v0.61 (the scene's switch PEG; vision/flaws_v060.md O18): "O" v0.60's two small pegs, both away from her hands, and the first drop
                # flared at its foot. "B": the pegs as large as the jeans', the near one in the hand at the shirt's shoulder, a third in her raised
                # hand, and the first drop a plain one. "C": as "B" with no peg at the near shoulder, where the hand holds the shirt itself
                peg61 = SCN.sw61("PEG") if SCN.PLACEMENT_REV >= 36 and BASKET38 == "C" else "O"
                if peg61 != "O":
                    hands61 = sorted((p.anchor("hand_L_grip"), p.anchor("hand_R_grip")), key=lambda q: q[1])      # (the raised hand first)
                    f61 = 1 if (x0 + x1) / 2 > p.anchor("mouth")[0] else -1
                    pegs = self._peg61(x1 - 2 * s if f61 > 0 else x0 + 2 * s, yt + 3 * s, s)
                sbb = (x0 - sl, yt - 4 * s, x1 + sl, yt + sh)
                if SCN.PLACEMENT_REV >= 36 and BASKET38 in ("W", "C", "D"):
                    # the shirt dripping, three drops under its hem ("C": the first forming on the hem, the others falling)
                    for k_, t_ in enumerate((0.28, 0.55, 0.8)):
                        dx_, dy_ = x0 + (x1 - x0) * t_, yt + sh + (10, 22, 14)[k_] * s
                        if peg61 != "O" and k_ == 0:
                            pegs += D.drop(dx_, yt + sh + 9 * s, s)
                            continue
                        if BASKET38 == "C" and k_ == 0:
                            hy_ = yt + sh
                            pegs += D.shape(f"M {D.P(dx_ - 3 * s, hy_ - 1 * s)} Q {D.P(dx_ - 1.5 * s, hy_ + 5 * s)} {D.P(dx_ - 4.2 * s, hy_ + 8 * s)} "
                                            f"Q {D.P(dx_, hy_ + 13 * s)} {D.P(dx_ + 4.2 * s, hy_ + 8 * s)} Q {D.P(dx_ + 1.5 * s, hy_ + 5 * s)} {D.P(dx_ + 3 * s, hy_ - 1 * s)} Z",
                                            C["water_light"], D.OW * 0.5)
                            continue
                        pegs += D.shape(f"M {D.P(dx_, dy_ - 6 * s)} Q {D.P(dx_ + 4.5 * s, dy_ + 1 * s)} {D.P(dx_, dy_ + 4 * s)} Q {D.P(dx_ - 4.5 * s, dy_ + 1 * s)} {D.P(dx_, dy_ - 6 * s)} Z",
                                        C["water_light"], D.OW * 0.5)
                    sbb = (sbb[0], sbb[1], sbb[2], yt + sh + 28 * s)
                es = sc.eid("shirt")
                sc.svg(es, "Shirt being pinned up", shirt + pegs, A["depth"] + 1.5, sbb, "scored")
                if "z64" in A:
                    sc.svgs[es]["z"] = A["z64"] + 1.5          # (v0.64, LINECLEAR "B": the shirt at the line's depth, just in front of the hung clothes)
                sc.legib_ok |= {("clothesline", ep), ("laundry", ep), (es, ep)}
                els = [ep, es]
                if peg61 != "O":
                    # the pegs in her hands, drawn in front of them: one on the line at the raised hand ("B" also one at the shirt's near shoulder)
                    ux, uy = hands61[0]
                    # v0.63 (the scene's switch PEG63; vision/flaws_v062.md O2: "the peg by her raised hand holds no clothing", 4 pictures): "B" no
                    # peg at the raised hand, where nothing hangs; the peg at the shirt's near shoulder stays. "O": v0.62's
                    peg63 = SCN.sw63("PEG63")
                    held, pb_ = "", []
                    if peg63 == "O":
                        held = self._peg61(ux, A["fn"](ux) - 9 * s, s)
                        pb_ = [ux]
                    if peg61 != "C":
                        nx_ = x0 if f61 > 0 else x1
                        held += self._peg61(nx_, yt + 3 * s, s)
                        pb_.append(nx_)
                    if pb_:
                        sc.svg(sc.eid("pegs"), "Peg in the hand" if peg63 != "O" else "Pegs in the hands", held, p.z + 0.1,
                               (min(pb_) - 8 * s, yt - 24 * s, max(pb_) + 8 * s, yt + 18 * s), "background")
                if bk is not None:
                    eb = sc.svg(sc.eid("washbasket"), "Basket of washing at her feet", bk[0], bk[1][3], bk[1], "scored")
                    sc.groundthings.append((bk[1], sc.placing))
                    els.append(eb)
                self.act(self.p, "hanging up laundry", ["hanging laundry", "hanging clothes", "hanging up the washing", "pinning clothes", "clothesline"], "laundry", els)
                return True
        return False


# CATCH51 "B" (revision 48; flaws_v050.md R1, play_catch 0.80 and under the gate): the ball a third of the way along its path, clear of the
#   thrower's hand, and behind it three solid lines along the path, as behind a runner; the dashed arc from hand to ball is gone. "O":
#   revision 47's, the ball past the top of its arc at the end of a dashed line from the thrower's hand
#   "C": the ball early as in B, at the end of the dashed line from the thrower's hand (bench round 1: with the three solid lines five
#   readers of six added that the ball might be coming the other way, "the lines are short and ambiguous in direction"; of the dashed
#   arc from the hand none of three did)
#   v0.51: C, on a bench in whole scenes (vision/isolation_v051.md): v0.50's two pictures of a small girl throwing to a woman, each in three
#   arms and each arm read by four fresh readers. As screened (O) the throw was read the right way in 3 readings of 8 and the wrong way in 3;
#   with the trial cast's poses and v0.50's ball (D) in 4 of 8 and 3; with those poses and the ball early (C) in 7 of 8 and none
CATCH51 = __import__("os").environ.get("TPDB_CATCH51S", "C")
CATCH51_REV = 48        # (the whole-scene bench sets 47, to build v0.50's own records again with the switch)
# v0.57 (scene switches ARC and CATCHLINE, PlayCatch.place and PlayCatch._line_clear57; "O" is v0.56's flight and no rule)
ARC57_BOW = float(__import__("os").environ.get("TPDB_ARC57_BOW", "45"))      # how far the flat flight bows above the straight line from hand to hands, in units at scale 1 (v0.56: 150 above the higher hand)
CATCHLINE57_GAP = 10    # how far the ball's disc keeps from the top line of a fence or railing behind the game, in px
CATCHLINE57_CAT = 150   # how far a cat on the fence keeps from every point of the flight, in px
# v0.58 (the scene's switch CATCHRAIL, PlayCatch._rail_clear58; "O" is v0.57's, no rule): how far the ball's disc keeps from the band of each
# rail of the fence or railing behind the game (settings' anchor fence_rails), in px
CATCHRAIL58_GAP = 10


class _Ex53:
    """Revision 49 (templates.JUMP53 "X"): a template's exclusive resources, with "air_game" for the jump and the game of catch, so that the
    planner never draws both. Read when the planner asks, so that revision 48's records keep their plans and a switch set at run time counts."""

    def __init__(self, base):
        self.base = base

    def __get__(self, obj, cls):
        return self.base + (("air_game",) if SCN.PLACEMENT_REV >= 49 and JUMP53 == "X" else ())


class PlayCatch(T):
    id = "play_catch"
    content = 2
    exclusive = _Ex53(())

    def bind(self):
        sc = self.sc
        self.a = sc.person(YOUNG)
        self.b = sc.person(YOUNG + ("adult",))
        if SCN.sw57("CATCHCAST") != "O" and self.b in sc.lib.people(("adult",)):
            # v0.57 (the switch CATCHCAST; vision/isolation_v057.md, the game of catch): the catcher is a child or a teenager, as the
            # thrower is. With the flat flight (ARC) the ball stands halfway between the two, and where the catcher was a grown
            # figure with raised hands, who threw it was asked in 4 readings of 8 ("The ball could be thrown by the child to the
            # woman, or thrown by the woman to the child"); where the catcher was a child, in none of 8. The first draw is kept,
            # so that a game whose catcher was young already is cast as it was.
            sc.fams.discard(self.b)
            self.b = sc.person(YOUNG)
        if SCN.sw57("CATCHCAST") != "O" and self.a in sc.lib.people(("child",)) and self.b in sc.lib.people(("teen",)):
            # (and the taller of the two throws: a teenager who catches a child's throw stands with raised hands over the ball as the
            #  grown catcher did)
            self.a, self.b = self.b, self.a
        self.va = sc.need(self.a, "throw_ball", sc.rng.choice(["happy", "determined", "smile"]), 90)
        self.vb = sc.need(self.b, "catch", sc.rng.choice(["happy", "surprised", "smile"]), 90)

    def _line_clear57(self, pa, pb, bez, t, r):
        """v0.57 (the switch CATCHLINE; vision/flaws_v056.md R1): the ball and the dashes behind it keep off the top line of the fence or
        railing behind the game, and the game keeps away from a cat on the fence. In a garden of v0.56 the ball stood at the fence's top:
        "The ball is near the fence top and slightly overlaps the line of the fence, so it is hard to tell whether it is in front of or
        above the fence", and with the cat above the thrower it could be "a throw at the cat on the fence". The ball's disc is
        CATCHLINE57_GAP units clear of the line; where the hand that throws is under the line (the garden's tall fence) the whole
        flight stays under it; the dashes from the hand to the ball never run along it; and no cat on the fence stands within
        CATCHLINE57_CAT units of any point of the flight (a cat over a game played well below the fence's top is left where it is:
        kept clear of the whole game to both sides, picture 86 of v0.56 placed on none of six seeds)."""
        sc = self.sc
        bx, by = bez(t)
        if "pond" in sc.S.anchors and not sc.setting_clear((bx - r - CATCHLINE57_GAP, by - r - CATCHLINE57_GAP, bx + r + CATCHLINE57_GAP, by + r + CATCHLINE57_GAP), only=("pond",)):
            # (the park's line of this kind is the pond's near rim: revision 14 keeps the flight's own line off the pond, and the flat
            #  flight then ran along the rim with half the ball's disc on the shore, in the first park built with it)
            return False
        A = sc.S.anchors.get("fence_top")
        if A is None:
            return True
        yl = A["y"]
        x0, x1 = A.get("x0", 0) - 60, A.get("x1", D.W) + 60
        fl = [bez(k / 24) for k in range(25)]
        if any(x0 <= qx <= x1 for qx, _ in fl):
            if abs(by - yl) < r + CATCHLINE57_GAP:
                return False
            if fl[0][1] > yl and min(qy for _, qy in fl) - r < yl + CATCHLINE57_GAP:
                return False
            if any(abs(bez(t * k / 12)[1] - yl) < CATCHLINE57_GAP / 2 for k in range(13)):
                return False
        for k_, q_ in sc.assets.items():
            if k_.startswith("fencecat"):
                cb = q_.bbox()
                if any(math.hypot(max(cb[0] - qx, 0, qx - cb[2]), max(cb[1] - qy, 0, qy - cb[3])) < CATCHLINE57_CAT for qx, qy in fl):
                    return False
        return True

    def _rail_clear58(self, bez, t, r):
        """v0.58 (the switch CATCHRAIL; vision/flaws_v057.md O6 and the last line of its last section): the ball's disc keeps CATCHRAIL58_GAP
        units clear of the band of each rail of the fence behind the game, where the rail runs (settings' anchor fence_rails: the garden's
        two rails, the playground railing's two lower ones). CATCHLINE keeps the ball off the fence's top line only, and on the flat flight
        it stood on a rail of the garden's fence in two of v0.57's three gardens: "The ball and the thrower's hand are drawn at fence
        height against the fence, but read as in front of it" (picture 101, the ball on the lower rail; in picture 134 its foot is on the
        upper one). A spot where the ball would stand on a rail is passed over; nothing is drawn differently."""
        A = self.sc.S.anchors.get("fence_rails")
        if A is None:
            return True
        bx, by = bez(t)
        g = r + float(CATCHRAIL58_GAP)
        if not any(x0 - g <= bx <= x1 + g for x0, x1 in A["spans"]):
            return True
        return all(by + g <= y0 or by - g >= y1 for y0, y1 in A["bands"])

    def _foot_clear59(self, bez, t, r):
        """v0.59 (the scene's switch CATCHFOOT of sw59; vision/flaws_v058.md, the last line of its last section): the ball's disc keeps
        CATCHRAIL58_GAP units clear of the fence's foot line too, where the boards or the railing's posts meet the grass (settings'
        anchor fence_foot). Kept off the rails by CATCHRAIL, the ball of the flat flight lies across that line a little more often.
        As with the rails, a spot where it would is passed over and nothing is drawn differently. "O": v0.58's, no rule."""
        A = self.sc.S.anchors.get("fence_foot")
        if A is None:
            return True
        bx, by = bez(t)
        g = r + float(CATCHRAIL58_GAP)
        if not any(x0 - g <= bx <= x1 + g for x0, x1 in A["spans"]):
            return True
        return abs(by - A["y"]) >= g

    @staticmethod
    def _cat_span57(fl, yl):
        """(CATCHLINE) The stretch of the fence's top that lies within CATCHLINE57_CAT units of the flight `fl`, as (x0, x1), or None."""
        xs = [(qx, math.sqrt(CATCHLINE57_CAT ** 2 - (qy - yl) ** 2)) for qx, qy in fl if abs(qy - yl) < CATCHLINE57_CAT]
        return (min(x - d for x, d in xs), max(x + d for x, d in xs)) if xs else None

    def place(self):
        sc = self.sc
        ea, eb = sc.eid("thrower"), sc.eid("catcher")
        for X, Y in self.stand_spots(n=100):
            gap = sc.rng.uniform(300, 430) * sz(Y)
            want = 1 if X < 800 else -1
            Xb, Yb = X + want * gap, Y + sc.rng.uniform(-25, 25)
            if not sc.S.walkable(Xb, Yb):
                continue
            pa = sc.placed(self.va, X, Y, sc.mirror_for(self.va, want), eid=ea)
            pb = sc.placed(self.vb, Xb, Yb, sc.mirror_for(self.vb, -want), eid=eb)
            if not (sc.fits(pa.bbox()) and sc.fits(pb.bbox()) and sc.overlap(pa.bbox(), pb.bbox()) < 0.05):
                continue
            if SCN.PLACEMENT_REV >= 49 and JUMP53 in ("B", "X"):
                # revision 49 (templates.JUMP53): no jumper beside the game, when the jumper is there first
                x0_, x1_ = min(pa.bbox()[0], pb.bbox()[0]), max(pa.bbox()[2], pb.bbox()[2])
                if any(k_.startswith("jumper") and not (q_.bbox()[2] + JUMP53_GAP * sz(q_.Y) < x0_ or q_.bbox()[0] - JUMP53_GAP * sz(q_.Y) > x1_)
                       for k_, q_ in sc.assets.items()):
                    continue
            s = sz(Y)
            rx_, ry_ = pa.anchor("release") if pa.has_anchor("release") else pa.anchor("hand_R_grip")
            gl, gr = pb.anchor("hand_L_grip"), pb.anchor("hand_R_grip")
            cx, cy = (gl[0] + gr[0]) / 2, (gl[1] + gr[1]) / 2
            ctrl = ((rx_ + cx) / 2, min(ry_, cy) - 230 * s)
            t = 0.52
            if SCN.PLACEMENT_REV >= 14:
                # revision 14: a lower arc, the ball past its top and coming down toward the catcher's hands (at the top
                # of a high arc, "already above the man's hands, so it may sail over his head")
                ctrl = ((rx_ + cx) / 2, min(ry_, cy) - 150 * s)
                t = 0.72
            arc57 = SCN.sw57("ARC")
            if arc57 != "O":
                # v0.57 (the switch ARC; vision/flaws_v056.md R1, play_catch 0.833 and under the gate): a flat flight. The path bowed
                # 150 units above the higher of the two hands, so that the ball, a third of the way along it (CATCH51 "C"), was still
                # rising above the thrower's hand and far above a small catcher's: "it is going up and to the right, well above the
                # girl's hands. Could be read as a throw to the girl that is going too high (over her head / over the fence)". Now the
                # path bows ARC57_BOW units above the straight line from hand to hands: it leaves the hand about level and comes down
                # to the catcher, and the ball is between the two heads, where CATCH51 "C" has it: five and a half of its widths from
                # the hand at the end of the dashes, which on the flat path is about halfway to the catcher's hands (a second arm
                # with the ball halfway was built and was this drawing to a few pixels, so there is none)
                ctrl = ((rx_ + cx) / 2, (ry_ + cy) / 2 - ARC57_BOW * s)

            def bez(t):
                return ((1 - t) ** 2 * rx_ + 2 * (1 - t) * t * ctrl[0] + t * t * cx, (1 - t) ** 2 * ry_ + 2 * (1 - t) * t * ctrl[1] + t * t * cy)
            r = 15 * s
            if SCN.PLACEMENT_REV >= 37:
                # revision 37: the ball five of its widths or more short of the catcher's hands, on its way down (at them, "the ball sits right
                # at the woman's hands", and who threw it could be read either way)
                while t > 0.50 and math.hypot(bez(t)[0] - cx, bez(t)[1] - cy) < 5 * r:
                    t -= 0.03
            c51 = SCN.PLACEMENT_REV >= CATCH51_REV and CATCH51 in ("B", "C")
            if c51:
                t = 0.30
                while t < 0.46 and math.hypot(bez(t)[0] - rx_, bez(t)[1] - ry_) < 5.5 * r:
                    t += 0.02
            bx, by = bez(t)
            if SCN.sw57("CATCHLINE") != "O" and not self._line_clear57(pa, pb, bez, t, r):
                continue
            if SCN.sw58("CATCHRAIL") != "O" and not self._rail_clear58(bez, t, r):
                continue
            if SCN.sw59("CATCHFOOT") != "O" and not self._foot_clear59(bez, t, r):
                continue
            if SCN.sw64("LINECLEAR") != "O" and not (
                    _posts_clear64(sc, pa.bbox(), feet=Y) and _posts_clear64(sc, pb.bbox(), feet=Yb) and
                    all(_posts_clear64(sc, (q_[0] - r, q_[1] - r, q_[0] + r, q_[1] + r), LINE64_BALL, LINE64_BALL) for q_ in (bez(t * k_ / 6) for k_ in range(7)))):
                # v0.64 (the scene's switch LINECLEAR; vision/flaws_v063.md R2: "the ball sits right at the foot of the left washing-line post,
                # so it looks as if it might hit the post"): a player who stands behind the washing line's posts or level with them keeps
                # LINE64_GAP units clear of them, and the ball's disc, all along the drawn stretch from the hand, LINE64_BALL units clear
                # of a post and of its foot (_posts_clear64, beside HangLaundry). A spot that fails is passed over; nothing is drawn
                # differently. "O": no rule
                continue
            if not sc.fits((bx - r * 2, by - r * 2, bx + r * 2, by + r * 2), limit=0.02, ignore=(ea, eb)):
                continue
            # revision 4: the whole flight from hand to hand stays clear of trees, lamps and frames
            # (a path into a canopy read as a throw that would end in the tree)
            if SCN.PLACEMENT_REV >= 4 and not all(sc.air_clear((qx - 4, qy - 4, qx + 4, qy + 4), 0) for qx, qy in (bez(k / 24) for k in range(2, 23))):
                continue
            # revision 14: and never over the pond (a throw across it "could fall short into the water")
            if SCN.PLACEMENT_REV >= 14 and "pond" in sc.S.anchors and not all(
                    sc.setting_clear((qx - 6, qy - 6, qx + 6, qy + 6), only=("pond",)) for qx, qy in (bez(k / 24) for k in range(0, 25))):
                continue
            if SCN.PLACEMENT_REV >= 14 and "pond" in sc.S.anchors and not sc.setting_clear((min(X, Xb), min(Y, Yb) - 30, max(X, Xb), max(Y, Yb) + 10), only=("pond",)):
                continue
            if SCN.PLACEMENT_REV >= 8:
                # revision 8: the flight clear of everyone else, and kept clear of later placements (a kite
                # flyer placed beside the ball seemed to be throwing it or about to be hit)
                fl = [bez(k / 24) for k in range(1, 24)]
                zone = (min(q[0] for q in fl) - r, min(q[1] for q in fl) - 2 * r, max(q[0] for q in fl) + r, max(q[1] for q in fl) + r)
                mg = 60 * s if SCN.PLACEMENT_REV >= 11 else 10
                # (revision 11: a wider margin; a ball arcing just past a cat on the fence "arcs toward the fence
                # top and the cat")
                if any(min(zone[2], b[2]) + mg > max(zone[0], b[0]) - mg and min(zone[3], b[3]) + mg > max(zone[1], b[1]) - mg
                       and any(b[0] - mg <= qx <= b[2] + mg and b[1] - mg <= qy <= b[3] + mg for qx, qy in fl)
                       for k_, q_ in sc.assets.items() if k_ not in (ea, eb) for b in (q_.bbox(),)):
                    continue
            if SCN.PLACEMENT_REV >= 9:
                # revision 9: nobody stands between the two players, and no kite string crosses the flight (a
                # kite holder under the ball's arc, her string through it, made three people one tangle)
                lo, hi = sorted([pa.X, pb.X])
                if any(q_.family.startswith("person.") and lo - 20 < q_.X < hi + 20 and abs(q_.Y - (Y + Yb) / 2) < 160
                       for k_, q_ in sc.assets.items() if k_ not in (ea, eb)):
                    continue
                if any(math.hypot(qx - (ax + (bx2 - ax) * u / 12), qy - (ay + (by2 - ay) * u / 12)) < 30
                       for (ax, ay), (bx2, by2) in getattr(sc, "strings", []) for u in range(13) for qx, qy in fl):
                    continue
            if SCN.PLACEMENT_REV >= 16:
                # revision 16: and nobody just behind the catcher, where a missed ball would go (a man reading beside the
                # catcher: the ball "could hit the reading old man instead of reaching the catcher")
                cb = pb.bbox()
                behind = (cb[2], cb[1], cb[2] + 110 * s, cb[3]) if want > 0 else (cb[0] - 110 * s, cb[1], cb[0], cb[3])
                if any(min(behind[2], b[2]) > max(behind[0], b[0]) and min(behind[3], b[3]) > max(behind[1], b[1])
                       for k_, q_ in sc.assets.items() if k_ not in (ea, eb) for b in (q_.bbox(),)):
                    continue
            sc.assets[ea], sc.assets[eb] = pa, pb
            if SCN.sw57("CATCHLINE") != "O" and "fence_top" in sc.S.anchors and min(pa.bbox()[1], pb.bbox()[1]) > sc.S.anchors["fence_top"]["y"]:
                # (CATCHLINE: and a cat or a bird that comes later keeps off the stretch of the fence's top that is near the flight;
                #  only under a fence taller than both players, so that the zone holds nobody who stands on the ground)
                yl_ = sc.S.anchors["fence_top"]["y"]
                cs_ = self._cat_span57([bez(k / 24) for k in range(25)], yl_)
                if cs_ is not None:
                    sc.airzones.append((cs_[0], yl_ - 110, cs_[1], yl_ + 2))
            if SCN.PLACEMENT_REV >= 16:
                sc.airzones.append(behind)
            if SCN.PLACEMENT_REV >= 8:
                m_ = 60 * s if SCN.PLACEMENT_REV >= 11 else 0
                sc.airzones.append((min(q[0] for q in fl) - 12 - m_, min(q[1] for q in fl) - 2 * r - 8 - m_,
                                    max(q[0] for q in fl) + 12 + m_, max(q[1] for q in fl) + r))
            if SCN.PLACEMENT_REV >= 9:
                # and the ground between and just beside them stays free of later placements (a photographer
                # placed right against the thrower)
                ba, bb_ = pa.bbox(), pb.bbox()
                sc.airzones.append((min(ba[0], bb_[0]) - 40 * s, min(ba[1], bb_[1]), max(ba[2], bb_[2]) + 40 * s, max(ba[3], bb_[3])))
            # dotted trail from the hand to the ball: the ball has just left the thrower's hand
            trail = " ".join(D.P(*bez(k / 10 * (t - 0.08))) for k in range(11))
            arc = f'<path d="M {trail}" fill="none" stroke="{D.OUT}" stroke-width="2.4" stroke-dasharray="5 9" stroke-linecap="round" stroke-opacity="0.65"/>'
            if c51 and CATCH51 == "B":
                # three solid lines behind the ball: one along its path from just off the hand, two shorter beside it
                u1 = t
                while u1 > 0.02 and math.hypot(bez(u1)[0] - bx, bez(u1)[1] - by) < 1.7 * r:
                    u1 -= 0.005
                u0 = 0.0
                while u0 < u1 and math.hypot(bez(u0)[0] - rx_, bez(u0)[1] - ry_) < 0.9 * r:
                    u0 += 0.005

                def side(u, off):
                    (xa, ya), (xb, yb) = bez(u - 0.004), bez(u + 0.004)
                    L_ = math.hypot(xb - xa, yb - ya) or 1.0
                    qx, qy = bez(u)
                    return qx - (yb - ya) / L_ * off, qy + (xb - xa) / L_ * off
                arc = ""
                for off, a_, b_ in ((0.0, u0, u1), (0.95 * r, u0 + 0.50 * (u1 - u0), u1 - 0.004), (-0.95 * r, u0 + 0.62 * (u1 - u0), u1 - 0.004)):
                    d_ = " ".join(D.P(*side(a_ + (b_ - a_) * k / 8, off)) for k in range(9))
                    arc += f'<path d="M {d_}" fill="none" stroke="{D.OUT}" stroke-width="{max(2.2, 3.0 * s):.1f}" stroke-linecap="round" stroke-opacity="0.7"/>'
            if SCN.sw56("TRAIL") != "O":
                # v0.56 (the switch TRAIL; vision/flaws_v055.md P7): the dashes no longer begin at the thrower's fingertip. They ran from the
                # hand to the ball, and the ball was "tethered to the hand like a ball on a string or a yo-yo" to a reviewer of three
                # pictures of three, and to all three readers of one. The ball is where CATCH51 "C" put it, a third of the way along its
                # path; the dashes are the same dashes on the same path, but only the stretch just behind the ball, with two ball's
                # widths of clear air after the hand
                u1 = t
                while u1 > 0.02 and math.hypot(bez(u1)[0] - bx, bez(u1)[1] - by) < 1.5 * r:
                    u1 -= 0.005
                u0 = 0.0
                while u0 < u1 and (math.hypot(bez(u0)[0] - rx_, bez(u0)[1] - ry_) < 2.2 * r or math.hypot(bez(u0)[0] - bx, bez(u0)[1] - by) > 4.4 * r):
                    u0 += 0.005
                trail = " ".join(D.P(*bez(u0 + (u1 - u0) * k / 10)) for k in range(11))
                arc = f'<path d="M {trail}" fill="none" stroke="{D.OUT}" stroke-width="2.4" stroke-dasharray="5 9" stroke-linecap="round" stroke-opacity="0.65"/>' if u1 > u0 else ""
            eb_ = sc.svg(sc.eid("ball"), "Ball in the air", arc + D.ball(bx, by, r), max(Y, Yb) + 1, (bx - r, by - r, bx + r, by + r), "scored")
            self.act(self.a, "throwing a ball", ["throwing a ball", "throwing", "playing catch", "playing ball"], "ball", [ea, eb_])
            self.act(self.b, "catching the ball", ["catching the ball", "catching", "playing catch", "playing ball"], "ball", [eb])
            return True
        return False


class KickBall(T):
    id = "kick_ball"
    settings = ("park", "garden", "playground")

    def bind(self):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 10:
            # revision 10: a low kick at the ball on the ground (pose kick_low), by a child in shorts or
            # trousers (a straight leg out from under a skirt read as "a wooden bat with a yellow end")
            # (revision 14: the teenager first, whose face shows side on; under the boy's curls the head "faces left ... the
            # torso and the outstretched arm point right ... as if kicking backward")
            self.p = sc.person(YOUNG, avoid=("person.nia",), prefer=("person.leo",) if SCN.PLACEMENT_REV >= 14 else ())
            self.vp = sc.need(self.p, "kick_low", sc.rng.choice(["happy", "determined"]), 90)
            return
        self.p = sc.person(YOUNG)
        self.vp = sc.need(self.p, "kick", sc.rng.choice(["happy", "determined"]), 90)

    def place(self):
        sc = self.sc
        ep = sc.eid("kicker")
        rev10 = SCN.PLACEMENT_REV >= 10

        def ballpos(p):
            f = p.facing() or 1
            s = sz(p.Y)
            fx, fy = max([p.anchor("foot_L"), p.anchor("foot_R")], key=lambda q: q[0] * f)
            if rev10:
                # revision 10: the ball on the ground at the toe of the kicking foot (a ball level with
                # the hip seemed to hover), and the kicker in the front half of the picture, as large as
                # the people around (small and far back, the kick read as a bat)
                if p.Y < 740:
                    return None
                self.b = (fx + f * 34 * s, p.Y - 15 * s)
                if SCN.PLACEMENT_REV >= 17:
                    # revision 17: the ball against the toe of the kicking foot (a little ahead of it on the ground, the
                    # foot seemed "stretched past/over the ball ... a swing-and-miss")
                    toe = self.toe(p, f)
                    if toe:
                        r_ = 17 * s
                        self.b = (toe[0] + f * 0.80 * r_, min(toe[1] + 0.15 * r_, p.Y - r_))
                # the ground ahead of the ball, where it is going, is clear of everything else (a ball kicked
                # into the square-wheeled wheelbarrow, or at a play-bowing dog with its own ball)
                bx_, by_ = self.b
                self.kz = (min(bx_ - 20 * s, bx_ + f * 150 * s), by_ - 50 * s, max(bx_ + 20 * s, bx_ + f * 150 * s), p.Y + 25 * s)
                if self.kz[0] < 30 or self.kz[2] > D.W - 30:
                    return None
                pb_ = p.bbox()
                room = (pb_[0] - 45 * s, pb_[1], pb_[2] + 45 * s, pb_[3] + 40 * s)
                if any(sc.overlap(room, q.bbox()) > 0 for k_, q in sc.assets.items() if k_ != ep):
                    return None
                if any(sc.overlap(self.kz, q.bbox()) > 0 for q in sc.assets.values()) or \
                        any(sc.overlap(self.kz, e["bbox"]) > 0 for e in sc.svgs.values() if e.get("bbox") and e["role"] in ("scored", "filler")):
                    return None
                if SCN.PLACEMENT_REV >= 11:
                    # revision 11: further ahead, the line the ball will roll along keeps clear of every person
                    # and animal and of trees and play equipment (a ball kicked toward a child at the sandbox
                    # "may be heading for the child"; another "flying toward the tree or the girl")
                    far = self.far = (min(bx_, bx_ + f * 420 * s), by_ - 120 * s, max(bx_, bx_ + f * 420 * s), p.Y + 60 * s)
                    if any(sc.overlap(far, q.bbox()) > 0 for k_, q in sc.assets.items() if k_ != ep):
                        return None
                    if SCN.PLACEMENT_REV >= 14:
                        # revision 14: and clear of other events' things too, and of people further back in the kick's
                        # direction ("the kicked ball may be heading toward the painter and the paint tin")
                        wide = self.wide = (far[0], by_ - 300 * s, far[2], far[3])
                        if any(sc.overlap(wide, q.bbox()) > 0 for k_, q in sc.assets.items() if k_ != ep and q.family.startswith(("person.", "animal."))
                               and not q.m["variant"].get("airborne")):
                            return None
                        if any(sc.overlap(far, e["bbox"]) > 0 for e in sc.svgs.values() if e.get("bbox") and e["role"] in ("scored", "filler")):
                            return None
                    near = (min(bx_, bx_ + f * 260 * s), by_ - 40 * s, max(bx_, bx_ + f * 260 * s), p.Y + 20 * s)
                    if not sc.setting_clear(near, only=("tree", "tree_small", "sandbox", "slide", "swing", "seesaw", "bench", "lamp", "pond")):
                        return None
                    if SCN.PLACEMENT_REV >= 19:
                        # revision 19: further on, the ball's line clear of the sandpit and of anyone on the ground (a ball
                        # kicked from across the playground "heading toward the girl and her sandcastle")
                        line = (min(bx_, bx_ + f * 760 * s), by_ - (320 if SCN.PLACEMENT_REV >= 20 else 120) * s, max(bx_, bx_ + f * 760 * s), p.Y + 60 * s)
                        # (revision 20: higher up the picture too: a ball kicked across a garden "flying toward the woman and
                        # the washing" behind)
                        if not sc.setting_clear(line, only=("sandbox",)):
                            return None
                        if any(sc.overlap(line, q.bbox()) > 0 for k_, q in sc.assets.items() if k_ != ep and q.family.startswith(("person.", "animal."))
                               and not q.m["variant"].get("airborne")):
                            return None
                return [(self.b[0] - 17 * s, self.b[1] - 17 * s, self.b[0] + 17 * s, self.b[1] + 17 * s)]
            self.b = (fx + f * 34 * s, fy - 14 * s)
            return [(self.b[0] - 17 * s, self.b[1] - 17 * s, self.b[0] + 17 * s, self.b[1] + 17 * s)]
        p = self.place_with(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1]), extras=ballpos)
        if not p:
            return False
        s = sz(p.Y)
        bx, by = self.b
        shadow_y = by + 15 * s if SCN.PLACEMENT_REV < 17 else p.Y - 1 * s
        # revision 5: an orange ball (two alike blue balls, one kicked and one up a tree, read as one)
        bc = C["orange"] if SCN.PLACEMENT_REV >= 5 else C["blue"]
        bsvg = D.ball(bx, by, 17 * s, bc)
        if rev10:
            # v0.12: the ball's own ground shadow ("the ball has no shadow ... it isn't obvious whether the
            # ball is resting on the grass or has just lifted off")
            bsvg = D.shadow(bx, shadow_y, 30 * s) + bsvg
            sc.groundzones.append(self.kz)      # nothing placed later lands there either, drawn objects included
            if SCN.PLACEMENT_REV >= 11:
                sc.airzones.append(self.far)    # and no person or animal placed later stands in the ball's way
            if SCN.PLACEMENT_REV >= 14:
                sc.airzones.append(self.wide)   # nor further back in the kick's direction
            pb = p.bbox()
            sc.airzones.append((pb[0] - 45 * s, pb[1], pb[2] + 45 * s, pb[3] + 20 * s))   # and room around the kicker
            # two swing arcs behind the kicking foot: the leg is swinging forward into the ball, the toe
            # at the ball (a ball just ahead of a still foot read as walking past it, or a back-heel)
            f = p.facing() or 1
            fx_, fy_ = max([p.anchor("foot_L"), p.anchor("foot_R")], key=lambda q: q[0] * f)
            if p.has_anchor("seat"):
                # v0.12: the arcs follow the foot's swing about the hip, behind and below the raised foot
                # (drawn up the back of a raised leg they hung from the shin: "an untied shoelace")
                sx_, sy_ = p.anchor("seat")
                R = math.hypot(fx_ - sx_, fy_ - sy_)
                th = math.degrees(math.atan2(fy_ - sy_, fx_ - sx_))
                for k_, rf in enumerate((0.97, 0.80)):
                    t0 = th + f * (10 + 4 * k_)
                    t1 = th + f * (44 - 6 * k_)
                    t1 = min(t1, 94.0) if f > 0 else max(t1, 86.0)
                    pts = [(sx_ + R * rf * math.cos(math.radians(t0 + (t1 - t0) * i / 8)),
                            sy_ + R * rf * math.sin(math.radians(t0 + (t1 - t0) * i / 8))) for i in range(9)]
                    bsvg += f'<path d="{D.poly_d(pts)}" fill="none" stroke="{D.OUT}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round" stroke-opacity="0.75"/>'
            else:
                for k_ in range(2):
                    o = (14 + 11 * k_) * s
                    a0 = (fx_ - f * o, fy_ + 2 * s)
                    a1 = (fx_ - f * (o + 26 * s), fy_ - (30 + 6 * k_) * s)
                    c_ = (fx_ - f * (o + 22 * s), fy_ - 2 * s)
                    bsvg += f'<path d="M {D.P(*a0)} Q {D.P(*c_)} {D.P(*a1)}" fill="none" stroke="{D.OUT}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round" stroke-opacity="0.75"/>'

        eb = sc.svg(sc.eid("ball"), "Ball", bsvg, p.Y + 2, (bx - 17 * s, by - 17 * s, bx + 17 * s, by + 17 * s), "scored")
        self.act(self.p, "kicking a ball", ["kicking a ball", "playing soccer", "playing football", "kicking"], "ball", [ep, eb])
        return True


    @staticmethod
    def toe(p, f):
        """Revision 17: the tip of the kicking foot, the figure's frontmost outline point in its lowest third."""
        from . import compose as K
        import numpy as np
        m = K.asset_mask(p, False)
        b = p.bbox()
        y0 = int((b[3] - 0.33 * (b[3] - b[1])) * K.MASK_SCALE)
        sub = m[y0:int(b[3] * K.MASK_SCALE) + 1]
        ys, xs = np.nonzero(sub)
        if xs.size == 0:
            return None
        i = int(np.argmax(xs * f))
        cols = xs * f == xs[i] * f
        return (xs[i] / K.MASK_SCALE, (y0 + float(np.mean(ys[cols]))) / K.MASK_SCALE)


JUMP_CLEAR30 = 200   # revision 30: the least gap, in units, from the jumper to a thing stuck in a tree, side to side
NEAR31 = 100         # revision 31: the least gap, in units, from a pointer's fingertip to anything scored above it (a cat on the fence)
WIND32 = ("windy_hat",)   # revision 32: the templates that draw wind
# JUMP53 "B" (revision 49; vision/flaws_v052.md R2, jump 1.00 and 0.8 on the strict count): a child jumping for joy beside a game of catch, arms up
#   under the ball, "might be cheering, or jumping for the ball" (a scorer's note on v0.52 picture 73). The jumper and the game keep JUMP53_GAP
#   units apart, side to side, whichever is placed first: the jumper's box off the span from one player to the other. "O": revision 48's
#   "X": the two are never planned into one picture (the gap stays for a forced set). v0.53: X. In two design tests under "B", the jumper 150
#   units behind the catcher (vision/design_tests_v053.md), both readers still offered the jump as a try for the ball: "he could be trying
#   to catch it too", and "could be cheering at a game, or jumping to try to catch the ball"
JUMP53 = __import__("os").environ.get("TPDB_JUMP53", "X")
JUMP53_GAP = float(__import__("os").environ.get("TPDB_JUMP53_GAP", "150"))


def _windy(sc, me):
    """Is the wind drawn in this picture. Revision 32 asks for the wind template itself. Revision 31 asked for any template claiming
    the "wind" tag, which the kite, a thing stuck in a tree's canopy, the storm pointer and the floating box claim only to keep away
    from it, so it also kept a hose out of pictures with no wind; kept as it was, so revision 31's records rebuild."""
    if SCN.PLACEMENT_REV >= 32:
        return any(t.id in WIND32 for t in sc.templates if t is not me)
    return any("wind" in t.exclusive for t in sc.templates if t is not me)


# v0.62 (JUMPLINE): down: how much of the gap under the feet the child comes down ("B"); gap: how far under a foot its line starts, len: its
# length, mid_up and mid_len: where the middle line starts above the lowest foot, and its length, in units ("C")
JUMP62 = dict(down=0.25, gap=7.0, len=12.0, mid_up=18.0, mid_len=18.0)


class Jump(T):
    id = "jump"
    exclusive = _Ex56(_Ex53(()), ("jump_balloon", "jump_lost_balloon", "jump_hat", "jump_box"), "REACH")

    def bind(self):
        sc = self.sc
        self.p = sc.person(YOUNG)
        # revision 5: a star jump, legs spread and feet well off the ground (the low jump read as kneeling)
        self.vp = sc.need(self.p, "jump_tuck" if SCN.PLACEMENT_REV >= 5 else "jump", sc.rng.choice(["laughing", "happy"]), 45)

    def place(self):
        sc = self.sc
        ep = sc.eid("jumper")
        accept = None
        if SCN.PLACEMENT_REV >= 14:
            # revision 14: never jumping under the washing line (read as "jumping up toward the washing line, perhaps
            # to grab the clothes")
            cl = sc.S.anchors.get("clothesline")
            if isinstance(cl, dict):
                accept = lambda p: not (cl["x0"] - 60 <= p.X <= cl["x1"] + 60 and p.Y < cl["depth"] + 180)
        if SCN.PLACEMENT_REV >= 18:
            # revision 18: no bird over or beside the raised hands, now or later (a boy jumping just below a bird perched
            # on the fence read as "jumping with his arms up near a blue bird", reaching for it)
            base = accept

            def accept(p, base=base):
                if base and not base(p):
                    return False
                z = self.bird_zone(p)
                return not any(q.family.startswith("animal.bird") and min(q.bbox()[2], z[2]) > max(q.bbox()[0], z[0])
                               and min(q.bbox()[3], z[3]) > max(q.bbox()[1], z[1]) for q in sc.assets.values())
        if SCN.PLACEMENT_REV >= 20:
            # revision 20: no standing structure behind the jumper (in front of the fruit stall, his feet over its table
            # legs, a teenager jumping for joy read as standing "with both arms up ... cheering, stretching or dancing")
            base20 = accept

            def accept(p, base=base20):
                if base and not base(p):
                    return False
                b, s_ = p.bbox(), sz(p.Y)
                return sc.setting_clear((b[0] - 24 * s_, b[1], b[2] + 24 * s_, b[3] + 40 * s_), only=sc.LANE_STRUCT + ("house", "planter"))
        if SCN.PLACEMENT_REV >= 30:
            # revision 30: not beside a ball or kite stuck in a tree, which is placed first (12 px from the ball, a boy jumping for joy "could be trying to
            # reach the ball or just cheering", v0.31)
            base30 = accept
            stuck = [v_["bbox"] for k_, v_ in sc.svgs.items() if k_.startswith(("ballintree", "kiteintree"))]

            def accept(p, base=base30, stuck=stuck):
                if base and not base(p):
                    return False
                b, s_ = p.bbox(), sz(p.Y)
                return not any(b[0] - JUMP_CLEAR30 * s_ < t[2] and t[0] < b[2] + JUMP_CLEAR30 * s_ for t in stuck)
        if SCN.PLACEMENT_REV >= 49 and JUMP53 in ("B", "X"):
            # revision 49 (templates.JUMP53): not beside a game of catch that is already there
            base49 = accept
            game = [q_.bbox() for k_, q_ in sc.assets.items() if k_.startswith(("thrower", "catcher"))]

            def accept(p, base=base49, game=game):
                if base and not base(p):
                    return False
                if not game:
                    return True
                b, s_ = p.bbox(), sz(p.Y)
                return b[2] + JUMP53_GAP * s_ < min(g[0] for g in game) or b[0] - JUMP53_GAP * s_ > max(g[2] for g in game)
        if SCN.sw56("REACH") != "O":
            # revision 50 (REACH): a clear figure's width from the swing's frame, the washing line and its washing, at any depth (beside
            # the swing or in front of the line the jumper was reaching for it to all three readers of v0.55's pictures 46 and 80;
            # revision 14 kept the jumper from under the line only near its depth). The balloons are kept apart in the plan (_Ex56)
            base50 = accept

            def accept(p, base=base50):
                if base and not base(p):
                    return False
                b, s_ = p.bbox(), sz(p.Y)
                return sc.setting_clear((b[0] - 150 * s_, b[1] - 120 * s_, b[2] + 150 * s_, b[3]), only=("swing", "swing_seat", "clothesline", "laundry"))
        # (revision 20: and in the front half of the ground, where the gap under the feet is big enough to see: at the back,
        # by the playground's fence or the street's shop fronts, the jump read as "jumping or cheering ... or just a loosely
        # placed shadow"; in front it read as "jumping in the air with both arms raised" in the test scenes)
        spots = self.stand_spots(y_range=(sc.S.horizon + 200, 970)) if SCN.PLACEMENT_REV >= 20 else self.stand_spots()
        p = sc.try_put(ep, self.vp, spots, want_face=sc.rng.choice([1, -1]), accept=accept)
        if not p:
            return False
        low61 = SCN.sw61("JUMPLOW")
        if low61 != "O":
            # v0.61 (scene switch JUMPLOW; vision/flaws_v060.md R2): the wide star (the cast's JUMP60 "C") hung 35 to 43 px over the middle of
            # its shadow, where v0.59's jump hung 25 to 31 ("The girl is quite far above her shadow, so she looks as if she is floating a
            # little", v060 pic_120). "B": the shadow comes up until the gap is 22 to 28 px, in step with the figure's size. The child stays
            # where the rules above placed it, so nothing else in the picture moves. "C": that, and the shadow narrower, under the body and
            # not out to both feet. "O": v0.60's
            cx61, cy61, rx61, ry61 = p.own_shadow()
            gap61 = cy61 - p.bbox()[3]
            new61 = min(27.0, max(22.5, 0.63 * gap61))
            if gap61 > new61:
                w61 = 0.72 if low61 == "C" else 1.0
                p.own_shadow = lambda: (cx61, cy61 - (gap61 - new61), rx61 * w61, ry61 * w61)
        if SCN.PLACEMENT_REV >= 18:
            sc.no_bird = list(getattr(sc, "no_bird", [])) + [self.bird_zone(p)]
        line62 = SCN.sw62("JUMPLINE")
        if line62 != "O":
            # v0.62 (the scene's switch JUMPLINE; vision/flaws_v061.md R4): "B" the child JUMP62["down"] of the gap between its feet and the
            # middle of its shadow nearer to the ground. The pose, and the shadow's size and place, stay as they were, so nothing else in the
            # picture moves. "C" the child where v0.61 had it, with three short upright lines under its feet: it has just gone up.
            # "O": v0.61's. (v0.61's JUMPLOW moved the shadow up instead, and lost: 7 of 12 readings said "dancing".)
            cx62, cy62, rx62, ry62 = p.own_shadow()
            gap62 = cy62 - p.bbox()[3]
            if line62 == "B" and gap62 > 0:
                p.own_shadow = lambda: (cx62, cy62, rx62, ry62)
                p.Y += JUMP62["down"] * gap62
            elif line62 == "C" and gap62 > 0:
                s62, svg62, xs62, ys62 = sz(p.Y), "", [], []
                import numpy as np
                al62 = np.asarray(sc.lib.image(p.v))[:, :, 3] > 127
                feet62 = []
                for f_ in ("foot_L", "foot_R"):
                    # (the sole under the foot's anchor: the lowest pixel of the drawing in the 13 columns round it)
                    px_, py_ = p.m["anchors"][f_]["px"]
                    rows_ = [np.nonzero(al62[int(py_):, c_])[0].max() for c_ in range(max(0, int(px_) - 6), min(al62.shape[1], int(px_) + 7))
                             if al62[int(py_):, c_].any()]
                    feet62.append(p.pt((px_, py_ + max(rows_ or [0]))))
                feet62.sort()
                mid62 = ((feet62[0][0] + feet62[1][0]) / 2, p.bbox()[3] - JUMP62["mid_up"] * s62)
                for (x_, y_), len_ in ((feet62[0], JUMP62["len"]), (mid62, JUMP62["mid_len"]), (feet62[1], JUMP62["len"])):
                    y0_ = y_ + JUMP62["gap"] * s62
                    svg62 += D.line(x_, y0_, x_, y0_ + len_ * s62, D.OUT, 3.0 * s62)
                    xs62.append(x_)
                    ys62 += [y0_, y0_ + len_ * s62]
                sc.svg(ep + "_uplines", "Motion lines under the jumper", svg62, p.Y + 1, (min(xs62) - 4, min(ys62) - 4, max(xs62) + 4, max(ys62) + 4), "setting")
        self.act(self.p, "jumping for joy", ["jumping", "jumping for joy", "excited", "happy", "cheering"], "jumping", [ep])
        return True

    @staticmethod
    def bird_zone(p):
        b, s = p.bbox(), sz(p.Y)
        h = b[3] - b[1]
        return (b[0] - 130 * s, b[1] - 260 * s, b[2] + 130 * s, b[1] + 0.45 * h)


class Photo(T):
    id = "photo"
    settings = ("park", "street", "playground")

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        # revision 8: a three-quarter view (seen from behind, the head read as "a plain dark round shape")
        # revision 50 (PHOTO): from the side again, the camera along the picture and straight at its subject. At three-quarters the lens
        # faced the viewer, and with the subject near and alone on that side all four readers of the bench's two new pictures still
        # asked what the camera was aimed at ("points out of the picture rather than at any particular person")
        self.vp = sc.need(self.p, "photo", sc.rng.choice(["focused", "smile"]),
                          90 if SCN.sw56("PHOTO") != "O" else 45 if SCN.PLACEMENT_REV >= 8 else 90)

    def place(self):
        sc = self.sc
        target = {"park": "pond", "street": "stall", "playground": "slide"}[sc.setting_id]
        tb = next((e["bbox"] for e in sc.S.elements if e["id"] == target), None) or (700, 600, 900, 700)
        tx = (tb[0] + tb[2]) / 2
        ep = sc.eid("photographer")
        if SCN.PLACEMENT_REV >= 5:
            # revision 5: the camera points at someone already in the picture, at a sensible distance,
            # and the gaze check confirms it (readers asked what the photographer was photographing)
            subjects = [q for k, q in sc.assets.items() if q.role == "scored" and q.family.startswith(("person.", "animal."))
                        and not q.m["variant"].get("airborne")]
            photo50 = SCN.sw56("PHOTO") != "O"
            for X, Y in (self.stand_spots(n=150) if subjects else []):
                near = [q for q in subjects if 220 <= abs(q.X - X) <= 650 and abs(q.Y - Y) <= 140]
                if photo50:
                    # revision 50 (PHOTO): the subject near, at the photographer's own depth, and the only figure on that side within
                    # the camera's reach (all nine readings of v0.55's three photographers asked what the camera was aimed at: "possibly
                    # at the fisherman or the pond, or possibly just the view")
                    s_ = sz(Y)
                    near = [q for q in subjects if 200 * s_ <= abs(q.X - X) <= 430 * s_ and abs(q.Y - Y) <= 60 * s_]
                    near = [q for q in near if not any(o is not q and (o.X - X) * (q.X - X) > 0 and abs(o.X - X) <= 700 * s_ and abs(o.Y - Y) <= 260 * s_
                                                       for o in subjects)]
                if not near:
                    continue
                q = min(near, key=lambda q: abs(abs(q.X - X) - 380))
                p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, 1 if q.X > X else -1), eid=ep)
                if not sc.fits(p.bbox()):
                    continue
                qb = q.bbox()
                if not sc.gaze_ok(p, (qb[0] - 20, qb[1] - 30, qb[2] + 20, qb[3] + 10)):
                    continue
                if SCN.PLACEMENT_REV >= 15:
                    # revision 15: nothing standing between the lens and the subject (a lamp post "almost in front of the
                    # lens ... blocking his shot")
                    hx, hy = p.anchor("head_top") if p.has_anchor("head_top") else (X, Y - 300 * sz(Y))
                    hy += 40 * sz(Y)
                    tx_, ty_ = (qb[0] + qb[2]) / 2, qb[1] + 0.35 * (qb[3] - qb[1])
                    if not all(sc.setting_clear((hx + (tx_ - hx) * t / 12 - 8, hy + (ty_ - hy) * t / 12 - 8, hx + (tx_ - hx) * t / 12 + 8,
                                                 hy + (ty_ - hy) * t / 12 + 8), only=("lamp", "tree", "tree_small", "slide", "swing", "stall"))
                               for t in range(1, 12)):
                        continue
                sc.assets[ep] = p
                sc.checks[f"{ep}_photographs_{q.id}"] = True
                self.act(self.p, "taking a photo", ["taking a picture", "taking a photo", "photographing", "camera"], "camera", [ep])
                return True
            if subjects or SCN.PLACEMENT_REV >= 15:
                # revision 15: never a photographer with nobody to photograph (alone in a probe, with the camera on the
                # pond, he "holds binoculars or a camera up to his face ... at nothing visible")
                return False
            # nobody else in the picture (a forced test plan): the camera faces the setting's landmark
        if not sc.try_put(ep, self.vp, self.stand_spots(), want_face=self.face_to(tx)):
            return False
        self.act(self.p, "taking a photo", ["taking a picture", "taking a photo", "photographing", "camera"], "camera", [ep])
        return True


# v0.57 (the scene's switch PONDOWN; vision/flaws_v056.md O2): where the pond's own figures stand, the angler and the one who throws bread.
# "O": on the pond's shore spots as they are (settings, the park's anchors): in front of the pond the feet are 115 to 130 units under the
#   near shore, which lies across a grown figure at the hips and across a teenager at the waist. "The boy's legs overlap the pond's rim, so
#   he seems to be standing right on (or just inside) the pond edge", "The man stands on the pond's rim, and his lower body overlaps the
#   water's edge. He could be standing just in front of the pond or partly in it." (v0.56's pictures 57 and 118; 72 the same of an angler).
# "B": a figure in front of the pond stands as far down as revision 50 puts the figures of other events (scene.clear_of_pond_v50): no more
#   than POND57_SHARE of its height, from the feet to the top of the head, lies above the near shore at its own place, so the shore passes
#   behind the shoulders and the legs and hips are on grass. A spot beside the pond is as it was.
POND57_SHARE = float(__import__("os").environ.get("TPDB_POND57_SHARE", "0.30"))


def _shore57(sc, v, A, x, y, want):
    """PONDOWN: the depth at which the figure v, set down at the pond's shore spot (x, y), has POND57_SHARE of its height above the near
    shore and no more. The figure grows as it comes forward, so the depth is found by stepping; it stops short of the picture's foot
    (revision 50's EDGE)."""
    (cx, cy), rx, ry = A["center"], A["rx"], A["ry"]
    if abs(x - cx) >= rx + 12 or y < cy:
        return y
    near = cy + ry * (1 - min(1.0, abs(x - cx) / rx) ** 2) ** 0.5
    Y = y
    while Y < SCN.EDGE50_Y - 22:
        p = sc.placed(v, x, Y, sc.mirror_for(v, want))
        top = p.anchor("head_top")[1] if p.has_anchor("head_top") else p.bbox()[1]
        if near - top <= POND57_SHARE * (Y - top):
            break
        Y += 6
    return Y


def _on_water57(A, x, y, margin=10.0):
    """PONDOWN: is the point on the pond's water, margin units inside the shore that draw.pond draws round it (bank=True)?"""
    (cx, cy), rx, ry = A["center"], A["rx"], A["ry"]
    d, m = 0.115 * ry, 0.03 * rx
    return ((x - cx) / max(1.0, rx - m - margin)) ** 2 + ((y - (cy - d)) / max(1.0, ry - d - margin)) ** 2 < 1.0


class Fishing(T):
    id = "fishing"
    exempt_extra = ("pond",)      # revision 10: stands at the water's edge on purpose
    settings = ("park",)

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, "fish", sc.rng.choice(["content", "focused", "sleepy"]), 90)

    def place(self):
        sc = self.sc
        A = sc.S.anchors["pond"]
        ep = sc.eid("fisher")
        for (x, y) in A["shore"]:
            want = 1 if A["center"][0] > x else -1
            if SCN.sw57("PONDOWN") != "O":
                y = _shore57(sc, self.vp, A, x, y, want)       # (v0.57: a good step back from the near shore)
            p = sc.try_put(ep, self.vp, [(x, y), (x + 20, y + 10), (x - 20, y + 10)], want_face=want, limit=0.15)
            if p:
                tx, ty = p.anchor("rod_tip")
                wx = tx + want * 30
                cx, cy, rx, ry = A["center"][0], A["center"][1], A["rx"], A["ry"]
                wy = cy + ry * 0.2
                if SCN.PLACEMENT_REV >= 16:
                    # revision 16: the line and its float clear of every other figure, and kept clear of later ones (a man
                    # feeding the ducks stood with the float at his hand: "the fishing float lands right beside the man and
                    # near the crumbs")
                    lz = (min(tx, wx) - 40, ty - 10, max(tx, wx) + 40, wy + 24)
                    if any(min(lz[2], b[2]) > max(lz[0], b[0]) and min(lz[3], b[3]) > max(lz[1], b[1])
                           for k_, q_ in sc.assets.items() if k_ != ep for b in (q_.bbox(),)):
                        sc.remove(ep)
                        continue
                    sc.airzones.append(lz)
                if SCN.PLACEMENT_REV >= 21:
                    # revision 21: no duck at the float or on the line, now or later ("a duck swimming close to the float, so the
                    # duck might go for the bait or get tangled in the line")
                    g50 = SCN.FLOAT50_GAP if SCN.sw56("FLOAT") != "O" else 60       # revision 50 (FLOAT): a wider gap (scene.clear_of_floats)
                    if any(getattr(q_, "family", "").startswith("animal.duck") and
                           ((lambda b: b[0] - g50 <= wx <= b[2] + g50 and b[1] - 0.6 * g50 <= wy <= b[3] + 0.6 * g50)(q_.bbox()) or sc.faces_toward(q_, wx))
                           for k_, q_ in sc.assets.items() if k_ != ep):
                        sc.remove(ep)
                        sc.airzones.pop()
                        continue
                    sc.floats.append((wx, wy))
                    sc.fish_lines.append(((tx, ty), (wx, wy)))
                line = f'<path d="M {D.P(tx, ty)} Q {D.P(wx, (ty + wy) / 2)} {D.P(wx, wy)}" fill="none" stroke="{D.OUT}" stroke-width="2"/>'
                line += D.circ(wx, wy - 4, 6, C["red"], D.OW * 0.6)
                line += f'<ellipse cx="{wx:.1f}" cy="{wy + 4:.1f}" rx="18" ry="5" fill="none" stroke="{C["white"]}" stroke-width="2.5"/>'
                el = sc.svg(sc.eid("line"), "Fishing line", line, -65, (min(tx, wx) - 18, ty, max(tx, wx) + 18, wy + 10), "scored")
                self.act(self.p, "fishing", ["fishing", "fishing in the pond", "fishing rod", "catching fish"], "fishing", [ep, el])
                return True
        return False


class FeedBirds(T):
    id = "feed_birds"
    settings = ("park", "street")
    content = 1
    SEEDS63_GAP = 8.0       # v0.63 (SEEDS, in place): the open ground between where the falling seeds land and the first bird

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        # revision 5: the seed hand held low toward the birds, head bowed to them (with the head level the
        # feeder seemed to face whatever was behind the birds, and a leaking bag was read instead)
        self.vp = sc.need(self.p, "feed_birds_low" if SCN.PLACEMENT_REV >= 5 else "feed_birds", sc.rng.choice(["smile", "content", "happy"]), 90)
        self.b1 = sc.animal(["songbird"])
        self.vb1 = sc.need(self.b1, "peck", "neutral", animal_yaw(sc, self.id))
        self.vb2 = None
        try:
            self.b2 = sc.animal(["songbird"])
            self.vb2 = sc.need(self.b2, "peck", "neutral", animal_yaw(sc, self.id))
        except PlacementError:
            pass

    def place(self):
        sc = self.sc
        ep = sc.eid("feeder_person")
        want = sc.rng.choice([1, -1])
        if SCN.PLACEMENT_REV >= 4:
            # revision 4: a spot is only taken if the first bird fits in front of the hand (feeding
            # with no bird there read as scattering seed at nothing)
            # (the bird stands just past the feeder's reach, so it never sits inside the feeder's box)
            def bird_fits(p):
                bx = self._bird_x(p, self.vb1, 0)
                b = sc.placed(self.vb1, bx, p.Y + 6, sc.mirror_for(self.vb1, -(p.facing() or want)))
                ok = (sc.fits(b.bbox(), limit=0.3) and sc.overlap(b.bbox(), p.bbox()) <= 0.3
                      and sc.S.walkable(b.X, b.Y))
                if ok and SCN.PLACEMENT_REV >= 5:
                    # the bowed head points at the bird (within 40 degrees; the bird is at the feeder's
                    # feet, steeper than any gaze ray drawn from the eyes)
                    from .library import gaze_angle_to
                    bb_ = b.bbox()
                    ok = gaze_angle_to(p, ((bb_[0] + bb_[2]) / 2, (bb_[1] + bb_[3]) / 2)) <= 40
                return ok
            p = sc.try_put(ep, self.vp, self.stand_spots(), want_face=want, accept=bird_fits)
        else:
            p = sc.try_put(ep, self.vp, self.stand_spots(), want_face=want)
        if not p:
            return False
        f = p.facing() or want
        s = sz(p.Y)
        sx, sy = p.anchor("seed_from")
        seeds = "".join(D.circ(sx + f * (20 + i * 9) * s, p.Y + (i % 3) * 4 * s - 2, 2.5 * s, C["khaki"], D.OW * 0.3) for i in range(8))
        # a trail of seeds falling from the open hand: what the hand is doing (an empty hand read as
        # holding a brush or a sanding block)
        seeds63 = SCN.sw63("SEEDS") != "O"
        for i in range(7):
            t = (i + 0.5) / 7
            fx_ = sx + f * (8 + 46 * t) * s
            if seeds63:
                fx_ = sx + f * (4 + 10 * t) * s         # v0.63 (SEEDS, below): nearly straight down from the hand
            fy_ = sy + (p.Y - sy) * (t ** 1.6) + (3 if i % 2 else -3) * s
            seeds += D.circ(fx_, fy_, 3 * s, C["khaki"], D.OW * 0.35)
        eids = [ep]
        w62 = []
        for k, (vb, dx) in enumerate([(self.vb1, 70), (self.vb2, 125)]):
            if vb is None:
                continue
            bx = self._bird_x(p, vb, k) if SCN.PLACEMENT_REV >= 4 else p.X + f * dx * s
            if seeds63:
                # v0.63 (SEEDS; vision/flaws_v062.md O1: seeds that fall on a bird, v0.62's pictures 38, 48, 87, 122, and the pictures before). "B": the
                # seeds fall nearly straight down from the hand (above), and both birds stand a step further out, so that the first one's near
                # edge is SEEDS63_GAP past where the seeds land: beside them, not under them. Where the birds do not fit there, they stand where
                # they stood. "O": the trail arcs out 54 units onto the first bird
                eb63 = sc.eid("bird")
                if k == 0:
                    q63 = sc.placed(vb, bx, p.Y + 6, sc.mirror_for(vb, -f)).bbox()
                    sh63 = max(0.0, self.SEEDS63_GAP * s - f * ((q63[0] if f > 0 else q63[2]) - (sx + f * 14 * s)))
                b = sc.put(eb63, vb, bx + f * sh63, p.Y + 6 + k * 6, sc.mirror_for(vb, -f), limit=0.3)
                if b is None:
                    sh63 = 0.0
                    b = sc.put(eb63, vb, bx, p.Y + 6 + k * 6, sc.mirror_for(vb, -f), limit=0.3)
            else:
                b = sc.put(sc.eid("bird"), vb, bx, p.Y + 6 + k * 6, sc.mirror_for(vb, -f), limit=0.3)
            if b and SCN.PLACEMENT_REV >= 10:
                # revision 10: smaller, as flying birds became in v0.10 (pecking birds read as "about
                # knee height ... could be chickens"), keeping the size rule's 3% of the width
                bb_ = b.bbox()
                w62.append((b, b.k, bb_[2] - bb_[0]))
                if (bb_[2] - bb_[0]) * 0.72 >= 0.031 * D.W:
                    b.k *= 0.72
            if b:
                eids.append(b.id)
            elif k == 0 and SCN.PLACEMENT_REV >= 4:
                sc.remove(ep)
                return False
        if SCN.sw62("TWOBIRDS") != "O":
            # v0.62 (TWOBIRDS; vision/flaws_v061.md O4: two birds of different size, pictures 38, 48, 122, and one large red one, 87). "B": both made
            # smaller by one and the same share, as far as 0.72 and as far as the narrower stays 3.1% of the picture wide (set once both
            # stand, so that the second bird still finds its room beside the first). "O": each by 0.72 or not at all, as its own width allowed
            k62 = w62[0][1] * min(1.0, max(0.72, 0.031 * D.W / min(w_ for _, _, w_ in w62)))
            for q, _, _ in w62:
                q.k = k62
        sc.svg(sc.eid("seeds"), "Seeds", seeds, p.Y + 1, (min(sx, sx + f * 100 * s), sy - 6, max(sx, sx + f * 100 * s), p.Y + 10), "setting")
        self.act(self.p, "feeding the birds", ["feeding the birds", "feeding pigeons", "throwing seeds", "feeding birds", "birds"], "birds", eids)
        return True


def _feed_bird_x(self, p, vb, k):
    """Revision 4: x of the k-th bird, its near edge a fifth of its width inside the feeder's reach."""
    sc = self.sc
    f = p.facing() or 1
    s = sz(p.Y)
    pb = p.bbox()
    b = sc.placed(vb, 0, p.Y + 6 + k * 6, sc.mirror_for(vb, -f))
    bb = b.bbox()
    w = bb[2] - bb[0]
    if f > 0:
        x = pb[2] - 0.2 * w - bb[0]
    else:
        x = pb[0] + 0.2 * w - bb[2]
    return x + f * k * 0.85 * w


FeedBirds._bird_x = _feed_bird_x


class IceCream(T):
    id = "ice_cream"
    settings = ("park", "street", "playground")
    # revision 18: never with the dropped ice cream (a teenager eating hers walked toward the boy who dropped his,
    # "maybe to share it")
    exclusive = ("drop_vs_eat",) if SCN.PLACEMENT_REV >= 18 else ()

    def bind(self):
        sc = self.sc
        self.p = sc.person(None)
        pose = sc.rng.choice(["eat_ice_cream", "walk_ice_cream"])
        # revision 13: walking seen side on (turned three-quarters, the stride crossed the legs in a scissor shape under a
        # skirt: "an awkward or impossible stride")
        self.vp = sc.need(self.p, pose, sc.rng.choice(["happy", "content", "smile"]), 90 if (SCN.PLACEMENT_REV >= 13 and pose == "walk_ice_cream") else 45)

    def place(self):
        sc = self.sc
        ep = sc.eid("icecream")
        # revision 38: not so small at the back that the cone is "something small and pink" (templates.ICE40)
        acc = (lambda q: q.bbox()[3] - q.bbox()[1] >= ICE40) if (SCN.PLACEMENT_REV >= 38 and ICE40) else None
        if SCN.PLACEMENT_REV >= 40 and BEG40 == "B":
            # revision 40: not near a begging dog (templates.BEG40)
            acc0 = acc
            acc = lambda q: (acc0 is None or acc0(q)) and not (getattr(sc, "beg_zone40", None) and sc.overlap(sc.beg_zone40, q.bbox()) > 0)
        if not sc.try_put(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1]), accept=acc):
            return False
        self.act(self.p, "eating an ice cream", ["eating ice cream", "ice cream cone", "having an ice cream", "eating a cone"], "ice cream", [ep])
        return True


# TIN51 "B" (revision 48; flaws_v050.md O3): the painter's tin at the heel, where it stood a body's width back ("several steps behind/left of
#   the man"). "O": revision 47's
#   v0.51: B (bench round 1: O's tin "fairly far from him, behind his legs"; B's "by his feet" twice and "at her feet")
TIN51 = __import__("os").environ.get("TPDB_TIN51", "B")


def _paint56():
    """v0.56 (switch PAINT; vision/flaws_v055.md C5): the paint's colour and the darker tone it has on the fence's rails. "O": blue, the colour of
    the garden's house door, a few boards along from the painted ones. "B": pink, a colour no door of the settings has; it goes with the
    cast's pink roller sleeve (castlib.actions.ROLLER56 "B"). Grey 134 on boards at 161 and a lawn at 168 (the blue was 98)."""
    if SCN.sw57("GREYCOL") != "O" and SCN.sw56("PAINT") != "O":
        return PAINT57 + ("pink",)
    return (C["pink"], "#c44f84", "pink") if SCN.sw56("PAINT") != "O" else (C["paint"], "#3557a8", "blue")


# v0.57 (the scene's switch GREYCOL; vision/flaws_v056.md G1): the paint's pink and its darker tone on the rails. "O": v0.56's pink, grey 134,
# which is 27 levels from the bare boards (161) and less from what stands before a fence (v0.56's picture 65, two plant pots at the painted
# boards: grey 134 on 142, and the record was flagged). "B": a deeper pink, grey 108 with 86 on the rails: 53 levels from the bare boards and 60
# from a lawn, and still a colour no door of the settings has. (A deep pink at grey 94, #d0387f, was tried first: nearer to magenta than to the
# roller's sleeve, which the cast draws in the palette's pink.)
PAINT57 = tuple(__import__("os").environ.get("TPDB_PAINT57", "#d9488a,#b9366f").split(","))


def _flat_fence62(sc):
    """v0.62 (the scene's switch FENCETOP; vision/flaws_v061.md O3): an animal has been placed on the garden's fence. "B": the fence gets level
    boards and a flat rail (settings.fence_flat62), and so do boards already painted; a fence painted later is drawn level by PaintFence. "O": the
    pointed boards. The places of the animals are the same in both."""
    if SCN.sw62("FENCETOP") == "O" or sc.S.id != "garden":
        return
    from . import settings as _ST
    fe = next((e for e in sc.S.elements if e["id"] == "fence"), None)
    if fe is None:
        return
    fe["svg"] = _ST.fence_flat62()
    sc.S.anchors["fence_flat62"] = True
    es, a_, k_ = getattr(sc, "paint62", (None, (), {}))
    if es in sc.svgs:
        sc.svgs[es]["svg"] = PaintFence.painted_boards(*a_, flat62=True, **k_)


ROLLER63_Y0 = 652.0        # v0.63 (ROLLER63): the nearest depth to the fence a painter is tried at (the garden's lawn begins at 650)
ROLLER63_TOP = float(__import__("os").environ.get("TPDB_ROLLER63_TOP", "448"))      # the highest the sleeve's top may be (the boards' shoulders are at 440, the level rail's foot at 451)
ROLLER63_SLEEVE = 50.0     # source pixels from the "roller" anchor up to the sleeve's top (measured on the library's `paint` renders at yaw 90: 41 to 51)


class PaintFence(T):
    id = "paint_fence"
    settings = ("garden",)
    exclusive = ("fence_paint",)

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, "paint", sc.rng.choice(["focused", "content"]), 90)

    def place(self):
        sc = self.sc
        A = sc.S.anchors["fence_top"]
        ep = sc.eid("painter")
        for x in sc.rng.sample(range(420, 1300, 40), 18):
            p = sc.placed(self.vp, x, 668, sc.mirror_for(self.vp, sc.rng.choice([1, -1])), eid=ep)
            # v0.63 (the scene's switch ROLLER63; vision/flaws_v062.md O8: "the roller seems to touch the fence from too far away", 3 pictures): "B" the
            # painter as near the fence as the cast's pose allows: from the lawn's back edge (ROLLER63_Y0) forward in small steps, the first depth at
            # which the whole sleeve lies on the boards, its top (ROLLER63_SLEEVE source pixels above the cast's "roller" anchor) at ROLLER63_TOP or
            # lower. "O": v0.62's, from 668 forward in steps of 12 until the anchor is at 480 or lower. (The pose holds the roller above the head, so
            # the painter cannot come nearer without a lower roller in the cast)
            # (a wish: the near place only when it passes the checks below, else v0.62's depth for the same x)
            roller63 = SCN.sw63("ROLLER63") if (SCN.PLACEMENT_REV >= 43 and PAINT45 == "B") else "O"
            if roller63 != "O":
                q63 = sc.placed(self.vp, x, ROLLER63_Y0, p.mirror, eid=ep)
                while q63.anchor("roller")[1] - ROLLER63_SLEEVE * q63.k < ROLLER63_TOP and q63.Y < 716:
                    q63 = sc.placed(self.vp, x, q63.Y + 4, q63.mirror, eid=ep)
                t63 = q63
                if SCN.PLACEMENT_REV >= 44 and PAINT47 == "B":
                    sx63 = q63.anchor("roller")[0] - (q63.facing() or 1) * PAINT47_SLEEVE * q63.k
                    t63 = sc.placed(self.vp, x + (332 + 46 * int((sx63 - 310) // 46) - sx63), q63.Y, q63.mirror, eid=ep)
                if 440 < t63.anchor("roller")[1] < 600 and sc.fits(t63.bbox(), limit=0.15):
                    p = q63
                else:
                    while p.anchor("roller")[1] < 480 and p.Y < 716:
                        p = sc.placed(self.vp, x, p.Y + 12, p.mirror, eid=ep)
            elif SCN.PLACEMENT_REV >= 43 and PAINT45 == "B":
                # revision 43 (templates.PAINT45): a step further forward until the roller lies well below the boards' tops (a tall painter's lay at
                # the top line: "hovers slightly above the fence top line", "held up against the fence top rather than on the part she is painting")
                while p.anchor("roller")[1] < 480 and p.Y < 716:
                    p = sc.placed(self.vp, x, p.Y + 12, p.mirror, eid=ep)
            if SCN.PLACEMENT_REV >= 44 and PAINT47 == "B":
                # revision 44 (templates.PAINT47): the painter a little to one side, at most half a board, so that the roller's middle lies on the
                # middle of its board, straight above that board's wet paint (at a board's edge it lay over the gap beside the blue). The
                # cast's "roller" anchor is the sleeve's leading face: its middle lies PAINT47_SLEEVE source pixels behind it.
                sx_ = p.anchor("roller")[0] - (p.facing() or 1) * PAINT47_SLEEVE * p.k
                x = x + (332 + 46 * int((sx_ - 310) // 46) - sx_)
                p = sc.placed(self.vp, x, p.Y, p.mirror, eid=ep)
            rx, ry = p.anchor("roller")
            # slide so the roller touches the fence (fence front is at depth 615)
            if not (440 < ry < 600) or not sc.fits(p.bbox(), limit=0.15):
                continue
            sc.assets[ep] = p
            self.paint_x = rx
            if SCN.PLACEMENT_REV >= 3:
                # (v0.56, switch PAINT: the paint's colour. And with the cast's level roller, castlib.actions.ROLLER56, which carries a
                # "roller_low" anchor at its sleeve's underside: the paint from just under the sleeve down, so that the sleeve lies on bare
                # wood at the wet paint's edge as revision 43's upright one did)
                stripe = self.painted_boards(rx, ry, p.facing() or 1, col=_paint56()[:2],
                                             top56=(p.anchor("roller_low")[1] - 1.5) if (SCN.sw56("ROLLER") != "O" and p.has_anchor("roller_low")) else None)
            else:       # revision 1-2: a see-through panel that read as a blue sheet hung on the fence
                stripe = f'<rect x="{rx - 60:.1f}" y="{ry - 40:.1f}" width="60" height="{600 - ry + 40:.1f}" fill="{C["paint"]}" fill-opacity="0.85"/>'
                if p.facing() < 0:
                    stripe = f'<rect x="{rx:.1f}" y="{ry - 40:.1f}" width="60" height="{600 - ry + 40:.1f}" fill="{C["paint"]}" fill-opacity="0.85"/>'
            es = sc.svg(sc.eid("paintstripe"), "Freshly painted boards", stripe, 616, (rx - 60, ry - 40, rx + 60, 600), "scored")
            if SCN.sw62("FENCETOP") != "O" or SCN.sw62("ROLLER") != "O":
                # v0.62 (FENCETOP): kept for an animal placed on the fence after the painter, and level at once when one is there already
                # (ROLLER: the roller's own board)
                sc.paint62 = (es, (rx, ry, p.facing() or 1),
                              {"col": _paint56()[:2], "top56": (p.anchor("roller_low")[1] - 1.5) if (SCN.sw56("ROLLER") != "O" and p.has_anchor("roller_low")) else None,
                               "own62": SCN.sw62("ROLLER") if SCN.sw62("ROLLER") != "O" else None})
                sc.svgs[es]["svg"] = self.painted_boards(*sc.paint62[1], flat62=bool(sc.S.anchors.get("fence_flat62")), **sc.paint62[2])
            if SCN.PLACEMENT_REV >= 7:
                # revision 7: a tin of paint at the painter's feet, behind him, or ahead if a post is in the way
                # (p.Y is 668 before revision 43)
                f0, s0 = p.facing() or 1, sz(p.Y)
                for dx in ((-44, 50, -58, 64, -88, 92) if SCN.PLACEMENT_REV >= 48 and TIN51 == "B" else (-58, 64, -88, 92)):
                    tin, tbb = D.paint_tin(x + f0 * dx * s0, p.Y + 12, s0 * 1.3, col=_paint56()[0], v56=SCN.sw56("TRAY") != "O")
                    if sc.air_clear((tbb[0] - 4, tbb[1], tbb[2] + 4, tbb[3])) and sc.fits(tbb, limit=0.05, ignore=(ep,)):
                        sc.svg(sc.eid("painttin"), "Tin of paint", tin, p.Y + 12, tbb, "prop")
                        break
                # v0.64 (the scene's switch TINSIDE; vision/flaws_v063.md, smaller oddities: "the paint tin is a little way off beside the seated
                # boy, not beside the woman painting the fence", picture 4, where the boy was placed after her, against the tin). The tin has
                # room round it, room64 units to each side, above and in front, at the painter's scale. "B": if a figure placed before the
                # painter is in that room, the tin goes to the first of its places where none is. "C": that, and nobody placed later comes
                # into the room (an air zone, as the game of catch keeps); with it picture 4's own seed finds no layout. The tin's own places
                # and their order are v0.63's. "O": no room
                tin64 = next((k_ for k_ in sc.svgs if k_.startswith("painttin")), None) if SCN.sw64("TINSIDE") != "O" else None
                if tin64 is not None:
                    room64 = (26.0, 6.0, 56.0)

                    def zone64(b_):
                        return (b_[0] - room64[0] * s0, b_[1] - room64[1] * s0, b_[2] + room64[0] * s0, b_[3] + room64[2] * s0)

                    def lone64(b_):
                        z_ = zone64(b_)
                        return not any(k_ != ep and min(z_[2], q_.bbox()[2]) > max(z_[0], q_.bbox()[0]) and min(z_[3], q_.bbox()[3]) > max(z_[1], q_.bbox()[1])
                                       for k_, q_ in sc.assets.items())
                    if not lone64(sc.svgs[tin64]["bbox"]):
                        for dx in (-44, 50, -58, 64, -88, 92):
                            tin, tbb = D.paint_tin(x + f0 * dx * s0, p.Y + 12, s0 * 1.3, col=_paint56()[0], v56=SCN.sw56("TRAY") != "O")
                            if lone64(tbb) and sc.air_clear((tbb[0] - 4, tbb[1], tbb[2] + 4, tbb[3])) and sc.fits(tbb, limit=0.05, ignore=(ep,)):
                                sc.svgs[tin64].update(svg=tin, bbox=tbb)
                                break
                    if SCN.sw64("TINSIDE") == "C":
                        sc.airzones.append(zone64(sc.svgs[tin64]["bbox"]))
            self.p_el = (ep, es)
            self.act(self.p, "painting the fence", ["painting the fence", "painting", "paint roller", "painting the wall"], "paint", [ep, es])
            return True
        return False

    @staticmethod
    def painted_boards(rx, ry, f, col=None, top56=None, flat62=False, own62=None):
        """Two boards just ahead of the roller in solid paint, and the board under the roller painted from
        the roller down: paint on the fence boards themselves, not a panel over the fence, and on the side
        away from the painter's body so it stays in view."""
        # (flat62, v0.62, the switch FENCETOP: the same boards, level, under the fence's flat rail, settings.fence_flat62)
        if col is not None and (col[0] != C["paint"] or top56 is not None):
            # v0.56 (switches PAINT and ROLLER): the same boards in the given colour, the roller's own board from top56 down
            x0, step, w = 310, 46, 44
            k0 = int((rx - x0) // step)
            out, full = "", []
            for k in (k0 + f, k0 + 2 * f):
                bx = x0 + k * step
                if 310 <= bx <= 1394:
                    full.append(bx)
                    if flat62:
                        out += D.rect(bx, 451, 44, 164, col[0], 0, D.OW * 0.8)
                        continue
                    out += D.poly([(bx, 440), (bx + 22, 428), (bx + 44, 440), (bx + 44, 615), (bx, 615)], col[0], D.OW * 0.8)
            cx = x0 + k0 * step
            top = max(ry + 14, 444) if top56 is None else max(top56, 444)
            if own62 == "C":
                # v0.62 (the scene's switch ROLLER; vision/flaws_v061.md O10) "C": the roller's own board painted from its top down to the middle of
                # the sleeve, which lies on the wet paint's lower edge (v0.61's picture 04 is then refused: a post hides 21% of the paint)
                end_ = max(ry, 470)
                if flat62:
                    out += D.rect(cx, 451, w, end_ - 451, col[0], 0, D.OW * 0.8)
                else:
                    out += D.poly([(cx, 440), (cx + 22, 428), (cx + w, 440), (cx + w, end_), (cx, end_)], col[0], D.OW * 0.8)
                for y in (480, 565):
                    xs = full + ([cx] if y + 16 <= end_ else [])
                    if xs:
                        lo, hi = min(xs) - 1, max(xs) + w + 1
                        out += D.rect(lo, y, hi - lo, 16, col[1], 2, D.OW * 0.8)
                return out
            if own62 == "B":
                # (ROLLER "B": painted from the middle of the sleeve down, as v0.61's but with half of the sleeve on the paint. "O": from under it)
                top = max(ry, 444)
            out += D.rect(cx, top, w, 615 - top, col[0], 0, D.OW * 0.8)
            for y in (480, 565):
                xs = full + ([cx] if top <= y else [])
                if xs:
                    lo, hi = min(xs) - 1, max(xs) + w + 1
                    out += D.rect(lo, y, hi - lo, 16, col[1], 2, D.OW * 0.8)
            return out
        x0, step, w = 310, 46, 44                      # the garden fence's boards (settings.build_garden)
        k0 = int((rx - x0) // step)
        out, full = "", []
        for k in (k0 + f, k0 + 2 * f):
            bx = x0 + k * step
            if 310 <= bx <= 1394:
                full.append(bx)
                if flat62:
                    out += D.rect(bx, 451, 44, 164, C["paint"], 0, D.OW * 0.8)
                    continue
                out += D.poly([(bx, 440), (bx + 22, 428), (bx + 44, 440), (bx + 44, 615), (bx, 615)], C["paint"], D.OW * 0.8)
        cx = x0 + k0 * step
        top = max(ry - 30, 444)
        if SCN.PLACEMENT_REV >= 43 and PAINT45 == "B":
            # revision 43 (templates.PAINT45): from below the roller down; the blue roller lies on bare wood, at the wet paint's edge
            top = max(ry + 14, 444)
        out += D.rect(cx, top, w, 615 - top, C["paint"], 0, D.OW * 0.8)
        # the rails across the painted boards are painted too
        for y in (480, 565):
            xs = full + ([cx] if top <= y else [])
            if xs:
                lo, hi = min(xs) - 1, max(xs) + w + 1
                out += D.rect(lo, y, hi - lo, 16, "#3557a8", 2, D.OW * 0.8)
        return out


# v0.65 (RUNBENCH; vision/flaws_v064.md, picture 69: the runner behind a bench, his feet 18 units above its top rail, "could be read as about to
# jump over it"). "O": no rule. "B": the runner is not set down straight behind a bench with its top close under his feet: where his box, a
# sixth of his height wider on each side, stands over the bench's, the bench's top is more than RUNBENCH65 of his height below his feet, or
# above them (he is then beside or in front of it, as before).
RUNBENCH65 = 0.35


# v0.66 (RUNBENCH; vision/flaws_v065.md R6, picture 69, the same picture and remark as v0.64's: "(less likely) as about to leap over it").
# "B": v0.65's rule (RUNBENCH65, above, which v0.65 left off and untested), acting from revision 60; where it refuses the one place the
# first eighty spots gave the runner, RUNBENCH66_MORE more spots are tried for him before the layout is given up. "O": no rule.
# NOT TAKEN (vision/isolation_v066.md): the runner tied to the bench in 7 of 24 readings, then 0 of 24; but another thing said to stand
# oddly or in his way 0, then 7 (a flower bed in 5), in pictures that were planned anew where the rule found him no place.
RUNBENCH66_MORE = 240


def _run_bench66(sc, p):
    """RUNBENCH: may the runner p stand here? Not straight behind a bench with its top close under the feet."""
    e = next((e_ for e_ in sc.S.elements if e_["id"] == "bench" and e_.get("bbox")), None)
    if e is None:
        return True
    q, b = e["bbox"], p.bbox()
    h = b[3] - b[1]
    return not (b[0] - h / 6 < q[2] and b[2] + h / 6 > q[0] and p.Y - 10 <= q[1] <= p.Y + RUNBENCH65 * h)


# v0.67 (the scene's switch RUNNEAR of sw67; vision/flaws_v066.md R2, picture 69 for the third time: "about to run into or jump over it").
# The list's lead is his depth, not the bench. In v0.66's screen and drawing test a jump, a leap or a hover was offered where his ground
# line stood at Y 669 to 702 (12 of 24 readings, and the screen's own; at 636 two of five had him float) and never where it stood at 884
# to 991 (0 of 21 readings); no picture had him between. But in the foreground that test's readers had him run into or trample the park's
# flower bed (5 of 19 readings: 4 of 5 with the bed 2 units ahead of his front edge, 1 of 4 with it 0.64 of his height ahead, and at 0.57
# two of five named it as where he heads) and run into, through or bump into the woman who feeds the birds (4: three of five with her
# 1.28 heights ahead and her birds 1.67 to 1.86, the other two of those five had him startle the birds). No picture shows a thing ahead
# of him of which nothing is said, so the readings give no distance; RUNNEAR67_AHEAD is the list's own figure.
# "B": the runner is set down in the foreground with his way clear:
#   his ground line at RUNNEAR67_Y or lower in the picture (880 is also the line in front of the park's bench, and every setting's bench
#   stands behind it);
#   his box and his shadow off the flower bed's box, and nothing in the box ahead of him (_run_way67: from his front edge RUNNEAR67_AHEAD of
#   his height forward, from his head down to his ground line): no figure, animal or seeds of another event, no bed, no bench. What is
#   placed after him keeps out of that box as out of a walker's lane (it is added to scene.lanes), the fillers too (a bin, a rock);
#   and a place where scene.heads_off62 leaves him (_run_stays67). When the picture stands it moves a figure whose head lies across the
#   pond's front edge, or whose box meets the pond's outline, by up to 70 units in depth or 420 to the side, and a runner set down in
#   front of the pond with his way clear was then carried to where it was not ("W" is "B" without this line).
# First those of the usual eighty spots that keep all this, in their own order, so that a runner whom v0.66 set down there keeps his
# place; then RUNNEAR67_MORE more spots on that strip for him alone (as far from the picture's sides as the usual spots, his middle 110
# units or more; the random state put back, so that whoever is placed after him is dealt the spots v0.66 dealt); and as the last try the
# eighty spots with no rule, which is v0.66's own place for him, and nothing is kept out of his way there: the rule gives no layout up.
# `near67` of the template says which of the three placed him ("rule", "more", "last"). "D": the depth alone, in the first two tries.
# "T": as "B", and no tree drawn in the box ahead of him. In the park the ground that "B" leaves him lies between the pond and the big
# tree: placed first he runs at its trunk in 11 of 14 places of the first two tries (the trunk 0.06 to 0.83 of his height ahead, its foot
# 120 to 200 units behind his line), and placed after the woman who feeds the birds, in a park with a bench, his hand is 11 to 19 units
# short of the trunk or over it in 5 of 6 pairs. With "T" the last try draws 10 and 8 of 12 where "B" draws 4 and 6, and the others
# stand at the picture's side.
# "O": v0.66's placing.
# (Not tried: the other way of running. In v0.66's picture 69 the only foreground place has him run at the woman who feeds the birds.)
# TAKEN, "B" (v0.67's test, vision/isolation_v067.md; the counts are in scene.py's header for revision 61). "W", "D" and "T" were not
# tested by readers.
RUNNEAR67_Y = float(__import__("os").environ.get("TPDB_RUNNEAR67_Y", "880"))
RUNNEAR67_MORE = 240
RUNNEAR67_AHEAD = float(__import__("os").environ.get("TPDB_RUNNEAR67_AHEAD", "1.5"))


def _run_way67(sc, p, f, ep):
    """RUNNEAR: the box ahead of the runner p (element ep) who runs to the side f, or None where his way is not clear. The box reaches from
    his front edge RUNNEAR67_AHEAD of his height forward (cut at the picture's side) and from his head down to his ground line. Not clear:
    his own box or his shadow on the flower bed's box; or in the box ahead the bed, the bench, a figure or an animal, a thing that another
    event drew (seeds), a filler (a bin). The pond is not asked."""
    b = p.bbox()
    h = b[3] - b[1]
    x0, x1 = (b[2], min(float(D.W), b[2] + RUNNEAR67_AHEAD * h)) if f > 0 else (max(0.0, b[0] - RUNNEAR67_AHEAD * h), b[0])
    way = (x0, b[1], x1, max(p.Y, b[1] + 1.0))
    cx, cy, rx, ry = p.own_shadow()
    own = (min(b[0], cx - rx), b[1], max(b[2], cx + rx), max(b[3], cy + ry))

    def hit(a, q):
        return min(a[2], q[2]) > max(a[0], q[0]) and min(a[3], q[3]) > max(a[1], q[1])
    for e in sc.S.elements:
        if e.get("bbox") and ((e["id"] in ("flowers", "bench") and hit(way, e["bbox"])) or (e["id"] == "flowers" and hit(own, e["bbox"]))):
            return None
    if any(k != ep and hit(way, a.bbox()) for k, a in sc.assets.items()):
        return None
    if any(k != ep and e.get("bbox") and (e["role"] == "filler" or (k in sc.ev_of and e["role"] in ("scored", "setting"))) and hit(way, e["bbox"])
           for k, e in sc.svgs.items()):
        return None
    return way


# v0.69 (the scene's switch RUNLAST of sw69; vision/flaws_v068.md R1, picture 112 = T3_park_s23030: "so close behind the bench that he
# could look like he is leaping over it"; v0.66's readers of the same pixels had it too, v0.67's did not). RUNNEAR's last try sets the
# runner down on v0.66's own place, and in that one picture of the screen v0.66's place stands straight behind the park's bench with its
# top close under his feet (RUNBENCH65's test, _run_bench66). "B": where v0.66's place fails that test, the last try is the first of the
# usual eighty spots that passes it, with every other test of v0.66's place (accept, the lanes), then of RUNBENCH66_MORE more spots at any
# depth (the random state put back, so that whoever is placed after him is dealt what v0.68 dealt); where none does, v0.66's place as before.
# The layout is never given up for it (v0.66's RUNBENCH gave it up, and the pictures planned anew had him run at a flower bed).
# "C": where v0.66's place fails that test, the layout is given up, and the picture is planned anew ("let the cell move").
# "O": v0.68's last try, v0.66's place whatever stands under it.


def _run_stays67(sc, p):
    """RUNNEAR: will scene.heads_off62 leave the runner p where he is set down? (It moves a figure whose head lies across the front edge of
    the pond or of the stall, and since v0.63 one whose box meets the pond's outline, that one by up to 420 units to the side.)"""
    if SCN.sw62("HEADEDGE") == "O" or sc.setting_id not in ("park", "street"):
        return True
    return not sc.head_edge62(p) and not (SCN.sw63("POND") != "O" and sc.body_edge63(p))


class Run(T):
    id = "run"
    settings = ("park", "street", "playground")
    exclusive = ("drop_vs_run",) if SCN.PLACEMENT_REV >= 18 else ()

    def bind(self):
        sc = self.sc
        self.p = sc.person(("adult", "teen"))
        self.vp = sc.need(self.p, "run", sc.rng.choice(["determined", "happy", "focused"]), 90)

    def place(self):
        sc = self.sc
        ep = sc.eid("runner")
        want = sc.rng.choice([1, -1])
        got = {}

        def accept(p):
            if SCN.PLACEMENT_REV < 17:
                return True
            if SCN.sw65("RUNBENCH") != "O":
                # v0.65 (RUNBENCH, above): not straight behind a bench with its top close under the feet
                e65 = next((e_ for e_ in sc.S.elements if e_["id"] == "bench" and e_.get("bbox")), None)
                if e65 is not None:
                    q65, b65 = e65["bbox"], p.bbox()
                    h65 = b65[3] - b65[1]
                    if b65[0] - h65 / 6 < q65[2] and b65[2] + h65 / 6 > q65[0] and p.Y - 10 <= q65[1] <= p.Y + RUNBENCH65 * h65:
                        return False
            # revision 17: motion lines streaming back from the runner (without them a runner on the grass read as
            # "striding or jogging", "walking briskly")
            svg, bb = self.speed_lines(p, want)
            if not sc.fits(bb, limit=0.03, ignore=(ep,)) or not sc.air_clear(bb, 6):
                return False
            # (and off the pond: drawn on the water, the lines made a runner on the shore "running in or out of the water";
            # and the runner and the lines clear of the fruit stall: lines on its counter looked like marks on the wood, and a
            # man running from the stall like one who had snatched something from it)
            if not sc.setting_clear(bb, only=("pond", "stall")) or not sc.setting_clear(p.bbox(), only=("stall",)):
                return False
            if SCN.sw66("RUNBENCH") != "O" and not _run_bench66(sc, p):
                # v0.66 (RUNBENCH, above), asked last, so that it is known when the rule alone refused a place
                got["bench66"] = got.get("bench66") or sc.lanes_ok(p)
                return False
            got["lines"] = (svg, bb)
            return True
        if SCN.sw67("RUNNEAR") != "O":
            # v0.67 (RUNNEAR, above): in the foreground with his way clear ("D": in the foreground); v0.66's own place is the last try
            way67 = SCN.sw67("RUNNEAR") != "D"

            def near67(p):
                if not accept(p):
                    return False
                got["way67"] = _run_way67(sc, p, want, ep) if way67 else None
                if way67 and (got["way67"] is None or not (SCN.sw67("RUNNEAR") == "W" or _run_stays67(sc, p))):
                    return False
                # ("T": and no tree drawn in the box ahead of him; see the note on "T" above)
                return SCN.sw67("RUNNEAR") != "T" or sc.setting_clear(got["way67"], only=("tree", "tree_small"))
            spots67 = self.stand_spots()
            self.near67 = "rule"
            p67 = sc.try_put(ep, self.vp, [q for q in spots67 if q[1] >= RUNNEAR67_Y], want_face=want, accept=near67)
            if not p67:
                # (v0.66's place for him is looked up first, and nothing is placed by it: where the eighty spots hold none, the layout is
                #  given up as v0.66 gave it up. With the more spots tried there as well, v0.66's picture 107 took its first layout and
                #  not its seventh.)
                old67 = []
                sc.try_put(ep, self.vp, spots67, want_face=want, accept=lambda p: bool(not old67 and accept(p) and sc.lanes_ok(p) and old67.append(p)))
                if not old67:
                    return False
                st67 = sc.rng.getstate()
                more67 = self.stand_spots(y_range=(RUNNEAR67_Y, D.H - 12), n=RUNNEAR67_MORE)
                sc.rng.setstate(st67)
                self.near67 = "more"
                p67 = sc.try_put(ep, self.vp, more67, want_face=want, accept=near67)
                if not p67:
                    self.near67 = "last"
                    last69 = [(old67[0].X, old67[0].Y)]
                    if SCN.sw69("RUNLAST") != "O" and not _run_bench66(sc, old67[0]):
                        # v0.69 (RUNLAST, above _run_stays67): v0.66's place is straight behind a bench with its top close under his feet
                        if SCN.sw69("RUNLAST") == "C":
                            return False
                        alt69 = []
                        st69 = sc.rng.getstate()
                        sc.try_put(ep, self.vp, spots67, want_face=want,
                                   accept=lambda p: bool(not alt69 and accept(p) and sc.lanes_ok(p) and _run_bench66(sc, p) and alt69.append(p)))
                        if not alt69:
                            sc.try_put(ep, self.vp, self.stand_spots(n=RUNBENCH66_MORE), want_face=want,
                                       accept=lambda p: bool(not alt69 and accept(p) and sc.lanes_ok(p) and _run_bench66(sc, p) and alt69.append(p)))
                        sc.rng.setstate(st69)
                        if alt69:
                            self.last69, last69 = True, [(alt69[0].X, alt69[0].Y)]      # (near67 stays "last": nothing is kept out of his way)
                    p67 = sc.try_put(ep, self.vp, last69, want_face=want, accept=accept)
            if not p67:
                return False
            if way67 and self.near67 != "last":
                # and what is placed after him keeps out of the box ahead of him as out of a walker's lane (scene.rev14_ok; a filler too)
                sc.lanes.append((got["way67"], sc.placing))
        else:
            if SCN.sw66("RUNBENCH") != "O":
                p66 = sc.try_put(ep, self.vp, self.stand_spots(), want_face=want, accept=accept)
                if not p66 and got.get("bench66"):
                    # v0.66 (RUNBENCH): the rule refused a place and the eighty spots held no other. More spots for the runner alone, so that
                    # the layout and all that is placed before him are kept (v0.65's picture 69 took another layout without this, and its fed
                    # birds came to stand just above the bench's top rail)
                    p66 = sc.try_put(ep, self.vp, self.stand_spots(n=RUNBENCH66_MORE), want_face=want, accept=accept)
                if not p66:
                    return False
            else:
                if not sc.try_put(ep, self.vp, self.stand_spots(), want_face=want, accept=accept):
                    return False
        if "lines" in got:
            svg, bb = got["lines"]
            sc.airzones.append(bb)      # and nobody placed later stands in them
            sc.svg(sc.eid("speedlines"), "Motion lines behind the runner", svg, sc.assets[ep].Y + 1, bb, "setting")
        self.act(self.p, "running", ["running", "jogging", "out for a run", "exercising"], "running", [ep])
        return True

    @staticmethod
    def speed_lines(p, want, rows=((0.27, 40, 7), (0.40, 54, 9), (0.53, 36, 7))):
        """Three short lines trailing from the runner's back at shoulder, waist and hip height, each starting a few
        pixels behind the outline at its height. (rows: (height as a share of the figure, length, gap) for each line; revision 45's
        walker about to trip has two shorter ones.)"""
        from . import compose as K
        import numpy as np
        b, s = p.bbox(), sz(p.Y)
        h = b[3] - b[1]
        m = K.asset_mask(p, False)
        svg, xs, ys = "", [], []
        for fy, L, off in rows:
            y = b[1] + fy * h
            row = m[min(m.shape[0] - 1, int(y * K.MASK_SCALE))]
            cols = np.nonzero(row)[0]
            if cols.size:
                back = (cols.min() if want > 0 else cols.max()) / K.MASK_SCALE
            else:
                back = b[0] if want > 0 else b[2]
            x0 = back - want * off * s
            x1 = x0 - want * L * s
            svg += f'<path d="M {D.P(x0, y)} L {D.P(x1, y)}" fill="none" stroke="{D.OUT}" stroke-width="{2.6 * s:.1f}" stroke-linecap="round" stroke-opacity="0.75"/>'
            xs += [x0, x1]
            ys.append(y)
        return svg, (min(xs) - 3, min(ys) - 4, max(xs) + 3, max(ys) + 4)


class Wave(T):
    id = "wave"

    def bind(self):
        sc = self.sc
        self.p = sc.person(None)
        # revision 12: a child waves facing us, the arm up and out to the side clear of the head (turned three-quarters,
        # a child's raised hand sat by the head or the bun of hair: "waving or listening", "holding a phone to her ear")
        yaw = 0 if (SCN.PLACEMENT_REV >= 12 and sc.lib.kind(self.p) == "child") else 45
        self.vp = sc.need(self.p, "wave", sc.rng.choice(["smile", "happy"]), yaw)

    def place(self):
        sc = self.sc
        ep = sc.eid("waver")
        if SCN.PLACEMENT_REV >= 6:
            return self.place_at_someone(ep)
        if not sc.try_put(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1])):
            return False
        self.act(self.p, "waving", ["waving", "waving hello", "saying hello", "waving goodbye"], "waving", [ep])
        return True

    def place_at_someone(self, ep):
        """Revision 6: wave toward another person in the picture, with two short motion arcs beside the
        raised hand (one raised arm on its own read as leaning, waving or scratching the head)."""
        sc = self.sc
        others = [q for k, q in sc.assets.items() if q.family.startswith("person.")]
        rev13 = SCN.PLACEMENT_REV >= 13
        if rev13:
            # revision 13: wave only at someone simply going about their day (the person of a plain event), never at
            # someone in the middle of a mishap or a puzzle (an older man waving toward a woman whose hose had stopped,
            # a goat on it, read as "scratching his head ... looking puzzled": the mishap he faced made the raised
            # hand a reaction to it)
            tpl = {t.ev: t for t in sc.templates if t.ev}
            calm = {k for k in sc.assets if tpl.get(sc.ev_of.get(k)) is not None and tpl[sc.ev_of[k]].kind == "event"
                    and tpl[sc.ev_of[k]].id != self.id}
            others = [q for k, q in sc.assets.items() if q.family.startswith("person.") and k in calm]
            if not others:
                return False
            odd = [b for k, b, _ in sc.scored_boxes(ignore=(ep,)) if tpl.get(sc.ev_of.get(k)) is not None and tpl[sc.ev_of[k]].kind != "event"]
        for X, Y in self.stand_spots(n=160 if rev13 else 120):
            if SCN.PLACEMENT_REV >= 16 and Y < 650:
                # revision 16: no waver at the far back, where the waving hand is a few pixels across (a small girl far
                # back on a park path, her hand on the hedge line, was "holding a string ... or just a wave")
                continue
            if others:
                tgt = min(others, key=lambda q: abs(q.X - X) + 3 * abs(q.Y - Y))
                if not (180 <= abs(tgt.X - X) <= 700 and abs(tgt.Y - Y) <= 160):
                    continue
                want = 1 if tgt.X > X else -1
                if rev13:
                    # and nothing of a mishap or a puzzle between the waver and that person, or right behind the waver
                    s_ = sz(Y)
                    tb = tgt.bbox()
                    lo, hi = (X - 70 * s_, tb[2]) if tgt.X > X else (tb[0], X + 70 * s_)
                    corridor = (lo, min(tb[1], Y - 190 * s_), hi, max(tb[3], Y) + 10 * s_)
                    if any(sc.overlap(corridor, b) > 0 for b in odd):
                        continue
            else:
                want = sc.rng.choice([1, -1])
            p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, want), eid=ep)
            if not sc.fits(p.bbox()):
                continue
            hands = [p.anchor(k) for k in ("hand_R_grip", "hand_L_grip") if p.has_anchor(k)]
            if not hands:
                continue
            hx, hy = min(hands, key=lambda h: h[1])       # the raised hand
            s = sz(Y)
            side = 1 if hx >= p.X else -1
            arcs = ""
            if SCN.PLACEMENT_REV >= 12:
                # revision 12: one arc on each side of the hand, as it swings to and fro (two arcs on one side of a hand
                # by the head read as sound: "waving or listening", "snapping her fingers or calling out")
                # (short arcs, well apart: two long ones closed round the hand into "a faint thin circle or ring", "a small
                # green round object")
                for sd in (1, -1):
                    r = 24 * s
                    c_, s_ = math.cos(math.radians(32)), math.sin(math.radians(32))
                    arcs += f'<path d="M {D.P(hx + sd * r * c_, hy - r * s_)} A {r:.1f} {r:.1f} 0 0 {1 if sd > 0 else 0} {D.P(hx + sd * r * c_, hy + r * s_)}" fill="none" stroke="{D.OUT}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round" stroke-opacity="0.75"/>'
                abb = (hx - 27 * s, hy - 15 * s, hx + 27 * s, hy + 15 * s)
            else:
                for k in range(2):
                    r = (16 + 9 * k) * s
                    cxa = hx + side * 4 * s
                    arcs += f'<path d="M {D.P(cxa + side * r * 0.5, hy - r * 0.87)} A {r:.1f} {r:.1f} 0 0 {1 if side > 0 else 0} {D.P(cxa + side * r * 0.5, hy + r * 0.87)}" fill="none" stroke="{D.OUT}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round" stroke-opacity="0.75"/>'
                abb = (hx - 4 * s if side > 0 else hx - 34 * s, hy - 24 * s, hx + 34 * s if side > 0 else hx + 4 * s, hy + 24 * s)
            if not sc.fits(abb, limit=0.03, ignore=(ep,)) or not sc.air_clear(abb, 6):
                continue
            if SCN.PLACEMENT_REV >= 16 and not sc.outline_clear((hx - 36 * s, hy - 30 * s, hx + 36 * s, hy + 30 * s)):
                # revision 16: the hand and its motion arcs against plain ground, wall or sky, never on a line of the
                # backdrop (the hedge line running from a raised hand read as a string she was holding)
                continue
            if SCN.PLACEMENT_REV >= 9:
                # revision 9: nothing of another event in the air above the raised hand, and no kite string near
                # it (a woman waving under the kite caught in the tree seemed to reach for it)
                col = (hx - 90 * s, 0, hx + 90 * s, hy)
                if any(sc.overlap(col, b) > 0 for k, b, _ in sc.scored_boxes(ignore=(ep,))):
                    continue
                # nor a tree over it (a woman waving under the tree with the fish in it)
                if not sc.setting_clear(col, only=("tree", "tree_small")):
                    continue
                if any(math.hypot(ax + (bx - ax) * t / 10 - hx, ay + (by - ay) * t / 10 - hy) < 60 * s
                       for (ax, ay), (bx, by) in getattr(sc, "strings", []) for t in range(11)):
                    continue
            sc.assets[ep] = p
            if SCN.PLACEMENT_REV >= 9:
                # revision 9: and no one placed later stands against the waver (a catcher reaching out right in
                # front of a waving man made the two read as one group)
                pb = p.bbox()
                sc.airzones.append((min(pb[0], abb[0]) - 40 * s, min(pb[1], abb[1]), max(pb[2], abb[2]) + 40 * s, pb[3]))
            sc.svg(sc.eid("wavelines"), "Motion lines by the waving hand", arcs, Y + 1, abb, "setting")
            self.act(self.p, "waving", ["waving", "waving hello", "saying hello", "waving goodbye", "waving at someone"], "waving", [ep])
            return True
        return False


# ---------------------------------------------------------------- animal events
# v0.29 bench (vision/isolation_v029.md): the letters are what the bench compared, and the defaults what it chose
SLEEP29 = "C"       # the sleeping dog: O curled up, B chin on both paws facing out, C the same turned three-quarters
TRIP29 = "W"        # the trip's obstacle: O on the line of the stride, L a little nearer the viewer, W a wide box across the line, P a plank across it (it "stands at a lean, on its narrow end")
TRIP_OBJ29 = None   # (the bench: this obstacle every time)
DUCK29 = "L"        # the duck: O upright with crumbs ahead of it, B its neck out and its bill at a crumb, L its head bent down over a crumb just ahead of it
DOOR29 = "B"        # the dog at the door: O in front of it facing out, B beside it turned toward it
HOSE29 = "B"        # the hose in hand: O a tight arc and an upright run, B slack waves and a hang from the fist
BULGE29 = "B"       # the stopped hose's swelling: O as it was, B slimmer with no highlight
FISH29 = "B"        # the fish in the tree: O on the leaves, B on a limb
LADDER_LAMP29 = 160 # how far the ladder keeps from a lamp post, each side of it
HOSE30 = "V"        # the hose at the fist: O a square piece over the joint, U the hose itself in front of the figure, up to the fist, V that, and hanging from the fist as a rope hangs
HOSE33 = "O"        # v0.33, from the bench, left as it was: the stopped hose past the pinch. O under the animal's front feet as well; F dipping in front of them, so only the
                    # pinching foot is on the hose; P that, and the hose flattened wider under the foot (vision/isolation_v033.md)
FISH30 = "E"        # the limb under the fish: O as the ball's on a bare crown, G and the leaves the ball's crown has, E no other arm, F that, and running on past the fish
TRIP_W30 = 72       # the trip's long box, across the walker's line
TRIP_LANE30 = 380   # how far along her way the ground stays clear beyond the obstacle
CRUMB30 = "W"       # the thrown crumbs: O where they fall, W only those on the water


# v0.39 (revision 37): animals at more angles than profile (Sam, Nov 7: "overly profile to the camera"; 34 of the 39 quadruped and bird cut-outs in the
# v0.37 library were in profile, because every template asked for 90). Each template's animal draws its yaw from these, seed-driven; every one has
# a direction (facing() is 0 only face-on, which no template here takes), so mirror_for still points it at what it looks at. Kept at 90: the cat on
# the fence and the stalking cat on it (the fence runs across the picture), the reading dog (its paws on the paper were benched in profile),
# the birds and ducks (read well), the sleepers (as revisions 11 and 27 set them). By the bench (vision/isolation_v039.md): YAW39 "O" keeps 90.
YAW39 = "B"
ANIMAL_YAWS = {"walk_dog": (90, 45), "ice_cream_drop": (90, 45), "dog_begs": (90, 45), "paint_tracks": (90, 45), "dog_playing": (90, 45),
               "goat_grazing": (90, 45, 135), "cat_stalks_bird": (90, 45), "blocked_hose": (90, 45, 135)}
YAW_FORCE = {}       # (an isomorph's animals take the yaws of its partner's, batch.build_isomorph)
# v0.40 (revision 38): the goat's tuft ahead of its muzzle and behind its head ("O" as revision 37); the ice-cream eater's least height in px (0: any)
TUFT40 = "B"
ICE40 = 170
# v0.41 (revision 39): the floating box hangs level ("L"; "O" tilted, "tilted as if tumbling", read as "falling or thrown in"); with a heap of dry
# leaves drawn, the setting's trees turning ("A"; "O" green, "brown autumn leaves, while all the trees ... are fully green")
BOX41 = "O"       # v0.41 bench (vision/isolation_v041.md): O
SEASON41 = "O"    # v0.41 bench (vision/isolation_v041.md): O
AUTUMN41 = ("#d9a23a", "#c9782f", "#e3b54c")
AUTUMN41_EDGE = "#9a5a24"
# v0.42 (revision 40; figure-fixes-v041.md items 1 and 9, vision/flaws_v041.md R1 and O1), each "O" as revision 39:
# GOAT42 "T": the grazing goat tethered, a rope from its collar (TPDB_GOAT42 "C") to a peg in the ground in front of it (out of place in seven v0.41
#   pictures: "a goat in a public park is unusual"; a tether makes it somebody's goat)
# BIRD42 "B": the songbirds and the duck at 45 as well as 90, in the templates where they need no direction (ANIMAL_YAWS40; 34 of 39 animal cut-outs
#   were in profile in v0.37, and after revision 37 the birds still were)
# KINK42 "K": the stopped hose crimped where the paw stands on it, a flat band with creases and a sharp fold just past it ("I cannot see a clear kink,
#   so it could also simply be turned off", v0.41 picture 84)
# BEG40 "B": no one else with an ice cream near the begging dog (revision 26's zone of 120 units, which a walker in front passed: "I can't tell who
#   the dog is begging from ... Both have ice cream", v0.41 picture 55)
GOAT42 = "T"      # v0.42 bench (vision/isolation_v042.md): T
BIRD42 = "B"      # v0.42 bench: B
KINK42 = "O"      # v0.42 bench: O, the fold read as "a separate stray bit", and v0.41's hose already read as blocked under the paw
BEG40 = "B"       # (a placement rule, read in the design tests)
ANIMAL_YAWS40 = {"bird_perched": (90, 45), "feed_birds": (90, 45), "bird_steals": (90, 45), "ducks_swimming": (90, 45)}
# (the angles drawn but drawn at 90 instead: the dog walked at 45 never placed, its lead from the walker's hand crossing the dog's back to the collar
# at every spot, which revision 12 forbids; 12 probes in four settings, 1893 lead curves, none clear. Dropped as the gate drops an angle, the draw
# kept so that the records that drew 90 rebuild as they were)
UNPLACED = {("walk_dog", 45)}
# v0.43 (revision 41; figure-fixes-v042.md items 1, 2, 4, 6 and 8, vision/flaws_v042.md R1, R2, O4 and O5), each "O" as revision 40:
# TRIP43 "B": the reading dog kept out of a zone round the trip's walker and box, and away from anyone reading as they walk (in v0.42's picture 51 it sat
#   just behind the boy reading as he walked, and the box "has no obvious owner or purpose": two readers side by side split the cue)
# READ43 "A" or "B", with the cast's TPDB_READ43: "A" the paper laid open flat on the ground under the forepaws of a dog lying down ("down_read"); "B"
#   the paper's foot on the ground in front of the sitting dog and its top under the forepaws, leaning on them (held up by the forepaws alone, it
#   "stands upright on its own", three v0.42 descriptions)
# HOSE43 "B": the animal on the stopped hose a dog (a goat on it in a back garden was "unusual", v0.42 picture 30, the one goat with no tether)
# CAT43 "B": the stalking cat in profile only; "C": at 90 and 135 (at 45 its legs "bunched together in a tangle of lines", on the bench in v0.41 and
#   v0.42 and in the screens; two redraws of the legs stayed tangled)
# BEGX43 "B": the begging dog's mouth closed and its eyes open ("neutral"; its nose up with the tongue out read "howling" on the v0.42 bench)
# TETHER43 "R": the goat's rope slack, bowed out from the collar and lying in a loose curve on the grass to a knot round the foot of the peg (an even
#   arc from the collar to the peg's top read as "a J-shaped hook or walking-stick handle" and "a rigid wire or stick", v0.43 bench round 1)
TETHER43 = "R"    # v0.43 bench (vision/isolation_v043.md): R
TRIP43 = "B"      # (a placement rule, read in the design tests)
READ43 = "A"      # v0.43 bench: A
HOSE43 = "B"      # (a placement rule)
CAT43 = "B"       # v0.43 bench: B, at 135 the legs as tangled as at 45
BEGX43 = "B"      # v0.43 bench: B
ANIMAL_YAWS41 = {"cat_stalks_bird": (90, 135)}
# v0.44 (revision 42; figure-fixes-v043.md items 1 to 3, figure-review-v043.md items 4, 5 and 7, vision/flaws_v043.md R1, R2 and O1), each "O" as
# revision 41:
# READ44 "A": the reading dog sitting up (the cast's TPDB_READ44), its paper hung from its raised forepaws by the top edge, larger, its foot clear of
#   the ground; the dog in the front half of the picture, off the path and at least 400 px from any other dog. "G": as A, in reading glasses (the
#   "read" expression). Lying over a paper on the ground it was "lying on an open newspaper" in four of five v0.43 pictures, and small, far back or on
#   the path beside another dog in all five
# LEAD44 "B": the waiting dog's lead yellow, not its collar's colour nor the door's, hanging from its mouth to a loop held clear of the ground (red on the
#   red collar, it was "attached" to the collar and "lying loose in a loop on the ground", v0.43 picture 55)
# GOAT44 "B": the grazing goat in the park only, and never at 135 (in gardens "unusual", and from behind at 135 twice "possibly a sheep", its beard
#   and horns hidden)
# CAT44 "B": the stalking cat at least its own length clear of a tree (in front of a dark canopy its face was a blob, probe s23037)
# BAL44 "B": the lost balloon high above the reaching hand on a string at least nine-tenths of the child's height, its free end clear of everything
#   for 60 px and curled (about 80 px above the held bunch, its string's end landed on a bicycle's handlebar, the hedge, between two players)
READ44 = "G"      # v0.44 bench (vision/isolation_v044.md): G
READ44T = "T"     # (with READ44: "T" the paper tilted 9 degrees about the paws, its far side sagging) v0.44 bench round 2: T
LEAD44 = "B"      # v0.44 bench round 2: B, yellow (green read as "a garden hose"; yellow on the ground "possibly a thin yellow hose")


class _Ex44:
    """Revision 42 (templates.READ44): a template's exclusive resources, with "tan_dog" when the reading dog sits up. The reading dog is then always the
    tan dog (its raised paws hang the paper clear of the ground; the white dog's are too low), so it and the dog by the door, who wants the tan dog
    too, are never drawn together (scene.animal keeps the tan dog from every other dog event). Read when the planner asks, so a switch set at run time
    counts."""

    def __init__(self, base):
        self.base = base

    def __get__(self, obj, cls):
        return self.base + (("tan_dog",) if SCN.PLACEMENT_REV >= 42 and READ44 in ("A", "G") else ())
GOAT44 = "B"      # (a placement rule)
CAT44 = "B"       # (a placement rule)
BAL44 = "B"       # v0.44 bench: B
# v0.45 (revision 43; vision/flaws_v044.md), each "O" as revision 42:
# BAL45 "B": the lost balloon's string ends well above the reaching hand, a third of a head and more clear of the fingertips (a finger's width above
#   them the child was "holding the string by its very tip, or has just let go", v0.44 picture 44); the curled end clear of the top line of the
#   setting's fence (bench round 1: on the playground railing's top line it "could look like it is tied to or caught on the fence")
BAL45 = "B"  # v0.45 bench (vision/isolation_v045.md): B
# RAIL45 "B" (design test 4): on a railing, which is bars and rails all over, the curled end lies nowhere on it: above its top bar or on the grass
#   below its foot (under the playground railing's lower rail the end was "a small curl/hook just above the fence rail, which is a little
#   odd-looking"); "O": only the railing's top line is kept clear
RAIL45 = "B"  # v0.45 design tests (vision/design_tests_v045.md): B
# CURL45 "B" (design test 4, both readings): the lost balloon's string hangs loose in a slow wave that grows toward its free end; "O" as revision 42,
#   a straight string with a small curl at its end ("a small curl/hook", "looks like a hook rather than a loose end"). The balloon's box is the same.
CURL45 = "B"  # v0.45 design tests (vision/design_tests_v045.md): B
# WOOD45 "B" (my look at the set's garden isomorphs): over the garden's wooden fence, boards with dark gaps and two rails, the string's free end is
#   lifted until it lies clear above the pickets' tops, on the hedge, and a child whose hand would then be more than WOOD45_GAP px below it at full
#   size is not stood there (in T4_garden_s27111_iso the string ran down a board gap and ended at the upper rail, as if it ran into the fence);
#   "O": only the fence's top line is kept clear
WOOD45 = "B"  # v0.45 set (vision/isolation_v045.md, Taken): B
WOOD45_GAP = 200
# READ45 "B" (after the v0.45 screen): the reading dog's paper drawn READ45_IN toward the dog and READ45_UP higher (at the dog's scale), so the
#   forelegs cross the near page and the paws lie on it, below its top edge (hung from the paw tips by its corner it "seems to be up in the air ...
#   either the puppy is holding it up with its paws, or it is floating", v045 pic_90, the template's one misread). The box the planner places the
#   paper by is revision 42's, so no dog moves. Of the fifth of the paper that may be hidden, the dog's own forelegs and muzzle now take 17 to 18%
#   (7 to 8% before): at 20 and 10 they took 25%, and the garden isomorph could not be built.
READ45 = "B"  # after the v0.45 screen (vision/flaws_v045.md, After the screen): B
READ45_IN, READ45_UP = 12.0, 6.0
# READ47 "B" (v0.46 screen, flaws_v046.md R1: the flat paper hung in front of the raised paws was read as carried, "A brown dog sits up holding a
#   newspaper in its mouth", v046 pic_53): the reading dog is a pose of its own in the cast (animals.TPDB_READ47, `sit_read`): sitting up, forelegs
#   bent, an open paper held in both paws below the muzzle and clear of the head, the head tipped down to it, glasses on. The paper is part of the
#   dog's own drawing: the scored newspaper draws nothing, its outline is the paper's four corner anchors and it is measured as a part of the dog
#   (compose.measure, "part_of"). "O": revision 42's paper, drawn flat and hung from the paws.
READ47 = "B"  # v0.47 bench (vision/isolation_v047.md): B
# HOSE47 "B" (flaws_v046.md R4: "The dog may be standing on the hose or just in front of it."; the nozzle's one drop was "a drop of water coming
#   out", v046 pic_96): the dog on the hose is a pose of its own (animals.TPDB_HOSE47, `stand_hose`), in profile only and facing the reel, its near
#   forepaw a step out ahead of its chest and planted on the hose, the first thing the water meets. The hose swells against that paw in the open
#   ground ahead of the dog, lies flat under it in a band wider than the paw, and runs on thin, turned toward the viewer so that it passes clear
#   in front of the other three paws. No drop at the nozzle: the scored "no water" is the nozzle the holder looks into, a part of the holder's own
#   drawing (compose.measure, "part_of"). "C": B with the one drop kept. "O": revision 43, the dog square on the hose's line, a back paw on it.
#   "D" (bench round 1, B: the stride read as walking, "it is unclear whether it is stepping on it or walking past it", and the long low swelling
#   "like a puddle or a squashed bulge", vision/isolation_v047/round1 iso_47, iso_28): the dog stands still, square, its near forepaw flat on the
#   hose (animals.TPDB_HOSE47 "D"), and the swelling is short, round and standing up off the ground against that paw (HOSE47_GEOM_D).
HOSE47 = "D"  # v0.47 bench (vision/isolation_v047.md): D
# TRIP47 "B" (flaws_v046.md R2: "The box is behind him, so he is not about to trip on it.", v046 pic_82, where the bird table's post stood directly
#   behind the walker's back and the reader had him heading for it): nothing upright of the setting (a post, a pole, a trunk, a frame) from the
#   walker's middle back to a body's width behind him, over his whole height. The walk itself is the cast's (actions.TPDB_WALK47: the trailing
#   foot on its toe, heel up). "O": revision 43.
#   "C" (the design tests, vision/design_tests_v047/desc_test_5_first.md: a tree in its planter stood just beyond the walker's open book, past
#   the box, and "he could alternatively be about to bump into the tree"): B, and nothing upright of the setting ahead of him either, from his
#   middle to a body's width past the obstacle, over his whole height.
TRIP47 = "C"  # (a placement rule, read in the design tests and in whole pictures)
TRIP47_POSTS = ("feeder", "lamp", "clothesline", "tree", "tree_small", "swing", "swing_seat", "slide", "stall", "hose_reel")
# FORK47 "B" (flaws_v046.md R3, v046 pic_85: the heap at the path's edge and the pan on the lawn, a man "digging into the ground", the pan a
#   "Red trowel (right front, on the ground): lying beside the digging spot, not being used."): a heap of pale dust and grit just ahead of
#   the tines with two fallen leaves at its foot and, behind its far side, a dustpan turned to the viewer so that its open tray, its back
#   wall and its short handle show (draw.dustpan_open), dust already in it; from the tines to the pan's far side about 100 px at the front
#   (158 before), so that fork, heap and pan fit the garden's path, and the whole pan on the paving by rule. "C": B without the leaves
#   (v0.7's heap of leaves made it raking). "O": revision 43.
#   "D" (bench round 1, B: the round heap with a leaf at each end was an animal to all three readers, "as a small grey bird (such as a pigeon)
#   lying on the ground with orange beak and feet", "It could be misread as a dead bird or small animal.", vision/isolation_v047/round1 iso_57,
#   iso_05): no leaves, the heap low, wide and ragged, of one grey with fine grit in it, and loose grit along the swept ground behind it.
FORK47 = "D"  # v0.47 bench (vision/isolation_v047.md): D
FORK47_DUST = "#a9a59d"
# STEAL47 "B" (flaws_v046.md R5, the thief bird "perched right beside it, looking ready to steal it", v046 pic_53; and O7, the sandwich
#   "overlapping his legs a little, so it could read as on his lap or on the bench", pic_28, the bird "partly beyond its edge, so it can look
#   slightly as if it is hovering", pic_30): the cast's pecking bird has its head down (animals.TPDB_PECK47), and it is stood by its beak, the tip in
#   a bite a quarter of the sandwich deep (draw.sandwich, deep), light crumbs on the seat under its head, no torn piece in the beak (at this
#   size a dark blob); the reader sits a little further along and turned away from the sandwich, so that it lies behind the reader's back,
#   clear of the legs; both of the bird's feet on the seat, STEAL47_GEOM["feet"] and more inside its end. "O": revision 43.
STEAL47 = "B"  # v0.47 bench (vision/isolation_v047.md): B
STEAL47_GEOM = {"frac": 0.04, "off": 0.40, "beak": 25.0, "feet": 6.0, "slide": 16.0}
# SEED47 "B" (flaws_v046.md R6, the stalked bird read as standing, v046 pic_48): a few seeds on the ground at the pecking bird's beak, as the
#   fed birds have. "O": none.
SEED47 = "B"  # v0.47 bench (vision/isolation_v047.md): B
# GAP47 "B": the stalked bird on the ground is stood by the gap itself, 50 to 80 px at full size between the cat's front and the bird (46 to 60
#   on the easy knob, 80 to 140 on the hard one). Revision 41 drew the distance between the two ground points and then asked for a 45 px gap,
#   which only the far end of the draw could give; the v0.47 pecking bird reaches 8 px further forward and the cat 1, and with them no draw gave
#   it: the pair placed on the ground on none of 24 seeds in the park, the street and the playground (7, 7 and 8 of 24 with round 1's cast).
#   A little wider than that 45, too: round 1, "The bird is very close to the cat's face." (vision/isolation_v047/round1 iso_30). "O": revision 43.
GAP47 = "B"  # (a placement rule)
# POST47 "B" (design tests, the park picture on seed 47407 as first built: the lamp's post stood between the stalking cat and its bird, in front of
# both, so the cat looked at a post): on the ground nothing upright of the setting (TRIP47_POSTS) stands in the pair's span, from the cat's back to
# the bird's far edge and a little beyond, over their height. "O": revision 43
POST47 = "B"  # (a placement rule)
# BAL47 "B" (flaws_v046.md R6: "The blue balloon may have slipped from the girl (she reaches for it), or it may belong to no one.", v046
#   pic_17): the lost balloon's string ends nearer the reaching hand, 42 to 60 px above it at full size and 8 to 22 ahead (BAL45: 62 to 80 and
#   16 to 30; v0.44's 28 to 42 was "holding the string by its very tip"). The fence rules are BAL45's. "O": revision 43.
BAL47 = "B"  # v0.47 bench (vision/isolation_v047.md): B
# PAINT47 "B" (flaws_v046.md O5; design test 3's reader, vision/design_tests_v046.md: "The odd thing is that the woman is holding her roller up
#   in the air to her left, well away from the blue part of the fence"): the painter stands a little to one side, at most half a board, so
#   that the roller's middle lies on the middle of its board, straight above that board's wet paint; at a board's edge it lay over the gap,
#   beside the blue. "O": revision 43.
PAINT47 = "B"  # v0.47 bench (vision/isolation_v047.md): B
# CONE47 "B" (found when no tier-4 isomorph of v0.47 would build: the dropped ice cream "could not place" in try after try): revision 8 lays the
#   scoop a fixed 10 px clear of the near foot and then asks that the cone be within 0.9 of the splat's half width of its middle. With the burst
#   splat of revision 26 the older child passes that test by a tenth of a pixel on the middle knob and fails it on the easy one, and the younger
#   child, whose cone is 4 px nearer her feet, fails it on every knob: since v0.28 the event has been drawn with one child of the two (every
#   dropped cone of the sets and probes from v0.28 to v0.46 is his). Where the fixed clearance would put the cone outside the splat, the scoop is laid by
#   the cone itself, the cone 0.9 of the half width from the middle, as in every picture so far, while its rim stays CONE47_CLEAR px clear of
#   the near foot (5; 5.7 to 8.9 is what the two children give over the three knobs). "O": revision 43.
CONE47 = "B"  # (a placement rule)
CONE47_CLEAR = 5.0
PAINT47_SLEEVE = 24.0   # (measured on the library's `paint` renders at yaw 90: 22.9 to 24.8)
# (look review of v0.44, tpdb_work/review45/)
# PAINT45 "B": the board under the roller painted from below the roller down, the blue roller on bare wood (on the blue board it was lost); the
#   painter a step further forward until the roller lies well below the boards' tops (bench round 1: "hovers slightly above the fence top line")
# PLANT45 "B": a patch of dug soil with a small hole where the planter's trowel meets the ground ("the planting is not shown")
# PICNIC45 "B": a loaf and a bottle stand in the picnic basket, and a plate with a slice of watermelon lies on the blanket where the sitter leaves
#   it free ("a picnic with no food")
# TETHER45 "B": the goat's peg clear of every standing structure (probe s23030's stood against a bench's top rail)
PAINT45 = "B"  # v0.45 bench (vision/isolation_v045.md): B
PLANT45 = "B"  # v0.45 bench (vision/isolation_v045.md): B
PICNIC45 = "B"  # v0.45 bench (vision/isolation_v045.md): B
TETHER45 = "B"  # v0.45 bench (vision/isolation_v045.md): B


def yaw_table():
    """The templates whose animal is drawn at more than one angle, and the angles (revision 40 adds the birds', templates.BIRD42; revision 41 the
    stalking cat's, templates.CAT43)."""
    tab = ANIMAL_YAWS
    if SCN.PLACEMENT_REV >= 40 and BIRD42 == "B":
        tab = dict(ANIMAL_YAWS, **ANIMAL_YAWS40)
    if SCN.PLACEMENT_REV >= 41 and CAT43 == "C":
        tab = dict(tab, **ANIMAL_YAWS41)
    if SCN.PLACEMENT_REV >= 41 and CAT43 == "B":
        tab = {k: v for k, v in tab.items() if k != "cat_stalks_bird"}
    if SCN.PLACEMENT_REV >= 42 and GOAT44 == "B":
        tab = dict(tab, goat_grazing=(90, 45))        # revision 42 (templates.GOAT44): not at 135
    if SCN.PLACEMENT_REV >= 44 and HOSE47 != "O":
        tab = {k: v for k, v in tab.items() if k != "blocked_hose"}     # revision 44 (templates.HOSE47): the dog on the hose in profile only
    return tab


def _reader_near43(sc, X, Y):
    """Revision 41 (templates.TRIP43): whether a reading dog standing at (X, Y) would be in the trip's zone or near someone reading as they walk."""
    s = sz(Y)
    z = getattr(sc, "trip_zone43", None)
    if z and z[0] - 60 * s <= X <= z[2] + 60 * s and z[1] <= Y <= z[3] + 40 * s:
        return True
    for q in sc.assets.values():
        if "walk_read" in str(q.v):
            b = q.bbox()
            if b[0] - 380 * s <= X <= b[2] + 380 * s and b[1] - 40 * s <= Y <= b[3] + 150 * s:
                return True
    return False


def animal_yaw(sc, tid, default=90):
    """Revision 37: the yaw a template's animal is drawn at."""
    tab = yaw_table()
    if SCN.PLACEMENT_REV < 37 or YAW39 == "O" or tid not in tab:
        return default
    if tid in YAW_FORCE:
        return YAW_FORCE[tid]
    if tid in getattr(sc, "forced_yaws", {}):
        return int(sc.forced_yaws[tid])
    y = sc.rng.choice(tab[tid])
    return 90 if (tid, y) in UNPLACED else y


class AnimalEvent(T):
    kinds, pose, exprs, yaw = ("dog",), "sleep", ("sleepy",), 90
    text = ("A dog is sleeping", ["dog sleeping", "dog lying down", "sleeping dog", "dog resting", "dog"], "dog")

    def bind(self):
        sc = self.sc
        # (revision 11: a sleeping cat is the orange one, whose closed eyes show; on the black cat curled small the
        # face was a dark blob)
        self.a = sc.animal(list(self.kinds), prefer=("animal.cat_02",) if (SCN.PLACEMENT_REV >= 11 and self.id == "cat_sleeping") else ())
        pose, yaw = self.pose, self.yaw
        if SCN.PLACEMENT_REV >= 11 and self.id in ("dog_sleeping", "cat_sleeping"):
            # revision 11: curled up asleep, facing out, the closed eyes and the head on the paws in view (lying
            # stretched out flat, seen from the side, a sleeping cat or dog "could also be read as collapsed")
            # (a cat curled face-on was too small to see: cats curl up with a short round trunk, turned 45 degrees)
            pose, yaw = ("sleep_tuck", 45) if self.id == "cat_sleeping" else ("sleep_ball", 0)
            if SCN.PLACEMENT_REV >= 27 and self.id == "dog_sleeping" and SLEEP29 != "O":
                pose, yaw = ("sleep_paws", 0) if SLEEP29 == "B" else ("sleep_paws_turn", 45)
        yaw = animal_yaw(sc, self.id, yaw)
        self.va = sc.need(self.a, pose, sc.rng.choice(self.exprs), yaw)

    def spot(self):
        return self.stand_spots()

    def place(self):
        sc = self.sc
        ea = sc.eid(self.id)
        sleeper = SCN.PLACEMENT_REV >= 11 and self.id in ("dog_sleeping", "cat_sleeping")

        def room(p):
            """Revision 11: a curled-up sleeper lies on its own, with open ground around it (a sleeping cat right at
            the foot of a parked bicycle read as "the bike might topple onto the cat"; another lay across a hose)."""
            m = 45 * sz(p.Y)
            b = p.bbox()
            box = (b[0] - m, b[1] - m, b[2] + m, b[3] + m * 0.6)
            if any(min(box[2], q.bbox()[2]) > max(box[0], q.bbox()[0]) and min(box[3], q.bbox()[3]) > max(box[1], q.bbox()[1]) for q in sc.assets.values()):
                return False
            if any(e.get("bbox") and e["role"] != "background" and sc.overlap(box, e["bbox"]) > 0 for e in sc.svgs.values()):
                return False
            return sc.setting_clear(box, only=SLEEP_STRUCT11)
        p = sc.try_put(ea, self.va, self.spot(), want_face=sc.rng.choice([1, -1]), limit=0.15, accept=room if sleeper else None)
        if not p:
            return False
        if self.id == "dog_sleeping" and SCN.sw62("DOGSIZE") != "O":
            # v0.62 (DOGSIZE; vision/flaws_v061.md O9: the sleeping dog too small beside a man, pictures 64, 73, 92). "B": a third larger where it
            # lies, or as much of that as leaves the open ground around it free. "O": v0.61's size
            k62 = p.k
            del sc.assets[ea]
            for m62 in (1.33, 1.25, 1.17, 1.09, 1.0):
                p.k = k62 * m62
                if m62 == 1.0 or (sc.fits(p.bbox(), limit=0.15) and room(p)):
                    break
            sc.assets[ea] = p
        if sleeper:
            m = 45 * sz(p.Y)
            b = p.bbox()
            sc.groundzones.append((b[0] - m, b[1] - m, b[2] + m, b[3] + m * 0.6))
        t, acc, key = self.text
        self.ent(t.replace("dog", sc.name(self.a)) if "dog" in t else t, acc, key, [ea], animate=True)
        self.sc.items[-1]["type"] = "action"
        return True


SLEEP_STRUCT11 = ("clothesline", "laundry", "swing", "swing_seat", "feeder", "lamp", "tree", "tree_small", "stall", "bench", "slide", "seesaw",
                  "bicycle", "hose_reel", "sandbox", "blanket", "flowers", "pond")


class DogSleeping(AnimalEvent):
    id = "dog_sleeping"
    # v0.15 (revision 13): nor a sleeping dog (as the cat)
    settings = ("garden", "park", "playground") if SCN.PLACEMENT_REV >= 13 else ALL

    def spot(self):
        # revision 11: curled up small, nearer the front so it is drawn larger, like the sleeping cat (curled
        # far back by the pond, a puppy "looks asleep or sniffing")
        if SCN.PLACEMENT_REV >= 11:
            return self.stand_spots(y_range=(self.sc.S.horizon + 230, 960))
        return self.stand_spots()


class CatSleeping(AnimalEvent):
    id = "cat_sleeping"
    # v0.15 (revision 13): no sleeper on the open pavement of the street (drawn near the front so it reads, it lay "out in
    # the middle of a busy pavement"; by the shopfronts it is too small to read)
    settings = ("garden", "park", "playground") if SCN.PLACEMENT_REV >= 13 else ALL
    kinds, pose, exprs, yaw = ("cat",), "sleep", ("sleepy",), 45
    text = ("A cat is sleeping", ["cat sleeping", "cat lying down", "sleeping cat", "cat napping", "cat curled up", "cat"], "cat")

    def bind(self):
        # revision 8: curled up with the tail round the body, nearer the front so it is drawn larger (a
        # small cat lying stretched out in a busy park read as "crouched low")
        if SCN.PLACEMENT_REV >= 8:
            self.pose, self.yaw = "sleep_curl", 90
        super().bind()

    def spot(self):
        if SCN.PLACEMENT_REV >= 8:
            # (revision 11: and up from the bottom edge, which cut the curled-up sleeper's shadow)
            return self.stand_spots(y_range=(self.sc.S.horizon + 230, 960 if SCN.PLACEMENT_REV >= 11 else 985))
        return self.stand_spots()


class GoatGrazing(AnimalEvent):
    id = "goat_grazing"
    settings = ("garden", "park")
    kinds, pose, exprs, yaw = ("goat",), "sniff", ("neutral", "happy"), 90
    text = ("A goat is eating grass", ["goat eating", "goat eating grass", "goat grazing", "goat"], "goat")

    @classmethod
    def feasible(cls, setting, sky):
        if SCN.PLACEMENT_REV >= 42 and GOAT44 == "B" and setting != "park":
            return False        # revision 42 (templates.GOAT44): in the park only
        return super().feasible(setting, sky)

    def bind(self):
        # revision 6: muzzle down in the grass with a tuft in its mouth (sniffing read as "about to butt")
        if SCN.PLACEMENT_REV >= 6:
            self.pose = "graze"
        super().bind()

    def place(self):
        if not super().place():
            return False
        if SCN.PLACEMENT_REV >= 6:
            sc = self.sc
            ea = [k for k in sc.assets if k.startswith(self.id)][-1]
            a = sc.assets[ea]
            mx, my = a.anchor("mouth")
            s = sz(a.Y)
            f = 1 if mx > a.X else -1
            tuft40 = SCN.PLACEMENT_REV >= 38 and TUFT40 == "B"
            blades = ""
            bite = ""
            for k, (dx, h, lean) in enumerate(((-9, 22, -5), (-4, 28, -2), (1, 24, 3), (6, 30, 6), (11, 20, 8), (-13, 16, -8))):
                bx_, by_ = mx + dx * s, a.Y + 2 * s
                if tuft40:
                    # revision 38: the tuft just ahead of the muzzle and a little shorter, drawn behind the goat's head (over it, the head was "hard
                    # to tell ... from tuft", three pictures)
                    bx_, h = mx + (f * 18 + dx * 0.8) * s, h * 0.8
                blades += f'<path d="M {D.P(bx_ - 2.2 * s, by_)} Q {D.P(bx_ + lean * 0.5 * s, by_ - h * 0.6 * s)} {D.P(bx_ + lean * s, by_ - h * s)} Q {D.P(bx_ + lean * 0.4 * s + 1.5 * s, by_ - h * 0.5 * s)} {D.P(bx_ + 2.2 * s, by_)} Z" fill="{C["grass_dark"]}" stroke="{D.OUT}" stroke-width="{D.OW * 0.35:.1f}"/>'
            # a few blades hanging from the mouth
            for k, (ang, ln) in enumerate(((-30, 16), (-5, 20), (20, 15))):
                r = math.radians(ang)
                ex, ey = mx + f * math.sin(r) * ln * s, my + math.cos(r) * ln * s
                if tuft40:
                    # (the bite runs from the mouth down to the tuft's top, so it is grass pulled from the tuft: hanging free from the mouth, it was
                    # "not attached to the tuft", "floating near the mouth")
                    ex, ey = mx + f * (8 + 5 * k) * s, a.Y + 2 * s - (17 - 3 * k) * s
                    bite += f'<path d="M {D.P(mx, my)} Q {D.P((mx + ex) / 2, max(my, ey) + 3 * s)} {D.P(ex, ey)}" fill="none" stroke="{C["grass_dark"]}" stroke-width="{3.2 * s:.1f}" stroke-linecap="round"/>'
                else:
                    blades += f'<path d="M {D.P(mx, my)} L {D.P(ex, ey)}" stroke="{C["grass_dark"]}" stroke-width="{3.2 * s:.1f}" stroke-linecap="round"/>'
            if SCN.PLACEMENT_REV >= 40 and GOAT42 == "T":
                tied = _goat_tether(sc, a, f, s)
                if SCN.PLACEMENT_REV >= 41 and TETHER43 == "R" and not tied:
                    return False        # revision 41: never untethered (templates.TETHER43)
            if tuft40:
                x0, x1 = sorted((mx + (f * 18 - 13) * s, mx + (f * 18 + 11) * s))
                sc.svg(sc.eid("grasstuft"), "Grass at the goat's mouth", blades, a.Y - 0.5, (x0 - 6 * s, a.Y - 26 * s, x1 + 6 * s, a.Y + 4 * s), "setting")
                sc.svg(sc.eid("grassbite"), "Grass in the goat's mouth", bite, a.Y + 2, (mx - 18 * s, my, mx + 18 * s, my + 22 * s), "setting")
            else:
                sc.svg(sc.eid("grasstuft"), "Grass at the goat's mouth", blades, a.Y + 2, (mx - 18 * s, min(my, a.Y - 32 * s), mx + 20 * s, a.Y + 4 * s), "setting")
        return True

    def spot(self):
        out = self.stand_spots()
        if SCN.PLACEMENT_REV >= 4:      # grazing on grass, not on the path
            out = [(X, Y) for X, Y in out if not self.sc.on_element("path", X, Y) and not self.sc.on_element("path", X + 50 * sz(Y), Y)
                   and not self.sc.on_element("path", X - 50 * sz(Y), Y)]
        if SCN.PLACEMENT_REV >= 41 and TETHER43 == "R":
            # revision 41: room in front of it for the tether's peg (at the picture's foot every peg fell off the edge, and the goat went untethered)
            out = [(X, Y) for X, Y in out if Y + 48 * sz(Y) < D.H - 6]
        return out


# v0.65 (GOATROPE; vision/flaws_v064.md R5, picture 36: the rope "loops across the goat's chest and front leg, which could read as the rope passing
# through the goat's leg"). "O": v0.64's rope, from the collar's hidden middle, bowed out over the head at 45 degrees, down to the ground beside the
# near forefoot, where it lay over the far foreleg (45) or the far hoof (90). "B": the rope leaves the collar's lower end and hangs in open grass,
# ahead of both forelegs at 90 and between them at 45, lands clear of both hooves, and lies on the grass round the hoof between it and the stake, a
# rope's width clear of it. The stake, its knot and the rope's end are where they were. By the goat's angle, in units of the size at its depth:
# the start from the collar's anchor (x toward the head), the hang's two control points from its two ends, the landing from the near forefoot
# (x) and the ground line (y), and the line the rope lies on under the hoof. The numbers are read off animal.goat_01's "graze" cut-outs.
GOATROPE65 = {90: (-4.9, 9.3, 2.8, 16.0, 0.0, -21.5, 24.5, 2.0, 15.0), 45: (-9.9, 8.5, -16.6, 13.3, -2.4, -21.4, 13.6, 8.0, 18.0)}


def _goat_tether(sc, a, f, s):
    """Revision 40 (templates.GOAT42 "T"): a rope from the goat's collar falls to the ground in front of its near forefoot and runs along the ground,
    toward the viewer and back under its belly, to a peg. The side under the belly first (ahead, the peg met the tuft at the muzzle); a peg on
    anyone else, off the grass or out of the picture is not drawn, and the goat goes untethered."""
    cx, cy = a.anchor("collar")
    fl, fr = a.anchor("paw_FL"), a.anchor("paw_FR")
    fp = fl if fl[1] >= fr[1] else fr
    others = [q.bbox() for k_, q in sc.assets.items() if q is not a]
    for back, dy in ((1, 40), (1, 26), (-1, 34)):
        g1 = (fp[0] + f * 8 * s, a.Y + 5 * s)
        peg = (g1[0] - back * f * 36 * s, a.Y + dy * s)
        st50 = SCN.PLACEMENT_REV >= 47 and STAKE50 == "B"        # revision 47 (templates.STAKE50)
        ph_ = 40 if st50 else 26
        pb = (peg[0] - 8 * s, peg[1] - ph_ * s, peg[0] + 8 * s, peg[1] + 3 * s)
        if pb[0] < 8 or pb[2] > D.W - 8 or pb[3] > D.H - 4 or not sc.S.walkable(peg[0], peg[1]):
            continue
        if SCN.PLACEMENT_REV >= 43 and TETHER45 == "B":
            # revision 43 (templates.TETHER45): clear of every standing structure, by 10 px (a peg stood against a bench's top rail)
            from . import compose as K
            U_, _ = SCN.structure_masks(sc.S, getattr(sc, "exempt", ()))
            k_ = K.MASK_SCALE
            if U_ is not None and U_[int(max(0, pb[1] - 10) * k_):int((pb[3] + 10) * k_) + 1, int(max(0, pb[0] - 10) * k_):int((pb[2] + 10) * k_) + 1].any():
                continue
        run = (min(g1[0], peg[0]) - 4 * s, min(g1[1], peg[1] - ph_ * s), max(g1[0], peg[0]) + 4 * s, peg[1] + 3 * s)
        rope65 = None
        if st50 and SCN.PLACEMENT_REV >= 41 and TETHER43 == "R" and SCN.sw65("GOATROPE") != "O" and a.m["variant"]["yaw_deg"] in GOATROPE65:
            # v0.65 (GOATROPE, above): where the rope leaves the collar and where it lands; the ground it lies on reaches as far as the landing
            r65 = GOATROPE65[a.m["variant"]["yaw_deg"]]
            rope65 = ((cx + f * r65[0] * s, cy + r65[1] * s), (fp[0] + f * r65[6] * s, a.Y + r65[7] * s))
            run = (min(run[0], rope65[1][0] - 4 * s), run[1], max(run[2], rope65[1][0] + 4 * s), run[3])
        if any(sc.overlap(run, b) > 0 for b in others):
            continue
        top = (peg[0], peg[1] - 19 * s)
        rope = (f"M {D.P(cx, cy)} Q {D.P(cx + f * 6 * s, (cy + g1[1]) / 2)} {D.P(g1[0], g1[1])} "
                f"Q {D.P((g1[0] + top[0]) / 2, max(g1[1], top[1]) + 7 * s)} {D.P(*top)}")
        knot = ""
        if SCN.PLACEMENT_REV >= 41 and TETHER43 == "R":
            # revision 41 (templates.TETHER43): slack, bowed out from the collar, then lying on the grass in a loose S to a knot round the peg's foot
            mx_, my_ = (g1[0] + peg[0]) / 2, (g1[1] + peg[1]) / 2 + 2 * s
            foot = (peg[0] + (g1[0] - peg[0]) * 0.12, peg[1] - 5 * s)
            rope = (f"M {D.P(cx, cy)} C {D.P(cx + f * 16 * s, cy + (g1[1] - cy) * 0.35)} {D.P(g1[0] + f * 10 * s, g1[1] - 9 * s)} {D.P(g1[0], g1[1])} "
                    f"C {D.P(g1[0] + (mx_ - g1[0]) * 0.5, g1[1] + 7 * s)} {D.P(mx_ - (mx_ - g1[0]) * 0.3, my_ - 6 * s)} {D.P(mx_, my_)} "
                    f"S {D.P(foot[0] + (mx_ - foot[0]) * 0.3, foot[1] + 6 * s)} {D.P(*foot)}")
            knot = (f'<ellipse cx="{peg[0]:.1f}" cy="{peg[1] - 6 * s:.1f}" rx="{6.2 * s:.1f}" ry="{2.6 * s:.1f}" fill="none" stroke="{D.OUT}" stroke-width="{4.0 * s:.1f}"/>'
                    f'<ellipse cx="{peg[0]:.1f}" cy="{peg[1] - 6 * s:.1f}" rx="{6.2 * s:.1f}" ry="{2.6 * s:.1f}" fill="none" stroke="#c9a56a" stroke-width="{2.2 * s:.1f}"/>')
            if st50:
                # the rope comes up off the grass to two turns round the stake's upper part
                kz_ = peg[1] - 27 * s
                foot = (peg[0] + (1 if g1[0] > peg[0] else -1) * 4 * s, kz_ + 1 * s)
                rope = (f"M {D.P(cx, cy)} C {D.P(cx + f * 16 * s, cy + (g1[1] - cy) * 0.35)} {D.P(g1[0] + f * 10 * s, g1[1] - 9 * s)} {D.P(g1[0], g1[1])} "
                        f"C {D.P(g1[0] + (mx_ - g1[0]) * 0.5, g1[1] + 7 * s)} {D.P(mx_ - (mx_ - g1[0]) * 0.3, my_ - 2 * s)} {D.P(mx_, my_ - 3 * s)} "
                        f"S {D.P(foot[0] + (mx_ - foot[0]) * 0.25, foot[1] + 4 * s)} {D.P(*foot)}")
                knot = "".join(f'<ellipse cx="{peg[0]:.1f}" cy="{kz_ + dz_ * s:.1f}" rx="{6.4 * s:.1f}" ry="{2.6 * s:.1f}" fill="none" stroke="{D.OUT}" stroke-width="{4.4 * s:.1f}"/>'
                               f'<ellipse cx="{peg[0]:.1f}" cy="{kz_ + dz_ * s:.1f}" rx="{6.4 * s:.1f}" ry="{2.6 * s:.1f}" fill="none" stroke="#c9a56a" stroke-width="{2.4 * s:.1f}"/>'
                               for dz_ in (0, 4.5))
                if rope65:
                    # v0.65 (GOATROPE, above): down from the collar's lower end to the landing, along the grass to a low line under the hoof that
                    # stands between the landing and the stake, and up to the knot
                    c65, g65 = rope65
                    l65 = ((g65[0] + foot[0]) / 2, max(a.Y + r65[8] * s, foot[1] + 5 * s))
                    d65 = 1 if foot[0] > g65[0] else -1
                    rope = (f"M {D.P(*c65)} C {D.P(c65[0] + f * r65[2] * s, c65[1] + r65[3] * s)} {D.P(g65[0] + f * r65[4] * s, g65[1] + r65[5] * s)} {D.P(*g65)} "
                            f"C {D.P(g65[0], g65[1] + (l65[1] - g65[1]) * 0.7)} {D.P(l65[0] - d65 * abs(l65[0] - g65[0]) * 0.6, l65[1])} {D.P(*l65)} "
                            f"C {D.P(l65[0] + d65 * abs(foot[0] - l65[0]) * 0.55, l65[1])} {D.P(foot[0] - d65 * 3 * s, foot[1] + (l65[1] - foot[1]) * 0.5 + 3 * s)} {D.P(*foot)}")
        rw = (6.6, 4.2) if SCN.PLACEMENT_REV >= 46 and ROPE49 == "B" else (4.6, 2.6)        # revision 46 (ROPE49)
        svg = (f'<path d="{rope}" fill="none" stroke="{D.OUT}" stroke-width="{rw[0] * s:.1f}" stroke-linecap="round"/>'
               f'<path d="{rope}" fill="none" stroke="#c9a56a" stroke-width="{rw[1] * s:.1f}" stroke-linecap="round"/>')
        stake = (f'<path d="M {D.P(peg[0] - 4.5 * s, peg[1])} L {D.P(peg[0] - 4.5 * s, peg[1] - (ph_ - 4) * s)} Q {D.P(peg[0], peg[1] - ph_ * s)} '
                 f'{D.P(peg[0] + 4.5 * s, peg[1] - (ph_ - 4) * s)} L {D.P(peg[0] + 4.5 * s, peg[1])} Z" fill="{C["wood"]}" stroke="{D.OUT}" stroke-width="{D.OW * 0.6:.1f}"/>') + knot
        bb = (min(cx, g1[0], peg[0]) - 10 * s, min(cy, pb[1]) - 4, max(cx, g1[0], peg[0]) + 10 * s, pb[3])
        sc.svg(sc.eid("tether"), "The goat's tether, a rope from its collar to a peg in the ground", svg + stake, a.Y + dy * s, bb, "setting")
        sc.keepout.append(run)
        return True
    return False


class DogPlaying(AnimalEvent):
    id = "dog_playing"
    settings = ("park", "garden", "playground")
    kinds, pose, exprs, yaw = ("dog",), "play_bow", ("happy",), 90
    text = ("A dog is playing", ["dog playing", "playful dog", "dog wants to play", "dog"], "dog")

    def place(self):
        if SCN.PLACEMENT_REV < 9:
            return super().place()
        # revision 9: the play bow faces a person nearby or open ground, never an object (a bow facing a
        # wheelbarrow read as sniffing it)
        sc = self.sc
        ea = sc.eid(self.id)
        people = [q for q in sc.assets.values() if q.family.startswith("person.")]
        for X, Y in self.spot():
            near = [q for q in people if 120 <= abs(q.X - X) <= 450 and abs(q.Y - Y) <= 120]
            # (with nobody near, toward the middle of the picture first: a bow facing the frame edge faced nothing)
            wants = [1 if near[0].X > X else -1] if near else ([1, -1] if X < D.W / 2 else [-1, 1])
            for want in wants:
                d = sc.placed(self.va, X, Y, sc.mirror_for(self.va, want), eid=ea)
                b = d.bbox()
                if not sc.fits(b, limit=0.15) or not sc.S.walkable(X, Y):
                    continue
                s = sz(Y)
                front = (b[2], b[1], b[2] + 130 * s, b[3]) if want > 0 else (b[0] - 130 * s, b[1], b[0], b[3])
                if front[0] < 30 or front[2] > D.W - 30:
                    continue
                if any(sc.overlap(front, e["bbox"]) > 0 for e in sc.svgs.values() if e["role"] in ("scored", "filler") and e.get("bbox")) or \
                        any(sc.overlap(front, q.bbox()) > 0 for q in sc.assets.values() if not q.family.startswith("person.")) or \
                        not sc.setting_clear(front, skip=sc.SKY_SKIP + ("fence", "hills", "tree_line", "buildings", "house", "clouds_white", "clouds_dark", "sun")):
                    continue
                # revision 10: the paws and the ground ahead off the sandbox and the picnic blanket (ground the
                # clearance check lets people stand by), and the feet off the pond's rim (a dog bowing with
                # its front half over the sandbox's frame, the ball in the sand)
                if SCN.PLACEMENT_REV >= 10:
                    u = (min(b[0], front[0]) - 10, b[1], max(b[2], front[2]) + 10, b[3] + 26)
                    if not sc.setting_clear(u, only=("sandbox", "blanket")) or not sc.clear_of_pond_edge(b):
                        continue
                sc.assets[ea] = d
                sc.airzones.append(front)       # kept clear of later placements and fillers too
                if SCN.PLACEMENT_REV >= 10:
                    sc.groundzones.append(front)    # revision 10: drawn objects too (a later wheelbarrow)
                eids = [ea]
                if SCN.PLACEMENT_REV >= 10:
                    # revision 10: a toy ball on the ground between the front paws, and two wag arcs by the
                    # raised tail (with nothing to play with, the bow read as "a stretch or play-bow")
                    pf = [d.anchor(k) for k in ("paw_FL", "paw_FR") if d.has_anchor(k)]
                    px = (max if want > 0 else min)(q[0] for q in pf) if pf else (b[2] if want > 0 else b[0])
                    r_ = 13 * s
                    tx, ty = px + want * (r_ + 4 * s), Y - r_ + 2 * s
                    toy = D.circ(tx, ty, r_, "#c9de3c")   # a tennis-ball green, unlike every other ball
                    toy += f'<path d="M {D.P(tx - r_ * 0.75, ty - r_ * 0.5)} Q {D.P(tx, ty + r_ * 0.15)} {D.P(tx + r_ * 0.75, ty - r_ * 0.5)}" fill="none" stroke="{C["white"]}" stroke-width="{2.6 * s:.1f}"/>'
                    rear = b[0] if want > 0 else b[2]
                    for k_ in range(2):
                        R_ = (14 + 9 * k_) * s
                        cx_, cy_ = rear + want * 8 * s, b[1] + 22 * s
                        toy += f'<path d="M {D.P(cx_ - want * R_ * 0.9, cy_ - R_ * 0.45)} Q {D.P(cx_ - want * R_ * 1.15, cy_ + R_ * 0.1)} {D.P(cx_ - want * R_ * 0.9, cy_ + R_ * 0.6)}" fill="none" stroke="{D.OUT}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round" stroke-opacity="0.75"/>'
                    sc.svg(sc.eid("toyball"), "Toy ball by the dog", toy, Y + 1, (tx - r_, ty - r_, tx + r_, ty + r_), "setting")
                t, acc, key = self.text
                self.ent(t.replace("dog", sc.name(self.a)), acc, key, eids, animate=True)
                self.sc.items[-1]["type"] = "action"
                return True
        return False


class BirdPerched(T):
    id = "bird_perched"

    def bind(self):
        sc = self.sc
        self.b = sc.animal(["songbird"])
        self.vb = sc.need(self.b, sc.rng.choice(["perch", "sing"]), sc.rng.choice(["neutral", "sing"]), animal_yaw(sc, self.id))

    def perches(self):
        S = self.sc.S
        out = []
        if "fence_top" in S.anchors:
            A = S.anchors["fence_top"]
            for x in range(A["x0"], A["x1"], 60):
                out.append((x, A["y"], A["depth"], "the fence", "fence"))
        if "lamp_top" in S.anchors:
            x, y, d = S.anchors["lamp_top"]
            out.append((x, y, d + 1, "the lamp post", "lamp"))
        if "tree" in S.anchors and "branch" in S.anchors["tree"]:
            x, y = S.anchors["tree"]["branch"]
            out.append((x, y, S.anchors["tree"]["bbox"][3] + 1, "a branch", "branch"))
        return out

    def place(self):
        sc = self.sc
        per = self.perches()
        sc.rng.shuffle(per)
        eb = sc.eid("bird")
        # revision 11: not on the tree's branch when something is caught up in that tree or someone points up (a red
        # bird on the branch beside a ball stuck in the crown, which a child pointed up at)
        busy = SCN.PLACEMENT_REV >= 11 and any("tree_canopy" in getattr(t, "exclusive", ()) for t in sc.templates if t is not self)
        for x, y, d, where, key in per:
            if busy and key == "branch":
                continue
            # revision 9: not near a cat (a perched bird with a cat walking the fence toward it read as stalked)
            if SCN.PLACEMENT_REV >= 9 and any(q.family.startswith("animal.cat") and abs(q.X - x) < 380 for q in sc.assets.values()):
                continue
            p = sc.placed(self.vb, x, y, sc.rng.random() < 0.5, depth_y=d, eid=eb)
            # revision 14: not on the stretch of fence behind the clothesline, the bird table or the swing (a bird on the
            # fence just under the line read as "perched on the line"), as the cats on the fence are kept
            if SCN.PLACEMENT_REV >= 14 and key == "fence" and not sc.clear_of_setting(p.bbox(), ("clothesline", "laundry", "feeder", "swing"), 30):
                continue
            # revision 15: and on the playground's railing, clear of the slide, the swing frame, the seesaw and the tree (a
            # bird on the railing where the slide's platform stands in front of it read as "on top of the slide")
            if SCN.PLACEMENT_REV >= 15 and key == "fence" and not sc.clear_of_setting(p.bbox(), ("slide", "swing", "swing_seat", "seesaw", "tree", "tree_small"), 30):
                continue
            if sc.fits(p.bbox(), limit=0.05):
                sc.assets[eb] = p
                self.where = where
                if key == "fence":
                    _flat_fence62(sc)
                if SCN.PLACEMENT_REV >= 13 and key == "branch":
                    # revision 13: the end of the branch shows under the bird's feet, out from the crown (the limb runs up
                    # behind the leaves, and the bird seemed to sit on them: "in the leafy canopy with no visible branch")
                    T_ = sc.S.anchors["tree"]
                    side = 1 if x >= T_["canopy"][0] else -1
                    ws = sz(d) * 0.9
                    pb = p.bbox()
                    fy = pb[3] - 1
                    x0, x1 = x - side * 52 * ws, x + side * 30 * ws
                    twig = D.stroke(f"M {D.P(x0, fy + 8 * ws)} Q {D.P((x0 + x1) / 2, fy + 1 * ws)} {D.P(x1, fy - 3 * ws)}", C["wood"], 8 * ws)
                    sc.svg(sc.eid("perch"), "End of the branch under the bird", twig, d - 0.2,
                           (min(x0, x1) - 6, fy - 16 * ws, max(x0, x1) + 6, fy + 12 * ws), "setting")
                    # (the branch comes out from among the leaves: a cluster of leaves over its inner end, and a few more
                    # over the crown, as over the ball and the kite caught in a tree; drawn alone on the leaves, the branch
                    # "floats inside the canopy ... pasted onto the green leaf mass")
                    cx_, cy_ = x0 + side * 4 * ws, fy + 6 * ws
                    r_ = 15 * ws
                    over = [[(cx_, cy_, r_), (cx_ - side * 0.9 * r_, cy_ + 0.4 * r_, 0.8 * r_), (cx_ + side * 0.2 * r_, cy_ - 0.8 * r_, 0.7 * r_)]]
                    if SCN.PLACEMENT_REV >= 26:
                        # revision 26: leaves over its outer end ("sticking out of the green mass rather than growing from the trunk", its tip a round stub), and its
                        # inner end on a limb from the trunk, in view
                        tx_, ty_ = x1 + side * 1 * ws, fy - 3 * ws
                        over = [[(tx_, ty_, 0.8 * r_), (tx_ + side * 0.7 * r_, ty_ + 0.3 * r_, 0.6 * r_), (tx_ - side * 0.1 * r_, ty_ - 0.7 * r_, 0.55 * r_)]]
                        lsvg, lbb = _limb_to(T_, x0, fy + 8 * ws, 8 * ws)
                        if SCN.sw62("BOUGH") != "O":
                            # v0.62 (BOUGH; _bough62): the branch under the bird from behind the leaves
                            br62, fr62, lbb = _bough62(T_, (x - side * 44 * ws, fy + 5 * ws), (x + side * 46 * ws, fy + 4 * ws), 12 * ws)
                            sc.svgs["perch_%d" % sc.n_eid]["svg"] = br62          # (the perch just drawn)
                            lsvg = ""
                            if SCN.sw89("BOWER") != "O":
                                # v0.89 (BOWER; _bower89): the bird on a limb of the trunk's fork, its feet on the limb's outline
                                sc.svgs["perch_%d" % sc.n_eid]["svg"] = fr62 = ""
                                lsvg, lbb = _bower89(T_, pb, (x, fy - 2.7 * ws), 12 * ws)
                            if SCN.sw68("TREELEAF") == "C":
                                # v0.68 (TREELEAF "C"; _bird_leaf68): no branch; leaves of the crown's own green over the bird's feet, drawn in
                                # front of the bird by the element "crownleaves" below
                                sc.svgs["perch_%d" % sc.n_eid]["svg"] = ""
                                fr62 = _bird_leaf68(T_, p, x, side)
                        sc.svg(sc.eid("limb"), "Limb of the tree", lsvg, d - 0.25, lbb, "background")
                    tex = _crown_texture(T_, (min(x0, x1) - 20, fy - 40 * ws, max(x0, x1) + 20, fy + 20 * ws), 1.0)
                    sc.svg(sc.eid("crownleaves"), "Leaves on the tree",
                           fr62 if SCN.sw62("BOUGH") != "O" and SCN.PLACEMENT_REV >= 26 else _leaf_clusters(T_, (tex or [])[:3] + over, "pb%d" % abs(int(x))),
                           d - 0.1, T_["bbox"], "background")
                    if SCN.PLACEMENT_REV >= 26 and SCN.sw62("BOUGH") != "O" and SCN.sw68("TREELEAF") == "C":
                        sc.svgs["crownleaves_%d" % sc.n_eid]["z"] = d + 0.1        # (v0.68, TREELEAF "C": the leaves in front of the bird)
                it = self.ent(f"A bird is sitting on {where}", ["bird", "bird on the " + key, "little bird", "bird sitting", "bird singing"], "bird", [eb], animate=True)
                it["type"] = "action"
                return True
        return False


class DucksSwimming(T):
    id = "ducks_swimming"
    settings = ("park",)

    def bind(self):
        sc = self.sc
        self.d = sc.animal(["duck"])
        self.vd = sc.need(self.d, "swim", "neutral", animal_yaw(sc, self.id))

    def place(self):
        sc = self.sc
        A = sc.S.anchors["pond"]
        slots = list(A["swim"])
        sc.rng.shuffle(slots)
        if SCN.sw56("DUCKNEAR") != "O":
            # revision 50 (DUCKNEAR): the nearer places first, where the duck is larger and clear of the far rim (one small duck on the
            # pond's far rim was a picture's only event, v0.55 picture 66)
            slots.sort(key=lambda q: q[1] < A["center"][1])
        ed = sc.eid("duck")
        for x, y in slots:
            p = sc.placed(self.vd, x, y, sc.rng.random() < 0.5, eid=ed)
            if sc.fits(p.bbox(), limit=0.05):
                sc.assets[ed] = p
                it = self.ent("A duck is swimming in the pond", ["duck", "duck swimming", "ducks", "duck in the pond", "duck in the water"], "duck", [ed], animate=True)
                it["type"] = "action"
                return True
        return False


class BirdsFlying(T):
    id = "birds_flying"
    # v0.12 (revision 10): never with the storm pointer, who could be pointing at the birds
    exclusive = ("sky_birds",) if SCN.PLACEMENT_REV >= 10 else ()

    def bind(self):
        sc = self.sc
        self.b = sc.animal(["songbird"])
        self.vb = sc.need(self.b, "fly", "neutral", 90)

    def place(self):
        sc = self.sc
        eb = sc.eid("flyingbird")
        rev8 = SCN.PLACEMENT_REV >= 8
        for _ in range(80 if rev8 else 40):
            if rev8:
                # revision 8: smaller (flying birds were larger than life), in open sky clear of rooflines,
                # awnings, trees, clouds and kites (a bird crossing a roof edge read as perched on it)
                x, y = sc.rng.uniform(120, 1480), sc.rng.uniform(60, 300)
                p = sc.placed(self.vb, x, y, sc.rng.random() < 0.5, depth_y=900, eid=eb)
            else:
                x, y = sc.rng.uniform(150, 1450), sc.rng.uniform(130, 300)      # high in the open sky
                p = sc.placed(self.vb, x, y, sc.rng.random() < 0.5, depth_y=1060, eid=eb)
            p.z = -50          # drawn in the sky layer, in front of clouds and behind everything on the ground
            sun = next((e["bbox"] for e in sc.S.elements if e["id"] == "sun"), None)
            if sun and sc.overlap(p.bbox(), sun) > 0:
                continue
            if rev8:
                b = p.bbox()
                g = (b[0] - 24, b[1] - 24, b[2] + 24, b[3] + 24)
                if not sc.setting_clear(g) or any(sc.overlap(g, q) > 0 for _, q, _ in sc.scored_boxes()):
                    continue
            if sc.fits(p.bbox(), limit=0.02):
                sc.assets[eb] = p
                it = self.ent("A bird is flying", ["bird flying", "bird in the sky", "bird", "flying bird"], "bird", [eb], animate=True)
                it["type"] = "action"
                return True
        return False


FENCECAT63_GAP = 10.0      # v0.63 (FENCECAT): how far the cat on the fence keeps from the tree's box, in px


class CatOnFence(T):
    id = "cat_on_fence"
    settings = ("garden",)
    # v0.16 (revision 14): never with a stalking cat (a second cat walking the fence behind the stalking one made the
    # stalker "just walking along" too)
    exclusive = ("second_cat",) if SCN.PLACEMENT_REV >= 14 else ()

    def bind(self):
        sc = self.sc
        self.c = sc.animal(["cat"])
        self.vc = sc.need(self.c, "walk", sc.rng.choice(["neutral", "happy"]), 90)

    def place(self):
        sc = self.sc
        A = sc.S.anchors["fence_top"]
        ec = sc.eid("fencecat")
        # v0.63 (the scene's switch FENCECAT; vision/flaws_v062.md O9: "the cat is in front of the tree trunk and could be on the fence top, or
        # just standing in front of the tree", picture 83): "B" a wish: first a place along the fence clear of the tree behind it, its trunk and its
        # crown (the tree's box and FENCECAT63_GAP px); without one, v0.62's places, drawn as v0.62 drew them (the random state put back). "R" a
        # rule: without such a place, no cat. "O": anywhere along the fence
        fc63 = SCN.sw63("FENCECAT")
        xs63 = sc.rng.sample(range(A["x0"] + 40, A["x1"] - 40, 30), 20)
        st63 = sc.rng.getstate()
        tb63 = next((e["bbox"] for e in sc.S.elements if e["id"] == "tree" and e.get("bbox")), None)
        for tree63 in ((True, False) if fc63 == "B" else (True,) if fc63 == "R" else (False,)):
            if not tree63:
                sc.rng.setstate(st63)
            for x in xs63:
                p = sc.placed(self.vc, x, A["y"], sc.rng.random() < 0.5, depth_y=A["depth"], eid=ec)
                # revision 8: clear of the clothesline (a cat on the fence behind it read as walking the line),
                # the bird table's post and the swing frame
                if SCN.PLACEMENT_REV >= 8 and not sc.clear_of_setting(p.bbox(), ("clothesline", "laundry", "feeder", "swing"), 30):
                    continue
                # revision 9: no bird near it (a cat walking the fence toward a bird perched on it read as stalking it)
                if SCN.PLACEMENT_REV >= 9 and any("bird" in q.family and abs(q.X - x) < 380 for q in sc.assets.values()):
                    continue
                if tree63 and tb63 is not None:
                    cb63 = p.bbox()
                    if cb63[0] < tb63[2] + FENCECAT63_GAP and cb63[2] > tb63[0] - FENCECAT63_GAP:
                        continue
                if sc.fits(p.bbox(), limit=0.05):
                    sc.assets[ec] = p
                    _flat_fence62(sc)
                    it = self.ent("A cat is walking along the fence", ["cat on the fence", "cat walking", "cat", "cat on top of the fence"], "cat", [ec], animate=True)
                    it["type"] = "action"
                    return True
        return False


# ---------------------------------------------------------------- v0.5 events (playground and more)
# v0.31 bench (isolation_v031.md): "U" a rider astride the plank, the far leg drawn behind it and the rest of the figure in front, and raised so the hips rest on it; "O" the whole figure in front
# ("the man's legs appear to go through or around the plank", on the list since v0.27). "S" astride but not raised ("his body overlaps the board"); "T" the low rider raised as well, which showed the handle's post under his thigh; "P" on a seat, which added a thing and read no better
SEESAW31 = "U"
# how far up the rider sits, in units: (riding free, on the low end with the feet down, whose seat point is lower in the body and whose hips are nearly on the plank already). "P" on a seat
RIDE31 = {"O": (0, 0), "S": (0, 0), "T": (14, 14), "U": (14, 5), "P": (18, 12)}
# v0.32 bench: the man reading on the low end ("sitting on the plank end or sitting just beside it with the plank behind his legs", v0.31). "O" astride, facing the plank;
# "X" astride with his legs out along the ground under the plank (the cast's TPDB_LOW=X); "F" turned away from the plank, nearer its end, his feet on the ground past it (TPDB_LOW=F)
LOW32 = "O"
LOW_IN32 = 10      # (F) how much nearer the end he sits, in units along the plank
LOW_RISE32 = -6    # (F) how far up he sits, in units (on the plank, not astride it)
LOW_RISE_B32 = 5   # (B) the same, with both legs behind the plank
# v0.32 bench: how far up the stuck rider sits, in units (14 is RIDE31's: "may look like she is hovering slightly", v0.31)
STUCK32 = 14
# SEAT50 "B" (revision 47; vision/flaws_v049.md O2, vision/isolation_v050.md): a child on the seesaw is set down until its own drawing rests on the
#   plank. Since the bodies were drawn again (v0.47, v0.48) the constant rise of 14 units left the hips 4 to 10 units above the plank's top edge,
#   measured in the sprites: "perches a little above the plank", in every screen since v0.45. The rise is now measured for each rider (`_under50`:
#   how far its drawing reaches below its seat anchor, at the hips), and the handle moves with it and is a grab bar that comes down to the plank
#   ahead of the knees (draw.seesaw `arch`: seated, the riders hid the old handle's post in their laps, and all three readers of round 1 wrote
#   that they had no handles). "O": revision 46's. v0.50: B, on the bench (vision/isolation_v050.md, rounds 1 and 2): no rider of five above
#   the plank, and a handle held in all five
SEAT50 = __import__("os").environ.get("TPDB_SEAT50", "B")
# SLIDE50 (revision 47; flaws_v049.md O2, the slider "slightly above the chute surface"): "B" the chute's near wall drawn again over the slider
#   (round 1); "A" that, with the slider's underside SEAT50_SLIDE units below the rim (round 2); "T" the slider's underside on the far rail's
#   top edge, the whole figure above the slide (round 3). "O": revision 46's. B and A read no better than O (two, three and two cut-outs of
#   three with a remark on how the child sits)
SLIDE50 = __import__("os").environ.get("TPDB_SLIDE50", "O")
SEAT50_POSES = ("sit", "seesaw_stuck", "seesaw_stuck_call")
SEAT50_SINK = 1.5       # how far into the plank's top edge the hips' underside lies, in units
SEAT50_SLIDE = 12.0     # how far below the chute's rim a slider's underside lies, in units (bench round 1: with the wall drawn over a slider
#                         placed as before, the smaller child's hips were hardly below the rim, "floating next to it rather than sliding on it")


def _under50(lib, q, v, dx=(0, 8)):
    """Revision 47 (SEAT50): how far the drawing `v` of the placed figure `q` reaches below its seat anchor, in scene px: over the columns dx[0]
    to dx[1] render px ahead of the anchor (the way the figure faces), the lowest opaque pixel of the run through the anchor's row; the deepest."""
    import numpy as np
    A_ = q.m["anchors"]
    sx_, sy_ = A_["seat"]["px"]
    al = np.asarray(lib.image(v))[:, :, 3] > 127
    f0 = 1
    if "gaze_target" in A_ and "eye_L" in A_:
        f0 = 1 if A_["gaze_target"]["px"][0] >= (A_["eye_L"]["px"][0] + A_["eye_R"]["px"][0]) / 2 else -1
    best = 0
    for d_ in range(dx[0], dx[1] + 1):
        c_, y_ = int(round(sx_ + f0 * d_)), int(round(sy_))
        if not (0 <= c_ < al.shape[1] and 0 <= y_ < al.shape[0]) or not al[y_, c_]:
            continue
        while y_ + 1 < al.shape[0] and al[y_ + 1, c_]:
            y_ += 1
        best = max(best, y_ - int(round(sy_)))
    return best * q.k


def ride_parts(sc, v, parts=("near", "far")):
    """Revision 29: the two pieces of a rider, for the render queue."""
    if SCN.PLACEMENT_REV >= 29 and SEESAW31 != "O":
        fam, pose, expr, yaw = v
        sc.variants += [(fam, pose + "~" + parts[0], expr, yaw), (fam, pose + "~" + parts[1], expr, yaw)]


# v0.32 bench: "H" a rider who grips the handle (stuck up high) has it raised as far as she is; "O" not (raised 14 units in revision 29 and the handle not, her fists
# showed above it: "a little above the handle rather than clearly around it", in 7 of 15 bench readings, and in none of 3 with the handle raised)
HANDLE32 = "H"      # v0.32, on the bench (isolation_v032.md)
KICK33 = "N"        # v0.33, from the bench: the stuck rider's kick arcs. O round the feet, below them; B behind the heels; N none (F, in front of the toes, lay on the plank)
GRIP32 = ("seesaw_stuck", "seesaw_stuck_call")


def ride_rise(v, turn_=False):
    """Revision 29: how far up a rider sits, in units; revision 30: (bench) the turned man's and the stuck rider's."""
    if SCN.PLACEMENT_REV < 29:
        return 0
    r = RIDE31[SEESAW31][1 if v[1].startswith("seesaw_low") else 0]
    if SCN.PLACEMENT_REV >= 30:
        if v[1] == "seesaw_stuck_call":
            r = STUCK32
        if turn_:
            r = LOW_RISE32
        if LOW32 == "B" and v[1] == "seesaw_low_read":
            r = LOW_RISE_B32
    return r


def handle_up(v):
    """Revision 30: how much taller the handle stands before a rider who grips it."""
    return ride_rise(v) if SCN.PLACEMENT_REV >= 30 and HANDLE32 == "H" and SEESAW31 != "O" and v[1] in GRIP32 else 0


def low_parts(v):
    """Revision 30: (bench) the man reading on the low end with both legs behind the plank."""
    return ("body", "legs") if SCN.PLACEMENT_REV >= 30 and LOW32 == "B" and v[1] == "seesaw_low_read" else ("near", "far")


# v0.56 (vision/flaws_v055.md R2 and C8), each behind a switch of scene.sw56:
#   LOWEND "B": the seesaw's low end rests on a rubber stop LOWEND56_H units tall and no longer on the grass (draw.seesaw `bumper`, a stop
#   under each end; the plank then lies at draw.seesaw_rest's tilt, 16.3 degrees for 22.8). With the end on the ground the man who holds it
#   down had his seat on the ground too, and nothing of the plank showed under him. The cast's switch of the same name (castlib.actions.LOWEND56)
#   sits him higher over his feet to match. "C": that, and a low seat back at each end (draw.seesaw `backs`). "O": the end on the ground
#   TILT "B": two children of a size ride at TILT56 degrees, or at the rest tilt when the stops are drawn, for 4 or 7 degrees: the low child's
#   feet reach the ground and the high child's hang. "O": 4 or 7 degrees
LOWEND56_H = 16.0
TILT56 = 15.0


def _stops56():
    """The height of the stops under the seesaw's ends for the record being built (0: none)."""
    return LOWEND56_H if SCN.sw56("LOWEND") != "O" else 0.0


# v0.57 (vision/flaws_v056.md R3 and O4), each behind a switch of scene.sw57:
#   SEAT "B": each end of the plank carries a seat, a pad that turns up into a back behind the rider (draw.seesaw `seat57`, draw.SEESAW_SEAT57),
#   and whoever sits on the low end is set down on it as the children were in v0.50: the underside of his own drawing on the pad's top, where
#   v0.56 drew his hips over the plank and hid it ("he could be read as sitting on the plank or just leaning/perched on it", v056 pic_51;
#   "sitting just in front of / beside the low end of the seesaw rather than squarely on its seat", pic_92). The cast's switch of the same
#   name (castlib.actions.SEAT57) lifts his hips over his feet by as much, so that the feet stay on the ground: THE TWO GO TOGETHER. The stops
#   are no longer blocks standing on the grass, one of them alone far below the raised end ("small dark blocks under each end", pic_92): a
#   rubber buffer hangs under each end and goes up with it, so nothing stands under the child, and the one under the low end is pressed flat.
#   The handle of the low rider's end is not drawn (draw.seesaw `hide57`). "O": v0.56's.
#   SEAT "D" (round 2): "B", and each seat is drawn where its rider sits (`_seat57`): the back upright in the picture with its face just
#   inside the rear of the rider's hips, and under a low rider the pad on under his thighs to the back of his knee. With the seat at the plank's
#   end and its back leaning away, the bench's readers had him before it: "The man appears to sit on the beam in front of the yellow seat
#   rather than on the seat itself", "The man sits slightly inboard of his seat". The riders are where "B" has them.
#   HEAVY "B" (SeesawHeavy): the grown rider has no book; he sits with a hand on each knee and looks up at the child (the cast's pose
#   seesaw_low_look, castlib.actions.HEAVY57). Both of v0.56's half marks were a reader who had the man reading and "ignoring" the child
#   and gave no weight. "O": he reads, as since revision 7.
SEAT57_LOW = ("seesaw_low", "seesaw_low_read", "seesaw_low_look")
# v0.58 (vision/flaws_v057.md R3 and O2), each behind a switch of scene.sw58:
#   RIDE "B" (SeesawPlay): the rider of the raised end of a seesaw at play sits in the cast's pose seesaw_high (castlib.actions.RIDE58: THE CAST
#   MUST HOLD IT), set on the plank and its handle raised to the fists as a stuck child's is. "O": `sit`, or seesaw_stuck beside a teenager.
#   SEATFIT "B" (`_seat57`): under a low rider the pad runs on to SEATFIT58_KNEE units short of his near foot. It goes with the cast's
#   LOWSIT58 "B", which sets that foot under the knee. "O": 42 units short (SEAT57_D["knee"]).
RIDE58_POSE = "seesaw_high"
SEATFIT58_KNEE = 15.0
SEAT50_POSES += (RIDE58_POSE,)
GRIP32 += (RIDE58_POSE,)
# v0.88: whoever rides the low end at play sits in `seesaw_ride`, the cast's `sit` with both fists on the bar draw.seesaw stands before that seat (assets/hand_model,
# hand_jobs.SAME). In `sit` the jointed hands lay on the knees, where the bar comes down ("his grip is a bit hard to make out", v0.88's screen, twice)
RIDE88_POSE = "seesaw_ride"
SEAT50_POSES += (RIDE88_POSE,)
SEAT57_D = dict(over=6.0, knee=42.0, pad=46.0, lo=1.0, hi=26.0)     # (D) how far inside the hips' rear the back's face stands; how far short
#                                                                     of a low rider's near foot the pad ends; a child's pad; the back's range


def _seat57(lib, q, v, s, a, inset, low):
    """v0.57 (SEAT "D"): where the seat of the placed rider `q` (drawing `v`) is drawn on its end of the plank, for draw.seesaw `seat57`: `ub`,
    how far in from the plank's end the middle line of the seat's back stands, and `u1`, where the pad ends, both in units along the plank.
    The back's face lies SEAT57_D["over"] units inside the rearmost point of the drawing behind its seat anchor, measured over the rows of
    the hips (12 render px above the anchor to its underside); a low rider's pad runs on to SEAT57_D["knee"] units short of his near foot.
    s: the scale; a: the tilt in radians; inset: draw.seesaw's."""
    import numpy as np
    A_ = q.m["anchors"]
    sx_, sy_ = A_["seat"]["px"]
    al = np.asarray(lib.image(v))[:, :, 3] > 127
    f0 = 1
    if "gaze_target" in A_ and "eye_L" in A_:
        f0 = 1 if A_["gaze_target"]["px"][0] >= (A_["eye_L"]["px"][0] + A_["eye_R"]["px"][0]) / 2 else -1
    c0 = int(round(sx_))
    rear = 0
    y_ = int(round(sy_)) - 12
    while 0 <= y_ < al.shape[0] and (y_ <= int(round(sy_)) or al[y_, c0]):
        c_ = c0
        if 0 <= c_ < al.shape[1] and al[y_, c_]:
            while 0 <= c_ - f0 < al.shape[1] and al[y_, c_ - f0]:
                c_ -= f0
            rear = max(rear, abs(c_ - c0))
        y_ += 1
    ca = math.cos(a)
    useat = inset + 8 / ca                                        # the seat anchor, along the plank from its end (draw.seesaw's seat point)
    face = useat - rear * q.k / s / ca + SEAT57_D["over"]
    ub = min(SEAT57_D["hi"], max(SEAT57_D["lo"], face - D.SEESAW_SEAT57["w"] / 2 - 3.0))
    u1 = ub + SEAT57_D["pad"]
    if low:
        feet = [A_[f_]["px"] for f_ in ("foot_L", "foot_R") if f_ in A_]
        if feet:
            fx_ = max(feet, key=lambda p_: p_[1])[0]              # the near foot: the lower of the two in the drawing
            if SCN.sw58("SEATFIT") != "O":
                # v0.58 (SEATFIT; with the cast's LOWSIT58, whose near shin stands upright over its foot): the pad on under the whole thigh
                # to the back of that shin, SEATFIT58_KNEE units short of the foot. With v0.57's 42 units, which fitted a foot set far ahead
                # of the knee, the pad ends under the middle of the thigh and grass shows between its end, the thigh and the plank
                u1 = max(u1, useat + abs(fx_ - sx_) * q.k / s / ca - SEATFIT58_KNEE)
                return {"ub": ub, "u1": u1}
            u1 = max(u1, useat + abs(fx_ - sx_) * q.k / s / ca - SEAT57_D["knee"])
    return {"ub": ub, "u1": u1}


class SeesawPlay(T):
    id = "seesaw"
    settings = PG
    needs = {"playground": {"seesaw"}}
    uses = ("seesaw",)
    # the playground seesaw stands in front of the bench: a dog begging at the bench end had nowhere to sit
    exclusive = ("seesaw", "bench_front")
    content = 2

    def bind(self):
        sc = self.sc
        pa = pb = RIDE88_POSE
        if SCN.PLACEMENT_REV >= 8:
            # revision 8: two children of a size where they are free; a teenager with a child sits on the
            # low end with the feet on the ground, the child up high holding on (a teenager on a seesaw
            # barely tipped, the end off the ground, looked wrong)
            picked = []
            for _ in range(2):
                try:
                    picked.append(sc.person(KIDS))
                except PlacementError:
                    picked.append(sc.person(YOUNG))
            self.a, self.b = picked
            wa, wb = (sc.lib.kind(f) for f in (self.a, self.b))
            if wa != wb:
                pa, pb = ("seesaw_low", "seesaw_stuck") if wa == "teen" else ("seesaw_stuck", "seesaw_low")
        else:
            self.a, self.b = sc.person(YOUNG), sc.person(YOUNG)
        self.va = sc.need(self.a, pa, sc.rng.choice(["happy", "laughing", "smile"]), 90)
        self.vb = sc.need(self.b, pb, sc.rng.choice(["happy", "laughing", "smile"]), 90)
        ride_parts(sc, self.va)
        ride_parts(sc, self.vb)
        self.hi58 = {}
        if SCN.sw58("RIDE") != "O":
            # v0.58 (RIDE; vision/flaws_v057.md O2): whoever is on the raised end rides in the cast's pose seesaw_high (castlib.actions.RIDE58),
            # the thighs along the falling plank and both fists on the handle, where a child sat as on a bench with the thighs level over a
            # plank that falls away ("sits slightly above the see-saw seat", v057 pic_07; "her placement looks a little floating", pic_79)
            # or bowed over fists at the chin (seesaw_stuck). Which end rises is known in place(): the pose is asked for both riders here,
            # beside the draws above, which stay as they were
            for v_ in (self.va, self.vb):
                if v_[1] in (RIDE88_POSE, "seesaw_stuck"):
                    self.hi58[v_] = sc.need(v_[0], RIDE58_POSE, v_[2], 90)
                    ride_parts(sc, self.hi58[v_])

    def ride(self, tilt, ea, eb, va, vb, bumper=0.0):
        """Redraw the seesaw at `tilt` and sit the two riders on its ends, facing each other. bumper (v0.56, LOWEND): the stops' height."""
        sc = self.sc
        x56 = {"bumper": bumper, **({"backs": True} if SCN.sw56("LOWEND") == "C" else {})} if bumper else {}
        seat57 = bool(bumper) and SCN.sw57("SEAT") != "O"
        if seat57:
            x56["seat57"] = True          # (v0.57, SEAT) a seat with a back on each end and the buffers under the plank
            x56["hide57"] = tuple(e_ for e_, v_ in (("left", va), ("right", vb)) if v_[1] in SEAT57_LOW)
        geo57 = {}
        A = sc.S.anchors["seesaw"]
        s = sz(A["depth"])
        rev26 = SCN.PLACEMENT_REV >= 26
        rev29_ = SCN.PLACEMENT_REV >= 29
        ups = (handle_up(va), handle_up(vb))
        rise50 = {}
        if SCN.PLACEMENT_REV >= 47 and SEAT50 == "B" and rev29_ and SEESAW31 == "U":
            # revision 47 (templates.SEAT50): each child's rise measured from its own drawing, and its handle with it
            _, info0 = D.seesaw(A["cx"], A["base_y"], s, tilt=tilt, inset=D.SEESAW_IN28 if rev26 else 0, ground=rev26, **x56)
            ta_, ca_ = math.tan(math.radians(tilt)), math.cos(math.radians(tilt))
            ups = list(ups)
            for i_, (v_, end_, sg_) in enumerate(((va, "left", 1), (vb, "right", -1))):
                if v_[1] not in SEAT50_POSES and not (seat57 and v_[1] in SEAT57_LOW):
                    continue
                q_ = sc.placed(v_, 0, 0, sc.mirror_for(v_, sg_), depth_y=A["depth"] + 2)
                vn_ = vid(v_[0], v_[1] + "~" + (low_parts(v_)[0] if v_[1] in SEAT57_LOW else "near"), v_[2], v_[3])
                under_ = _under50(sc.lib, q_, vn_)
                if seat57 and SCN.sw57("SEAT") == "D":
                    # (v0.57, SEAT "D") the seat drawn where this rider sits
                    geo57[end_] = _seat57(sc.lib, q_, vn_, s, math.radians(tilt), D.SEESAW_IN28 if rev26 else 0, v_[1] in SEAT57_LOW)
                if under_ <= 0:
                    continue
                # (the plank's top edge straight under the seat point lies 6 - 8 tan - 7 / cos units from it: draw.seesaw)
                # (v0.57, SEAT) the low rider on the seat's top. A child stays where v0.50 set it, on the plank, and the seat's pad shows
                # behind and ahead of it: lifted onto the pad, 7 units, the children moved what was placed after them in three of v0.56's
                # five pictures of the seesaw at play
                top_ = D.SEESAW_SEAT57["h"] + D.SEESAW_SEAT57["w"] / 2 if v_[1] in SEAT57_LOW else 7
                rise50[end_] = (-6 * s + sg_ * 8 * s * ta_ + top_ * s / ca_ - SEAT50_SINK * s + under_) / s - D.RIDE24["seesaw"]
                if v_[1] in SEAT57_LOW:
                    continue                     # (his handle is not drawn: draw.seesaw `hide57`)
                ups[i_] = rise50[end_] if v_[1] in GRIP32 else rise50[end_] - RIDE31[SEESAW31][0]
            ups = tuple(ups)
        if geo57:
            x56["seat57"] = geo57
        svg, info = D.seesaw(A["cx"], A["base_y"], s, tilt=tilt, inset=D.SEESAW_IN28 if rev26 else 0, ground=rev26, pad=rev29_ and SEESAW31 == "P",
                             **({"up": ups} if any(ups) else {}), **({"arch": ("left" in rise50, "right" in rise50)} if rise50 else {}), **x56)
        placed = []
        for eid, v, end, want in ((ea, va, "left", 1), (eb, vb, "right", -1)):
            # revision 30: (bench) the man reading turned away from the plank
            turn_ = SCN.PLACEMENT_REV >= 30 and LOW32 == "F" and v[1] == "seesaw_low_read"
            p = sc.placed(v, 0, 0, sc.mirror_for(v, -want if turn_ else want), depth_y=A["depth"] + 2, eid=eid)
            seat = info["seats"][end]
            if turn_:
                sg_, a_ = (1 if end == "left" else -1), math.radians(tilt)
                seat = (seat[0] - sg_ * LOW_IN32 * s * math.cos(a_), seat[1] + sg_ * LOW_IN32 * s * math.sin(a_))
            rise_ = rise50.get(end, ride_rise(v, turn_))
            p.move_anchor_to("seat", (seat[0], seat[1] - (D.RIDE24["seesaw"] + rise_) * s) if SCN.PLACEMENT_REV >= 22 else seat)
            if not sc.fits(p.bbox(), limit=0.15):
                return None
            if SCN.PLACEMENT_REV >= 7 and p.has_anchor("foot_L") and p.has_anchor("foot_R"):
                # revision 7: the low rider's shadow under the feet, not under the seat point
                p.shadow_x = (p.anchor("foot_L")[0] + p.anchor("foot_R")[0]) / 2
            p.no_shadow = rev26
            if rev29_ and SEESAW31 != "O" and not turn_:
                # revision 29: astride the plank, one leg each side of it (the whole figure drawn in front: "the plank seems to pass behind or through his thigh")
                fam_, pose_, expr_, yaw_ = v
                pa_, pb_ = low_parts(v)
                p.draw_v = vid(fam_, pose_ + "~" + pa_, expr_, yaw_)
                q_ = Placed(sc.lib, vid(fam_, pose_ + "~" + pb_, expr_, yaw_), p.X, p.Y, p.mirror, p.depth_y, eid + "_farleg", "background")
                uri_, x0_, y0_, w_, h_ = q_.image_data()
                sc.svg(eid + "_farleg", "The rider's far leg, behind the plank", f'<image x="{x0_:.2f}" y="{y0_:.2f}" width="{w_}" height="{h_}" href="{uri_}"/>', A["depth"] - 0.5, q_.bbox(), "background")
            placed.append(p)
        if SCN.sw62("HANDLE") != "O" and seat57:
            # v0.62 (the scene's switch HANDLE, TPDB_HANDLE62; vision/flaws_v061.md R3): the low rider's handle is drawn where his fists are (the cast's GRIP62,
            # whose pose holds the anchor `handle`), so that he holds it. A pose without the anchor keeps v0.61's handle. "O": v0.61's
            grip62 = {e_: p_.anchor("handle") for e_, v_, p_ in (("left", va, placed[0]), ("right", vb, placed[1]))
                      if v_[1] in SEAT57_LOW and p_.has_anchor("handle")}
            if grip62:
                svg, info = D.seesaw(A["cx"], A["base_y"], s, tilt=tilt, inset=D.SEESAW_IN28 if rev26 else 0, ground=rev26, pad=rev29_ and SEESAW31 == "P",
                                     **({"up": ups} if any(ups) else {}), **({"arch": ("left" in rise50, "right" in rise50)} if rise50 else {}),
                                     grip62=grip62, **x56)
        h63 = SCN.sw63("HANDLE") if seat57 else "O"
        if h63 != "O":
            # v0.63 (the scene's switch HANDLE, TPDB_HANDLE63; vision/flaws_v062.md R3: "the man's hands are not on his handle"). "B": v0.62's HANDLE at
            # this revision: the handle of the man who sits low (seesaw_low_look) is drawn where his fists close (the cast's GRIP63 "B", whose pose
            # holds the anchor `handle`); a pose without the anchor keeps v0.62's handle. "C": no handle at his end; his hands stay on his knees (with
            # the cast's GRIP63 "O"). "O": v0.62's (a handle a hand's breadth ahead of his hands)
            grip63 = {e_: p_.anchor("handle") for e_, v_, p_ in (("left", va, placed[0]), ("right", vb, placed[1]))
                      if v_[1] == "seesaw_low_look" and p_.has_anchor("handle")} if h63 == "B" else {}
            bare63 = tuple(e_ for e_, v_ in (("left", va), ("right", vb)) if v_[1] == "seesaw_low_look") if h63 == "C" else ()
            if grip63 or bare63:
                svg, info = D.seesaw(A["cx"], A["base_y"], s, tilt=tilt, inset=D.SEESAW_IN28 if rev26 else 0, ground=rev26, pad=rev29_ and SEESAW31 == "P",
                                     **({"up": ups} if any(ups) else {}), **({"arch": ("left" in rise50, "right" in rise50)} if rise50 else {}),
                                     **({"grip62": grip63} if grip63 else {}), **({"bare63": bare63} if bare63 else {}), **x56)
        if SCN.PLACEMENT_REV >= 11:
            # revision 11: nobody else stands at the seesaw, now or later (a girl beside the raised end "could
            # look as if standing on the plank")
            sb = info["bbox"]
            room = (sb[0] - 45 * s, sb[1] - 30 * s, sb[2] + 45 * s, sb[3] + 15 * s)
            if any(sc.overlap(room, q.bbox()) > 0 for k_, q in sc.assets.items() if k_ not in (ea, eb)):
                return None
        for e in sc.S.elements:
            if e["id"] == "seesaw":
                e["svg"], e["bbox"] = svg, info["bbox"]
        sc.assets[ea], sc.assets[eb] = placed
        sc.legib_ok |= {("seesaw", ea), ("seesaw", eb)}
        if SCN.PLACEMENT_REV >= 11:
            sc.airzones.append(room)
        return placed

    def place(self):
        sc = self.sc
        ea, eb = sc.eid("seesawkid"), sc.eid("seesawkid")
        tilt = sc.rng.choice([-7, -4, 4, 7])
        if SCN.PLACEMENT_REV >= 6:
            # revision 6: the heavier rider's end is the low one (a teenager up in the air with a small
            # child down on the ground read as the wrong way round); two children of a size may tip either way
            wa, wb = (sc.lib.kind(f) for f in (self.a, self.b))
            order = {"child": 0, "teen": 1, "adult": 2, "older_adult": 2}
            if order.get(wa, 1) != order.get(wb, 1):
                tilt = abs(tilt) if order.get(wa, 1) > order.get(wb, 1) else -abs(tilt)
                if SCN.PLACEMENT_REV >= 8:
                    tilt = math.copysign(math.degrees(math.asin(82 / 212)), tilt)      # the low end on the ground
                    if _stops56():
                        tilt = math.copysign(D.seesaw_rest(_stops56()), tilt)          # (v0.56, LOWEND) on its stop
            elif SCN.PLACEMENT_REV >= 9:
                # revision 9: two children of a kind: the bigger one's end is the low one (the bigger boy up
                # and the smaller girl down "looks off")
                ha = sc.placed(self.va, 0, 800).bbox(); hb = sc.placed(self.vb, 0, 800).bbox()
                tilt = abs(tilt) if (ha[3] - ha[1]) >= (hb[3] - hb[1]) else -abs(tilt)
                if SCN.sw56("TILT") != "O":
                    # v0.56 (TILT; vision/flaws_v055.md C8): "The tilt of the see-saw is quite small" (v055 pic_17)
                    tilt = math.copysign(D.seesaw_rest(_stops56()) if _stops56() else TILT56, tilt)
        va, vb = self.va, self.vb
        if getattr(self, "hi58", None):
            # (v0.58, RIDE) the rider of the raised end in seesaw_high: a tilt above 0 lifts the right end, which is b's
            if tilt > 0:
                vb = self.hi58.get(vb, vb)
            else:
                va = self.hi58.get(va, va)
        if not self.ride(tilt, ea, eb, va, vb, **({"bumper": _stops56()} if _stops56() else {})):
            return False
        self.act(self.a, "playing on the seesaw", ["playing on the seesaw", "on the seesaw", "seesawing", "teeter-totter"], "seesaw", [ea])
        self.act(self.b, "playing on the seesaw", ["playing on the seesaw", "on the seesaw", "seesawing", "teeter-totter"], "seesaw", [eb])
        return True


class SandboxPlay(T):
    id = "sandbox"
    settings = PG
    needs = {"playground": {"sandbox"}}
    uses = ("sandbox",)
    exclusive = ("sandbox",)

    def bind(self):
        sc = self.sc
        self.p = sc.person(KIDS)
        # revision 6: kneeling at the castle, patting it with a spade (sitting beside it read as resting)
        pose = "sand_build" if SCN.PLACEMENT_REV >= 6 else "sit_ground"
        self.vp = sc.need(self.p, pose, sc.rng.choice(["happy", "smile", "focused"]), 45)

    def place(self):
        sc = self.sc
        A = sc.S.anchors["sandbox"]
        ep = sc.eid("sandkid")
        inner = A["inner"]
        if SCN.PLACEMENT_REV >= 6:
            return self.place_building(A, ep, inner)
        y0, y1 = inner[0][1] + 30, inner[2][1] - 4
        for _ in range(40):
            Y = sc.rng.uniform(y0, y1)
            t = (Y - inner[0][1]) / max(1, inner[3][1] - inner[0][1])
            xl = inner[0][0] + (inner[3][0] - inner[0][0]) * t + 40
            xr = inner[1][0] + (inner[2][0] - inner[1][0]) * t - 40
            X = sc.rng.uniform(xl, xr)
            p = sc.placed(self.vp, X, Y, sc.rng.random() < 0.5, eid=ep)
            if not sc.fits(p.bbox(), limit=0.15):
                continue
            s = sz(Y)
            f = p.facing() or 1
            cx_ = X + f * 120 * s
            if not (xl - 30 <= cx_ <= xr + 30):
                continue
            castle, cbb = D.sandcastle(cx_, Y + 6 * s, s, heaped=SCN.PLACEMENT_REV >= 24)
            pail, pbb = D.sand_pail(X - f * 80 * s, Y + 10 * s, s * 0.9)
            sc.assets[ep] = p
            ec = sc.svg(sc.eid("sandcastle"), "Sandcastle", castle + pail, Y + 6, (min(cbb[0], pbb[0]), cbb[1], max(cbb[2], pbb[2]), Y + 12 * s), "scored")
            self.act(self.p, "building a sandcastle in the sandbox", ["building a sandcastle", "playing in the sand", "playing in the sandbox", "sandcastle"], "sandcastle", [ep, ec])
            return True
        return False


# v0.31 bench (isolation_v031.md): how far beyond the spade the castle stands (at 26 the hand went behind it: "the hand and castle merge a little")
CASTLE31 = 52


def _sandbox_place_building(self, A, ep, inner):
    """Revision 6: the child kneels in the sandbox with the castle right under the spade."""
    sc = self.sc
    # (revision 24: and back from the front rim, castle and all: "its base seems to overlap the wooden frame")
    y0, y1 = inner[0][1] + 30, inner[2][1] - (26 if SCN.PLACEMENT_REV >= 24 else 4)
    for _ in range(60):
        Y = sc.rng.uniform(y0, y1)
        t = (Y - inner[0][1]) / max(1, inner[3][1] - inner[0][1])
        xl = inner[0][0] + (inner[3][0] - inner[0][0]) * t + 30
        xr = inner[1][0] + (inner[2][0] - inner[1][0]) * t - 30
        X = sc.rng.uniform(xl, xr)
        p = sc.placed(self.vp, X, Y, sc.rng.random() < 0.5, eid=ep)
        if not sc.fits(p.bbox(), limit=0.15):
            continue
        s = sz(Y)
        f = p.facing() or 1
        tx, ty = p.anchor("spade_tip") if p.has_anchor("spade_tip") else (X + f * 60 * s, Y - 30 * s)
        cs = s * 0.85
        # the castle stands just beyond the spade, its near wall under the blade
        cx_ = tx + f * (CASTLE31 if SCN.PLACEMENT_REV >= 29 else 26) * cs
        if not (xl - 20 <= cx_ <= xr + 20):
            continue
        castle, cbb = D.sandcastle(cx_, Y + 4 * s, cs, heaped=SCN.PLACEMENT_REV >= 24)
        if SCN.PLACEMENT_REV >= 11:
            # revision 11: the child and the castle wholly inside the sand, clear of the frame (a child whose
            # legs reached over the edge: "unclear whether kneeling inside it or on the rim")
            pb = p.bbox()
            if min(pb[0], cbb[0]) < xl - 30 + 6 or max(pb[2], cbb[2]) > xr + 30 - 6:
                continue
        sc.assets[ep] = p
        ec = sc.svg(sc.eid("sandcastle"), "Sandcastle", castle, Y + 6, cbb, "scored")
        self.act(self.p, "building a sandcastle in the sandbox", ["building a sandcastle", "making a sandcastle", "playing in the sand", "playing in the sandbox", "digging in the sand", "sandcastle"], "sandcastle", [ep, ec])
        return True
    return False


SandboxPlay.place_building = _sandbox_place_building


# v0.62 (SLIDEIN): deep: how far under the near rim the slider's underside lies, in units (v0.61: 1 above); post: how far from the chute's top
# the near side drawn over the slider starts, in units
SLIDE62 = dict(deep=9.0, post=14.0)
# v0.68 (SLIDESEAT; vision/flaws_v067.md R3: "The girl appears to sit slightly above the chute surface rather than clearly on it", v067 pic_26;
# "slightly in the air above the chute in places", pic_100). "O": v0.67's (SLIDEFOOT "C"): the figure upright as it is rendered, its underside
# 1 unit under the near rim at the seat anchor; the thighs, about 31 degrees flatter than the chute, rise off it to the far rail at the knee.
# "B": the figure turned about its seat anchor, toward the chute's foot, until its underside rests on a line at the chute's slope at two
# places, the seat and the feet (_rest68; the cast's slide_down: about 8.5 degrees), and that line laid SLIDE68["sink"] units under the near
# rim. The thighs stand off the chute by the angle that is left (about 22 degrees): that is the pose's (castlib.actions.lo_sit_slide)
SLIDE68 = dict(sink=1.0, step=0.25, most=30.0)


def _rest68(q, u, f):
    """v0.68 (SLIDESEAT "B"): the turn in degrees (clockwise in the picture for f > 0) at which the placed, unturned figure q, turned about its
    seat anchor, rests on a line along u (the unit vector down the chute, toward f) at its seat and at its feet; and how far under the seat
    anchor that line then lies, square to the chute, in scene px. The underside is the sprite's own opaque pixels, as _under50 reads it:
    the seat is the deepest of them at or behind the anchor, the feet the deepest of those over half the figure's reach down the chute."""
    import numpy as np
    al = np.asarray(q.lib.image(q.v))[:, :, 3] > 127
    ys_, xs_ = np.nonzero(al)
    sx_, sy_ = q.anchor("seat")
    px_ = q.X + q.s * q.k * (xs_ - q.gx) - sx_
    py_ = q.Y + q.k * (ys_ - q.gy) - sy_
    nx_, ny_ = (-u[1], u[0]) if u[0] >= 0 else (u[1], -u[0])     # square to the chute, downward
    th_ = 0.0
    while True:
        a_ = math.radians(f * th_)
        X_, Y_ = px_ * math.cos(a_) - py_ * math.sin(a_), px_ * math.sin(a_) + py_ * math.cos(a_)
        t_, n_ = X_ * u[0] + Y_ * u[1], X_ * nx_ + Y_ * ny_
        if n_[t_ >= 0.5 * t_.max()].max() >= n_[t_ <= 0].max() or th_ >= SLIDE68["most"]:
            return th_, float(n_.max())
        th_ += SLIDE68["step"]


class SlidePlay(T):
    id = "slide"
    settings = PG
    needs = {"playground": {"slide"}}
    uses = ("slide",)
    exclusive = ("slide",)

    def bind(self):
        sc = self.sc
        self.p = sc.person(KIDS)
        self.at_top = sc.rng.random() < 0.5
        if SCN.PLACEMENT_REV >= 8:
            self.at_top = False     # revision 8: always on the way down the chute (below)
        if self.at_top and SCN.PLACEMENT_REV >= 7:
            # revision 7: sitting at the top of the chute, ready to go down (standing up there with the
            # arms raised "looks a bit unsafe")
            self.vp = sc.need(self.p, "sit", sc.rng.choice(["happy", "laughing"]), 90)
        elif self.at_top:
            self.vp = sc.need(self.p, "cheer", sc.rng.choice(["happy", "laughing"]), 45)
        elif SCN.PLACEMENT_REV >= 8:
            # revision 8: half way down the chute, legs out along it and arms up (sitting at its foot read
            # as "has just come down the slide or is simply resting")
            self.vp = sc.need(self.p, "slide_down", sc.rng.choice(["happy", "laughing"]), 90)
        else:
            self.vp = sc.need(self.p, "sit_ground", sc.rng.choice(["happy", "laughing", "surprised"]), 90)

    def place(self):
        sc = self.sc
        A = sc.S.anchors["slide"]
        ep = sc.eid("slidekid")
        if self.at_top and SCN.PLACEMENT_REV >= 7:
            x, y = A["platform"]
            f = 1 if A["bottom"][0] > x else -1
            s = sz(A["depth"])
            p = sc.placed(self.vp, 0, 0, sc.mirror_for(self.vp, f), depth_y=A["depth"] + 1, eid=ep)
            p.move_anchor_to("seat", (x + f * 44 * s, y + 4 * s))
            if not sc.fits(p.bbox(), limit=0.2):
                return False
            sc.assets[ep] = p
            sc.legib_ok.add(("slide", ep))
            self.act(self.p, "sitting at the top of the slide, about to go down", ["at the top of the slide", "about to slide down", "on the slide", "playing on the slide"], "slide", [ep])
            return True
        if self.at_top:
            x, y = A["platform"]
            p = sc.placed(self.vp, x, y, sc.rng.random() < 0.5, depth_y=A["depth"] + 1, eid=ep)
            if not sc.fits(p.bbox(), limit=0.2):
                return False
            sc.assets[ep] = p
            sc.legib_ok.add(("slide", ep))
            self.act(self.p, "standing at the top of the slide", ["at the top of the slide", "on the slide", "playing on the slide", "cheering"], "slide", [ep])
            return True
        if SCN.PLACEMENT_REV >= 8 and "chute" in A:
            (x0, y0), (x1, y1) = A["chute"]
            f = 1 if x1 > x0 else -1
            for t in (0.48, 0.40, 0.56):
                p = sc.placed(self.vp, 0, 0, sc.mirror_for(self.vp, f), depth_y=A["depth"] + 1, eid=ep)
                drop = D.RIDE24["slide"] if SCN.PLACEMENT_REV >= 22 else 8 if SCN.PLACEMENT_REV >= 9 else 3
                if SCN.PLACEMENT_REV >= 47 and SLIDE50 in ("A", "T") and "chute_poly" in A:
                    # revision 47 (templates.SLIDE50): the slider's own underside SEAT50_SLIDE units below the chute's rim ("A"), or on the
                    # far rail's top edge, 15.5 units above the rim ("T")
                    under_ = _under50(sc.lib, p, p.v)
                    if under_ > 0:
                        drop = (SEAT50_SLIDE if SLIDE50 == "A" else -15.5) - under_ / sz(A["depth"])
                if SCN.sw61("SLIDEFOOT") == "C":
                    # v0.61 (draw.slide, SLIDEFOOT "C"): the slider's underside on the chute's floor, just above the near side's rim
                    drop = 1.0 - _under50(sc.lib, p, p.v) / sz(A["depth"])
                if SCN.sw62("SLIDEIN") != "O" and SCN.sw61("SLIDEFOOT") == "C":
                    # v0.62 (the scene's switch SLIDEIN; vision/flaws_v061.md R6): the slider's underside SLIDE62["deep"] units under the near
                    # side's rim, down inside the chute; the near side is drawn again over it, below
                    drop = SLIDE62["deep"] - _under50(sc.lib, p, p.v) / sz(A["depth"])
                p.move_anchor_to("seat", (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + drop * sz(A["depth"])))
                if SCN.sw68("SLIDESEAT") != "O" and SCN.sw61("SLIDEFOOT") == "C":
                    # v0.68 (SLIDESEAT "B", SLIDE68): turned to rest on the chute at the seat and the feet, that line SLIDE68["sink"] units
                    # under the near rim, the seat anchor where it was along the chute
                    l_ = math.hypot(x1 - x0, y1 - y0)
                    u_ = ((x1 - x0) / l_, (y1 - y0) / l_)
                    th_, n_ = _rest68(p, u_, f)
                    p.move_anchor_to("seat", (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + SLIDE68["sink"] * sz(A["depth"]) - n_ / abs(u_[0])))
                    p.rot = (f * th_,) + tuple(p.anchor("seat"))
                if sc.fits(p.bbox(), limit=0.2):
                    break
            else:
                return False
            sc.assets[ep] = p
            sc.legib_ok.add(("slide", ep))
            if SCN.PLACEMENT_REV >= 47 and SLIDE50 in ("A", "B") and "chute_poly" in A:
                # revision 47 (templates.SLIDE50): the chute's near wall drawn again over the slider, whose hips lie below its rim: in the chute,
                # where the whole figure in front of the wall was "slightly above the chute surface"
                cp_ = A["chute_poly"]
                sc.svg(ep + "_wall", "The slide's near wall, in front of the slider", D.poly(cp_, D.C["yellow"]), p.z + 0.5,
                       (min(c[0] for c in cp_), min(c[1] for c in cp_), max(c[0] for c in cp_), max(c[1] for c in cp_)), "background")
            if SCN.sw62("SLIDEIN") != "O" and SCN.sw61("SLIDEFOOT") == "C" and "chute_poly" in A:
                # (v0.62, SLIDEIN) the near side again, in front of the slider: the stretch of it beside the child only, its upper and lower
                # edges drawn and its two ends not, so that it runs on into the chute's own near side (the whole side again would cover the
                # red post at its top)
                c_ = A["chute_poly"]
                b_ = p.bbox()
                xs_ = sorted((c_[0][0], c_[1][0]))
                xa_, xb_ = max(xs_[0] + SLIDE62["post"] * sz(A["depth"]), b_[0] - 12), min(xs_[1], b_[2] + 12)
                if xb_ > xa_:
                    def on_(p0_, p1_, x_):
                        return (x_, p0_[1] + (p1_[1] - p0_[1]) * (x_ - p0_[0]) / (p1_[0] - p0_[0]))
                    ua_, ub_, la_, lb_ = on_(c_[0], c_[1], xa_), on_(c_[0], c_[1], xb_), on_(c_[5], c_[4], xa_), on_(c_[5], c_[4], xb_)
                    wall_ = (D.flat(D.poly_d([ua_, ub_, lb_, la_], True), D.C["yellow"])
                             + D.line(*ua_, *ub_, D.OUT, D.OW) + D.line(*la_, *lb_, D.OUT, D.OW))
                    sc.svg(ep + "_side", "The slide's near side, in front of the slider", wall_, p.z + 0.5,
                           (xa_, min(ua_[1], ub_[1]), xb_, max(la_[1], lb_[1])), "background")
            self.act(self.p, "sliding down the slide", ["going down the slide", "sliding down", "sliding", "on the slide", "playing on the slide"], "slide", [ep])
            return True
        x, y = A["bottom"]
        p = sc.placed(self.vp, 0, 0, sc.mirror_for(self.vp, 1), depth_y=A["depth"] + 1, eid=ep)
        p.move_anchor_to("seat", (x - 30 * sz(y), y - 26 * sz(y)))
        if not sc.fits(p.bbox(), limit=0.2):
            return False
        sc.assets[ep] = p
        sc.legib_ok.add(("slide", ep))
        self.act(self.p, "sliding down the slide", ["going down the slide", "sliding", "on the slide", "playing on the slide"], "slide", [ep])
        return True


# v0.65 (PRAMPATH; vision/flaws_v064.md R7: "the pushchair stands partly off the edge of the path on the grass", picture 56; "the man walks on the
# grass while the pram's wheels are on the path", 76). "O": revision 50's rule (PRAM), two points under the pram's body on the path and nothing asked
# of the pusher. In v0.64's four park pictures the pusher's feet are 12 to 162 units off the path, and a front wheel is 11 and 30 units past its far
# edge in two. "B": the pram and its pusher on one surface. From the pusher's rear heel to the front wheel's rim, on the ground line and a little
# above it, either every point is on the path, PRAM65_IN units inside its edges, or none is within PRAM65_GAP units of it. A place on the path is
# looked for first. The park's path is 58 to 186 units wide and the two need 208 to 312 across it, so in the park they are on the grass.
# "C": as B, and where no such place is found, revision 50's rule is tried last (the pram on the path and the pusher wherever he then stands).
PRAM65_GAP = 16.0
PRAM65_IN = 6.0


def _pram_ground65(sc, p, x, f, s, want):
    """PRAMPATH: are the pusher p and the pram at x (drawn toward f, size s) wholly on the path (want "path") or wholly clear of it ("grass")?"""
    feet = [p.anchor(n)[0] for n in ("foot_L", "foot_R") if p.has_anchor(n)] or [p.X]
    lo, hi = sorted(((min(feet) if f > 0 else max(feet)) - f * 14 * s, x + f * 60 * s))
    m = PRAM65_IN if want == "path" else PRAM65_GAP
    xs = [lo - m + (hi - lo + 2 * m) * i / 24.0 for i in range(25)]
    on = [sc.on_element("path", x_, y_) for y_ in (p.Y + 2, p.Y - 9 * s, p.Y - 18 * s) for x_ in xs]
    return all(on) if want == "path" else not any(on)


class PushStroller(T):
    id = "push_stroller"
    settings = ("park", "street", "playground")

    def bind(self):
        sc = self.sc
        self.p = sc.person(ADULTS)
        self.vp = sc.need(self.p, "push", sc.rng.choice(["smile", "neutral", "focused"]), 90)

    def place(self):
        sc = self.sc
        ep = sc.eid("pusher")

        def pram(p):
            f = p.facing() or 1
            s = sz(p.Y)
            g = ((p.anchor("push_L")[0] + p.anchor("push_R")[0]) / 2, (p.anchor("push_L")[1] + p.anchor("push_R")[1]) / 2)
            x = g[0] + f * (84 if SCN.PLACEMENT_REV >= 11 else 104) * s
            # v0.62 (BABY; vision/flaws_v061.md O10: a baby much lighter than the man who pushes it, pictures 107, 112). "B": the baby has the
            # pusher's skin colour. "O": v0.61's, the lightest for every baby
            skin62 = "skin1"
            if SCN.sw62("BABY") != "O":
                skin62 = (sc.lib.label(p.family).get("person") or {}).get("skin_tone", "skin1")
            self.pr = D.stroller(x, p.Y + 4, s, f, grip=g, short=SCN.PLACEMENT_REV >= 11, face=SCN.PLACEMENT_REV >= 14, skin=skin62)
            b = self.pr[1]["bbox"]
            if SCN.PLACEMENT_REV >= 11 and not sc.setting_clear((b[0] - 12, b[1] - 12, b[2] + 12, b[3] + 6), only=("stall",)):
                return None     # revision 11: clear of the market stall (a pram "partly inside or under the stall")
            if SCN.sw65("PRAMPATH") != "O" and self.want65 != "old":
                # v0.65 (PRAMPATH, above): the pram and its pusher wholly on the path or wholly clear of it, in place of revision 50's rule
                return [b] if self.want65 is None or _pram_ground65(sc, p, x, f, s, self.want65) else None
            if SCN.sw56("PRAM") != "O" and any(e["id"] == "path" for e in sc.S.elements) \
                    and not all(sc.on_element("path", b[0] + (b[2] - b[0]) * t_, b[3] - 4) for t_ in (0.25, 0.75)):
                # revision 50 (PRAM): where the setting has a path, the pram's wheels are on it (on the grass beside the path it was
                # "a little unusual" to two readers of v0.55's picture 93)
                return None
            return [b]
        if SCN.sw65("PRAMPATH") != "O":
            # v0.65 (PRAMPATH): the same spots and the same way to face, tried for a place on the path and then for one clear of it
            spots65, face65 = self.stand_spots(), sc.rng.choice([1, -1])
            # v0.66 (PRAMLAST; vision/flaws_v065.md R1, picture 56, the one park picture drawn by PRAMPATH's last try: "The pushchair has left
            # the path and is on/near the edge of the grass"; its wheels are on the path, the front one at its edge, the man's feet on the
            # grass). "B": revision 50's rule is no longer tried last (the rule is PRAMPATH's "B": the path, then the grass, nothing else).
            # "O": v0.65's, the old rule as the last try
            last66 = ("old",) if SCN.sw65("PRAMPATH") == "C" and SCN.sw66("PRAMLAST") == "O" else ()
            for self.want65 in ((("path", "grass") + last66) if any(e["id"] == "path" for e in sc.S.elements) else (None,)):
                p = self.place_with(ep, self.vp, spots65, want_face=face65, extras=pram)
                if p:
                    break
        else:
            p = self.place_with(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1]), extras=pram)
        if not p:
            return False
        svg, info = self.pr
        es = sc.svg(sc.eid("stroller"), "Baby stroller", svg, p.Y + 4, info["bbox"], "scored")
        self.act(self.p, "pushing a baby in a stroller", ["pushing a stroller", "pushing a pram", "pushing a baby carriage", "baby", "walking with a baby", "buggy"], "stroller", [ep, es])
        return True


EVENTS = [WalkDog, WaterFlowers, HoseWater, Sweep, Rake, Dig, PlantFlowers, Carry, CarryBag, BenchSit, DrinkBench, Picnic, FlyKite,
          Balloon, Swing, HangLaundry, PlayCatch, KickBall, Jump, Photo, Fishing, FeedBirds, IceCream, PaintFence, Run, Wave,
          DogSleeping, CatSleeping, GoatGrazing, DogPlaying, BirdPerched, DucksSwimming, BirdsFlying, CatOnFence,
          SeesawPlay, SandboxPlay, SlidePlay, PushStroller]
for _c in EVENTS:
    _c.kind = "event"


# ============================================================================ inference modules
class BlockedHose(T):
    id = "blocked_hose"
    kind = "inference"
    settings = ("garden",)
    needs = {"garden": {"hose_reel"}}
    exclusive = ("hose_reel",)
    units, content = 1, 3
    # revision 48 (flaws_v050.md O7): never under the storm clouds, as the watering templates since revision 30. Both v0.50 pictures that had
    # the two together drew the remark: "Watering with a hose just before a storm is also a little ironic." (v050 pic_38)
    sky = "clear" if SCN.PLACEMENT_REV >= 48 else None

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        # (revision 41: a dog, never a goat, templates.HOSE43)
        self.a = sc.animal(["dog"] if (SCN.PLACEMENT_REV >= 41 and HOSE43 == "B") else ["dog", "goat"])
        self.vp = sc.need(self.p, "hose_inspect", "puzzled", 90)
        # (revision 44: a pose of its own, in profile, templates.HOSE47)
        self.h47 = SCN.PLACEMENT_REV >= 44 and HOSE47 in ("B", "C", "D")
        if self.h47:
            self.va = sc.need(self.a, "stand_hose", sc.rng.choice(["neutral", "happy"]), 90)
        else:
            self.va = sc.need(self.a, "stand", sc.rng.choice(["neutral", "happy"]), animal_yaw(sc, self.id))

    # v0.60 (SEEP "C"): the tap stands on the bare strip of the house wall between the door and the corner, right above the reel: how far the
    # middle of its plate lies from the reel's anchor
    TAP60 = (2.0, -152.0)
    TAP61 = (250.0, 690.0)      # v0.61 (TAP): the middle of the plate, on the wall

    def _tap60(self, rx, ry):
        """The drawing, its depth (just in front of the house), its box and its role."""
        tap61 = SCN.sw61("TAP")
        if tap61 != "O":
            # v0.61 (TAP): the tap on the plain wall between the door, which settings.build_garden moves, and the corner ("C": on a stand-pipe)
            tap, tb = D.wall_tap61(*self.TAP61, rx, ry - 40, post=tap61 == "C")
            zh = next((e_["z"] for e_ in self.sc.S.elements if e_["id"] == "house" and "z" in e_), 781)
            return tap, zh + 0.5, tb, "background"
        tap, tb = D.wall_tap60(rx + self.TAP60[0], ry + self.TAP60[1], rx, ry - 40)
        zh = next((e_["z"] for e_ in self.sc.S.elements if e_["id"] == "house" and "z" in e_), 781)
        return tap, zh + 0.5, tb, "background"

    def place(self):
        sc = self.sc
        _reel62(sc)
        if "hose_reel" not in sc.S.anchors:
            # v0.59 (vision/flaws_v058.md, "Not done"): a forced set that holds this beside the frying pan, the can, the upward water or
            # the sprinkler. The planner takes the reel out of a garden that holds one of those (planner._plan, revisions 17 and 19: no
            # reel beside a can), each of them claims the reel so that a free plan never draws the pair, and a forced set is not asked:
            # the next line then stopped the build with KeyError: 'hose_reel'. No reel, no hose: the layout is refused. (No switch: a
            # build that reached here without a reel raised, so no record exists that could come this way.)
            return False
        rx, ry = sc.S.anchors["hose_reel"]
        sc.S.elements = [e_ for e_ in sc.S.elements if e_["id"] != "hose_tail"]
        ep, ea = sc.eid("hoseman"), sc.eid("hoseanimal")
        for X, Y in self.stand_spots(x_range=(560, 1250), y_range=(760, 960), n=120):
            p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, -1), eid=ep)
            if not sc.fits(p.bbox()):
                continue
            # the animal stands on the hose between the reel and the man, facing him (revision 44, templates.HOSE47: facing the reel)
            ax = rx + (X - rx) * sc.rng.uniform(*self.k3((0.62, 0.72), (0.45, 0.62), (0.30, 0.45)))
            ay = Y + sc.rng.uniform(20, 50)
            if not sc.S.walkable(ax, ay):
                continue
            a = sc.placed(self.va, ax, ay, sc.mirror_for(self.va, (1 if rx > ax else -1) if self.h47 else 1), eid=ea)
            if not sc.fits(a.bbox()) or sc.overlap(a.bbox(), p.bbox()) > 0.08:
                continue
            hx, hy = p.anchor("hose_in")
            s = sz(Y)
            if self.h47:
                # revision 44 (templates.HOSE47): the stepped forepaw pinches the hose, with room ahead of it for the swelling and the run from the reel
                pinch = a.anchor("hose_paw")
                if abs(pinch[0] - rx) < 100 * s + 70:
                    continue
                rear = max((a.anchor(k) for k in ("paw_BR", "paw_BL", "paw_FL")), key=lambda q: abs(q[0] - pinch[0]))
                low = max(a.anchor(k)[1] for k in ("paw_BR", "paw_BL", "paw_FL"))
                if max(pinch[1] + HOSE47_GEOM["line"] * s, low + 2 * s) + (HOSE47_GEOM["clear"] + 8) * s > D.H - 4:
                    continue            # (the whole hose inside the picture)
                sc.assets[ep], sc.assets[ea] = p, a
                # v0.56 (templates.HOSE56): "N" and "B" draw the cues that the tap is on; "B" also the hose pressed flat, with no swelling
                h56 = SCN.sw56("HOSE")
                hose, hb = _pinched_hose47(sc, (rx, ry), pinch, rear[0], low, (hx, hy), Y, s, flat56=h56 == "B")
                if SCN.sw64("HOSELEG") != "O":
                    # v0.64 (the scene's switch HOSELEG; vision/flaws_v063.md R4): "B" the hose's stretch from the ground to the hand keeps
                    # clear of the holder's legs and dress (_pinched_hose47, holder64). "O": v0.63's, bowed back over them
                    hose, hb = _pinched_hose47(sc, (rx, ry), pinch, rear[0], low, (hx, hy), Y, s, flat56=h56 == "B", holder64=p)
                eh = sc.svg(sc.eid("hose"), "Garden hose, pinched under the paw", hose, ay - 1, hb, "scored")
                sc.keepout.append((hb[0], pinch[1] - 30 * s, hb[2], max(pinch[1], Y) + 34 * s))
                nx, ny = p.anchor("nozzle")
                if HOSE47 == "C":
                    drip = D.drops(nx, ny + 16 * s, s * 1.5, 1)
                    en = sc.svg(sc.eid("drip"), "Single drip from the dry nozzle", drip, Y + 2, (nx - 14 * s, ny, nx + 14 * s, ny + 34 * s), "scored")
                else:
                    # the dry nozzle the holder looks into: a part of the holder's own drawing
                    r_ = 15 * s
                    if "bore" in (p.m["variant"].get("props") or ()):
                        # (v0.56, the cast's larger nozzle, castlib.actions.NOZZLE56: its mouth is at the anchor and its barrel runs back to the fist)
                        r_ = HOSE56_NOZZLE * p.k
                    en = sc.svg(sc.eid("nozzle"), "Dry nozzle of the hose", "", Y + 2, (nx - r_, ny - r_, nx + r_, ny + r_), "scored")
                    sc.svgs[en]["part_of"] = ep
                    sc.svgs[en]["mask_svg"] = f'<circle cx="{nx:.2f}" cy="{ny:.2f}" r="{r_:.2f}" fill="#000"/>'
                if h56 != "O":
                    tx, ty = p.anchor("nozzle")
                    if SCN.sw56("DRIP") != "O":
                        # one drop forming at the lower lip of the nozzle's mouth: all the water there is
                        ds = s * 1.25
                        dy_ = HOSE56_LIP * p.k
                        sc.svg(sc.eid("nozdrop"), "Drop forming at the nozzle's mouth", D.drop(tx, ty + dy_, ds, forming=True), Y + 2.1,
                               (tx - 5 * ds, ty + dy_ - 2 * ds, tx + 5 * ds, ty + dy_ + 14 * ds), "background")
                    # v0.60 (the scene's switch SEEP of sw60; vision/flaws_v059.md O4): how the picture says that the tap is on. "O": v0.56's
                    # water seeping at the reel, which readers call a leak there. "B": a wet place on the grass under the nozzle, where the
                    # water fell until the dog stepped on the hose, and nothing at the reel. "C": a tap on the house wall, its short hose
                    # feeding the reel, and no water but the drop at the nozzle. (Not drawn again: the hose run full and thick and no water
                    # at the reel. v0.56's bench had the full run, HOSE56 "B", at 1 reading of 8, and no seep at 3 of 8 for 6 of 8 with it.)
                    seep60 = SCN.sw60("SEEP")
                    if SCN.sw56("SEEP") != "O" and seep60 == "C" and any(e_["id"] == "tap" for e_ in sc.S.elements):
                        sc.eid("tap")   # v0.62 (TAPALL): the garden has drawn this tap already (settings.build_garden); the number is used up as before
                    elif SCN.sw56("SEEP") != "O" and seep60 == "C":
                        sc.svg(sc.eid("tap"), "Tap on the wall, its hose feeding the reel", *self._tap60(rx, ry))
                    elif SCN.sw56("SEEP") != "O" and seep60 != "O":
                        wf = 1 if rx > pinch[0] else -1            # (toward the dog and the reel, the way the nozzle points in use)
                        wet, wb = D.wet_grass60(nx + wf * 34 * s, max(Y + 6 * s, pinch[1] - 24 * s), s, wf)      # (clear of the hose and of the dog)
                        sc.svg(sc.eid("wetgrass"), "Wet grass under the nozzle", wet, -60, wb, "background")
                    elif SCN.sw56("SEEP") != "O":
                        # water seeping where the hose leaves the reel, and a small wet patch under it: the tap is on
                        rb = next((e_["bbox"] for e_ in sc.S.elements if e_["id"] == "hose_reel" and e_.get("bbox")), None)
                        gy = (rb[3] if rb else ry + 22) + 5
                        fr_ = 1 if rx > pinch[0] else -1          # (the side of the reel away from the hose's run)
                        seep, sb = D.tap_seep(rx, ry + 2, gy, 1.0, fr_)
                        sc.svg(sc.eid("seep"), "Water seeping at the reel", seep, gy + 0.5, sb, "background")
                pn, pnames = self.who(self.p)
                an = sc.name(self.a)
                self.act(self.p, "holding a hose, looking into the nozzle", ["holding a hose", "looking at the hose", "looking into the nozzle", "puzzled", "confused"], "hose", [ep, eh])
                it = self.ent(f"The {an} is standing on the hose", [f"{an} standing on the hose", f"{an} on the hose", "stepping on the hose"], an, [ea], animate=True)
                it["type"] = "action"
                it2 = self.ent("No water is coming out", ["no water", "water isn't coming out", "hose isn't working", "nothing coming out", "hose is dry"], "hose", [en])
                it2["type"] = "action"
                it2["cues"] = [en, ep]
                self.inf(f"The {an} is blocking the water by standing on the hose",
                         [f"the {an} is stepping on the hose so the water can't come out", "the hose is pinched", "blocking the water", "that's why there's no water"],
                         "water", 2, cues=[ea, en, ep], effect=[en])
                return True
            sc.assets[ep], sc.assets[ea] = p, a
            paw = a.anchor("paw_FR") if a.anchor("paw_FR")[1] >= a.anchor("paw_FL")[1] else a.anchor("paw_FL")
            if SCN.PLACEMENT_REV >= 11:
                # revision 11: the near back foot, the first the water from the reel meets, pinches the hose
                paw = a.anchor("paw_BR") if a.anchor("paw_BR")[1] >= a.anchor("paw_BL")[1] else a.anchor("paw_BL")
            pinch = (paw[0], paw[1] - 2)
            if SCN.PLACEMENT_REV >= 11:
                fp = a.anchor("paw_FR") if a.anchor("paw_FR")[1] >= a.anchor("paw_FL")[1] else a.anchor("paw_FL")
                hose, hb = _pinched_hose(sc, (rx, ry), pinch, fp[0], (hx, hy), Y, s)
                eh = sc.svg(sc.eid("hose"), "Garden hose, pinched under the paw", hose, ay - 1, hb, "scored")
                # and no one placed later lies or stands on the hose's run along the ground (a sleeping cat lay
                # across the slack hose at the holder's feet)
                sc.keepout.append((hb[0], pinch[1] - 30 * s, hb[2], max(pinch[1], Y) + 30 * s))
            else:
                hose = D.hose_path([(rx, ry), (rx + 40, ay + 40), (pinch[0] - 90 * s, pinch[1] + 6), pinch, pinch], 1.0)
                hose += D.hose_path([pinch, (pinch[0] + 110 * s, pinch[1] - 4), ((pinch[0] + hx) / 2 + 30, Y + 20), (hx + 60 * s, hy + 110 * s), (hx, hy)], 0.8)
                eh = sc.svg(sc.eid("hose"), "Garden hose, pinched under the paw", hose, ay - 1, (rx, min(hy, ry), hx + 60, ay + 45), "scored")
            nx, ny = p.anchor("nozzle")
            drip = D.drops(nx, ny + 16 * s, s * 1.5, 1)
            en = sc.svg(sc.eid("drip"), "Single drip from the dry nozzle", drip, Y + 2, (nx - 14 * s, ny, nx + 14 * s, ny + 34 * s), "scored")
            pn, pnames = self.who(self.p)
            an = sc.name(self.a)
            self.act(self.p, "holding a hose, looking into the nozzle", ["holding a hose", "looking at the hose", "looking into the nozzle", "puzzled", "confused"], "hose", [ep, eh])
            it = self.ent(f"The {an} is standing on the hose", [f"{an} standing on the hose", f"{an} on the hose", "stepping on the hose"], an, [ea], animate=True)
            it["type"] = "action"
            it2 = self.ent("No water is coming out", ["no water", "water isn't coming out", "hose isn't working", "nothing coming out", "hose is dry"], "hose", [en])
            it2["type"] = "action"
            it2["cues"] = [en, ep]      # the drip is tiny; the man peering into the nozzle is a second cue (spec worked example)
            self.inf(f"The {an} is blocking the water by standing on the hose",
                     [f"the {an} is stepping on the hose so the water can't come out", "the hose is pinched", "blocking the water", "that's why there's no water"],
                     "water", 2, cues=[ea, en, ep], effect=[en])
            return True
        return False


def _pinched_hose(sc, reel, pinch, front_x, hand, Y, s):
    """Revision 11: the hose from the reel runs full and round up to the back foot, swelling more and more as it
    nears the foot, is squashed flat under the foot, and runs on thin and slack to the nozzle, draped from the
    hand in a long curve (drawn the same thickness all along, the stopped water read as "the water simply
    hasn't been turned on yet", and the animal as "on or right next to the hose"; a separate swelling read as
    "a hose connector or a puddle", and the hose rising straight to the hand as "a pole")."""
    rx, ry = reel
    px, py = pinch
    hx, hy = hand
    f = 1 if rx > px else -1                       # the side of the foot the water comes from
    # upstream: from the reel along the ground to the start of the swelling
    x0 = px + f * 96 * s
    up = D.hose_path([(rx, ry), (rx - f * 20, py + 6 * s), (x0, py + 1 * s)], 1.0)
    # the swelling: water held back by the foot, the hose growing fatter toward the foot and then nipped in
    # under it, its top rounded up off the ground, with a highlight along it
    prof = [(x0 + f * 8 * s, 4.5, 0.0)]          # (starting back over the hose's own end, so no seam shows)
    n = 48
    # (revision 27: slimmer, with no highlight: "like a separate slug-shaped object", "a dark flattened blob")
    slim = SCN.PLACEMENT_REV >= 27 and BULGE29 == "B"
    hmax = (10.5 if slim else 14.5) * s
    for i in range(n + 1):
        t = i / n
        x = x0 + (px - f * 3 * s - x0) * t          # (the egg's end runs in under the foot, so the foot is on it)
        # swelling quickly into a long round egg that ends against the foot (growing slowly all the way to the foot,
        # the swelling read as "a cone shape, like a nozzle", "a second nozzle or a coupling")
        if t <= 0.80:
            g = math.sin(math.pi / 2 * min(1.0, t / 0.55)) ** 0.8
            hw = 4.5 + (hmax - 4.5) * g
        else:
            g = 1.0
            hw = max(2.6 * s, hmax * math.sqrt(max(0.0, 1.0 - ((t - 0.80) / 0.20) ** 2)))
        prof.append((x, hw, g))
    cyh = py + 1 * s
    ow = D.OW * 0.8

    def outline(extra):
        # (the fill starts a little further back than its edge, so the two starts leave no seam across the hose)
        pr = prof if extra else [(prof[0][0] + f * 3 * s,) + tuple(prof[0][1:])] + prof[1:]
        tp = [(x, cyh - (hw * (1 + 0.25 * g) + extra)) for x, hw, g in pr]
        bt = [(x, cyh + (hw * (1 - 0.25 * g) + extra)) for x, hw, g in pr]
        return "M " + " L ".join(D.P(*q) for q in tp + bt[::-1]) + " Z"
    bulge = f'<path d="{outline(ow)}" fill="{D.OUT}" stroke="{D.OUT}" stroke-width="1" stroke-linejoin="round"/>'
    bulge += f'<path d="{outline(0)}" fill="{C["hose"]}"/>'
    hl = [(x, cyh - hw * (1 + 0.25 * g) * 0.62) for x, hw, g in prof[int(n * 0.30):int(n * 0.72)]]
    if not slim:
        bulge += D.stroke("M " + " L ".join(D.P(*q) for q in hl), "#4fa3bd", 3.0 * s, 0)
    # squashed flat under the foot: a wide thin band
    flat = D.ell(px, py + 1 * s, 16 * s, 2.6 * s, C["hose"], D.OW * 0.7)
    ahead = SCN.PLACEMENT_REV >= 31 and HOSE33 in ("F", "P")
    if SCN.PLACEMENT_REV >= 31 and HOSE33 == "P":
        flat = D.ell(px, py + 1.5 * s, 26 * s, 4.2 * s, C["hose"], D.OW * 0.7)
    # downstream: thin and slack along the ground under the animal and past its front feet, then draped up to
    # the nozzle in a long curve (never behind the animal's body)
    gx = front_x - f * 46 * s
    gr = hx + f * 60 * s                          # where the hose leaves the ground
    if f * (gx - gr) < 0:
        gr = gx
    # (from the ground it rises in a soft curve bowed back toward the holder, so it hangs from the hand; bowed out
    # toward the animal it seemed to loop round it: "the dog stands inside the loop of hose")
    hm = (hx - f * 30 * s, hy + (py - hy) * 0.52)
    if ahead:
        # (v0.33, bench F/P: past the pinch the hose turns toward the viewer and runs in front of the front feet, so the pinching foot is the
        # only one on it: "the dog's back foot looks as if it may be standing on the hose", with every foot on its line)
        # (and back onto the old line past them, so it still hangs from the hand in its long curve: rising straight from the ground it read as "a pole")
        down = D.hose_path([(px - f * 10 * s, py + 1 * s), (px - f * 30 * s, py + 13 * s), (front_x, py + 20 * s), (front_x - f * 24 * s, py + 16 * s),
                            (gx, py + 8 * s), ((gx + gr) / 2, py + 6 * s), (gr, py + 4 * s), (hm[0] - f * 2 * s, py - 2 * s), hm,
                            (hx - f * 16 * s, hy + (py - hy) * 0.15), (hx, hy)], 0.5)
    else:
        down = D.hose_path([(px - f * 10 * s, py + 1 * s), (front_x, py + 7 * s), (gx, py + 5 * s), ((gx + gr) / 2, py + 6 * s), (gr, py + 4 * s),
                            (hm[0] - f * 2 * s, py - 2 * s), hm, (hx - f * 16 * s, hy + (py - hy) * 0.15), (hx, hy)], 0.5)
    if SCN.PLACEMENT_REV >= 40 and KINK42 == "K":
        # revision 40 (templates.KINK42): crimped where the paw stands, the flat band wider with two creases across it, and just past it, on the side
        # away from the water, a sharp fold standing up off the ground
        flat = D.ell(px, py + 1.5 * s, 24 * s, 3.6 * s, C["hose"], D.OW * 0.7)
        for dx in (-10, 10):
            flat += D.stroke(f"M {D.P(px + dx * s - 1.2 * s, py - 1.4 * s)} L {D.P(px + dx * s + 1.2 * s, py + 4.4 * s)}", D.OUT, 1.6 * s, 0)
        kx = px - f * 26 * s
        fold = D.hose_path([(kx + f * 9 * s, py + 2 * s), (kx + f * 2 * s, py - 16 * s), (kx - f * 2 * s, py - 16 * s), (kx - f * 9 * s, py + 3 * s)], 0.6)
        down = fold + down
    svg = up + down + bulge + flat
    xs = [rx, x0, gx, gr, hx]
    bb = (min(xs) - 12, min(ry, hy) - 10, max(xs) + 12, max(py, Y) + 30 * s)
    return svg, bb


# (the new hose's measures, in units of the scene's depth scale: how far below the paw's ground point the hose's line lies, the flat band's
#  half-length and half-height, the swelling's length and half-height, and how far in front of the other paws the thin run passes)
HOSE47_GEOM = {"line": -3.0, "band": (19.0, 3.8), "swell": (96.0, 10.5), "clear": 17.0}
# ("D": the swelling short and round, its top standing higher off the ground, `lift`, and the band under the paw shorter)
HOSE47_GEOM_D = {"line": -3.0, "band": (15.0, 3.4), "swell": (44.0, 12.5), "clear": 17.0, "lift": 0.45}


# HOSE56 (switch HOSE, revision 50; vision/flaws_v055.md, quality check, R4): over three screens 15 readings of 15 gave the stopped hose another
#   reading beside the planned one (the dog only stands beside the hose; the hose is not on; the swelling is a connector), and the nozzle was 14
#   to 20 units across. "N": the hose as v0.55 drew it, with the cast's larger nozzle held out and looked into (castlib.actions.NOZZLE56) and
#   two signs that the tap is on, each with a switch of its own: one drop forming at the nozzle's mouth (DRIP) and water seeping where the hose
#   leaves the reel, with a small wet patch under it (SEEP). "B": N and, in place of the swelling, the hose run full and thick from the reel
#   (HOSE50_FULL), pressed down to a flat strip in a short wedge just before the paw, flat under the paw and thin from there on. "O": v0.55.
#   (Read before drawing: the nozzle's one falling drop was "a drop of water coming out" in v0.46 and was taken out by HOSE47; HOSE50 "B", the
#   full run with no swelling, lost v0.50's bench, one reader of three going on to the stopped water for two of three with the swelling; a fold
#   standing up was "a separate stray bit", KINK42. What is new here is the wedge that shows the hose squeezed, and the cues at the two ends.)
HOSE56_WEDGE = (34.0, 4.0)     # where the wedge begins and ends, in units on the reel's side of the paw's ground point
HOSE56_NOZZLE = 62.0           # the larger nozzle's length in the library's pixels: the radius of the scored nozzle's circle round its mouth
HOSE56_LIP = 12.0              # how far below the mouth's centre its lower lip lies, in the library's pixels


HOSELEG64_GAP = float(__import__("os").environ.get("TPDB_HOSELEG64_GAP", "10"))      # v0.64 (HOSELEG): the clear grass between the hose's rising stretch and the holder's legs, in units at scale 1


def _pinched_hose47(sc, reel, pinch, rear_x, low, hand, Y, s, flat56=False, holder64=None):
    """Revision 44 (templates.HOSE47): the hose comes from the reel along the ground ahead of the dog, swells against the forepaw that is stepped out
    and planted on it, lies flat under that paw in a band wider than the paw, and runs on thin: turned toward the viewer just past the paw, so that
    it passes clear in front of the other three paws with grass between, and then up to the hand in the old long hanging curve. `pinch` is the
    ground point under the planted paw, `rear_x` the paw farthest from it, `low` the lowest of the other paws' anchors."""
    rx, ry = reel
    px, py = pinch
    hx, hy = hand
    G = HOSE47_GEOM_D if HOSE47 == "D" else HOSE47_GEOM
    lift = G.get("lift", 0.25)
    f = 1 if rx > px else -1                       # the side of the paw the water comes from
    cy = py + G["line"] * s                        # the hose's line: the paw's toes stand on it, and its near half shows in front of them
    sw, hmax = G["swell"][0] * s, G["swell"][1] * s
    x0 = px + f * sw
    paw51 = SCN.PLACEMENT_REV >= 48 and PAW51 == "B"
    end51 = px + f * PAW51_GAP * s if paw51 else px - f * 2 * s
    if paw51:
        x0 = end51 + f * sw
    up = D.hose_path([(rx, ry), (rx - f * 20, cy + 5 * s), (x0, cy)], 1.0)
    # the swelling (revision 27's slim egg), ending in under the paw
    prof = [(x0 + f * 8 * s, 4.5, 0.0)]
    n = 48
    for i in range(n + 1):
        t = i / n
        x = x0 + (end51 - x0) * t
        if t <= 0.80:
            g = math.sin(math.pi / 2 * min(1.0, t / 0.55)) ** 0.8
            hw = 4.5 + (hmax - 4.5) * g
        else:
            g = 1.0
            hw = max(2.6 * s, hmax * math.sqrt(max(0.0, 1.0 - ((t - 0.80) / 0.20) ** 2)))
        prof.append((x, hw, g))
    ow = D.OW * 0.8

    def outline(extra):
        pr = prof if extra else [(prof[0][0] + f * 3 * s,) + tuple(prof[0][1:])] + prof[1:]
        tp = [(x, cy - (hw * (1 + lift * g) + extra)) for x, hw, g in pr]
        bt = [(x, cy + (hw * (1 - lift * g) + extra)) for x, hw, g in pr]
        return "M " + " L ".join(D.P(*q) for q in tp + bt[::-1]) + " Z"
    bulge = f'<path d="{outline(ow)}" fill="{D.OUT}" stroke="{D.OUT}" stroke-width="1" stroke-linejoin="round"/>'
    bulge += f'<path d="{outline(0)}" fill="{C["hose"]}"/>'
    if SCN.sw61("TAP") != "O":
        # v0.61 (TAP; vision/flaws_v060.md R3): one smooth swelling. It rises slowly out of the hose, is thickest two thirds of the way along and
        # narrows again to the paw. The hose is drawn between the swelling's dark outline and its fill, so no edge shows where they meet.
        # "O": v0.60's egg with a blunt end, which readers take for a fitting
        sw61 = 104.0 * s
        x0 = end51 + f * sw61
        up = D.hose_path([(rx, ry), (rx - f * 20, cy + 5 * s), (x0, cy)], 1.0)
        prof = []
        for i in range(61):
            t = i / 60
            if t <= 0.66:
                g = 0.5 - 0.5 * math.cos(math.pi * t / 0.66)
                hw = 4.5 + (hmax - 4.5) * g
            else:
                g = 0.5 + 0.5 * math.cos(math.pi * (t - 0.66) / 0.34)
                hw = 3.0 * s + (hmax - 3.0 * s) * g
            prof.append((x0 + (end51 - x0) * t, hw, g))
        dark = f'<path d="{outline(ow)}" fill="{D.OUT}"/>'
        fill =f'<path d="{outline(0)}" fill="{C["hose"]}"/>'
        up, bulge = dark + up, fill
    if SCN.PLACEMENT_REV >= 47 and HOSE50 == "B":
        # revision 47 (templates.HOSE50): full and thick all the way from the reel, ending under the paw; no swelling
        up = D.hose_path([(rx, ry), (rx - f * 20, cy + 5 * s), (px + f * 9 * s, cy)], HOSE50_FULL)
        bulge = ""
    # squashed flat under the paw: a thin band longer than the paw, showing on both sides of it and in front of its toes
    bw, bh = G["band"]
    if flat56:
        # v0.56 (templates.HOSE56 "B"): the full run from the reel, then a wedge in which the hose is pressed down to the flat strip under the paw
        w0, w1 = px + f * HOSE56_WEDGE[0] * s, px + f * HOSE56_WEDGE[1] * s
        up = D.hose_path([(rx, ry), (rx - f * 20, cy + 5 * s), (w0 - f * 3 * s, cy)], HOSE50_FULL)
        h0, h1 = 4.5 * HOSE50_FULL, 2.4 * s
        prof = [(w0 + f * 8 * s, h0)]
        for i in range(25):
            t = i / 24
            prof.append((w0 + (w1 - w0) * t, h1 + (h0 - h1) * (0.5 + 0.5 * math.cos(math.pi * t))))

        def edge(extra):
            pr = prof if extra else [(prof[0][0] + f * 3 * s, prof[0][1])] + prof[1:]
            return "M " + " L ".join(D.P(*q) for q in [(x, cy - hw - extra) for x, hw in pr] + [(x, cy + hw + extra) for x, hw in pr][::-1]) + " Z"
        bulge = f'<path d="{edge(ow)}" fill="{D.OUT}" stroke="{D.OUT}" stroke-width="1" stroke-linejoin="round"/>'
        bulge += f'<path d="{edge(0)}" fill="{C["hose"]}"/>'
        bw, bh = 20.0, 3.0
    if paw51:
        bw = PAW51_BAND
    flat = D.ell(px - f * 2 * s, cy + 0.6 * s, bw * s, bh * s, C["hose"], D.OW * 0.7)
    # downstream: thin, bending toward the viewer under the paw and running in front of the other paws, past the last of them, then up to the hand
    yr = max(cy, low + 2 * s) + G["clear"] * s
    xa = px - f * 46 * s
    gx = rear_x - f * 30 * s
    if f * (xa - gx) < 10 * s:
        gx = xa - f * 10 * s
    gr = hx + f * 60 * s                           # where the hose leaves the ground
    if f * (gx - gr) < 16 * s:
        gr = gx - f * 16 * s
    hm = (hx - f * 30 * s, hy + (py - hy) * 0.52)
    down = D.hose_path([(px - f * 8 * s, cy + 1 * s),
                        (px - f * 17 * s, cy + 2 * s), (px - f * 24 * s, (cy + yr) / 2 + 1 * s),
                        (px - f * 31 * s, yr), (xa, yr),
                        ((xa + gx) / 2, yr + 2 * s), (gx, yr),
                        ((gx + gr) / 2, yr + 1 * s), (gr, yr - 3 * s),
                        (hm[0] - f * 2 * s, yr - 10 * s), hm,
                        (hx - f * 16 * s, hy + (py - hy) * 0.15), (hx, hy)], 0.5)
    if holder64 is not None:
        # v0.64 (the scene's switch HOSELEG; vision/flaws_v063.md R4: "the upright part of the hose runs along the woman's dress/leg; hard to
        # tell whether it is in front of or behind her", and "passes very close to the man's leg"). The old stretch from the ground to the hand
        # bows 30 units back toward the holder, which is where the legs are: it lay over a shoe and along the shin or the dress. "B": one
        # curve from the ground to the hand, which leaves the ground where it did, on the dog's side, rises under the fist and comes into it
        # along the slant of the hose that the two hands hold. It is moved toward the dog until every point of it is HOSELEG64_GAP units
        # clear of the holder's own drawing below the fist (her mask, row by row). It is drawn over the figure as before and now meets it
        # only at the fist. (Not a straight line: rising straight it was "a pole"; not bowed out toward the dog: "the dog stands inside
        # the loop".)
        from . import compose as K
        import numpy as np
        m64, ms64 = K.asset_mask(holder64, False), K.MASK_SCALE
        hw64 = (9 * 0.5 + 2 * D.OW * 0.8) / 2             # half the thin hose's width, with its outline

        def gap64(q):
            """The clear grass between the hose at q and the holder's body at that height (None where there is no body beside it)."""
            r_ = int(q[1] * ms64)
            if q[1] < hy + 12 * s or not 0 <= r_ < m64.shape[0]:
                return None
            cols = np.nonzero(m64[r_])[0]
            if not len(cols):
                return None
            return ((cols.min() / ms64 - q[0]) if f < 0 else (q[0] - (cols.max() + 1) / ms64)) - hw64
        p0_, p3_ = (gr, yr - 3 * s), (hx, hy)
        cx64, lean64 = hx, 1.0
        for _ in range(8):
            c1_ = (cx64, yr - 8 * s)                               # (off the ground under the fist)
            c2_ = (hx - f * 11 * s * lean64, hy + 24 * s)          # (up to the fist along the slant of the hose in the two hands)
            pts_ = [tuple((1 - t_) ** 3 * a_ + 3 * t_ * (1 - t_) ** 2 * b_ + 3 * t_ * t_ * (1 - t_) * e_ + t_ ** 3 * d_ for a_, b_, e_, d_ in zip(p0_, c1_, c2_, p3_))
                    for t_ in (k_ / 40 for k_ in range(41))]
            gaps_ = [g_ for g_ in (gap64(q_) for q_ in pts_) if g_ is not None]
            short_ = HOSELEG64_GAP * s - min(gaps_) if gaps_ else 0.0
            if short_ <= 0:
                break
            cx64 += f * 2.2 * short_
            lean64 *= 0.6
        pre_ = [(px - f * 8 * s, cy + 1 * s),
                (px - f * 17 * s, cy + 2 * s), (px - f * 24 * s, (cy + yr) / 2 + 1 * s),
                (px - f * 31 * s, yr), (xa, yr),
                ((xa + gx) / 2, yr + 2 * s), (gx, yr),
                ((gx + gr) / 2, yr + 1 * s), p0_]
        d64 = "M " + D.P(*pre_[0]) + "".join(f" Q {D.P(*pre_[i_])} {D.P(*pre_[i_ + 1])}" for i_ in range(1, 8, 2)) + f" C {D.P(*c1_)} {D.P(*c2_)} {D.P(*p3_)}"
        down = D.stroke(d64, C["hose"], 9 * 0.5, D.OW * 0.8)       # (as draw.hose_path draws the thin run, with one cubic at its end)
    svg = up + down + bulge + flat
    xs = [rx, x0, gx, gr, hx]
    bb = (min(xs) - 12, min(ry, hy) - 10, max(xs) + 12, max(yr, Y) + 12 * s)
    return svg, bb


# RAIN49 (revision 46; vision/flaws_v048.md R1, vision/isolation_v049.md round 1): "B" the watcher of the storm clouds holds a hand out, palm
#   up, and looks up, and points at nothing. Tried on the bench and not chosen: of four readers of it one had the rain as the first reading,
#   two as one of two, and one not at all (the open hand was a finger pointed at what stood in front of it), where both readers of the
#   pointer went on to the rain. "O", the release's: revision 45's pointer
RAIN49 = __import__("os").environ.get("TPDB_RAIN49", "O")
# ROPE49 "B" (revision 46; flaws_v048.md O5): the goat's rope and peg heavier. "O": revision 45's
ROPE49 = __import__("os").environ.get("TPDB_ROPE49", "B")
# HOSE50 "B" (revision 47; flaws_v049.md R2): no swelling before the paw. The hose runs full and thick from the reel to the paw, lies flat
#   under it and runs on thin: v0.47's short round swelling was the dog "on the hose, or on its connector" in three v0.49 pictures of five
#   (a long low one had been "a puddle", v0.33). "O": revision 46's.
#   v0.50: O, on the bench (vision/isolation_v050.md, round 1). Without the swelling no reader named a connector, and only one of three went on
#   to the stopped water, for two of three with it: the swelling is what says that something happens at the paw. R2 is closed with that
HOSE50 = __import__("os").environ.get("TPDB_HOSE50", "O")
HOSE50_FULL = 1.4        # the full run's thickness against the hose's own (the slack run is 0.5)
# LOST50 "B" (revision 47; flaws_v049.md R1): in the garden the lost balloon's string ends by the reaching hand, as in the other settings.
#   WOOD45 lifted its end onto the hedge above the fence, up to 200 units above the hand, on the builder's look and no reader's word, and
#   all six v0.49 pictures of the template were garden ones: "may belong to the girl (she let go) or to someone else". "O": revision 46's.
#   "M": no lift either, and the end a head's height above the hand (the two draws of BAL45 with 30 units more). v0.50: M, on the bench
#   (vision/isolation_v050.md, rounds 1 and 2). At B's distance two readers of three had the child perhaps "still holding it", the gap "a
#   drawing error"; at M's all three had the balloon escaped from this child, as with O, and its string ends by the child
LOST50 = __import__("os").environ.get("TPDB_LOST50", "M")
# LOST51 "B" (revision 48; flaws_v050.md O1): the string's free end lay on a rail of the garden's fence in two v0.50 pictures and over the pond
#   in one: "although a viewer might wonder whether it is tied to something on the fence", "could read as anchored in the pond". The end
#   stays where LOST50 put it, a head above the hand, and the child stands where that is on plain boards between the fence's rails, or
#   clear of the fence; and never over the pond. "O": revision 47's
#   v0.51: B (bench round 1: in the garden the end is "not attached to anything" in one cut-out and has "nothing holding it" in the other; in
#   the park it lay on the hedge's line, and the rule took the backdrop's lines in as well)
LOST51 = __import__("os").environ.get("TPDB_LOST51", "B")
# PAW51 "B" (revision 48; flaws_v050.md R4, blocked_hose 0.95): "It is not completely clear whether the dog's paw is actually on the hose or
#   just behind the bulge". The swelling ends PAW51_GAP units before the paw, and the paw stands on a longer flat stretch of the hose that
#   shows on both sides of it. "O": revision 47's, the swelling's end under the paw
#   v0.51: O (bench round 1: with B the hose "ends in a wide flattened bulge" and "It looks like two hose pieces"; the stopped water was read
#   by one reader of three, for three of three with O, two of them as a maybe). R4 is closed with that
PAW51 = __import__("os").environ.get("TPDB_PAW51", "O")
PAW51_GAP, PAW51_BAND = 13.0, 21.0
# STAKE50 "B" (revision 47; flaws_v049.md O4): the goat's stake half as tall again, the rope tied round its upper part ("The goat's
#   tether stake looks very short; the goat could be tethered or just standing by a stake."). "O": revision 46's
STAKE50 = __import__("os").environ.get("TPDB_STAKE50", "B")


class RainComing(T):
    id = "rain_coming"
    kind = "inference"
    sky = "dark"
    units, content = 1, 2
    uses = ("clouds_dark",)
    # v0.11: never with the wind (wind lines beside the pointer read as the storm already blowing), nor with a
    # flying kite (a pointer at the clouds read as "maybe at the kite"); v0.12 (revision 10): nor with anything
    # up in a tree's canopy (a fish, a ball, a kite) or in the sky (flying birds, a balloon floating away), which
    # a raised finger could be pointing at (a pointer at the clouds with a red bird overhead)
    exclusive = ("wind", "sky_kite") + (("tree_canopy", "sky_birds", "sky_balloon") if SCN.PLACEMENT_REV >= 10 else ())

    def bind(self):
        sc = self.sc
        self.p = sc.person(None)
        # revision 9: always worried (surprise did not say what was coming)
        self.feel = SCN.PLACEMENT_REV >= 46 and RAIN49 == "B"
        self.vp = sc.need(self.p, "feel_rain" if self.feel else "point_up",
                          "worried" if SCN.PLACEMENT_REV >= 9 else sc.rng.choice(["worried", "surprised"]), 45)

    def place(self):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 34 and any(e["id"] == "laundry" for e in sc.S.elements):
            # revision 34: no washing on the line under the storm. Kept out of her pointing cone, it was still offered, twice on one seed,
            # as what she points at ("could be pointing at the dark clouds (rain coming) or at the laundry on the line"); the line stays
            # empty, and a picture where someone hangs the washing up has no storm pointer
            if any("laundry" in getattr(t, "uses", ()) for t in sc.templates if t is not self):
                return False
            sc.S.elements = [e for e in sc.S.elements if e["id"] != "laundry"]
            sc.S.entities.pop("laundry", None)
        box = sc.S.anchors["dark_clouds_box"]
        cx = (box[0] + box[2]) / 2
        ep = sc.eid("skywatcher")
        cands = self.stand_spots(n=120)
        cands.sort(key=lambda q: -q[1])
        accept = lambda p: sc.gaze_ok(p, box) or p.facing() == (1 if cx > p.X else -1)
        if SCN.PLACEMENT_REV >= 6:
            # revision 6: placed after the other events, and only where the pointing line to the clouds
            # passes clear of everything else (a pointer read as pointing at a ball in a tree or at a cat
            # on the fence)
            accept = lambda p: (sc.gaze_ok(p, box) or p.facing() == (1 if cx > p.X else -1)) and self.line_clear(p, box)
        if SCN.PLACEMENT_REV >= 9:
            # revision 9: and not under or beside a tree (a child pointing up beside the tree with a fish in it
            # read as pointing at the fish)
            acc6 = accept
            accept = lambda p: acc6(p) and sc.setting_clear((p.bbox()[0] - 70, 0, p.bbox()[2] + 70, p.bbox()[3]), only=("tree", "tree_small"))
        if SCN.PLACEMENT_REV >= 31:
            # revision 31: and nothing scored up high close by the fingertip, whichever way the arm points (a woman pointing at the storm from
            # right under a cat on the fence was read as "pointing upward at the cat": the line to the clouds was clear, and the cat sat at her
            # fingertip)
            acc9 = accept
            accept = lambda p: acc9(p) and self.tip_clear(p)
        if self.feel:
            # revision 46 (RAIN49): no finger and no pointing line. The watcher faces the clouds' side, stands clear of the trees, and has
            # nothing scored in front of the open hand
            accept = lambda p: (sc.gaze_ok(p, box) or p.facing() == (1 if cx > p.X else -1)) and self.hand_clear(p)                 and sc.setting_clear((p.bbox()[0] - 70, 0, p.bbox()[2] + 70, p.bbox()[3]), only=("tree", "tree_small"))
        p = sc.try_put(ep, self.vp, cands, want_face=self.face_to(cx), accept=accept)
        if not p:
            return False
        if SCN.sw66("LAMPSKY") != "O" and sc.setting_id == "park" and not self.feel:
            # v0.66 (LAMPSKY; settings.park_lamp66): the park's lamp post out of the pointing line, now that the line is known
            self.lamp_sky66(p, box)
        sc.checks[f"{ep}_looks_at_clouds"] = sc.gaze_ok(p, box)
        self.ent("Dark clouds are coming", ["dark clouds", "storm clouds", "clouds", "cloudy", "storm", "gray sky"], "clouds", ["clouds_dark"])
        if self.feel:
            self.act(self.p, "holding a hand out, palm up, and looking up at the sky",
                     ["holding a hand out", "hand out", "palm up", "feeling for rain", "checking for rain", "looking up", "looking at the sky", "worried"],
                     "sky", [ep])
        else:
            self.act(self.p, "pointing up at the sky", ["pointing at the sky", "pointing at the clouds", "pointing up", "looking up", "worried"], "pointing", [ep])
        self.inf("It is about to rain", ["it's going to rain", "a storm is coming", "rain is coming", "it might rain", "going to get wet"],
                 "rain", 1, cues=["clouds_dark", ep], effect=["clouds_dark"])
        return True


def _rain_tip_clear(self, p):
    """Revision 31: no scored thing (but the clouds and the pointer) whose top is above the fingertip lies within NEAR31 units of it."""
    sc = self.sc
    side = next((s_ for s_ in ("L", "R") if p.has_anchor(f"fingertip_{s_}")), None)
    if not side:
        return True
    tx, ty = p.anchor(f"fingertip_{side}")
    near = NEAR31 * sz(p.Y)
    for k, b, _ in sc.scored_boxes(ignore=(getattr(p, "id", None),)):
        if "cloud" in k or b[1] >= ty:
            continue
        dx = max(b[0] - tx, 0.0, tx - b[2])
        dy = max(b[1] - ty, 0.0, ty - b[3])
        if math.hypot(dx, dy) < near:
            return False
    return True


RainComing.tip_clear = _rain_tip_clear


def _rain_hand_clear(self, p):
    """Revision 46 (RAIN49): nothing scored (but the clouds) in front of the watcher's open hand: 200 units on from it, from 150 above it to
    70 below. A hand held out toward somebody is held out to them."""
    sc = self.sc
    f = p.facing()
    grips = [p.anchor(k) for k in ("hand_L_grip", "hand_R_grip") if p.has_anchor(k)]
    if not grips:
        return True
    hx, hy = max(grips, key=lambda q: q[0] * f)
    s = sz(p.Y)
    zone = (min(hx, hx + f * 200 * s), hy - 150 * s, max(hx, hx + f * 200 * s), hy + 70 * s)
    return not any(sc.overlap(zone, b) > 0 for k, b, _ in sc.scored_boxes(ignore=(getattr(p, "id", None),)) if "cloud" not in k)


RainComing.hand_clear = _rain_hand_clear


RAIN_STRUCT9 = ("lamp", "stall", "tree", "tree_small", "clothesline", "laundry", "swing", "swing_seat", "slide", "seesaw", "feeder",
                "hose_reel", "house", "bench")
POINTLAMP65 = float(__import__("os").environ.get("TPDB_POINTLAMP65_DEG", "18"))      # v0.65 (POINTLAMP, in _rain_line_clear): the least angle, in degrees, between the pointing line and a lamp post's head


def _rain_line_clear(self, p, box, corridor=18, half_angle=28.0):
    sc = self.sc
    if SCN.PLACEMENT_REV >= 9:
        # revision 9: a wider cone and corridor (a pointer aimed above a floating box was read as pointing at it)
        corridor, half_angle = 24, 36.0
    # the pointing arm's anchors (a mirrored sprite swaps the L/R names)
    side = next((s for s in ("L", "R") if p.has_anchor(f"fingertip_{s}")), None)
    if side and p.has_anchor(f"hand_{side}_grip") and p.has_anchor("chest"):
        # the line the drawn arm points along (hand to fingertip and chest to fingertip, averaged), from the
        # fingertip up to the cloud bank: it must reach the clouds, and nothing scored may lie within
        # half_angle of it short of the top of the cloud bank or within corridor px of it (a pointer at the clouds read as
        # pointing at a bird on the lamp post when the arm was aimed between the two)
        tip, hand, chest = p.anchor(f"fingertip_{side}"), p.anchor(f"hand_{side}_grip"), p.anchor("chest")

        def unit(a, b):
            dx, dy = b[0] - a[0], b[1] - a[1]
            n = math.hypot(dx, dy) or 1.0
            return dx / n, dy / n
        u1, u2 = unit(hand, tip), unit(chest, tip)
        ux, uy = u1[0] + u2[0], u1[1] + u2[1]
        n = math.hypot(ux, uy) or 1.0
        ux, uy = ux / n, uy / n
        if uy > -0.3 or box[3] >= tip[1]:
            return False
        dcl = (box[3] - tip[1]) / uy
        xh = tip[0] + ux * dcl
        if not (box[0] - 30 <= xh <= box[2] + 30):
            return False
        ray = [(tip[0] + ux * s, tip[1] + uy * s) for s in range(10, int(dcl) + 1, 10)]
        dfar = (box[1] - tip[1]) / uy   # up to the top of the cloud bank: a bird level with the clouds counts
        boxes = list(sc.scored_boxes(ignore=(getattr(p, "id", None),)))
        if SCN.PLACEMENT_REV >= 32:
            # revision 32: and the washing on the line, part of the setting, which the scored check passed ("She could be pointing at
            # the storm clouds, or at the washing on the line (or both); her finger points up and to the right, roughly between the two")
            boxes += [(e["id"], e["bbox"], 0) for e in sc.S.elements if e["id"] == "laundry" and e.get("bbox")]
        if SCN.sw56("RAINLINE") != "O":
            # revision 50 (RAINLINE): and the garden's bird table or bird house, which is of the setting too (of fifteen readings of
            # v0.55's five pointers eight offered a bird house, a building or a bird beside the clouds). The arm itself is drawn steeper
            # in v0.56's cast (castlib.actions.POINT56)
            boxes += [(e["id"], e["bbox"], 0) for e in sc.S.elements if e["id"] == "feeder" and e.get("bbox")]
        for k, b, _ in boxes:
            if "cloud" in k:
                continue
            g = (b[0] - corridor, b[1] - corridor, b[2] + corridor, b[3] + corridor)
            if any(g[0] <= x <= g[2] and g[1] <= y <= g[3] for x, y in ray):
                return False
            for qx in (b[0], (b[0] + b[2]) / 2, b[2]):
                for qy in (b[1], (b[1] + b[3]) / 2, b[3]):
                    dx, dy = qx - tip[0], qy - tip[1]
                    d = math.hypot(dx, dy) or 1.0
                    if d < dfar and math.degrees(math.acos(max(-1.0, min(1.0, (dx * ux + dy * uy) / d)))) < half_angle:
                        return False
        if SCN.sw65("POINTLAMP") != "O":
            # v0.65 (POINTLAMP; vision/flaws_v064.md, picture 60: "he could be pointing at the clouds (weather) or at the lamp", whose head lay
            # 471 units along the pointing line and 19 off it, under the clouds' foot). A lamp post is of the setting, so the scored check
            # passes it, and revision 9's check of structures ends 220 units from the fingertip. "B": the head of a lamp post, short of the
            # top of the cloud bank, is at least POINTLAMP65 degrees off the line. "O": no such rule
            for e65 in sc.S.elements:
                if e65["id"] == "lamp" and e65.get("bbox"):
                    b65 = e65["bbox"]
                    for qx, qy in (((b65[0] + b65[2]) / 2, b65[1] + 8), ((b65[0] + b65[2]) / 2, b65[1] + 40), (b65[0], b65[1] + 24), (b65[2], b65[1] + 24)):
                        dx, dy = qx - tip[0], qy - tip[1]
                        d = math.hypot(dx, dy) or 1.0
                        if d < dfar and math.degrees(math.acos(max(-1.0, min(1.0, (dx * ux + dy * uy) / d)))) < POINTLAMP65:
                            return False
        if SCN.PLACEMENT_REV >= 9:
            # revision 9: the fingertip and the first stretch of the line clear of standing structures (a hand
            # ending at the corner of the produce stall read as pointing at it), and the whole line clear of
            # kite strings
            near = [tip] + [q for q in ray if math.hypot(q[0] - tip[0], q[1] - tip[1]) <= 220]
            for x, y in near:
                if not sc.setting_clear((x - 16, y - 16, x + 16, y + 16), only=RAIN_STRUCT9):
                    return False
            for (ax, ay), (bx, by) in getattr(sc, "strings", []):
                n = max(2, int(math.hypot(bx - ax, by - ay) / 10))
                spts = [(ax + (bx - ax) * k / n, ay + (by - ay) * k / n) for k in range(n + 1)]
                if any(math.hypot(x - qx, y - qy) < 26 for x, y in ray for qx, qy in spts):
                    return False
        return True
    hand = p.anchor("hand_L_grip") if p.has_anchor("hand_L_grip") else p.anchor("head_top")
    tx, ty = (box[0] + box[2]) / 2, box[3]
    # aim at the nearest point of the cloud bank's bottom edge
    tx = min(max(hand[0], box[0]), box[2]) if box[0] <= hand[0] <= box[2] else (box[0] + 40 if hand[0] < box[0] else box[2] - 40)
    n = max(2, int(math.hypot(tx - hand[0], ty - hand[1]) / 10))
    pts = [(hand[0] + (tx - hand[0]) * k / n, hand[1] + (ty - hand[1]) * k / n) for k in range(1, n + 1)]
    for k, b, _ in sc.scored_boxes(ignore=(getattr(p, "id", None),)):
        g = (b[0] - corridor, b[1] - corridor, b[2] + corridor, b[3] + corridor)
        if any(g[0] <= x <= g[2] and g[1] <= y <= g[3] for x, y in pts):
            return False
    return True


RainComing.line_clear = _rain_line_clear


def _rain_lamp66(self, p, box):
    """v0.66 (LAMPSKY; settings.park_lamp66, where the rule is written out): the pointer p is placed and his line is known. A park's lamp
    post whose head is within LAMP66_DEG degrees of the line, short of the top of the cloud bank, goes to the first of LAMP66_SPOTS that
    is clear of the line and of everything placed, or out of the picture. A lamp post with something scored at its head stays."""
    from . import settings as ST66
    sc = self.sc
    lamp = next((e for e in sc.S.elements if e["id"] == "lamp" and e.get("bbox")), None)
    side = next((s for s in ("L", "R") if p.has_anchor(f"fingertip_{s}")), None)
    if lamp is None or not side or not (p.has_anchor(f"hand_{side}_grip") and p.has_anchor("chest")):
        return
    tip, hand, chest = p.anchor(f"fingertip_{side}"), p.anchor(f"hand_{side}_grip"), p.anchor("chest")

    def unit(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1.0
        return dx / n, dy / n
    u1, u2 = unit(hand, tip), unit(chest, tip)
    ux, uy = u1[0] + u2[0], u1[1] + u2[1]
    n = math.hypot(ux, uy) or 1.0
    ux, uy = ux / n, uy / n
    if uy >= 0:
        return
    dfar = (box[1] - tip[1]) / uy

    def off(b):
        """The least angle between the line and the head of a lamp post whose box is b."""
        out = 180.0
        for qx, qy in (((b[0] + b[2]) / 2, b[1] + 8), ((b[0] + b[2]) / 2, b[1] + 40), (b[0], b[1] + 24), (b[2], b[1] + 24)):
            dx, dy = qx - tip[0], qy - tip[1]
            d = math.hypot(dx, dy) or 1.0
            if d < dfar:
                out = min(out, math.degrees(math.acos(max(-1.0, min(1.0, (dx * ux + dy * uy) / d)))))
        return out
    b0 = lamp["bbox"]
    if off(b0) >= ST66.LAMP66_DEG:
        return
    head = (b0[0] - 24, b0[1] - 70, b0[2] + 24, b0[1] + 70)
    if any(sc.overlap(head, b) > 0 for k, b, _ in sc.scored_boxes(ignore=(getattr(p, "id", None),)) if "cloud" not in k):
        return
    taken = [a.bbox() for a in sc.assets.values()] + [e["bbox"] for e in sc.svgs.values() if e.get("bbox")]
    # the post's old place stays closed, as revision 24 closed it (scene.rev14_ok: nobody across a lamp post's middle, whatever the depth),
    # so that the pond's rule (scene.heads_off62) and those placed after the pointer find the ground they found before. (Without it the
    # pointer of picture 82, whom the pond's rule could not move while the post stood there, went 276 units to the post's old place.)
    # (As a pointing line of nobody's down the post's middle: it holds for people and animals, 34 units each side where revision 24 has
    # 26 to 31, and not for the fillers, which stood beside the post before: a lane there took the bush beside it out of picture 82.)
    sc.point_lines.append((((b0[0] + b0[2]) / 2, 0.0), ((b0[0] + b0[2]) / 2, float(D.H)), None))
    for x, y in ST66.LAMP66_SPOTS:
        s = sz(y)
        nb = (x - 30 * s, y - 536 * s, x + 30 * s, y)
        g = (nb[0] - 30, nb[1] - 30, nb[2] + 30, nb[3] + 24)
        if off(nb) < ST66.LAMP66_DEG or any(sc.overlap(g, b) > 0 for b in taken):
            continue
        ST66.park_lamp66(sc.S, (x, y))
        return
    ST66.park_lamp66(sc.S, None)


RainComing.lamp_sky66 = _rain_lamp66


class CatStalksBird(T):
    id = "cat_stalks_bird"
    kind = "inference"
    units, content = 1, 2
    exclusive = ("second_cat",) if SCN.PLACEMENT_REV >= 14 else ()

    def bind(self):
        sc = self.sc
        self.c = sc.animal(["cat"])
        self.b = sc.animal(["songbird"])
        self.on_fence = sc.setting_id == "garden" and sc.rng.random() < 0.6
        if SCN.PLACEMENT_REV >= 36 and self.on_fence and "rain_coming" in getattr(sc, "picked_ids", ()):
            # revision 36: on the ground under a storm pointer, as the cat walking the fence is kept out of her picture (see the planner)
            self.on_fence = False
        # revision 6: a low, flat stalking crouch, belly to the ground and tail straight back (the old
        # crouch read as running)
        # revision 11: frozen mid-step with a front paw lifted, the hind legs bunched (crawling on four
        # outstretched legs it read as "creeping or running toward" the bird, "or just running past")
        self.vc = sc.need(self.c, "stalk_paw" if SCN.PLACEMENT_REV >= 11 else ("stalk" if SCN.PLACEMENT_REV >= 6 else "crouch"), "alert",
                          90 if self.on_fence else animal_yaw(sc, self.id))
        if SCN.PLACEMENT_REV >= 17 and self.on_fence:
            # revision 17: on the fence the bird sits perched (pecking at the fence top it was "in an awkward pose with
            # its wing up")
            self.vb = sc.need(self.b, "perch", "neutral", 90)
        else:
            self.vb = sc.need(self.b, "peck" if not self.on_fence else sc.rng.choice(["peck", "perch"]), "neutral", 90)

    def place(self):
        sc = self.sc
        ec, eb = sc.eid("stalkcat"), sc.eid("stalkbird")
        if self.on_fence:
            A = sc.S.anchors["fence_top"]
            xs = list(range(A["x0"] + 60, A["x1"] - 200, 30))
            sc.rng.shuffle(xs)
            for x in xs[:20]:
                want = sc.rng.choice([1, -1])
                c = sc.placed(self.vc, x, A["y"], sc.mirror_for(self.vc, want), depth_y=A["depth"], eid=ec)
                # (revision 17: closer on the fence; well over a cat's length off, the cat read as "walking along the top
                # of the fence ... toward the blue bird")
                bx = x + want * sc.rng.uniform(*(self.k3((120, 150), (135, 170), (150, 190)) if SCN.PLACEMENT_REV >= 17
                                                 else self.k3((110, 160), (150, 260), (260, 360))))
                if not (A["x0"] < bx < A["x1"]):
                    continue
                b = sc.placed(self.vb, bx, A["y"], sc.mirror_for(self.vb, self.bird_faces(want)), depth_y=A["depth"], eid=eb)
                if SCN.PLACEMENT_REV >= 42 and CAT44 == "B" and not sc.clear_of_setting(c.bbox(), ("tree", "tree_small"), c.bbox()[2] - c.bbox()[0]):
                    continue        # revision 42 (templates.CAT44): its own length clear of a tree
                if SCN.PLACEMENT_REV >= 12:
                    # revision 12: the cat and its bird on the fence clear of the clothesline, the bird table and the swing,
                    # as the cat walking the fence is (between the line's posts the stalking cat seemed to be on the line)
                    span = (min(c.bbox()[0], b.bbox()[0]), min(c.bbox()[1], b.bbox()[1]), max(c.bbox()[2], b.bbox()[2]), max(c.bbox()[3], b.bbox()[3]))
                    if not sc.clear_of_setting(span, ("clothesline", "laundry", "feeder", "swing"), 30):
                        continue
                if SCN.PLACEMENT_REV >= 12:
                    span = self.span_ok(c, b)
                    if span is None:
                        continue
                if sc.fits(c.bbox(), limit=0.05) and sc.fits(b.bbox(), limit=0.05) and sc.gaze_ok(c, b.bbox()):
                    sc.assets[ec], sc.assets[eb] = c, b
                    _flat_fence62(sc)
                    if SCN.PLACEMENT_REV >= 12:
                        sc.stalk_spans = getattr(sc, "stalk_spans", []) + [span]
                    return self.items(ec, eb, "on the fence")
            return False
        near = 0.75 if SCN.PLACEMENT_REV >= 6 else 1.0      # revision 6: nearer the bird
        for X, Y in self.stand_spots(n=150):
            want = sc.rng.choice([1, -1])
            c = sc.placed(self.vc, X, Y, sc.mirror_for(self.vc, want), eid=ec)
            if not sc.fits(c.bbox()):
                continue
            if SCN.PLACEMENT_REV >= 6 and not self.dog_free(c):
                continue
            if SCN.PLACEMENT_REV >= 42 and CAT44 == "B" and not sc.clear_of_setting(c.bbox(), ("tree", "tree_small"), c.bbox()[2] - c.bbox()[0]):
                continue        # revision 42 (templates.CAT44): its own length clear of a tree
            if SCN.PLACEMENT_REV >= 44 and GAP47 == "B":
                # revision 44 (templates.GAP47): the bird stood by the gap between the cat's front and its own near edge
                by = Y + sc.rng.uniform(-12, 12)
                gap47 = sc.rng.uniform(*self.k3((46, 60), (50, 80), (80, 140))) * sz(Y)
                b0 = sc.placed(self.vb, X, by, sc.mirror_for(self.vb, self.bird_faces(want)), eid=eb)
                bx = (c.bbox()[2] + gap47 + (X - b0.bbox()[0])) if want > 0 else (c.bbox()[0] - gap47 - (b0.bbox()[2] - X))
            else:
                bx, by = X + want * sc.rng.uniform(*self.k3((110, 160), (150, 240), (240, 330))) * sz(Y) * near, Y + sc.rng.uniform(-12, 12)
            if not sc.S.walkable(bx, by):
                continue
            b = sc.placed(self.vb, bx, by, sc.mirror_for(self.vb, self.bird_faces(want)), eid=eb)
            if not sc.fits(b.bbox(), limit=0.05):
                continue
            if SCN.PLACEMENT_REV >= 41 and CAT43 == "B":
                # revision 41: a gap between the cat's front and the bird (in profile its whole length reached toward it, and its face "right up
                # against" the bird read "it already has the bird at its mouth", v0.43 design test 6)
                gap = (b.bbox()[0] - c.bbox()[2]) if want > 0 else (c.bbox()[0] - b.bbox()[2])
                if gap < 45 * sz(Y):
                    continue
            if SCN.PLACEMENT_REV >= 44 and POST47 == "B":
                # revision 44 (templates.POST47): nothing upright of the setting between or beside the cat and its bird
                cb, bb_, s_ = c.bbox(), b.bbox(), sz(Y)
                if not sc.setting_clear((min(cb[0], bb_[0]) - 12 * s_, min(cb[1], bb_[1]), max(cb[2], bb_[2]) + 12 * s_, max(cb[3], bb_[3])),
                                        only=TRIP47_POSTS):
                    continue
            ok = sc.gaze_ok(c, (b.bbox()[0] - 10, b.bbox()[1] - 30, b.bbox()[2] + 10, b.bbox()[3] + 10))
            if ok and SCN.PLACEMENT_REV >= 12:
                # revision 12: the cat and its bird have the ground to themselves, now and later: nobody walks past them
                # and nothing stands by them (beside a girl walking by, the cat was "running toward the red bird" or
                # "just running past the girl")
                s = sz(Y)
                cb, bb_ = c.bbox(), b.bbox()
                room = (min(cb[0], bb_[0]) - 110 * s, min(cb[1], bb_[1]) - 150 * s, max(cb[2], bb_[2]) + 110 * s, max(cb[3], bb_[3]) + 40 * s)
                tight = (min(cb[0], bb_[0]) - 40 * s, min(cb[1], bb_[1]) - 20 * s, max(cb[2], bb_[2]) + 40 * s, max(cb[3], bb_[3]) + 25 * s)
                if any(sc.overlap(room, q.bbox()) > 0 for q in sc.assets.values()) or \
                        any(sc.overlap(tight, e["bbox"]) > 0 for e in sc.svgs.values() if e.get("bbox") and e["role"] in ("scored", "filler")):
                    continue
                span = self.span_ok(c, b)
                if span is None:
                    continue
            if ok:
                sc.assets[ec], sc.assets[eb] = c, b
                if SCN.PLACEMENT_REV >= 6:
                    sc.no_dog.append(self.zone(c))
                if SCN.PLACEMENT_REV >= 12:
                    sc.airzones.append(room)
                    sc.groundzones.append(tight)
                    sc.stalk_spans = getattr(sc, "stalk_spans", []) + [span]
                if SCN.PLACEMENT_REV >= 44 and SEED47 == "B" and self.vb[1] == "peck" and b.has_anchor("mouth"):
                    # revision 44 (templates.SEED47): a few seeds on the ground at the pecking bird's beak
                    mx, my = b.anchor("mouth")
                    fb, k_ = (1 if mx >= b.X else -1), sz(b.Y)
                    pts = [(mx + fb * dx * k_, my + dy * k_) for dx, dy in ((-7, 3), (2, 4.5), (9, 2), (15, 5), (5, -0.5))]
                    seeds = "".join(D.circ(x_, y_, 2.3 * k_, C["khaki"], D.OW * 0.3) for x_, y_ in pts)
                    box = (min(q[0] for q in pts) - 4, min(q[1] for q in pts) - 4, max(q[0] for q in pts) + 4, max(q[1] for q in pts) + 4)
                    sc.svg(sc.eid("seeds"), "Seeds", seeds, b.Y - 0.5, box, "setting")
                return self.items(ec, eb, "")
        return False

    @staticmethod
    def bird_faces(want):
        """Which way the bird faces, the cat facing `want`. v0.56 (scene switch STALKBIRD; vision/flaws_v055.md, second part, I4): away from
        the cat, its back to it, which is what says it has not seen the cat (facing the cat, as up to v0.55, the two looked at each other
        and the cat was "just walking past" beside stalking)."""
        return want if SCN.sw56("STALKBIRD") != "O" else -want

    def span_ok(self, c, b):
        """Revision 12: no kite or balloon string passes between the cat and its bird (a kite string run down between
        them on the fence top); the span is kept for strings drawn later."""
        sc = self.sc
        cb, bb_ = c.bbox(), b.bbox()
        span = (min(cb[0], bb_[0]) - 10, min(cb[1], bb_[1]) - 30, max(cb[2], bb_[2]) + 10, max(cb[3], bb_[3]) + 10)
        for (ax, ay), (bx, by) in getattr(sc, "strings", []):
            n = max(2, int(math.hypot(bx - ax, by - ay) / 10))
            if any(span[0] <= ax + (bx - ax) * t / n <= span[2] and span[1] <= ay + (by - ay) * t / n <= span[3] for t in range(n + 1)):
                return None
        return span

    def zone(self, c):
        cb, s = c.bbox(), sz(c.Y)
        if SCN.PLACEMENT_REV >= 12:
            # revision 12: no dog anywhere at the cat's depth, across the whole picture (a dog walked toward the cat from
            # across the street "might be about to lunge or chase"; still so when kept twice as far off)
            return (0, cb[1] - 90 * s, 1600, cb[3] + 60 * s)
        return (cb[0] - 170 * s, cb[1] - 60 * s, cb[2] + 170 * s, cb[3] + 40 * s)

    def dog_free(self, c):
        """Revision 6: no dog near the stalking cat (a cat crouched by a passing dog read as fleeing it)."""
        z = self.zone(c)
        return not any(a.family.startswith("animal.dog") and min(a.bbox()[2], z[2]) > max(a.bbox()[0], z[0]) and min(a.bbox()[3], z[3]) > max(a.bbox()[1], z[1])
                       for a in self.sc.assets.values())

    def items(self, ec, eb, where):
        sc = self.sc
        cn, bn = sc.name(self.c), sc.name(self.b)
        sc.checks[f"{ec}_looks_at_bird"] = True
        it = self.ent(f"A {cn} is crouching low{(' ' + where) if where else ''}", ["cat crouching", "cat hiding", "cat sneaking", "cat ready to pounce", "cat watching"], "cat", [ec], animate=True)
        it["type"] = "action"
        # (revision 11: a bird pecking on the fence top is keyed there; keyed as "pecking at the ground", a reader
        # who saw it on the fence lost the point)
        peck_at = "on the fence" if (where and SCN.PLACEMENT_REV >= 11) else "at the ground"
        it = self.ent(f"A {bn} is pecking {peck_at}" if self.vb[1] == "peck" else f"A {bn} is sitting {where or 'nearby'}",
                      ["bird", "bird eating", "bird pecking", "little bird"], "bird", [eb], animate=True)
        it["type"] = "action"
        self.inf("The cat is about to catch the bird", ["the cat wants to catch the bird", "the cat is going to pounce", "the cat is hunting the bird", "the cat is stalking the bird"],
                 "cat", 1, cues=[ec, eb], effect=[eb])
        return True


BALL62_WIDE = float(__import__("os").environ.get("TPDB_BALL62_WIDE", "10"))      # v0.62 (BOUGH): draw.beach_ball's `wide` for the ball in the tree
POINT61_DEG, POINT61_REACH =12.0, 240.0      # v0.61 (POINTBALL): how far off the ball the arm's line may be, and how far to the side of it the child may stand


class StuckInTree(T):
    id = "ball_in_tree"
    kind = "inference"
    units, content = 1, 2
    # v0.11: never with the wind (a reach for the ball beside a hat blowing away read as surprise at the wind)
    exclusive = ("tree_canopy", "wind")
    thing = "ball"

    def bind(self):
        sc = self.sc
        self.p = sc.person(YOUNG)
        pose = sc.rng.choice(["point_up", "reach_up"])
        if SCN.PLACEMENT_REV >= 17 and self.thing == "ball":
            # revision 17: the child points up at the ball (both arms raised, the reach read as "cheering, stretching or
            # waving")
            pose = "point_up"
        self.vp = sc.need(self.p, pose, sc.rng.choice(["sad", "puzzled", "worried"]), 45)

    def draw_thing(self, x, y):
        r = self.k3(31, 27, 25)      # at least 3% of the canvas width across, the size rule for a scored thing
        if SCN.PLACEMENT_REV >= 12 and self.thing == "ball":
            # revision 12: caught among the leaves: a twig across its lower side and leaf clusters over two of its edges,
            # like the kite's (drawn whole on the crown it "could be read as drawn on top of the tree rather than stuck in
            # it", "a balloon or round ornament")
            T_ = self.sc.S.anchors["tree"]
            # (the branch passes behind the ball, under it, and the clusters cover only slivers of its rim, so it stays
            # round: a twig across its lower half made it a blue cap with a brim)
            svg = D.stroke(D.poly_d([(x - 1.7 * r, y + 1.25 * r), (x - 0.3 * r, y + 0.92 * r), (x + 1.6 * r, y + 0.70 * r)]), C["wood"], 0.24 * r)
            svg += D.beach_ball(x, y, r, C["blue"]) if SCN.PLACEMENT_REV >= 26 else D.ball(x, y, r, C["blue"])
            lobes = [[(x - 1.22 * r, y - 0.52 * r, 0.44 * r), (x - 1.52 * r, y - 0.05 * r, 0.36 * r), (x - 0.85 * r, y - 1.02 * r, 0.32 * r)],
                     [(x + 1.24 * r, y + 0.30 * r, 0.42 * r), (x + 1.50 * r, y - 0.18 * r, 0.34 * r)]]
            if SCN.PLACEMENT_REV >= 26:
                # revision 26: leaves over the branch's outer end, and its inner end on a limb from the trunk (with its round ends in view: "a small bare branch
                # drawn on top of the crown", "a bit like a pasted-on sticker")
                ends = {-1: (x - 1.72 * r, y + 1.24 * r), 1: (x + 1.62 * r, y + 0.68 * r)}
                side = 1 if x < T_["canopy"][0] else -1             # the end toward the trunk
                ox_, oy_ = ends[-side]
                lobes.append([(ox_, oy_, 0.46 * r), (ox_ - side * 0.36 * r, oy_ - 0.18 * r, 0.36 * r), (ox_ + side * 0.2 * r, oy_ + 0.32 * r, 0.30 * r)])
                self.limb_end = ends[side] + (0.24 * r,)
                if SCN.sw62("BOUGH") != "O":
                    # v0.62 (BOUGH; _bough62): the ball on a branch that comes out from behind the leaves, its inner rim behind them
                    # (all in one drawing, as the ball, its twig and its leaves were: the area it covers sets how hard the item is. `wide` keeps the
                    #  share of it that stands off in grey)
                    if SCN.sw89("BOWER") != "O":
                        # v0.89 (BOWER; _bower89): the ball alone; the limb under it is the tree's (place() draws it). It is measured by what v0.88's ball,
                        # branch and leaves covered together (mask89), so that a scene's plan does not turn on the switch
                        br62, fr62, _ = _bough62(T_, (x + side * 0.9 * r, y + 1.14 * r), (x - side * 1.75 * r, y + 1.12 * r), 0.44 * r, rr=0.74 * r)
                        self.mask89 = br62 + D.beach_ball(x, y, r, C["blue"], wide=BALL62_WIDE) + fr62
                        return D.beach_ball(x, y, r, C["blue"], wide=BALL62_WIDE), (x - r, y - r, x + r, y + r)
                    if SCN.sw68("TREELEAF") != "O":
                        # v0.68 (TREELEAF; _ball_leaf68): no branch and no opening; leaves of the crown's own green over the ball's lower part
                        return D.beach_ball(x, y, r, C["blue"], wide=BALL62_WIDE) + _ball_leaf68(T_, x, y, r, side), (x - r, y - r, x + r, y + r)
                    if SCN.sw67("TREEHOLD") != "O":
                        # v0.67 (TREEHOLD; _ball_hold67): no branch; the ball in an opening in the leaves, its lowest eighth behind a leaf bump
                        # (still one drawing, and about as large as v0.66's). Where the crown has no room for the opening, v0.66's drawing
                        h67 = _ball_hold67(T_, x, y, r, side)
                        if h67:
                            return h67[0] + D.beach_ball(x, y, r, C["blue"], wide=BALL62_WIDE) + h67[1], (x - r, y - r, x + r, y + r)
                    br62, fr62, _ = _bough62(T_, (x + side * 0.9 * r, y + 1.14 * r), (x - side * 1.75 * r, y + 1.12 * r), 0.44 * r, rr=0.74 * r,
                                             under=(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>',))      # (v0.63, BOUGH: and over the ball's rim)
                    return br62 + D.beach_ball(x, y, r, C["blue"], wide=BALL62_WIDE) + fr62, (x - r, y - r, x + r, y + r)
            svg += _leaf_clusters(T_, lobes, "bc%d%d" % (abs(int(x)), abs(int(y))))
            return svg, (x - r, y - r, x + r, y + r)
        return D.ball(x, y, r, C["blue"]), (x - r, y - r, x + r, y + r)

    def place(self):
        sc = self.sc
        T_ = sc.S.anchors["tree"]
        slots = list(T_["slots"][:4])
        under = SCN.PLACEMENT_REV >= 9 and self.thing == "ball" and (self.vp[1] == "reach_up" or SCN.PLACEMENT_REV >= 17)
        if under:
            # revision 9: a child reaching up stands under the ball, so the ball sits out on a side of the
            # canopy (a reach toward a ball "up and to the left of her, not directly above" was hedged)
            slots = [T_["slots"][i] for i in (0, 1, 4, 5)]
        if SCN.PLACEMENT_REV >= 9:
            # revision 9: clear of the house (a ball on the canopy's edge by the wall could be "floating in front
            # of the foliage")
            def off_house(q):
                b = self.draw_thing(*q)[1]
                return sc.setting_clear((b[0] - 30, b[1] - 30, b[2] + 30, b[3] + 30), only=("house",))
            slots = [q for q in slots if off_house(q)] or slots
        sc.rng.shuffle(slots)
        x, y = slots[0]
        svg, bb = self.draw_thing(x, y)
        tree_base = T_["bbox"][3]
        eo = sc.svg(sc.eid(self.thing + "intree"), f"{self.thing.capitalize()} stuck in the tree", svg, tree_base + 0.5, bb, "scored")
        if SCN.sw89("BOWER") != "O" and getattr(self, "mask89", None):
            sc.svgs[eo]["mask_svg"] = self.mask89          # v0.89 (BOWER)
        if (SCN.PLACEMENT_REV >= 26 and self.thing == "ball" and SCN.sw62("BOUGH") != "O" and SCN.sw68("TREELEAF") == "O" and SCN.sw67("TREEHOLD") == "O"
                and SCN.sw70("TREEFORK") == "B"):
            # v0.70 (TREEFORK; _fork70): a second arm of the branch rises from under the ball's outer side, so the ball sits in a fork. Its own element
            # of the tree, just above the ball's drawing (which holds the branch, so the arm's fill covers the branch's edge where they join); inside
            # the ball's scored drawing the grey check would read it with the ball
            r70, s70 = self.k3(31, 27, 25), 1 if x < T_["canopy"][0] else -1
            e0 = (x - s70 * 0.74 * r70, y + 1.13 * r70)
            e1 = _fork70_tip(T_, e0, (x - s70 * 1.42 * r70, y - 0.28 * r70), turn=False)
            sc.svg(eo + "_fork", "A second arm of the branch, beside the ball", _fork70(e0, e1, 0.13 * r70, 0.06 * r70, 0.18 * r70), tree_base + 0.55,
                   (min(e0[0], e1[0]) - 0.2 * r70, e1[1] - 0.2 * r70, max(e0[0], e1[0]) + 0.2 * r70, e0[1] + 0.2 * r70), "background")
        if SCN.PLACEMENT_REV >= 26 and self.thing == "ball":
            lsvg, lbb = _limb_to(T_, *self.limb_end)
            if SCN.sw62("BOUGH") != "O":
                lsvg = ""           # v0.62 (BOUGH): the branch is drawn with the ball (draw_thing)
                if SCN.sw89("BOWER") != "O":
                    lsvg, lbb = _bower89(T_, bb, (x, y + 1.02 * self.k3(31, 27, 25)), 0.44 * self.k3(31, 27, 25))        # v0.89 (BOWER)
            sc.svg(sc.eid("limb"), "Limb of the tree", lsvg, tree_base + 0.2, lbb, "background")
        if SCN.PLACEMENT_REV >= 12 and self.thing == "ball":
            # revision 12: and leaf clusters of the same kind spread over the crown, as with the kite
            tex = _crown_texture(T_, bb, 1.0)
            if tex and SCN.sw62("BOUGH") != "O":
                sc.eid("crownleaves")       # v0.62 (BOUGH): no lighter clumps (the ids that follow stay as they were)
            elif tex:
                sc.svg(sc.eid("crownleaves"), "Leaves on the tree", _leaf_clusters(T_, tex, "ct%d" % abs(int(x))), tree_base + 0.3, T_["bbox"], "background")
        ep = sc.eid("treekid")
        cands = self.stand_spots(x_range=(x - 320, x + 320), y_range=(tree_base + 10, min(990, tree_base + 220)), n=120)
        tx = T_["canopy"][0]
        # stand beside the trunk, not right in front of it, so the child's head is clear of the tree
        cands = [q for q in cands if abs(q[0] - tx) > 95 * sz(q[1])]
        if under:
            # (revision 17: the pointing child too stands on the ball's side of the trunk, below it: "beside the trunk,
            # not under the stuck ball", "nowhere near the ball")
            cands = [q for q in cands if (q[0] - tx) * (x - tx) > 0 and abs(q[0] - x) <= (110 if self.vp[1] == "point_up" else 70)]
        cands.sort(key=lambda q: abs(q[0] - x))
        box = (bb[0] - 30, bb[1] - 30, bb[2] + 30, bb[3] + 30)
        ctr = ((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)
        rev14 = SCN.PLACEMENT_REV >= 14
        # revision 14: the raised hand and its line up to the ball clear of every person and animal (a teenager's
        # finger "right next to" a cat on the fence: "pointing at the black cat ... or at the blue ball")
        pc = (lambda p: self.point_clear(p, ctr)) if rev14 else (lambda p: True)
        p = None
        if under and self.vp[1] == "point_up" and SCN.sw61("POINTBALL") != "O":
            # v0.61 (POINTBALL; vision/flaws_v060.md O20): the child stood right under the ball with the arm going up at a slant ("Her arm goes up and
            # to the right, towards the trunk, while the ball is nearly straight above her head", pictures 25, 45, 128). "B": first a place from
            # which the arm's own line meets the ball, within POINT61_DEG; where there is none, v0.60's places below. "O": v0.60's places only
            near61 = [q for q in self.stand_spots(x_range=(x - 320, x + 320), y_range=(tree_base + 10, min(990, tree_base + 220)), n=120)
                      if abs(q[0] - tx) > 95 * sz(q[1]) and (q[0] - tx) * (x - tx) > 0 and abs(q[0] - x) <= POINT61_REACH]
            near61.sort(key=lambda q: abs(q[0] - x))
            # (the look at the ball is not asked for here: a sad face looks nearly level, 10 degrees up, so no place passes it. The check below
            #  records what the test says)
            p = sc.try_put(ep, self.vp, near61, want_face=self.face_to(x), accept=lambda p: self.aim61(p, ctr) <= POINT61_DEG and pc(p))
        aimed61 = bool(p)
        p = p or sc.try_put(ep, self.vp, cands, want_face=self.face_to(x), accept=lambda p: sc.gaze_ok(p, box) and pc(p))
        if aimed61:
            sc.checks[f"{ep}_looks_at_{self.thing}"] = sc.gaze_ok(p, box)
        elif not p:
            p = sc.try_put(ep, self.vp, cands, want_face=self.face_to(x), accept=pc)
            if not p:
                sc.remove(eo)
                return False
            sc.checks[f"{ep}_looks_at_{self.thing}"] = False
        else:
            sc.checks[f"{ep}_looks_at_{self.thing}"] = True
        if rev14:
            sc.point_lines.append((self.tip(p), ctr, sc.placing))
        self.items(ep, eo, p)
        return True

    def aim61(self, p, ctr):
        """v0.61 (POINTBALL): by how many degrees the arm's line (chest to fingertip) misses the point ctr, seen from the fingertip."""
        side = next((s_ for s_ in ("L", "R") if p.has_anchor(f"fingertip_{s_}")), None)
        if not side or not p.has_anchor("chest"):
            return 180.0
        (tx, ty), (cx, cy) = p.anchor(f"fingertip_{side}"), p.anchor("chest")
        d = math.degrees(math.atan2(ctr[1] - ty, ctr[0] - tx) - math.atan2(ty - cy, tx - cx))
        return abs((d + 180.0) % 360.0 - 180.0)

    def tip(self, p):
        """The raised hand: the pointing fingertip, else the higher hand."""
        side = next((s_ for s_ in ("L", "R") if p.has_anchor(f"fingertip_{s_}")), None)
        if side:
            return p.anchor(f"fingertip_{side}")
        hands = [p.anchor(a) for a in ("hand_L_grip", "hand_R_grip") if p.has_anchor(a)]
        return min(hands, key=lambda q: q[1]) if hands else p.anchor("head_top")

    def point_clear(self, p, ctr):
        """Revision 14: no other person or animal within reach of the raised hand or of its line up to the thing."""
        sc = self.sc
        tx, ty = self.tip(p)
        s = sz(p.Y)
        n = max(2, int(math.hypot(ctr[0] - tx, ctr[1] - ty) / 10))
        pts = [(tx + (ctr[0] - tx) * t / n, ty + (ctr[1] - ty) * t / n) for t in range(n + 1)]
        for q in sc.assets.values():
            if q is p or not (q.family.startswith("person.") or q.family.startswith("animal.")):
                continue
            b = q.bbox()
            g = (b[0] - 22, b[1] - 22, b[2] + 22, b[3] + 22)
            if any(g[0] <= x_ <= g[2] and g[1] <= y_ <= g[3] for x_, y_ in pts):
                return False
            # (and nothing close round the hand itself)
            cx_, cy_ = min(max(tx, b[0]), b[2]), min(max(ty, b[1]), b[3])
            if math.hypot(cx_ - tx, cy_ - ty) < 60 * s:
                return False
        return True

    def items(self, ep, eo, p):
        n = self.sc.name(self.p)
        self.act(self.p, "pointing up at the tree" if self.vp[1] == "point_up" else "reaching up toward the tree",
                 ["pointing at the tree", "reaching up", "looking up at the tree", "sad", "upset"], "tree", [ep])
        self.ent("There is a ball up in the tree", ["ball in the tree", "ball", "ball up in the branches"], "ball", [eo])
        self.inf(f"The {n}'s ball is stuck in the tree", ["the ball got stuck in the tree", "the ball is stuck", "they can't get the ball down", "the ball is caught in the tree"],
                 "stuck", 1, cues=[eo, ep], effect=[eo])


LEAF_HI, LEAF_EDGE = "#4f9e46", "#2d6a2b"


def _crown_clip(tree, cid):
    return f'<defs><clipPath id="{cid}">' + "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{max(0.5, r - D.OW * 0.6):.1f}"/>' for a, b, r in tree["parts"]) + "</clipPath></defs>"


# v0.31 bench (isolation_v031.md): "L" the fish's limb narrower where it leaves the trunk and with less of a bend (as wide as the trunk and bending hard: "the trunk seems to bend into it"); "O" as v0.30
LIMB31 = "O"


def _limb_to(tree, x, y, w, fork=True, tip=False, gentle=False):
    """Revision 26: a limb from the top of the trunk up across the crown to (x, y), tapering to w, so a branch among the leaves grows from something (three of three bench
    readers: "does not visibly connect to the trunk", "looks a little like it is floating inside the foliage"). Returns its svg and box."""
    tx, cy, R = tree["canopy"]
    y0 = cy + 1.04 * R                          # just below the crown's edge, over its outline, so the trunk runs on into the limb
    w0 = tree.get("trunk_w", 0.34 * R)
    w = w if tip else max(w, 0.32 * w0)
    g = 1 if x >= tx else -1
    # up from the trunk, then out along the branch: the side of the trunk away from the branch makes the limb's upper edge
    cx_, cy_ = tx + (x - tx) * 0.12, y + (y0 - y) * 0.18
    dx_, dy_ = w0 * 0.34, g * w0 * 0.24
    a0, c0, a1 = (tx - w0 / 2, y0), (cx_ - dx_, cy_ - dy_), (x, y - g * w / 2)
    b0, c1, b1 = (tx + w0 / 2, y0), (cx_ + dx_, cy_ + dy_), (x, y + g * w / 2)
    if gentle:
        base_, off_ = 0.62 * w0, g * 0.19 * w0
        cx_, cy_ = tx + (x - tx) * 0.34, y + (y0 - y) * 0.40
        dx_, dy_ = base_ * 0.34, g * base_ * 0.24
        a0, c0 = (tx + off_ - base_ / 2, y0), (cx_ - dx_, cy_ - dy_)
        b0, c1 = (tx + off_ + base_ / 2, y0), (cx_ + dx_, cy_ + dy_)
    svg = D.flat(f"M {D.P(*a0)} Q {D.P(*c0)} {D.P(*a1)} L {D.P(*b1)} Q {D.P(*c1)} {D.P(*b0)} Z", C["wood"])
    edges = [(a0, c0, a1), (b0, c1, b1)]
    if tip:
        # (its end shows, so close it: revision 28)
        edges.append((a1, ((a1[0] + b1[0]) / 2 + g * w * 0.8, (a1[1] + b1[1]) / 2), b1))
    if fork:
        # the other arm of the fork, going up and away from the branch, its tip under leaves (one limb alone: "a single bent pipe", "a sharp, almost right-angle join")
        fx, fy = tx - g * 0.42 * R, cy + 0.12 * R
        s0 = (tx - g * w0 * 0.1, y0 - 0.34 * R)
        s1 = (tx - g * w0 / 2, y0)
        c2 = (tx - g * w0 * 0.42, y0 - 0.34 * R)
        tip0, tip1 = (fx - 0.13 * w0, fy - 0.13 * w0), (fx + 0.13 * w0, fy + 0.13 * w0)
        arm = f"M {D.P(*s1)} Q {D.P(*c2)} {D.P(*tip0)} L {D.P(*tip1)} Q {D.P(tx - g * w0 * 0.05, y0 - 0.5 * R)} {D.P(*s0)} Z"
        svg = D.flat(arm, C["wood"]) + svg
        edges += [(s1, c2, tip0), (tip1, (tx - g * w0 * 0.05, y0 - 0.5 * R), s0)]
    for q0, q1, q2 in edges:
        svg += f'<path d="M {D.P(*q0)} Q {D.P(*q1)} {D.P(*q2)}" fill="none" stroke="{D.OUT}" stroke-width="{D.OW * 0.8:.1f}" stroke-linecap="round"/>'
    if fork:
        r_ = 0.17 * R
        svg += _leaf_clusters(tree, [[(fx, fy, r_), (fx - g * 0.8 * r_, fy + 0.3 * r_, 0.75 * r_), (fx + g * 0.2 * r_, fy - 0.8 * r_, 0.7 * r_)]], "lf%d%d" % (abs(int(x)), abs(int(y))))
    return svg, (min(tx, x, tx - g * 0.6 * R) - w0, min(y0, y, cy) - w, max(tx, x, tx - g * 0.6 * R) + w0, max(y0, y) + w)


def _bough62(tree, at, tip, w, cover=(), rr=None, under=()):
    """v0.62 (the scene's switch BOUGH; vision/flaws_v061.md O2: "The tree's branches are drawn in front of its leaves, with lighter leaf clumps on
    top, which looks a little odd", pictures 08, 27, 53, 63, 67, 115). "B": the trunk goes straight up into the crown, and a plain branch comes
    out at `at` from behind rounds of the crown's own green and ends at `tip`, as wide as `w` at its root; no limb over the leaves and
    no lighter clumps. cover: other rounds in their place (x, y, r, the angle of the middle of the drawn edge, half its span).
    "O": the limb (_limb_to), the leaf clumps and the crown's texture. Returns the branch's svg, the svg of the leaves in front, and the box."""
    tx, cy, R = tree["canopy"]
    g = 1 if tip[0] >= tx else -1
    root = (at[0] - g * 0.14 * R, at[1] + (at[1] - tip[1]) * 0.14 * R / max(1.0, abs(tip[0] - at[0])))
    dx, dy = tip[0] - root[0], tip[1] - root[1]
    n = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / n, dx / n
    h0, h1 = 0.5 * w, 0.32 * w
    a0, a1 = (root[0] + nx * h0, root[1] + ny * h0), (tip[0] + nx * h1, tip[1] + ny * h1)
    b0, b1 = (root[0] - nx * h0, root[1] - ny * h0), (tip[0] - nx * h1, tip[1] - ny * h1)
    br = D.shape(f"M {D.P(*a0)} L {D.P(*a1)} Q {D.P(tip[0] + dx / n * 1.3 * h1, tip[1] + dy / n * 1.3 * h1)} {D.P(*b1)} L {D.P(*b0)} Z", C["wood"], D.OW * 0.8)
    r = 0.2 * R
    mid = 0 if g > 0 else 180
    # (a round over the branch's root and one above it, their drawn edges from the point where they meet)
    q = rr or r
    rounds = list(cover) or [(at[0] - g * q, at[1], q, mid + g * 5.5, 69.5), (at[0] - g * 1.25 * q, at[1] - 1.4 * q, 0.85 * q, mid - g * 32, 68)]
    fr ="".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}" fill="{tree["col"]}"/>' for x, y, q, _, _ in rounds)
    arcs = ""
    for x, y, q, m, half in rounds:
        t0, t1 = math.radians(m - half), math.radians(m + half)
        arcs += (f'<path d="M {D.P(x + q * math.cos(t0), y + q * math.sin(t0))} A {q:.1f} {q:.1f} 0 {1 if half > 90 else 0} 1 {D.P(x + q * math.cos(t1), y + q * math.sin(t1))}" '
                 f'fill="none" stroke="{D.OUT}" stroke-width="{D.OW * 0.7:.1f}" stroke-linecap="round"/>')
    cid = "bo%d%d" % (abs(int(at[0])), abs(int(at[1])))
    b63 = SCN.sw63("BOUGH")
    if b63 == "B":
        # v0.63 (BOUGH63; vision/flaws_v062.md R2: "The branch sits on the front of the leaves and is joined to a curved outline in them, which
        # looks a bit odd", v0.62's picture 53; the branch or its line odd in 18, 53, 63, 67, 109). "B": the rounds' edges are drawn only where
        # they lie over the branch (or over `under`, the shapes of the thing the rounds cover), so no line runs across the leaves. "C": no
        # edges at all. "O": v0.62's, the edges drawn whole on the crown
        # (under them the whole edges in the crown's own green, which no one sees, so that the drawing covers what it covered: an isomorph's
        #  pair is matched by the area its things cover, and v0.62's picture 87 lost its pair without them)
        arcs = (arcs.replace(f'stroke="{D.OUT}"', f'stroke="{tree["col"]}"') +
                f'<defs><clipPath id="{cid}u"><path d="M {D.P(*a0)} L {D.P(*a1)} Q {D.P(tip[0] + dx / n * 1.3 * h1, tip[1] + dy / n * 1.3 * h1)} {D.P(*b1)} '
                f'L {D.P(*b0)} Z"/>{"".join(under)}</clipPath></defs><g clip-path="url(#{cid}u)">{arcs}</g>')
    elif b63 == "C":
        arcs = arcs.replace(f'stroke="{D.OUT}"', f'stroke="{tree["col"]}"')    # (the edges in the crown's own green only, as under "B")
    fr += arcs
    xs, ys = (root[0], tip[0]), (root[1], tip[1])
    return br, _crown_clip(tree, cid) + f'<g clip-path="url(#{cid})">{fr}</g>', (min(xs) - 2 * r, min(ys) - 2 * r, max(xs) + 2 * r, max(ys) + 2 * r)


# v0.70 (the scene's switch TREEFORK of sw70; vision/flaws_v069.md R5): the branch under a ball or a fish in a tree "looks slightly unattached, like a
# shelf" (v0.69's picture 99), "a short ledge sticking out of the leaves" (35); in v0.68's drawing test 9 of 18 readings of v0.68's branch called it
# odd. A shelf is level and does not fork. "B": a second arm of the same wood grows up from the branch beside the thing's outer end (under the ball's
# outer side, so the ball sits in the fork; past the fish's head or tail, the branch run on to it), tapering to a round tip on the leaves. Nothing
# else changes: the branch, its leaves and the thing are v0.69's. "O": v0.69's (the branch alone).
def _fork70_tip(tree, s, e, m=11.0, turn=True):
    """v0.70 (TREEFORK): the arm's tip, e or the nearest of its trials that lies m units or more inside the crown (and its round end with it):
    turned toward upright from s by up to 40 degrees (turn), then shortened to 0.85 and 0.72 of its length."""
    def inside(q, mm):
        return any(math.hypot(q[0] - a, q[1] - b) <= r - mm for a, b, r in tree["parts"])
    L, a0 = math.hypot(e[0] - s[0], e[1] - s[1]), math.atan2(e[1] - s[1], e[0] - s[0])
    up = -math.pi / 2
    for f in (1.0, 0.85, 0.72):
        for k in ((0, 0.25, 0.5, 0.75, 1.0) if turn else (0,)):
            a = a0 + (up - a0) * k * min(1.0, math.radians(40) / max(1e-6, abs(up - a0)))
            q = (s[0] + f * L * math.cos(a), s[1] + f * L * math.sin(a))
            if inside(q, m):
                return q
    return (s[0] + 0.72 * L * math.cos(a0), s[1] + 0.72 * L * math.sin(a0))


def _fork70(s, e, hb, he, bh):
    """v0.70 (TREEFORK): an arm from s, on the branch's middle line, to its round tip at e; hb and he its half-widths there, bh the branch's half-width
    at s (the arm's edges start where they leave the branch, and its fill covers the branch's edge between them)."""
    dx, dy = e[0] - s[0], e[1] - s[1]
    n = math.hypot(dx, dy) or 1.0
    ux, uy = dx / n, dy / n
    vx, vy = -uy, ux
    d0 = bh / max(0.3, abs(uy)) + 0.5
    a0, b0 = (s[0] + vx * hb, s[1] + vy * hb), (s[0] - vx * hb, s[1] - vy * hb)
    a1, b1 = (e[0] + vx * he, e[1] + vy * he), (e[0] - vx * he, e[1] - vy * he)
    cap = (e[0] + ux * 1.6 * he, e[1] + uy * 1.6 * he)
    fill = D.flat(f"M {D.P(*a0)} L {D.P(*a1)} Q {D.P(*cap)} {D.P(*b1)} L {D.P(*b0)} Z", C["wood"])
    sa, sb = (a0[0] + ux * d0, a0[1] + uy * d0), (b0[0] + ux * d0, b0[1] + uy * d0)
    edge = (f'<path d="M {D.P(*sa)} L {D.P(*a1)} Q {D.P(*cap)} {D.P(*b1)} L {D.P(*sb)}" fill="none" stroke="{D.OUT}" '
            f'stroke-width="{D.OW * 0.8:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    return fill + edge


# v0.89 (the scene's switch BOWER of sw89; vision/flaws_v088.md R5): the branch under a kite, a ball, a fish or a bird in a tree called "on top of
# the leaves", "stuck on", "a shelf", "a notch in the leaves", "rather than growing from the trunk" in 10 of v0.88's 17 pictures. The crown was one
# flat sheet of green with a level stick on its front, and v0.63, v0.67, v0.68 and v0.70 changed the stick or the leaves beside it. "B": the tree is
# built as a tree. The trunk goes on up over the leaves and forks; one limb goes out under the thing, the other goes up on the other side, and both
# end in round tips inside the crown. The thing stays where it was, whole. The kite's limb passes out over the crown's edge, where the string is wound
# round it, and ends in three leaves inside the picture.
# Two earlier forms had the fork in a shaded inside of the crown; readers named the shade an opening, a hollow or a hole in 14 and in 13 readings of 34,
# so it is gone. NOT taken: tested blind in three forms (vision/isolation_v089.md); in this last one the branch was remarked on in 12 or 13 of 34
# readings, against 14 with the old drawing. Sam's word is that the old tree stays.
def _bez89(p0, p1, p2, p3, n):
    return [tuple((1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * c + u ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3)) for u in (i / n for i in range(n + 1))]


def _ribbon89(pts, w0, w1, pw):
    """A limb along pts, w0 wide at its root and w1 at its round tip: path data."""
    a_, b_, n = [], [], len(pts) - 1
    for i, (x, y) in enumerate(pts):
        q0, q1 = pts[max(0, i - 1)], pts[min(n, i + 1)]
        dx, dy = q1[0] - q0[0], q1[1] - q0[1]
        m = math.hypot(dx, dy) or 1.0
        h = 0.5 * (w0 + (w1 - w0) * (i / n) ** pw)
        a_.append((x - dy / m * h, y + dx / m * h))
        b_.append((x + dy / m * h, y - dx / m * h))
    (x, y), (px, py) = pts[-1], pts[-2]
    m = math.hypot(x - px, y - py) or 1.0
    cap = (x + (x - px) / m * w1 * 0.7, y + (y - py) / m * w1 * 0.7)
    return "M " + " L ".join(D.P(*q) for q in a_) + f" Q {D.P(*cap)} {D.P(*b_[-1])} L " + " L ".join(D.P(*q) for q in reversed(b_[:-1])) + " Z"


def _leaf89(x, y, deg, n, col):
    a = math.radians(deg)
    ux, uy = math.cos(a), math.sin(a)
    mx, my, h = x + ux * n * 0.45, y + uy * n * 0.45, 0.51 * n
    return (f'<path d="M {D.P(x, y)} Q {D.P(mx - uy * h, my + ux * h)} {D.P(x + ux * n, y + uy * n)} Q {D.P(mx + uy * h, my - ux * h)} {D.P(x, y)} Z" fill="{col}" '
            f'stroke="{D.OUT}" stroke-width="{D.OW * 0.6:.1f}" stroke-linejoin="round"/>')


def _bower89(tree, box, seat, w, tip=None):
    """v0.89 (BOWER): the trunk goes on up over the crown's leaves and forks, drawn on the tree and under the thing. box: the thing's own box; seat: where it
    rests, on the limb's upper edge; w: the limb's width there; tip: where the limb ends when it ends outside the crown (the kite's). Returns the svg and its
    box."""
    tx, cy, R = tree["canopy"]
    tw, col, (sx, sy) = tree["trunk_w"], tree["col"], seat
    g = 1 if sx >= tx else -1

    def low_at(x):          # the crown's lower outline at x
        return max([b + math.sqrt(r * r - (x - a) ** 2) for a, b, r in tree["parts"] if abs(x - a) < r] or [cy + R])

    def side_at(y):         # the crown's outline at y on the thing's side, as a distance from the trunk's middle
        return max([g * (a - tx) + math.sqrt(r * r - (y - b) ** 2) for a, b, r in tree["parts"] if abs(y - b) < r] or [R])
    low = max(low_at(tx + tw * i / 8) for i in range(-4, 5))               # (across the trunk's whole width, so that none of the crown's outline is left on it)
    yb, hw, ow = low + D.OW * 0.5 + 1.0, tw / 2 - D.OW / 2, 0.9 * D.OW
    fy = max(min(low - 0.16 * R, sy + 0.42 * R), sy + 0.13 * R)            # where the trunk forks
    w0, w1, pw = 2.04 * hw, (0.62 if tip else 0.44) * w, 0.62               # the limb's width at the fork and at its tip; it narrows most near the fork
    my = sy + 0.5 * (w0 + (w1 - w0) * (20 / 34) ** pw) + ow                        # the limb's middle line under the thing
    out = min(g * ((box[2] if g > 0 else box[0]) - tx) + 0.23 * R, side_at(my) - 0.08 * R)     # the limb's end, past the thing and inside the crown
    end = tip or (tx + g * out, my - 0.085 * R)
    near = bool(tip) and (D.W - tip[0] if g > 0 else tip[0]) < 2.0 * w + 8         # (the picture's own edge is too near for the leaves at the tip)
    if near:
        end = (tip[0] - g * 0.4 * w, tip[1])
    limb = _bez89((tx + g * 0.02 * tw, fy + 0.24 * R), (tx + g * 0.08 * tw, fy - 0.08 * R), (sx - g * 0.36 * R, my + 0.06 * R), (sx, my), 20)
    limb += _bez89((sx, my), (sx + g * 0.12 * R, my - 0.023 * R), (end[0] - g * 0.10 * R, end[1] + 0.035 * R), end, 14)[1:]
    other = _bez89((tx - g * 0.03 * tw, fy + 0.24 * R), (tx - g * 0.09 * tw, fy - 0.08 * R), (tx - g * 0.24 * R, fy - 0.16 * R), (tx - g * 0.40 * R, fy - 0.50 * R), 20)
    # the trunk from the fork's foot down to below the crown's outline and the limbs' own roots, its edges on the tree's own
    y0, y1 = fy + 0.21 * R, max(yb, fy + 0.24 * R + 2 * ow) + 6
    limb_d = _ribbon89(limb, w0, w1, pw)
    wood = [(_ribbon89(other, 2.02 * hw, w * 0.48, 0.85), ow), (limb_d, ow)]
    stem = "".join(f'<path d="M {D.P(x_, y1)} L {D.P(x_, y0)}" fill="none" stroke="{D.OUT}" stroke-width="{D.OW:.1f}"/>' for x_ in (tx - tw / 2, tx + tw / 2))
    stem += f'<path d="M {D.P(tx - hw, y1)} L {D.P(tx - hw, y0)} L {D.P(tx + hw, y0)} L {D.P(tx + hw, y1)} Z" fill="{C["wood"]}"/>'

    def timber(paths):      # one outline round them all, so no line runs across a joint
        return ("".join(f'<path d="{d}" fill="{C["wood"]}" stroke="{D.OUT}" stroke-width="{2 * o:.1f}" stroke-linejoin="round"/>' for d, o in paths)
                + "".join(f'<path d="{d}" fill="{C["wood"]}"/>' for d, _ in paths))
    svg = timber(wood) + stem
    if tip:
        # three leaves at the tip
        for dx, dy, a, n_ in ((0.2, 0, -8, 1.8), (-0.05, -3, -62, 1.6), (0.0, 3, 52, 1.5))[1 if near else 0:]:
            svg += _leaf89(end[0] + g * dx * w, end[1] + dy, a if g > 0 else 180 - a, n_ * w, col)
    xs, m = (other[-1][0], end[0] + g * (2.0 * w if tip else 0)), 0.5 * w + 2 * ow
    return svg, (min(xs) - m, min(other[-1][1], end[1] - (1.4 * w if tip else 0)) - m, max(xs) + m, y1)


def _leaf_clusters(tree, clusters, cid):
    """Revision 11: clusters of leaves on a crown, a lighter green with a thin darker-green edge, clipped to the
    crown (a few on the crown, and the ones over a thing caught in it)."""
    body = ""
    for parts in clusters:
        body += "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r:.1f}" fill="{LEAF_HI}" stroke="{LEAF_EDGE}" stroke-width="2.6"/>' for a, b, r in parts)
        body += "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{max(0.5, r - 1.6):.1f}" fill="{LEAF_HI}"/>' for a, b, r in parts)
    return _crown_clip(tree, cid) + f'<g clip-path="url(#{cid})">{body}</g>'


# v0.67 (the scene's switch TREEHOLD of sw67; vision/flaws_v066.md R3: a ball "looks slightly pasted on but reads as stuck in the tree", a fish
# "almost like a cut-out pasted onto the tree", a ball "balanced on a stick rather than tangled in leaves", pictures 43, 86, 87, 88: a level
# branch from an outlined scallop of leaves, its end free on the flat green, and the thing whole on top of it).
# "B": no branch. The thing sits in an opening in the leaves: a round of darker green with a thin edge, and bumps of the crown's own green over
# the opening's lower part and over the thing's lower rim. "O": v0.62's branch (_bough62). The kite and the bird's branch keep _bough62.
# NOT TAKEN (v0.67's test, vision/isolation_v067.md): the branch called odd 12 of 24 readings, then 0; but the opening named as a thing in
# 19 of 24 and called a cut-out or given a second reading (a hole in the tree, a nest, a picture of a fish) in 14. The default is "O".
HOLD67_COL = "#215627"      # the opening's green (grey 71; the crown's is 116 and the ball's blue 98)
HOLD67_RIM = 7.0            # units of leaves kept between the opening and the crown's outline


def _hold67_fits(tree, cx, cy, rx, ry, m=HOLD67_RIM):
    """v0.67 (TREEHOLD): whether an opening (an ellipse) lies inside the crown with m units of leaves round it."""
    for i in range(36):
        t = math.radians(10 * i)
        px, py = cx + (rx + m) * math.cos(t), cy + (ry + m) * math.sin(t)
        if not any(math.hypot(px - a, py - b) <= r - D.OW for a, b, r in tree["parts"]):
            return False
    return True


def _hold67(tree, key, cx, cy, rx, ry, bumps):
    """v0.67 (TREEHOLD): an opening in the leaves at (cx, cy), rx by ry, and the leaf bumps (x, y, r) that lie over its lower part. Returns the
    svg that goes behind the thing (the opening, with its edge drawn where no bump lies over it) and the svg that goes in front of it (the
    bumps, in the crown's own green, drawn inside the opening only: outside it they are the crown)."""
    col, ow, hid = tree["col"], D.OW * 0.7, f"ho{key}"
    deep = lambda t: min(math.hypot(cx + rx * math.cos(t) - a, cy + ry * math.sin(t) - b) - (r - ow / 2) for a, b, r in bumps) <= -3.0
    ta = tb = -math.pi / 2          # (from the top, down either side, to where the edge goes in under a bump)
    while ta < 1.5 * math.pi and not deep(ta):
        ta += math.radians(2)
    while tb > -2.5 * math.pi and not deep(tb):
        tb -= math.radians(2)
    n = max(2, int((ta - tb) / math.radians(3)))
    arc = D.poly_d([(cx + rx * math.cos(tb + (ta - tb) * i / n), cy + ry * math.sin(tb + (ta - tb) * i / n)) for i in range(n + 1)])
    back = (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{HOLD67_COL}"/>'
            f'<path d="{arc}" fill="none" stroke="{D.OUT}" stroke-width="{ow:.1f}" stroke-linejoin="round"/>')
    edge = "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r:.1f}" fill="{col}" stroke="{D.OUT}" stroke-width="{ow:.1f}"/>' for a, b, r in bumps)
    fill = "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{max(0.5, r - ow * 0.5):.1f}" fill="{col}"/>' for a, b, r in bumps)
    # (the bumps' green a little way past the opening's edge, so that no dark seam is left under them; their outlines inside the edge only)
    front = (f'<defs><clipPath id="{hid}"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx + ow / 2:.1f}" ry="{ry + ow / 2:.1f}"/></clipPath>'
             f'<clipPath id="{hid}w"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx + 3:.1f}" ry="{ry + 3:.1f}"/></clipPath></defs>'
             f'<g clip-path="url(#{hid}w)">{fill}</g><g clip-path="url(#{hid})">{edge}</g><g clip-path="url(#{hid}w)">{fill}</g>')
    # (the last fill under the wider clip: under the edges' own clip a hidden edge left a faint mark where it crossed the clip's rim)
    return back, front


def _ball_hold67(tree, x, y, r, side):
    """v0.67 (TREEHOLD): the opening round the ball in the tree and the leaf bumps over the ball's lower rim (_hold67), or None where the crown
    has no room for it. side: 1 when the trunk is to the ball's right. The ball's own place and box are not changed."""
    # (the opening is as large as what v0.66's ball, branch and leaves covered together, 7,236 px at r 31, 5,776 at 27 and 5,028 at 25: the
    #  area the drawing covers sets how hard the item is, see `wide`)
    #  (a drawing 3% larger was enough to send v0.66's picture 43 to another layout: an earlier layout's inference score rose from 0.2798 to
    #   0.2802, over the band's edge at 0.28)
    rx, ry = 1.375 * r + 5.1, 1.261 * r + 4.7
    tx, tcy, _ = tree["canopy"]
    d = math.hypot(tx - x, tcy - y) or 1.0
    for s in (0.0, 3.0, 6.0, 9.0):          # (moved toward the crown's middle where its edge is near)
        cx, cy = x + (tx - x) / d * s, y - 0.05 * r + (tcy - y) / d * s
        if _hold67_fits(tree, cx, cy, rx, ry):
            # a wide bump under the ball, which hides its lowest eighth, and a small one on either side of it (the ball stays round: two bumps
            # that met under its middle made its lower rim a point)
            bumps = [(x + side * 0.22 * r, y + 2.36 * r, 1.6 * r), (x + side * 1.45 * r, y + 1.22 * r, 0.85 * r), (x - side * 1.42 * r, y + 1.30 * r, 0.72 * r)]
            return _hold67(tree, "%d%d" % (abs(int(x)), abs(int(y))), cx, cy, rx, ry, bumps)
    return None


def _fish_hold67(tree, x, y, k, f):
    """v0.67 (TREEHOLD): the opening round the fish in the tree (fish of size k at (x, y), facing f) and one wide leaf bump under its belly, or
    None where the crown has no room. Returns the svg for the tree's own element (the opening and the bump) and the svg that goes over the
    fish in the fish's own element: the same bump, drawn inside the fish's body only, so that the fish's drawing covers what it covered."""
    lt, ln, up, dn = 64 * k, 49 * k, 29 * k, 25 * k           # the opening's reach from the fish's middle: tail side, nose side, up, down
    x0, x1 = (x - lt, x + ln) if f > 0 else (x - ln, x + lt)
    cy, ry = y + (dn - up) / 2, (up + dn) / 2
    out = 1 if x >= tree["canopy"][0] else -1
    for _ in range(40):
        # (no nearer the crown's edge than HOLD67_RIM: the fish's outer end may then lie over the opening's edge)
        cx, rx = (x0 + x1) / 2, (x1 - x0) / 2
        if rx < 40 * k:
            return None
        if _hold67_fits(tree, cx, cy, rx, ry):
            break
        x0, x1 = (x0, x1 - 2) if out > 0 else (x0 + 2, x1)
    else:
        return None
    bumps = [(x, y + 71 * k, 57 * k)]
    key = "%d%d" % (abs(int(x)), abs(int(y)))
    back, front = _hold67(tree, key, cx, cy, rx, ry, bumps)
    _, front2 = _hold67(tree, key + "f", cx, cy, rx, ry, bumps)
    over = (f'<defs><clipPath id="hb{key}"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{36 * k + D.OW / 2 + 0.6:.1f}" ry="{18 * k + D.OW / 2 + 0.6:.1f}"/></clipPath></defs>'
            f'<g clip-path="url(#hb{key})">{front2}</g>')
    return back + front, over


# v0.68 (the scene's switch TREELEAF of sw68; vision/flaws_v067.md R9: the branch that holds a thing in a tree "flat, shelf-like" (v0.67's picture
# 16, the bird's), "pasted-on looking" (39, the bird's), a fish "on a branch (or a little shelf)" (13). v0.67's opening in the leaves (TREEHOLD)
# took that remark away and was itself named in 19 readings of 24 and doubted in 14; readers said what they expect: the ball "naturally resting
# in leaves"). "B": no branch and no opening. Two bumps of the crown's own green lie over the lower part of the ball or the fish, their
# edge drawn only where they lie over the thing, so that no line runs across the leaves. The thing's place and box are as before. "C": the
# same, and for the bird on the tree's branch (bird_perched: its legs and the lowest part of its body). "O": v0.67's (_bough62).
# (The ball's element is about a quarter smaller than v0.67's, whose branch and leaf rounds were in it: 4,264 for 5,524 units in v0.67's
#  picture 04, 4,400 for 5,744 in its 89. More of the crown's green in it, unseen on the crown, would keep the area but fails the grey check (compose.grey_check):
#  that green does not stand off, and 35% of the thing must; with a bump over the ball's upper rim, or a wide one under it, the share fell
#  to 0.22 to 0.34.)
LEAF68_OW = D.OW * 0.7          # the bumps' edge, as wide as _bough62's


def _leaf68(tree, key, bumps, over, fill_over=()):
    """v0.68 (TREELEAF): bumps (x, y, r) of the crown's own green in front of a thing, inside the crown, their edge (LEAF68_OW wide, outside r)
    drawn only inside `over` (the svg shapes of the thing they lie over); fill_over: shapes a little wider than `over`, when their green too
    is drawn only there (a fill clipped to `over` itself left a faint line of the thing's outline). Returns the svg."""
    col, ow, cid = tree["col"], LEAF68_OW, "lv" + key
    edge = "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r:.1f}" fill="{col}" stroke="{D.OUT}" stroke-width="{2 * ow:.1f}"/>' for a, b, r in bumps)
    fill = "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r:.1f}" fill="{col}"/>' for a, b, r in bumps)
    defs = f'<defs><clipPath id="{cid}o">{"".join(over)}</clipPath>'
    if fill_over:
        defs += f'<clipPath id="{cid}w">{"".join(fill_over)}</clipPath>'
        fill = f'<g clip-path="url(#{cid}w)">{fill}</g>'
    return (_crown_clip(tree, cid) + defs + '</defs>'
            f'<g clip-path="url(#{cid})"><g clip-path="url(#{cid}o)">{edge}</g>{fill}</g>')


def _ball_leaf68(tree, x, y, r, side):
    """v0.68 (TREELEAF): the leaves over the ball in the tree (_leaf68): two wide bumps over its lower part, their tops 0.74 and 0.78 of its
    radius under its middle, a notch between them (side: 1 when the trunk is to the ball's right). Of the ball's own colours 7% fewer show than
    with v0.67's branch and leaves (with the tops at 0.62 and 0.66, 14% fewer).
    (Three small bumps in a row made a scalloped cup; a bump over the upper rim read as a bite out of the ball.)"""
    bumps = [(x - side * 0.55 * r, y + 1.36 * r, 0.62 * r), (x + side * 0.52 * r, y + 1.44 * r, 0.66 * r)]
    return _leaf68(tree, "%d%d" % (abs(int(x)), abs(int(y))), bumps, (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + D.OW / 2:.1f}"/>',))


def _fish_leaf68(tree, x, y, k, f):
    """v0.68 (TREELEAF): the leaves over the fish in the tree (fish of size k at (x, y), facing f; _leaf68): bumps over its belly and its tail's
    lower corner, drawn inside the fish's own shape only, so that the fish's drawing covers what it covered."""
    # (two of unequal size, a notch between them: four small ones in a row made a line of waves under the fish)
    bumps = [(x + f * 6 * k, y + 36 * k, 26 * k), (x - f * 44 * k, y + 27 * k, 18 * k)]
    tail = [(x - f * 34 * k, y), (x - f * 52 * k, y - 16 * k), (x - f * 52 * k, y + 16 * k)]
    cx_, cy_ = sum(q[0] for q in tail) / 3, sum(q[1] for q in tail) / 3

    def grown(e):
        # (the fish's shape, its outline of width D.OW round the body and 0.8 D.OW round the tail, and e more: the tail's sides moved out)
        ns = []
        for i in range(3):
            (a0, b0), (a1, b1) = tail[i], tail[(i + 1) % 3]
            n = math.hypot(a1 - a0, b1 - b0) or 1.0
            nx, ny = (b1 - b0) / n, -(a1 - a0) / n
            if nx * ((a0 + a1) / 2 - cx_) + ny * ((b0 + b1) / 2 - cy_) < 0:
                nx, ny = -nx, -ny
            ns.append((nx, ny))
        d = D.OW * 0.4 + e
        pts = []
        for i in range(3):
            (px_, py_), (pa, pb), (na, nb) = ns[i - 1], tail[i], ns[i]
            q = 1 + px_ * na + py_ * nb
            pts.append((pa + d * (px_ + na) / q, pb + d * (py_ + nb) / q))
        return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{36 * k + D.OW / 2 + e:.1f}" ry="{18 * k + D.OW / 2 + e:.1f}"/>',
                f'<path d="{D.poly_d(pts)} Z"/>')
    return _leaf68(tree, "%d%df" % (abs(int(x)), abs(int(y))), bumps, grown(0.0), fill_over=grown(1.5))


def _bird_leaf68(tree, p, x, side):
    """v0.68 (TREELEAF "C"): the leaves over the feet of the bird on the tree's branch (p, the placed bird; side: 1 when the branch went out to
    the bird's right), _leaf68: two bumps over its legs and the lowest part of its body, their edge drawn only over the bird (its outline from
    its own mask, row by row: the bird is a rendered picture, not a drawing of this file). Drawn in front of the bird, in the tree's own
    element, which nothing measures, so the bird's own area is as before."""
    from . import compose as K
    b = p.bbox()
    w, h = b[2] - b[0], b[3] - b[1]
    cx, fy = (b[0] + b[2]) / 2, b[3]
    m = K.asset_mask(p, False)
    s = K.MASK_SCALE
    # (the leaves' top a little above the lowest row of the bird's body, which is the lowest at least a third as wide as the bird: below
    #  the body only the legs; with the top at the legs, bits of leg showed above the leaves)
    def run(row):           # (the longest unbroken stretch of a row: the two feet side by side are as wide as a body's row)
        best = cur = 0
        for v in row:
            cur = cur + 1 if v else 0
            best = max(best, cur)
        return best
    rws = [run(m[j]) for j in range(int(b[1] * s), min(m.shape[0], int(fy * s) + 2))]
    wmax = max(rws or [1])
    j = rws.index(wmax) if rws else 0
    while j + 1 < len(rws) and rws[j + 1] >= wmax / 3:      # (down from the widest row to where the legs begin; the feet below can be wide again)
        j += 1
    belly = (int(b[1] * s) + j) / s
    yt = belly - 0.06 * h
    # (a wide one under the legs and a smaller one beside it: two set apart left the legs in view in the notch between them)
    bumps = [(cx - side * 0.08 * w, yt + 0.54 * h, 0.54 * h), (cx + side * 0.30 * w, yt + 0.46 * h, 0.40 * h)]
    rows = ""
    top = int((fy - 0.45 * h) * s)
    for j in range(max(0, top), min(m.shape[0], int((fy + 2) * s) + 1)):
        xs = m[j].nonzero()[0]
        if not len(xs):
            continue
        cuts = [0] + [i + 1 for i in range(len(xs) - 1) if xs[i + 1] != xs[i] + 1] + [len(xs)]
        for a, c in zip(cuts[:-1], cuts[1:]):
            rows += f'<rect x="{xs[a] / s - 0.5:.1f}" y="{j / s:.1f}" width="{(xs[c - 1] - xs[a] + 1) / s + 1:.1f}" height="{1 / s + 0.2:.1f}"/>'
    return _leaf68(tree, "%d%db" % (abs(int(x)), abs(int(fy))), bumps, (rows,))


def _autumn(sc):
    """Revision 39: with a heap of dry leaves drawn, the setting's trees turning, once a picture: clusters of ochre and rust leaves over their crowns,
    of the same shape as revision 11's clusters (under green crowns, five v0.40 pictures from three readers remarked "brown autumn leaves, while
    all the trees and hedges are fully green", as v0.38's autumn heap was remarked; vision/flaws_v040.md O1)."""
    if SCN.PLACEMENT_REV < 39 or SEASON41 == "O" or D.HEAP40 != "D" or getattr(sc, "autumn41", False):
        return
    sc.autumn41 = True
    for key in ("tree", "tree_small"):
        T_ = sc.S.anchors.get(key)
        el = next((e for e in sc.S.elements if e["id"] == key), None)
        if not T_ or not el or "parts" not in T_:
            continue
        cx, cy, R = T_["canopy"]
        body = ""
        if SEASON41 == "B":
            # (v0.41 bench B: the whole crown ochre, rust clusters over it and two green ones left)
            x0, y0, x1, y1 = T_["bbox"]
            body += f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="{AUTUMN41[0]}"/>'
        for i, (x, y) in enumerate(((cx + 0.38 * R, cy - 0.50 * R), (cx - 0.58 * R, cy + 0.10 * R), (cx + 0.62 * R, cy + 0.38 * R),
                                    (cx - 0.12 * R, cy + 0.52 * R), (cx - 0.40 * R, cy - 0.58 * R), (cx + 0.15 * R, cy - 0.05 * R))):
            r = 0.19 * R
            fill = AUTUMN41[i % 3]
            if SEASON41 == "B":
                r = 0.24 * R
                fill = (AUTUMN41[1], LEAF_HI, AUTUMN41[2], AUTUMN41[1], AUTUMN41[2], LEAF_HI)[i]
            parts = [(x, y, r), (x + 0.9 * r, y + 0.35 * r, 0.75 * r), (x - 0.85 * r, y + 0.4 * r, 0.7 * r)]
            body += "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{q:.1f}" fill="{fill}" stroke="{AUTUMN41_EDGE}" stroke-width="2.6"/>' for a, b, q in parts)
            body += "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{max(0.5, q - 1.6):.1f}" fill="{fill}"/>' for a, b, q in parts)
        cid = "au%d" % abs(int(cx))
        sc.svg(sc.eid("autumnleaves"), "Leaves turning on the tree", _crown_clip(T_, cid) + f'<g clip-path="url(#{cid})">{body}</g>', el["z"] + 0.05,
               T_["bbox"], "background")


def _crown_texture(tree, avoid, k):
    """Revision 11: three or four leaf clusters spread over the crown, clear of `avoid` (the clusters over a kite
    caught in the crown are then of a piece with the tree; drawn alone over the kite, clumps of leaves "look
    pasted on top")."""
    cx, cy, R = tree["canopy"]
    spots = [(cx + 0.38 * R, cy - 0.50 * R), (cx - 0.58 * R, cy + 0.10 * R), (cx + 0.62 * R, cy + 0.38 * R), (cx - 0.12 * R, cy + 0.52 * R),
             (cx - 0.40 * R, cy - 0.58 * R), (cx + 0.15 * R, cy - 0.05 * R)]
    out = []
    for x, y in spots:
        r = 0.17 * R
        if x + 2 * r > avoid[0] - 10 and x - 2 * r < avoid[2] + 10 and y + 2 * r > avoid[1] - 10 and y - 2 * r < avoid[3] + 10:
            continue
        out.append([(x, y, r), (x + 0.9 * r, y + 0.35 * r, 0.75 * r), (x - 0.85 * r, y + 0.4 * r, 0.7 * r)])
        if len(out) == 4:
            break
    return out


def _leaf_spray(cx, cy, r, k, n, phase=0.0):
    """Revision 11: a spray of small pointed leaves around (cx, cy), two greens, thin outlines, short twigs
    between them: foliage in front of a thing caught in a tree."""
    svg = ""
    golden = 2.39996
    for i in range(n):
        t = (i + 0.5) / n
        a = i * golden + phase
        d = r * math.sqrt(t)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a) * 0.8
        ang = math.degrees(a) + 35 * math.sin(i * 1.7)
        col = C["grass_dark"] if i % 3 else "#4f9e46"
        L, W = 13 * k, 6 * k
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        p0 = (x - ca * L, y - sa * L)
        p1 = (x + ca * L, y + sa * L)
        n0 = (x - sa * W, y + ca * W)
        n1 = (x + sa * W, y - ca * W)
        svg += D.shape(f"M {D.P(*p0)} Q {D.P(*n0)} {D.P(*p1)} Q {D.P(*n1)} {D.P(*p0)} Z", col, D.OW * 0.45)
    return svg


class KiteInTree(StuckInTree):
    id = "kite_in_tree"
    settings = ("park", "garden", "playground")
    thing = "kite"

    def bind(self):
        sc = self.sc
        self.p = sc.person(YOUNG)
        if SCN.sw58("KITEREEL") != "O":
            # v0.58 (KITEREEL, see _slack58): the child has stopped flying: the reel lowered at the side ("B") or on the grass ("C")
            self.vp = sc.need(self.p, self.KITEREEL58_POSE.get(SCN.sw58("KITEREEL"), "kite_lost"), sc.rng.choice(["sad", "puzzled", "worried"]), 90)
        else:
            self.vp = sc.need(self.p, "fly_kite", sc.rng.choice(["sad", "puzzled", "worried"]), 90)

    def _draw56(self, x, y):
        """v0.56 (the switch KITE; vision/flaws_v055.md I3 and G2). Of 12 readings of revision 49's kite over three screens, 8 had it perhaps
        flying in front of the tree or behind it, and in grey the purple kite was 104 on leaves at 115. Here the kite lies on a branch that
        grows from a limb of the trunk, as the ball's does (revision 26): tipped two thirds of the way onto its side, its top corner alone
        under a clump of leaves, its tail hanging straight down from its outer end, and its string going from the spars' crossing out to
        the branch's tip, twice round it, and on from there slack to the reel. The kite is yellow (grey 194), which no kite flies beside
        it (the flown kite and this one both claim the wind)."""
        T_ = self.sc.S.anchors["tree"]
        k = self.k3(1.1, 0.85, 0.68)
        g = 1 if x >= T_["canopy"][0] else -1          # the side of the trunk the kite is on: the branch grows out that way
        rot = -g * 66                                  # (its top corner toward the trunk and up, its tail end out and down)
        a = math.radians(rot)

        def kp(px, py):
            return (x + (px * math.cos(a) - py * math.sin(a)) * k, y + (px * math.sin(a) + py * math.cos(a)) * k)
        top, low = kp(0, -50), kp(0, 62)
        # the branch is a limb of the trunk (_limb_to, drawn by place() under the kite): up from the trunk, under the kite's lower corner,
        # behind its lower half and out past its tail end, where its tip shows
        tip = (x + g * 84 * k, y + 5 * k)
        bw = 7 * k
        tx0, cy0, R0 = T_["canopy"]
        inn, bend = (tx0, cy0 + 1.04 * R0), (tx0 + (tip[0] - tx0) * 0.12, tip[1] + (cy0 + 1.04 * R0 - tip[1]) * 0.18)     # (the limb's own line)
        # (yellow, grey 194 on leaves at 115; orange, 153, in a picture with balloons, whose default is yellow)
        kcol = C["orange"] if any(v[1] in ("balloon", "walk_balloon", "balloon_reach") for v in self.sc.variants) else C["yellow"]
        svg, _ = D.kite(x, y, k, kcol, rot=rot)
        # the string: from the spars' crossing out to the branch's tip, twice round it, and its slack end hangs from under the branch
        t_ = 0.93
        wx = (1 - t_) ** 2 * inn[0] + 2 * (1 - t_) * t_ * bend[0] + t_ * t_ * tip[0]
        wy = (1 - t_) ** 2 * inn[1] + 2 * (1 - t_) * t_ * bend[1] + t_ * t_ * tip[1]
        bough62 = SCN.sw62("BOUGH") != "O"
        if bough62:
            # v0.62 (BOUGH; _bough62): the kite lies on a branch that comes out from behind the leaves and ends where the limb ended; the string is
            # wound near its tip, and the leaves in front cover the kite's top corner alone
            at62 = (x - g * 26 * k, y + 22 * k)         # (the branch passes where the limb's end did, so the string and the child stay where they were)
            m62 = 0 if g > 0 else 180
            br62, fr62, box62 = _bough62(T_, at62, tip, 13 * k, cover=((x - g * 57 * k, y - 22 * k, 18 * k, m62 - g * 22.7, 69.3), (x - g * 47 * k, y + 11 * k, 20 * k, m62 - g * 9.2, 73.8),
                                                                       (x - g * 50 * k, y + 43 * k, 18 * k, m62 + g * 19, 69)),
                                          under=(f'<path d="M {D.P(*top)} L {D.P(*kp(34, 0))} L {D.P(*low)} L {D.P(*kp(-34, 0))} Z"/>',))      # (v0.63, BOUGH: and over the kite)
            self.bough62 = (br62, box62)
            if SCN.sw89("BOWER") != "O":
                # v0.89 (BOWER; _bower89): the kite on a limb of the trunk's fork, which ends where the branch ended; no leaves over the kite
                self.leaves62 = fr62
                self.bough62, fr62 = _bower89(T_, (x - 56 * k, y - 44 * k, x + 56 * k, y + 36 * k), (x + g * 4 * k, y + 12 * k), 13 * k, tip=tip), ""
        hw = bw / 2 + D.OW + 2.5
        c0 = kp(0, 3)
        svg += (f'<path d="M {D.P(*c0)} Q {D.P((c0[0] + wx) / 2, (c0[1] + wy) / 2 + 12 * k)} {D.P(wx - g * 3 * k, wy - hw)}" fill="none" '
                f'stroke="{D.OUT}" stroke-width="2.4" stroke-linecap="round"/>')
        for j in (0, 1):
            lx_ = wx + g * (-3 + 6.5 * j) * k
            svg += f'<path d="M {D.P(lx_, wy - hw)} L {D.P(lx_ + g * 3.5 * k, wy + hw)}" fill="none" stroke="{D.OUT}" stroke-width="2.6" stroke-linecap="round"/>'
        self.bridle = (wx + g * 7 * k, wy + hw)
        self.limb_end = tip + (bw,)
        # one clump of leaves, over the kite's top corner alone
        ux, uy = math.sin(a), -math.cos(a)
        lobes = [[(top[0] + ux * 5 * k, top[1] + uy * 5 * k, 19 * k), (top[0] - g * 10 * k, top[1] + 18 * k, 14 * k), (top[0] + g * 12 * k, top[1] - 15 * k, 13 * k)]]
        if SCN.sw89("BOWER") != "O":
            self.mask89 = svg + self.leaves62             # v0.89 (BOWER): measured by what v0.88's kite and leaves covered together
        svg += fr62 if bough62 else _leaf_clusters(T_, lobes, "kc%d%d" % (abs(int(x)), abs(int(y))))
        pts = [top, low, kp(34, 0), kp(-34, 0), tip]
        return svg, (min(q[0] for q in pts) - 14 * k, min(q[1] for q in pts) - 8 * k, max(q[0] for q in pts) + 14 * k, low[1] + 92 * k)

    def _slack57(self, p, bx, by, tree_base):
        """v0.57 (the switch KITESLACK; vision/flaws_v056.md R5). The string of the kite that is caught hung in one sagging curve from the
        branch to the child's raised hand, which is how a kite's line looks while it flies low: in v0.56's screen the kite was stuck with
        'flying just in front of the tree' beside it in four pictures of five, and in v0.55's bench in 8 readings of 8. Here the line
        hangs straight down from the branch to the grass, lies along the grass in a loose wave, and comes up to the reel from the
        ground: a line that lies on the ground holds no kite in the air. Returns the points of the path (for the checks), its svg path
        data, its box and its segments."""
        if SCN.sw58("KITEREEL") != "O":
            return self._slack58(p, bx, by, tree_base)      # v0.58: from a lowered reel, or from one on the grass
        sx, sy = p.anchor("string_end")
        s = sz(p.Y)
        d = 1 if bx >= sx else -1
        gy = p.Y - 2 * s
        g1 = (sx + d * 30 * s, gy)                       # where the line from the reel meets the grass, a step in front of the child
        ga = (g1[0] + d * 24 * s, gy - 16 * s)           # the top of a loose curl of slack on the grass
        g2 = (g1[0] + d * 86 * s, gy - 1 * s)            # where the line leaves the curl, still on the grass

        def cub(a, b, c, e, n):
            return [((1 - u) ** 3 * a[0] + 3 * (1 - u) ** 2 * u * b[0] + 3 * (1 - u) * u * u * c[0] + u ** 3 * e[0],
                     (1 - u) ** 3 * a[1] + 3 * (1 - u) ** 2 * u * b[1] + 3 * (1 - u) * u * u * c[1] + u ** 3 * e[1]) for u in (k / n for k in range(n + 1))]
        span = bx - g2[0]
        c1 = ((sx + d * 3 * s, sy + 70 * s), (g1[0] - d * 12 * s, g1[1] - 34 * s))                   # reel to the grass, a slack drop
        c2 = ((g1[0] + d * 50 * s, gy + 12 * s), (g1[0] + d * 54 * s, gy - 25 * s))                  # the curl, out
        c2b = ((g1[0] - d * 8 * s, gy - 9 * s), (g1[0] + d * 40 * s, gy + 9 * s))                    # the curl, back and on
        c3 = ((g2[0] + span * 0.50, gy + 3 * s), (bx - span * 0.10, by + (gy - by) * 0.50))          # low along the grass, then up to the branch
        pts = (cub((sx, sy), c1[0], c1[1], g1, 8) + cub(g1, c2[0], c2[1], ga, 5)[1:] + cub(ga, c2b[0], c2b[1], g2, 5)[1:]
               + cub(g2, c3[0], c3[1], (bx, by), 18)[1:])
        dd = (f"M {D.P(sx, sy)} C {D.P(*c1[0])} {D.P(*c1[1])} {D.P(*g1)} C {D.P(*c2[0])} {D.P(*c2[1])} {D.P(*ga)} "
              f"C {D.P(*c2b[0])} {D.P(*c2b[1])} {D.P(*g2)} C {D.P(*c3[0])} {D.P(*c3[1])} {D.P(bx, by)}")
        bb = (min(q[0] for q in pts) - 3, min(q[1] for q in pts) - 3, max(q[0] for q in pts) + 3, max(q[1] for q in pts) + 3)
        low = cub(g2, c3[0], c3[1], (bx, by), 18)[6]     # (a third of the way up: the stretch from the curl to here runs along the grass)
        return pts, dd, bb, [((sx, sy), g1), (g1, low), (low, (bx, by))]

    # v0.58 (KITEREEL): the pose the child is cast in, by the switch's value
    KITEREEL58_POSE = {"B": "kite_lost", "C": "kite_dropped"}
    # (C) the reel on the grass, in units of the size at the child's depth: the flanges' radius and width, the spool's radius and half length,
    # the handle's radius and length (fly_kite's reel in a child's hand, seen from the side)
    KITEREEL58_REEL = dict(fr=9.5, fw=4.6, sr=5.4, sl=6.3, hr=2.3, hl=11.0, ahead=8.0)      # (ahead: the spool's middle ahead of the anchor)

    def _reel58(self, p, d):
        """v0.58 (KITEREEL "C"): the reel lying on the grass ahead of the child's feet, at the pose's anchor string_end: on its two flanges,
        its axis level, the handle toward the child and the spool toward the tree (d: +1 when the tree is to the right). Returns its svg,
        its box and the point on the spool where the line leaves it."""
        q = self.KITEREEL58_REEL
        s = sz(p.Y)
        cx = p.anchor("string_end")[0] + d * q["ahead"] * s
        yb = p.Y - 1 * s
        ya = yb - q["fr"] * s
        x0, x1 = cx - d * q["sl"] * s, cx + d * q["sl"] * s          # the spool's two ends
        xh = x0 - d * (q["fw"] + q["hl"]) * s                        # the handle's free end
        ow = 2.0

        def bar(xa, xb, r, col, rx):
            return D.rect(min(xa, xb), ya - r * s, abs(xb - xa), 2 * r * s, col, rx * s, ow)
        svg = (bar(xh, x0 - d * q["fw"] * s, q["hr"], C["brown"], 2.0) + bar(x0, x1, q["sr"], C["cream"], 0.0)
               + bar(x0 - d * q["fw"] * s, x0, q["fr"], C["red"], 1.4) + bar(x1, x1 + d * q["fw"] * s, q["fr"], C["red"], 1.4))
        xs = (xh, x1 + d * q["fw"] * s)
        return svg, (min(xs) - 2, ya - q["fr"] * s - 2, max(xs) + 2, yb + 2), (cx, ya - q["sr"] * s)

    def _slack58(self, p, bx, by, tree_base):
        """v0.58 (the switch KITEREEL; vision/flaws_v057.md R2 and O6). v0.57's line dropped from a reel held up in front of the chest, as a
        child holds it who is flying a kite ("though the girl still holds her reel up as if flying it"). "B": the child stands in kite_lost, the reel
        hanging in the lowered near hand, and the line falls the short way from the reel to the grass a step ahead of the feet. "C": in
        kite_dropped, the near hand open and empty, and the line starts on the spool of a reel that lies on the grass under that hand
        (_reel58, drawn by place()). From where the line meets the grass (g1) the curl and the rise to the branch are _slack57's own.
        Returns what _slack57 returns."""
        sx, sy = p.anchor("string_end")
        s = sz(p.Y)
        d = 1 if bx >= sx else -1
        gy = p.Y - 2 * s

        def cub(a, b, c, e, n):
            return [((1 - u) ** 3 * a[0] + 3 * (1 - u) ** 2 * u * b[0] + 3 * (1 - u) * u * u * c[0] + u ** 3 * e[0],
                     (1 - u) ** 3 * a[1] + 3 * (1 - u) ** 2 * u * b[1] + 3 * (1 - u) * u * u * c[1] + u ** 3 * e[1]) for u in (k / n for k in range(n + 1))]
        if SCN.sw58("KITEREEL") == "C":
            sx, sy = self._reel58(p, d)[2]
            g1 = (sx + d * 30 * s, gy)                       # where the line from the spool meets the grass
            c1 = ((sx + d * 6 * s, sy - 9 * s), (g1[0] - d * 13 * s, gy - 1 * s))                    # off the spool, over its flange, down to the grass
        else:
            h = max(8 * s, gy - sy)                          # the reel's height over the grass
            g1 = (sx + d * 30 * s, gy)                       # where the line from the reel meets the grass, a step in front of the child
            c1 = ((sx + d * 5 * s, sy + 0.66 * h), (g1[0] - d * 13 * s, gy - 0.02 * h))              # down from the reel, clear of the toes, then out along the grass
        ga = (g1[0] + d * 24 * s, gy - 16 * s)           # the top of a loose curl of slack on the grass
        g2 = (g1[0] + d * 86 * s, gy - 1 * s)            # where the line leaves the curl, still on the grass
        span = bx - g2[0]
        c2 = ((g1[0] + d * 50 * s, gy + 12 * s), (g1[0] + d * 54 * s, gy - 25 * s))                  # the curl, out
        c2b = ((g1[0] - d * 8 * s, gy - 9 * s), (g1[0] + d * 40 * s, gy + 9 * s))                    # the curl, back and on
        if SCN.sw68("KITELOOP") != "O":
            # v0.68 (KITELOOP; vision/flaws_v067.md R8: "The kite string loops on the grass near her feet", the line "lies in a loop on the
            # ground", called odd in 3 pictures of 5, v0.67's 24, 28, 38). "B": no curl; from where it meets the grass (g1) the line lies along
            # the grass, as slack as before, to where it leaves the grass (g2) and rises to the branch as before. "O": v0.67's curl
            ga = (g1[0] + d * 43 * s, gy + 1 * s)
            c2 = ((g1[0] + d * 14 * s, gy + 1 * s), (g1[0] + d * 29 * s, gy + 2 * s))
            c2b = ((g1[0] + d * 57 * s, gy), (g1[0] + d * 72 * s, gy - 1 * s))
        c3 =((g2[0] + span * 0.50, gy + 3 * s), (bx - span * 0.10, by + (gy - by) * 0.50))          # low along the grass, then up to the branch
        pts = (cub((sx, sy), c1[0], c1[1], g1, 8) + cub(g1, c2[0], c2[1], ga, 5)[1:] + cub(ga, c2b[0], c2b[1], g2, 5)[1:]
               + cub(g2, c3[0], c3[1], (bx, by), 18)[1:])
        dd = (f"M {D.P(sx, sy)} C {D.P(*c1[0])} {D.P(*c1[1])} {D.P(*g1)} C {D.P(*c2[0])} {D.P(*c2[1])} {D.P(*ga)} "
              f"C {D.P(*c2b[0])} {D.P(*c2b[1])} {D.P(*g2)} C {D.P(*c3[0])} {D.P(*c3[1])} {D.P(bx, by)}")
        bb = (min(q[0] for q in pts) - 3, min(q[1] for q in pts) - 3, max(q[0] for q in pts) + 3, max(q[1] for q in pts) + 3)
        low = cub(g2, c3[0], c3[1], (bx, by), 18)[6]     # (a third of the way up: the stretch from the curl to here runs along the grass)
        return pts, dd, bb, [((sx, sy), g1), (g1, low), (low, (bx, by))]

    def draw_thing(self, x, y):
        if SCN.sw56("KITE") != "O":
            return self._draw56(x, y)
        if SCN.PLACEMENT_REV >= 9:
            # revision 9: tipped askew with a clump of leaves over its top corner and the tail hanging limp,
            # so it is caught in the branches (drawn whole in front of the canopy it read as "flying there or
            # caught")
            k = self.k3(1.1, 0.85, 0.68)
            ksvg, info = D.kite(x, y, k, C["purple"], rot=-52)
            a = math.radians(-52)
            tx, ty = x + 50 * k * math.sin(a), y - 50 * k * math.cos(a)        # the kite's top point
            # a twig across the kite, from the canopy to its top corner, and a second clump over its lower
            # corner, so it sits inside the branches (one clump on the top corner still read "flying in front
            # of the tree, or caught")
            lx, ly = x + (-34 * math.cos(a)) * k, y + (-34 * math.sin(a)) * k         # the kite's left corner
            if SCN.PLACEMENT_REV >= 11:
                # (revision 11: the twig starts in the clump over the kite's corner, not out on the open crown, where
                # it showed in bits between the clumps)
                ksvg += D.stroke(D.poly_d([(lx - 10 * k, ly + 8 * k), (x - 4 * k, y + 2 * k), (tx + 4 * k, ty + 6 * k)]), C["wood"], 6 * k)
            else:
                ksvg += D.stroke(D.poly_d([(lx - 30 * k, ly + 26 * k), (x - 4 * k, y + 2 * k), (tx + 4 * k, ty + 6 * k)]), C["wood"], 6 * k)
            if SCN.PLACEMENT_REV >= 11:
                # revision 11: the same clumps of leaves, but drawn as the crown itself: its own green, no outline
                # where they lie on the crown, an outline only where they cross the kite or the twig, and nothing
                # outside the crown (outlined all round, the clumps "look pasted on top" of the kite; sprays of
                # small leaves read as "spiky scribbles or starbursts"; a kite hung from the crown's rim, half behind
                # it, read as "flying just beside or behind the tree")
                T_ = self.sc.S.anchors["tree"]
                lobes = [[(tx - 8 * k, ty - 4 * k, 26 * k), (tx + 20 * k, ty + 10 * k, 20 * k), (tx - 26 * k, ty + 16 * k, 17 * k)],
                         [(lx - 10 * k, ly + 8 * k, 19 * k), (lx - 30 * k, ly + 26 * k, 16 * k)]]
                ksvg += _leaf_clusters(T_, lobes, "kc%d%d" % (abs(int(x)), abs(int(y))))
            else:
                ksvg += D.blob([(tx - 8 * k, ty - 4 * k, 26 * k), (tx + 20 * k, ty + 10 * k, 20 * k), (tx - 26 * k, ty + 16 * k, 17 * k)], C["grass_dark"])
                ksvg += D.blob([(lx - 10 * k, ly + 8 * k, 19 * k), (lx - 30 * k, ly + 26 * k, 16 * k)], C["grass_dark"])
            self.bridle = info["bridle"]
            return ksvg, info["bbox"]
        ksvg, info = D.kite(x, y, self.k3(1.1, 0.85, 0.68), C["purple"], rot=-28)
        self.bridle = info["bridle"]
        return ksvg, info["bbox"]

    def place(self):
        sc = self.sc
        T_ = sc.S.anchors["tree"]
        slots = list(T_["slots"][:3])
        if SCN.PLACEMENT_REV >= 9:
            # revision 9: the kite and its leaves clear of the house (a kite on the canopy's edge was half hidden
            # behind the roof, its leaves drawn over the wall)
            def off_house(q):
                b = self.draw_thing(*q)[1]
                return sc.setting_clear((b[0] - 34, b[1] - 34, b[2] + 34, b[3] + 20), only=("house",))
            slots = [q for q in slots if off_house(q)] or slots
        x, y = sc.rng.choice(slots)
        kite56 = SCN.sw56("KITE") != "O"
        if kite56 and abs(x - T_["canopy"][0]) < 0.2 * T_["canopy"][2]:
            # v0.56 (KITE): on a branch out to one side of the trunk, never over the trunk's top (the draw is kept)
            side_ = [q for q in slots if abs(q[0] - T_["canopy"][0]) >= 0.2 * T_["canopy"][2]]
            if side_:
                x, y = side_[0]
        svg, bb = self.draw_thing(x, y)
        tree_base = T_["bbox"][3]
        ep = sc.eid("kitekid")
        cands = self.stand_spots(x_range=(x - 520, x + 520), y_range=(tree_base + 10, 990), n=150)
        cands = [c for c in cands if abs(c[0] - x) > 160]
        cands.sort(key=lambda q: abs(abs(q[0] - x) - 330))
        bx, by = self.bridle
        slack57 = SCN.sw57("KITESLACK") != "O"

        def string_clear(p):
            """Revision 9: the slack string passes clear of everyone else (a string run past a man hanging
            out the washing seemed to be his)."""
            if SCN.PLACEMENT_REV < 9:
                return True
            sx, sy = p.anchor("string_end")
            cx_, cy_ = (sx + bx) / 2, max(sy, by) + 60
            pts = [((1 - t) ** 2 * sx + 2 * (1 - t) * t * cx_ + t * t * bx, (1 - t) ** 2 * sy + 2 * (1 - t) * t * cy_ + t * t * by) for t in (k / 24 for k in range(2, 23))]
            if slack57:
                # v0.57 (KITESLACK): the line on the grass: its own path, clear of everybody else and of the child's own feet's far side
                pts = self._slack57(p, bx, by, tree_base)[0][3:-2]
                if SCN.sw58("KITEREEL") == "C" and not sc.fits(self._reel58(p, 1 if bx >= sx else -1)[1], limit=0.02):
                    return False        # v0.58 (KITEREEL "C"): the reel lies on open grass
                if any(q is not p and q.bbox()[0] - 12 <= px <= q.bbox()[2] + 12 and q.bbox()[1] - 12 <= py <= q.bbox()[3] + 12
                       for q in sc.assets.values() for px, py in pts):
                    return False
                if not all(sc.fits((px - 5, py - 5, px + 5, py + 5), limit=0.02) for px, py in pts[4:-8:3]):
                    return False
            elif any(q.bbox()[0] - 12 <= px <= q.bbox()[2] + 12 and q.bbox()[1] - 12 <= py <= q.bbox()[3] + 12
                   for q in sc.assets.values() for px, py in pts):
                return False
            # (revision 12: nor between a stalking cat and its bird)
            if SCN.PLACEMENT_REV >= 12 and any(z[0] <= px <= z[2] and z[1] <= py <= z[3] for px, py in pts for z in getattr(sc, "stalk_spans", [])):
                return False
            # and clear of standing structures, short of the canopy (a string run past a clothesline post seemed
            # to pass through it)
            return all(sc.setting_clear((px - 14, py - 14, px + 14, py + 14), only=KITE_STRUCT9) for px, py in pts[:-4])
        p = sc.try_put(ep, self.vp, cands, want_face=self.face_to(x),
                       accept=lambda p: not any(seg_cross(p.anchor("string_end"), (bx, by), a, b) for a, b in getattr(sc, "strings", [])) and string_clear(p))
        if not p:
            return False
        eo = sc.svg(sc.eid("kiteintree"), "Kite caught in the tree", svg, tree_base + 0.5, bb, "scored")
        if SCN.sw89("BOWER") != "O" and getattr(self, "mask89", None):
            sc.svgs[eo]["mask_svg"] = self.mask89          # v0.89 (BOWER)
        if kite56:
            # v0.56 (KITE): the limb the kite lies on, from the trunk to its tip beyond the kite's tail end (as the fish's, revision 28)
            lsvg, lbb = _limb_to(T_, *self.limb_end, tip=True)
            if SCN.sw62("BOUGH") != "O":
                lsvg, lbb = self.bough62          # v0.62 (BOUGH; _draw56): the branch, and no lighter clumps (the ids that follow stay as they were)
            sc.svg(sc.eid("limb"), "Limb of the tree", lsvg, tree_base + 0.2, lbb, "background")
        if SCN.PLACEMENT_REV >= 11:
            # revision 11: leaf clusters of the same kind spread over the crown
            tex = _crown_texture(T_, bb, self.k3(1.1, 0.85, 0.68))
            if tex and SCN.sw62("BOUGH") != "O":
                sc.eid("crownleaves")
            elif tex:
                sc.svg(sc.eid("crownleaves"), "Leaves on the tree", _leaf_clusters(T_, tex, "ct%d" % abs(int(x))), tree_base + 0.3, T_["bbox"], "background")
        sx, sy = p.anchor("string_end")
        if slack57:
            pts57, d57, bb57, segs57 = self._slack57(p, bx, by, tree_base)
            sc.strings = getattr(sc, "strings", []) + segs57
            string = f'<path d="{d57}" fill="none" stroke="{D.OUT}" stroke-width="2.4" stroke-linecap="round"/>'
            if SCN.sw58("KITEREEL") == "C":
                # v0.58 (KITEREEL "C"): the reel on the grass is drawn with the line that starts on it, as one element
                rsvg58, rbb58, _ = self._reel58(p, 1 if bx >= sx else -1)
                string = rsvg58 + string
                bb57 = (min(bb57[0], rbb58[0]), min(bb57[1], rbb58[1]), max(bb57[2], rbb58[2]), max(bb57[3], rbb58[3]))
            es = sc.svg(sc.eid("kitestring"), "Kite string", string, p.Y + 0.5, bb57, "scored")
            g1_, g2_ = segs57[1]
            sc.airzones.append((min(g1_[0], g2_[0]) - 8, min(g1_[1], g2_[1]) - 26, max(g1_[0], g2_[0]) + 8, max(g1_[1], g2_[1]) + 12))      # (nobody steps on the line later)
        else:
            sc.strings = getattr(sc, "strings", []) + [((sx, sy), (bx, by))]
        if slack57:
            pass
        elif SCN.PLACEMENT_REV >= 9:
            # revision 9: the string hangs slack, sagging below the straight line (a taut string said flying)
            cy_ = max(sy, by) + 60
            string = f'<path d="M {D.P(sx, sy)} Q {D.P((sx + bx) / 2, cy_)} {D.P(bx, by)}" fill="none" stroke="{D.OUT}" stroke-width="2.4"/>'
            es = sc.svg(sc.eid("kitestring"), "Kite string", string, p.Y + 0.5, (min(sx, bx), min(sy, by), max(sx, bx), max(sy, by) + 32), "scored")
        else:
            string = f'<path d="M {D.P(sx, sy)} Q {D.P((sx + bx) / 2, min(sy, by) - 40)} {D.P(bx, by)}" fill="none" stroke="{D.OUT}" stroke-width="2.4"/>'
            es = sc.svg(sc.eid("kitestring"), "Kite string", string, p.Y + 0.5, (min(sx, bx), min(sy, by) - 40, max(sx, bx), max(sy, by)), "scored")
        self.act(self.p, "holding a kite string", ["holding a kite", "flying a kite", "pulling the string", "sad", "upset"], "kite", [ep, es])
        self.ent("A kite is caught in the tree", ["kite in the tree", "kite", "kite stuck"], "kite", [eo])
        self.inf("The kite got stuck in the tree", ["the kite is stuck in the tree", "the kite got caught", "they can't get the kite down", "the kite is tangled in the branches"],
                 "stuck", 1, cues=[eo, es, ep], effect=[eo])
        return True


KITE_STRUCT9 = ("lamp", "stall", "clothesline", "laundry", "swing", "swing_seat", "slide", "seesaw", "feeder", "hose_reel", "bench", "house")


class IceCreamDrop(T):
    id = "ice_cream_drop"
    kind = "inference"
    settings = ("park", "street", "playground")
    # revision 18: no other ice cream eaten and no runner in the picture (the jogger "could have bumped the child and
    # knocked the ice cream off")
    exclusive = ("drop_vs_eat", "drop_vs_run", "drop_vs_bench_eat") if SCN.PLACEMENT_REV >= 18 else ()
    units, content = 1, 3

    def bind(self):
        sc = self.sc
        self.p = sc.person(KIDS)
        if SCN.PLACEMENT_REV >= 8:
            # revision 8: the empty cone held out and tipped toward the viewer, the other hand to the face,
            # the head bent to the scoop on the ground (a cone held to the mouth read as being eaten, and
            # nobody could tell it was empty); the brown dog (the white dog's head merged with the scoop)
            self.d = sc.animal(["dog"], prefer=("animal.dog_01",))
            self.vp = sc.need(self.p, "cone_dropped", "sad", 45)
        else:
            self.d = sc.animal(["dog"])
            self.vp = sc.need(self.p, "hold_cone", sc.rng.choice(["sad", "scared", "worried"]), 45)
        self.vd = sc.need(self.d, "sniff", sc.rng.choice(["happy", "neutral"]), animal_yaw(sc, self.id))

    def place(self):
        if SCN.PLACEMENT_REV >= 8:
            return self.place8()
        sc = self.sc
        ep, ed = sc.eid("conekid"), sc.eid("lickdog")
        for X, Y in self.stand_spots(n=120):
            p = sc.placed(self.vp, X, Y, sc.rng.random() < 0.5, eid=ep)
            if not sc.fits(p.bbox()):
                continue
            s = sz(Y)
            side = sc.rng.choice([1, -1])
            sx, sy = X + side * 95 * s, Y + 22 * s
            if not sc.S.walkable(sx, sy):
                continue
            splat, sbb = D.dropped_scoop(sx, sy, s * self.k3(1.5, 1.15, 0.95))
            # the dog's mouth goes to the splat
            d = sc.placed(self.vd, 0, 0, sc.mirror_for(self.vd, -side), eid=ed)
            d.X, d.Y = sx, sy - 2
            mx, my = d.anchor("mouth")
            # the muzzle reaches the far edge of the splat, so most of the ice cream stays in view
            # (revision 2: measured from the splat's own size, which shrinks on harder pictures)
            reach = 24 * s if SCN.PLACEMENT_REV < 2 else (sbb[2] - sbb[0]) / 2 - (4 * s if SCN.PLACEMENT_REV < 4 else -3 * s)
            d.X += sx + side * reach - mx
            d.set_depth(sy - 2)
            if not sc.S.walkable(d.X, d.Y) or not sc.fits(d.bbox(), limit=0.15):
                continue
            sc.assets[ep], sc.assets[ed] = p, d
            es = sc.svg(sc.eid("splat"), "Ice cream on the ground", splat, sy - 3, sbb, "scored")
            n = sc.name(self.p)
            dn = sc.name(self.d)
            self.act(self.p, "holding an empty cone, looking upset", ["holding an empty cone", "crying", "sad", "upset", "empty cone"], "cone", [ep])
            self.ent("Ice cream is lying on the ground", ["ice cream on the ground", "dropped ice cream", "ice cream fell", "ice cream"], "ice cream", [es])
            it = self.ent(f"A {dn} is licking the ice cream", [f"{dn} eating the ice cream", f"{dn} licking it", f"{dn} sniffing the ice cream"], dn, [ed], animate=True)
            it["type"] = "action"
            self.inf(f"The {n} dropped the ice cream", [f"the {n} dropped the ice cream", "the ice cream fell off the cone", "dropped it", "lost the ice cream"],
                     "dropped", 1, cues=[es, ep, ed], effect=[es])
            return True
        return False


def _ice_cream_place8(self):
    """Revision 8: the scoop lies on the ground right under the empty cone, clear of the feet, and the
    dog comes at it from the far side."""
    sc = self.sc
    ep, ed = sc.eid("conekid"), sc.eid("lickdog")
    # revision 50 (DROPFRONT): not in the back of the ground, where the scoop on the ground is small (far back in a street it was
    # "far back and small", v0.55 picture 15)
    for X, Y in (self.stand_spots(y_range=(sc.S.horizon + 120, 975), n=150) if SCN.sw56("DROPFRONT") != "O" else self.stand_spots(n=150)):
        p = sc.placed(self.vp, X, Y, sc.rng.random() < 0.5, eid=ep)
        if not sc.fits(p.bbox()) or not p.has_anchor("cone_top"):
            continue
        s = sz(Y)
        cx, _ = p.anchor("cone_top")
        side = 1 if cx >= X else -1
        k = s * self.k3(1.5, 1.15, 0.95)
        # revision 12: a smaller scoop in the same puddle (full size it was "about as big as the dog's head")
        ball = 0.7 if SCN.PLACEMENT_REV >= 12 else 1.0
        # revision 26: a burst splat with no dome ("a pink hat or a pink frisbee with a sprinkled dome", "a flying saucer")
        style = D.SPLAT28 if SCN.PLACEMENT_REV >= 26 else "O"
        _, sbb0 = D.dropped_scoop(0, 0, k, ball=ball, style=style)
        half = (sbb0[2] - sbb0[0]) / 2
        feet = [p.anchor(a)[0] for a in ("foot_L", "foot_R") if p.has_anchor(a)] or [X]
        edge = max(feet) + 10 * s if side > 0 else min(feet) - 10 * s
        sx = max(cx, edge + half) if side > 0 else min(cx, edge - half)
        if abs(sx - cx) > 0.9 * half:   # the cone must still be above the scoop
            if not (SCN.PLACEMENT_REV >= 44 and CONE47 == "B"):
                continue
            # revision 44 (CONE47): the scoop laid by the cone, while its rim stays clear of the near foot
            sx = cx + side * 0.9 * half
            near = max(feet) if side > 0 else min(feet)
            if (sx - side * half - near) * side < CONE47_CLEAR * s:
                continue
        sy = Y + 12 * s
        if not sc.S.walkable(sx, sy):
            continue
        splat, sbb = D.dropped_scoop(sx, sy, k, ball=ball, style=style)
        # the dog's nose meets the far side of the scoop (its head over the scoop merged with it)
        d = sc.placed(self.vd, sx, sy - 2, sc.mirror_for(self.vd, -side), eid=ed)
        db = d.bbox()
        d.X += sx + side * 14 * k - (db[0] if side > 0 else db[2])
        if SCN.PLACEMENT_REV >= 26 and d.has_anchor("mouth"):
            # revision 26: the mouth right over the flat splat (with the dome gone, "its nose hangs just above and behind the splat", "a little way from the splat")
            mx, my = d.anchor("mouth")
            d.X += sx + side * 26 * k - mx
            d.Y += max(0.0, min(16 * k, sy - 2 * k - my))
            d.set_depth(d.Y)
        if not sc.S.walkable(d.X, d.Y) or not sc.fits(d.bbox(), limit=0.15):
            continue
        if not sc.fits(sbb, limit=0.05, ignore=()):
            continue
        if SCN.PLACEMENT_REV >= 9:
            # revision 9: the child, the scoop and the dog stand apart from everyone else, and stay so (a man
            # sweeping right behind the dog could be sweeping up the ice cream; a wheelbarrow against its tail)
            bs = [p.bbox(), d.bbox(), sbb]
            grp = (min(b[0] for b in bs) - 50 * s, min(b[1] for b in bs), max(b[2] for b in bs) + 50 * s, max(b[3] for b in bs) + 12 * s)
            if any(sc.overlap(grp, q.bbox()) > 0 for q in sc.assets.values()) or \
                    any(sc.overlap(grp, e["bbox"]) > 0 for e in sc.svgs.values() if e.get("bbox") and e["role"] in ("scored", "filler")):
                continue
            sc.groundzones.append(grp)
        sc.assets[ep], sc.assets[ed] = p, d
        es = sc.svg(sc.eid("splat"), "Ice cream on the ground", splat, sy - 3, sbb, "scored")
        n = sc.name(self.p)
        dn = sc.name(self.d)
        self.act(self.p, "holding an empty cone, looking down at the ice cream on the ground, upset",
                 ["holding an empty cone", "looking at the dropped ice cream", "sad", "upset", "empty cone", "crying"], "cone", [ep])
        self.ent("Ice cream is lying on the ground", ["ice cream on the ground", "dropped ice cream", "ice cream fell", "ice cream", "scoop on the ground"], "ice cream", [es])
        it = self.ent(f"A {dn} is licking the ice cream", [f"{dn} eating the ice cream", f"{dn} licking it", f"{dn} sniffing the ice cream"], dn, [ed], animate=True)
        it["type"] = "action"
        self.inf(f"The {n} dropped the ice cream", [f"the {n} dropped the ice cream", "the ice cream fell off the cone", "dropped it", "lost the ice cream"],
                 "dropped", 1, cues=[es, ep, ed], effect=[es])
        return True
    return False


IceCreamDrop.place8 = _ice_cream_place8


# TRIP48 "B" (revision 45; vision/flaws_v047.md R1 and bench rounds 1 to 3 of v0.48): the walker about to trip has two short motion lines
#   behind the back, as the runner has three (revision 17), and the obstacle stands half a step from the leading toe, 22 to 44 px at full
#   size, where revision 21 had set it a full step off, 45 to 85 px. The template failed two gates on a walker read as going the other way,
#   and in round 1 one reader of four still had "she is actually walking to the right, away from it" of a walker who faces left; a step off,
#   two of the four had "the box is some distance ahead and to the side of her path, so it is unclear whether she is actually heading
#   toward it or will walk past it". (Round 2 tried the obstacle at the toe of a lifted leading foot, the cast's walk "C": the walker was
#   standing, and the foot was resting on the ball.) "O": revision 44's trip
TRIP48 = __import__("os").environ.get("TPDB_TRIP48", "B")


class AboutToTrip(T):
    id = "about_to_trip"
    kind = "inference"
    units, content = 1, 2
    # revision 17: never under the windy hat's gust (an open book beside wind lines read as "a newspaper, a map, or
    # struggling to hold papers in the wind")
    exclusive = ("calm_reader",) if SCN.PLACEMENT_REV >= 17 else ()

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        # revision 7: a bigger book held open with its pages showing (the small book seen edge-on read as a phone)
        self.vp = sc.need(self.p, "walk_read_open" if SCN.PLACEMENT_REV >= 7 else "walk_read", "focused", 90)
        self.obj = sc.rng.choice(["bucket", "ball", "box"])
        if SCN.PLACEMENT_REV >= 27:
            self.obj = TRIP_OBJ29 or {"W": "long_box", "P": "plank"}.get(TRIP29, self.obj)
        if SCN.PLACEMENT_REV >= 4 and self.obj in ("box", "long_box") and "floating_box" in getattr(sc, "picked_ids", ()):
            self.obj = "bucket"     # one box in a picture with a floating box
        if SCN.PLACEMENT_REV >= 27 and self.obj == "long_box" and set(getattr(sc, "picked_ids", ())) & {"carry_box", "sprinkler_package"}:
            self.obj = "bucket"     # (revision 27: and with a carried or a soaked one)
        if SCN.PLACEMENT_REV >= 7 and self.obj == "ball" and set(getattr(sc, "picked_ids", ())) & BALL_EVENTS:
            self.obj = "bucket"     # revision 7: no second ball like the one in another event
        if SCN.PLACEMENT_REV >= 45 and TRIP48 == "B" and self.obj == "ball":
            # revision 45 (TRIP48): no ball in a walker's way (bench round 3, both readers of a ball: "he is about to stumble over it ...
            # or he is deliberately kicking/dribbling it while reading", "she seems about to trip over it or kick it")
            self.obj = "bucket"

    def place(self):
        sc = self.sc
        ep = sc.eid("reader")
        for X, Y in self.stand_spots(n=150):
            if SCN.PLACEMENT_REV >= 17 and Y < 650:
                continue    # revision 17: not at the far back, where the obstacle in her path "has no obvious owner or purpose"
            want = 1 if X < 800 else -1
            p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, want), eid=ep)
            if not sc.fits(p.bbox()):
                continue
            if SCN.PLACEMENT_REV >= 44 and TRIP47 in ("B", "C"):
                # revision 44 (templates.TRIP47): nothing upright behind the walker's back for him to seem headed to
                pb_ = p.bbox()
                w_ = pb_[2] - pb_[0]
                back = (pb_[0] - w_, pb_[1], X, pb_[3]) if want > 0 else (X, pb_[1], pb_[2] + w_, pb_[3])
                if not sc.setting_clear(back, only=TRIP47_POSTS):
                    continue
            # revision 8: away from the clothesline (between its posts the open book read as laundry)
            if SCN.PLACEMENT_REV >= 8 and not sc.clear_of_setting(p.bbox(), ("clothesline", "laundry"), 40):
                continue
            s = sz(Y)
            ox, oy = X + want * sc.rng.uniform(*self.k3((80, 100), (95, 130), (150, 200))) * s, Y + 4
            if SCN.PLACEMENT_REV >= 13:
                # revision 13: the obstacle stands squarely on the line of the leading foot (a few pixels in front of the
                # walker's line read as "slightly to one side": "he may walk into it, or he may just pass it")
                feet = [p.anchor(k) for k in ("foot_L", "foot_R") if p.has_anchor(k)]
                if feet:
                    # (never behind the walker's own ground line, which kept it off the walkable ground at the back)
                    oy = max(Y, max(feet, key=lambda q: q[0] * want)[1])
                    if SCN.PLACEMENT_REV >= 27 and TRIP29 == "L":
                        oy += 26 * s
            col = sc.rng.choice([C["blue"], C["red"]]) if self.obj == "bucket" else None
            gap = sc.rng.uniform(45, 85) * s if SCN.PLACEMENT_REV >= 21 else 0.0
            if SCN.PLACEMENT_REV >= 45 and TRIP48 == "B":
                gap = sc.rng.uniform(22, 44) * s        # revision 45 (TRIP48): half a step from the leading toe
            if SCN.PLACEMENT_REV >= 27 and self.obj == "long_box":
                gap = sc.rng.uniform(30, 52) * s

            def draw_obj(ox):
                if self.obj == "bucket":
                    svg, bb = D.bucket(ox, oy, s * 0.95, col)
                    return svg, bb, "a bucket", ["bucket", "pail"], "bucket"
                if self.obj == "ball":
                    r = 24 * s
                    # (revision 25: with a shadow: "there is no shadow under it ... it looks slightly as if it is floating")
                    sh = D.shadow(ox, oy, 2 * r) if SCN.PLACEMENT_REV >= 25 else ""
                    return sh + D.ball(ox, oy - r, r, C["red"]), (ox - r, oy - 2 * r, ox + r, oy), "a ball", ["ball", "a ball on the ground"], "ball"
                if self.obj == "long_box":
                    # (v0.57, switch GREYCOL: the box in a darker wood, draw.BOX57, so that it stands off from a lawn in grey)
                    svg, bb = D.long_box(ox, oy, s, w=TRIP_W30 if SCN.PLACEMENT_REV >= 28 else 72, h=38, dx=14, dy=40,
                                         **({"cols": D.BOX57} if SCN.sw57("GREYCOL") != "O" else {}))
                    return svg, bb, "a box", ["box", "crate", "a box in the way"], "box"
                if self.obj == "plank":
                    svg, bb = D.long_box(ox, oy, s, w=30, h=8, dx=24, dy=100, grain=True)
                    return svg, bb, "a plank", ["plank", "board", "a piece of wood", "a plank in the way"], "box"
                svg, bb = D.crate(ox, oy, s * 0.7)
                return svg, bb, "a box", ["box", "crate", "a box in the way"], "box"
            svg, bb, label, acc, key = draw_obj(ox)
            if SCN.PLACEMENT_REV >= 21:
                # revision 21: the obstacle a full step ahead of the leading toe, squarely on her line (25 px ahead of it, the box
                # lay "to the side of / slightly ahead of" her: "she might trip over it, or ... simply walk past it")
                feet = [p.anchor(k) for k in ("foot_L", "foot_R") if p.has_anchor(k)]
                toe = max((q[0] for q in feet), key=lambda v: v * want) if feet else (p.bbox()[2] if want > 0 else p.bbox()[0])
                near = bb[0] if want > 0 else bb[2]
                ox += toe + want * gap - near
                svg, bb, label, acc, key = draw_obj(ox)
            if not sc.S.walkable(ox, oy):
                continue
            if not sc.fits(bb, limit=0.05):
                continue
            # revision 8: the obstacle clear of the clothesline too (a bucket by its post went with the washing)
            if SCN.PLACEMENT_REV >= 8 and not sc.clear_of_setting(bb, ("clothesline", "laundry"), 30):
                continue
            if SCN.PLACEMENT_REV >= 7:
                # revision 7: the obstacle stands alone in the walker's path: nothing else scored around
                # it or between it and the walker (a box beside another person was not linked to the walker)
                zone = (bb[0] - 60 * s, bb[1] - 40 * s, bb[2] + 60 * s, bb[3] + 20 * s)
                lane = (min(X, ox), Y - 50 * s, max(X, ox), Y + 12 * s)
                if any(sc.overlap(b, z) > 0 for _, b, _ in sc.scored_boxes(ignore=(ep,)) for z in (zone, lane)):
                    continue
                # and in front of no bench, stall or other structure (a box drawn over a bench's back read as on the bench)
                if not sc.air_clear((bb[0] - 10, bb[1], bb[2] + 10, bb[3] + 26)):
                    continue
            if SCN.PLACEMENT_REV >= 44 and TRIP47 == "C":
                # revision 44 (templates.TRIP47 "C"): and nothing upright ahead of him, to a body's width past the obstacle
                pb_ = p.bbox()
                w_ = pb_[2] - pb_[0]
                ahead = (X, pb_[1], bb[2] + w_, pb_[3]) if want > 0 else (bb[0] - w_, pb_[1], X, pb_[3])
                if not sc.setting_clear(ahead, only=TRIP47_POSTS):
                    continue
            beyond = None
            if SCN.PLACEMENT_REV >= 20:
                # revision 20: and nothing else on the ground further along her way, now or later (past the bucket, readers
                # had a reading walker "step on the sleeping cat" or "trip over the bicycle" too)
                far = bb[2] if want > 0 else bb[0]
                x0_, x1_ = sorted((far, far + want * (TRIP_LANE30 if SCN.PLACEMENT_REV >= 28 else 380) * s))
                beyond = (max(0.0, x0_), Y - 110 * s, min(float(D.W), x1_), Y + 40 * s)
                if any(sc.overlap(b, beyond) > 0 for _, b, _ in sc.scored_boxes(ignore=(ep,))):
                    continue
                if not sc.setting_clear(beyond, only=sc.LANE_STRUCT):
                    continue
            if SCN.PLACEMENT_REV >= 41 and TRIP43 == "B":
                # revision 41: no reading dog near the walker or the box (templates.TRIP43), and none placed there later
                pb_ = p.bbox()
                z43 = (min(pb_[0], bb[0]) - 380 * s, min(pb_[1], bb[1]) - 60 * s, max(pb_[2], bb[2]) + 380 * s, max(pb_[3], bb[3]) + 150 * s)
                if any(sc.overlap(z43, q.bbox()) > 0 for k_, q in sc.assets.items() if k_.startswith("readingdog")):
                    continue
                sc.trip_zone43 = z43
            lines48 = None
            if SCN.PLACEMENT_REV >= 45 and TRIP48 == "B":
                # revision 45 (TRIP48): two short motion lines behind the walker's back, clear of everything
                lsvg, lbb = Run.speed_lines(p, want, rows=((0.36, 26, 8), (0.52, 34, 9)))
                if not sc.fits(lbb, limit=0.03, ignore=(ep,)) or not sc.air_clear(lbb, 6) or not sc.setting_clear(lbb, only=("pond", "stall")):
                    continue
                lines48 = (lsvg, lbb)
            sc.assets[ep] = p
            if lines48 is not None:
                sc.airzones.append(lines48[1])
                sc.svg(sc.eid("steplines"), "Motion lines behind the walker", lines48[0], p.Y + 1, lines48[1], "setting")
            if beyond is not None:
                sc.lanes.append((beyond, self))
                sc.groundthings.append((bb, self))
            if SCN.PLACEMENT_REV >= 7:
                # and nobody placed later stands beside the obstacle or in the lane (a kicker placed next
                # to the bucket made it hers)
                sc.airzones.append(zone)
                sc.keepout.append(lane)
            eo = sc.svg(sc.eid("obstacle"), f"{label} in the way", svg, oy, bb, "scored")
            n = sc.name(self.p)
            self.act(self.p, "reading while walking", ["reading while walking", "walking and reading",
                                                       f"not looking where {pron(sc, self.p)['is']} going" if SCN.sw56("PRON") != "O" else "not looking where he's going",
                                                       "reading a book"], "reading", [ep])
            self.ent(f"There is {label} on the ground in front of {art(n)} {n}", acc, key, [eo])
            self.inf(f"The {n} is going to trip over {label}", [f"going to trip over the {key}", "going to fall", "will bump into it", "isn't looking where they're going"],
                     "trip", 1, cues=[ep, eo], effect=[eo])
            return True
        return False


BEGNOSE63_GAP = float(__import__("os").environ.get("TPDB_BEGNOSE63_GAP", "14"))      # v0.63 (BEGNOSE): the begging dog's clearance from the bench's end, at scale 1
BEGNOSE63_INTO = 3.0       # (and only a dog whose box reaches more than this many px into the bench's box is moved: v0.62's dogs at 2 px had the nose clear)


class DogBegs(T):
    id = "dog_begs"
    kind = "inference"
    needs = {"*": {"bench"}}
    uses = ("bench",)
    exclusive = ("bench", "bench_front") + (("drop_vs_bench_eat",) if SCN.PLACEMENT_REV >= 18 else ())
    units, content = 1, 2

    def bind(self):
        sc = self.sc
        self.p = sc.person(None)
        self.food = sc.rng.choice(["sit_apple", "sit_ice_cream"])
        if SCN.PLACEMENT_REV >= 7:
            self.food = "sit_ice_cream"     # revision 7: an apple read as a cherry or a clown nose
        self.vp = sc.need(self.p, self.food, sc.rng.choice(["content", "smile", "happy"]), 45)
        self.d = sc.animal(["dog"])
        # revision 7: sitting square with the head tipped up at the food (the upright sit read as rearing up,
        # standing and looking up as just watching)
        # (revision 41: the mouth closed, templates.BEGX43)
        self.vd = sc.need(self.d, "beg" if SCN.PLACEMENT_REV >= 7 else sc.rng.choice(["sit", "look_up"]),
                          "neutral" if (SCN.PLACEMENT_REV >= 41 and BEGX43 == "B") else "happy", animal_yaw(sc, self.id))

    def place(self):
        sc = self.sc
        B = sc.S.anchors["bench"]
        ep, ed = sc.eid("eater"), sc.eid("beggar")
        for frac in (0.35, 0.65):
            p = BenchSit.seat(self, ep, frac)
            if not p:
                continue
            spots = [(side, 40, 0) for side in (1, -1)]
            if SCN.PLACEMENT_REV >= 2:          # a step further out when the bench end is taken
                spots += [(side, 75, 28) for side in (1, -1)]
            if SCN.PLACEMENT_REV >= 4:          # or in front of the bench end, still looking up at the food
                spots += [(side, 20, 60) for side in (1, -1)] + [(side, 110, 50) for side in (1, -1)]
            if SCN.PLACEMENT_REV >= 26:
                # revision 26: only at the end of the bench the eater sits nearest (read in full where the dog is "right beside" the eater: "looking up at the ice cream")
                near = 1 if frac > 0.5 else -1
                spots = [q for q in spots if q[0] == near]
            # v0.63 (the scene's switch BEGNOSE; vision/flaws_v062.md O6: "the dog's nose touches or overlaps the left end of the bench back, so it
            # could look as if it is sniffing the bench", 3 pictures): "B" a dog whose drawing reaches into the bench's box (BEGNOSE63_INTO) is moved
            # out from the bench, along the same line, until that side is BEGNOSE63_GAP units at scale 1 clear of the bench's end. "O": v0.62's places
            nose63 = SCN.sw63("BEGNOSE")
            bb63 = next((e["bbox"] for e in sc.S.elements if e["id"] == "bench" and e.get("bbox")), None)
            for side, dx, dy in spots:
                x = (B["x1"] + dx) if side > 0 else (B["x0"] - dx)
                y = B["front_y"] + dy
                d = sc.placed(self.vd, x, y, sc.mirror_for(self.vd, -side), eid=ed)
                if nose63 != "O" and bb63 is not None:
                    db_, g_ = d.bbox(), BEGNOSE63_GAP * sz(y)
                    into_ = (bb63[2] - db_[0]) if side > 0 else (db_[2] - bb63[0])
                    need_ = (into_ + g_) if into_ > BEGNOSE63_INTO else 0
                    if need_ > 0:
                        x += side * need_
                        d = sc.placed(self.vd, x, y, d.mirror, eid=ed)
                if not sc.fits(d.bbox(), limit=0.12, ignore=(ep,)):
                    continue
                if SCN.PLACEMENT_REV >= 17:
                    # revision 17: the dog clear of the eater's legs (its paws "overlap the woman's legs and the bench
                    # (cramped)")
                    db, pb = d.bbox(), p.bbox()
                    if min(db[2], pb[2]) + 8 > max(db[0], pb[0]) and min(db[3], pb[3]) > max(db[1], pb[1]):
                        continue
                gx = p.anchor("hand_R_grip")
                box = (gx[0] - 70, gx[1] - 80, gx[0] + 70, gx[1] + 50)
                if not sc.gaze_ok(d, box if SCN.PLACEMENT_REV >= 26 else (p.bbox()[0], p.bbox()[1], p.bbox()[2], p.bbox()[3])):
                    continue
                if SCN.PLACEMENT_REV >= 26:
                    # revision 26: nobody else near the dog, now or later: the eater is the nearest person to it (with others by: "could be hers, begging from her bag",
                    # "or be watching the kite, or doing a trick for the boy")
                    db = d.bbox()
                    sd = sz(y)
                    zone = (db[0] - 120 * sd, db[1] - 40 * sd, db[2] + 120 * sd, db[3] + 40 * sd)
                    if any(sc.overlap(zone, q.bbox()) > 0 for k_, q in sc.assets.items() if k_ != ep):
                        continue
                    if SCN.PLACEMENT_REV >= 40 and BEG40 == "B":
                        # revision 40: and no one else with an ice cream in a wider zone, in front of the bench as well (templates.BEG40)
                        zone40 = (db[0] - 380 * sd, db[1] - 120 * sd, db[2] + 380 * sd, db[3] + 260 * sd)
                        if any(sc.overlap(zone40, q.bbox()) > 0 for k_, q in sc.assets.items() if k_ != ep and "ice_cream" in str(q.v)):
                            continue
                        sc.beg_zone40 = zone40
                    sc.airzones.append(zone)
                sc.assets[ed] = d
                n, dn = sc.name(self.p), sc.name(self.d)
                food = "an apple" if self.food == "sit_apple" else "an ice cream"
                self.act(self.p, f"sitting on the bench eating {food}", ["eating", "sitting on the bench", f"eating {food}", "snack"], "eating", [ep])
                if SCN.PLACEMENT_REV >= 7:
                    # revision 7: the begging itself (readers saw the sitting beg as "stretching up on its hind legs to beg")
                    it = self.ent(f"A {dn} is begging beside the bench, looking up at the food", [f"{dn} begging", f"{dn} looking up", f"{dn} sitting up", f"{dn} stretching up toward the food", f"{dn} watching the food"], dn, [ed], animate=True)
                else:
                    it = self.ent(f"A {dn} is sitting by the bench, looking up", [f"{dn} sitting", f"{dn} watching", f"{dn} looking up", f"{dn} waiting"], dn, [ed], animate=True)
                it["type"] = "action"
                self.inf(f"The {dn} wants some of the food", [f"the {dn} is begging", f"the {dn} wants a bite", "wants the food", "hoping for a treat"],
                         "begging", 1, cues=[ed, ep], effect=[ep])
                sc.checks[f"{ed}_looks_at_food"] = True
                return True
            sc.remove(ep)
        return False


def _crosses_path(sc, pts):
    """Revision 13: True if the polyline runs over the setting's path (garden and park paths carry their edges)."""
    from .settings import on_path
    A = sc.S.anchors.get("path")
    if not isinstance(A, dict) or not A.get("edges"):
        return False
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        for k in range(13):
            x, y = ax + (bx - ax) * k / 12, ay + (by - ay) * k / 12
            if y >= A["edges"][0][0] - 5 and on_path(A, x, y, margin=-10):
                return True
    return False


class SprinklerPackage(T):
    id = "sprinkler_package"
    kind = "inference"
    settings = ("garden", "park")
    # v0.15 (revision 13): no sprinkler running under storm clouds (pointed out as odd)
    sky = "clear" if SCN.PLACEMENT_REV >= 13 else None
    exclusive = ("lawn_spray",) if SCN.PLACEMENT_REV >= 16 else ()
    # revision 19: one hose per picture (the sprinkler's hose running off the picture's edge beside a second, blocked one
    # left "unclear water source")
    exclusive += ("hose_reel",) if SCN.PLACEMENT_REV >= 19 else ()
    # revision 27: no second box in the picture, as with the carried one ("the two boxes look similar, so I could not tell whether there is any connection between them")
    exclusive += ("box_prop",) if SCN.PLACEMENT_REV >= 27 else ()
    units, content = 1, 2

    def bind(self):
        pass

    def place(self):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 32 and _windy(sc, self):
            return False        # revision 32: nor a sprinkler in the wind (see WaterFlowers)
        if SCN.sw56("PARCEL") != "O":
            return _sprinkler_place56(self)
        spray56 = SCN.sw56("SPRAY") != "O"      # v0.56 (draw.sprinkler, v56): the arcs with a white core
        for X, Y in self.stand_spots(y_range=(sc.S.horizon + 120, 960), n=80):
            toward = 1 if X < 800 else -1
            s = sz(Y)
            dist = self.k3(170, 250, 340)
            px, py = X + toward * dist * s, Y + 10
            if not sc.S.walkable(px, py):
                continue
            if SCN.PLACEMENT_REV >= 15:
                # revision 15: the longest arc comes down on the box's lid, and the box shows it is soaked (drops drawn
                # above the lid "could be water coming out of the box"); in the park the sprinkler stands on the lawn,
                # never on the path ("an odd thing to find in a park")
                if _crosses_path(sc, [(X - 24 * s, Y), (X + 24 * s, Y)]) or _crosses_path(sc, [(px - 40 * s, py), (px + 46 * s, py)]):
                    continue
                lid = (px + 6 * s, py - 56 * s)
                spr, arcs, sbb = D.sprinkler(X, Y, s * self.k3(1.25, 1.0, 0.85), toward, dist, land=lid, solid=SCN.PLACEMENT_REV >= 17, v56=spray56)
            else:
                spr, arcs, sbb = D.sprinkler(X, Y, s * self.k3(1.25, 1.0, 0.85), toward, dist, solid=SCN.PLACEMENT_REV >= 17)
            pk, pbb = D.package(px, py, s)
            if not (sc.fits(sbb, limit=0.08) and sc.fits(pbb, limit=0.05)):
                continue
            if SCN.PLACEMENT_REV >= 15 and not (sc.clear_of_setting(sbb, ("blanket",), margin=12) and sc.clear_of_setting(pbb, ("blanket",), margin=12)):
                # revision 15: the spray and the box off the picnic blanket (a blanket under the arcs, its corner on the box)
                continue
            if SCN.PLACEMENT_REV >= 4:
                ko = (sbb[0] - 10, sbb[1], sbb[2] + 10, sbb[3] + 8)

                def in_spray(q):
                    b = q.bbox()
                    f0, f1 = b[3] - 0.25 * (b[3] - b[1]), b[3]
                    return min(b[2], ko[2]) > max(b[0], ko[0]) and min(f1, ko[3]) > max(f0, ko[1])
                if any(in_spray(q) for q in sc.assets.values()):
                    continue
            if SCN.PLACEMENT_REV >= 19:
                # revision 19: and nobody already standing in front of the spray or the box (a goat just in front of the
                # arcs read as grazing in it)
                fz = (min(sbb[0], pbb[0]) - 10, min(sbb[1], pbb[1]), max(sbb[2], pbb[2]) + 10, max(sbb[3], pbb[3]) + 14)

                def in_front(q):
                    b = q.bbox()
                    return (q.family.startswith("person.") or q.family.startswith("animal.")) and not q.m["variant"].get("airborne") \
                        and q.Y > Y and min(b[2], fz[2]) > max(b[0], fz[0]) and min(b[3], fz[3]) > max(b[1], fz[1])
                if any(in_front(q) for q in sc.assets.values() if hasattr(q, "family")):
                    continue
            hose = ""
            if SCN.PLACEMENT_REV >= 7:
                # revision 7: a hose from the sprinkler off the nearer side of the picture, away from the
                # spray (a sprinkler with no hose read as odd); nobody may stand on it
                sk = s * self.k3(1.25, 1.0, 0.85)
                edge = -20 if toward > 0 else D.W + 20
                x0 = X - toward * 18 * sk
                n = max(2, int(abs(edge - x0) / 160))
                pts = [(x0, Y - 4 * sk)]
                for i in range(1, 2 * n + 1):
                    t = i / (2 * n)
                    pts.append((x0 + (edge - x0) * t, Y + 6 * sk + (12 * sk if i % 2 else 0) + 10 * sk * t))
                if len(pts) % 2 == 0:
                    pts.append((edge, Y + 16 * sk))
                band = (min(x0, edge), Y - 10 * sk, max(x0, edge), Y + 34 * sk)
                if SCN.PLACEMENT_REV >= 13 and _crosses_path(sc, pts):
                    # revision 13: the hose never runs across a path (a hose across the paving "could trip" someone);
                    # it runs off the bottom of the picture instead, or the sprinkler goes elsewhere
                    # (revision 20: no longer off the bottom, where it rose from the edge "like a stiff pipe": elsewhere)
                    if SCN.PLACEMENT_REV >= 20:
                        continue
                    yb = D.H + 20
                    n = max(2, int((yb - Y) / 120))
                    pts = [(x0, Y - 4 * sk)] + [(x0 - toward * (14 * sk if i % 2 else 0) - toward * 30 * sk * i / n, Y + (yb - Y) * i / n)
                                                 for i in range(1, n + 1)]
                    if _crosses_path(sc, pts):
                        continue
                    band = (min(q[0] for q in pts) - 10 * sk, Y - 10 * sk, max(q[0] for q in pts) + 10 * sk, yb)
                if SCN.sw56("HOSEBED") != "O" and _hose_in_bed56(sc, pts):
                    continue        # v0.56 (HOSEBED): the hose never through a flower bed
                if SCN.sw56("HOSERUN") != "O" and not sc.run_clear50(_hose_boxes56(pts, sk), beds=False):
                    continue        # v0.56 (HOSERUN, scene.run_clear50): nor under a figure that is already there
                feet = lambda q: (q.bbox()[0], q.bbox()[3] - 0.15 * (q.bbox()[3] - q.bbox()[1]), q.bbox()[2], q.bbox()[3])
                if SCN.PLACEMENT_REV >= 20:
                    # revision 20: nor across the legs of anyone in front of it (a begging dog 40 px in front of the hose
                    # was drawn with the hose running under its body, as if standing on it)
                    feet = lambda q: (q.bbox()[0], q.bbox()[3] - 0.4 * (q.bbox()[3] - q.bbox()[1]), q.bbox()[2], q.bbox()[3] + 4)
                if any(sc.overlap(feet(q), band) > 0 for q in sc.assets.values()):
                    continue
                hose = D.hose_path(pts, sk * 0.8)
            es = sc.svg(sc.eid("sprinkler"), "Sprinkler spraying", hose + spr + arcs, Y, sbb, "scored")
            if SCN.PLACEMENT_REV >= 7:
                sc.keepout.append(band)
            if SCN.sw56("HOSERUN") != "O":
                # v0.56 (HOSERUN): and no animal placed later lies down on the hose. The band is tested against the lowest quarter of a
                # figure's box, and a dog lying with the hose behind its shoulders passed (v0.55's picture 57, where the dog was placed
                # after the sprinkler): so the ground just in front of the hose's run is kept as well
                sc.keepout += [(b_[0], b_[1], b_[2], b_[3] + 26) for b_ in _hose_boxes56(pts, sk)]
            if SCN.PLACEMENT_REV >= 4:      # nobody stands on the sprinkler or in its spray
                sc.keepout.append((sbb[0] - 10, sbb[1], sbb[2] + 10, sbb[3] + 8))
            if SCN.PLACEMENT_REV >= 19:
                sc.sprayzones.append(((min(sbb[0], pbb[0]) - 10, min(sbb[1], pbb[1]), max(sbb[2], pbb[2]) + 10, max(sbb[3], pbb[3]) + 14), Y))
            wet = D.wet_marks(px, py, s) if SCN.PLACEMENT_REV >= 15 else D.drops(px, py - 70 * s, s, 3)
            if SCN.PLACEMENT_REV >= 15:
                pbb = (pbb[0] - 18 * s, pbb[1], pbb[2] + 18 * s, pbb[3] + 10 * s)
                ep = sc.svg(sc.eid("package"), "Package on the grass", D.ell(px + 6 * s, py + 2 * s, 53 * s, 9 * s, C["water_light"], D.OW * 0.5) + pk + wet, py, pbb, "scored")
            else:
                ep = sc.svg(sc.eid("package"), "Package on the grass", pk + wet, py, pbb, "scored")
            it = self.ent("A sprinkler is spraying water", ["sprinkler", "water spraying", "sprinkler is on"], "sprinkler", [es])
            it["type"] = "action"
            self.ent("A package is sitting on the grass", ["package", "box", "parcel", "delivery"], "package", [ep])
            self.inf("The package is going to get soaked", ["the package is getting wet", "the box will get wet", "the water will ruin the package", "someone should move the package"],
                     "wet", 1, cues=[es, ep], effect=[ep])
            return True
        return False


def _hose_in_bed56(sc, pts):
    """v0.56 (the switch HOSEBED; vision/flaws_v055.md P4): True if the sprinkler's hose would run through a flower bed, across its soil or
    just in front of it. The bed is drawn over a hose that lies further back, so the hose ran under the flowers and out the other side."""
    el = next((e for e in sc.S.elements if e["id"] == "flowers" and e.get("bbox")), None)
    if el is None:
        return False
    b = el["bbox"]
    k = (b[3] - b[1]) / 136.0
    y0, y1 = b[3] - 78 * k, b[3] + 16
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        for i in range(9):
            x, y = ax + (bx - ax) * i / 8, ay + (by - ay) * i / 8
            if b[0] - 12 <= x <= b[2] + 12 and y0 <= y <= y1:
                return True
    return False


def _hose_boxes56(pts, s):
    """v0.56 (the switch HOSERUN): boxes along the sprinkler's hose as draw.hose_path draws it through pts at scale s, one about every 35
    units, each the hose's width and 10 units high, for scene.run_clear50 (no figure that is already there lies or stands on the hose: a
    sleeping dog placed before the sprinkler lay on its hose in v0.55's picture 57, to all three readers)."""
    hw = (9 * s * 0.8 + 1.6 * D.OW + 10) / 2
    out = []
    for i in range(1, len(pts) - 1, 2):
        a, c, b = pts[i - 1], pts[i], pts[i + 1]
        n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 35) + 1)
        for j in range(n + 1):
            t = j / n
            x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0]
            y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1]
            out.append((x - 18, y - hw, x + 18, y + hw))
    return out


def _sprinkler_place56(self):
    """v0.56 (the switch PARCEL; vision/flaws_v055.md I1): the box is a parcel (draw.parcel56) set down on the path, at its edge, where a
    delivery is left, and the sprinkler stands on the lawn beside the path. The longest arc comes down on the lid's near edge: the water has
    just reached the parcel (drops bouncing off that edge, one drip down the near third of its front, a small puddle at its near foot), and the
    rest of it is still dry. Of 15 readings of revision 49's box on the lawn over three screens, 14 doubted that the box mattered.
    The rules are revision 49's, but for where the two stand: the parcel wholly on the path, the sprinkler wholly off it."""
    sc = self.sc
    from .settings import on_path
    A = sc.S.anchors.get("path")
    rows = A.get("edges") if isinstance(A, dict) else None
    if not rows:
        return False
    spray56 = SCN.sw56("SPRAY") != "O"
    # v0.59 (the scene's switch SPRAY of sw59, draw.SPRAY59; vision/flaws_v058.md O5): "B": two of the three arcs end on the parcel, the
    # longest on its lid and drawn over it, the middle one on its near side, and the drops are where they land. "O": v0.58's arcs, the
    # longest ending under the lid's near corner and two on the grass short of the parcel. Nothing is placed anew: the sprinkler's box,
    # the parcel's and every zone are v0.58's. (It is drawn with v0.56's white-cored arcs only.)
    spray59 = spray56 and SCN.sw59("SPRAY") != "O"
    dist = self.k3(170, 250, 340)
    cands = []
    for (yr, xl, xr) in rows:
        if not (max(sc.S.horizon + 130, 650) <= yr <= 965):
            continue
        s = sz(yr - 10)
        for toward in (1, -1):
            # (the parcel at the path's edge on the sprinkler's side, its whole foot on the paving)
            off = sc.rng.uniform(8, 20)
            px = xl + off + 37 * s if toward > 0 else xr - off - 49 * s
            if px - 37 * s < xl + 6 or px + 49 * s > xr - 6:
                continue
            cands.append((sc.rng.random(), px, yr, toward))
    cands.sort()
    for _, px, py, toward in cands:
        Y = py - 10
        s = sz(Y)
        X = px - toward * dist * s
        if not (110 <= X <= D.W - 110) or not sc.S.walkable(X, Y) or sc.S.in_soft(X, Y) or not sc.feet_free(X, Y) or not sc.S.walkable(px, py):
            continue
        if _crosses_path(sc, [(X - 24 * s, Y), (X + 24 * s, Y)]):
            continue        # (the sprinkler stands on the lawn: revision 15)
        if not (on_path(A, px - 37 * s, py, margin=4) and on_path(A, px + 37 * s, py, margin=4) and on_path(A, px + 49 * s, py - 12 * s, margin=2)):
            continue
        lid = (px + (6 - toward * 31) * s, py - 56 * s)        # the lid's near edge
        if spray59:
            spr, arcs, sbb, over59, top59, side59 = D.sprinkler59(X, Y, s * self.k3(1.25, 1.0, 0.85), toward, dist, lid, (px, py), s)
        else:
            spr, arcs, sbb = D.sprinkler(X, Y, s * self.k3(1.25, 1.0, 0.85), toward, dist, land=lid, solid=True, v56=spray56)
        pk, pbb = D.parcel56(px, py, s, label_side=toward)
        if not (sc.fits(sbb, limit=0.08) and sc.fits(pbb, limit=0.05)):
            continue
        if not (sc.clear_of_setting(sbb, ("blanket",), margin=12) and sc.clear_of_setting(pbb, ("blanket",), margin=12)):
            continue
        ko = (sbb[0] - 10, sbb[1], sbb[2] + 10, sbb[3] + 8)

        def in_spray(q):
            b = q.bbox()
            f0, f1 = b[3] - 0.25 * (b[3] - b[1]), b[3]
            return min(b[2], ko[2]) > max(b[0], ko[0]) and min(f1, ko[3]) > max(f0, ko[1])
        if any(in_spray(q) for q in sc.assets.values()):
            continue
        fz = (min(sbb[0], pbb[0]) - 10, min(sbb[1], pbb[1]), max(sbb[2], pbb[2]) + 10, max(sbb[3], pbb[3]) + 14)

        def in_front(q):
            b = q.bbox()
            return (q.family.startswith("person.") or q.family.startswith("animal.")) and not q.m["variant"].get("airborne") \
                and q.Y > Y and min(b[2], fz[2]) > max(b[0], fz[0]) and min(b[3], fz[3]) > max(b[1], fz[1])
        if any(in_front(q) for q in sc.assets.values() if hasattr(q, "family")):
            continue
        # and nobody standing right beside the parcel on the path, now or later (a figure a step from it reads as its owner, who would move it)
        side = (pbb[0] - 60 * s, pbb[1], pbb[2] + 60 * s, pbb[3] + 30 * s)

        def beside(q):
            b = q.bbox()
            f0 = b[3] - 0.25 * (b[3] - b[1])
            return (q.family.startswith("person.") or q.family.startswith("animal.")) and not q.m["variant"].get("airborne") \
                and min(b[2], side[2]) > max(b[0], side[0]) and min(b[3], side[3]) > max(f0, side[1])
        if any(beside(q) for q in sc.assets.values() if hasattr(q, "family")):
            continue
        # the hose, off the side of the picture away from the spray (revision 7), never across the path (13, 20) or through a bed (HOSEBED)
        sk = s * self.k3(1.25, 1.0, 0.85)
        edge = -20 if toward > 0 else D.W + 20
        x0 = X - toward * 18 * sk
        n = max(2, int(abs(edge - x0) / 160))
        pts = [(x0, Y - 4 * sk)]
        for i in range(1, 2 * n + 1):
            t = i / (2 * n)
            pts.append((x0 + (edge - x0) * t, Y + 6 * sk + (12 * sk if i % 2 else 0) + 10 * sk * t))
        if len(pts) % 2 == 0:
            pts.append((edge, Y + 16 * sk))
        band = (min(x0, edge), Y - 10 * sk, max(x0, edge), Y + 34 * sk)
        if _crosses_path(sc, pts):
            continue
        if SCN.sw56("HOSEBED") != "O" and _hose_in_bed56(sc, pts):
            continue
        if SCN.sw56("HOSERUN") != "O" and not sc.run_clear50(_hose_boxes56(pts, sk), beds=False):
            continue
        if not sc.setting_clear(band, only=("house",)):
            # (the garden's house is drawn over a hose that lies further back than its foot: a third of the hose was hidden behind the wall,
            # and the picture failed its last check on every layout)
            continue
        feet = lambda q: (q.bbox()[0], q.bbox()[3] - 0.4 * (q.bbox()[3] - q.bbox()[1]), q.bbox()[2], q.bbox()[3] + 4)
        if any(sc.overlap(feet(q), band) > 0 for q in sc.assets.values()):
            continue
        hose = D.hose_path(pts, sk * 0.8)
        es = sc.svg(sc.eid("sprinkler"), "Sprinkler spraying", hose + spr + arcs, Y, sbb, "scored")
        sc.keepout.append(band)
        if SCN.sw56("HOSERUN") != "O":
            sc.keepout += [(b_[0], b_[1], b_[2], b_[3] + 26) for b_ in _hose_boxes56(pts, sk)]     # (as in place(): no animal lies down on it later)
        sc.keepout.append((sbb[0] - 10, sbb[1], sbb[2] + 10, sbb[3] + 8))
        sc.keepout.append(side)
        sc.sprayzones.append(((min(sbb[0], pbb[0]) - 10, min(sbb[1], pbb[1]), max(sbb[2], pbb[2]) + 10, max(sbb[3], pbb[3]) + 14), Y))
        if spray59:
            wet = over59 + D.wet_marks59(px, py, s, -toward, top59, side59)
        else:
            wet = D.wet_marks56(px, py, s, near=-toward)
        puddle = D.ell(px - toward * 27 * s, py + 3 * s, 25 * s, 6 * s, C["water_light"], D.OW * 0.5)
        pbb = (pbb[0] - 18 * s, pbb[1] - 12 * s, pbb[2] + 18 * s, pbb[3] + 10 * s)
        ep = sc.svg(sc.eid("package"), "Parcel on the path", puddle + pk + wet, py, pbb, "scored")
        it = self.ent("A sprinkler is spraying water", ["sprinkler", "water spraying", "sprinkler is on"], "sprinkler", [es])
        it["type"] = "action"
        self.ent("A package has been left on the path", ["package", "box", "parcel", "delivery"], "package", [ep])
        self.inf("The package is going to get soaked", ["the package is getting wet", "the box will get wet", "the water will ruin the package", "someone should move the package"],
                 "wet", 1, cues=[es, ep], effect=[ep])
        return True
    return False


class PaintTracks(T):
    id = "paint_tracks"
    kind = "inference"
    settings = ("garden",)
    exclusive = ("fence_paint",)
    units, content = 1, 3

    def bind(self):
        self.pf = PaintFence(self.sc)
        self.pf.ev = None
        self.pf.bind()
        # revision 6: the white dog, whose blue paws show (and the brown dog is left for the door)
        self.d = self.sc.animal(["dog"], prefer=("animal.dog_02",) if SCN.PLACEMENT_REV >= 6 else ())
        self.vd = self.sc.need(self.d, "walk", "happy", animal_yaw(self.sc, self.id))

    def place(self):
        sc = self.sc
        self.pf.ev = self.ev
        if not self.pf.place():
            return False
        ep, es = self.pf.p_el
        p = sc.assets[ep]
        s = sz(p.Y)
        f = p.facing() or 1
        tx, ty = p.X - f * 95 * s, p.Y + 30 * s
        if SCN.sw56("TRAY") != "O":
            tx = p.X - f * 116 * s          # (v0.56: the wider tray clear of the tin at the painter's heel)
        pc56, _, pn56 = _paint56()          # (v0.56, switches PAINT and TRAY: the paint's colour; the tray ribbed, its well toward the dog)
        tray, tbb = D.paint_tray(tx, ty, s, col=pc56, v56=SCN.sw56("TRAY") != "O", f=-f)
        ed = sc.eid("paintdog")
        for dist in self.k3((260, 300, 330), (330, 400, 460, 280), (480, 540, 420)):
            dx = tx - f * dist * s
            dy = ty + 60 * s
            if not sc.S.walkable(dx, dy):
                continue
            d = sc.placed(self.vd, dx, dy, sc.mirror_for(self.vd, -f), eid=ed)
            if not sc.fits(d.bbox(), limit=0.08):
                continue
            if SCN.PLACEMENT_REV >= 14 and not sc.lanes_ok(d):
                continue
            sc.assets[ed] = d
            sc.add_lanes(d)
            et = sc.svg(sc.eid("tray"), "Paint tray", tray, ty, tbb, "scored")
            pts = []
            n = 7
            t87 = SCN.sw87("TRACKS") != "O"         # (v0.87, switch TRACKS: the toes lead the way walked, draw.paw_prints)
            hx = d.X + f * (58 if t87 else 40) * s  # (with them the trail ends a little sooner: the last print's toes stop short of the dog's hind paw)
            for i in range(n):
                t = (i + 1) / (n + 1)
                pts.append((tx + (hx - tx) * t, ty + 6 * s + (dy - ty) * t))
            prints = D.paw_prints(pts, lambda y: sz(y) * 1.35, col=pc56, turned=t87)
            epr = sc.svg(sc.eid("prints"), "Paint paw prints", prints, ty + 1, (min(tx, hx) - 10, ty - 10, max(tx, hx) + 10, dy + 10), "scored")
            if SCN.PLACEMENT_REV >= 6:
                # revision 6: paint on the dog's paws too (white paws leaving blue prints read as odd)
                dabs = "".join(D.ell(ax, ay - 2.5 * s, 7.5 * s, 4.5 * s, pc56, D.OW * 0.5)
                               for ax, ay in (d.anchor(k) for k in ("paw_FL", "paw_FR", "paw_BL", "paw_BR") if d.has_anchor(k)))
                if dabs:
                    sc.svg(sc.eid("paintpaws"), "Paint on the dog's paws", dabs, d.Y + 3, d.bbox(), "setting")
            dn = sc.name(self.d)
            it = self.ent(f"A {dn} is walking away from the paint", [f"{dn} walking", f"{dn}", f"{dn} with paint on its feet"], dn, [ed], animate=True)
            it["type"] = "action"
            self.ent("There are paw prints in paint on the grass", ["paw prints", "footprints", "paint prints", pn56 + " prints", "tracks"], "footprints", [epr, et])
            self.inf(f"The {dn} stepped in the paint and left footprints", [f"the {dn} walked through the paint", f"the {dn} stepped in the tray", "the dog made the footprints", "paint on the dog's paws"],
                     "paint", 2, cues=[ed, epr, et], effect=[epr])
            return True
        sc.remove(ep, es)
        sc.items = [i for i in sc.items if i["template"] != self.id]
        return False


HAT_STRUCT9 = ("lamp", "stall", "tree", "tree_small", "clothesline", "laundry", "swing", "swing_seat", "slide", "seesaw", "feeder", "house")
HAT57 = __import__("os").environ.get("TPDB_HAT57", C["purple"])      # v0.57 (GREYCOL): the blown cap's colour where it was orange
HAT57_AHEAD = float(__import__("os").environ.get("TPDB_HAT57_AHEAD", "70"))      # v0.57 (WINDLINE, in a park): open air ahead of the cap, at scale 1
# (priced alone and with a reader and a runner, seeds placed of twelve: 70 units 12 and 8, 95 units 7 and 7, 130 units 6 and 7; with neither rule 12 and 10)
HAT57_UNDER = float(__import__("os").environ.get("TPDB_HAT57_UNDER", "14"))      # and how far under the cap's line that air reaches, at scale 1
# (14 is the cap's own margin. 30 and 60, tried so that a cap does not fly just over the big tree's crown, each cost four seeds of the eight
#  with a reader and a runner, and are left to a bench)


HAT61_WOMEN = ("person.ana", "person.mei", "person.rosa")      # v0.61 (HATFIT): who loses a straw hat and not a cap


class WindyHat(T):
    id = "windy_hat"
    kind = "inference"
    # v0.13 (revision 11): never with things that would show the same gust and do not, balloons on strings and
    # washing being hung out ("the wind blows the hat away but the laundry ... unaffected")
    # revision 50 (REACH, the tag jump_hat): nor with a child jumping for joy ("jumps with both arms raised, as if leaping to catch the hat")
    exclusive = _Ex56(("wind",) + (("calm_balloon", "calm_lost_balloon", "calm_laundry") if SCN.PLACEMENT_REV >= 11 else ())
                      + (("calm_reader",) if SCN.PLACEMENT_REV >= 17 else ()), ("jump_hat",), "REACH")
    settings = ("park", "street", "garden")
    units, content = 1, 2

    def bind(self):
        sc = self.sc
        # revision 6: someone bareheaded loses the hat (a man still wearing his own cap read as the
        # owner of neither)
        # (revision 22: the teenager now wears a cap too)
        self.p = sc.person(GROWN, avoid=("person.jo", "person.tomas", "person.leo") if SCN.PLACEMENT_REV >= 22 else ("person.jo", "person.tomas") if SCN.PLACEMENT_REV >= 6 else ())
        self.vp = sc.need(self.p, "reach_up", sc.rng.choice(["surprised", "scared"]), 45)

    def place(self):
        sc = self.sc
        ep = sc.eid("hatperson")
        for X, Y in self.stand_spots(n=120):
            want = sc.rng.choice([1, -1])
            p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, want), eid=ep)
            if not sc.fits(p.bbox()):
                continue
            if SCN.sw56("HATHAND") != "O":
                # revision 50 (HATHAND): the raised arm clear of the garden's gate (the reaching hand lay on the gate's corner: "holding
                # the gate" to two readers and a reviewer of v0.55's picture 75)
                pb_ = p.bbox()
                arm_ = (pb_[0] - 24, pb_[1] - 24, pb_[2] + 24, pb_[1] + 0.4 * (pb_[3] - pb_[1]))
                if any(min(arm_[2], g_[2]) > max(arm_[0], g_[0]) and min(arm_[3], g_[3]) > max(arm_[1], g_[1]) for g_ in sc.S.anchors.get("no_float", ())):
                    continue
            hx, hy = p.anchor("head_top")
            s = sz(Y)
            cx, cy = hx + want * 105 * s, hy - 95 * s
            cols = [C["blue"], C["red"], C["orange"]]
            if SCN.PLACEMENT_REV >= 12:
                # revision 12: not the colour of a cap someone in the picture is wearing (a blue cap blowing away beside a
                # man in a blue-grey cap "might have been meant as his")
                worn = {"person.tomas": C["blue"], "person.jo": C["orange"]}
                if SCN.PLACEMENT_REV >= 22:
                    worn["person.leo"] = C["red"]
                cols = [c_ for c_ in cols if c_ not in {worn[f] for f in sc.fams if f in worn}] or cols
            ks57 = s * self.k3(1.45, 1.1, 0.85)
            hcol57 = sc.rng.choice(cols)
            if SCN.sw57("GREYCOL") != "O" and hcol57 == C["orange"]:
                # v0.57 (GREYCOL; vision/flaws_v056.md G1): no orange cap. Orange is grey 153, which is the lawn's (168) and the pond's (141)
                # within twenty levels, and both of v0.56's orange caps were flagged by the grey check (pictures 66 and 126). Purple, grey
                # 105, in its place: nobody of the cast wears a purple cap, and the draw is the same draw, so a layout does not move
                hcol57 = HAT57
            # v0.61 (HATFIT; vision/flaws_v060.md O12): a woman loses a straw hat, where the baseball cap "looks like a child's" (pictures 11, 43,
            # 46, 118). A man still loses the cap. "O": v0.60's cap for everyone. (HAT61_WOMEN: the three women of the cast)
            straw61 = SCN.sw61("HATFIT") != "O" and self.p in HAT61_WOMEN
            svg, bb = (D.straw_hat61 if straw61 else D.cap)(cx, cy, ks57, hcol57, rot=want * 35)
            if not sc.fits(bb, limit=0.05):
                continue
            if SCN.sw57("WINDLINE") != "O" and "pond" in sc.S.anchors:
                # v0.57 (WINDLINE; vision/flaws_v056.md O5): the cap and the band of the wind's lines off the pond. Drawn across the
                # water the lines "could be read as ripples on the water rather than wind", and a cap above it "could be about to land
                # in the pond or just passing over it" (v0.56's pictures 66 and 126, the two parks)
                wb57 = tuple(sorted([hx - want * 205 * s, cx]))
                if not sc.setting_clear((bb[0] - 14, bb[1] - 14, bb[2] + 14, bb[3] + 14), only=("pond",)) or \
                        not sc.setting_clear((wb57[0], hy - 95 * s, wb57[1], hy - 20 * s), only=("pond",)):
                    continue
                # and open air ahead of the cap: off the pond the park leaves the lawn between the big tree and the lamp post, and there the
                # cap flew at the post, 50 units short of it (both parks, rebuilt). No standing thing within HAT57_AHEAD of the cap downwind
                # (HAT57_UNDER: how far under the cap's line that air reaches; see the constant for what a deeper box costs)
                ah57 = (bb[2], bb[1] - 14, bb[2] + HAT57_AHEAD * s, bb[3] + HAT57_UNDER * s) if want > 0 else (bb[0] - HAT57_AHEAD * s, bb[1] - 14, bb[0], bb[3] + HAT57_UNDER * s)
                if not sc.setting_clear(ah57, only=HAT_STRUCT9):
                    continue
            # revision 6: the hat flies in open air, clear of lamp posts and trees (a cap over the top of a
            # lamp post read as caught on it)
            if SCN.PLACEMENT_REV >= 6 and not sc.air_clear(bb, 10):
                continue
            if SCN.PLACEMENT_REV >= 9:
                # revision 9: the hat and the band the wind lines cross clear of every standing structure (a cap
                # over the corner of the produce stall's awning sat on it, the wind lines across the awning
                # read as its stripes; lines across the clothesline)
                band = tuple(sorted([hx - want * 205 * s, cx]))
                if not sc.setting_clear((bb[0] - 14, bb[1] - 14, bb[2] + 14, bb[3] + 14), only=HAT_STRUCT9) or \
                        not sc.setting_clear((band[0], hy - 95 * s, band[1], hy - 20 * s), only=HAT_STRUCT9):
                    continue
                if SCN.PLACEMENT_REV >= 12:
                    # revision 12: and clear of every other person and animal (a cat on the fence "seems to sit in the wind
                    # lines next to the cap"), and nobody downwind of the cap, now or later (blowing toward a man sweeping the
                    # path it "could be the man's cap blown toward him")
                    gb = (min(band[0], bb[0]) - 20, min(hy - 95 * s, bb[1]) - 20, max(band[1], bb[2]) + 20, hy - 10 * s)
                    dw = (bb[2] if want > 0 else bb[0] - 300 * s, bb[1] - 40 * s, bb[2] + 300 * s if want > 0 else bb[0], Y + 10)
                    if any(k_ != ep and (sc.overlap(gb, q.bbox()) > 0 or sc.overlap(dw, q.bbox()) > 0) for k_, q in sc.assets.items()):
                        continue
                    if SCN.sw59("WINDCLEAR") != "O" and not self._calm_clear59(bb, want, s, Y):
                        continue        # v0.59 (WINDCLEAR): no empty swing seat and no washing downwind of the cap
                    self.downwind = dw
                    self.gustband = gb
            ok = sc.gaze_ok(p, (bb[0] - 40, bb[1] - 40, bb[2] + 40, bb[3] + 40))
            sc.assets[ep] = p
            sc.checks[f"{ep}_looks_at_hat"] = ok
            gusts = ""
            if SCN.PLACEMENT_REV >= 9:
                # revision 9: the wind lines run from behind the person on past the head toward the hat, and
                # the leaves fly ahead of them on the hat's side (short lines behind the person, with the hat
                # on the other side, read as the hat "going the opposite way to the wind")
                for k in range(3):
                    gx, gy = hx - want * (200 - 20 * k) * s, hy - (30 + 26 * k) * s
                    L = (abs(cx - gx) - 40 * s) / 2
                    gusts += f'<path d="M {D.P(gx, gy)} q {want * L / 2:.1f} {-10 * s:.1f} {want * L:.1f} 0 t {want * L:.1f} {-12 * s:.1f}" fill="none" stroke="{C["white"]}" stroke-width="{5 * s:.1f}" stroke-linecap="round" stroke-opacity="0.95"/>'
                gusts += D.blowing_leaves(hx + want * 30 * s, hy - 30 * s, cx - want * 20 * s, cy + 30 * s, s, 3)
            else:
                for k in range(3):
                    gx, gy = hx - want * (230 - 25 * k) * s, hy - (36 + 30 * k) * s
                    gusts += f'<path d="M {D.P(gx, gy)} q {want * 32 * s:.1f} {-10 * s:.1f} {want * 64 * s:.1f} 0 t {want * 60 * s:.1f} 0" fill="none" stroke="{C["white"]}" stroke-width="{5 * s:.1f}" stroke-linecap="round" stroke-opacity="0.95"/>'
                gusts += D.blowing_leaves(hx - want * 200 * s, hy - 10 * s, cx - want * 30 * s, cy + 20 * s, s, 4)
            if SCN.PLACEMENT_REV >= 9:
                # revision 9: no one placed later stands against the person who lost the hat (a catcher with his
                # arms out beside him made two people reaching up side by side)
                pb = p.bbox()
                sc.airzones.append((pb[0] - 50 * s, pb[1], pb[2] + 50 * s, pb[3]))
            if SCN.PLACEMENT_REV >= 11 and "tree" in sc.S.anchors and "canopy" in sc.S.anchors["tree"]:
                # revision 11: the same gust strips a few leaves off the tree, blowing the same way (the wind
                # lines and leaves by the hat alone: "the trees ... show no sign of wind, so the gust looks like
                # it is confined to the area around the cap")
                self.tree_gust(want)
            if SCN.PLACEMENT_REV >= 12:
                sc.airzones += [self.downwind, self.gustband]
                # revision 12: the washing on the line swings out with the same gust, and wind lines cross the open sky
                # elsewhere in the picture ("the washing on the line is not moving at all"; "nobody else's hair or
                # clothes is blowing")
                self.blow_laundry(want)
                if SCN.sw62("WINDBEND") != "O":
                    self.bend_flowers62(want)
                self.sky_breeze(want, (min(hx - want * 235 * s, cx) - 60, max(hx - want * 235 * s, cx) + 60))
            if SCN.sw63("WINDTREE") != "O":
                sc.wind63 = want        # v0.63 (WINDTREE): the setting's trees lean the way the hat flies, when the picture stands (scene.Scene.lean63)
            eh = sc.svg(sc.eid("flyinghat"), "Hat blowing away", svg, Y + 1, bb, "scored")
            gx0, gx1 = sorted([hx - want * 235 * s, cx])
            sc.svg(sc.eid("gusts"), "Wind lines and blowing leaves", gusts, Y + 1, (gx0, cy - 10 * s, gx1, hy + 20 * s), "setting")
            n = sc.name(self.p)
            self.act(self.p, "reaching up for a hat", ["reaching for the hat", "trying to catch the hat", "surprised", "reaching up"], "hat", [ep])
            # (v0.61, HATFIT: the key's words follow the drawing; a straw hat is no cap)
            self.ent("A hat is flying through the air", ["hat in the air", "hat flying", "flying hat"] + (["straw hat", "sun hat"] if straw61 else ["cap"]) + ["hat"], "hat", [eh])
            self.inf(f"The wind blew the {n}'s hat off", ["the wind blew the hat off", "it's windy", "the hat blew away", "the wind took the hat"],
                     "wind", 2, cues=[eh, ep], effect=[eh])
            return True
        return False


    # v0.59 (vision/flaws_v058.md O3; the scene's switch WINDCLEAR of sw59, "O": v0.58's, no rule). The things of the setting that hang and
    # would show a gust (WIND59_CALM: an empty swing's seat, the washing on the line) are kept out of the wind's way as far as a rule of
    # this template can: none in the air and on the ground WIND59_AHEAD units (at the figure's scale) downwind of the cap, where revision
    # 12 already lets nobody stand for 300, and no pair of wind lines in the sky within WIND59_OVER units of one, side to side. In v0.58's
    # picture 64 the cap flew at an empty swing 82 units ahead of it with a pair of lines in the sky straight above the swing, and in 116
    # at the washing, 214 units ahead. Nothing is drawn differently. (A reader's book, the third thing remarked on, was 700 units upwind of
    # the cap and 290 from the nearest wind mark: no rule of place reaches that.)
    WIND59_CALM = ("swing_seat", "laundry")
    WIND59_AHEAD = float(__import__("os").environ.get("TPDB_WIND59_AHEAD", "450"))
    WIND59_OVER = float(__import__("os").environ.get("TPDB_WIND59_OVER", "100"))

    def _calm59(self):
        """(WINDCLEAR) The boxes of the setting's hanging things that are drawn at rest."""
        return [e["bbox"] for e in self.sc.S.elements if e["id"] in self.WIND59_CALM and e.get("bbox") and e.get("svg")]

    def _calm_clear59(self, bb, want, s, Y):
        """(WINDCLEAR) No empty swing seat and no washing in the box downwind of the cap's box bb, from above the cap to the ground."""
        z = (bb[2], bb[1] - 40 * s, bb[2] + self.WIND59_AHEAD * s, Y + 10) if want > 0 else (bb[0] - self.WIND59_AHEAD * s, bb[1] - 40 * s, bb[0], Y + 10)
        return self.sc.setting_clear(z, only=self.WIND59_CALM)

    def blow_laundry(self, want):
        """Revision 12: the jeans and towel on the garden line swung out downwind, with wind lines above the line; an
        empty swing seat swung out the same way ("the clothes and the cap are blowing hard, but the swing seat hangs
        perfectly still")."""
        from .settings import laundry_svg
        for e in self.sc.S.elements:
            if e["id"] == "laundry" and e.get("svg"):
                e["svg"] = laundry_svg(want)
                b = e["bbox"]
                e["bbox"] = (min(b[0], 600), 340, max(b[2], 880), b[3])
            if e["id"] == "swing_seat" and e.get("svg") and "swing" in self.sc.S.anchors:
                (ax, ay), (bx, by) = self.sc.S.anchors["swing"]["rope_top"]
                px, py = (ax + bx) / 2, (ay + by) / 2
                if SCN.PLACEMENT_REV >= 18:
                    # revision 18: the seat pushed a little downwind and tilted, its ropes following, so it stays inside
                    # the frame (swung out 16 degrees it "overlaps (or passes through)" the frame's leg)
                    A = self.sc.S.anchors["swing"]
                    sx_, sy_ = A["seat"]
                    w_ = A.get("seat_w", 84)
                    cx_, cy_ = sx_ + 6 * want, sy_ + 1
                    phi = math.radians(10 * want)
                    ex_, ey_ = 0.5 * w_ * math.cos(phi), 0.5 * w_ * math.sin(phi)
                    lt, rt = ((ax, ay), (bx, by)) if ax < bx else ((bx, by), (ax, ay))
                    svg_ = D.line(lt[0], lt[1], cx_ - ex_, cy_ - ey_, D.OUT, 4) + D.line(rt[0], rt[1], cx_ + ex_, cy_ + ey_, D.OUT, 4)
                    svg_ += f'<g transform="rotate({math.degrees(phi):.1f} {cx_:.1f} {cy_:.1f})">' + D.rect(cx_ - w_ / 2, cy_ - 4, w_, 13, C["red"], 3) + '</g>'
                    e["svg"] = svg_
                    b = e["bbox"]
                    e["bbox"] = (min(b[0], cx_ - w_ / 2 - 4), b[1], max(b[2], cx_ + w_ / 2 + 4), max(b[3], cy_ + abs(ey_) + 12))
                else:
                    e["svg"] = f'<g transform="rotate({-16 * want} {px:.1f} {py:.1f})">{e["svg"]}</g>'
                    b = e["bbox"]
                    L = b[3] - py
                    e["bbox"] = (b[0] - 0.3 * L, b[1], b[2] + 0.3 * L, b[3])

    def bend_flowers62(self, want):
        """v0.62 (WINDBEND; vision/flaws_v061.md O5): the flowers of the bed (garden, park) and of the planters (street) bent over the way the hat
        flies. Only their svg changes: the box stays, so nothing else in the picture moves. "O": upright, as in v0.61."""
        sc = self.sc
        for e in sc.S.elements:
            if e["id"] == "flowers" and e.get("svg"):
                if sc.S.id == "garden":
                    e["svg"] = D.flowerbed(445, 800, 1.0, lean=want)[0]
                elif sc.S.id == "park":
                    e["svg"] = D.flowerbed(300, 900, sz(900), n=7, rx=115, lean=want)[0]
                elif sc.S.id == "street":
                    e["svg"] = D.planter(1000, 660, sz(660), lean=want)
        for sl in sc.S.filler_slots:
            if sl["id"].startswith("planter_"):
                sl["fn"] = lambda x, y, fn=sl["fn"]: (D.planter(x, y, sz(y), lean=want), fn(x, y)[1])

    def sky_breeze(self, want, avoid_x):
        """Revision 12: up to two wind lines in open sky away from the hat, clear of clouds, the sun, buildings, trees and
        anything drawn in the air."""
        sc = self.sc
        top = 60
        bot = sc.S.horizon - 70
        if bot - top < 60:
            return
        cands = [(x, y) for x in (180, 430, 690, 950, 1210, 1430) for y in (top + 30, (top + bot) / 2, bot - 20)]
        sc.rng.shuffle(cands)
        drawn = []
        for x, y in cands:
            if avoid_x[0] - 140 <= x <= avoid_x[1] + 140:
                continue
            if any(abs(x - a) < 330 for a, _ in drawn):
                continue
            if SCN.sw59("WINDCLEAR") != "O" and any(b_[0] - self.WIND59_OVER <= x <= b_[2] + self.WIND59_OVER for b_ in self._calm59()):
                continue        # v0.59 (WINDCLEAR): no wind lines in the sky straight over an empty swing seat or the washing
            L = 64
            svg = ""
            for dx, dy in ((0, 0), (want * 26, 20)):
                svg += f'<path d="M {D.P(x - want * L + dx, y + dy)} q {want * L / 2:.1f} -10 {want * L:.1f} 0 t {want * L:.1f} -12" fill="none" stroke="{C["white"]}" stroke-width="4.5" stroke-linecap="round" stroke-opacity="0.95"/>'
            bb = (x - L - 36, y - 26, x + L + 36, y + 32)
            if not sc.setting_clear((bb[0] - 20, bb[1] - 20, bb[2] + 20, bb[3] + 20)):
                continue
            if any(sc.overlap((bb[0] - 30, bb[1] - 30, bb[2] + 30, bb[3] + 30), b) > 0 for _, b, _ in sc.scored_boxes()):
                continue
            if any(min(bb[2], z[2]) > max(bb[0], z[0]) and min(bb[3], z[3]) > max(bb[1], z[1]) for z in sc.airzones):
                continue
            drawn.append((x, y))
            sc.svg(sc.eid("breeze"), "Wind lines", svg, 0, bb, "setting")
            sc.airzones.append(bb)
            if len(drawn) == 2:
                break

    def tree_gust(self, want):
        """Revision 11: leaves streaming off the downwind side of the crown and a short wind line past it, in open
        air clear of every person, animal and structure (else nothing is drawn)."""
        sc = self.sc
        T_ = sc.S.anchors["tree"]
        tcx, tcy, R = T_["canopy"]
        s = sz(T_["bbox"][3])
        x0, y0 = tcx + want * 0.92 * R, tcy - 0.15 * R
        x1, y1 = tcx + want * (R + 150 * s), tcy + 0.05 * R
        svg = D.blowing_leaves(x0, y0, x1, y1, s, 4)
        lx0, ly = tcx + want * 0.55 * R, tcy - 0.55 * R
        L = 70 * s
        svg += f'<path d="M {D.P(lx0, ly)} q {want * L / 2:.1f} {-8 * s:.1f} {want * L:.1f} 0 t {want * L:.1f} {-10 * s:.1f}" fill="none" stroke="{C["white"]}" stroke-width="{4.5 * s:.1f}" stroke-linecap="round" stroke-opacity="0.95"/>'
        xs = sorted([x0, x1, lx0, lx0 + want * 2 * L])
        bb = (xs[0] - 12 * s, min(ly, y0) - 22 * s, xs[-1] + 12 * s, max(y0, y1) + 22 * s)
        if bb[0] < 0 or bb[2] > D.W:
            return
        if any(min(bb[2], q.bbox()[2]) > max(bb[0], q.bbox()[0]) and min(bb[3], q.bbox()[3]) > max(bb[1], q.bbox()[1]) for q in sc.assets.values()):
            return
        if not sc.setting_clear(bb, only=tuple(x for x in HAT_STRUCT9 if x != "tree")):
            return
        sc.svg(sc.eid("treegust"), "Leaves blowing off the tree", svg, T_["bbox"][3] + 0.6, bb, "setting")
        sc.airzones.append(bb)


# STEAL56 (switch STEAL, revision 50; vision/flaws_v055.md, quality check, R3): `bird_steals` was under 1.00 in 7 screens of 12. The thief bird is
#   42 by 38 units in the two tier-4 pictures and 48 to 64 across in the garden, the sandwich 58 to 70; over three screens the bird "just sits
#   next to the sandwich" in 7 readings of 15. "B": the bird half as large again in the cast's pose for the theft (castlib.animals.STEAL56,
#   `tug`: upright, leaned back, the beak shut on bread) at the bench's end, both feet on the seat and the tail out past the end; the sandwich
#   up to 1.3 times as long, as much as the seat between the reader's back and the beak has room for, its top slice pulled up off the filling
#   with its end in the beak (draw.sandwich_pulled), crumbs falling from it; the reader at the bench's other end. "C": the sizes and the
#   places of B with v0.55's pecking bird and bitten sandwich (what size alone does). "O": v0.55.
#   (Read before drawing: a torn piece in the beak was the drawing up to v0.46, "at this size a dark blob" beside a bird with its head down,
#   and STEAL47 took it out for the bite. A whole slice is the sandwich's own length and colour, and the bird that holds it stands upright. A
#   bench is 200 units long at full size and the reader takes over half of it, so the two cannot both be twice as large on the seat: the bird
#   is 1.5 and the sandwich what is left.)
# STEALAT56 (switch STEALAT, revision 50): where it is placed. "B": nobody's feet, and so no fed bird, within a figure's width of either end of
#   the bench at the bench's depth (sc.keepout: in the tier-4 street a fed bird stood in line with the thief). In the garden the bench stands
#   40 units from the picture's edge with the hose reel at its inner end: there the reel and its hose end are not drawn (the template does
#   not place where another template of the picture needs the reel: `hose_water`, `blocked_hose`, the watering templates), the bench stands
#   STEAL56_P["shift"] units further in, the reader sits at its inner end and the bird at its outer end, against the house wall. "O": v0.55
# (the garden's shift is small: the reader's box must end 18 units inside the house wall's side edge, at 335, scene.clear_of_house_edges)
STEAL56_P = dict(bird=1.5, sand=1.3, sand_min=0.85, frac=0.06, feet=7.0, gap=3.0, shift=15.0, room=110.0, hold=(3.0, 1.0))
# v0.61 (THIEF): what of STEAL56_P changes under each value ("B" the bird and the sandwich, "C" the sandwich alone)
THIEF61 = {"B": dict(bird=float(__import__("os").environ.get("TPDB_THIEF61_BIRD", "0.9")), sand=float(__import__("os").environ.get("TPDB_THIEF61_SAND", "0.9")), sand_min=0.6,
                 frac=float(__import__("os").environ.get("TPDB_THIEF61_FRAC", "0.06"))),      # (0.2, the reader nearer the sandwich: v0.60's picture 20 could not be placed)
           "C": dict(sand=0.95, sand_min=0.6),
           # (round 2: with "B" 5 of 12 readers thought the bird only about to take it, 3 of 12 saw the crumbs and none saw the bread lifted)
           "D": dict(bird=float(__import__("os").environ.get("TPDB_THIEF61_BIRD", "1.15")), sand=float(__import__("os").environ.get("TPDB_THIEF61_SAND", "0.8")), sand_min=0.55, frac=0.06)}


class BirdSteals(T):
    id = "bird_steals"
    kind = "inference"
    needs = {"*": {"bench"}}
    uses = ("bench",)
    exclusive = ("bench",)
    units, content = 1, 2

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, "sit_read", "focused", 45)
        # revision 5: the blue bird (a red bird against the tomato and crust read as a tipped-over cup)
        self.b = sc.animal(["songbird"], prefer=("animal.bird_02",))
        # v0.56 (templates.STEAL56 "B"): the bird's pose for the theft, where the cast has it
        self.tug56 = SCN.sw56("STEAL") == "B" and "tug" in sc.lib.families[self.b]["poses"]
        yaw = animal_yaw(sc, self.id)
        if SCN.sw56("STEAL") != "O" and SCN.sw56("STEALAT") != "O" and sc.setting_id == "garden":
            # (in the garden the larger bird stands at the bench's outer end, 54 units from the picture's edge: from the side its tail
            # reaches past the edge, so it is drawn at three-quarters there)
            yaw = 45
        self.vb = sc.need(self.b, "tug" if self.tug56 else "peck", "neutral", yaw)

    def _place56(self, st56, at56):
        """v0.56 (templates.STEAL56, STEALAT56): the placement under either switch. With STEAL at "O" the drawing is revision 44's."""
        sc = self.sc
        G = STEAL56_P
        # v0.61 (the scene's switch THIEF; vision/flaws_v060.md O1): "B" the bird and the sandwich smaller, "C" only the sandwich, "O" v0.56's
        # sizes. The crumbs and the feet's places shrink with the bird (fb)
        th61 = SCN.sw61("THIEF") if st56 != "O" else "O"
        if th61 != "O":
            G = dict(G, **THIEF61[th61])
        fb = G["bird"] / STEAL56_P["bird"]
        B = sc.S.anchors["bench"]
        ep, eb = sc.eid("benchreader"), sc.eid("thief")
        be = next((e for e in sc.S.elements if e["id"] == "bench" and e.get("bbox")), None)
        sides = ((0.3, 1), (0.7, -1))
        if at56 != "O" and sc.setting_id == "garden" and be is not None and not B.get("away61"):      # (v0.61, DOORBENCH: the bench on the lawn needs no shift)
            if any(t is not self and "hose_reel" in (getattr(t, "exclusive", None) or ()) for t in sc.templates):
                return False
            sc.S.elements = [e for e in sc.S.elements if e["id"] not in ("hose_reel", "hose_tail", "tap")]
            dx = G["shift"]
            be["svg"] = f'<g transform="translate({dx:.1f} 0)">{be["svg"]}</g>'
            be["bbox"] = (be["bbox"][0] + dx, be["bbox"][1], be["bbox"][2] + dx, be["bbox"][3])
            B = dict(B, x0=B["x0"] + dx, x1=B["x1"] + dx)
            sc.S.anchors["bench"] = B
            sc.S.blocked.append((20 + dx, 820, 260 + dx, 992))
            sides = ((0.7, -1),)
        s = sz(B["depth"])
        fy = B["seat_y"] - 2
        sty = 6
        for frac, side in sides:
            end = (be["bbox"][2] if side > 0 else be["bbox"][0]) if be else (B["x1"] + 20 * s if side > 0 else B["x0"] - 20 * s)
            if st56 == "O" or (sc.setting_id == "garden" and at56 == "O"):
                # (in the garden without STEALAT the bench is at the picture's edge and the reel at its inner end: the reader where v0.55 sat)
                p = BenchSit.seat(self, ep, frac - side * STEAL47_GEOM["frac"], wants=(-side,))
            else:
                p = BenchSit.seat(self, ep, G["frac"] if side > 0 else 1.0 - G["frac"], wants=(-side,))
            if not p:
                continue
            crumbs = []
            if st56 == "O":
                # (revision 44's drawing, as place() has it)
                fx = (B["x0"] + (B["x1"] - B["x0"]) * (frac + side * STEAL47_GEOM["off"]))
                ss = s * 0.72
                sw, sbb = D.sandwich(fx, fy, ss, style=sty)
                for mir in (False, True):
                    b = sc.placed(self.vb, fx + side * 60 * s, fy, mir, depth_y=B["depth"] + 4, eid=eb)
                    b.k *= D.BIRD25
                    if (b.anchor("mouth")[0] - b.X) * side < 0:
                        break
                bb_ = b.bbox()
                front = bb_[0] if side > 0 else bb_[2]
                b.X += (sbb[2] if side > 0 else sbb[0]) - side * 5 * s - front
                b.X += fx + side * STEAL47_GEOM["beak"] * ss * 1.1 - b.anchor("mouth")[0]
                over = max([side * (b.anchor(a)[0] - end) for a in ("foot_L", "foot_R") if b.has_anchor(a)] or [-99.0]) + STEAL47_GEOM["feet"] * s
                if over > STEAL47_GEOM["slide"] * s:
                    sc.remove(ep)
                    continue
                if over > 0:
                    fx -= side * over
                    b.X -= side * over
            else:
                # the bird at the bench's end, facing the reader's back: the foot nearer the end G["feet"] units inside it
                for mir in (False, True):
                    b = sc.placed(self.vb, end - side * 40 * s, fy, mir, depth_y=B["depth"] + 4, eid=eb)
                    b.k *= D.BIRD25 * G["bird"]
                    if (b.anchor("mouth")[0] - b.X) * side < 0:
                        break
                feet = [b.anchor(a)[0] for a in ("foot_L", "foot_R") if b.has_anchor(a)] or [b.X]
                b.X += end - side * G["feet"] * s - (max(feet) if side > 0 else min(feet))
                mx, my = b.anchor("mouth")
                pb = p.bbox()
                xr = (pb[2] if side > 0 else pb[0]) + side * G["gap"] * s        # the seat is free from the reader's back on
                ss = s * 0.72 * G["sand"]
                if self.tug56:
                    # the sandwich from the reader's back to under the beak, its top slice's end in the beak
                    xe = mx + side * (8 * s if th61 == "O" else 8 * s * fb)
                    ss = min(ss, side * (xe - xr) / 79.2)
                    fx = xe - side * 39.6 * ss
                else:
                    # ("C") the beak's tip in the bite, as revision 44 has it; the sandwich as long as the seat behind it has room for
                    ss = min(ss, side * (mx - xr) / ((39.6 + STEAL47_GEOM["beak"] * 1.1)))
                    fx = mx - side * STEAL47_GEOM["beak"] * ss * 1.1
                if ss < s * 0.72 * G["sand_min"]:
                    sc.remove(ep)
                    continue
            bb_ = b.bbox()
            if not sc.fits(bb_, limit=0.15, ignore=(ep,)):
                sc.remove(ep)
                continue
            if st56 != "O":
                # what of the bird hangs out past the bench's end is clear of everything that stands there
                out = (end, bb_[1], bb_[2] + 4, bb_[3]) if side > 0 else (bb_[0] - 4, bb_[1], end, bb_[3])
                if out[2] > out[0] and not sc.air_clear(out, 4, use_exempt=True):
                    sc.remove(ep)
                    continue
            bands = []
            if at56 != "O" and be is not None:
                # nobody's feet within a figure's width of either end of the bench, at the bench's depth; at the bird's end from above the back
                x0_, y0_, x1_, y1_ = be["bbox"]
                W_ = G["room"] * s
                yb, yr_ = y0_ - 50 * s, B["seat_y"] - 16 * s
                mid_ = (x0_ + x1_) / 2
                bands = [(mid_, yb, x1_ + W_, y1_ + 12 * s), (x0_ - W_, yr_, mid_, y1_ + 12 * s)] if side > 0 else \
                        [(x0_ - W_, yb, mid_, y1_ + 12 * s), (mid_, yr_, x1_ + W_, y1_ + 12 * s)]

                def _feet_in(q):
                    qb = q.bbox()
                    ft = (qb[0], qb[3] - 0.25 * (qb[3] - qb[1]), qb[2], qb[3])
                    return any(min(ft[2], k_[2]) > max(ft[0], k_[0]) and min(ft[3], k_[3]) > max(ft[1], k_[1]) for k_ in bands)
                if any(_feet_in(q) for k_, q in sc.assets.items() if k_ != ep):
                    sc.remove(ep)
                    continue
            sc.assets[eb] = b
            sc.keepout.extend(bands)
            if bands:
                # and nobody placed later comes within a step of the thief bird itself, at any depth (a feeder of birds stood beside it)
                sc.airzones.append((bb_[0] - 30 * s, bb_[1] - 20 * s, bb_[2] + 30 * s, bb_[3] + 10 * s))
            mx, my = b.anchor("mouth")
            if st56 == "O" or not self.tug56:
                sw, sbb = D.sandwich(fx, fy, ss, bitten=side, style=sty, deep=True)
                cr = [(mx + side * (4 + 6.5 * i) * s, fy + (1.5, -1.0, 1.0)[i] * s, (1.9, 1.5, 1.7)[i] * s) for i in range(3)]
                sw += "".join(D.circ(cx_, cy_, r_, C["cream"], D.OW * 0.25) for cx_, cy_, r_ in cr)
                sbb = (min(sbb[0], min(q[0] for q in cr) - 3 * s), sbb[1], max(sbb[2], max(q[0] for q in cr) + 3 * s), sbb[3])
            else:
                # the top slice's end in the beak, a little past its tip, and crumbs falling from the slice onto the seat
                hx_, hy_ = G["hold"]
                base, top, sbb = D.sandwich_pulled(fx, fy, ss, side, (mx + side * hx_ * s, my + hy_ * s))
                cr = [(mx - side * (13 + 8 * i) * s, my + (21 + 5 * i) * s, (2.1, 1.7, 1.9)[i] * s) for i in range(3)]
                if th61 == "D":
                    # five crumbs, as large as with v0.56's bird, from the slice down to the seat
                    cr = [(mx - side * (9 + 7 * i) * s, my + (13, 22, 31, 17, 27)[i] * s * 0.9, (2.6, 2.2, 2.4, 2.1, 2.3)[i] * s) for i in range(5)]
                    cr = [(cx_, min(cy_, fy - 1.5 * s), r_) for cx_, cy_, r_ in cr]
                elif th61 != "O":
                    cr = [(mx - side * (13 + 8 * i) * s * fb, my + (21 + 5 * i) * s * fb, (2.1, 1.7, 1.9)[i] * s * max(fb, 0.75)) for i in range(3)]
                sw = base + top + "".join(D.circ(cx_, cy_, r_, C["cream"], D.OW * 0.25) for cx_, cy_, r_ in cr)
            es = sc.svg(sc.eid("sandwich"), "Sandwich on the bench", sw, B["depth"] + 3.5, sbb, "scored")
            n, bn = sc.name(self.p), sc.name(self.b)
            self.act(self.p, "reading on the bench", ["reading", "reading a book", "sitting on the bench", "not paying attention"], "reading", [ep])
            if st56 != "O" and self.tug56:
                it = self.ent(f"A {bn} is pulling a slice of bread off a sandwich on the bench",
                              [f"{bn} eating the sandwich", f"{bn} on the bench", "bird pecking", "sandwich", f"{bn} taking the bread", f"{bn} pulling at the sandwich",
                               f"{bn} with the bread"], "sandwich", [eb, es], animate=True)
            else:
                it = self.ent(f"A {bn} is pecking at a sandwich on the bench", [f"{bn} eating the sandwich", f"{bn} on the bench", "bird pecking", "sandwich"], "sandwich", [eb, es], animate=True)
            it["type"] = "action"
            self.inf(f"The {bn} is stealing the sandwich while the {n} is busy reading", _steal_acc56(sc, self.p),
                     "stealing", 2, cues=[eb, ep], effect=[es])
            return True
        return False

    def place(self):
        sc = self.sc
        if SCN.sw56("STEAL") != "O" or SCN.sw56("STEALAT") != "O":
            return self._place56(SCN.sw56("STEAL"), SCN.sw56("STEALAT"))
        B = sc.S.anchors["bench"]
        ep, eb = sc.eid("benchreader"), sc.eid("thief")
        steal47 = SCN.PLACEMENT_REV >= 44 and STEAL47 == "B"
        for frac, side in ((0.3, 1), (0.7, -1)):
            if steal47:
                # revision 44 (templates.STEAL47): the reader a little further along and turned away from the sandwich
                p = BenchSit.seat(self, ep, frac - side * STEAL47_GEOM["frac"], wants=(-side,))
            else:
                p = BenchSit.seat(self, ep, frac)
            if not p:
                continue
            s = sz(B["depth"])
            fx = (B["x0"] + (B["x1"] - B["x0"]) * (frac + side * (STEAL47_GEOM["off"] if steal47 else 0.38)))
            fy = B["seat_y"] - 2
            sty = 6 if SCN.PLACEMENT_REV >= 6 else 5
            # revision 8: the bold sandwich looked outsized; revision 23: smaller still with the smaller bird ("very large compared
            # with the man and the bird", overlapping his thigh)
            ss = s * (0.72 if SCN.PLACEMENT_REV >= 23 else 0.8 if SCN.PLACEMENT_REV >= 8 else 1.0)
            sw, sbb = D.sandwich(fx, fy, ss, style=sty)
            b = sc.placed(self.vb, fx + side * 34 * s, fy, sc.mirror_for(self.vb, -side), depth_y=B["depth"] + 4, eid=eb)
            if SCN.PLACEMENT_REV >= 4:
                # the beak touches the sandwich's near end (the bird stood beside it before); a pecking
                # bird looks down, so its facing is taken from where the beak is
                for mir in (False, True):
                    b = sc.placed(self.vb, fx + side * 60 * s, fy, mir, depth_y=B["depth"] + 4, eid=eb)
                    if SCN.PLACEMENT_REV >= 23:
                        b.k *= D.BIRD25
                    if (b.anchor("mouth")[0] - b.X) * side < 0:
                        break
                # the bird's front edge meets the sandwich's near end, so the lowered beak is at it
                bb_ = b.bbox()
                front = bb_[0] if side > 0 else bb_[2]
                b.X += (sbb[2] if side > 0 else sbb[0]) - side * 5 * s - front
            if steal47:
                # revision 44 (templates.STEAL47): the bird stood by its beak, the tip in the bite; both feet on the seat, the sandwich and the
                # bird slid toward the reader by as much as the feet need, and no further than STEAL47_GEOM["slide"]
                b.X += fx + side * STEAL47_GEOM["beak"] * ss * 1.1 - b.anchor("mouth")[0]
                bx_ = next((e["bbox"] for e in sc.S.elements if e["id"] == "bench" and e.get("bbox")), None)
                end = (bx_[2] if side > 0 else bx_[0]) if bx_ else (B["x1"] + 20 * s if side > 0 else B["x0"] - 20 * s)
                over = max([side * (b.anchor(a)[0] - end) for a in ("foot_L", "foot_R") if b.has_anchor(a)] or [-99.0]) + STEAL47_GEOM["feet"] * s
                if over > STEAL47_GEOM["slide"] * s:
                    sc.remove(ep)
                    continue
                if over > 0:
                    fx -= side * over
                    b.X -= side * over
            if not sc.fits(b.bbox(), limit=0.15, ignore=(ep,)):
                sc.remove(ep)
                continue
            sc.assets[eb] = b
            if steal47:
                # a bite a quarter of the sandwich deep with the beak's tip in it, and light crumbs on the seat under the bird's head
                sw, sbb = D.sandwich(fx, fy, ss, bitten=side, style=sty, deep=True)
                mx, my = b.anchor("mouth")
                cr = [(mx + side * (4 + 6.5 * i) * s, fy + (1.5, -1.0, 1.0)[i] * s, (1.9, 1.5, 1.7)[i] * s) for i in range(3)]
                sw += "".join(D.circ(cx_, cy_, r_, C["cream"], D.OW * 0.25) for cx_, cy_, r_ in cr)
                sbb = (min(sbb[0], min(q[0] for q in cr) - 3 * s), sbb[1], max(sbb[2], max(q[0] for q in cr) + 3 * s), sbb[3])
            elif SCN.PLACEMENT_REV >= 5:
                # a bite torn out of the near end, the torn-off piece in the beak and crumbs on the seat
                sw, sbb = D.sandwich(fx, fy, ss, bitten=side, style=sty)
                mx, my = b.anchor("mouth")
                sw += D.bread_bit(mx, my + 3 * s, ss, side)
                sw += "".join(D.circ(fx + side * (36 + 9 * i) * ss, fy - 2 * s, 2.2 * s, C["cream"], D.OW * 0.4) for i in range(3))
                sbb = (min(sbb[0], mx - 14 * s), min(sbb[1], my - 10 * s), max(sbb[2], mx + 14 * s), sbb[3])
            # revision 4: the beak goes into the sandwich, so the sandwich is drawn over it
            es = sc.svg(sc.eid("sandwich"), "Sandwich on the bench", sw, B["depth"] + 3.5, sbb, "scored")
            n, bn = sc.name(self.p), sc.name(self.b)
            self.act(self.p, "reading on the bench", ["reading", "reading a book", "sitting on the bench", "not paying attention"], "reading", [ep])
            it = self.ent(f"A {bn} is pecking at a sandwich on the bench", [f"{bn} eating the sandwich", f"{bn} on the bench", "bird pecking", "sandwich"], "sandwich", [eb, es], animate=True)
            it["type"] = "action"
            self.inf(f"The {bn} is stealing the sandwich while the {n} is busy reading", _steal_acc56(sc, self.p),
                     "stealing", 2, cues=[eb, ep], effect=[es])
            return True
        return False


class LostBalloon(T):
    id = "lost_balloon"
    # v0.12 (revision 10): never with the storm pointer, who could be pointing at the balloon
    exclusive = ("sky_balloon",) if SCN.PLACEMENT_REV >= 10 else ()
    exclusive += ("calm_lost_balloon",) if SCN.PLACEMENT_REV >= 11 else ()     # nor with the gust (above)
    exclusive = _Ex56(exclusive, ("jump_lost_balloon",), "REACH")              # revision 50: nor with a child jumping for joy (_Ex56)
    kind = "inference"
    settings = ("park", "street", "garden", "playground")
    units, content = 1, 2

    def bind(self):
        sc = self.sc
        self.p = sc.person(KIDS)
        # revision 5: an open-mouthed upset face (a worried face read as cheering)
        exprs = ["scared", "sad"] if SCN.PLACEMENT_REV >= 5 else ["sad", "scared", "worried"]
        # revision 7: holding a bunch of balloons in one hand and reaching up with the other for the one
        # that got away (one balloon above a reaching child was always "let go, or just floating past")
        self.vp = sc.need(self.p, "balloon_reach" if SCN.PLACEMENT_REV >= 7 else "reach_up", sc.rng.choice(exprs), 45)

    def place(self):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 7:
            return _lost_balloon_place7(self)
        ep = sc.eid("balloonlost")
        for X, Y in self.stand_spots(n=120):
            want = sc.rng.choice([1, -1])
            p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, want), eid=ep)
            if not sc.fits(p.bbox()):
                continue
            hx, hy = p.anchor("head_top")
            s = sz(Y)
            f = p.facing() or want
            if SCN.PLACEMENT_REV >= 6:
                # revision 6: just out of reach, the end of the string a little above the child's
                # fingers and drifting away (high in the sky, three readers found it "far from the child"
                # and twice the reaching read as cheering)
                hands = [p.anchor(k) for k in ("hand_L_grip", "hand_R_grip") if p.has_anchor(k)]
                htop = min(h[1] for h in hands) if hands else hy - 40 * s
                hxm = sum(h[0] for h in hands) / len(hands) if hands else hx
                send = (hxm + f * sc.rng.uniform(16, 36) * s, htop - sc.rng.uniform(30, 50) * s)
                bs = self.k3(1.15, 0.95, 0.8)
                bx, by = send[0] + f * 26 * s, send[1] - (38 + 95) * bs * s
                if by < 70:
                    continue
                svg, bb = D.balloon(bx, by, bs * s, sc.rng.choice([C["red"], C["yellow"], C["purple"]]), string_to=send)
            else:
                bx = hx + f * sc.rng.uniform(70, 170) * s
                # high in the sky: well above the child and above the fence, hedge or shop awnings behind
                by = min(hy - sc.rng.uniform(250, 340) * s, sc.S.horizon - sc.rng.uniform(220, 300))
                if SCN.PLACEMENT_REV >= 4 and "balloon_max_y" in sc.S.anchors:
                    by = min(by, sc.S.anchors["balloon_max_y"])      # the string must end clear of the awnings
                if by < 70:
                    continue
                svg, bb = D.balloon(bx, by, self.k3(1.25, 0.95, 0.75), sc.rng.choice([C["red"], C["yellow"], C["purple"]]),
                                    string_to=(bx - f * 18, by + 115 * s), string_len=90)
            # revision 3: keep the air under the loose string free, so the string never seems to end
            # at someone else's head or hat (it read as that person's balloon)
            res = bb if SCN.PLACEMENT_REV < 3 else (bb[0] - 14 * s, bb[1], bb[2] + 14 * s, bb[3] + 110 * s)
            if SCN.PLACEMENT_REV >= 6:
                res = (bb[0] - 14 * s, bb[1], bb[2] + 14 * s, bb[3])
            elif SCN.PLACEMENT_REV >= 4:
                # and the column of air between the balloon and the child, so no one else stands under
                # it reaching up (a second child there read as the owner)
                res = (min(res[0], hx - 30 * s), res[1], max(res[2], hx + 30 * s), max(res[3], hy - 10 * s))
            if not sc.fits(res, limit=0.03):
                continue
            # the loose string may not end at anything at all (a clothesline, a lamp, a roof): from
            # revision 4 the air under it must be clear of the setting's structures too
            if SCN.PLACEMENT_REV >= 4 and not sc.air_clear(res):
                continue
            if SCN.PLACEMENT_REV >= 9 and not sc.setting_clear((bb[0] - 40 * s, bb[1] - 20 * s, bb[2] + 40 * s, bb[3]), only=HAT_STRUCT9):
                # revision 9: well clear of standing structures, not just off them (a balloon floating beside
                # the lamp post's head could be caught on it)
                continue
            if SCN.PLACEMENT_REV >= 9:
                # and of everyone else (a balloon just escaped beside a catcher's legs)
                g9 = (bb[0] - 50 * s, bb[1] - 30 * s, bb[2] + 50 * s, bb[3] + 30 * s)
                if any(sc.overlap(g9, q.bbox()) > 0 for q in sc.assets.values() if q.family.startswith("person.")):
                    continue
            if SCN.PLACEMENT_REV >= 5:
                # nothing else to react to close by: no animal or other person beside the child (one
                # reaching up next to a goat read as cheering at the goat)
                pb = p.bbox()
                zone = (pb[0] - 150 * s, pb[1] - 40 * s, pb[2] + 150 * s, pb[3] + 30 * s)
                if any(min(q.bbox()[2], zone[2]) > max(q.bbox()[0], zone[0]) and min(q.bbox()[3], zone[3]) > max(q.bbox()[1], zone[1])
                       for q in sc.assets.values()):
                    continue
                sc.airzones.append(zone)
            sc.assets[ep] = p
            if SCN.PLACEMENT_REV >= 4:
                sc.airzones.append(res)     # and no one placed later stands under the string
            if SCN.PLACEMENT_REV >= 9:
                sc.airzones.append((bb[0] - 50 * s, bb[1] - 30 * s, bb[2] + 50 * s, bb[3] + 30 * s))   # nor beside the balloon
            sc.checks[f"{ep}_looks_at_balloon"] = sc.gaze_ok(p, (bb[0] - 30, bb[1] - 30, bb[2] + 30, bb[3] + 30))
            eb = sc.svg(sc.eid("loosebal"), "Balloon floating away", svg, 1500, res, "scored")   # high in the air: drawn over everything
            n = sc.name(self.p)
            self.act(self.p, "reaching up, upset", ["reaching up", "crying", "upset", "sad", "trying to catch the balloon"], "reaching", [ep])
            self.ent("A balloon is floating up into the sky", ["balloon flying away", "balloon in the sky", "balloon", "floating balloon"], "balloon", [eb])
            self.inf(f"The {n} let go of the balloon", ["the child lost the balloon", "the balloon got away", "let go of the string", "the balloon flew away from them"],
                     "lost", 1, cues=[eb, ep], effect=[eb])
            return True
        return False


def _lost_balloon_place7(self):
    """Revision 7: a bunch of two balloons on strings gathered in the hand held out behind, and a third
    rising just out of reach of the other hand, its string trailing down toward the fingers."""
    sc = self.sc
    ep = sc.eid("balloonlost")
    for X, Y in self.stand_spots(n=140):
        want = sc.rng.choice([1, -1])
        p = sc.placed(self.vp, X, Y, sc.mirror_for(self.vp, want), eid=ep)
        if not sc.fits(p.bbox()):
            continue
        s = sz(Y)
        f = p.facing() or want
        bs = self.k3(1.05, 0.9, 0.8)
        hold = p.anchor("strings_at") if p.has_anchor("strings_at") else p.anchor("hand_R_grip")
        hands = [p.anchor(k) for k in ("hand_L_grip", "hand_R_grip") if p.has_anchor(k)]
        reach = min(hands, key=lambda h: h[1])
        hx, hy = p.anchor("head_top")
        cols = [C["red"], C["yellow"], C["purple"], C["blue"]]
        sc.rng.shuffle(cols)
        if SCN.PLACEMENT_REV >= 13 and cols[2] == C["yellow"] and any(v[1] in ("balloon", "walk_balloon") for v in sc.variants):
            # revision 13: the balloon that got away is never the colour of another child's balloon (the yellow one
            # held elsewhere: the loose yellow balloon "could belong to someone other than the girl")
            cols[2], cols[0] = cols[0], cols[2]
        if SCN.sw56("LOSTCOL") != "O" and cols[2] == C["yellow"]:
            # v0.56 (the switch LOSTCOL; vision/flaws_v055.md G5): the balloon that got away is never the yellow one, which is grey 194 on a
            # sky at 211; it takes the fourth colour, which the bunch does not use (red 96, purple 105 or blue 98)
            cols[2], cols[3] = cols[3], cols[2]
        # the bunch, above and behind the holding hand
        rise = sc.rng.uniform(150, 175) * bs * s
        b1 = (hold[0] - f * 8 * s, hold[1] - rise)
        b2 = (hold[0] - f * 58 * bs * s, hold[1] - rise + 34 * bs * s)
        bunch, bbb = "", None
        for (bx_, by_), col in ((b2, cols[1]), (b1, cols[0])):
            g, gb = D.balloon(bx_, by_, bs * s, col, string_to=hold)
            bunch += g
            bbb = gb if bbb is None else (min(bbb[0], gb[0]), min(bbb[1], gb[1]), max(bbb[2], gb[2]), max(bbb[3], gb[3]))
        # the strings may not cross the head
        hc = (hx, hy + 30 * s)
        if any(_seg_near((bx_, by_ + 38 * bs * s), hold, hc, 34 * s) for bx_, by_ in (b1, b2)):
            continue
        # the loose one: just out of reach above the reaching hand, drifting away
        send = (reach[0] + f * sc.rng.uniform(10, 24) * s, reach[1] - sc.rng.uniform(28, 42) * s)
        if SCN.PLACEMENT_REV >= 43 and BAL45 == "B":
            # revision 43 (templates.BAL45)
            u1_, u2_ = sc.rng.uniform(16, 30), sc.rng.uniform(62, 80)
            send = (reach[0] + f * u1_ * s, reach[1] - u2_ * s)
            if SCN.PLACEMENT_REV >= 44 and BAL47 == "B":
                # revision 44 (templates.BAL47): nearer the reaching hand, from the same two draws
                send = (reach[0] + f * (u1_ - 8) * s, reach[1] - (u2_ - 20) * s)
                if SCN.PLACEMENT_REV >= 47 and LOST50 == "M":
                    # (templates.LOST50 "M", bench round 2: a head's height above the hand)
                    send = (reach[0] + f * (u1_ - 8) * s, reach[1] - (u2_ + 30) * s)
            # and the curled end keeps clear of the top line of the setting's fence (on the playground railing's top line it "could look like it is
            # tied to or caught on the fence")
            fb_ = next((e["bbox"] for e in sc.S.elements if e["id"] == "fence" and e.get("bbox")), None)
            lost50 = SCN.PLACEMENT_REV >= 47 and LOST50 in ("B", "M")       # revision 47 (templates.LOST50): no lift over the wooden fence
            if fb_ and WOOD45 == "B" and not lost50 and sc.S.id == "garden" and fb_[0] <= send[0] <= fb_[2] and fb_[1] - 34 * s < send[1] < fb_[3] + 6 * s:
                # (templates.WOOD45: clear above the wooden fence's pickets)
                send = (send[0], fb_[1] - sc.rng.uniform(34, 48) * s)
                if reach[1] - send[1] > WOOD45_GAP * s:
                    continue
            if fb_ and fb_[0] <= send[0] <= fb_[2] and fb_[1] - 26 * s < send[1] < fb_[1] + 30 * s:
                continue
            if fb_ and RAIL45 == "B" and sc.S.id == "playground" and fb_[0] <= send[0] <= fb_[2] and fb_[1] - 26 * s < send[1] < fb_[3] + 6 * s:
                continue        # (templates.RAIL45: nowhere on a railing)
            if fb_ and SCN.sw56("BALLOONUP") != "O" and sc.S.id == "playground" and fb_[0] <= send[0] <= fb_[2] and send[1] > fb_[1] - 26 * s:
                # revision 50 (BALLOONUP): on the playground the string's end is above the railing's top line, so that no part of the string
                # crosses the rails (from in front of the railing the balloon rose a short way above it "with its string in the rails", v0.55
                # picture 20)
                continue
            if SCN.PLACEMENT_REV >= 48 and LOST51 == "B":
                # revision 48 (templates.LOST51): on the garden's fence only on its plain boards between the two rails (the rails are at 480 to
                # 496 and 565 to 581, settings.build_garden), never by the gate; and nowhere over the pond
                if fb_ and sc.S.id == "garden" and fb_[0] <= send[0] <= fb_[2] and fb_[1] - 34 * s <= send[1] <= fb_[3] + 8:
                    if not (510 <= send[1] <= 551) or 1420 <= send[0] <= 1580:
                        continue
                elif not sc.outline_clear((send[0] - 14, send[1] - 14, send[0] + 14, send[1] + 14)):
                    # (bench round 1, in the park: at the hedge's line the end "can look as if it is tied to or growing out of the bushes")
                    continue
                if not sc.setting_clear((send[0] - 36, send[1] - 36, send[0] + 36, send[1] + 36), only=("pond",)):
                    continue
        lx, ly = send[0] + f * 24 * s, send[1] - (38 + 92) * bs * s
        bal44 = SCN.PLACEMENT_REV >= 42 and BAL44 == "B"
        if bal44:
            # revision 42 (templates.BAL44): high above the hand on a string at least nine-tenths of the child's height, the string's free end clear
            # of everything for 60 px and curled
            pb_ = p.bbox()
            lx, ly = send[0] + f * 30 * s, send[1] - 38 * bs * s - max(92 * bs * s, 0.9 * (pb_[3] - pb_[1]))
            endz = (send[0] - 60, send[1] - 60, send[0] + 60, send[1] + 60)
            if not sc.fits(endz, limit=0.0) or not sc.air_clear(endz, 2):
                continue
        if ly < 70 or min(b1[1], b2[1]) - 36 * bs * s < 40:
            continue
        curl45 = bal44 and SCN.PLACEMENT_REV >= 43 and CURL45 == "B"      # (templates.CURL45: a waving string, no curl)
        loose, lbb = D.balloon(lx, ly, bs * s, cols[2], string_to=send, loose=s if curl45 else None)
        if bal44:
            cx_, cy_ = send
            loose += "" if curl45 else (f'<path d="M {D.P(cx_, cy_)} c {f * 4 * s:.1f} {3 * s:.1f} {f * 6 * s:.1f} {9 * s:.1f} {f * 1 * s:.1f} {11 * s:.1f} '
                      f'c {-f * 4 * s:.1f} {2 * s:.1f} {-f * 6 * s:.1f} {-3 * s:.1f} {-f * 3 * s:.1f} {-5 * s:.1f}" fill="none" stroke="{D.OUT}" stroke-width="2.5"/>')
            lbb = (min(lbb[0], cx_ - 10 * s), lbb[1], max(lbb[2], cx_ + 10 * s), max(lbb[3], cy_ + 14 * s))
            if not sc.setting_clear((lx - 30 * s, ly - 36 * s, lx + 30 * s, ly + 40 * s)):
                continue        # (against open sky)
        if sc.overlap(lbb, bbb) > 0:
            continue
        res = (lbb[0] - 14 * s, lbb[1], lbb[2] + 14 * s, lbb[3])
        if not sc.fits(res, limit=0.03) or not sc.fits(bbb, limit=0.03, ignore=(ep,)):
            continue
        if not sc.air_clear(res) or not sc.air_clear(bbb):
            continue
        pb = p.bbox()
        zone = (pb[0] - 150 * s, pb[1] - 40 * s, pb[2] + 150 * s, pb[3] + 30 * s)
        if any(min(q.bbox()[2], zone[2]) > max(q.bbox()[0], zone[0]) and min(q.bbox()[3], zone[3]) > max(q.bbox()[1], zone[1])
               for q in sc.assets.values()):
            continue
        # nor in front of the fruit stall: a balloon over the stall seemed tied to it, and the reaching
        # hand seemed to take fruit from the crates
        stall = sc.S.anchors.get("stall")
        if stall and any(sc.overlap(b, stall["bbox"]) > 0 for b in (zone, res, bbb)):
            continue
        if SCN.sw62("LEAN") != "O":
            # v0.62 (the scene's switch LEAN; vision/flaws_v061.md O10): "B" the two balloons still held stand upright over the hand, one to each
            # side of it, so that they do not lean away from the balloon that has gone ("The held balloons tilt to the left while the red one
            # floats straight up", v061 pic_99). The spot is chosen with the old balloons, above, and the picture's plan stays; where an upright
            # string would cross the head, or a balloon touch something, they stand as before. "O": v0.61's
            # (a child whose hand is near its head takes the largest of four shifts that keeps the strings off the head)
            for t_ in (25, 17, 9, 2):
                up1_, up2_ = (hold[0] + f * t_ * bs * s, b1[1]), (hold[0] + f * (t_ - 52) * bs * s, b2[1])
                new_, nb_ = "", None
                for q_, col_ in ((up2_, cols[1]), (up1_, cols[0])):
                    g_, gb_ = D.balloon(*q_, bs * s, col_, string_to=hold)
                    new_ += g_
                    nb_ = gb_ if nb_ is None else (min(nb_[0], gb_[0]), min(nb_[1], gb_[1]), max(nb_[2], gb_[2]), max(nb_[3], gb_[3]))
                if (not any(_seg_near((bx_, by_ + 38 * bs * s), hold, hc, 34 * s) for bx_, by_ in (up1_, up2_)) and sc.overlap(lbb, nb_) <= 0
                        and sc.fits(nb_, limit=0.03, ignore=(ep,)) and sc.air_clear(nb_) and not (stall and sc.overlap(nb_, stall["bbox"]) > 0)):
                    bunch, bbb = new_, nb_
                    break
        sc.airzones.append(zone)
        sc.assets[ep] = p
        sc.airzones += [res, bbb]
        if bal44:
            sc.airzones.append(endz)        # (and nothing placed later comes near the string's end)
        sc.checks[f"{ep}_looks_at_balloon"] = sc.gaze_ok(p, (lbb[0] - 30, lbb[1] - 30, lbb[2] + 30, lbb[3] + 30))
        eh = sc.svg(sc.eid("heldbal"), "Balloons held by the child", bunch, 1499, bbb, "scored")
        eb = sc.svg(sc.eid("loosebal"), "Balloon floating away", loose, 1500, res, "scored")
        n = sc.name(self.p)
        self.act(self.p, "holding balloons and reaching up for one, upset", ["reaching up", "holding balloons", "upset", "sad", "trying to catch the balloon"], "reaching", [ep, eh])
        self.ent("A balloon is floating up into the sky", ["balloon flying away", "balloon in the sky", "balloon floating away", "floating balloon"], "balloon", [eb])
        self.inf(f"The {n} let go of one of the balloons", ["one balloon got away", "lost one of the balloons", "the balloon slipped away",
                                                           "let go of the string", "one floated away from the bunch"],
                 "lost", 1, cues=[eb, ep, eh], effect=[eb])
        return True
    return False


def _seg_near(a, b, c, r):
    """Does the segment a-b pass within r of point c?"""
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((c[0] - ax) * dx + (c[1] - ay) * dy) / L))
    return math.hypot(ax + t * dx - c[0], ay + t * dy - c[1]) < r


# BREAD51 "B" (revision 48; flaws_v050.md R5, ducks_bread 0.944 on nine items): "she may be feeding the duck (crumbs are near the duck), or
#   simply holding something; her hand item is small and hard to make out". A slice of bread stands out of the bag, and three pieces are in
#   the air on an arc from the bag to the water by the duck's bill. "O": revision 47's
#   v0.51: B (bench round 1: all three readers of B have a piece of bread in the hand; of O one wrote that the hand "holds nothing" and one of
#   "no visible trail from his hand")
BREAD51 = __import__("os").environ.get("TPDB_BREAD51", "B")
# v0.68 (TPDB_DUCKFIT68; vision/flaws_v067.md R4, with the cast's TPDB_DUCKLOOK68): the duck that reaches for the bread keeps its body level and
# bends a longer neck down to the water, so its bill is low and a little further out. Two rules of this event that measure from the bill or the
# box then give way where they did not: the bread's pieces in the air (an arc from the hand to the bill of 50 units is under the 55 that two pieces
# need, so it gets none: picture 37 of v0.67 and two new pictures of the bench) and the duck's room beside the feeder (38: its box overlaps the
# feeder's by 0.096 against 0.05). "B": for a duck whose bill is low (v0.67's pose has its bill a third of the way up from its feet to the top of its
# head, the new one a fifth), two pieces from an arc of 48 units, and an overlap of 0.11. "O": as before. Keyed on the drawing and not on the
# revision, so that it acts on v0.67's records when they are drawn with the new duck; with v0.67's duck it changes nothing.
DUCKFIT68 = __import__("os").environ.get("TPDB_DUCKFIT68", "B")


def _bill_low68(d):
    """True for a duck in swim_look whose bill is low (the cast's TPDB_DUCKLOOK68 "B"), never for v0.67's."""
    if DUCKFIT68 == "O" or (d.m.get("variant") or {}).get("pose") != "swim_look":
        return False
    fy, hy, my = d.anchor("foot_L")[1], d.anchor("head_top")[1], d.anchor("mouth")[1]
    return fy - hy > 1 and (fy - my) / (fy - hy) < 0.26


class DucksBread(T):
    id = "ducks_bread"
    exempt_extra = ("pond",)      # revision 10: stands at the water's edge on purpose
    kind = "inference"
    settings = ("park",)
    units, content = 1, 2

    def bind(self):
        sc = self.sc
        self.p = sc.person(None)
        # v0.56 (switch BREAD; vision/flaws_v055.md K4): the key has the feeder throwing bread, and the feeding pose holds a slice at the waist.
        # "B": the cast's throw_bread (castlib.actions.BREAD56), an underarm toss with a piece just leaving the open hand
        self.vp = sc.need(self.p, "throw_bread" if SCN.sw56("BREAD") != "O" else "feed_birds", sc.rng.choice(["smile", "happy", "content"]), 90)
        self.d = sc.animal(["duck"])
        self.vd = sc.need(self.d, {"B": "swim_eat", "L": "swim_look"}.get(DUCK29, "swim") if SCN.PLACEMENT_REV >= 27 else "swim", "neutral", 90)

    def place(self):
        sc = self.sc
        A = sc.S.anchors["pond"]
        ep, ed = sc.eid("duckfeeder"), sc.eid("hungryduck")
        for (x, y) in A["shore"]:
            want = 1 if A["center"][0] > x else -1
            if SCN.sw57("PONDOWN") != "O":
                y = _shore57(sc, self.vp, A, x, y, want)       # (v0.57, above Fishing: a good step back from the near shore)
            p = sc.try_put(ep, self.vp, [(x, y), (x + 25, y + 15)], want_face=want, limit=0.15)
            if not p:
                continue
            sx, sy = p.anchor("seed_from")
            for (dx, dy) in sorted(A["swim"], key=lambda q: abs(q[0] - (x + want * 220))):
                d = sc.placed(self.vd, dx, dy, sc.mirror_for(self.vd, -want), eid=ed)
                if (dx - x) * want < 80 or not sc.fits(d.bbox(), limit=0.11 if _bill_low68(d) else 0.05):
                    continue
                if SCN.PLACEMENT_REV >= 16:
                    # revision 16: the wake's lines and the water just past them clear of every figure, and kept clear of
                    # later ones (the wake ran "to just above the man's head" of a picnicker on the shore)
                    wz = tuple(sorted((dx + want * 20, dx + want * 120))) 
                    wz = (wz[0], dy - 20, wz[1], dy + 50)
                    if any(min(wz[2], b[2]) > max(wz[0], b[0]) and min(wz[3], b[3]) > max(wz[1], b[1])
                           for k_, q_ in sc.assets.items() if k_ not in (ep, ed) for b in (q_.bbox(),)):
                        continue
                    sc.airzones.append(wz)
                sc.assets[ed] = d
                # (revision 24: bread-coloured; the orange-brown bits "could be food ... or small stones or tiny fish")
                crumb_c = C["cream"] if SCN.PLACEMENT_REV >= 24 else C["wood_light"]
                crumb_at = [(sx + want * (30 + i * 22), sy + 30 + (i % 2) * 18 + i * 10) for i in range(5)]
                if SCN.PLACEMENT_REV >= 28 and CRUMB30 == "W":
                    # revision 28: only those on the water, clear of its edge ("several crumbs lie on the grass past the pond edge", "unclear whether floating or on the bank")
                    crumb_at = [q for q in crumb_at if all(sc.on_element("pond", q[0] + a_, q[1] + b_) for a_, b_ in ((-12, 0), (12, 0), (0, 8), (0, -8)))]
                if SCN.sw57("PONDOWN") != "O":
                    # v0.57 (PONDOWN): and on the water, not on the sand that revision 50 draws round it, which the test above takes for
                    # pond ("One crumb seems to sit on the sand rim or grass below the water line, outside the pond", v0.56's picture 118)
                    crumb_at = [q for q in crumb_at if _on_water57(A, q[0], q[1])]
                crumbs = "".join(D.ell(q[0], q[1], 6, 4, crumb_c, D.OW * 0.5) for q in crumb_at)
                # the wake trails behind the duck, on the side away from the shore it swims to
                wk = 1.0
                if SCN.PLACEMENT_REV >= 25:
                    # revision 25: shorter where it would run off the water ("the duck's white wake lines run past the near edge of the pond onto the grass")
                    while wk > 0.4 and not (sc.on_element("pond", dx + want * (30 + 60 * wk), dy + 18 * wk) and sc.on_element("pond", dx + want * (30 + 50 * wk), dy + 8 + 26 * wk + 4)):
                        wk -= 0.15
                wake = f'<path d="M {D.P(dx + want * 30, dy + 4)} q {want * 30 * wk:.1f} {6 * wk:.1f} {want * 60 * wk:.1f} {14 * wk:.1f} M {D.P(dx + want * 30, dy + 8)} q {want * 26 * wk:.1f} {14 * wk:.1f} {want * 50 * wk:.1f} {26 * wk:.1f}" fill="none" stroke="{C["white"]}" stroke-width="3"/>'
                if SCN.sw61("WAKE") != "O":
                    # v0.61 (WAKE; vision/flaws_v060.md O7): the lines ran off the water onto the sand (pictures 42, 56, 67, 92, 138), which the
                    # test above takes for pond. "B": two flatter lines that lie behind the tail on the water, cut off at the water's edge. "C":
                    # v0.60's two lines, only cut off there. "O": v0.60's, not cut
                    if SCN.sw61("WAKE") != "C":
                        wake = (f'<path d="M {D.P(dx + want * 42, dy - 7)} q {want * 24:.1f} -3.0 {want * 50:.1f} -11.0 M {D.P(dx + want * 42, dy)} q {want * 26:.1f} 1.0 {want * 54:.1f} -2.0" '
                                f'fill="none" stroke="{C["white"]}" stroke-width="3"/>')
                    (wx61, wy61), wd61, wm61, in61 = A["center"], 0.115 * A["ry"], 0.03 * A["rx"], D.OW * 0.35
                    wake = (f'<defs><clipPath id="wake61"><ellipse cx="{wx61:.1f}" cy="{wy61 - wd61:.1f}" rx="{A["rx"] - wm61 - in61:.1f}" ry="{A["ry"] - wd61 - in61:.1f}"/></clipPath></defs>'
                            f'<g clip-path="url(#wake61)">{wake}</g>')
                if SCN.PLACEMENT_REV >= 8:
                    # revision 8: crumbs already floating on the water just ahead of the duck's bill (the duck
                    # "swimming toward the food" was not said to be coming to eat it)
                    db = d.bbox()
                    front = db[0] if want > 0 else db[2]
                    if SCN.PLACEMENT_REV >= 27 and DUCK29 != "O":
                        # revision 27: the bill at a crumb, more just ahead of it, so eating is drawn (with crumbs ahead of an upright duck: "swimming towards those crumbs")
                        mx_, my_ = d.anchor("mouth")
                        crumbs += "".join(D.ell(mx_ - want * (1 + i * 15), my_ + 2 + (i % 2) * 4, 6, 3.5, crumb_c, D.OW * 0.5) for i in range(3))
                    else:
                        crumbs += "".join(D.ell(front - want * (8 + i * 15), dy - 3 + (i % 2) * 4, 6, 3.5, crumb_c, D.OW * 0.5) for i in range(3))
                top51 = sy
                air51 = ""
                if SCN.PLACEMENT_REV >= 48 and BREAD51 == "B":
                    # revision 48 (templates.BREAD51): a slice standing out of the bag and three pieces in the air, drawn over the feeder
                    mx_, my_ = d.anchor("mouth")
                    far_ = abs(mx_ - sx)
                    a0, a1 = (sx + want * 10, sy - 10), (mx_ - want * min(52.0, max(6.0, far_ - 80.0)), my_ - 6)
                    toss56 = SCN.sw56("BREAD") != "O"
                    if toss56:
                        a0 = (sx, sy)       # (v0.56, switch BREAD: the arc begins at the piece the cast draws just beyond the open hand)
                    span_ = abs(a1[0] - a0[0])
                    ac = ((a0[0] + a1[0]) / 2, min(a0[1], a1[1]) - (22 + 0.42 * span_))
                    if toss56:
                        ac = ((a0[0] + a1[0]) / 2, min(a0[1], a1[1]) - (14 + 0.30 * span_))       # (a flatter arc: the hand is higher than the waist was)
                    far57 = toss56 and SCN.sw57("PONDOWN") != "O" and a0[1] - a1[1] > 40
                    if far57:
                        # v0.57 (PONDOWN): the thrower stands back from the shore, so the hand is on this side of it and the duck beyond: the
                        # pieces fly up the picture, away from the viewer. The span is then the whole way and not its width, and the arc
                        # tops out a little above the duck's bill and comes down on it; a piece is drawn only where it is over the water
                        # (over the sand or the lawn it would lie there)
                        span_ = math.hypot(a1[0] - a0[0], a1[1] - a0[1])
                        ac = ((a0[0] + a1[0]) / 2, a1[1] - 0.22 * span_)
                    # (v0.56, switch BREAD: the tossing hand is nearer the duck than the waist was, so a shorter arc still gets two pieces)
                    for t_ in ((0.28, 0.56, 0.82) if span_ >= 90 else (0.38, 0.72) if (toss56 and span_ >= (48 if _bill_low68(d) else 55)) else ()):       # (nearer than that the crumbs on the water already lie between the hand and the bill)
                        qx = (1 - t_) ** 2 * a0[0] + 2 * (1 - t_) * t_ * ac[0] + t_ * t_ * a1[0]
                        qy = (1 - t_) ** 2 * a0[1] + 2 * (1 - t_) * t_ * ac[1] + t_ * t_ * a1[1]
                        if toss56 and 0.80 * A["rx"] < abs(qx - A["center"][0]) < 1.0 * A["rx"] and A["center"][1] - 56 < qy < A["center"][1] + 32:
                            continue        # (v0.56: no piece over the cattails at the pond's ends, where it sat on a reed's head)
                        if far57 and not _on_water57(A, qx, qy, 6.0):
                            continue
                        air51 += D.ell(qx, qy, 7.5, 5.5, crumb_c, D.OW * 0.6)
                        top51 = min(top51, qy - 8)
                    by_ = sy + 7
                    # (bench round 1: seen in the hand by all three readers, and "could also be a cup or small container" to two: a crust round it,
                    #  and a little lower in the hand)
                    # (v0.56, switch BREAD: no slice in the hand, which is open; the bread is in the bag in the other hand and in the air)
                    air51 += "" if toss56 else (f'<path d="M {D.P(sx - 8, by_)} L {D.P(sx - 8, by_ - 13)} Q {D.P(sx - 8, by_ - 20)} {D.P(sx, by_ - 20)} Q {D.P(sx + 8, by_ - 20)} '
                              f'{D.P(sx + 8, by_ - 13)} L {D.P(sx + 8, by_)} Z" fill="{C["wood_light"]}" stroke="{D.OUT}" stroke-width="{D.OW * 0.6:.1f}" stroke-linejoin="round"/>'
                              f'<path d="M {D.P(sx - 5.2, by_ - 2.8)} L {D.P(sx - 5.2, by_ - 12.6)} Q {D.P(sx - 5.2, by_ - 17.2)} {D.P(sx, by_ - 17.2)} Q {D.P(sx + 5.2, by_ - 17.2)} '
                              f'{D.P(sx + 5.2, by_ - 12.6)} L {D.P(sx + 5.2, by_ - 2.8)} Z" fill="{crumb_c}"/>')
                    top51 = min(top51, sy - 18)
                ec = sc.svg(sc.eid("crumbs"), "Bread crumbs flying toward the water", crumbs + wake, -64, (min(sx, dx) - 40, sy, max(sx, dx) + 40, dy + 30), "scored")
                if SCN.PLACEMENT_REV >= 4:      # the wake now trails on the far side of the duck
                    sc.svgs[ec]["bbox"] = (min(sx, dx - 100), sy, max(sx, dx + 100), dy + 30)
                if air51:
                    sc.svg(sc.eid("breadair"), "Bread in the bag and in the air", air51, p.Y + 2, (min(sx, a1[0]) - 10, top51, max(sx, a1[0]) + 10, max(sy, a1[1]) + 8), "background")
                self.act(self.p, "throwing bread to the ducks", ["feeding the ducks", "throwing bread", "feeding the birds", "bread"], "bread", [ep, ec])
                it = self.ent("A duck is swimming toward the shore", ["duck", "duck swimming", "ducks in the pond"], "duck", [ed], animate=True)
                it["type"] = "action"
                self.inf("The duck has come to eat the bread" if SCN.PLACEMENT_REV >= 27 else "The duck is coming to eat the bread",
                         ["the duck wants the bread", "the ducks are hungry", "the duck is swimming over for food"] + (["the duck is eating the bread"] if SCN.PLACEMENT_REV >= 27 else []),
                         "hungry", 1, cues=[ed, ec], effect=[ec])
                return True
            sc.remove(ep)
        return False


# ---------------------------------------------------------------- v0.5 inference modules
class SeesawHeavy(SeesawPlay):
    """A grown-up sits on the low end of the seesaw; a child is stuck high in the air on the other end."""
    id = "seesaw_heavy"
    kind = "inference"
    units, content = 1, 2

    def bind(self):
        sc = self.sc
        # the biggest grown-ups and the smallest child make the weight difference plain to see
        if SCN.PLACEMENT_REV >= 7:
            # revision 7: a plainly grown, heavy man (the youngest man read as "a boy"), sitting on the low
            # end reading, while the child up in the air calls out: ordinary seesaws now tip toward the
            # heavier rider too, so the tilt alone no longer says that anyone is stuck
            self.a = sc.person(ADULTS, avoid=("person.ben",), prefer=("person.dev", "person.tomas"))
            self.b = sc.person(KIDS, prefer=("person.nia",))
            self.va = sc.need(self.a, "seesaw_low_read", sc.rng.choice(["content", "focused"]), 90)
            if SCN.sw57("HEAVY") != "O":
                # v0.57 (HEAVY): no book. He sits with his hands on his knees and looks up at her (the draw above is kept, so that the
                # rest of the picture is cast and placed as it was)
                sc.variants.remove(self.va)
                self.va = sc.need(self.a, "seesaw_low_look", "worried", 90)
            # revision 12: the girl's legs hang straight down, her face turned to us, one hand gripping the handle and
            # the other arm reaching out to the man (bent over the handle with her knees bent, her face showed only
            # hair: "sits on the raised end ... nothing looks wrong there")
            # (revision 14: always calling, the mouth open toward us; v0.16 bench: with her head turned along the plank to
            # look down at him, her face was hidden)
            self.vb = sc.need(self.b, "seesaw_stuck_call" if SCN.PLACEMENT_REV >= 12 else "seesaw_stuck",
                              "calling" if SCN.PLACEMENT_REV >= 14 else sc.rng.choice(["calling", "scared"]), 90)
            if not (SCN.PLACEMENT_REV >= 30 and LOW32 == "F"):
                ride_parts(sc, self.va, low_parts(self.va))
            ride_parts(sc, self.vb)
            return
        self.a = sc.person(ADULTS, prefer=("person.dev", "person.ben"))
        self.b = sc.person(KIDS, prefer=("person.nia",))
        if SCN.PLACEMENT_REV >= 5:
            # revision 5: the grown-up sits low and at ease with arms crossed; the child, high up, grips
            # the handle with both hands, legs dangling, looking down worried (the tilt alone was
            # described but never explained by weight)
            self.va = sc.need(self.a, "seesaw_low", sc.rng.choice(["content", "smile", "bored"]), 90)
            self.vb = sc.need(self.b, "seesaw_stuck", sc.rng.choice(["scared", "worried"]), 90)
        else:
            self.va = sc.need(self.a, "sit_ground", sc.rng.choice(["smile", "bored", "neutral"]), 90)
            self.vb = sc.need(self.b, "sit", sc.rng.choice(["scared", "worried", "surprised"]), 90)

    def place(self):
        sc = self.sc
        ea, eb = sc.eid("heavyend"), sc.eid("stuckkid")
        A = sc.S.anchors["seesaw"]
        tilt = self.k3(21, 19, 17)
        if SCN.PLACEMENT_REV >= 5:
            tilt = math.degrees(math.asin(82 / 212))      # the low end resting on the ground
        if _stops56():
            tilt = D.seesaw_rest(_stops56())              # (v0.56, LOWEND) resting on its stop
        # the grown-up takes the low end (left when the right end is up), the child the high end
        if not self.ride(tilt, ea, eb, self.va, self.vb, **({"bumper": _stops56()} if _stops56() else {})):
            return False
        an, bn = sc.name(self.a), sc.name(self.b)
        if SCN.PLACEMENT_REV >= 12:
            # revision 12: short swing arcs by her dangling feet: kicking her legs, stuck up there
            # (v0.16 bench: without them, three of three readers saw nothing wrong: "the tilt makes sense", "she seems to be
            # smiling")
            q = sc.assets[eb]
            if q.has_anchor("foot_L") and q.has_anchor("foot_R") and q.has_anchor("seat") and not (SCN.PLACEMENT_REV >= 31 and KICK33 == "N"):
                s = sz(A["depth"])
                sx_, sy_ = q.anchor("seat")
                kick, xs, ys = "", [], []
                fd = q.facing()
                for f_ in ("foot_L", "foot_R"):
                    fx, fy = q.anchor(f_)
                    R = math.hypot(fx - sx_, fy - sy_) + 9 * s
                    a0 = math.atan2(fy - sy_, fx - sx_)
                    lo, hi = -0.30, 0.30
                    if SCN.PLACEMENT_REV >= 31 and KICK33 == "B":
                        # (v0.33, bench: the arcs right under her feet made her look "as though she is hovering slightly above the plank";
                        # B puts them behind the heels, where a kicking foot swings back to and the plank is not)
                        w = fd
                        lo, hi = sorted((w * 0.14, w * 0.58))
                    p0 = (sx_ + R * math.cos(a0 + lo), sy_ + R * math.sin(a0 + lo))
                    p1 = (sx_ + R * math.cos(a0 + hi), sy_ + R * math.sin(a0 + hi))
                    kick += f'<path d="M {D.P(*p0)} A {R:.1f} {R:.1f} 0 0 1 {D.P(*p1)}" fill="none" stroke="{D.OUT}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round" stroke-opacity="0.75"/>'
                    xs += [p0[0], p1[0]]; ys += [p0[1], p1[1]]
                sc.svg(sc.eid("kicklines"), "Motion lines by the dangling feet", kick, A["depth"] + 3, (min(xs) - 4, min(ys) - 4, max(xs) + 4, max(ys) + 4), "setting")
        if SCN.PLACEMENT_REV >= 7 and SCN.sw57("HEAVY") != "O":
            # v0.57 (HEAVY): the same three items for a man who does not read
            self.act(self.a, "sitting on the low end of the seesaw, looking up at the child", ["sitting on the seesaw", "on the seesaw", "sitting on the low end", f"looking up at the {bn}", f"looking at the {bn}"], "seesaw", [ea])
            self.act(self.b, "stuck up in the air on the seesaw, calling out", ["up in the air", "stuck at the top", "calling out", "shouting", "scared", "can't get down"], "air", [eb])
            self.inf(f"The {an} is much heavier, so the {bn} is stuck up in the air",
                     [f"the {an} is too heavy", "the grown-up is heavier", "the child can't get down", "stuck because he is sitting on the other end",
                      "the seesaw won't go up and down", "too heavy for the seesaw"],
                     "heavy", 1, cues=[eb, ea], effect=[eb])
            return True
        if SCN.PLACEMENT_REV >= 7:
            self.act(self.a, "sitting on the low end of the seesaw, reading", ["sitting on the seesaw", "reading on the seesaw", "sitting on the low end", "reading a book"], "seesaw", [ea])
            self.act(self.b, "stuck up in the air on the seesaw, calling out", ["up in the air", "stuck at the top", "calling out", "shouting", "scared", "can't get down"], "air", [eb])
            self.inf(f"The {an} is much heavier, so the {bn} is stuck up in the air",
                     [f"the {an} is too heavy", "the grown-up is heavier", "the child can't get down", "stuck because he is sitting on the other end",
                      "the seesaw won't go up and down", "too heavy for the seesaw", "he isn't noticing she's stuck"],
                     "heavy", 1, cues=[eb, ea], effect=[eb])
            return True
        self.act(self.a, "sitting on the low end of the seesaw", ["sitting on the seesaw", "on the seesaw", "sitting on the ground end"], "seesaw", [ea])
        self.act(self.b, "stuck up in the air on the seesaw", ["up in the air", "stuck at the top", "on the seesaw", "scared", "can't get down"], "air", [eb])
        self.inf(f"The {an} is much heavier, so the {bn} is stuck up in the air",
                 [f"the {an} is too heavy", "the grown-up is heavier", "the child can't get down", "the seesaw won't go up and down", "too heavy for the seesaw"],
                 "heavy", 1, cues=[eb, ea], effect=[eb])
        return True


class DogWantsWalk(T):
    """A dog sits by the back door with its leash in its mouth."""
    id = "dog_wants_walk"
    kind = "inference"
    settings = ("garden",)
    exclusive = _Ex44(("door",))
    units, content = 1, 1

    def bind(self):
        sc = self.sc
        # revision 6: the larger brown dog (the small white dog sitting at the door read as a cat)
        self.d = sc.animal(["dog"], prefer=("animal.dog_01",) if SCN.PLACEMENT_REV >= 6 else ())
        # facing the viewer: compact, so it fits on the step in front of the door
        # revision 24: open eyes (the happy face closes them: "with its eyes shut", "its eyes are shut, which could mean happy or asleep",
        # and its wish for a walk went unstated, the gate's lowest template in v0.25)
        self.vd = sc.need(self.d, "sit_wait" if SCN.PLACEMENT_REV >= 27 and DOOR29 == "B" else "sit", "neutral" if SCN.PLACEMENT_REV >= 24 else sc.rng.choice(["happy", "neutral"]), 45 if SCN.PLACEMENT_REV >= 27 and DOOR29 == "B" else 0)

    def place(self):
        sc = self.sc
        ed = sc.eid("waitingdog")
        rev14 = SCN.PLACEMENT_REV >= 14
        beside = SCN.PLACEMENT_REV >= 27 and DOOR29 == "B"
        # (the bench's B: beside the door and turned toward it, its gaze on the door. 335 and on are to the door's right, the rest to its left)
        for X in ((335, 350, 320, 120, 105) if beside else (190, 180, 200, 175, 210, 225, 240) if rev14 else (225, 240, 255, 210, 270)):
            Y = 806
            d = sc.placed(self.vd, X, Y, sc.mirror_for(self.vd, -1 if X > 250 else 1) if beside else False, eid=ed)
            if not sc.fits(d.bbox(), limit=0.10):
                continue
            if rev14:
                # revision 14: the dog's head clear of the door knob (drawn at its ear, the knob read as "an ear tag" or
                # "a tag or ball")
                b = d.bbox()
                if b[0] - 18 <= 250 <= b[2] + 18 and b[1] - 18 <= 670 <= b[3] + 18:
                    continue
            mx, my = d.anchor("mouth")
            s = sz(Y)
            # leash: from the mouth down to a loop lying on the ground
            gy = Y + 6
            lx = mx + (-46 * s if beside and X > 250 else 46 * s)
            c1_, c2_ = (mx + 6 * s, my + 40 * s), (lx - 30 * s, gy - 4)
            if beside:
                # (hanging from the mouth, then lying along the ground to its loop: from the mouth straight to the loop it rose "almost straight and stiff ... more like a rigid pole")
                c1_, c2_ = (mx + (lx - mx) * 0.32, my + 74 * s), (mx + (lx - mx) * 0.08, gy + 2)
            leash = f'<path d="M {D.P(mx, my)} C {D.P(*c1_)} {D.P(*c2_)} {D.P(lx, gy - 2)}" fill="none" stroke="{D.OUT}" stroke-width="{6 * s + 2:.1f}" stroke-linecap="round"/>'
            leash += f'<path d="M {D.P(mx, my)} C {D.P(*c1_)} {D.P(*c2_)} {D.P(lx, gy - 2)}" fill="none" stroke="{C["red"]}" stroke-width="{6 * s:.1f}" stroke-linecap="round"/>'
            leash += D.ell(lx + 18 * s, gy - 2, 20 * s, 7 * s, "none", D.OW * 0.6) + f'<ellipse cx="{lx + 18 * s:.1f}" cy="{gy - 2:.1f}" rx="{20 * s:.1f}" ry="{7 * s:.1f}" fill="none" stroke="{C["red"]}" stroke-width="{4 * s:.1f}"/>'
            el_bb = (min(mx - 10, lx - 6 * s), my - 6, max(mx + 10, lx + 42 * s), gy + 8)
            if SCN.PLACEMENT_REV >= 42 and LEAD44 == "C":
                # (bench round 2: v0.43's lead and loop on the ground, in yellow)
                leash = leash.replace(C["red"], C["yellow"])
            if SCN.PLACEMENT_REV >= 42 and LEAD44 == "B":
                # revision 42 (templates.LEAD44): a lead in a colour of its own, not the collar's, hanging from the mouth to its handle's loop,
                # the loop clear of the ground
                lc = C["yellow"]      # (bench round 1: blue hung against the garden's blue door; green read as "a garden hose")
                dn_ = 1 if lx > mx else -1
                hy_ = my + max(30 * s, (gy - my) * 0.42)
                bend = (mx + dn_ * 5 * s, hy_)
                lp = (bend[0] + dn_ * 2 * s, hy_ + 12 * s)
                if lp[1] + 13 * s > gy - 10 * s:
                    continue
                d_ = f"M {D.P(mx, my)} C {D.P(mx + dn_ * 9 * s, my + 16 * s)} {D.P(bend[0] + dn_ * 3 * s, hy_ - 14 * s)} {D.P(*bend)}"
                leash = f'<path d="{d_}" fill="none" stroke="{D.OUT}" stroke-width="{6 * s + 2:.1f}" stroke-linecap="round"/>'
                leash += f'<path d="{d_}" fill="none" stroke="{lc}" stroke-width="{6 * s:.1f}" stroke-linecap="round"/>'
                leash += (f'<ellipse cx="{lp[0]:.1f}" cy="{lp[1]:.1f}" rx="{8 * s:.1f}" ry="{13 * s:.1f}" fill="none" stroke="{D.OUT}" stroke-width="{4 * s + 2:.1f}"/>'
                          f'<ellipse cx="{lp[0]:.1f}" cy="{lp[1]:.1f}" rx="{8 * s:.1f}" ry="{13 * s:.1f}" fill="none" stroke="{lc}" stroke-width="{4 * s:.1f}"/>')
                el_bb = (min(mx, lp[0]) - 14 * s, my - 6, max(mx, lp[0]) + 14 * s, lp[1] + 16 * s)
            if SCN.sw56("LEAD") != "O":
                # v0.56 (scene switch LEAD; vision/flaws_v055.md, second part, I2): the lead was a strap of about 70 units that ended in a
                # ring in mid-air, and the dog was "just carrying" it, or a toy, beside asking for its walk. A lead held by its middle: the
                # clip's end hanging short in front of the muzzle, the other end falling onto the door's step (the ground, where the mouth
                # is not beside the step) and lying along it toward the door, where it closes in the hand loop (draw.dog_lead). "B" yellow,
                # as since revision 42; "C" red, the collar's colour (v0.43's: it read as "attached" to the collar, and in grey it is the
                # door's grey)
                dn_ = 1 if X < 250 else -1                         # toward the door
                lc = C["red"] if SCN.sw56("LEAD") == "C" else C["yellow"]
                st0, st1, sty = 160, 280, 773                      # the step's ends and the middle of its top (settings.garden)
                lx_ = mx + dn_ * 14 * s
                if abs(min(max(lx_, st0 + 6), st1 - 6) - lx_) <= 30 * s:
                    lx_ = min(max(lx_, st0 + 6), st1 - 6)          # (a mouth just past the step's end: the lead still falls onto the step)
                on_step = st0 + 4 <= lx_ <= st1 - 4
                land = (lx_, sty if on_step else gy)
                run = 74 * s
                if on_step:
                    run = min(run, (st1 - 26 * s - 48 * s - lx_) if dn_ > 0 else (lx_ - st0 - 26 * s - 48 * s))
                    if run < 30 * s:
                        continue
                end = (lx_ + dn_ * run, land[1] + (0 if on_step else 2))
                leash, el_bb = D.dog_lead((mx, my), land, end, s, col=lc, dn=dn_, loop=(24.0, 6.5) if on_step else (24.0, 7.5))
            if not sc.fits(el_bb, limit=0.05, ignore=(ed,)):
                continue
            sc.assets[ed] = d
            el = sc.svg(sc.eid("leash"), "Leash in the dog's mouth", leash, Y + 1, el_bb, "scored")
            dn = sc.name(self.d)
            it = self.ent(f"A {dn} is sitting by the door with its leash in its mouth",
                          [f"{dn} with a leash", f"{dn} holding a leash", f"{dn} by the door", "leash in its mouth"], "leash", [ed, el], animate=True)
            it["type"] = "action"
            self.inf(f"The {dn} wants to go for a walk", [f"the {dn} wants a walk", "wants to go out", "waiting to be taken for a walk", "asking for a walk"],
                     "walk", 1, cues=[ed, el, "house"], effect=[ed])
            return True
        return False


MODULES = [BlockedHose, RainComing, CatStalksBird, StuckInTree, KiteInTree, IceCreamDrop, AboutToTrip, DogBegs, SprinklerPackage,
           PaintTracks, WindyHat, BirdSteals, LostBalloon, DucksBread, SeesawHeavy, DogWantsWalk]
for _c in MODULES:
    _c.kind = "inference"


# ============================================================================ contradictions
class WaterUpward(WaterFlowers):
    id = "water_upward"
    kind = "contradiction"
    domain = "physical"
    upward = True
    units, content = 1, 1

    @classmethod
    def feasible(cls, setting, sky):
        if SCN.PLACEMENT_REV >= 42 and D.WATER44 == "B" and setting == "street":
            return False        # revision 42 (draw.WATER44): on a light ground (before the street's slate shop door it read as a bent tube)
        return super(WaterUpward, cls).feasible(setting, sky)

    def items(self, ep, ew):
        self.act(self.p, "watering the flowers", ["watering the flowers", "watering the plants", "watering can"], "flowers", [ep])
        self.contra("Something is wrong with the water from the watering can",
                    "The water is going up into the air instead of falling down onto the flowers",
                    ["the water is weird", "something's wrong with the water", "that's not right"],
                    ["water going up", "water going the wrong way", "water should fall down", "water flowing upward"], "water", [ew])


# v0.57 (the switch PANFLOW; vision/flaws_v056.md R2): how far inside the rim the sheet's top edge lies, as a part of the way to the pan's
# middle; how far the sheet drifts the way it leaves, as a part of its fall; and how narrow its end is, as a part of its width at the rim
PAN57_IN, PAN57_DRIFT, PAN57_END = 0.13, 0.10, 0.34
PAN66_END, PAN66_POW = 0.16, 0.5        # v0.66 (PANPOUR "B", the comment in _pan_sheet57)


def _pan_sheet57(p, s, length):
    """v0.57 (PANFLOW): the water of the hollow pan (castlib TPDB_PAN57), a sheet that leaves over the low rim between the sprite's anchors
    pour_0 and pour_4 and falls, narrowing, with drops breaking off its end. Its top edge lies just inside the rim, on the water that
    lies in the pan, so that the rim is covered where the water runs over it. Returns what draw.water_stream returns: svg, box, end.
    (v0.56's pour left the far tip of a level pan as a ribbon 12 px wide, and the pan with its handle was "held by a long thin handle out
    in front like a frying pan or ladle, and the water seems to come from its far side": a watering can's spout, to two readers of five.)"""
    rim = [p.anchor("pour_%d" % i) for i in range(5)]
    cx, cy = p.anchor("pan_c")
    top = [(x + (cx - x) * PAN57_IN, y + (cy - y) * PAN57_IN) for x, y in rim]
    m0 = rim[2]
    L = length * s
    drift = (1 if m0[0] >= cx else -1) * PAN57_DRIFT * L
    ey = m0[1] + L * 0.92

    # v0.66 (the scene's switch PANPOUR of sw66; vision/flaws_v065.md, picture 16: "The amount of water pouring from a shallow pan looks
    # larger than the pan could hold"; "how so much water came from a pan is unclear" in an earlier screen: 2 readings of 45 since v0.57).
    # The sheet is 23 units wide just under the rim, where the pan's dark inside is 64 across, and about 115 long before its drops, and
    # it shows 1.8 times as many pixels of water as the pan shows of its inside (1376 for 743 in picture 16). "B": it leaves the rim as
    # wide as it did, on the same anchors, and ends where it did, but narrows sooner and to a thinner end (PAN66_END of its width for
    # PAN57_END, by the power PAN66_POW of the way down for 0.8): 887 pixels of water in picture 16, 0.64 of what it was. "O": v0.65's.
    # NOT TAKEN (vision/isolation_v066.md): the water called odd in 10 of 24 readings, then 14 of 24 (its amount 5, then 6; a steady or
    # long stream from a pan 3, then 7); watering with a frying pan is the main reading in all 48.
    end_, pow_ = (PAN66_END, PAN66_POW) if SCN.sw66("PANPOUR") != "O" else (PAN57_END, 0.8)

    def side(q, t):
        k = 1.0 - (1.0 - end_) * t ** pow_
        return (m0[0] + drift * t * t + (q[0] - m0[0]) * k, q[1] + (ey - 7 * s - q[1]) * t)
    N = 16
    ea = [side(rim[0], k / N) for k in range(N + 1)]
    eb = [side(rim[4], k / N) for k in range(N + 1)]
    end = ((ea[-1][0] + eb[-1][0]) / 2, ey)
    # the tip is rounded off between the two edges, and ends where draw.water_stream's pour ends, the drops as far below it as that one's
    tip = (end[0], ey)
    fill = "M " + " L ".join(D.P(*q) for q in top + eb) + f" Q {D.P(*tip)} {D.P(*ea[-1])} L " + " L ".join(D.P(*q) for q in ea[::-1][1:]) + " Z"
    svg = f'<path d="{fill}" fill="{C["water_light"]}" stroke="none"/>'
    # the outline runs down one edge, round the tip and up the other; none across the top, where the sheet joins the water in the pan
    line = "M " + " L ".join(D.P(*q) for q in ea) + f" Q {D.P(*tip)} {D.P(*eb[-1])} L " + " L ".join(D.P(*q) for q in eb[::-1][1:])
    svg += f'<path d="{line}" fill="none" stroke="{D.OUT}" stroke-width="{D.OW * 0.55:.1f}" stroke-linejoin="round" stroke-linecap="round"/>'
    # two white glints down the sheet, from just under the rim
    for u_, t0, t1 in ((0.30, 0.06, 0.62), (0.68, 0.12, 0.44)):
        g_ = " ".join(D.P(ea[k][0] + (eb[k][0] - ea[k][0]) * u_, ea[k][1] + (eb[k][1] - ea[k][1]) * u_) for k in range(int(t0 * N), int(t1 * N) + 1))
        svg += f'<path d="M {g_}" fill="none" stroke="{C["white"]}" stroke-width="{1.8 * s:.1f}" stroke-linecap="round" stroke-opacity="0.85"/>'
    svg += D.drops(end[0], ey + 8 * s, s * 1.0, 3, 14)
    xs = [q[0] for q in top + ea + eb]
    ys = [q[1] for q in top + ea + eb]
    return svg, (min(xs) - 22 * s, min(ys) - 22 * s, max(xs) + 22 * s, max(ys) + 26 * s), end


# v0.57 (the switch CANBY, in pan_watering only): a watering can stands unused on the grass beside the bed, at the feet of the one who waters
# with the pan, so that the picture shows the right tool beside the wrong one. "O": no can. "B": the can is drawn, and the items are as they
# were. "C": the can is also a second cue of the two contradiction items (their redundancy feature goes from 0 to 1).
# (Revision 18 took this very thing out: in v0.19's screen the garden's filler can stood on the lawn in pictures of the pan, and three
#  readers wrote it down, "a proper watering can sits unused on the grass while she waters with a pan"; it was listed as an oddity then.
#  The garden's filler can is still left out of a picture with the pan, by that rule, so there is one can and it is this one.)
# The can's colour (a name of draw.C) and its size as a part of the holder's scale
CAN57_COL, CAN57_K = "teal", 1.0


def _can57(x, y, k, f, col=None):
    """v0.57 (CANBY): a watering can standing on the ground at (x, y), seen from the side, its spout to the side f (1 right, -1 left): a
    tapered body with an open top, a carrying handle over the top and a grip behind, and a spout that rises from the foot of the body to a
    flared rose. k: its scale (at 1 the body is 44 wide and 60 tall). Returns svg and box."""
    col = C[col or CAN57_COL]
    dark = "#%02x%02x%02x" % tuple(int(int(col[i:i + 2], 16) * 0.62) for i in (1, 3, 5))

    def X(dx):
        return x + f * dx * k

    def Y(dy):
        return y - dy * k
    ow = D.OW * 0.85
    svg = D.shadow(x + f * 6 * k, y, 96 * k, k)
    # the grip behind, and the spout with its rose (the body is drawn over where they join it)
    svg += D.stroke(f"M {D.P(X(-18), Y(48))} C {D.P(X(-52), Y(52))} {D.P(X(-52), Y(12))} {D.P(X(-18), Y(16))}", col, 7 * k, ow)
    svg += D.poly([(X(16), Y(30)), (X(16), Y(8)), (X(69), Y(62)), (X(61), Y(70))], col, ow)
    svg += D.poly([(X(60), Y(71)), (X(70), Y(61)), (X(85), Y(64)), (X(63), Y(86))], C["gray"], ow)
    svg += D.shape(f"M {D.P(X(-22), Y(56))} L {D.P(X(-20), Y(4))} Q {D.P(X(0), Y(-5))} {D.P(X(20), Y(4))} L {D.P(X(22), Y(56))} Z", col, ow)
    svg += f'<path d="M {D.P(X(-21), Y(38))} Q {D.P(X(0), Y(31))} {D.P(X(21), Y(38))}" fill="none" stroke="{D.OUT}" stroke-width="{1.6 * k:.1f}" stroke-opacity="0.45"/>'
    svg += D.ell(x, Y(56), 22 * k, 6.5 * k, dark, ow)
    svg += D.stroke(f"M {D.P(X(-15), Y(57))} Q {D.P(X(1), Y(94))} {D.P(X(17), Y(57))}", col, 6 * k, ow)
    xs = (X(-58), X(90))
    return svg, (min(xs), y - 100 * k, max(xs), y + 5 * k)


def _can_by57(sc, p, s, bed, sheet, want):
    """v0.57 (CANBY): where the unused can stands, measured from the holder's drawing: behind the heels, away from the bed, its grip to the
    holder and its spout away; or, where that has no room, a step nearer the viewer on that side. On the grass (no path, pond or sandbox
    under it), clear of the bed, of the sheet of water, of the holder's own legs, of every scored thing and of others' feet. want: the side
    of the holder the bed is on. Returns svg and box, or None."""
    from . import compose as K
    import numpy as np
    m = K.asset_mask(p, False)
    ms = K.MASK_SCALE
    r0, r1 = max(0, int((p.Y - 40 * s) * ms)), min(m.shape[0], int((p.Y + 2) * ms) + 1)
    cols = np.nonzero(m[r0:r1].any(axis=0))[0]
    if not len(cols):
        return None
    fx0, fx1 = cols.min() / ms, (cols.max() + 1) / ms
    k = CAN57_K * s
    f = -want

    def hits(a, b, pad=0):
        return min(a[2], b[2] + pad) > max(a[0], b[0] - pad) and min(a[3], b[3] + pad) > max(a[1], b[1] - pad)
    spots = [((fx0 - gap * s - 58 * k) if want > 0 else (fx1 + gap * s + 58 * k), p.Y + dy * s) for gap in (14, 32, 54) for dy in (10, 22, -2)]
    spots += [((fx0 + fx1) / 2 - want * dx * s, p.Y + dy * s) for dy in (52, 68) for dx in (70, 105, 40)]
    for x, y in spots:
        svg, cb = _can57(x, y, k, f)
        if cb[0] < 12 or cb[2] > D.W - 12 or cb[3] > D.H - 12:
            continue
        if not all(sc.S.walkable(x_, y) for x_ in (cb[0], x, cb[2])):
            continue
        if hits(cb, bed, 8) or hits(cb, sheet):
            continue
        if int(m[max(0, int(cb[1] * ms)):int(cb[3] * ms) + 1, max(0, int(cb[0] * ms)):int(cb[2] * ms) + 1].sum()) > 2:
            continue
        if not sc.setting_clear(cb, only=("path", "pond", "sandbox", "blanket")):
            continue
        if not sc.setting_clear(cb, skip=sc.SKY_SKIP + ("fence", "hills", "tree_line", "buildings", "house", "clouds_white", "clouds_dark", "sun", "flowers")):
            continue
        if not sc.fits(cb, limit=0.04) or not sc.feet_clear_of(cb):
            continue
        return svg, cb
    return None


class PanWatering(WaterFlowers):
    id = "pan_watering"
    kind = "contradiction"
    domain = "functional"
    pose = "water_pan"
    # revision 6: a short pour from the pan (a long steady stream read as coming from a hose)
    stream_cap = 120.0
    units, content = 1, 1
    # revision 17: no hose and no hose reel in the picture (beside the reel the pan read as "a hose nozzle or watering wand")
    exclusive = ("flowers",) + (("hose_reel",) if SCN.PLACEMENT_REV >= 17 else ())

    @classmethod
    def feasible(cls, setting, sky):
        # revision 20: not in the street, where the planter stands in front of a slate-grey shop door: held up against it
        # at the planter's height, the pan read as "a grey watering can" (in the garden and the park, over a flower bed on
        # the ground, it read as a frying pan in every screened picture)
        if SCN.PLACEMENT_REV >= 20 and setting == "street":
            return False
        return super().feasible(setting, sky)

    def items(self, ep, ew):
        self.act(self.p, "watering the flowers", ["watering the flowers", "watering the plants", "pouring water"], "flowers", [ep, ew])
        can = getattr(self, "_can57", None) if SCN.sw57("CANBY") != "O" else None
        if can is not None:
            # v0.57 (CANBY): the unused watering can at the holder's feet; a thing of this event on the ground, which others keep their feet off
            sc = self.sc
            ec = sc.svg(sc.eid("sparecan"), "Watering can standing unused on the grass", can[0], can[1][3], can[1], "scored")
            sc.groundthings.append((can[1], sc.placing))
            if SCN.sw57("CANBY") == "C":
                # ("C": the can as a second cue of both items; the item's elements and effect are the holder, as they were)
                for kind_, text_, acc_, chain_ in (
                        ("contradiction_notice", "Something is wrong with what the person is watering with",
                         ["something odd about the pan", "that's strange", "the watering can is wrong"], 0),
                        ("contradiction_explain", "The person is watering the flowers with a frying pan instead of a watering can",
                         ["watering with a frying pan", "using a pan to water", "a pan isn't for watering"], 1)):
                    sc.item(kind_, text_, acc_, "pan", [ep], chain=chain_, cues=[ep, ec], effect=[ep], domain=self.domain, template=self.id, event=self.ev)
                return
        self.contra("Something is wrong with what the person is watering with",
                    "The person is watering the flowers with a frying pan instead of a watering can",
                    ["something odd about the pan", "that's strange", "the watering can is wrong"],
                    ["watering with a frying pan", "using a pan to water", "a pan isn't for watering"], "pan", [ep])


class SweepFork(Sweep):
    id = "sweep_fork"
    kind = "contradiction"
    domain = "functional"
    pose = "sweep_fork"
    units, content = 1, 1

    def bind(self):
        # revision 5: a giant dining fork swept low across the body (the upright fork read as a garden
        # fork someone leaned on); revision 6: a giant dinner fork with cutlery proportions (the thin
        # pole with a small head read as a rake), with open eyes on the task
        if SCN.PLACEMENT_REV >= 6:
            sc = self.sc
            self.pose = "sweep_giant_fork"
            self.p = sc.person(GROWN)
            self.vp = sc.need(self.p, self.pose, sc.rng.choice(["focused", "neutral"]), 45)
            return
        if SCN.PLACEMENT_REV >= 5:
            self.pose = "sweep_dinner_fork"
        super().bind()

    def pile_geom(self, p):
        """Revision 6: a heap of grey dust and grit swept ahead of the tines, a cloud of dust over it
        and sweep marks behind (leaves in v0.7 made it raking; the first heap was too small to see)."""
        if SCN.PLACEMENT_REV >= 44 and FORK47 != "O":
            return self._pile_geom47(p)
        fx, fy = p.anchor("fork_tip")
        s = sz(p.Y) * 1.7
        ms = sz(p.Y)
        f = 1 if fx > p.X else -1
        px = fx + f * 24 * s
        pile = "".join(f'<circle cx="{px + dx * s:.1f}" cy="{p.Y + dy * s:.1f}" r="{r * s:.1f}" fill="#b9b2a4" fill-opacity="0.55"/>'
                       for dx, dy, r in ((-14, -15, 8), (-1, -21, 10), (13, -16, 8), (22, -8, 6), (-22, -7, 5)))
        pile += (f'<path d="M {D.P(px - 22 * s, p.Y + 3 * s)} q {22 * s:.1f} {-18 * s:.1f} {44 * s:.1f} 0 z" fill="{C["gray"]}" '
                 f'stroke="{D.OUT}" stroke-width="{D.OW * 0.6:.1f}" stroke-linejoin="round"/>')
        for k, (dx, dy) in enumerate(((-12, -2), (-5, -6), (3, -3), (10, -7), (16, -1), (-1, 0), (7, 1), (-17, 1), (-8, -9), (12, -11))):
            pile += f'<circle cx="{px + dx * s:.1f}" cy="{p.Y + dy * s:.1f}" r="{(1.4 + (k % 3) * 0.5) * s:.1f}" fill="{C["brown"] if k % 2 else C["charcoal"]}"/>'
        if SCN.PLACEMENT_REV >= 8:
            # revision 8: no white chips (with them the heap read as rubble, the fork as breaking the path);
            # a dustpan waits beyond the heap
            pan, pbb = D.dustpan(px + f * (36 if SCN.PLACEMENT_REV >= 9 else 52) * s, p.Y + 2 * ms, ms * 1.25, f)   # revision 9: its lip at the heap
            pile += pan
        else:
            pile += D.poly([(px + 5 * s, p.Y - 9 * s), (px + 13 * s, p.Y - 11 * s), (px + 14 * s, p.Y - 5 * s), (px + 6 * s, p.Y - 4 * s)], C["white"], D.OW * 0.45)
            pile += D.poly([(px - 14 * s, p.Y - 4 * s), (px - 8 * s, p.Y - 7 * s), (px - 6 * s, p.Y - 2 * s)], C["white"], D.OW * 0.45)
        marks = "".join(f'<path d="M {D.P(fx - f * (12 + 10 * k) * ms, p.Y + (2 + 3 * k) * ms)} q {-f * 22 * ms:.1f} {-4 * ms:.1f} {-f * 46 * ms:.1f} 0" fill="none" stroke="{D.OUT}" stroke-width="2" stroke-opacity="0.45" stroke-linecap="round"/>' for k in range(3))
        bb = (min(px - 28 * s, fx - f * 80 * ms), p.Y - 32 * s, max(px + 30 * s, fx - f * 80 * ms), p.Y + 4 * ms)
        if SCN.PLACEMENT_REV >= 8:
            bb = (min(bb[0], pbb[0]), bb[1], max(bb[2], pbb[2]), max(bb[3], pbb[3]))
        if SCN.PLACEMENT_REV >= 35:
            # revision 35: the heap and the dustpan, without the sweep marks behind the tines, as a thing on the ground
            self.ground_bb = (min(px - 22 * s, pbb[0]), p.Y - 22 * s, max(px + 22 * s, pbb[2]), max(p.Y + 3 * s, pbb[3]))
        return pile, marks, bb

    def _pile_geom47(self, p):
        """Revision 44 (templates.FORK47): the heap just ahead of the tines and the pan behind its far side, so that fork, heap and pan fit a
        garden path."""
        fx, fy = p.anchor("fork_tip")
        ms = sz(p.Y)
        s, sp = ms * 1.6, ms * 1.5
        y = p.Y
        f = 1 if fx > p.X else -1
        px = fx + f * 20 * s
        pile = "".join(f'<circle cx="{px + f * dx * s:.1f}" cy="{y + dy * s:.1f}" r="{r * s:.1f}" fill="#b9b2a4" fill-opacity="0.55"/>'
                       for dx, dy, r in ((-14, -19, 7), (-3, -25, 9), (-22, -9, 5)))
        flat89 = SCN.sw89("PANFLAT") != "O"
        if flat89:
            # v0.89 (PANFLAT; draw.dustpan_flat): the pan lies flat on the paving, its lip at the heap's far foot, its handle on the ground
            pan, pbb, (end, back) = D.dustpan_flat(px + f * 12 * s, y - 2 * s, sp, f)
        else:
            pan, pbb, end = D.dustpan_open(px + f * 14 * s, y - 2 * s, sp, f, dust=FORK47_DUST)
        pile += pan
        if FORK47 == "D":
            # a low ragged heap, wider than it is high, with fine grit in it and loose grit on the swept ground behind it; nothing at its ends
            def q(dx, dy):
                return f"{px + f * dx * s:.1f} {y + dy * s:.1f}"
            pile += (f'<path d="M {q(-21, 3)} Q {q(-21.5, -4)} {q(-14.5, -4.5)} Q {q(-11, -10)} {q(-4, -8.5)} Q {q(2, -12.5)} {q(7.5, -7)} '
                     f'Q {q(13, -8.5)} {q(16, -3)} Q {q(21.5, -2.5)} {q(21, 3)} Z" fill="{FORK47_DUST}" stroke="{D.OUT}" '
                     f'stroke-width="{D.OW * 0.6:.1f}" stroke-linejoin="round"/>')
            for k, (dx, dy) in enumerate(((-15, -1), (-10, -4.5), (-6, 0), (-2, -5), (2, -8.5), (4, -1.5), (9, -4), (13, 0), (16.5, -0.5), (-12, 1.2),
                                          (0, 1), (10, 1.2))):
                pile += (f'<circle cx="{px + f * dx * s:.1f}" cy="{y + dy * s:.1f}" r="{(0.75 + (k % 3) * 0.3) * s:.1f}" '
                         f'fill="{C["rock_dark"] if k % 2 else "#d8d4cb"}"/>')
            for k, (dx, dy) in enumerate(((-25, 3.5), (-29, 1.5), (-33, 4), (-27, 6), (-23, 6.5), (-37, 2.5))):
                pile += (f'<circle cx="{px + f * dx * s:.1f}" cy="{y + dy * s:.1f}" r="{(0.9 + (k % 2) * 0.35) * s:.1f}" fill="{FORK47_DUST}" '
                         f'stroke="{D.OUT}" stroke-width="0.9"/>')
        else:
            pile += (f'<path d="M {D.P(px - 18 * s, y + 3 * s)} q {18 * s:.1f} {-26 * s:.1f} {36 * s:.1f} 0 z" fill="{FORK47_DUST}" '
                     f'stroke="{D.OUT}" stroke-width="{D.OW * 0.6:.1f}" stroke-linejoin="round"/>')
            for k, (dx, dy) in enumerate(((-11, -1), (-5, -6), (2, -2), (8, -5), (13, 0), (-1, 0.5), (3, -9), (-8, -3.5))):
                pile += f'<circle cx="{px + f * dx * s:.1f}" cy="{y + dy * s:.1f}" r="{(1.2 + (k % 3) * 0.45) * s:.1f}" fill="{C["rock_dark"] if k % 2 else C["charcoal"]}"/>'
        if FORK47 == "B":
            for dx, dy, rot, col in ((-17, 2.5, 6, "orange"), (9, 2.0, -14, "leaf_brown")):
                pile += D.leaf(px + f * dx * s, y + dy * s, 8.5 * s, 2.4 * s, rot if f > 0 else 180 - rot, C[col])
        marks = "".join(f'<path d="M {D.P(fx - f * (12 + 10 * k) * ms, y + (2 + 3 * k) * ms)} q {-f * 22 * ms:.1f} {-4 * ms:.1f} {-f * 46 * ms:.1f} 0" fill="none" stroke="{D.OUT}" stroke-width="2" stroke-opacity="0.45" stroke-linecap="round"/>' for k in range(3))
        bb = (min(px - 28 * s, fx - f * 80 * ms, pbb[0]), min(y - 35 * s, pbb[1]), max(px + 28 * s, fx - f * 80 * ms, pbb[2]), max(y + 5 * s, pbb[3]))
        self.ground_bb = (min(px - 22 * s, pbb[0]), min(y - 15 * s, pbb[1]), max(px + 22 * s, pbb[2]), max(y + 5 * s, pbb[3]))
        self.heap_x, self.pan_end, self.pan_back = px, end, back if flat89 else y - 2 * s - 14 * sp
        return pile, marks, bb

    def place(self):
        if SCN.PLACEMENT_REV < 6:
            return super().place()
        sc = self.sc
        if SCN.PLACEMENT_REV >= 33 and _windy(sc, self):
            # revision 33: nor a pile swept or raked in the wind ("the wind is strong enough to blow the cap and washing sideways,
            # yet the woman's pile of leaves stays neatly in place"), as revision 32 keeps water out of it
            return False
        # revision 6: on the path or pavement, with the dust heap ahead of the tines reserved as part of
        # the event (a heap that did not fit was simply left out, and a fork with nothing swept is a rake)
        from .settings import on_path
        sc = self.sc
        A = sc.S.anchors.get("path")
        if A:
            cands = [q for q in self.stand_spots(x_range=(A["x0"] - 60, A["x1"] + 60), y_range=(A["y0"], A["y1"]), n=120) if on_path(A, q[0], q[1], 14)]
        else:
            cands = self.stand_spots(n=100)
        ep = sc.eid("sweeper")

        def extras(p):
            fx, _ = p.anchor("fork_tip")
            if A and not on_path(A, fx, p.Y, 6):
                return None
            pb = self.pile_geom(p)[2]
            if SCN.PLACEMENT_REV >= 35 and not sc.feet_clear_of(self.ground_bb, ignore=(ep,)):
                # revision 35: nobody's feet on the heap or the dustpan ("Pointing woman's feet seem to stand on the red dustpan")
                return None
            if SCN.PLACEMENT_REV >= 8 and A:
                # revision 8: the heap itself on the paving too (on the grass it read as a dug-up clod)
                f_ = 1 if fx > p.X else -1
                if SCN.PLACEMENT_REV >= 44 and FORK47 != "O":
                    # revision 44 (templates.FORK47): the heap where it now lies, and the whole pan, on the paving
                    # (v0.89, PANFLAT: the lying handle's end, and its shadow, clear of the paving's edge)
                    m89 = 8 if SCN.sw89("PANFLAT") != "O" else 4
                    if not (on_path(A, self.heap_x, p.Y, 10) and on_path(A, self.pan_end, p.Y, m89) and on_path(A, self.pan_end, self.pan_back, m89)):
                        return None
                elif not on_path(A, fx + f_ * 24 * sz(p.Y) * 1.7, p.Y, 10):
                    return None
            if SCN.PLACEMENT_REV >= 8:
                # revision 8: the tines and the dust on plain paving, clear of the stepping stones (sweeping
                # among the stones read as jabbing at them, a digging tool)
                for st in A.get("stones", ()) if A else ():
                    g = (st[0] - 14, st[1] - 12, st[2] + 14, st[3] + 12)
                    if sc.overlap(pb, g) > 0 or (g[0] <= fx <= g[2] and g[1] - 20 <= p.Y <= g[3] + 20):
                        return None
            return [pb]
        f0 = sc.rng.choice([1, -1])
        p = self.place_with(ep, self.vp, cands, want_face=f0, extras=extras, xlimit=0.08) or \
            self.place_with(ep, self.vp, cands, want_face=-f0, extras=extras, xlimit=0.08)
        if not p:
            return False
        self.items(ep)
        return True

    def items(self, ep):
        sc = self.sc
        if SCN.PLACEMENT_REV >= 6:
            pile, marks, bb = self.pile_geom(sc.assets[ep])
            sc.svg(sc.eid("sweptpile"), "Swept-up dust and leaves by a dustpan" if SCN.PLACEMENT_REV >= 44 and FORK47 == "B" else
                   "Swept-up dust and grit by a dustpan" if SCN.PLACEMENT_REV >= 44 and FORK47 == "D" else "Swept-up dust and grit",
                   pile + marks, sc.assets[ep].Y + 1, bb, "setting")
            if SCN.PLACEMENT_REV >= 35:
                # revision 35: a thing on the ground that no one placed later stands on
                sc.groundthings.append((self.ground_bb, sc.placing))
            self.act(self.p, "sweeping", ["sweeping", "sweeping the path", "sweeping the ground", "cleaning"], "sweeping", [ep])
            self.contra("Something is wrong with what the person is sweeping with",
                        "The person is sweeping with a giant fork instead of a broom",
                        ["the broom is strange", "something's wrong with the broom", "that's odd", "a fork is not for sweeping"],
                        ["sweeping with a fork", "a fork instead of a broom", "you can't sweep with a fork", "a giant fork", "a huge dinner fork"], "fork", [ep])
            return
        if SCN.PLACEMENT_REV >= 5:
            # a small pile of leaves and dust pushed ahead of the tines, with sweep marks behind them
            p = sc.assets[ep]
            fx, fy = p.anchor("fork_tip")
            s = sz(p.Y)
            f = 1 if fx > p.X else -1
            px = fx + f * 30 * s
            # a loose heap of leaves with a puff of dust over it (on a pale base the heap read as a plate)
            pile = ""
            for i, (dx, dy, col) in enumerate(((-18, -3, "orange"), (-6, -9, "grass_dark"), (8, -4, "wood"), (2, 0, "orange"), (-12, 2, "grass_dark"),
                                                (16, -1, "yellow"), (-1, -14, "wood"), (12, -10, "orange"))):
                pile += D.ell(px + dx * s, p.Y + dy * s, 7.5 * s, 3.8 * s, C[col], D.OW * 0.5, rot=35 * (i - 3))
            pile = "".join(f'<circle cx="{px + dx * s:.1f}" cy="{p.Y + dy * s:.1f}" r="{r * s:.1f}" fill="#b9b2a4" fill-opacity="0.45"/>'
                           for dx, dy, r in ((-20, -18, 9), (-6, -24, 11), (10, -20, 9), (22, -12, 7))) + pile
            marks = "".join(f'<path d="M {D.P(fx - f * (14 + 10 * k) * s, p.Y + (2 + 3 * k) * s)} q {-f * 22 * s:.1f} {-4 * s:.1f} {-f * 46 * s:.1f} 0" fill="none" stroke="{D.OUT}" stroke-width="2" stroke-opacity="0.45" stroke-linecap="round"/>' for k in range(3))
            bb = (min(px - 32 * s, fx - f * 80 * s), p.Y - 16 * s, max(px + 32 * s, fx - f * 80 * s), p.Y + 14 * s)
            if sc.fits(bb, limit=0.08, ignore=(ep,)):
                sc.svg(sc.eid("sweptpile"), "Swept-up leaves and dust", pile + marks, p.Y + 1, bb, "setting")
        self.act(self.p, "sweeping", ["sweeping", "sweeping the path", "cleaning"], "sweeping", [ep])
        self.contra("Something is wrong with what the person is sweeping with",
                    "The person is sweeping with a giant fork instead of a broom",
                    ["the broom is strange", "something's wrong with the broom", "that's odd"],
                    ["sweeping with a fork", "a fork instead of a broom", "you can't sweep with a fork"], "fork", [ep])


class BucketHat(T):
    id = "bucket_hat"
    kind = "contradiction"
    domain = "functional"
    # revision 27: never under storm clouds ("she is wearing it as a makeshift rain hat because of the clouds")
    sky = "clear" if SCN.PLACEMENT_REV >= 27 else None
    units, content = 1, 1

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.vp = sc.need(self.p, "bucket_hat", sc.rng.choice(["content", "smile", "neutral"]), 45)

    def place(self):
        sc = self.sc
        ep = sc.eid("buckethead")
        if not sc.try_put(ep, self.vp, self.stand_spots(), want_face=sc.rng.choice([1, -1])):
            return False
        self.act(self.p, "standing with hands on hips", ["standing", "standing there", "hands on hips"], "standing", [ep])
        self.contra("Something is wrong with what the person has on their head",
                    "The person is wearing a bucket as a hat",
                    ["funny hat", f"something on {pron(sc, self.p)['p']} head" if SCN.sw56("PRON") != "O" else "something on his head", "that's strange"],
                    ["bucket on the head", "wearing a bucket", "a bucket is not a hat"], "bucket", [ep])
        return True


class _HandZone56(tuple):
    """v0.56 (the switch BOXHAND): a floating box's zone for raised hands, kept in sc.airzones so that it goes with the layout. As a box it
    is empty (no figure's box overlaps it); its `hand` is the zone no raised hand may be in."""
    def __new__(cls, hand):
        z = super().__new__(cls, (1e9, 1e9, -1e9, -1e9))
        z.hand = tuple(hand)
        return z


def raised_hands56(q):
    """v0.56: the hands of a person that are raised to the eyes' height or above (a wave, a point up, a reach, a throw, a catch)."""
    if not getattr(q, "family", "").startswith("person."):
        return []
    eyes = [q.anchor(a)[1] for a in ("eye_L", "eye_R") if q.has_anchor(a)]
    b = q.bbox()
    ref = min(eyes) if eyes else b[1] + 0.14 * (b[3] - b[1])
    hands = [q.anchor(a) for a in ("fingertip_L", "fingertip_R", "hand_L_grip", "hand_R_grip", "release") if q.has_anchor(a)]
    return [h for h in hands if h[1] <= ref]


def hand_clear56(sc, q):
    """v0.56 (BOXHAND): True unless a raised hand of q lies in the zone a floating box has left for raised hands. The box asks it of the
    figures placed before it; for a figure placed after it (the waver and the storm pointer always are) the scene must ask (Scene.fits)."""
    hs = None
    for z in getattr(sc, "airzones", ()):
        hz = getattr(z, "hand", None)
        if hz is None:
            continue
        hs = raised_hands56(q) if hs is None else hs
        if any(hz[0] <= x <= hz[2] and hz[1] <= y <= hz[3] for x, y in hs):
            return False
    return True


class FloatingBox(T):
    id = "floating_box"
    kind = "contradiction"
    domain = "physical"
    # nor under a gust of wind, which would explain it; revision 50 (REACH, the tag jump_box): nor with a child jumping for joy, whose
    # raised arms had thrown the box or were about to catch it to both readers of the bench's new picture
    exclusive = _Ex56(("box_prop", "wind"), ("jump_box",), "REACH")
    # not on the playground: its frames leave no clear air at eye level, and a box beside a slide or a
    # swing read as resting on it
    settings = ("garden", "park", "street")
    units, content = 1, 1

    # v0.60 (the scene's switch ONEBIRD of sw60; vision/flaws_v059.md, "Not done"): the box with a bird at rest on it, in a picture where another
    # event already has a small bird that sits or takes food. "O": v0.59's, nothing keeps the two apart. "B": the set is refused when it is
    # cast, so a free plan draws another and a forced set fails at once. "C": the box is drawn as v0.58 had it, tilted and with no bird.
    # In the street the box has no bird (BOX, v0.59), so the street is left alone.
    ONEBIRD60 = ("bird_perched", "bird_steals", "cat_stalks_bird")

    def _two_birds60(self):
        sc = self.sc
        others = [i for i in self.ONEBIRD60 if i in getattr(sc, "picked_ids", ())]
        return others if sc.setting_id != "street" and SCN.sw59("BOX") in ("B", "C") else []

    def bind(self):
        if SCN.sw60("ONEBIRD") == "B" and self._two_birds60():
            raise PlacementError("floating_box and %s: two small birds at rest in one picture (ONEBIRD)" % " and ".join(self._two_birds60()))

    def place(self):
        sc = self.sc
        for X, Y in self.stand_spots(y_range=(sc.S.horizon + 110, sc.S.horizon + 240), n=80):
            s = sz(Y)
            k = s * self.k3(1.35, 1.05, 0.85)
            # the box hangs at about eye level (the horizon), so its underside shows; lower down it
            # read as a box standing further back on the ground
            lift = max(120 * s, Y - (sc.S.horizon + 12))
            if SCN.PLACEMENT_REV >= 10 and "fence_top" in sc.S.anchors:
                # revision 10: in the garden the box hangs above the fence, against the trees beyond it
                # (with its bottom edge at the foot of the fence it read as "tipped over and resting at the
                # foot of the fence"; in front of the boards it could hang on them)
                lift = max(lift, Y - (sc.S.anchors["fence_top"]["y"] - 75))
                tl = [e["bbox"][1] for e in sc.S.elements if e["id"] == "tree_line" and e.get("bbox")]
                if SCN.PLACEMENT_REV >= 11 and tl:
                    # revision 11: and clear above the row of trees beyond the fence, in open sky (its lower edge on
                    # the treetops read as "resting at a tilt on top of the hedge")
                    lift = max(lift, Y - (min(tl) - 40 - 26 * k))
            # revision 11: no ground shadow under a box raised high (it read as a shadow with nothing above it)
            col_ = sc.rng.choice([C["wood_light"], C["khaki"]])
            tilt_ = sc.rng.choice([-1, 1]) * self.k3(16, 12, 9)
            if SCN.PLACEMENT_REV >= 39 and BOX41 == "L":
                # revision 39: level, with the draws kept (tilted, it was "tilted as if tumbling", and its unsure sections offered "falling or
                # thrown in", two pictures of three)
                tilt_ = 0.0
            # v0.59 (the scene's switch BOX of sw59; vision/flaws_v058.md R2: "floating/falling" in the description itself, twice in five
            # pictures). The list asked for a level box with its underside showing over open sky: that is BOX41 "L", read on v0.41's bench and
            # not taken (above), and a shadow on the grass far below the box was "a shadow with nothing above it" (revision 11). What no
            # drawing of the box has had is a sign that it stays where it is. "B": level, the draws kept, and a bird at rest on its top
            # (draw.box_bird59). "C": the bird on v0.58's tilted box. "D": level and nothing else, which is BOX41 "L" again, for an arm
            # of a bench. "O": v0.58's box.
            # A level box hangs in open sky or keeps its tilt. In the garden it is above the treetops already (revision 11). In the park
            # it hung across the horizon, where v0.41's level box "sits at the far end of the path", and with a bird on it it is a box on
            # the far lawn: there it now hangs clear above the hills and the far trees, as in the garden. The street has no open sky
            # under the picture's top, and a level box before a shop front could be fixed to it: there "B" and "D" keep v0.58's tilt.
            # In a record of revision 53 the rules below are asked of the box with its bird; in v0.58's records, built again for a bench
            # (TPDB_REV59=52), of v0.58's box, so that every picture comes back on its own plan (the bird stands 30 units above that box).
            box59 = SCN.sw59("BOX")
            if SCN.sw60("ONEBIRD") == "C" and self._two_birds60():
                box59 = "O"         # (v0.60: no second bird at rest, see ONEBIRD60)
            sky59 = "fence_top" in sc.S.anchors
            if box59 in ("B", "D") and not sky59:
                far59 = [e["bbox"][1] for e in sc.S.elements if e["id"] in ("hills", "tree_line") and e.get("bbox")]
                if sc.S.id == "park" and far59:
                    lift = max(lift, Y - (min(far59) - 40 - 26 * k))
                    sky59 = True
            if box59 == "B" and not sky59:
                # (the coordinator's, after the bench: in the street "B" is v0.58's box, tilted and with no bird. A bird on the tilted
                # box is "C", which the bench did not take: falling beside floating in 18 readings of 18, and "the bird carries the
                # box" offered in 5)
                box59 = "O"
            if box59 in ("B", "D") and sky59:
                tilt_ = 0.0
            # v0.63 (the scene's switch BOXLID; vision/flaws_v062.md R6): "B" a lid on the box (draw.BOXLID63); its own box is the same. "O": v0.62's
            svg, bb = D.floating_crate(X, Y, k, lift=lift, col=col_, tilt=tilt_, ground_shadow=SCN.PLACEMENT_REV < 11 or lift < 160 * s,
                                       **({"lid63": True} if SCN.sw63("BOXLID") != "O" else {}))
            if box59 in ("B", "C"):
                # the bird looks away from the box's side face, or the other way where the sun or a cloud would touch it (neither is
                # in a rule of the box: the sun's ray ended at the beak in v0.58's picture 65 built again). With both ways taken
                # the place is refused in a record of revision 53, and the first way is drawn in v0.58's. (3 units of air round the
                # bird: with 10 a garden set with washing, a kicked ball and a perched bird placed on 0 seeds of 12 for 3, the
                # garden's box hanging just under the clouds and the sun; with 3, on 3.)
                for f59 in (-1, 1, 0):
                    bird59, bbb59 = D.box_bird59(X, Y, k, lift=lift, tilt=tilt_, f=f59 or -1)
                    if f59 == 0 or sc.setting_clear((bbb59[0] - 3, bbb59[1] - 3, bbb59[2] + 3, bbb59[3]), only=("sun", "clouds_white", "clouds_dark")):
                        break
                if f59 == 0 and SCN.PLACEMENT_REV >= 53:
                    continue
                svg = bird59 + svg
                bbb59 = (min(bb[0], bbb59[0]), min(bb[1], bbb59[1]), max(bb[2], bbb59[2]), bb[3])
                if SCN.PLACEMENT_REV >= 53:
                    bb = bbb59
            if bb[1] < 40 or not sc.fits((bb[0], bb[1], bb[2], Y), limit=0.03):
                continue
            if SCN.PLACEMENT_REV >= 4 and not sc.air_clear((bb[0] - 12, bb[1] - 12, bb[2] + 12, bb[3] + 12), 4):
                continue
            # revision 8: no kite or balloon string passing near it (it seemed to hang from the string)
            if SCN.PLACEMENT_REV >= 8 and any(bb[0] - 30 <= a[0] + (b[0] - a[0]) * k / 24 <= bb[2] + 30 and bb[1] - 30 <= a[1] + (b[1] - a[1]) * k / 24 <= bb[3] + 30
                                              for a, b in getattr(sc, "strings", []) for k in range(25)):
                continue
            # revision 8: well clear of the house and of every standing structure (beside the house corner
            # the box read as stuck in the wall)
            if SCN.PLACEMENT_REV >= 8 and not sc.setting_clear((bb[0] - 45, bb[1] - 45, bb[2] + 45, bb[3] + 30),
                                                               only=("house", "clothesline", "laundry", "swing", "swing_seat", "feeder", "lamp", "tree",
                                                                     "tree_small", "stall", "bench", "slide", "seesaw", "bicycle", "hose_reel")):
                continue
            # nor against a market stall, where it seemed to be sliding off the counter
            if SCN.PLACEMENT_REV >= 4 and any(e["id"] == "stall" and sc.overlap((bb[0] - 20, bb[1] - 20, bb[2] + 20, bb[3] + 20), e["bbox"]) > 0
                                              for e in sc.S.elements if e.get("bbox")):
                continue
            if SCN.PLACEMENT_REV >= 4:
                # nobody may stand close by, under it, or reach toward it (a child jumping beside it
                # seemed to have thrown it)
                zone = (bb[0] - 170 * s, bb[1] - 50 * s, bb[2] + 170 * s, Y + 260 * s)
                # nor in front of a gate, where it seemed to lean on it
                if any(min(bb[2] + 20, g[2]) > max(bb[0] - 20, g[0]) and min(bb[3] + 20, g[3]) > max(bb[1] - 20, g[1])
                       for g in sc.S.anchors.get("no_float", ())):
                    continue
                if any(min(q.bbox()[2], zone[2]) > max(q.bbox()[0], zone[0]) and min(q.bbox()[3], zone[3]) > max(q.bbox()[1], zone[1])
                       for q in sc.assets.values()):
                    continue
                if SCN.sw56("BOXHAND") != "O":
                    # v0.56 (BOXHAND; vision/flaws_v055.md I10): no raised hand anywhere near the box, far beyond the zone no figure may stand
                    # in. A boy waving 190 units to its side and 320 below it had his hand up toward it, and a reviewer had the box
                    # thrown by him. (The box stays tilted and has no shadow on the ground: level, it was no less thrown or falling on
                    # v0.41's bench and once left the air, BOX41; its shadow far below it was "a shadow with nothing above it", revision 11.)
                    hz = (bb[0] - 250 * s, bb[1] - 60 * s, bb[2] + 250 * s, D.H)      # (to the picture's foot: a hand raised below the box points up at it too)
                    if any(hz[0] <= hx_ <= hz[2] and hz[1] <= hy_ <= hz[3] for q in sc.assets.values() for hx_, hy_ in raised_hands56(q)):
                        continue
                    sc.airzones.append(_HandZone56(hz))
                sc.airzones.append(zone)
            if box59 in ("B", "C"):
                eb = sc.svg(sc.eid("floatbox"), "Box floating in the air", svg, Y, bbb59, "scored")
            else:
                eb = sc.svg(sc.eid("floatbox"), "Box floating in the air", svg, Y, bb, "scored")
            # (revision 27: "a box": readers call it cardboard, and two scorers raised the key's "wooden")
            self.ent("There is a box" if SCN.PLACEMENT_REV >= 27 else "There is a wooden box", ["box", "crate", "wooden box", "cardboard box"] if SCN.PLACEMENT_REV >= 27 else ["box", "crate", "wooden box"], "box", [eb])
            self.contra("Something is wrong with the box",
                        "The box is floating in the air with nothing holding it up",
                        ["the box is weird", "something odd about the box", "that box"], ["floating box", "box in the air", "nothing holding it up", "box should fall"], "floating", [eb])
            return True
        return False


# BARROW51 "B" (revision 48; flaws_v050.md R2, square_wheel 0.875 with the screen's one misread): no hose behind, under or beside the barrow or
#   the bicycle with square wheels. The sprinkler's hose ran along the ground behind the barrow's wheel in v0.50's tier-3 garden, and a square
#   with a hose through it "looks like a hose reel or a fan-like grate". The template is placed after every template that lays a hose
#   (planner.realize), and its box keeps off every hose's run on the ground, off the ground no one may stand on (a sprinkler's spray, a
#   tether) and well off the garden's hose reel. "O": revision 47's
#   v0.51: B (bench round 1: with the hose behind the wheel the barrow was also "standing on the hose"; in three cut-outs under the rule the
#   wheel is a wheel that is square, and no reel)
BARROW51 = __import__("os").environ.get("TPDB_BARROW51", "B")


# revision 49 (draw.WHEEL53): the wheelbarrow's square wheel larger
WHEEL53_REV = 49        # (the whole-scene bench sets 48, to build v0.52's own records again with the larger wheel)
# v0.54 (draw.WHEEL54, draw.TREAD54): the revision from which the bicycle's larger square wheels and the barrow tyre's tread would act. Neither was
# taken on v0.54's bench, which set this to 49 to build v0.53's own records again; with both switches at O it does nothing
WHEEL54_REV = 50
# v0.56 (vision/flaws_v055.md R1b; SCN.sw56("BARROW"), drawn by draw._wheelbarrow_stand): the wheelbarrow's square wheel at the plain barrow's
# round wheel's size and place, under the tub's nose on its fork and axle. "B": solid, in the tyre's colour with the hub's grey, so that the
# wheel's shape is the one thing changed; "C": the open square on eight spokes at that size and place. "O": v0.53's larger open square out
# in front of the tub (draw.WHEEL53), which three reviewers of v0.55's four barrows had as a crate, a grate or a window frame beside the barrow.
# v0.56 (G8; SCN.sw56("BARROWCOL")): the barrow's tub in BARROWCOL56 for the grey of every release before. The grey tub is 159 in the grey
# picture (compose.to_gray) on grass at 168; red is 96, which also stands off the park's path at 219. "O": grey.
BARROWCOL56 = "red"
# v0.56 (vision/flaws_v055.md R1a; SCN.sw56("BIKE"), SquareWheel._bike56): the bicycle with square wheels stood on its stand with nobody near it.
# On grass how it stands was doubted in 5 readings of 6 over three screens, and in the busiest picture its wheels were not looked at by
# three readers of three, two of whom had it lying on its side. "H": its owner, a grown figure, stands on its far side and holds its
# handlebar (a new pose of the cast, `hold_bike`, castlib.actions.up_hold_bike), no stand, and the bicycle as large as the hand's height
# asks (0.9 to 1.1 of the scene's scale, where the old drawing's was 1.1), so that the wheels are part of what somebody does. "L": no
# owner; it leans on a wooden post that stands behind its frame, with no stand and a short shadow under each wheel for the one flat
# oval. "H" with nobody free to hold it draws "L". "O": v0.55's bicycle on its stand.
# (The pram pusher's pose, `push`, was tried first for "H": its hands are 0.85 m up, which asks for a bicycle 1.6 times the scene's scale,
# and a bicycle that large, drawn in front of its owner, hid 28 to 31 % of the owner in three pictures of three, over the limit of 20.)
# (A rack hoop behind the square wheels, v0.14, read as "square wheel-holder frames that belong to the rack", and a narrow hoop between
# them as passing through the bicycle: the post's foot is drawn further back than the wheels, and it is one upright, not a frame.)
BIKE56 = dict(pose="hold_bike", grip="bike_grip", behind=8.0, size=(0.8, 1.45), post=146.0)
# v0.58 (the scene's switch BARROW of sw58, values "H" and "HC"; SquareWheel._barrow58, draw.wheelbarrow_held58): the wheelbarrow with the
# square wheel is being wheeled, as the bicycle is held (BIKE56 "H"). Parked at the side it was a prop nobody uses, and its wheel a detail of
# a prop. A grown figure that no event has cast walks behind it between the handles, a hand on each (the dog walker's pose, `walk_dog`:
# a walk with both fists low and a little forward; its hands are 0.60 to 0.73 m up, and the barrow, lifted by its handles so that its legs
# are off the ground, is as large as that height asks: `size` of the scene's scale, where the parked one's is 1.25). "H": v0.57's wheel;
# "HC": the larger wheel of draw.BARROW58_P["C"]. With nobody free to wheel it the barrow is not placed, as the bicycle is not.
# `front`: how far nearer than the barrow's line the figure stands, in units, so that the fists are drawn over the grips. `lane`: how far
# ahead of the wheel the ground is kept clear of other events and of standing things, in units (a walker's own lane is 170 from the foot;
# at 120 v0.57's tier-4 garden set placed the barrow on none of its seeds, at 90 on its third, as with no lane at all).
# v0.88: `walk_barrow`, the dog walker's pose with a hand closed on each grip (assets/hand_model, hand_jobs.SAME): the jointed hands made a leash's
# fist and an open hand of the two mitts that had stood for both.
BARROW58H = dict(pose="walk_barrow", expr="smile", size=(1.1, 1.65), front=3.0, lane=90.0)
# v0.67 (the scene's switch BARROWPOSE of sw67; vision/flaws_v066.md R1): whoever wheels the barrow stands in a pose of its own,
# `push_barrow` (castlib.actions, TPDB_PUSH67: the trunk leans into the push, both arms go down and forward to the grips, the rear leg
# is stretched back and the leading knee bent), and v0.66's turn of the whole figure (BARROW66_LEAN) is not added to it. "O": v0.66's,
# the dog walker's pose turned 7 degrees.
# NOT TAKEN (v0.67's test, vision/isolation_v067.md): not shown. Drawn as v0.66 draws it, the figure pushed the barrow in 24 of 24
# readings of six new pictures in which it goes right (three with the man with the beard); with the new pose in 23 of 24, and two
# readings called the handles stretched. The default is "O", and the release's cast has no `push_barrow`.
BARROW67_POSE = "push_barrow"


def _barrow_pose67():
    """The pose of whoever wheels the barrow: v0.67's own (BARROWPOSE) or the dog walker's (BARROW58H)."""
    return BARROW67_POSE if SCN.sw67("BARROWPOSE") != "O" else BARROW58H["pose"]


class SquareWheel(T):
    id = "square_wheel"
    kind = "contradiction"
    domain = "physical"
    settings = ("garden", "park", "street", "playground")
    units, content = 1, 1

    def bind(self):
        self.thing = "wheelbarrow" if self.sc.setting_id in ("garden", "park") else "bicycle"
        if self.thing == "bicycle" and SCN.PLACEMENT_REV >= 50 and SCN.sw56("BIKE") == "H":
            # revision 50: the bicycle's owner is cast with everybody else, so that a plan with nobody free is planned again
            # (a record of revision 49 built again for the bench casts the owner when the bicycle is placed, _owner56)
            self.own56 = self.sc.person(GROWN, avoid=(SCN.WORKER,))
            self.v56 = self.sc.need(self.own56, BIKE56["pose"], self.sc.rng.choice(["neutral", "smile"]), 90)
        if self.thing == "wheelbarrow" and SCN.PLACEMENT_REV >= 52 and SCN.sw58("BARROW") in ("H", "HC") and SCN.sw56("BARROW") != "O":
            # revision 52 (BARROW58H): whoever wheels the barrow is cast with everybody else, as the bicycle's owner is
            # (a record of revision 51 built again for the bench casts the figure when the barrow is placed, _owner58)
            self.own58 = self.sc.person(GROWN, avoid=(SCN.WORKER,))
            self.v58 = self.sc.need(self.own58, _barrow_pose67(), BARROW58H["expr"], 90)

    def place(self):
        sc = self.sc
        for X, Y in self.stand_spots(y_range=(sc.S.horizon + 120, 975), n=80):
            s = sz(Y)
            f = sc.rng.choice([1, -1])
            if self.thing == "wheelbarrow":
                k56 = {}
                if SCN.sw56("BARROW") != "O":
                    k56["wheel56"] = SCN.sw56("BARROW")         # (draw._wheelbarrow_stand: "B" the solid square, "C" the open one)
                if SCN.sw56("BARROWCOL") != "O":
                    k56["tray"] = C[BARROWCOL56]
                if SCN.sw58("BARROW") != "O" and "wheel56" in k56:
                    # v0.58 (vision/flaws_v057.md R1; draw.BARROW58_P): the barrow's square wheel drawn as the bicycle's is, "B" at the size
                    # it had, "C" larger with the tub raised (its box 8 units taller). "O": v0.57's wheel
                    k56["wheel58"] = SCN.sw58("BARROW")
                if k56.get("wheel58") in ("H", "HC"):
                    # v0.58 (the comment on BARROW58H above): wheeled by a grown figure, or not placed
                    if self._barrow58(X, Y, s, f, k56.get("tray")):
                        return True
                    continue
                svg, bb = D.wheelbarrow(X, Y, s * self.k3(1.5, 1.25, 1.05), square=True, f=f, both=SCN.PLACEMENT_REV >= 7, bracket=SCN.PLACEMENT_REV >= 10, low=SCN.PLACEMENT_REV >= 15,
                                        v20=SCN.PLACEMENT_REV >= 20, v53=SCN.PLACEMENT_REV >= WHEEL53_REV, v54=SCN.PLACEMENT_REV >= WHEEL54_REV, **k56)
                acc, key = ["wheelbarrow", "cart", "barrow"], "wheelbarrow"
            else:
                if SCN.sw56("BIKE") != "O":
                    # v0.56 (R1a, the comment on BIKE56 above): held by its owner, or leaning on a post
                    if self._bike56(X, Y, s, f):
                        return True
                    continue
                # (revision 12: its stand drawn in front, light grey against the dark square wheel; behind the wheel it went unseen
                # and the bicycle "stands upright by itself with no stand or rack". A rack hoop behind it was tried on the bench:
                # its legs on the square wheels made them "square wheel-holder frames that belong to the rack")
                svg, bb = D.bicycle(X, Y, s * self.k3(1.35, 1.1, 0.9), square=True, col=sc.rng.choice([C["red"], C["teal"]]), f=f, wide=SCN.PLACEMENT_REV >= 10,
                                    heavy_stand=SCN.PLACEMENT_REV >= 11, front_stand=SCN.PLACEMENT_REV >= 12, v54=SCN.PLACEMENT_REV >= WHEEL54_REV)
                acc, key = ["bike", "bicycle"], "bike"
            if not sc.fits(bb, limit=0.03):
                continue
            # revision 4: standing free, against nothing (by a slide's ladder it seemed to lean on it)
            if SCN.PLACEMENT_REV >= 4 and not sc.air_clear((bb[0] - 12, bb[1] - 12, bb[2] + 12, bb[3]), 4):
                continue
            # revision 10: wholly on the path or wholly off it. The square wheel is open, and the path's edge
            # seen through it drew a round wheel inside a square ("the wheel sits inside a black square frame")
            if SCN.PLACEMENT_REV >= 10:
                on = {sc.on_element("path", bb[0] + (bb[2] - bb[0]) * i / 6, bb[1] + (bb[3] - bb[1]) * j / 4)
                      for i in range(7) for j in range(1, 5)}
                if len(on) > 1:
                    continue
                # and off the sandbox, the picnic blanket and the pond's rim, ground the clearance check lets
                # people stand by (a barrow's handles over a blanket, a bicycle's wheel over the sandbox's frame)
                if not sc.setting_clear((bb[0] - 10, bb[1], bb[2] + 10, bb[3] + 12), only=("sandbox", "blanket", "pond")):
                    continue
            if SCN.PLACEMENT_REV >= 40 and not sc.setting_clear((bb[0] - 10, bb[1], bb[2] + 10, bb[3] + 12), only=("stall", "bench")):
                # revision 40: and clear of the stall and the bench (in front of the fruit stall's legs, its square wheels among them, the bicycle was
                # "parked against the stall", and nothing wrong with it was seen: v0.42 picture 10)
                continue
            if SCN.PLACEMENT_REV >= 48 and BARROW51 == "B":
                # revision 48 (templates.BARROW51)
                wide = (bb[0] - 16, bb[1], bb[2] + 16, bb[3] + 16)
                bands = list(sc.keepout)
                for k_, v_ in sc.svgs.items():
                    b_ = v_.get("bbox")
                    if k_.startswith("hose") and not k_.startswith(("hose_reel", "hosejoin", "hoseman", "hoseanimal")) and b_:
                        bands.append((b_[0] - 20, b_[3] - 90, b_[2] + 20, b_[3] + 12))
                if any(min(wide[2], k_[2]) > max(wide[0], k_[0]) and min(wide[3], k_[3]) > max(wide[1], k_[1]) for k_ in bands):
                    continue
                if not sc.setting_clear((bb[0] - 60, bb[1] - 20, bb[2] + 60, bb[3] + 30), only=("hose_reel", "hose_tail")):
                    continue
            if SCN.PLACEMENT_REV >= 20:
                # revision 20: nobody's feet on it (a boy's foot over its handles: "about to trip over / run into" them)
                own = getattr(sc, "placing", None)
                if any(self._feet_over(q, bb) for q in sc.assets.values()
                       if q.family.startswith(("person.", "animal.")) and not q.m["variant"].get("airborne")):
                    continue
                sc.groundthings.append((bb, own))
            ew = sc.svg(sc.eid("square"), f"{self.thing.capitalize()} with square wheels", svg, Y, bb, "scored")
            self.ent(f"There is {art(self.thing)} {self.thing}", acc, key, [ew])
            self.contra(f"Something is wrong with the {self.thing}",
                        f"The {self.thing} has square wheels, so it could not roll",
                        ["something's wrong with the wheels", "funny wheels", f"weird {key}"], ["square wheels", "the wheels aren't round", "it can't roll"], "wheel", [ew])
            return True
        if self.thing == "bicycle" and SCN.sw56("BIKE") == "H" and SCN.sw56("BIKEFALL") == "L" and getattr(self, "lay56", None) is sc.rng:
            # v0.56 (BIKE "H"): no spot of this layout had room for the owner as well: the bicycle leans on a post at the first spot that takes it
            for X, Y, s, f, col in self.spots56:
                if self._bike56(X, Y, s, f, col=col, mode="L"):
                    return True
        return False


    @staticmethod
    def _feet_over(q, bb, pad=8):
        b = q.bbox()
        h = b[3] - b[1]
        feet = (b[0], b[3] - 0.14 * h, b[2], b[3] + 4)
        return min(feet[2], bb[2] + pad) > max(feet[0], bb[0] - pad) and min(feet[3], bb[3] + pad) > max(feet[1], bb[1] - pad)

    # ---- v0.56 (R1a, switch BIKE): the bicycle held by its owner ("H") or leaning on a post ("L")
    def _owner56(self):
        """The bicycle's owner, chosen once for this placing from the people no event has cast, by a draw of its own (the scene's own
        stream of draws stays what the old drawing left it, so the rest of a picture built again from its record stays where it was).
        None when nobody is free. From revision 50 the owner is cast in bind(), with everybody else."""
        if not hasattr(self, "own56"):
            sc = self.sc
            rng = __import__("random").Random(f"bike56/{sc.seed}/{sc.setting_id}/{sc.tier}")
            pool = sorted(f_ for f_ in sc.lib.people(GROWN) if f_ not in sc.fams and f_ != SCN.WORKER)
            self.own56 = rng.choice(pool) if pool else None
            if self.own56:
                self.v56 = sc.need(self.own56, BIKE56["pose"], rng.choice(["neutral", "smile"]), 90)
                sc.lib.ensure([self.v56], log=lambda *a: None)      # (cast after the plan's variants were rendered)
        return self.own56

    def _ground56(self, bb):
        """The checks of the old drawing's place (revisions 4, 10, 20, 40 and 48 above), for the new drawing's box."""
        sc = self.sc
        if not sc.fits(bb, limit=0.03):
            return False
        if not sc.air_clear((bb[0] - 12, bb[1] - 12, bb[2] + 12, bb[3]), 4):
            return False
        on = {sc.on_element("path", bb[0] + (bb[2] - bb[0]) * i / 6, bb[1] + (bb[3] - bb[1]) * j / 4) for i in range(7) for j in range(1, 5)}
        if len(on) > 1:
            return False
        if not sc.setting_clear((bb[0] - 10, bb[1], bb[2] + 10, bb[3] + 12), only=("sandbox", "blanket", "pond")):
            return False
        if not sc.setting_clear((bb[0] - 10, bb[1], bb[2] + 10, bb[3] + 12), only=("stall", "bench")):
            return False
        if BARROW51 == "B":
            wide = (bb[0] - 16, bb[1], bb[2] + 16, bb[3] + 16)
            bands = list(sc.keepout)
            for k_, v_ in sc.svgs.items():
                b_ = v_.get("bbox")
                if k_.startswith("hose") and not k_.startswith(("hose_reel", "hosejoin", "hoseman", "hoseanimal")) and b_:
                    bands.append((b_[0] - 20, b_[3] - 90, b_[2] + 20, b_[3] + 12))
            if any(min(wide[2], k_[2]) > max(wide[0], k_[0]) and min(wide[3], k_[3]) > max(wide[1], k_[1]) for k_ in bands):
                return False
            if not sc.setting_clear((bb[0] - 60, bb[1] - 20, bb[2] + 60, bb[3] + 30), only=("hose_reel", "hose_tail")):
                return False
        if any(self._feet_over(q, bb) for q in sc.assets.values()
               if q.family.startswith(("person.", "animal.")) and not q.m["variant"].get("airborne")):
            return False
        return True

    def _bike56(self, X, Y, s, f, col=None, mode=None):
        """One spot for the bicycle of v0.56: (X, Y) is the ground point between its wheels, as for the old drawing. True when it is placed."""
        sc = self.sc
        if col is None:
            col = sc.rng.choice([C["red"], C["teal"]])      # (the scene's own draws as the old drawing makes them: the side, then the colour)
            if getattr(self, "lay56", None) is not sc.rng:
                self.lay56, self.spots56 = sc.rng, []       # (a new layout has a new stream of draws)
            self.spots56.append((X, Y, s, f, col))          # (kept for place()'s second pass, when the owner finds no room)
        mode = mode or SCN.sw56("BIKE")
        if mode != "L" and self._owner56() is None:
            if SCN.sw56("BIKEFALL") != "L":
                return False    # (the release: no bicycle without its owner. Leaning on a post it read worse than on its stand)
            mode = "L"          # nobody is free to hold it: it leans on a post
        for ff in (f, -f):
            p = None
            if mode == "L":
                sb = s * self.k3(1.35, 1.1, 0.9)
                svg, bbp = D.bicycle(X, Y, sb, square=True, col=col, f=ff, wide=True, post56=BIKE56["post"])
                # the bicycle's own box stands free as the old drawing's did; the post's top, above it, only keeps off what is scored and
                # off the standing things of the setting (it may stand before a backdrop)
                bb = (bbp[0], Y - 110 * sb, bbp[2], bbp[3])
                top = (X + ff * 6 * sb - 12 * sb, bbp[1], X + ff * 6 * sb + 12 * sb, bb[1])
                if not sc.fits(top, limit=0.03) or not sc.air_clear((top[0] - 8, top[1] - 8, top[2] + 8, top[3]), 4):
                    continue
            else:
                # the owner stands on the bicycle's far side, a step behind its line, the near hand on the grip; the bicycle is as large as
                # the hand's height asks
                v = self.v56
                mirror = sc.mirror_for(v, ff)
                Yp = Y - BIKE56["behind"] * s
                p = sc.placed(v, X, Yp, mirror, None, "owner56")
                g = p.anchor(BIKE56["grip"])
                sb = (Y - g[1]) / D.BIKE_GRIP56[1]
                if not BIKE56["size"][0] <= sb / s <= BIKE56["size"][1]:
                    continue
                p = sc.placed(v, X + (D.bicycle_grip(X, Y, sb, ff)[0] - g[0]), Yp, mirror, None, "owner56")
                svg, bb = D.bicycle(X, Y, sb, square=True, col=col, f=ff, wide=True, held56=True)
                if not sc.fits(p.bbox(), limit=0.12) or not sc.lanes_ok(p):
                    continue
                if SCN.sw59("OWNER") != "O" and not self._owner_ok59(p, bb):
                    continue        # v0.59 (OWNER): the owner's own ground, and a flown kite's string
            if not self._ground56(bb):
                continue
            own = getattr(sc, "placing", None)
            sc.groundthings.append((bb, own))
            if mode == "L":
                bb = bbp        # (the element's box takes in the post)
            ew = sc.svg(sc.eid("square"), "Bicycle with square wheels", svg, Y, bb, "scored")
            if p is None:
                self.ent("There is a bicycle", ["bike", "bicycle"], "bike", [ew])
            else:
                ep = sc.eid("owner")
                p.id = ep
                sc.assets[ep] = p
                sc.add_lanes(p)
                sc.fams.add(self.own56)
                # (the owner's action names the bicycle: it stands in for "There is a bicycle", so the template's content count stays 1)
                self.act(self.own56, "holding a bicycle", ["holding a bike", "holding a bicycle", "standing with a bike", "with a bike", "has a bike",
                                                           "pushing a bike", "wheeling a bike", "bike", "bicycle"], "bike", [ep, ew])
            self.contra("Something is wrong with the bicycle", "The bicycle has square wheels, so it could not roll",
                        ["something's wrong with the wheels", "funny wheels", "weird bike"], ["square wheels", "the wheels aren't round", "it can't roll"], "wheel", [ew])
            return True
        return False

    # ---- v0.59 (vision/flaws_v058.md R3; the scene's switch OWNER of sw59): the two owners, the bicycle's (_bike56) and the barrow's (_barrow58)
    # Both were already tested as a figure of an event is: scene.fits takes the figure from the box it is given (library.Placed.bbox), so
    # the pond's shore (revisions 10, 19, 45 and 50), the house's edges, the lamp post, the washing and the lanes all held for them. Two
    # things did not. "G": the owner's own ground point, which lies beside the spot that was drawn for the wheel, is one that Scene.spots
    # would offer a figure: walkable (the bicycle's owner was not asked) and nobody's feet there. "S": the owner and the wheeled thing keep
    # OWNER59_GAP off a flown kite's string AS IT IS DRAWN (_kite_string59): scene.fits (revision 9) tests the string's chord, and the curve
    # hangs up to 36 units off it. "B": both. "O": v0.58's, neither.
    # (Scene.spots also keeps a spot 110 units inside the picture's sides. Asked of the owner as well, OWNER59_SIDE, that cost the one seed
    #  of twelve in a park with an angler and a kite whose pusher stands 52 units from the side, and it is no rule of a figure that an
    #  event places beside another: left at 0.)
    OWNER59_SIDE = float(__import__("os").environ.get("TPDB_OWNER59_SIDE", "0"))
    OWNER59_GAP = 14.0      # (what FlyKite keeps between its string and the things placed before it, revision 8)

    def _kite_string59(self):
        """The points of a flown kite's string as FlyKite.place draws it: a curve from the reel to the bridle, bent to the kite's side and
        down. scene.strings keeps its two ends. (The kite caught in a tree lays its line in a scored element whose box nothing may
        stand in, scene.fits: it needs no rule here.)"""
        sc = self.sc
        if not any(t.id == "fly_kite" for t in sc.templates):
            return []
        out = []
        for (sx, sy), (bx, by) in getattr(sc, "strings", []):
            want = 1 if bx >= sx else -1
            cx_, cy_ = (sx + bx) / 2 + want * 40, (sy + by) / 2 + 60
            out += [((1 - t) ** 2 * sx + 2 * (1 - t) * t * cx_ + t * t * bx, (1 - t) ** 2 * sy + 2 * (1 - t) * t * cy_ + t * t * by)
                    for t in (k / 120 for k in range(121))]
        return out

    def _owner_ok59(self, p, bb):
        """v0.59 (OWNER): the placed owner p and the box bb of what the owner wheels pass the two rules of the comment above."""
        sc = self.sc
        mode = SCN.sw59("OWNER")
        if mode in ("B", "G"):
            if not self.OWNER59_SIDE <= p.X <= D.W - self.OWNER59_SIDE or not sc.S.walkable(p.X, p.Y) or not sc.feet_free(p.X, p.Y):
                return False
        if mode in ("B", "S"):
            g = self.OWNER59_GAP
            pts = self._kite_string59()
            if any(b[0] - g <= x <= b[2] + g and b[1] - g <= y <= b[3] + g for b in (p.bbox(), bb) for x, y in pts):
                return False
        return True

    # ---- v0.58 (the scene's switch BARROW, "H" and "HC"; the comment on BARROW58H): the wheelbarrow wheeled by a grown figure
    def _owner58(self):
        """Whoever wheels the barrow, as _owner56 is the bicycle's owner: cast in bind() from revision 52; for a record of revision 51 built
        again for the bench, chosen once here from the grown figures no event has cast, by a draw of its own, so that the rest of the
        picture stays where it was. None when nobody is free."""
        if not hasattr(self, "own58"):
            sc = self.sc
            rng = __import__("random").Random(f"barrow58/{sc.seed}/{sc.setting_id}/{sc.tier}")
            pool = sorted(f_ for f_ in sc.lib.people(GROWN) if f_ not in sc.fams and f_ != SCN.WORKER)
            self.own58 = rng.choice(pool) if pool else None
            if self.own58:
                self.v58 = sc.need(self.own58, _barrow_pose67(), BARROW58H["expr"], 90)
                sc.lib.ensure([self.v58], log=lambda *a: None)      # (cast after the plan's variants were rendered)
        return self.own58

    @staticmethod
    def _hands58(p):
        """The grip points of a placed figure's near hand and far hand (the far one is the deeper in the render)."""
        A = p.m["anchors"]
        a, b = sorted(("hand_L_grip", "hand_R_grip"), key=lambda n_: -A[n_]["depth_m"])
        return p.pt(A[a]["px"]), p.pt(A[b]["px"])

    # v0.66 (BARROWPUSH "B", the comment in _barrow58): how far the barrow's pusher leans into it, in degrees.
    BARROW66_LEAN = float(__import__("os").environ.get("TPDB_BARROW66_LEAN", "7"))

    @staticmethod
    def _lean66(p, deg):
        """v0.66 (BARROWPUSH "B"): turn the placed walker p `deg` degrees (clockwise in the picture) about the foot it has on the ground,
        the lower of its two foot anchors, as library.Placed draws a turned figure (rot)."""
        A = p.m["anchors"]
        p.rot = None
        fx, fy = max((p.pt(A[n_]["px"]) for n_ in ("foot_L", "foot_R")), key=lambda q: q[1])
        p.rot = (deg, fx, fy)

    def _grips67(self, p):
        """v0.67 (BARROWPOSE): the two grip points of whoever wheels the barrow, the one that sets the barrow's size first. In the dog
        walker's pose that is _hands58's order. In the pusher's own pose, where the fists are side by side, it is the hand on the camera's
        side, which is the lower of the two in the picture, as the near handle is."""
        a, b = self._hands58(p)
        return (b, a) if SCN.sw67("BARROWPOSE") != "O" else (a, b)

    def _barrow58(self, X, Y, s, f, tray):
        """One spot for the wheeled barrow: (X, Y) is the ground point under its wheel, as for the parked one. True when it is placed."""
        sc = self.sc
        if self._owner58() is None:
            return False        # (nobody is free to wheel it: no barrow, as there is no bicycle without its owner)
        wheel = "C" if SCN.sw58("BARROW") == "HC" else None
        v = self.v58
        # v0.66 (vision/flaws_v065.md R3; the scene's switch BARROWPUSH of sw66). The figure, its hands on the grips and the barrow are one
        # drawing in both views, each the other's mirror image (v0.65's picture 42 is picture 05 turned over), and the drawing is as the
        # template means it: he faces the wheel, a fist on each grip. In the screens of v0.60 to v0.65 (31 readings, counted by the way
        # the reader has him go) the barrow was pushed in 21 of 21 where he goes left and in 8 of 10 where he goes right; the two that
        # doubted are the last two screens' readers of picture 42 ("his feet and stride seem to point left", v0.64; "he is pulling it
        # rather than pushing it", v0.65). The doubt is the walk's (castlib WALK64, not taken), so the one change offered here needs no
        # new pose: "B" the figure leans into the barrow, turned BARROW66_LEAN degrees about its leading foot toward the wheel (the dog
        # walker's trunk leans 7 as posed), and the barrow follows the hands as it did. "O": v0.65's.
        # (Tried and left, a rule for the side: with the handles to the right only, so that he always goes left, picture 42 is dealt on
        #  another layout, its pusher at the path's edge and the barrow on the grass, and in a park with a dog walker and a reader 2 seeds
        #  of 12 place for 5; with the handles to the right first at each spot, 1 of 24 placed barrows turns, and not picture 42's.)
        lean66 = self.BARROW66_LEAN if SCN.sw66("BARROWPUSH") != "O" and SCN.sw67("BARROWPOSE") == "O" else 0.0      # (v0.67: the new pose leans by itself)
        for ff in (f, -f):
            mirror = sc.mirror_for(v, -ff)          # the figure stands at the handles, on the side ff of the wheel, and faces the wheel
            Yp = Y + BARROW58H["front"] * s
            p = sc.placed(v, X, Yp, mirror, None, "owner58")
            if lean66:
                self._lean66(p, -ff * lean66)
            near, far = self._grips67(p)
            # the barrow is as large as the near hand's height asks, and the figure stands where that hand is on the near grip
            sb = (Y - near[1]) / -D.barrow_grip58(0.0, 0.0, 1.0, ff, wheel)[1]
            if not BARROW58H["size"][0] <= sb / s <= BARROW58H["size"][1]:
                continue
            p = sc.placed(v, X + (D.barrow_grip58(X, Y, sb, ff, wheel)[0] - near[0]), Yp, mirror, None, "owner58")
            if lean66:
                self._lean66(p, -ff * lean66)
            near, far = self._grips67(p)
            svg, bb = D.wheelbarrow_held58(X, Y, sb, ff, far=(far[0] - near[0], far[1] - near[1]), wheel58=wheel, tray=tray)
            if not sc.S.walkable(p.X, p.Y) or not sc.fits(p.bbox(), limit=0.12) or not sc.lanes_ok(p):
                continue
            if SCN.sw59("OWNER") != "O" and not self._owner_ok59(p, bb):
                continue        # v0.59 (OWNER): the owner's own ground, and a flown kite's string
            if not self._ground56(bb):
                continue
            # (the barrow's own lane: the ground ahead of its wheel is kept as clear as the ground ahead of a walker's foot, scene.lanes_ok,
            #  whose lane ends short of the wheel; a pram's reaches past the pram)
            wf = X - ff * 34 * sb
            zl = (max(0.0, min(wf, wf - ff * BARROW58H["lane"] * s)), Y - SCN.LANE50_BACK * s, min(float(D.W), max(wf, wf - ff * BARROW58H["lane"] * s)), Y + 30 * s)
            if any(k_ in sc.ev_of and sc.overlap(zl, a_.bbox()) > 0 for k_, a_ in sc.assets.items()) or not sc.setting_clear(zl, only=sc.LANE_STRUCT) \
                    or any(k_ in sc.ev_of and e_.get("bbox") and e_["role"] in ("scored", "filler", "setting") and sc.overlap(zl, e_["bbox"]) > 0 for k_, e_ in sc.svgs.items()):
                continue
            own = getattr(sc, "placing", None)
            sc.groundthings.append((bb, own))
            sc.lanes.append((zl, own))
            ew = sc.svg(sc.eid("square"), "Wheelbarrow with square wheels", svg, Y, bb, "scored")
            ep = sc.eid("owner")
            p.id = ep
            sc.assets[ep] = p
            sc.add_lanes(p)
            sc.fams.add(self.own58)
            # (as the bicycle's owner: the action names the barrow and stands in for "There is a wheelbarrow", so the template's content
            #  count stays 1)
            self.act(self.own58, "pushing a wheelbarrow", ["pushing a wheelbarrow", "pushing a barrow", "wheeling a wheelbarrow", "pushing a cart", "with a wheelbarrow",
                                                           "has a wheelbarrow", "wheelbarrow", "barrow", "cart"], "wheelbarrow", [ep, ew])
            self.contra("Something is wrong with the wheelbarrow", "The wheelbarrow has square wheels, so it could not roll",
                        ["something's wrong with the wheels", "funny wheels", "weird wheelbarrow"], ["square wheels", "the wheels aren't round", "it can't roll"], "wheel", [ew])
            return True
        return False


class FishInTree(T):
    id = "fish_in_tree"
    kind = "contradiction"
    domain = "biological"
    exclusive = ("tree_canopy",)
    units, content = 1, 1

    def bind(self):
        pass

    def place(self):
        sc = self.sc
        T_ = sc.S.anchors["tree"]
        if "branch" in T_:
            x, y = T_["branch"]
            pts = [(x, y - 16)] + [(sx, sy) for sx, sy in T_["slots"][3:]]
        else:
            pts = list(T_["slots"][3:])
        if SCN.PLACEMENT_REV >= 27 and FISH29 == "B":
            # (well out from the trunk, so the limb shows: on the trunk's own line it "overlaps the tree trunk and the branch with no visible connection to either")
            pts = sorted(pts, key=lambda q: -abs(q[0] - T_["canopy"][0]))
        for (x, y) in pts:
            f67 = sc.rng.choice([1, -1])          # (v0.67: the same draw as before, named for TREEHOLD below)
            svg, bb = D.fish(x, y, self.k3(1.25, 0.9, 0.7), C["orange"], f=f67)
            if not sc.fits(bb, limit=0.03):
                continue
            ef = sc.svg(sc.eid("treefish"), "Fish sitting in the tree", svg, T_["bbox"][3] + 0.6, bb, "scored")
            if SCN.PLACEMENT_REV >= 27 and FISH29 == "B":
                # revision 27: on a limb of the tree, as the ball is (on the leaves it "looks pasted onto the leaves")
                ly_ = y + 13 * self.k3(1.25, 0.9, 0.7)
                lsvg, lbb = _limb_to(T_, x, ly_, 8)
                if SCN.PLACEMENT_REV >= 28 and FISH30 == "E":
                    lsvg, lbb = _limb_to(T_, x, ly_, 8, fork=False, gentle=SCN.PLACEMENT_REV >= 29 and LIMB31 == "L")
                if SCN.sw62("BOUGH") != "O":
                    # v0.62 (BOUGH; _bough62): the branch under the fish from behind the leaves, its end just past the fish
                    k62, g62 = self.k3(1.25, 0.9, 0.7), 1 if x >= T_["canopy"][0] else -1
                    br62, fr62, lbb = _bough62(T_, (x - g62 * 58 * k62, y + 21 * k62), (x + g62 * 47 * k62, y + 20 * k62), 12 * k62)
                    if SCN.sw70("TREEFORK") == "B":
                        # v0.70 (TREEFORK; _fork70): a second arm rises from the branch just past the fish's inner end (its tail or its head),
                        # leaning in toward the trunk and up into the leaves over the branch's root, so the fish lies on a branch that forks; the
                        # branch is v0.69's
                        s70 = (x - g62 * (55 if f67 == g62 else 39) * k62, y + 20.5 * k62)
                        e70 = _fork70_tip(T_, s70, (s70[0] - g62 * 15 * k62, y - 24 * k62), turn=False)
                        br62 += _fork70(s70, e70, 4.4 * k62, 2.0 * k62, 4.4 * k62)
                    lsvg = br62 + fr62
                    if SCN.sw89("BOWER") != "O":
                        lsvg, lbb = _bower89(T_, bb, (x, y + 16 * k62), 12 * k62)         # v0.89 (BOWER)
                    if SCN.sw67("TREEHOLD") != "O":
                        # v0.67 (TREEHOLD; _fish_hold67): no branch; the fish in an opening in the leaves, its belly on a leaf bump. The opening
                        # is the tree's (this element); the bump over the belly is drawn again with the fish. Where the crown has no room, v0.66's
                        h67 = _fish_hold67(T_, x, y, k62, f67)
                        if h67:
                            lsvg = h67[0]
                            sc.svgs[ef]["svg"] = svg + h67[1]
                    if SCN.sw68("TREELEAF") != "O":
                        # v0.68 (TREELEAF; _fish_leaf68): no branch and no opening; leaves of the crown's own green over the fish's belly, drawn with the fish
                        lsvg = ""
                        sc.svgs[ef]["svg"] = svg + _fish_leaf68(T_, x, y, k62, f67)
                if SCN.PLACEMENT_REV >= 28 and FISH30 == "F":
                    # revision 28: the limb runs on past the fish, so the fish lies on it (ending under the fish: "almost looks like it is growing out of the end of the branch")
                    lsvg, lbb = _limb_to(T_, (bb[2] + 16) if x >= T_["canopy"][0] else (bb[0] - 16), ly_ + 3, 9, fork=False, tip=True)
                if SCN.PLACEMENT_REV >= 28 and FISH30 == "G":
                    # revision 28: leaves on the crown as with the ball, so the limb is of a piece with the tree (on a bare crown it was "drawn on top of the leafy crown", "as though cut out of the green leaf mass")
                    tex = _crown_texture(T_, bb, 1.0)
                    if tex:
                        sc.svg(sc.eid("crownleaves"), "Leaves on the tree", _leaf_clusters(T_, tex, "ct%d" % abs(int(x))), T_["bbox"][3] + 0.3, T_["bbox"], "background")
                sc.svg(sc.eid("limb"), "Limb of the tree", lsvg, T_["bbox"][3] + 0.2, lbb, "background")
            self.ent("There is a fish", ["fish", "a fish", "goldfish"], "fish", [ef])
            self.contra("Something is wrong in the tree",
                        "A fish is sitting up in the tree, but fish live in water",
                        ["something in the tree", "the tree looks odd", "what's that in the tree"], ["fish in a tree", "fish can't live in trees", "fish belong in water"], "fish", [ef])
            return True
        return False


SITAIR64_BACK = float(__import__("os").environ.get("TPDB_SITAIR64_BACK", "110"))      # revision 58 (SITAIR "B"): units behind the sitter's back that hold nothing standing


class SittingOnAir(T):
    """Someone sits as if on a chair, but there is nothing under them."""
    id = "sitting_on_air"
    kind = "contradiction"
    domain = "physical"
    units, content = 1, 1

    def bind(self):
        sc = self.sc
        self.p = sc.person(GROWN)
        self.pose = sc.rng.choice(["sit_read", "sit_drink"])
        if SCN.sw64("SITAIR") != "O":
            # revision 58 (SITAIR; castlib.actions.SITAIR64): the sitter's own two poses, leaning back with the legs stretched out in front
            self.vp = sc.need(self.p, {"sit_read": "sit_air_read", "sit_drink": "sit_air_drink"}[self.pose], sc.rng.choice(["focused", "smile", "neutral"]), 45)
        else:
            self.vp = sc.need(self.p, self.pose, sc.rng.choice(["focused", "smile", "neutral"]), 45)

    def place(self):
        sc = self.sc
        ep = sc.eid("airsitter")
        seats = [a for k, a in sc.S.anchors.items() if k in ("bench", "swing", "seesaw", "slide")]

        def clear(p):
            # well away from anything one could sit on, so nobody reads a hidden seat into it
            for a in seats:
                ax = a.get("x0", a.get("cx", a.get("seat", (0, 0))[0] if "seat" in a else a.get("platform", (0, 0))[0]))
                if abs(p.X - ax) < 300:
                    return False
            if SCN.PLACEMENT_REV >= 9:
                # revision 9: and clear of every standing structure (a sitter with his back to a clothesline
                # post seemed to lean on it)
                b = p.bbox()
                if not sc.setting_clear((b[0] - 24, b[1] - 10, b[2] + 24, b[3]), only=HAT_STRUCT9 + ("hose_reel", "bench", "stall")):
                    return False
            if SCN.PLACEMENT_REV >= 25:
                # revision 25: and off the path, whose edge passed for a kerb ("sitting in mid-air or on the edge of the path")
                b = p.bbox()
                if not sc.setting_clear((b[0] - 40, (b[1] + b[3]) / 2, b[2] + 40, b[3] + 16), only=("path",)):
                    return False
            if SCN.PLACEMENT_REV >= 56:
                # revision 56: and off the flower bed, which could pass for a seat (the new place of the pond's bush moved one sitter against it)
                b = p.bbox()
                if not sc.setting_clear((b[0] - 24, b[1], b[2] + 24, b[3] + 16), only=("flowers",)):
                    return False
            if SCN.sw64("SITAIR") == "B":
                # revision 58 (SITAIR "B"; "C" is the new pose with revision 57's places): and nothing that stands within SITAIR64_BACK units of
                # his back, the fence, the house and the street's buildings included (v063 pic_68, a tree's trunk 27 units behind him, and
                # pic_04, his head before the fence: "a wall sit"). His back is the side of his box that his feet are not on
                b = p.bbox()
                if p.anchor("foot_L")[0] + p.anchor("foot_R")[0] > b[0] + b[2]:
                    back = (b[0] - SITAIR64_BACK, b[1] - 10, b[0], b[3])
                else:
                    back = (b[2], b[1] - 10, b[2] + SITAIR64_BACK, b[3])
                if not sc.setting_clear(back, only=HAT_STRUCT9 + ("hose_reel", "bench", "stall", "fence", "buildings", "swingseat")):
                    return False
            return True
        cands = [c for c in self.stand_spots(y_range=(sc.S.horizon + 180, 975), n=120)]
        p = sc.try_put(ep, self.vp, cands, want_face=sc.rng.choice([1, -1]), accept=clear)
        if not p:
            return False
        what = "reading" if self.pose == "sit_read" else "having a drink"
        self.act(self.p, f"sitting and {what}", [f"sitting and {what}", "sitting", what, "reading a book" if self.pose == "sit_read" else "drinking"], "sitting", [ep])
        self.contra("Something is wrong with how the person is sitting",
                    "The person is sitting on nothing: there is no chair or bench under them",
                    ["something odd about how they're sitting", "that person looks strange", "something's missing"],
                    ["sitting on nothing", "there's no chair", "sitting in the air", "invisible chair", "nothing to sit on"], "chair", [ep])
        return True


LADDER50_H = float(__import__("os").environ.get("TPDB_LADDER50_H", "520"))   # revision 50 (LADDER): the ladder's length in units at the front row (300 before)
LADDER50_SKY = float(__import__("os").environ.get("TPDB_LADDER50_SKY", "0.33"))   # the share of the ladder, from its top, that stands against open sky
LADDER50_LEAN = float(__import__("os").environ.get("TPDB_LADDER50_LEAN", "12"))   # its lean in degrees, either way (12 or 16 before)


class LadderNothing(T):
    """A ladder stands leaning against nothing at all."""
    id = "ladder_nothing"
    kind = "contradiction"
    domain = "physical"
    # not on the playground: among its frames there was no open ground for it, and beside the slide it
    # read as the slide's own ladder
    settings = ("park",)
    units, content = 1, 1

    def bind(self):
        pass

    def place(self):
        sc = self.sc
        solid = [e["bbox"] for e in sc.S.elements if e["id"] in ("tree", "tree_small", "lamp", "slide", "swing", "bench", "house", "buildings") and e.get("bbox")]
        if SCN.PLACEMENT_REV >= 18:
            # revision 18: well clear of the bench, behind it too (its feet just behind the backrest, it could be read as
            # "propped on or just behind the bench")
            solid += [(b[0] - 40, b[1] - 80, b[2] + 40, b[3] + 20) for b in (e["bbox"] for e in sc.S.elements if e["id"] == "bench" and e.get("bbox"))]
        if SCN.PLACEMENT_REV >= 20:
            # revision 20: well clear of every other upright, its top too (on the open lawn, its top just below a lamp post's
            # foot, a ladder read as "standing up at a lean ... or lying flat on the grass")
            solid = [(b[0] - 30, b[1] - 30, b[2] + 30, b[3] + 30) for b in solid]
        if SCN.PLACEMENT_REV >= 27:
            # revision 27: and nowhere near a lamp post (36 px from one, it was "meant to lean on the lamp post that is simply drawn too far away from it")
            solid += [(b[0] - LADDER_LAMP29, b[1], b[2] + LADDER_LAMP29, b[3] + 60) for b in (e["bbox"] for e in sc.S.elements if e["id"] == "lamp" and e.get("bbox"))]
        # revision 50 (LADDER): a longer ladder, standing further back, with its top third against the open sky. Revision 20 put the top up
        # past the lawn's far edge so that the ladder plainly stands, and it ended at the hedge's line: "at 800 x 500 it looks propped
        # against the bushes behind it" (a reviewer of v0.55, and two more of the other two pictures; nine readings of nine offered a
        # support behind it)
        ladder50 = SCN.sw56("LADDER") != "O"
        for X, Y in self.stand_spots(y_range=(sc.S.horizon + 90, 780) if ladder50 else (sc.S.horizon + 140, 960), n=200 if SCN.PLACEMENT_REV >= 20 else 100):
            s = sz(Y) * self.k3(1.2, 1.0, 0.85)
            lean = sc.rng.choice([12, 16, -12, -16])
            if ladder50:
                lean = LADDER50_LEAN if lean > 0 else -LADDER50_LEAN
            svg, bb = D.ladder(X, Y, s, lean=lean, h=LADDER50_H) if ladder50 else D.ladder(X, Y, s, lean=lean)
            if SCN.sw63("RUNGS") != "O":
                # v0.63 (the scene's switch RUNGS; vision/flaws_v062.md O10): the rungs in wood behind the rails (draw.ladder rungs63); the same box
                svg, bb = D.ladder(X, Y, s, lean=lean, h=LADDER50_H, rungs63=True) if ladder50 else D.ladder(X, Y, s, lean=lean, rungs63=True)
            if any(sc.overlap(bb, b) > 0 for b in solid):
                continue
            if ladder50 and not sc.setting_clear((min(X, bb[0] + 8 * s) if lean < 0 else bb[2] - 8 * s - 60 * s, bb[1] - 12, (bb[0] + 8 * s + 60 * s) if lean < 0 else bb[2], bb[1] + (bb[3] - bb[1]) * LADDER50_SKY),
                                                 only=("hills", "tree_line", "tree", "tree_small", "lamp", "clouds_white", "clouds_dark", "sun")):
                continue
            # revision 20: and its top up past the lawn's far edge, against the hedge and hills, so it plainly stands
            if SCN.PLACEMENT_REV >= 20 and bb[1] > sc.S.horizon - 20:
                continue
            if not sc.fits(bb, limit=0.03):
                continue
            # revision 18: nor over the pond (its top "appears to stick up into / overlap the pond area")
            if SCN.PLACEMENT_REV >= 18 and not sc.setting_clear((bb[0] - 12, bb[1] - 12, bb[2] + 12, bb[3]), only=("pond",)):
                continue
            if SCN.PLACEMENT_REV >= 11:
                # revision 11: nobody stands beside the ladder, now or later, where they could be holding it up (a
                # man waving right beside its top), as nobody stands by the floating box
                zone = (bb[0] - 110 * s, bb[1] - 30 * s, bb[2] + 110 * s, Y + 40 * s)
                if any(min(q.bbox()[2], zone[2]) > max(q.bbox()[0], zone[0]) and min(q.bbox()[3], zone[3]) > max(q.bbox()[1], zone[1])
                       for q in sc.assets.values()):
                    continue
                sc.airzones.append(zone)
            el = sc.svg(sc.eid("ladder"), "Ladder leaning on nothing", D.shadow(X + lean * 1.6 * s, Y, 80 * s) + svg, Y, bb, "scored")
            self.ent("There is a ladder", ["ladder", "a ladder", "step ladder"], "ladder", [el])
            self.contra("Something is wrong with the ladder",
                        "The ladder is leaning on nothing, so it should fall over",
                        ["the ladder is odd", "something strange about the ladder", "that ladder"],
                        ["leaning on nothing", "nothing holding it up", "it should fall", "not against anything", "ladder standing by itself"], "ladder", [el])
            return True
        return False


class DogReading(T):
    """A dog sits holding an open newspaper, reading it."""
    id = "dog_reading"
    kind = "contradiction"
    domain = "biological"
    units, content = 1, 1
    exclusive = _Ex44(())

    def bind(self):
        sc = self.sc
        # revision 9: the floppy-eared brown dog where it is free (the white dog's pointed ears read as a
        # goat's or a cat's)
        self.d = sc.animal(["dog"], prefer=("animal.dog_01",) if SCN.PLACEMENT_REV >= 9 else ())
        # revision 4: sitting up with the front paws raised, holding the paper (sitting with the paws
        # on the ground, the paper seemed to stand up by itself)
        self.hold = SCN.PLACEMENT_REV >= 4
        # revision 41 (templates.READ43 "A"): lying down over a paper laid on the ground
        # revision 42 (templates.READ44 "A" or "G"): sitting up again, the paper hung from its raised forepaws ("G" in reading glasses)
        self.r44 = SCN.PLACEMENT_REV >= 42 and READ44 in ("A", "G")
        if self.r44 and self.d != "animal.dog_01":
            # (the tan dog only: the white dog's raised paws are too low to hang a paper clear of the ground, and figure-review-v043.md item 7
            # asks for one dog reading everywhere)
            raise PlacementError("the reading dog is the tan dog (templates.READ44)")
        self.down = SCN.PLACEMENT_REV >= 41 and READ43 == "A" and not self.r44
        # revision 44 (templates.READ47 "B"): a pose of its own, the paper in the dog's own drawing
        self.r47 = self.r44 and SCN.PLACEMENT_REV >= 44 and READ47 == "B"
        if self.r47:
            self.vd = sc.need(self.d, "sit_read", "read", 90)
            return
        self.vd = sc.need(self.d, "down_read" if self.down else ("sit_up_hold" if self.hold else "sit_look_down"),
                          "read" if self.r44 and READ44 == "G" else "neutral", 90)

    def place(self):
        sc = self.sc
        ed = sc.eid("readingdog")

        def paper43(d, f, s):
            # revision 41 (templates.READ43)
            (ax, ay), (bx, by) = d.anchor("paw_FL"), d.anchor("paw_FR")
            px, py = (ax + bx) / 2, (ay + by) / 2
            k = s * 1.05
            if READ43 == "A":
                # "A": laid open flat on the ground, its near edge under the forepaws, foreshortened and slanted as the ground is (bench round 1: drawn
                # squarely and small it was "an open book", "flat ... or upright and open toward the viewer"; round 2 set further out, the dog looked "past" it)
                k = s * 1.30
                cx, cy = px + f * 30 * s, py + 5 * s
                svg0, bb0 = D.newspaper(cx, cy, k, f, style=8)
                sq, t = 0.42, -0.55 * f
                svg = f'<g transform="matrix(1 0 {t:.3f} {sq} {-t * cy:.2f} {cy * (1 - sq):.2f})">{svg0}</g>'
                pts = [(x_ + t * (y_ - cy), cy + sq * (y_ - cy)) for x_ in (bb0[0], bb0[2]) for y_ in (bb0[1], bb0[3])]
                bb = (min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts))
                if not sc.S.walkable(cx, bb[3] - 2) or sc.S.in_soft(cx, bb[3] - 2):
                    return None
            else:
                # "B": its foot on the ground in front of the dog, its top under the forepaws, leaning back on them
                fx, fy = px + f * 44 * s, d.Y + 2 * s
                tx, ty = px + f * 4 * s, py + 4 * s
                L = math.hypot(tx - fx, fy - ty)
                k = max(0.85 * k, min(1.3 * k, L / 58))
                cx, cy = (fx + tx) / 2, (fy + ty) / 2
                ang = math.degrees(math.atan2(tx - fx, fy - ty))
                svg0, _ = D.newspaper(cx, cy, k, f, style=8)
                svg = f'<g transform="rotate({ang:.2f} {cx:.2f} {cy:.2f})">{svg0}</g>'
                w, h = 74 * k / 2, 58 * k / 2
                ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                pts = [(cx + dx * ca - dy * sa, cy + dx * sa + dy * ca) for dx in (-w, w) for dy in (-h - 8 * k, h + 8 * k)]
                bb = (min(q[0] for q in pts) - 3, min(q[1] for q in pts), max(q[0] for q in pts) + 3, max(q[1] for q in pts))
            self.np = (svg, bb)
            if not sc.air_clear((bb[0] - 10, bb[1] - 10, bb[2] + 10, bb[3] + 4), 4):
                return None
            return [bb]

        def paper44(d, f, s):
            # revision 42 (templates.READ44): hung from the raised forepaws by its top edge, the paws a little inside its near edge, as large as its
            # foot's clearance of the ground allows (from 1.30 times the v0.42 paper down to 1.05, v0.42's size)
            (ax, ay), (bx, by) = d.anchor("paw_FL"), d.anchor("paw_FR")
            px, top = (ax + bx) / 2, min(ay, by) + 2 * s
            for kf in (1.30, 1.20, 1.10, 1.05):
                k = s * kf
                w, h = 74 * k, 58 * k
                cx, cy = px - f * 9 * s + f * w / 2, top + h / 2
                svg, bb = D.newspaper(cx, cy, k, f, style=8)
                if READ44T == "T":
                    # (bench round 2: tilted about the paws, its far side sagging as a sheet held at one end does; hung square it "stands upright
                    # on its own" or "floats slightly above the grass", four of six round-1 readings)
                    ang = f * 9.0
                    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                    pts = [(px + (x_ - px) * ca - (y_ - top) * sa, top + (x_ - px) * sa + (y_ - top) * ca) for x_ in (bb[0], bb[2]) for y_ in (bb[1], bb[3])]
                    bb = (min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts))
                    if bb[3] <= d.Y - 2 * s:        # (the box is the paper's grown by 8 px: its lowest corner about 10 px clear of the ground)
                        svg = f'<g transform="rotate({ang:.2f} {px:.2f} {top:.2f})">{svg}</g>'
                        if READ45 == "B":
                            svg = f'<g transform="translate({-f * READ45_IN * s:.2f} {-READ45_UP * s:.2f})">{svg}</g>'
                        break
                elif cy + h / 2 + 6 * k <= d.Y - 12 * s:
                    break
            else:
                return None
            self.np = (svg, bb)
            if not sc.air_clear((bb[0] - 10, bb[1] - 10, bb[2] + 10, bb[3] + 4), 4):
                return None
            return [bb]

        def paper47(d, f, s):
            # revision 44 (templates.READ47): the paper the dog holds, by its four corners
            pts = [d.anchor(k) for k in ("paper_a", "paper_b", "paper_c", "paper_d")]
            bb = (min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts))
            self.np = ("", bb)
            self.quad = pts
            if not sc.air_clear((bb[0] - 10, bb[1] - 10, bb[2] + 10, bb[3] + 4), 4):
                return None
            return [bb]

        def paper(d):
            f = d.facing() or 1
            s = sz(d.Y)
            if self.r47:
                return paper47(d, f, s)
            if self.r44:
                return paper44(d, f, s)
            if SCN.PLACEMENT_REV >= 41 and READ43 in ("A", "B"):
                return paper43(d, f, s)
            if self.hold:
                (ax, ay), (bx, by) = d.anchor("paw_FL"), d.anchor("paw_FR")
                px, py = (ax + bx) / 2, (ay + by) / 2
                k = s * 1.05
                # the paper's near edge sits just under the paws; one paw grips its upper part, the other
                # its lower part, drawn over the paper
                svg, bb = D.newspaper(px + f * (74 * k / 2 - 5 * s), py + 8 * s, k, f, style=8 if SCN.PLACEMENT_REV >= 24 else 7 if SCN.PLACEMENT_REV >= 7 else 6)
                col = d.color_at("paw_FL")
                if SCN.PLACEMENT_REV >= 9:
                    col = C["white"]        # revision 9: white paws, like the feet (dark grey ones read as hands)
                if SCN.PLACEMENT_REV >= 23 and D.PAW25 != "O":
                    col = {"animal.dog_01": C["tan"]}.get(d.family, C["white"])
                if SCN.PLACEMENT_REV >= 23 and D.PAW25 == "C":
                    pass                    # revision 23: the dog's own paws rest on the paper, which is drawn behind it
                elif SCN.PLACEMENT_REV >= 7:
                    # revision 7: paws with toes, gripping the edge (plain round paws read as ring-binder holes)
                    for dy in (-8, 18):
                        cx_, cy_ = px + f * 1 * s, py + dy * s
                        svg += D.ell(cx_, cy_, 10 * s, 7.5 * s, col, D.OW * 0.8)
                        if SCN.PLACEMENT_REV >= 23 and D.PAW25 == "A":
                            continue
                        svg += "".join(D.line(cx_ + f * 3 * s, cy_ + t * s, cx_ + f * 9 * s, cy_ + t * 1.3 * s, D.OUT, 1.8 * s) for t in (-3.5, 0, 3.5))
                else:
                    svg += "".join(D.ell(px + f * 1 * s, py + dy * s, 8 * s, 6.5 * s, col, D.OW * 0.8) for dy in (-8, 18))
                self.np = (svg, bb)
                # a paper against a lamp post read as a notice pinned to it
                if not sc.air_clear((bb[0] - 10, bb[1] - 10, bb[2] + 10, bb[3] + 4), 4):
                    return None
                return [bb]
            mx, my = d.anchor("mouth")
            self.np = D.newspaper(mx + f * 14 * s, my + 44 * s, s * 1.05, f, style=7 if SCN.PLACEMENT_REV >= 7 else 6)
            return [self.np[1]]
        # revision 4: the paper keeps clear of every other scored thing (laid over a parcel, it read as part of it)
        xl = 0.05 if SCN.PLACEMENT_REV >= 4 else 0.3
        y_lo = sc.S.horizon + 150
        if self.r44:
            y_lo = max(y_lo, sc.S.horizon + 0.45 * (975 - sc.S.horizon))     # revision 42 (templates.READ44): in the front half
        spots = self.stand_spots(y_range=(y_lo, 975))
        if SCN.PLACEMENT_REV >= 41 and TRIP43 == "B":
            spots = [(X, Y) for X, Y in spots if not _reader_near43(sc, X, Y)]     # revision 41 (templates.TRIP43)
        if self.r44:
            # (off the path, and at least 400 px from any other dog)
            spots = [(X, Y) for X, Y in spots if not sc.on_element("path", X, Y)
                     and not any(q.family.startswith("animal.dog") and abs(q.X - X) < 400 for q in sc.assets.values())]
        d = self.place_with(ed, self.vd, spots, want_face=sc.rng.choice([1, -1]), extras=paper, limit=0.12, xlimit=xl, ground_extras=False)
        if not d:
            return False
        if self.r44:
            sc.no_dog.append((d.X - 400, d.Y - 140, d.X + 400, d.Y + 90))
        svg, bb = self.np
        down = self.down
        en = sc.svg(sc.eid("newspaper"), "Newspaper open on the ground under the dog's paws" if down else "Newspaper held by the dog", svg,
                    d.Y - 1 if (SCN.PLACEMENT_REV >= 23 and D.PAW25 == "C") or self.r44 else d.Y + 1, bb, "scored")
        if self.r47:
            sc.svgs[en]["part_of"] = ed
            sc.svgs[en]["mask_svg"] = '<polygon points="%s" fill="#000"/>' % " ".join(f"{x:.2f},{y:.2f}" for x, y in self.quad)
        dn = sc.name(self.d)
        if down:
            it = self.ent(f"A {dn} is lying down with its paws on an open newspaper", [f"{dn} lying down", f"{dn} with a newspaper", f"{dn} lying on a newspaper",
                                                                                         f"{dn} looking at a newspaper"], "dog", [ed, en], animate=True)
        else:
            it = self.ent(f"A {dn} is sitting up holding a newspaper", [f"{dn} sitting", f"{dn} with a newspaper", f"{dn} holding a paper"], "dog", [ed, en], animate=True)
        it["type"] = "action"
        self.contra(f"Something is wrong with the {dn}",
                    f"The {dn} is reading a newspaper, but dogs can't read",
                    [f"the {dn} is strange", f"something odd about the {dn}", "that's funny"],
                    ["dog reading", "dogs can't read", "a dog reading the paper", "reading the newspaper"], "newspaper", [ed, en])
        return True


CONTRADICTIONS = [WaterUpward, PanWatering, SweepFork, BucketHat, FloatingBox, SquareWheel, FishInTree, SittingOnAir, LadderNothing, DogReading]
for _c in CONTRADICTIONS:
    _c.kind = "contradiction"

# features each template needs, per setting (beyond the setting's defaults)
for _c in EVENTS + MODULES + CONTRADICTIONS:
    if not _c.needs:
        _c.needs = {}
TREE_SETTINGS = ("garden", "park", "street")
ALL_TEMPLATES = {c.id: c for c in EVENTS + MODULES + CONTRADICTIONS}

# phrase used when a template's main object is a setting entity: that entity is not scored separately


# static item signatures (type, chain) per template, used for counting combinations and for
# planning isomorphs before anything is placed; checked against the items templates really emit
A0, E0, I1, I2 = ("action", 0), ("entity", 0), ("inference", 1), ("inference", 2)
CN, CE = ("contradiction_notice", 0), ("contradiction_explain", 1)
SIG = {c.id: [A0] for c in EVENTS}
SIG["play_catch"] = [A0, A0]
SIG["seesaw"] = [A0, A0]
SIG.update({
    "blocked_hose": [A0, A0, A0, I2], "rain_coming": [E0, A0, I1], "cat_stalks_bird": [A0, A0, I1], "ball_in_tree": [A0, E0, I1],
    "kite_in_tree": [A0, E0, I1], "ice_cream_drop": [A0, E0, A0, I1], "about_to_trip": [A0, E0, I1], "dog_begs": [A0, A0, I1],
    "sprinkler_package": [A0, E0, I1], "paint_tracks": [A0, A0, E0, I2], "windy_hat": [A0, E0, I2], "bird_steals": [A0, A0, I2],
    "lost_balloon": [A0, E0, I1], "ducks_bread": [A0, A0, I1], "seesaw_heavy": [A0, A0, I1], "dog_wants_walk": [A0, I1],
    "sitting_on_air": [A0, CN, CE], "ladder_nothing": [E0, CN, CE], "dog_reading": [A0, CN, CE],
    "water_upward": [A0, CN, CE], "pan_watering": [A0, CN, CE], "sweep_fork": [A0, CN, CE], "bucket_hat": [A0, CN, CE],
    "floating_box": [E0, CN, CE], "square_wheel": [E0, CN, CE], "fish_in_tree": [E0, CN, CE],
})
