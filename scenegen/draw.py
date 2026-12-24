"""SVG drawing helpers for TPDB settings and scene props (flat color, dark outline).

Everything that stands on the ground is drawn at a ground point (x, y) and a size factor
s = ppm(y) / PPM_FRONT, so it shrinks with depth exactly like the rendered cast.
Sizes in these functions are pixels at the front of the scene.
"""
import math
import sys

W, H = 1600, 1000
PPM_FRONT, Y_FRONT, Y_ZERO = 190.0, 880.0, -402.0
OUT = "#26262e"
OW = 4.5

C = {
    "outline": OUT, "sky": "#a9dcf5", "sky_dull": "#b9c4cc", "grass": "#72c05a", "grass_dark": "#3d8a3a",
    "grass_far": "#9bd384", "hill": "#86c56c", "path": "#e8d9bd", "path_edge": "#c7b08a", "soil": "#7a4e2d",
    "wood": "#a8713e", "wood_light": "#d29a5c", "wall": "#f4ead6", "roof": "#b2473f", "white": "#ffffff",
    "cloud_dark": "#454d60", "water": "#1d6fc0", "water_light": "#6cb8e6", "pond": "#5aa9d8", "hose": "#16677f",
    "sun": "#ffd23f", "red": "#d93f3f", "blue": "#3d63c2", "yellow": "#f2c230", "purple": "#8c55c4",
    "teal": "#22a39a", "orange": "#f08a2c", "pink": "#e8679b", "slate": "#55657d", "gray": "#9aa0a8",
    "charcoal": "#3b3b45", "tan": "#cf9150", "cream": "#f2deb6", "brown": "#6b4329", "paving": "#d9d4cb",
    "paving_line": "#bdb6aa", "wall2": "#e9c9a6", "wall3": "#c9d9c4", "wall4": "#f0d0d0", "glass": "#bfe3f2",
    "green": "#4e9a52", "navy": "#34508a", "khaki": "#c8b27a", "paint": "#3d63c2", "lamp_glass": "#e9eef0",
    "leaf_green": "#8cc04c", "sand": "#ecd9a0", "sand_dark": "#d9bd78", "paper": "#f4f1ea", "skin1": "#f2cba8", "play": "#e9b77e", "leaf_brown": "#a8743e", "hole": "#4a2f1b", "rock": "#a7abb0", "rock_dark": "#80858c",
}


def ppm(y):
    return PPM_FRONT * (y - Y_ZERO) / (Y_FRONT - Y_ZERO)


def sz(y):
    """Size factor at ground depth y (1.0 at the front row, y = 880)."""
    return ppm(y) / PPM_FRONT


# ----------------------------------------------------------------- primitives
def P(x, y):
    return f"{x:.1f},{y:.1f}"


def stroke(d, color, w, ow=OW, extra=""):
    return (f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{w + 2 * ow:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def poly_d(pts, close=False):
    return "M " + " L ".join(P(*p) for p in pts) + (" Z" if close else "")


def shape(d, fill, ow=OW):
    return f'<path d="{d}" fill="{fill}" stroke="{OUT}" stroke-width="{ow:.1f}" stroke-linejoin="round" stroke-linecap="round"/>'


def poly(pts, fill, ow=OW):
    return shape(poly_d(pts, True), fill, ow)


def circ(cx, cy, r, fill, ow=OW):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{OUT}" stroke-width="{ow:.1f}"/>'


def ell(cx, cy, rx, ry, fill, ow=OW, rot=0):
    t = f' transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"' if rot else ""
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{OUT}" stroke-width="{ow:.1f}"{t}/>'


def rect(x, y, w, h, fill, rx=0, ow=OW):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" fill="{fill}" stroke="{OUT}" stroke-width="{ow:.1f}" stroke-linejoin="round"/>'


def line(x1, y1, x2, y2, color=OUT, w=OW):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w:.1f}" stroke-linecap="round"/>'


def flat(d, fill, opacity=None):
    o = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return f'<path d="{d}" fill="{fill}" stroke="none"{o}/>'


def shadow(x, y, w, s=1.0):
    # revision 26: flatter, as the figures' are now (a bicycle's reached well below its wheels)
    ry = w / (11 if getattr(sys.modules.get("scenegen.scene"), "PLACEMENT_REV", 26) >= 26 else 7)
    return f'<ellipse cx="{x:.1f}" cy="{y + 2:.1f}" rx="{w / 2:.1f}" ry="{ry:.1f}" fill="{OUT}" fill-opacity="0.16"/>'


def blob(parts, fill, ow=OW):
    """Union of circles with a single outline (outline pass, then a flat fill pass)."""
    s = "".join(circ(x, y, r, fill, ow) for x, y, r in parts)
    s += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(0.5, r - ow * 0.6):.1f}" fill="{fill}"/>' for x, y, r in parts)
    return s


# ----------------------------------------------------------------- sky
def sun(cx, cy, r=56):
    s = ""
    for i in range(12):
        a = math.radians(30 * i)
        s += line(cx + math.cos(a) * (r + 14), cy + math.sin(a) * (r + 14), cx + math.cos(a) * (r + 39), cy + math.sin(a) * (r + 39), C["orange"], 7)
    return s + circ(cx, cy, r, C["sun"])


def puff(cx, cy, scale, fill):
    parts = [(cx + dx * scale, cy + dy * scale, r * scale) for dx, dy, r in [(-70, 15, 42), (-25, -15, 55), (35, -5, 50), (78, 18, 36), (5, 25, 45)]]
    return blob(parts, fill)


# ----------------------------------------------------------------- plants
def tree(x, base_y, s=1.0, trunk_h=170, canopy=None, col=None, extra_parts=()):
    """Round deciduous tree. Returns (svg, info) with canopy center/radius and branch slots.
    extra_parts: more (x, y, r) lobes merged into the crown's single outline."""
    col = col or C["grass_dark"]
    th = trunk_h * s
    tw = 34 * s
    cy = base_y - th - 40 * s
    R = 100 * s if canopy is None else canopy * s
    svg = rect(x - tw / 2, base_y - th - 30 * s, tw, th + 30 * s, C["wood"], 6 * s)
    parts = [(x - 0.66 * R, cy + 0.55 * R, 0.66 * R), (x + 0.68 * R, cy + 0.52 * R, 0.64 * R), (x, cy, R),
             (x - 0.44 * R, cy - 0.45 * R, 0.6 * R), (x + 0.48 * R, cy - 0.42 * R, 0.62 * R)]
    svg += blob(parts + list(extra_parts), col)
    slots = [(x - 0.45 * R, cy + 0.10 * R), (x + 0.50 * R, cy + 0.05 * R), (x - 0.05 * R, cy - 0.35 * R),
             (x + 0.10 * R, cy + 0.45 * R), (x - 0.60 * R, cy + 0.55 * R), (x + 0.70 * R, cy + 0.55 * R)]
    branch = [(x - 0.95 * R, cy + 0.95 * R), (x + 0.95 * R, cy + 0.92 * R)]
    return svg, {"canopy": (x, cy, R), "slots": slots, "branch_tips": branch, "bbox": (x - 1.35 * R, cy - 1.05 * R, x + 1.35 * R, base_y),
                 "parts": parts + list(extra_parts), "col": col, "trunk_w": tw}


def tree_with_branch(x, base_y, s=1.0, side=1, trunk_h=300, canopy=118, smooth=False):
    """Taller tree with one limb reaching out under the canopy (for things sitting on a branch).

    The limb starts high on the trunk and rises toward a leafy tuft, so it never reads as a bare
    plank, and it sits above a standing adult's head."""
    R0 = canopy * s
    cy0 = base_y - trunk_h * s - 40 * s
    bx0, by0 = x + side * 8 * s, base_y - trunk_h * 0.80 * s
    bx1, by1 = x + side * (R0 * (1.02 if smooth else 1.32)), cy0 + R0 * 0.62
    tuft = [(bx1 + side * 6 * s, by1 - 10 * s, 26 * s), (bx1 + side * 30 * s, by1 - 2 * s, 20 * s), (bx1 - side * 12 * s, by1 - 22 * s, 18 * s),
            # v0.7: lobes bridging the tuft to the crown, so the leafy end of the limb is one outline with
            # the crown (a separate tuft read as a green blob stuck to the tree)
            (x + side * R0 * 0.98, cy0 + R0 * 0.50, 30 * s), (x + side * R0 * 1.16, cy0 + R0 * 0.52, 24 * s)]
    if smooth:
        # v0.8: no leafy end at all: the limb runs up under the crown and out of sight (the round tuft at
        # its end still read as "a lump" or "a small bush sticking out of the canopy")
        tuft = []
    svg, info = tree(x, base_y, s, trunk_h=trunk_h, canopy=canopy, extra_parts=tuft)
    cx, cy, R = info["canopy"]
    limb = stroke(f"M {P(bx0, by0)} Q {P(bx0 + side * R * 0.55, by0 - 6 * s)} {P(bx1, by1)}", C["wood"], 13 * s)
    svg = limb + svg
    t = 0.55
    mx = (1 - t) ** 2 * bx0 + 2 * (1 - t) * t * (bx0 + side * R * 0.55) + t * t * bx1
    my = (1 - t) ** 2 * by0 + 2 * (1 - t) * t * (by0 - 6 * s) + t * t * by1
    info["branch"] = (mx, my - 7 * s)
    info["branch_line"] = ((bx0, by0), (bx1, by1))
    info["bbox"] = (min(info["bbox"][0], bx1 - 40 * s), info["bbox"][1], max(info["bbox"][2], bx1 + 54 * s), info["bbox"][3])
    return svg, info


def bush(cx, cy, scale=1.0):
    return blob([(cx + dx * scale, cy + dy * scale, r * scale) for dx, dy, r in [(-40, 5, 32), (0, -12, 40), (40, 4, 32)]], C["grass_dark"])


def flower(x, y, col, h=60, r=11):
    s = stroke(poly_d([(x, y), (x, y - h)]), "#3f8f3a", 5 * r / 11, OW * 0.6)
    s += ell(x + 9 * r / 11, y - h * 0.45, 9 * r / 11, 4.5 * r / 11, "#3f8f3a", OW * 0.6, rot=-30)
    for i in range(5):
        a = math.radians(72 * i - 90)
        s += circ(x + math.cos(a) * r, y - h + math.sin(a) * r, r * 0.75, col, OW * 0.7)
    s += circ(x, y - h, r * 0.55, C["yellow"] if col != C["yellow"] else C["orange"], OW * 0.7)
    return s


def _flower62(x, y, col, h=60, r=11, lean=1):
    """v0.62 (WINDBEND): a flower bent over by the wind, its stem curving toward lean (1 right, -1 left); the same colours and sizes as flower()."""
    dx, up = lean * h * 0.33, h * 0.92
    s = stroke(f"M {P(x, y)} Q {P(x + dx * 0.1, y - up * 0.7)} {P(x + dx, y - up)}", "#3f8f3a", 5 * r / 11, OW * 0.6)
    s += ell(x + lean * 12 * r / 11, y - h * 0.4, 9 * r / 11, 4.5 * r / 11, "#3f8f3a", OW * 0.6, rot=-lean * 15)
    for i in range(5):
        a = math.radians(72 * i - 90 + lean * 25)
        s += circ(x + dx + math.cos(a) * r, y - up + math.sin(a) * r, r * 0.75, col, OW * 0.7)
    s += circ(x + dx, y - up, r * 0.55, C["yellow"] if col != C["yellow"] else C["orange"], OW * 0.7)
    return s


def flowerbed(cx, cy, s=1.0, n=8, rx=125, lean=0):
    """lean (v0.62, WINDBEND): 1 or -1, every flower bent to the right or left by the wind; 0: upright, as before."""
    if lean:
        flower = lambda *a: _flower62(*a, lean=lean)
    else:
        flower = globals()["flower"]
    svg = ell(cx, cy, rx * s, 36 * s, C["soil"])
    cols = [C["red"], C["yellow"], C["purple"], C["pink"], C["red"], C["orange"], C["purple"], C["yellow"]]
    for i in range(n):
        t = (i + 0.5) / n
        fx = cx - rx * s * 0.82 + t * rx * s * 1.64
        fy = cy + (8 if i % 2 == 0 else -8) * s
        svg += flower(fx, fy, cols[i % len(cols)], (60 + 18 * ((i * 37) % 3) / 2) * s, 11 * s)
    return svg, (cx - rx * s, cy - 100 * s, cx + rx * s, cy + 36 * s)


def pot(x, y, plant_col, s=1.0):
    svg = poly([(x - 24 * s, y - 40 * s), (x + 24 * s, y - 40 * s), (x + 17 * s, y), (x - 17 * s, y)], "#c0643a")
    svg += rect(x - 28 * s, y - 48 * s, 56 * s, 12 * s, "#c0643a", 3 * s)
    for dx in (-12, 0, 12):
        svg += ell(x + dx * s, y - 64 * s, 10 * s, 18 * s, plant_col, OW * 0.7, rot=dx * 2)
    return svg


def planter(x, y, s=1.0, lean=0):
    svg = rect(x - 60 * s, y - 46 * s, 120 * s, 46 * s, C["slate"], 4 * s)
    for i, col in enumerate((C["red"], C["yellow"], C["pink"], C["orange"])):
        if lean:        # v0.62 (WINDBEND)
            svg += _flower62(x - 42 * s + i * 28 * s, y - 40 * s, col, 34 * s, 8 * s, lean)
            continue
        svg += flower(x - 42 * s + i * 28 * s, y - 40 * s, col, 34 * s, 8 * s)
    return svg


# ----------------------------------------------------------------- furniture & things
def bench(x, base_y, s=1.0, w=200, back=True):
    """Park bench seen from the front. Seat top at base_y - 64 s."""
    w *= s
    seat_y = base_y - 64 * s
    svg = ""
    if back:
        # two slim back slats on posts, set back from the seat (a back as deep as the seat read as a table top)
        svg += rect(x - w / 2 + 14 * s, seat_y - 50 * s, 9 * s, 52 * s, C["wood"], 2 * s) + rect(x + w / 2 - 23 * s, seat_y - 50 * s, 9 * s, 52 * s, C["wood"], 2 * s)
        svg += rect(x - w / 2 + 4 * s, seat_y - 48 * s, w - 8 * s, 9 * s, C["wood_light"], 3 * s)
        svg += rect(x - w / 2 + 4 * s, seat_y - 30 * s, w - 8 * s, 9 * s, C["wood_light"], 3 * s)
    svg += rect(x - w / 2 + 14 * s, seat_y + 10 * s, 14 * s, base_y - seat_y - 10 * s, C["wood"], 2 * s)
    svg += rect(x + w / 2 - 28 * s, seat_y + 10 * s, 14 * s, base_y - seat_y - 10 * s, C["wood"], 2 * s)
    svg += poly([(x - w / 2 + 6 * s, seat_y - 6 * s), (x + w / 2 - 6 * s, seat_y - 6 * s), (x + w / 2, seat_y + 2 * s), (x - w / 2, seat_y + 2 * s)], C["wood"], OW * 0.8)
    svg += rect(x - w / 2, seat_y, w, 14 * s, C["wood_light"], 3 * s)
    return svg, {"seat_y": seat_y + 4 * s, "x0": x - w / 2 + 20 * s, "x1": x + w / 2 - 20 * s, "bbox": (x - w / 2, seat_y - 52 * s, x + w / 2, base_y)}


def lamp(x, base_y, s=1.0, h=300):
    top = base_y - h * s
    svg = rect(x - 7 * s, top + 30 * s, 14 * s, h * s - 30 * s, C["charcoal"], 3 * s)
    svg += rect(x - 16 * s, base_y - 14 * s, 32 * s, 14 * s, C["charcoal"], 3 * s)
    # the lamp is off (pale glass): a lit lamp in daylight reads as an oddity
    svg += poly([(x - 26 * s, top + 34 * s), (x + 26 * s, top + 34 * s), (x + 14 * s, top), (x - 14 * s, top)], C["lamp_glass"])
    svg += rect(x - 30 * s, top + 30 * s, 60 * s, 9 * s, C["charcoal"], 2 * s)
    svg += poly([(x - 18 * s, top + 2 * s), (x + 18 * s, top + 2 * s), (x, top - 16 * s)], C["charcoal"])
    return svg, {"top": (x, top - 16 * s), "bbox": (x - 30 * s, top - 16 * s, x + 30 * s, base_y)}


def bin_(x, y, s=1.0, col=None):
    col = col or C["green"]
    svg = poly([(x - 26 * s, y - 70 * s), (x + 26 * s, y - 70 * s), (x + 22 * s, y), (x - 22 * s, y)], col)
    svg += rect(x - 30 * s, y - 80 * s, 60 * s, 12 * s, col, 3 * s)
    for dx in (-10, 0, 10):
        svg += line(x + dx * s, y - 60 * s, x + dx * s, y - 10 * s, OUT, 2.5)
    return svg


def blanket(cx, cy, s=1.0):
    w, h = 230 * s, 70 * s
    pts = [(cx - w / 2, cy), (cx + w / 2 - 30 * s, cy - h), (cx + w / 2 + 40 * s, cy - h * 0.4), (cx - w / 2 + 70 * s, cy + h * 0.6)]
    box63 = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
    flat63 = _sw63("BLANKET") != "O"
    if flat63:
        # v0.63 (the scene's switch BLANKET; vision/flaws_v062.md O10: "The blanket is drawn at a steep slant and looks a little like a ramp or a
        # board", "a sloping board rather than a flat cloth", v0.62's pictures 60, 95). "B": flat on the grass, its front and back edges level,
        # inside the box the slanted one had (which the setting keeps, so that nothing else moves); it still holds the sitter, the basket and
        # every place Picnic tries for the plate, and its front corner keeps off the park's rock. "O": v0.62's slanted blanket
        pts = [(cx - w / 2, cy + h * 0.35), (cx + 95 * s, cy + h * 0.35), (cx + 150 * s, cy - h * 0.75), (cx - 80 * s, cy - h * 0.75)]
    svg = poly(pts, C["red"])
    # v0.61 (the scene's switch BLANKET of sw61; vision/flaws_v060.md O17): the stripes' round ends stuck out past the black edge ("small white
    # bits", pictures 29, 70, 77). "B": the stripes are cut off at the blanket's edge. "O": v0.60's stripes, not cut
    cut61 = _sw61("BLANKET") != "O"
    if cut61:
        cid61 = f"bk{int(cx)}_{int(cy)}"
        svg += f'<defs><clipPath id="{cid61}"><path d="{poly_d(pts, True)}"/></clipPath></defs><g clip-path="url(#{cid61})">'
    for t in (0.25, 0.5, 0.75):
        a = (pts[0][0] + (pts[1][0] - pts[0][0]) * t, pts[0][1] + (pts[1][1] - pts[0][1]) * t)
        b = (pts[3][0] + (pts[2][0] - pts[3][0]) * t, pts[3][1] + (pts[2][1] - pts[3][1]) * t)
        svg += line(a[0], a[1], b[0], b[1], C["white"], 6 * s)
        a = (pts[0][0] + (pts[3][0] - pts[0][0]) * t, pts[0][1] + (pts[3][1] - pts[0][1]) * t)
        b = (pts[1][0] + (pts[2][0] - pts[1][0]) * t, pts[1][1] + (pts[2][1] - pts[1][1]) * t)
        svg += line(a[0], a[1], b[0], b[1], C["white"], 6 * s)
    if cut61:
        svg += "</g>"
    svg += shape(poly_d(pts, True), "none")
    if flat63:
        return svg, box63
    return svg, (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))


# v0.22: the barrow's square wheel without anything round inside it (an open square with eight spokes round a round hub read
# twice as "a square dark frame with a spoked wheel inside it"). Three were read on the bench: "A", a solid square wheel, a
# grey plate inside a thick dark tyre, a square hub and four bolts ("a separate metal box or plate" in both readings); "B",
# the open square tyre with a cross of two bars to the middles of its sides ("a small square window frame or grate"); and
# "C", the open square with eight straight spokes from a square hub to its corners and the middles of its sides, which led
# both readings as a wheel ("a dark wheel with a small square hub ... drawn the wrong shape"). C is used
SQUARE_STYLE20 = "C"


WHEEL27 = "B"
# v0.44 (revision 42, figure-review-v043.md item 10): the square wheel, a dark open square with an inner grid of spokes, read as "a drain grate" once in
# the v0.43 screen, and the bicycle's two square wheels as parked on crates. "B": a rounded-square tyre on thin spokes round a round hub, as the round
# wheels are drawn, and the bicycle's other wheel round. "O": v0.43
WHEEL44 = "O"     # v0.44 bench (vision/isolation_v044.md): O ("square-ish", a bicycle's one rounded square "buckled or squashed")
# v0.44 (revision 42, figure-review-v043.md item 8): the upward water, an even white-edged band before the street's dark shop door, read as a bent
# tube. "B": a ribbon tapering as it rises, with drops breaking off its top third, and never in the street (templates.WaterUpward). "O": v0.43
WATER44 = "B"     # v0.44 bench (vision/isolation_v044.md): B
# v0.47 (revision 44, vision/flaws_v046.md R6): the upward water "looks more like a spray than a pour" (v0.46 picture 52): the ribbon thinned to 4 px
# at its top and drops broke off both its sides. "B": one stream of a pour's width from the spout to its top (10 px to 7), its top round, no drops
# beside it, the drops above it kept. "O": v0.46. The stream's line and its box are the same in both.
UPW47 = "B"
# v0.53 (revision 49; vision/flaws_v052.md R1, square_wheel 0.812 and under the gate): two readers of v0.52's four wheelbarrows did not notice the
# wheel at all ("Wheelbarrow, bottom right: grey."), and v0.51's readers of the same pictures had named it only among the things they were unsure
# of. The wheel was a dark open square 50 units across at the barrow's front, half of it under the fork. "B": the same wheel larger, WHEEL53_P["r"]
# units from hub to side for 25, the tub, the handles and the legs raised by as much, so that the barrow stands on it as it did. "O": v0.52's
WHEEL53 = __import__("os").environ.get("TPDB_WHEEL53", "B")
WHEEL53_P = dict(r=34.0, fwd=0.6, t=0.27, spoke=0.10)
WHEEL53_P.update(__import__("json").loads(__import__("os").environ.get("TPDB_WHEEL53_P", "{}")))
# v0.54 (revision 50; vision/flaws_v053.md R1, square_wheel 0.938): the one square wheel v0.53's readers did not name was a bicycle's ("- Red bicycle,
# right-front, standing on its kickstand."), and over three screens a bicycle's square wheels were named only among the unsure things, or not at all,
# in 4 readings of 12. "B": the bicycle's square wheels larger, WHEEL54_P["r"] units from hub to side for 30, the tyre and the spokes a little
# heavier, the frame raised and the wheelbase longer by as much, so that the bicycle stands on them as it did. "O": v0.53's
# v0.54 bench (vision/isolation_v054.md): O. Four bicycles in whole pictures, twelve readers: the wheels are called square in the description or
# the inventory in 10 readings of 12 as screened and in 8 of 12 larger, and two readers of the six who had the larger wheels took them for a rack
# ("The bicycle's wheels sit inside black square frames: it could be a bike parked in a bike rack, or a bike drawn with square wheels."), which
# no reader of v0.53's wheels did. Not taken
WHEEL54 = __import__("os").environ.get("TPDB_WHEEL54", "O")
WHEEL54_P = dict(r=38.0, t=0.26, spoke=0.10)
WHEEL54_P.update(__import__("json").loads(__import__("os").environ.get("TPDB_WHEEL54_P", "{}")))
# v0.54 (revision 50; vision/flaws_v053.md R1): the larger barrow wheel has a second reading, "a separate square object (a grate or frame) standing in
# front of the wheelbarrow". "T": tread marks across the square tyre, its corners kept sharp. "O": v0.53's plain tyre
# v0.54 bench (vision/isolation_v054.md): O. v0.53's four barrows in whole pictures, twelve readers: no reader of either tyre offered a crate or a
# grate, and none named the tread. The wheel is called square in the description or the inventory in 12 readings of 12 with the tread and in 8 of
# 12 without, the four being two readers' who named the bicycles' wheels late as well. Nothing to choose on the reading it was drawn for: not taken
TREAD54 = __import__("os").environ.get("TPDB_TREAD54", "O")
TREAD54_P = dict(step=0.30, w=0.05, col="slate")
TREAD54_P.update(__import__("json").loads(__import__("os").environ.get("TPDB_TREAD54_P", "{}")))


def wheel(cx, cy, r, square=False, col=None, v12=None):
    col = col or C["charcoal"]
    if square and WHEEL44 == "B":
        # v0.44 (WHEEL44): a rounded-square tyre on eight thin spokes round a round hub, the ground showing through
        t = max(3.0, r * 0.20)
        svg = ""
        for i in range(8):
            a = i * math.pi / 4
            c_, s_ = math.cos(a), math.sin(a)
            L = (r - t) / max(abs(c_), abs(s_))
            svg += line(cx, cy, cx + c_ * L, cy + s_ * L, C["slate"], max(1.2, r * 0.05))
        box_ = f'x="{cx - r + t / 2:.1f}" y="{cy - r + t / 2:.1f}" width="{2 * r - t:.1f}" height="{2 * r - t:.1f}" rx="{r * 0.22:.1f}" fill="none"'
        svg += f'<rect {box_} stroke="{OUT}" stroke-width="{t + OW * 1.2:.1f}"/><rect {box_} stroke="{col}" stroke-width="{t - OW * 0.2:.1f}"/>'
        return svg + circ(cx, cy, r * 0.16, C["gray"], OW * 0.6)
    if square and v12 in ("barrow20", "barrow53", "barrow53t"):
        t = max(3.5, r * (WHEEL53_P["t"] if v12 != "barrow20" else 0.30))
        style = SQUARE_STYLE20
        box_ = f'x="{cx - r + t / 2:.1f}" y="{cy - r + t / 2:.1f}" width="{2 * r - t:.1f}" height="{2 * r - t:.1f}" stroke-linejoin="miter"'
        if style == "A":
            svg = f'<rect {box_} fill="{C["gray"]}" stroke="{OUT}" stroke-width="{t + OW * 1.2:.1f}"/><rect {box_} fill="none" stroke="{col}" stroke-width="{t - OW * 0.2:.1f}"/>'
            h = r * 0.26
            svg += rect(cx - h, cy - h, 2 * h, 2 * h, C["charcoal"], 0, OW * 0.6)
            for ax, ay in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                svg += circ(cx + ax * (r - t) * 0.55, cy + ay * (r - t) * 0.55, max(1.4, r * 0.06), C["slate"], 0)
            return svg
        if style == "C":
            # eight straight spokes from a square hub to the corners and the middles of the sides
            w = max(1.8, r * (WHEEL53_P["spoke"] if v12 != "barrow20" else 0.085))
            svg = ""
            for ax, ay in ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)):
                svg += line(cx, cy, cx + ax * (r - t * 0.6), cy + ay * (r - t * 0.6), OUT, w)
            svg += f'<rect {box_} fill="none" stroke="{OUT}" stroke-width="{t + OW * 1.2:.1f}"/><rect {box_} fill="none" stroke="{col}" stroke-width="{t - OW * 0.2:.1f}"/>'
            if v12 == "barrow53t":
                # v0.54 (TREAD54 "T"): tread marks across the tyre on all four sides, between the corners
                n_ = max(2, int(round(2 * (r - t) / (r * TREAD54_P["step"]))))
                tw = max(1.2, r * TREAD54_P["w"])
                for i_ in range(n_ + 1):
                    d_ = -(r - t) + 2 * (r - t) * i_ / n_
                    for x0, y0, x1, y1 in ((cx + d_, cy - r + t * 0.12, cx + d_, cy - r + t * 0.88), (cx + d_, cy + r - t * 0.88, cx + d_, cy + r - t * 0.12),
                                           (cx - r + t * 0.12, cy + d_, cx - r + t * 0.88, cy + d_), (cx + r - t * 0.88, cy + d_, cx + r - t * 0.12, cy + d_)):
                        svg += line(x0, y0, x1, y1, C[TREAD54_P["col"]], tw)
            h = r * 0.24
            return svg + rect(cx - h, cy - h, 2 * h, 2 * h, C["charcoal"], 0, OW * 0.6)
        w = max(2.4, r * 0.14)
        svg = ""
        for x0, y0, x1, y1 in ((cx - r + t * 0.6, cy, cx + r - t * 0.6, cy), (cx, cy - r + t * 0.6, cx, cy + r - t * 0.6)):
            svg += line(x0, y0, x1, y1, OUT, w + OW * 1.2) + line(x0, y0, x1, y1, C["slate"], w)
        svg += f'<rect {box_} fill="none" stroke="{OUT}" stroke-width="{t + OW * 1.2:.1f}"/><rect {box_} fill="none" stroke="{col}" stroke-width="{t - OW * 0.2:.1f}"/>'
        h = r * 0.22
        return svg + rect(cx - h, cy - h, 2 * h, 2 * h, C["charcoal"], 0, OW * 0.6)
    if square and v12:
        # v0.12: an open square wheel with sharp corners: eight thin spokes set off the diagonals, the ground
        # showing between them, a thin tyre over their ends and a round hub. Four spokes on the diagonals
        # of a filled square made an X ("a crate", "a square box behind the wheelbarrow"); tread blocks and
        # rounded corners made "a rounded square or octagon", "a round wheel drawn badly"
        t = max(3.0, r * (WHEEL54_P["t"] if v12 == "bike54" else 0.22))
        for k in range(8):
            a = math.radians(22.5 + 45 * k)
            c, sn = math.cos(a), math.sin(a)
            L = (r - t * 0.6) / max(abs(c), abs(sn))
            svg_ = line(cx, cy, cx + c * L, cy + sn * L, OUT, max(1.8, r * (WHEEL54_P["spoke"] if v12 == "bike54" else 0.085)))
            svg = svg_ if k == 0 else svg + svg_
        box_ = f'x="{cx - r + t / 2:.1f}" y="{cy - r + t / 2:.1f}" width="{2 * r - t:.1f}" height="{2 * r - t:.1f}" fill="none" stroke-linejoin="miter"'
        svg += f'<rect {box_} stroke="{OUT}" stroke-width="{t + OW * 1.2:.1f}"/><rect {box_} stroke="{col}" stroke-width="{t - OW * 0.2:.1f}"/>'
        return svg + circ(cx, cy, r * 0.28, C["charcoal"], OW * 0.6) + circ(cx, cy, r * 0.1, C["gray"], 0)
    if square:
        # a square tyre around a square rim, with a round hub and four spokes: plainly a wheel, and
        # plainly square (a filled square read as a box hiding the wheel)
        t = max(3.0, r * 0.26)
        svg = rect(cx - r, cy - r, 2 * r, 2 * r, col, r * 0.12)
        svg += rect(cx - r + t, cy - r + t, 2 * (r - t), 2 * (r - t), C["gray"], r * 0.06, OW * 0.6)
        for ax, ay in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            svg += line(cx, cy, cx + ax * (r - t) * 0.92, cy + ay * (r - t) * 0.92, OUT, max(2.0, r * 0.09))
        return svg + circ(cx, cy, r * 0.2, C["charcoal"], OW * 0.6)
    if v12 == "bike" and WHEEL27 == "B":
        # v0.27: a tyre round spokes, the ground showing through (solid, the wheels read as "solid black disc wheels")
        t = max(3.0, r * 0.20)
        svg = ""
        for i in range(8):
            a = i * math.pi / 8
            svg += line(cx - math.cos(a) * (r - t), cy - math.sin(a) * (r - t), cx + math.cos(a) * (r - t), cy + math.sin(a) * (r - t), C["slate"], max(1.2, r * 0.05))
        svg += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - t / 2:.1f}" fill="none" stroke="{OUT}" stroke-width="{t + OW * 1.2:.1f}"/>'
        svg += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - t / 2:.1f}" fill="none" stroke="{col}" stroke-width="{t - OW * 0.2:.1f}"/>'
        return svg + circ(cx, cy, r * 0.16, C["gray"], OW * 0.6)
    return circ(cx, cy, r, col) + circ(cx, cy, r * 0.3, C["gray"], OW * 0.6)


def wheelbarrow(x, y, s=1.0, square=False, f=1, both=False, bracket=False, low=False, stand=False, v20=False, v53=False, v54=False, wheel56=None, tray=None, wheel58=None):
    """Ground point x,y under the wheel's center; f = +1 handles to the right. both = also draw the far
    handle and leg (v0.9: with one handle showing it read as "a one-handled wheelbarrow"). stand (v0.20): the tub raised
    on a bigger wheel and two long legs (low on the grass it read as "very flat ... with no visible legs, looks tipped").
    wheel56 (v0.56, templates' switch BARROW): the square wheel at the plain barrow's wheel's size and place, "B" solid in the tyre's
    colour, "C" the open square with spokes. tray (v0.56, switch BARROWCOL): the tub's colour, None for the grey of every release before.
    wheel58 (v0.58, the scene's switch BARROW of sw58; BARROW58_P): wheel56's barrow on the bicycle's square wheel, "B" at the same size, "C" larger."""
    if stand and not square:
        return _wheelbarrow_stand(x, y, s, f, both, tray=tray)
    if square and wheel56 and wheel58 in BARROW58_P:
        return _wheelbarrow_stand58(x, y, s, f, both, wheel58, tray=tray)
    if square and wheel56:
        return _wheelbarrow_stand(x, y, s, f, both, square56=wheel56, tray=tray)
    # v0.53 (WHEEL53 "B"): the square wheel larger by `big` units of radius, and everything that stands on it raised by as much
    big = (WHEEL53_P["r"] - 25.0) if (v53 and square and bracket and v20 and WHEEL53 == "B") else 0.0
    r = ((25 + big) if square else 17) * s
    wy = y - r
    tub = [(x - f * 15 * s, y - 58 * s), (x + f * 90 * s, y - 58 * s), (x + f * 75 * s, y - 13 * s), (x + f * 0 * s, y - 13 * s)]
    lift = (12 + big) if square else 0
    if square:          # lift the tub so the bigger wheel sits under its front end
        tub = [(px, py - lift * s) for px, py in tub]
    svg = ""
    if low:
        # v0.17: the handles run back from under the tub, rising gently to the grips, the far one just behind the near
        # one (from the tub's top rim they stood up "as if tipped forward onto its wheel")
        h0, h1 = (x + f * 30 * s, y - (22 + lift) * s), (x + f * 146 * s, y - (40 + lift) * s)
        far = (-f * 4 * s, -5 * s)
    else:
        h0, h1 = (x + f * 85 * s, y - (64 if square else 52) * s), (x + f * 140 * s, y - (44 if square else 32) * s)
        far = (-f * 5 * s, -10 * s)
    if both:
        dx, dy = far
        svg += stroke(poly_d([(h0[0] + dx, h0[1] + dy), (h1[0] + dx, h1[1] + dy)]), C["wood"], 7 * s)
        svg += stroke(poly_d([(x + f * 70 * s + dx, y - (14 + lift) * s + dy), (x + f * 74 * s + dx, y + dy * 0.6)]), C["charcoal"], 5 * s)
    # (low: the near handle drawn before the tub, so it runs on under the tub instead of lying across it)
    svg += stroke(poly_d([h0, h1]), C["wood"], 7 * s)
    svg += stroke(poly_d([(x + f * 70 * s, y - (14 + lift) * s), (x + f * 74 * s, y)]), C["charcoal"], 5 * s)
    wx = x - f * (6 if square else 0) * s
    if bracket and square:
        # v0.12: the square wheel mostly out in front of the tub, so its whole square shows (with its top
        # half behind the tub, only an L of it showed: "a square frame")
        wx = x - f * (20 + big * WHEEL53_P["fwd"]) * s
    if bracket:
        # v0.12: a ground shadow like the people's ("the wheelbarrow casts no visible shadow, while the
        # people and the dog do")
        svg = shadow(x + f * 52 * s, y, BARROW_SHADOW25 * s) + svg
    if bracket:
        # v0.12: the wheel tucked under the front of the tub, the tub drawn over its top (drawn in front of
        # the tub, a square wheel read as a crate standing in front of the barrow)
        svg += wheel(wx, wy, r, square, v12=(("barrow53t" if (v54 and TREAD54 == "T") else "barrow53") if big else "barrow20") if v20 else "barrow")
        svg += poly(tub, tray or C["gray"])
    else:
        svg += poly(tub, tray or C["gray"])
        svg += wheel(wx, wy, r, square)

    if bracket:
        # v0.12: the wheel's fork runs from under the tub down to the hub, drawn over the wheel, with an
        # axle bolt, so the wheel is plainly fixed to the barrow (the square wheel alone read as "a
        # separate box ... the real wheel hidden behind it")
        ty = (y - 13 * s) - lift * s
        for bx in (x + f * 4 * s, x + f * 26 * s):
            svg += stroke(poly_d([(bx, ty - 2 * s), (wx, wy)]), C["slate"], 6 * s, OW * 0.8)
        if v20 and square:
            # v0.22: a square axle plate, nothing round at the wheel's middle
            a_ = max(4.0, r * 0.26)
            svg += rect(wx - a_, wy - a_, 2 * a_, 2 * a_, C["slate"], 0, OW * 0.7) + rect(wx - a_ * 0.35, wy - a_ * 0.35, a_ * 0.7, a_ * 0.7, OUT, 0, 0)
        else:
            svg += circ(wx, wy, max(4.0, r * 0.26), C["slate"], OW * 0.7) + circ(wx, wy, max(1.6, r * 0.09), OUT, 0)
    # (the wheel end reaches 32 px past x on the side away from the handles, whichever way it faces; 46 px
    # for the square wheel set forward)
    e = ((48 + big * (1 + WHEEL53_P["fwd"])) if bracket and square else 34) * s
    return svg, (min(x - f * e, x + f * (150 if low else 145) * s), y - (72 + big) * s, max(x - f * e, x + f * (150 if low else 145) * s), y)


# v0.23: the filler wheelbarrow's leg as a thin strut with no foot (see _wheelbarrow_stand; chosen on the bench over a strut
# with a small flat foot, which one reader still saw "a bit like a boot")
LEG23 = "strut"
# v0.24 bench: px (at the front row's scale) a rider sits above the seesaw's seat point, and below the middle of the slide's
# chute. Riders read "slightly in front of" the plank and the chute in seven v0.23 pictures. Chosen (isolation_v024.md): the
# seesaw as it was (raised 10 or 18 px, riders "overlap the plank" or "float slightly above the seat"), the slide at 0 ("looks
# seated on the slide"; at 8 "slightly above or in front of" it, at -8 "hover just above" it).
RIDE24 = {"seesaw": 0, "slide": 0}
# v0.25 bench (isolation_v025.md): the width of the wheelbarrow's shadow, 200 and 210 before ("a large dark oval extending well
# beyond it", four v0.24 probes; at 160 it "looks slightly lifted"); the sandwich bird's size ("about as big as the sandwich", "a
# blue kettle or jug"; at 0.68 "a glove or bag"); and the newspaper dog's paws ("white gloved hands", three pictures): "O" white
# ovals with toes over the paper, "A" ovals in the dog's own colour, "B" with toes (both "stuck onto" the paper, "detached from
# the arms"), "C" no ovals, the paper behind the dog so its own paws rest on it.
BARROW_SHADOW25 = 130
BIRD25 = 0.8
PAW25 = "C"


# v0.61 (the scene's switch BARROWSHADE of sw61; vision/flaws_v060.md O8): the middle of the barrow's shadow, in units from the wheel's middle toward
# the handles. v0.60's middle (55 parked, 58 wheeled) left the wheel at the shadow's end or outside it ("the wheel itself stands slightly
# outside it", "the wheel seems to float slightly", pictures 107 and 134). "B": the same oval moved under the things it belongs to: parked, the
# wheel and the legs (-21 to 87); wheeled, the wheel and the tipped tub (-31 to 89). Its width stays BARROW_SHADOW25. "O": v0.60's place
BARROWSHADE61 = {"parked": 40.0, "held": 30.0}


def _wheelbarrow_stand(x, y, s, f, both, square56=None, tray=None):
    """v0.20: the wheelbarrow at rest on its wheel and legs, the tub well off the ground, the handles sloping up to the
    grips; the same footprint as before.
    v0.56 (vision/flaws_v055.md R1b, templates' switch BARROW): square56 draws this barrow, the plain one of every garden, with its one wheel
    square and nothing else changed: the wheel at the round wheel's size and place under the tub's nose, on the same fork and axle. "B" a
    solid square in the tyre's colour with the hub's grey at its middle, as the round wheel is a dark disc with a grey hub; "C" the open
    square on eight spokes (wheel(), v12 "barrow20") at that size and place. The square wheel of v0.53 was 68 units across where this
    barrow's round wheel is 42, dark, and out in front of the tub: three reviewers of v0.55's four barrows had it as a crate, a grate
    or a window frame beside the barrow. tray (switch BARROWCOL): the tub's colour."""
    r = 21 * s
    wy = y - r
    tb = y - 34 * s                     # the tub's bottom
    tub = [(x - f * 16 * s, tb - 46 * s), (x + f * 92 * s, tb - 46 * s), (x + f * 76 * s, tb), (x + f * 6 * s, tb)]
    h0, h1 = (x + f * 22 * s, tb - 4 * s), (x + f * 150 * s, y - 52 * s)
    leg = lambda dx, dy: stroke(poly_d([(x + f * 84 * s + dx, tb + 2 * s + dy), (x + f * 90 * s + dx, y - 3 * s + dy)]), C["charcoal"], 6 * s)
    foot = lambda dx, dy: stroke(poly_d([(x + f * 84 * s + dx, y - 3 * s + dy), (x + f * 97 * s + dx, y - 3 * s + dy)]), C["charcoal"], 5 * s)
    if LEG23 == "strut":
        # v0.23 bench round 2: the strut alone, no foot
        leg = lambda dx, dy: stroke(poly_d([(x + f * 82 * s + dx, tb - 2 * s + dy), (x + f * 87 * s + dx, y - 1 * s + dy)]), C["slate"], 3.6 * s)
        foot = lambda dx, dy: ""
    elif LEG23:
        # v0.23: a thin metal strut with a small flat foot centred under it (the thick dark leg and the foot running forward
        # from its bottom made an L that two v0.22 readers saw as "a small dark boot")
        leg = lambda dx, dy: stroke(poly_d([(x + f * 82 * s + dx, tb - 2 * s + dy), (x + f * 88 * s + dx, y - 3 * s + dy)]), C["slate"], 3.6 * s)
        foot = lambda dx, dy: stroke(poly_d([(x + f * 83 * s + dx, y - 2 * s + dy), (x + f * 93 * s + dx, y - 2 * s + dy)]), C["slate"], 3.0 * s)
    svg = shadow(x + f * (BARROWSHADE61["parked"] if _sw61("BARROWSHADE") != "O" else 55) * s, y, BARROW_SHADOW25 * s)
    if both:
        dx, dy = -f * 4 * s, -5 * s
        svg += stroke(poly_d([(h0[0] + dx, h0[1] + dy), (h1[0] + dx, h1[1] + dy)]), C["wood"], 7 * s)
        svg += leg(dx, dy) + foot(dx, dy)
    svg += stroke(poly_d([h0, h1]), C["wood"], 7 * s)
    if square56 == "B":
        # (the round wheel is wheel()'s last line: a disc in the tyre's colour and a hub of 0.3 of its radius in grey)
        hb = r * 0.3
        svg += rect(x - r, wy - r, 2 * r, 2 * r, C["charcoal"]) + rect(x - hb, wy - hb, 2 * hb, 2 * hb, C["gray"], 0, OW * 0.6)
    elif square56:
        svg += wheel(x, wy, r, True, v12="barrow20")
    else:
        svg += wheel(x, wy, r, False)
    svg += poly(tub, tray or C["gray"])
    svg += stroke(poly_d([(x + f * 40 * s, tb - 2 * s), (x + f * 66 * s, tb - 2 * s)]), C["slate"], 4 * s)
    for bx in (x + f * 8 * s, x + f * 30 * s):
        svg += stroke(poly_d([(bx, tb - 2 * s), (x, wy)]), C["slate"], 6 * s, OW * 0.8)
    if square56:
        # (v0.22: a square axle plate, nothing round at a square wheel's middle)
        a_ = max(4.0, r * 0.26)
        svg += rect(x - a_, wy - a_, 2 * a_, 2 * a_, C["slate"], 0, OW * 0.7) + rect(x - a_ * 0.35, wy - a_ * 0.35, a_ * 0.7, a_ * 0.7, OUT, 0, 0)
    else:
        svg += circ(x, wy, max(4.0, r * 0.26), C["slate"], OW * 0.7) + circ(x, wy, max(1.6, r * 0.09), OUT, 0)
    svg += leg(0, 0) + foot(0, 0)
    e = 34 * s
    return svg, (min(x - f * e, x + f * 152 * s), tb - 50 * s, max(x - f * e, x + f * 152 * s), y)


# v0.58 (vision/flaws_v057.md R1; the scene's switch BARROW of scene.sw58, passed by templates.SquareWheel as wheel58): the barrow's square wheel
# drawn as the bicycle's square wheel is (wheel(), v12 "bike"): eight thin spokes set off the diagonals, a round hub, a sharp-cornered tyre
# over the spokes' ends, and the fork's two struts ending on the hub at a round axle. v0.57's (v0.56's "C") has a square hub under a square
# axle plate and spokes to its corners and the middles of its sides: "square or boxy with a cross inside rather than round. It may just be a
# stylised wheel seen from an angle" (v0.57 picture 38). Units at s = 1: r from hub to side, t the tyre's thickness, hub and axle as shares
# of r, lift how far the tub, the handles and the legs' tops are raised. "O" (any other value): v0.57's wheel, _wheelbarrow_stand's.
#   "B": at v0.57's size and place (42 across), the tyre as thick as it was: 13 px in a picture, which is what a held bicycle's tyre measures
#        there (v0.57 pictures 38 and 66), so the spokes, the hub and the axle are what changes.
#   "C": 54 across, a held bicycle's wheel's size in the same picture (30 units at about 1.1 of the scene's scale against the barrow's 1.25),
#        still under the tub's nose with the tub drawn over its top corner, the tub raised by 8 so that the barrow stands on its wheel and its
#        two legs as it did; the tyre is B's in px, which at this size is the bicycle's share of the wheel (0.23 for 0.22). The element's box
#        is 8 units taller. (v0.53's wheel was 68 across and out in front of the tub: a crate or a window frame beside the barrow.)
BARROW58_P = {"B": dict(r=21.0, t=6.3, hub=0.30, axle=0.14, lift=0.0), "C": dict(r=27.0, t=6.3, hub=0.28, axle=0.12, lift=8.0)}


def _wheelbarrow_stand58(x, y, s, f, both, wheel58, tray=None):
    """v0.58 (BARROW58_P): _wheelbarrow_stand's barrow, on its strut legs of v0.23, with the square wheel `wheel58`. The same ground point
    and, for "B", the same box."""
    p = BARROW58_P[wheel58]
    r = p["r"] * s
    wy = y - r
    tb = y - (34 + p["lift"]) * s       # the tub's bottom
    tub = [(x - f * 16 * s, tb - 46 * s), (x + f * 92 * s, tb - 46 * s), (x + f * 76 * s, tb), (x + f * 6 * s, tb)]
    h0, h1 = (x + f * 22 * s, tb - 4 * s), (x + f * 150 * s, y - (52 + p["lift"]) * s)
    leg = lambda dx, dy: stroke(poly_d([(x + f * 82 * s + dx, tb - 2 * s + dy), (x + f * 87 * s + dx, y - 1 * s + dy)]), C["slate"], 3.6 * s)
    svg = shadow(x + f * (BARROWSHADE61["parked"] if _sw61("BARROWSHADE") != "O" else 55) * s, y, BARROW_SHADOW25 * s)
    if both:
        dx, dy = -f * 4 * s, -5 * s
        svg += stroke(poly_d([(h0[0] + dx, h0[1] + dy), (h1[0] + dx, h1[1] + dy)]), C["wood"], 7 * s)
        svg += leg(dx, dy)
    svg += stroke(poly_d([h0, h1]), C["wood"], 7 * s)
    t = p["t"] * s
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        c, sn = math.cos(a), math.sin(a)
        L = (r - t * 0.6) / max(abs(c), abs(sn))
        svg += line(x, wy, x + c * L, wy + sn * L, OUT, max(1.8, r * 0.085))
    box_ = f'x="{x - r + t / 2:.1f}" y="{wy - r + t / 2:.1f}" width="{2 * r - t:.1f}" height="{2 * r - t:.1f}" fill="none" stroke-linejoin="miter"'
    svg += f'<rect {box_} stroke="{OUT}" stroke-width="{t + OW * 1.2:.1f}"/><rect {box_} stroke="{C["charcoal"]}" stroke-width="{t - OW * 0.2:.1f}"/>'
    svg += circ(x, wy, r * p["hub"], C["charcoal"], OW * 0.6)
    svg += poly(tub, tray or C["gray"])
    svg += stroke(poly_d([(x + f * 40 * s, tb - 2 * s), (x + f * 66 * s, tb - 2 * s)]), C["slate"], 4 * s)
    for bx in (x + f * 8 * s, x + f * 30 * s):
        svg += stroke(poly_d([(bx, tb - 2 * s), (x, wy)]), C["slate"], 6 * s, OW * 0.8)
    # (the axle at the fork's end: the grey middle of the bicycle's hub, drawn over the struts' ends)
    svg += circ(x, wy, max(1.8, r * p["axle"]), C["gray"], OW * 0.5)
    svg += leg(0, 0)
    e = 34 * s
    return svg, (min(x - f * e, x + f * 152 * s), tb - 50 * s, max(x - f * e, x + f * 152 * s), y)


# v0.58 (the scene's switch BARROW, values "H" and "HC"; templates.SquareWheel._barrow58): the barrow being wheeled. It is _wheelbarrow_stand's
# barrow lifted by its handles: the tub, the handles, the fork and the two legs turned BARROW58H["tilt"] degrees about the wheel's hub, so
# that the legs are off the ground and the tub tips a little toward the wheel; the square wheel stays flat on the ground where it was. Each
# handle ends in a dark grip BARROW58H["grip"] units long, the near one at barrow_grip58() and the far one at the far hand of whoever wheels it.
# "H": v0.57's wheel (v0.56's "C"); "HC": the larger wheel of BARROW58_P["C"], drawn as the bicycle's.
BARROW58H = dict(tilt=15.0, grip=15.0)


def _held58(wheel58):
    """The held barrow's hub height and tub lift (units at s = 1), and the turn about the hub: a point (u, w) of the parked drawing, units
    toward the handles from the wheel's middle and up from the ground, to its place in the held one."""
    p = BARROW58_P.get(wheel58) or dict(r=21.0, lift=0.0)
    r = p["r"]
    a = math.radians(BARROW58H["tilt"])
    return r, p["lift"], (lambda u, w: (u * math.cos(a) - (w - r) * math.sin(a), r + u * math.sin(a) + (w - r) * math.cos(a)))


def barrow_grip58(x, y, s=1.0, f=1, wheel58=None):
    """v0.58: where the near hand closes on the near handle of wheelbarrow_held58(x, y, s, f, wheel58=wheel58)."""
    r, lift, rot = _held58(wheel58)
    u, w = rot(150.0, 52.0 + lift)
    return x + f * u * s, y - w * s


def wheelbarrow_held58(x, y, s=1.0, f=1, far=None, wheel58=None, tray=None):
    """v0.58 (BARROW58H): the wheelbarrow lifted by its handles and wheeled. Ground point x, y under the square wheel's middle; f = +1 handles
    to the right (whoever wheels it stands there and faces the wheel). far: how far the far hand is from the near one, in px (dx, dy),
    so that the far handle ends in it; None for the parked drawing's own offset. wheel58: "C" the larger wheel, else v0.57's."""
    r, lift, rot = _held58(wheel58)
    tb = 34.0 + lift                    # the parked tub's bottom
    R = lambda u, w: (x + f * rot(u, w)[0] * s, y - rot(u, w)[1] * s)
    wx, wy, rr = x, y - r * s, r * s
    g = R(150.0, 52.0 + lift)
    gf = (g[0] + far[0], g[1] + far[1]) if far else R(146.0, 57.0 + lift)
    h0, h0f = R(22.0, tb + 4.0), R(18.0, tb + 9.0)

    def handle(a, b):
        # the wooden shaft and, over its last stretch, the grip the hand closes on
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
        k = max(0.0, 1.0 - BARROW58H["grip"] * s / L)
        m = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        return stroke(poly_d([a, b]), C["wood"], 7 * s) + (stroke(poly_d([m, b]), C["charcoal"], 7 * s) if k < 1.0 else "")
    svg = shadow(x + f * (BARROWSHADE61["held"] if _sw61("BARROWSHADE") != "O" else 58) * s, y, BARROW_SHADOW25 * s)
    svg += handle(h0f, gf)
    svg += stroke(poly_d([R(78.0, tb + 7.0), R(83.0, 6.0)]), C["slate"], 3.6 * s)
    svg += handle(h0, g)
    if wheel58 in BARROW58_P:
        p = BARROW58_P[wheel58]
        t = p["t"] * s
        for k in range(8):
            a = math.radians(22.5 + 45 * k)
            c, sn = math.cos(a), math.sin(a)
            L = (rr - t * 0.6) / max(abs(c), abs(sn))
            svg += line(wx, wy, wx + c * L, wy + sn * L, OUT, max(1.8, rr * 0.085))
        box_ = f'x="{wx - rr + t / 2:.1f}" y="{wy - rr + t / 2:.1f}" width="{2 * rr - t:.1f}" height="{2 * rr - t:.1f}" fill="none" stroke-linejoin="miter"'
        svg += f'<rect {box_} stroke="{OUT}" stroke-width="{t + OW * 1.2:.1f}"/><rect {box_} stroke="{C["charcoal"]}" stroke-width="{t - OW * 0.2:.1f}"/>'
        svg += circ(wx, wy, rr * p["hub"], C["charcoal"], OW * 0.6)
    else:
        svg += wheel(wx, wy, rr, True, v12="barrow20")
    tub = [R(-16.0, tb + 46.0), R(92.0, tb + 46.0), R(76.0, tb), R(6.0, tb)]
    svg += poly(tub, tray or C["gray"])
    svg += stroke(poly_d([R(40.0, tb + 2.0), R(66.0, tb + 2.0)]), C["slate"], 4 * s)
    for u in (8.0, 30.0):
        svg += stroke(poly_d([R(u, tb + 2.0), (wx, wy)]), C["slate"], 6 * s, OW * 0.8)
    if wheel58 in BARROW58_P:
        svg += circ(wx, wy, max(1.8, rr * BARROW58_P[wheel58]["axle"]), C["gray"], OW * 0.5)
    else:
        # (v0.22: a square axle plate, nothing round at a square wheel's middle)
        a_ = max(4.0, rr * 0.26)
        svg += rect(wx - a_, wy - a_, 2 * a_, 2 * a_, C["slate"], 0, OW * 0.7) + rect(wx - a_ * 0.35, wy - a_ * 0.35, a_ * 0.7, a_ * 0.7, OUT, 0, 0)
    foot = R(87.0, 1.0)
    svg += stroke(poly_d([R(82.0, tb + 2.0), foot]), C["slate"], 3.6 * s)
    pts = tub + [g, gf, h0f, foot, (wx - rr, wy - rr), (wx + rr, y)]
    m = 6 * s
    return svg, (min(q[0] for q in pts) - m, min(q[1] for q in pts) - m, max(q[0] for q in pts) + m, y)


def bicycle(x, y, s=1.0, square=False, col=None, f=1, rack=False, wide=False, heavy_stand=False, front_stand=False, center_stand=False, v54=False,
            held56=False, post56=None):
    """Parked bicycle seen from the side. x,y = ground point midway between the wheels. wide (v0.12): a
    longer wheelbase and smaller wheels (the wheels nearly touching read as "squashed").
    v0.56 (vision/flaws_v055.md R1a, templates' switch BIKE): held56, no stand, for a bicycle somebody holds by its grip (bicycle_grip); post56, no
    stand and no oval of shadow, the bicycle leaning on a wooden post that stands behind it and rises post56 units above the ground, a short
    shadow under each wheel."""
    col = col or C["teal"]
    # v0.54 (WHEEL54 "B"): the square wheels larger by `big` units from hub to side, the frame raised and the wheelbase longer by as much
    big = (WHEEL54_P["r"] - 30.0) if (v54 and square and wide and WHEEL54 == "B") else 0.0
    r = ((30 + big) if wide else 34) * s
    wb = ((64 + big) if wide else 52) * s
    a, b = (x - f * wb, y - r), (x + f * wb, y - r)
    seat = (x - f * (22 if wide else 18) * s, y - (92 + big) * s)
    bars = (x + f * (42 if wide else 34) * s, y - (102 + big) * s)
    crank = (x, y - r)
    bk = ("bike54" if big else "bike") if wide else None
    svg = wheel(a[0], a[1], r, square, C["charcoal"], v12=bk) + wheel(b[0], b[1], r, square and WHEEL44 != "B", C["charcoal"], v12=bk)
    frame = f"M {P(*a)} L {P(*crank)} L {P(seat[0], seat[1] + 12 * s)} Z M {P(*crank)} L {P(bars[0] - f * 6 * s, bars[1] + 14 * s)} L {P(seat[0], seat[1] + 12 * s)} M {P(bars[0] - f * 6 * s, bars[1] + 14 * s)} L {P(*b)}"
    svg += stroke(frame, col, 6 * s)
    if wide:
        # v0.12: a saddle on a seat post, and handlebars on a stem sweeping back to a grip (two short dark
        # bars alike, the bars floating above the frame: "I can't tell the seat from the handlebars")
        sx, sy = seat
        svg += stroke(poly_d([(sx, sy + 12 * s), (sx, sy + 2 * s)]), C["slate"], 4 * s, OW * 0.5)
        svg += poly([(sx - f * 13 * s, sy - 4.5 * s), (sx + f * 13 * s, sy - 1 * s), (sx + f * 13 * s, sy + 2 * s), (sx - f * 11 * s, sy + 5 * s)], C["charcoal"], OW * 0.6)
        hx, hy = bars[0] - f * 6 * s, bars[1] + 14 * s
        tx, ty = bars[0] - f * 2 * s, bars[1] - 2 * s
        svg += stroke(poly_d([(hx, hy), (tx, ty)]), C["slate"], 4 * s, OW * 0.5)
        svg += stroke(f"M {P(tx, ty)} Q {P(tx + f * 8 * s, ty - 8 * s)} {P(tx - f * 6 * s, ty - 9 * s)}", C["slate"], 3.6 * s, OW * 0.5)
        svg += stroke(poly_d([(tx - f * 6 * s, ty - 9 * s), (tx - f * 16 * s, ty - 8 * s)]), C["charcoal"], 6 * s, OW * 0.6)
    else:
        svg += stroke(poly_d([(seat[0] - f * 12 * s, seat[1]), (seat[0] + f * 10 * s, seat[1])]), C["charcoal"], 7 * s)
        svg += stroke(poly_d([(bars[0] - f * 10 * s, bars[1]), (bars[0] + f * 8 * s, bars[1] - 4 * s)]), C["charcoal"], 6 * s)
    if wide:
        # v0.12: a chain ring with its chain to the back hub, a short crank with a pedal, and a thin stand
        # off the back of the frame ending in a foot (the stand drawn from the crank read as "a crank or
        # pedal arm ... too long", "through the ground", and "no chain")
        cr = 9 * s
        chain = (f"M {P(crank[0], crank[1] - cr)} L {P(a[0], a[1] - 4 * s)} "
                 f"M {P(crank[0], crank[1] + cr)} L {P(a[0], a[1] + 4 * s)}")
        svg += stroke(chain, C["charcoal"], 2.6 * s, OW * 0.35)
        svg += circ(crank[0], crank[1], cr, C["gray"], OW * 0.6)
        pd = (crank[0] + f * 7 * s, crank[1] + 15 * s)
        svg += stroke(poly_d([crank, pd]), C["slate"], 4 * s, OW * 0.5)
        svg += rect(pd[0] - 7 * s, pd[1] - 2 * s, 14 * s, 4.5 * s, C["charcoal"], 1.5 * s, OW * 0.5)
        svg += circ(crank[0], crank[1], 3 * s, C["slate"], OW * 0.4)
        ks0 = (crank[0] - f * 16 * s, crank[1] + 3 * s)
        ks = (crank[0] - f * 30 * s, y - 1)
        if held56 or post56:
            pass        # v0.56: no stand
        elif center_stand:
            # v0.16: a two-legged centre stand under the crank, splayed out to two feet on the open ground between the
            # wheels, dark against the grass (a single stand off the frame, light or dark, still left the bicycle "standing
            # upright with no rider or stand")
            c0 = (crank[0] - f * 6 * s, crank[1] + 6 * s)
            for dxs in (-17, 17):
                ft = (crank[0] + dxs * s, y - 1)
                svg += stroke(poly_d([c0, ft]), C["charcoal"], 5 * s, OW * 0.7)
                svg += ell(ft[0] + (dxs / 17) * 3 * s, ft[1] - 1 * s, 7 * s, 2.8 * s, C["charcoal"], OW * 0.5)
            svg += circ(c0[0], c0[1], 4.5 * s, C["charcoal"], OW * 0.5)
        elif front_stand:
            # v0.14: the stand drawn in front of the wheel, light grey against it, from the chain stay well behind the crank
            # down and back to a broad foot on the ground (from the crank itself it read as "a long pedal arm")
            k0 = (crank[0] - f * 26 * s, crank[1] + 5 * s)
            ks = (crank[0] - f * 46 * s, y)
            svg += stroke(poly_d([k0, ks]), C["gray"], 5.5 * s, OW * 0.7)
            svg += ell(ks[0] - f * 3 * s, ks[1] - 1 * s, 10 * s, 3.4 * s, C["gray"], OW * 0.6)
        elif heavy_stand:
            # v0.13: a heavier stand, darker, splayed out with a broad foot (a square-wheeled bicycle with the
            # thin stand "stands upright on its own with no rider and no stand visible")
            ks = (crank[0] - f * 36 * s, y)
            svg = stroke(poly_d([ks0, ks]), C["charcoal"], 6 * s, OW * 0.7) + svg
            svg += ell(ks[0] - f * 3 * s, ks[1] - 1 * s, 10 * s, 3.4 * s, C["charcoal"], OW * 0.6)
        else:
            svg = stroke(poly_d([ks0, ks]), C["slate"], 3.5 * s, OW * 0.6) + svg
            svg += ell(ks[0] - f * 2 * s, ks[1], 6 * s, 2.2 * s, C["charcoal"], OW * 0.5)
        if post56:
            # v0.56: the post behind the frame's triangle, its foot on the ground a little further back than the wheels, so that it stands
            # behind the bicycle and not through it; a short shadow under each wheel and the post's foot
            px, pw, pb = x + f * 6 * s, 13 * s, y - 9 * s
            post = rect(px - pw / 2, y - post56 * s, pw, post56 * s - 9 * s, C["wood"], 4 * s)
            post += line(px - pw / 2 + 3.5 * s, y - post56 * s + 9 * s, px - pw / 2 + 3.5 * s, pb - 6 * s, C["wood_light"], 2.2 * s)
            svg = shadow(px, pb - 2, 34 * s) + post + shadow(a[0], y, 2 * r * 1.15) + shadow(b[0], y, 2 * r * 1.15) + svg
        else:
            svg = shadow(x, y, 2 * (wb + r) * 0.95) + svg
    else:
        svg += circ(crank[0], crank[1], 7 * s, C["gray"], OW * 0.7)
        # kickstand: a parked bike stands on its stand, never by itself
        ks = (crank[0] - f * 34 * s, y + 1)
        svg = stroke(poly_d([(crank[0] - f * 4 * s, crank[1] + 4 * s), ks]), C["gray"], 6 * s, OW * 0.8) + svg
        svg += ell(ks[0], ks[1] - 1, 8 * s, 3 * s, C["charcoal"], OW * 0.6)
    if rack:
        # v0.7: parked against a steel rack hoop drawn behind it (on its kickstand alone, a parked bike
        # still read as standing up by itself)
        # (v0.14, rack="narrow": a narrow hoop standing between the wheels, its legs clear of them; the wide hoop's legs
        # came down on square wheels, which then read as "square wheel-holder frames that belong to the rack")
        hw = (70 if wide else 60) * s if rack != "narrow" else 30 * s
        hoop = f"M {P(x - hw, y - 4 * s)} L {P(x - hw, y - 78 * s)} Q {P(x - hw, y - 104 * s)} {P(x - hw + 26 * s, y - 104 * s)} L {P(x + hw - 26 * s, y - 104 * s)} Q {P(x + hw, y - 104 * s)} {P(x + hw, y - 78 * s)} L {P(x + hw, y - 4 * s)}"
        svg = stroke(hoop, C["gray"], 8 * s, OW * 0.9) + svg
    ext = ((98 + 2 * big) if wide else 90) * s
    if post56:
        return svg, (x - ext, y - max(110.0, post56) * s, x + ext, y)
    return svg, (x - ext, y - (110 + big) * s, x + ext, y)


BIKE_GRIP56 = (29.0, 112.5)     # the middle of the wide bicycle's handlebar grip: units ahead of the ground point and above the ground, at s = 1


def bicycle_grip(x, y, s=1.0, f=1):
    """v0.56: where a hand closes on the handlebar of bicycle(x, y, s, f=f, wide=True)."""
    return x + f * BIKE_GRIP56[0] * s, y - BIKE_GRIP56[1] * s


# v0.63 (the scene's switch BOXLID, templates.FloatingBox; vision/flaws_v062.md R6: "the floating block", v062 pic_54, twice in a row): a lid on
# the floating box, so that it is a box and not a block: a band along the top of the front, `h` units deep, standing `out` units past the
# box's sides, and its line on along the side face.
BOXLID63 = dict(h=13.0, out=3.0)


def floating_crate(x, y, s=1.0, lift=0.0, col=None, tilt=12.0, ground_shadow=True, lid63=False):
    """A wooden box hanging in the air `lift` px above its own shadow at (x, y). Seen from below (its
    underside shows, which a box standing on the ground never does) and tilted, so it cannot be read
    as a box standing further back on the ground; the shadow sits straight under it. lid63 (v0.63): a lid (BOXLID63)."""
    col = col or C["wood_light"]
    w, h = 90 * s, 70 * s
    yb = y - lift
    # v0.13: no ground shadow once the box hangs high above it (far below the raised box, its shadow read
    # as "a shadow with nothing above it to cast it")
    svg = f'<ellipse cx="{x:.1f}" cy="{y + 2:.1f}" rx="{w * 0.5:.1f}" ry="{w * 0.13:.1f}" fill="{OUT}" fill-opacity="0.24"/>' if ground_shadow else ""
    g = f'<g transform="rotate({tilt:.1f} {x:.1f} {yb - h / 2:.1f})">'
    g += poly([(x - w / 2, yb), (x - w / 2 + 16 * s, yb + 14 * s), (x + w / 2 + 16 * s, yb + 14 * s), (x + w / 2, yb)], C["wood"])
    g += poly([(x + w / 2, yb - h), (x + w / 2 + 16 * s, yb - h + 14 * s), (x + w / 2 + 16 * s, yb + 14 * s), (x + w / 2, yb)], C["tan"])
    g += rect(x - w / 2, yb - h, w, h, col, 2 * s)
    g += line(x - w / 2 + 6 * s, yb - h / 2, x + w / 2 - 6 * s, yb - h / 2, C["wood"], 4 * s)
    if lid63:
        lh_, lo_ = BOXLID63["h"] * s, BOXLID63["out"] * s
        g += poly([(x + w / 2, yb - h), (x + w / 2 + 16 * s, yb - h + 14 * s), (x + w / 2 + 16 * s, yb - h + 14 * s + lh_), (x + w / 2, yb - h + lh_)], C["tan"])
        g += rect(x - w / 2 - lo_, yb - h - 1 * s, w + 2 * lo_, lh_ + 1 * s, col, 1 * s)
    g += "</g>"
    pad = 14 * s
    return svg + g, (x - w / 2 - pad, yb - h - pad, x + w / 2 + 16 * s + pad, yb + 14 * s + pad)


# v0.59 (the scene's switch BOX, templates.FloatingBox; vision/flaws_v058.md R2): a bird at rest on the box that hangs in the air. A box in
# the sky is "floating/falling" because nothing in the picture says that it stays where it is: the tilt does not make it fall (v0.41's
# bench: level, it was still "a box falling or being thrown" to two readers of three) and a shadow far below it was "a shadow with nothing
# above it" (revision 11). A bird perches on things that keep still. It stands on the box's top a little behind the front edge, so the
# edge hides its feet, as the box is seen from below; wings folded, beak shut, looking along the box. Grey-blue, so that it is neither of
# the cast's songbirds (red and blue), with their cream belly, yellow beak and orange legs. `size`: of the box's scale (at 0.8 it was a
# dark blob in a picture at half size; at 1.15 it is two thirds of the box's width, 30 px long there, and the cast's own birds are as long
# as this box is wide); `at`: units from the box's middle along its top; `sink`: units of the legs behind the edge.
BIRD59 = dict(body="#55657d", wing="#3d475a", belly="#f2deb6", beak="#f2c230", leg="#f08a2c", size=1.15, at=-6.0, sink=5.0)


def box_bird59(x, y, s=1.0, lift=0.0, tilt=0.0, f=-1):
    """v0.59 (BIRD59): the bird on the top of floating_crate(x, y, s, lift, tilt=tilt), drawn before the box (it stands behind the
    front's top edge) and upright whatever the box's tilt. f: the way it looks (-1 away from the box's side face). Returns its svg and
    its own box."""
    b = BIRD59
    h = 70 * s
    yb = y - lift
    a = math.radians(tilt)
    dx, dy = -f * b["at"] * s, -h / 2 + b["sink"] * s       # the foot point, from the box's middle, before the box is turned
    bx = x + dx * math.cos(a) - dy * math.sin(a)
    by = yb - h / 2 + dx * math.sin(a) + dy * math.cos(a)
    u = b["size"] * s
    ow = 1.5 * u + 1.2

    def X(d):
        return bx + f * d * u

    def Y(d):
        return by - d * u
    svg = ""
    for d in (-3.0, 3.5):
        svg += stroke(poly_d([(X(d), Y(11)), (X(d), Y(0))]), b["leg"], 2.0 * u, ow * 0.45)
    svg += poly([(X(-9), Y(23)), (X(-30), Y(32)), (X(-28), Y(23)), (X(-10), Y(14))], b["body"], ow)
    parts = ((X(0), Y(20), 17 * u, 12.5 * u, -f * 8.0), (X(11), Y(30), 9.5 * u, 9.5 * u, 0.0))
    svg += "".join(ell(cx, cy, rx, ry, b["body"], 2 * ow, rot) for cx, cy, rx, ry, rot in parts)
    svg += "".join(ell(cx, cy, rx, ry, b["body"], 0, rot) for cx, cy, rx, ry, rot in parts)
    svg += poly([(X(19.5), Y(34)), (X(30), Y(30)), (X(19.5), Y(27))], b["beak"], ow * 0.55)        # (after the head: under its outline only the tip showed)
    svg += ell(X(6), Y(13.5), 8.5 * u, 5.0 * u, b["belly"], 0, -f * 8.0)
    svg += ell(X(-4), Y(21), 11 * u, 7 * u, b["wing"], ow * 0.5, f * 14.0)
    svg += f'<circle cx="{X(14):.1f}" cy="{Y(32):.1f}" r="{1.9 * u:.1f}" fill="{OUT}"/>'
    return svg, (min(X(-30), X(30)) - ow, Y(40) - ow, max(X(-30), X(30)) + ow, by)


def crate(x, y, s=1.0, lift=0.0, col=None):
    """Wooden box with its ground point at (x, y); lift > 0 floats it that many px above its shadow."""
    col = col or C["wood_light"]
    w, h = 90 * s, 70 * s
    yb = y - lift
    svg = shadow(x, y, w * (1.0 if lift == 0 else 0.8))
    svg += poly([(x - w / 2, yb - h), (x - w / 2 + 16 * s, yb - h - 14 * s), (x + w / 2 + 16 * s, yb - h - 14 * s), (x + w / 2, yb - h)], C["tan"])
    svg += poly([(x + w / 2, yb - h), (x + w / 2 + 16 * s, yb - h - 14 * s), (x + w / 2 + 16 * s, yb - 14 * s), (x + w / 2, yb)], C["wood"])
    svg += rect(x - w / 2, yb - h, w, h, col, 2 * s)
    svg += line(x - w / 2 + 6 * s, yb - h / 2, x + w / 2 - 6 * s, yb - h / 2, C["wood"], 4 * s)
    return svg, (x - w / 2, yb - h - 14 * s, x + w / 2 + 16 * s, yb)


BOX57 = ("#b98349", "#74492a", "#a16b3b", "#74492a")      # v0.57 (the scene's switch GREYCOL): the walker's box, its top, side, front and the top's line


def long_box(x, y, s=1.0, w=62, h=34, dx=30, dy=62, grain=False, cols=None):
    """v0.29: a long low box or board lying with its length across a walker's way, its ground point the middle of its footprint (a bucket on the line of the stride was "to the side of her
    path rather than directly under her feet").
    cols (v0.57, the scene's switch GREYCOL; vision/flaws_v056.md G1): the top, the side, the front and the line on the top, BOX57. The box was
    tan, wood and light wood, grey 153 and 161 on a lawn at 168, and the grey check flagged it in two of v0.56's three pictures (31, 80:
    23 % of it stood off). A darker wood: the top grey 138, the front 115, the side 80."""
    w, h, dx, dy = w * s, h * s, dx * s, dy * s
    x0, y0 = x - (w + dx) / 2, y + dy / 2
    svg = shadow(x, y + dy / 2 - 4 * s, w + dx * 0.9)
    if cols:
        svg += poly([(x0, y0 - h), (x0 + dx, y0 - h - dy), (x0 + w + dx, y0 - h - dy), (x0 + w, y0 - h)], cols[0])
        svg += poly([(x0 + w, y0 - h), (x0 + w + dx, y0 - h - dy), (x0 + w + dx, y0 - dy), (x0 + w, y0)], cols[1])
        svg += rect(x0, y0 - h, w, h, cols[2], 2 * s)
        svg += line(x0 + w * 0.5 + dx * 0.1, y0 - h - dy * 0.1, x0 + w * 0.5 + dx * 0.9, y0 - h - dy * 0.9, cols[3], 3 * s)
        return svg, (x0, y0 - h - dy, x0 + w + dx, y0)
    svg += poly([(x0, y0 - h), (x0 + dx, y0 - h - dy), (x0 + w + dx, y0 - h - dy), (x0 + w, y0 - h)], C["tan"])
    svg += poly([(x0 + w, y0 - h), (x0 + w + dx, y0 - h - dy), (x0 + w + dx, y0 - dy), (x0 + w, y0)], C["wood"])
    svg += rect(x0, y0 - h, w, h, C["wood_light"], 2 * s)
    if grain:
        for k in (0.33, 0.66):
            svg += line(x0 + w * k + 2 * dx * 0.08, y0 - h - dy * 0.12, x0 + w * k + dx * 0.9, y0 - h - dy * 0.9, C["wood"], 2 * s)
    else:
        svg += line(x0 + w * 0.5 + dx * 0.1, y0 - h - dy * 0.1, x0 + w * 0.5 + dx * 0.9, y0 - h - dy * 0.9, C["wood"], 3 * s)
    return svg, (x0, y0 - h - dy, x0 + w + dx, y0)


# v0.56 (the scene's switch PARCEL; vision/flaws_v055.md I1 and G8): the box in the sprinkler's water as a parcel. "O": the khaki box with a cream
# strip down its front, grey 178 on grass at 168. "B": cardboard brown (grey 139), a strip of tape along the lid's seam and a short way down the
# front, and a pale blank label on the front, on the side away from the water (label_side)
PARCEL56 = dict(front="#b5854f", top="#c4935a", side="#8f653a", tape="#ecdcae", label="#fbf7ee")


def parcel56(x, y, s=1.0, label_side=1):
    """v0.56: a parcel left for someone (PARCEL56). The box is package()'s: the same footprint and the same box."""
    w, h, d = 74 * s, 50 * s, 12 * s
    col = PARCEL56
    svg = shadow(x, y, w)
    svg += poly([(x - w / 2, y - h), (x - w / 2 + d, y - h - d), (x + w / 2 + d, y - h - d), (x + w / 2, y - h)], col["top"])
    svg += poly([(x + w / 2, y - h), (x + w / 2 + d, y - h - d), (x + w / 2 + d, y - d), (x + w / 2, y)], col["side"])
    svg += rect(x - w / 2, y - h, w, h, col["front"], 2 * s)
    # the tape: along the lid's seam from back to front, and a third of the way down the front
    tw = 12 * s
    svg += poly([(x - tw / 2, y - h), (x - tw / 2 + d, y - h - d), (x + tw / 2 + d, y - h - d), (x + tw / 2, y - h)], col["tape"], OW * 0.5)
    svg += rect(x - tw / 2, y - h, tw, 0.36 * h, col["tape"], 0, OW * 0.5)
    # the label: pale and blank (no text anywhere in a picture)
    lw_, lh_ = 23 * s, 16 * s
    lx_ = x + 9 * s if label_side > 0 else x - 9 * s - lw_
    svg += rect(lx_, y - 0.50 * h, lw_, lh_, col["label"], 1.5 * s, OW * 0.5)
    return svg, (x - w / 2, y - h - 12 * s, x + w / 2 + 12 * s, y)


def package(x, y, s=1.0):
    w, h = 74 * s, 50 * s
    svg = shadow(x, y, w)
    svg += poly([(x - w / 2, y - h), (x - w / 2 + 12 * s, y - h - 12 * s), (x + w / 2 + 12 * s, y - h - 12 * s), (x + w / 2, y - h)], C["tan"])
    svg += poly([(x + w / 2, y - h), (x + w / 2 + 12 * s, y - h - 12 * s), (x + w / 2 + 12 * s, y - 12 * s), (x + w / 2, y)], C["wood"])
    svg += rect(x - w / 2, y - h, w, h, C["khaki"], 2 * s)
    svg += rect(x - 6 * s, y - h, 12 * s, h, C["cream"], 0, OW * 0.6)
    return svg, (x - w / 2, y - h - 12 * s, x + w / 2 + 12 * s, y)


def bucket(x, y, s=1.0, col=None, tipped=False):
    col = col or C["blue"]
    if tipped:
        svg = poly([(x - 34 * s, y - 34 * s), (x + 22 * s, y - 44 * s), (x + 26 * s, y), (x - 30 * s, y - 2 * s)], col)
        svg += ell(x - 33 * s, y - 17 * s, 9 * s, 18 * s, "#2a4a92", OW * 0.8)
        return svg, (x - 44 * s, y - 46 * s, x + 28 * s, y)
    svg = poly([(x - 26 * s, y - 52 * s), (x + 26 * s, y - 52 * s), (x + 20 * s, y), (x - 20 * s, y)], col)
    svg += ell(x, y - 52 * s, 26 * s, 7 * s, "#2a4a92", OW * 0.8)
    svg += f'<path d="M {P(x - 24 * s, y - 50 * s)} Q {P(x, y - 86 * s)} {P(x + 24 * s, y - 50 * s)}" fill="none" stroke="{OUT}" stroke-width="3"/>'
    return svg, (x - 28 * s, y - 86 * s, x + 28 * s, y)


def puddle(x, y, s=1.0, w=160):
    return ell(x, y, w / 2 * s, 18 * s, C["water_light"], OW * 0.7)


def ball(x, y, r, col=None):
    col = col or C["red"]
    svg = circ(x, y, r, col)
    svg += f'<path d="M {P(x - r, y)} Q {P(x, y + r * 0.6)} {P(x + r, y)}" fill="none" stroke="{C["white"]}" stroke-width="{max(2, r * 0.22):.1f}"/>'
    return svg


def beach_ball(x, y, r, col=None, wide=0):
    """v0.28: a ball of coloured panels meeting at a cap (one white band round a blue ball: "a blue planet-like sphere"; two bands across it were a target).
    wide (v0.62, templates BOUGH): degrees by which each white panel is wider on either side; alone on the leaves, with no lighter clumps at its rim,
    the ball's blue is their grey and 30% of it stood off (compose.GREY56_SHARE asks for 35%)."""
    col = col or C["blue"]
    svg = circ(x, y, r, col)
    px_, py_ = x - 0.22 * r, y - 0.52 * r          # the cap, turned toward the viewer's upper left
    rr = max(0.5, r - OW * 0.5)
    for a0, a1 in ((-35, 15), (65, 115), (165, 215)):
        a0, a1 = a0 - wide, a1 + wide
        ax, ay = x + rr * math.cos(math.radians(a0)), y + rr * math.sin(math.radians(a0))
        bx, by = x + rr * math.cos(math.radians(a1)), y + rr * math.sin(math.radians(a1))
        svg += (f'<path d="M {P(px_, py_)} Q {P((px_ + ax) / 2 + 0.10 * r, (py_ + ay) / 2 - 0.10 * r)} {P(ax, ay)} A {rr:.1f} {rr:.1f} 0 0 1 {P(bx, by)} '
                f'Q {P((px_ + bx) / 2 - 0.10 * r, (py_ + by) / 2 + 0.05 * r)} {P(px_, py_)} Z" fill="{C["white"]}"/>')
    svg += ell(px_, py_, 0.17 * r, 0.14 * r, C["yellow"], OW * 0.5)
    svg += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="{OUT}" stroke-width="{OW}"/>'
    return svg


def kite(x, y, s=1.0, col=None, rot=0, wind=0):
    col = col or C["yellow"]
    pts = [(0, -50), (34, 0), (0, 62), (-34, 0)]
    a = math.radians(rot)
    tp = [(x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s) for px, py in pts]
    svg = poly(tp, col)
    svg += line(tp[0][0], tp[0][1], tp[2][0], tp[2][1], OUT, 3) + line(tp[1][0], tp[1][1], tp[3][0], tp[3][1], OUT, 3)
    tail = tp[2]
    if wind:
        # v0.14: a flying kite's tail streams away downwind in a long wave, the bows along it, and the string is tied
        # at the spars' crossing (the tail hanging straight down beside the string's last stretch: "the string seems
        # to run to the bottom of the kite's tail rather than to the kite itself")
        tpts = [(tail[0] + wind * 52 * s * t + 7 * s * math.sin(t * 2 * math.pi) * (1 - t), tail[1] + 78 * s * t - 10 * s * t * t)
                for t in (i / 16 for i in range(17))]
        svg += f'<path d="{poly_d(tpts)}" fill="none" stroke="{OUT}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
        for i, t in enumerate((0.44, 0.88)):
            bx, by = tpts[round(t * 16)]
            svg += poly([(bx - 9 * s, by - 6 * s), (bx + 9 * s, by + 6 * s), (bx + 9 * s, by - 6 * s), (bx - 9 * s, by + 6 * s)], C["red"] if i == 0 else C["blue"], OW * 0.6)
        xs = [q[0] for q in tp + tpts]
        return svg, {"bridle": (x, y), "bbox": (min(xs) - 10 * s, y - 55 * s, max(xs) + 10 * s, max(q[1] for q in tpts) + 8 * s)}
    d = f"M {P(*tail)} q {12 * s:.1f} {24 * s:.1f} 0 {44 * s:.1f} q {-12 * s:.1f} {20 * s:.1f} {4 * s:.1f} {40 * s:.1f}"
    svg += f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="3"/>'
    for i, t in enumerate((0.33, 0.66)):
        bx, by = tail[0] + 2 * s, tail[1] + 84 * s * t
        svg += poly([(bx - 9 * s, by - 6 * s), (bx + 9 * s, by + 6 * s), (bx + 9 * s, by - 6 * s), (bx - 9 * s, by + 6 * s)], C["red"] if i == 0 else C["blue"], OW * 0.6)
    return svg, {"bridle": (x, y + 8 * s), "bbox": (x - 40 * s, y - 55 * s, x + 40 * s, y + 150 * s)}


def kite_outline(x, y, s=1.0, rot=0, grow=1.0):
    """The kite's diamond as drawn by kite(), scaled about its centre by `grow` (for clipping)."""
    a = math.radians(rot)
    return [(x + (px * math.cos(a) - py * math.sin(a)) * s * grow, y + (px * math.sin(a) + py * math.cos(a)) * s * grow)
            for px, py in [(0, -50), (34, 0), (0, 62), (-34, 0)]]


def loose_string(a, e, s=1.0, tail=12.0, amp=6.0, waves=1.75):
    """A string hanging loose from a toward its free end, which trails `tail` px past e: a slow wave that grows toward the end (v0.45, templates.CURL45:
    a straight string with a curled end was "a small curl/hook", "a hook rather than a loose end")."""
    dx, dy = e[0] - a[0], e[1] - a[1]
    ln = math.hypot(dx, dy) or 1.0
    ux, uy = dx / ln, dy / ln
    full = ln + tail * s
    pts = []
    for i in range(33):
        d = full * i / 32
        w = amp * s * (d / full) ** 0.7 * math.sin(2 * math.pi * waves * d / full)
        pts.append((a[0] + ux * d - uy * w, a[1] + uy * d + ux * w))
    return (f'<path d="M {P(*pts[0])} ' + " ".join(f"L {P(*q)}" for q in pts[1:])
            + f'" fill="none" stroke="{OUT}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')


def dog_lead(mouth, land, end, s=1.0, col=None, dn=1, clip_len=30.0, loop=(24.0, 7.5), w=8.0):
    """v0.56 (scene switch LEAD, templates.DogWantsWalk): a dog's lead held in the mouth by its middle. One end hangs short in front of the
    muzzle and carries the clip, a grey snap hook; the other falls to `land` (on a step or the ground), lies along it to `end` and closes
    there in the hand loop, lying flat. dn: +1 when the lead goes to the right of the mouth. Returns (svg, bbox).
    (v0.55's lead was a strap of about 70 units ending in a ring in mid-air: "a ring toy or a rubber hoop rather than a leash".)"""
    col = col or C["yellow"]
    mx, my = mouth
    lx, ly = land
    ex, ey = end
    drop = ly - my
    ww = w * s
    ow = max(1.1, 0.30 * ww)

    def band(d, c=col, k=1.0):
        return (f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{ww * k + 2 * ow:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{ww * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    # the clip's end: out past the muzzle and down, hanging free
    cx, cy = mx + dn * 17 * s, my + clip_len * s
    d_clip = f"M {P(mx, my)} C {P(mx + dn * 12 * s, my + 2 * s)} {P(cx + dn * 1 * s, my + 12 * s)} {P(cx, cy)}"
    # the long end: down to the step or the ground, then along it in a slow wave to the loop
    run = ex - lx
    d_long = (f"M {P(mx, my)} C {P(mx + dn * 2 * s, my + drop * 0.45)} {P(lx - dn * 9 * s, ly - drop * 0.30)} {P(lx, ly)} "
              f"C {P(lx + run * 0.30, ly + 4.5 * s)} {P(lx + run * 0.62, ly - 4.5 * s)} {P(ex, ey)}")
    rx, ry = loop[0] * s, loop[1] * s
    hx_, hy_ = ex + dn * rx * 0.92, ey
    hoop = (f'<ellipse cx="{hx_:.1f}" cy="{hy_:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{OUT}" stroke-width="{ww * 0.9 + 2 * ow:.1f}"/>'
            f'<ellipse cx="{hx_:.1f}" cy="{hy_:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{col}" stroke-width="{ww * 0.9:.1f}"/>')
    # the clip: a ferrule on the strap's end and a snap hook below it, in grey
    g = C["lamp_glass"]
    fer = rect(cx - 4.2 * s, cy - 2 * s, 8.4 * s, 9 * s, C["gray"], 1.5 * s, ow=ow)
    hook = (f'<ellipse cx="{cx:.1f}" cy="{cy + 16 * s:.1f}" rx="{5.2 * s:.1f}" ry="{9.5 * s:.1f}" fill="none" stroke="{OUT}" stroke-width="{4.2 * s + 2 * ow:.1f}"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy + 16 * s:.1f}" rx="{5.2 * s:.1f}" ry="{9.5 * s:.1f}" fill="none" stroke="{g}" stroke-width="{4.2 * s:.1f}"/>')
    svg = hoop + band(d_long) + band(d_clip) + hook + fer
    xs = [mx, cx - 8 * s, cx + 8 * s, lx, ex, hx_ - rx, hx_ + rx]
    ys = [my, cy + 27 * s, ly + 6 * s, ey + ry]
    pad = ww / 2 + ow + 1
    return svg, (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def balloon(x, y, s=1.0, col=None, string_to=None, string_len=110, loose=None):
    col = col or C["red"]
    svg = ell(x, y, 28 * s, 34 * s, col)
    svg += poly([(x - 6 * s, y + 38 * s), (x + 6 * s, y + 38 * s), (x, y + 32 * s)], col, OW * 0.6)
    end = string_to or (x + 8 * s, y + 34 * s + string_len * s)
    if loose:
        svg = loose_string((x, y + 38 * s), end, loose) + svg       # (loose: the scene's scale at the string's end)
    else:
        svg = f'<path d="M {P(x, y + 38 * s)} Q {P(x - 18 * s, (y + end[1]) / 2)} {P(*end)}" fill="none" stroke="{OUT}" stroke-width="2.5"/>' + svg
    svg += ell(x - 10 * s, y - 12 * s, 6 * s, 9 * s, C["white"], 0, rot=20)
    return svg, (x - 30 * s, y - 36 * s, x + 30 * s, max(end[1], y + 40 * s))


def fish(x, y, s=1.0, col=None, f=1):
    col = col or C["orange"]
    svg = poly([(x - f * 34 * s, y), (x - f * 52 * s, y - 16 * s), (x - f * 52 * s, y + 16 * s)], col, OW * 0.8)
    svg += ell(x, y, 36 * s, 18 * s, col)
    svg += circ(x + f * 18 * s, y - 4 * s, 4 * s, OUT, 0)
    svg += f'<path d="M {P(x + f * 4 * s, y - 14 * s)} Q {P(x - f * 2 * s, y)} {P(x + f * 4 * s, y + 14 * s)}" fill="none" stroke="{OUT}" stroke-width="2.5"/>'
    return svg, (x - 54 * s, y - 20 * s, x + 54 * s, y + 20 * s)


def cap(x, y, s=1.0, col=None, rot=-20):
    col = col or C["blue"]
    svg = f'<g transform="rotate({rot:.1f} {x:.1f} {y:.1f})">'
    svg += shape(f"M {P(x - 30 * s, y)} A {30 * s:.1f} {26 * s:.1f} 0 0 1 {P(x + 30 * s, y)} Z", col)
    svg += ell(x + 34 * s, y + 1 * s, 22 * s, 6 * s, col, OW * 0.8)
    svg += circ(x, y - 26 * s, 4 * s, col, OW * 0.6) + "</g>"
    return svg, (x - 36 * s, y - 34 * s, x + 60 * s, y + 12 * s)


# v0.61 (the scene's switch HATFIT of sw61; templates.WindyHat): the hat a woman loses to the wind, where v0.60 gave everyone the baseball cap.
# A plain straw hat seen from the side: a round crown, a flat brim and a coloured band. It takes the cap's place and returns the cap's own box,
# so a picture is laid out the same with either
def straw_hat61(x, y, s=1.0, col=None, rot=-20):
    """A straw hat at (x, y), the middle of its brim; col is the band's colour."""
    col = col or C["blue"]
    straw = "#fbeec2"       # (a pale straw, grey 237. A deeper one, #ecc873, is grey 201, close to the sky's 208)
    svg = f'<g transform="rotate({rot:.1f} {x:.1f} {y:.1f})">'
    svg += ell(x, y, 47 * s, 9 * s, straw, OW * 0.8)
    svg += shape(f"M {P(x - 25 * s, y)} L {P(x - 22 * s, y - 20 * s)} Q {P(x - 18 * s, y - 33 * s)} {P(x, y - 33 * s)} "
                 f"Q {P(x + 18 * s, y - 33 * s)} {P(x + 22 * s, y - 20 * s)} L {P(x + 25 * s, y)} Q {P(x, y + 6 * s)} {P(x - 25 * s, y)} Z", straw, OW * 0.8)
    svg += shape(f"M {P(x - 25 * s, y)} L {P(x - 23.5 * s, y - 10 * s)} Q {P(x, y - 4 * s)} {P(x + 23.5 * s, y - 10 * s)} L {P(x + 25 * s, y)} "
                 f"Q {P(x, y + 6 * s)} {P(x - 25 * s, y)} Z", col, OW * 0.6) + "</g>"
    return svg, (x - 36 * s, y - 34 * s, x + 60 * s, y + 12 * s)


def bread_bit(x, y, s=1.0, side=1):
    """A torn piece of bread with crust, held in a beak at (x, y)."""
    s *= 1.1
    d = f"M {P(x - 9 * s, y - 4 * s)} Q {P(x - 2 * s, y - 9 * s)} {P(x + 8 * s, y - 5 * s)} L {P(x + 10 * s, y + 3 * s)} Q {P(x + 1 * s, y + 7 * s)} {P(x - 8 * s, y + 4 * s)} Z"
    return shape(d, C["cream"], OW * 0.7) + f'<path d="M {P(x - 9 * s, y - 4 * s)} Q {P(x - 2 * s, y - 9 * s)} {P(x + 8 * s, y - 5 * s)}" fill="none" stroke="{C["wood"]}" stroke-width="{3 * s:.1f}"/>'


def sandwich(x, y, s=1.0, bitten=0, style=5, deep=False):
    """A sandwich on its side: crusted bread, a wavy lettuce frill, tomato and a drooping cheese corner.
    (A plain stack read as a pile of books.) bitten = +1/-1 tears a bite out of the right/left end.
    style 6 (v0.8): bolder filling and thin outlines (at scene size the v0.7 outlines swallowed the
    filling and it read as a stack of books or folded cloth).
    deep (v0.47, templates.STEAL47): the bite a quarter of the sandwich deep, out of the top slice and the filling,
    the lower slice left whole under it, and the torn edge outlined."""
    if bitten and deep:
        sw, bb = sandwich(x, y, s, style=style)
        s2 = s * 1.1
        cx_, r_ = x + bitten * 31 * s2, 8 * s2
        hs = (36.5, 27.0, 18.0)
        cid = f"bite{int(x)}_{int(y)}"
        notch = " ".join(f"M {P(cx_ - r_, y - h * s2)} a {r_:.1f} {r_:.1f} 0 1 0 {2 * r_:.1f} 0 a {r_:.1f} {r_:.1f} 0 1 0 {-2 * r_:.1f} 0" for h in hs)
        clip = (f'<defs><clipPath id="{cid}"><path clip-rule="evenodd" d="M {P(x - 60 * s2, y - 60 * s2)} h {120 * s2:.1f} v {80 * s2:.1f} h {-120 * s2:.1f} Z {notch}"/></clipPath>'
                f'<clipPath id="{cid}e"><path d="M {P(x - 32 * s2, y - 24 * s2)} Q {P(x - 32 * s2, y - 40 * s2)} {P(x, y - 40 * s2)} Q {P(x + 32 * s2, y - 40 * s2)} {P(x + 32 * s2, y - 24 * s2)} Z"/>'
                f'<rect x="{x - 31 * s2:.1f}" y="{y - 25 * s2:.1f}" width="{62 * s2:.1f}" height="{15 * s2:.1f}"/></clipPath></defs>')
        # the torn edge: the three scallops' inner sides, where no other scallop covers them, from the top one down
        edge = []
        for i, h in enumerate(hs):
            for a in range(90, 271, 10):
                ex, ey = cx_ - bitten * r_ * math.cos(math.radians(a - 180)), y - h * s2 - r_ * math.sin(math.radians(a))
                if all(math.hypot(ex - cx_, ey - (y - h2 * s2)) >= r_ - 0.01 for j, h2 in enumerate(hs) if j != i):
                    edge.append((ex, ey))
        torn = (f'<path clip-path="url(#{cid}e)" d="M {" L ".join(P(*q) for q in edge)}" fill="none" stroke="{OUT}" stroke-width="{OW * 0.45:.1f}" '
                f'stroke-linejoin="round" stroke-linecap="round"/>')
        return clip + f'<g clip-path="url(#{cid})">{sw}</g>' + torn, bb
    if bitten:
        sw, bb = sandwich(x, y, s, style=style)
        s2 = s * 1.1
        bx = x + bitten * 30 * s2
        # the bite: a scalloped notch in the bench's colour would hide the bench, so the notch is cut
        # with a clip path
        cid = f"bite{int(x)}_{int(y)}"
        notch = " ".join(f"M {P(bx + bitten * 2 * s2, y - (31 - k * 9) * s2)} m {-7 * s2:.1f} 0 a {7 * s2:.1f} {7 * s2:.1f} 0 1 0 {14 * s2:.1f} 0 a {7 * s2:.1f} {7 * s2:.1f} 0 1 0 {-14 * s2:.1f} 0" for k in range(3))
        clip = (f'<defs><clipPath id="{cid}"><path clip-rule="evenodd" d="M {P(x - 60 * s2, y - 60 * s2)} h {120 * s2:.1f} v {80 * s2:.1f} h {-120 * s2:.1f} Z {notch}"/></clipPath></defs>')
        return clip + f'<g clip-path="url(#{cid})">{sw}</g>', bb
    if style >= 6:
        s *= 1.1
        lw = OW * 0.45
        svg = rect(x - 31 * s, y - 10 * s, 62 * s, 10 * s, C["wood_light"], 4 * s, lw)
        svg += rect(x - 27 * s, y - 7 * s, 54 * s, 3.5 * s, C["cream"], 2 * s, 0)
        frill = " ".join(f"Q {P(x - 35 * s + (k + 0.5) * 7 * s, y - 6 * s)} {P(x - 35 * s + (k + 1) * 7 * s, y - 11 * s)}" for k in range(10))
        svg += shape(f"M {P(x - 35 * s, y - 11 * s)} {frill} L {P(x + 35 * s, y - 17 * s)} L {P(x - 35 * s, y - 17 * s)} Z", C["green"], lw)
        for k in range(4):
            svg += circ(x - 21 * s + k * 14 * s, y - 18 * s, 5.5 * s, C["red"], lw)
        svg += poly([(x - 32 * s, y - 25 * s), (x + 32 * s, y - 25 * s), (x + 33 * s, y - 13 * s), (x + 25 * s, y - 20 * s), (x - 32 * s, y - 20 * s)], C["yellow"], lw)
        svg += shape(f"M {P(x - 32 * s, y - 24 * s)} Q {P(x - 32 * s, y - 40 * s)} {P(x, y - 40 * s)} Q {P(x + 32 * s, y - 40 * s)} {P(x + 32 * s, y - 24 * s)} Z", C["wood_light"], lw)
        svg += f'<path d="M {P(x - 22 * s, y - 31 * s)} Q {P(x, y - 37 * s)} {P(x + 20 * s, y - 32 * s)}" fill="none" stroke="{C["cream"]}" stroke-width="{3 * s:.1f}" stroke-linecap="round"/>'
        return svg, (x - 36 * s, y - 41 * s, x + 36 * s, y + 2 * s)
    s *= 1.1
    crust, bread = C["wood"], C["cream"]
    svg = rect(x - 30 * s, y - 12 * s, 60 * s, 12 * s, crust, 5 * s, OW * 0.8)
    svg += rect(x - 27 * s, y - 10 * s, 54 * s, 7 * s, bread, 3 * s, 0)
    wave = " ".join(f"Q {P(x - 32 * s + (k + 0.5) * 8 * s, y - 12 * s + (5 if k % 2 else -1) * s)} {P(x - 32 * s + (k + 1) * 8 * s, y - 13 * s)}" for k in range(8))
    svg += shape(f"M {P(x - 32 * s, y - 13 * s)} {wave} L {P(x + 32 * s, y - 18 * s)} L {P(x - 32 * s, y - 18 * s)} Z", C["green"], OW * 0.7)
    svg += rect(x - 24 * s, y - 22 * s, 46 * s, 5 * s, C["red"], 2 * s, OW * 0.6)
    svg += poly([(x - 28 * s, y - 23 * s), (x + 28 * s, y - 23 * s), (x + 30 * s, y - 15 * s), (x + 22 * s, y - 21 * s), (x - 28 * s, y - 21 * s)], C["yellow"], OW * 0.6)
    svg += rect(x - 30 * s, y - 36 * s, 60 * s, 13 * s, crust, 6 * s, OW * 0.8)
    svg += rect(x - 27 * s, y - 33 * s, 54 * s, 7 * s, bread, 3 * s, 0)
    return svg, (x - 33 * s, y - 37 * s, x + 33 * s, y + 2 * s)


def sandwich_pulled(x, y, s, side, beak):
    """v0.56 (templates.BirdSteals, switch STEAL): the style-6 sandwich with its top slice pulled up off the filling. The slice's end on the
    side `side` (+1 right, -1 left) is at `beak`, the thief bird's beak; its other end still rests on the cheese. Returns the lower part and
    the lifted slice as two drawings (the slice is drawn in front of the bird's beak or behind it by the template) and the box of both."""
    s *= 1.1
    lw = OW * 0.45
    base = rect(x - 31 * s, y - 10 * s, 62 * s, 10 * s, C["wood_light"], 4 * s, lw)
    base += rect(x - 27 * s, y - 7 * s, 54 * s, 3.5 * s, C["cream"], 2 * s, 0)
    frill = " ".join(f"Q {P(x - 35 * s + (k + 0.5) * 7 * s, y - 6 * s)} {P(x - 35 * s + (k + 1) * 7 * s, y - 11 * s)}" for k in range(10))
    base += shape(f"M {P(x - 35 * s, y - 11 * s)} {frill} L {P(x + 35 * s, y - 17 * s)} L {P(x - 35 * s, y - 17 * s)} Z", C["green"], lw)
    for k in range(4):
        base += circ(x - 21 * s + k * 14 * s, y - 18 * s, 5.5 * s, C["red"], lw)
    base += poly([(x - 32 * s, y - 25 * s), (x + 32 * s, y - 25 * s), (x + 33 * s, y - 13 * s), (x + 25 * s, y - 20 * s), (x - 32 * s, y - 20 * s)], C["yellow"], lw)
    # the lifted slice: a domed crust with its crumb showing along the underside, from the end that rests on the cheese up to the beak
    hx, hy = x - side * 30 * s, y - 25 * s
    ex, ey = beak
    L = math.hypot(ex - hx, ey - hy) or 1.0
    ux, uy = (ex - hx) / L, (ey - hy) / L
    vx, vy = (uy, -ux) if -ux < 0 else (-uy, ux)          # (across the slice, toward the top of the picture)
    th = 15.0 * s

    def q(t, h):
        return P(hx + ux * t + vx * h, hy + uy * t + vy * h)
    top = shape(f"M {q(0, 0)} Q {q(0, th)} {q(L / 2, th)} Q {q(L, th)} {q(L, 0)} Z", C["wood_light"], lw)
    top += f'<path d="M {q(3 * s, 1.6 * s)} L {q(L - 3 * s, 1.6 * s)}" fill="none" stroke="{C["cream"]}" stroke-width="{3.2 * s:.1f}" stroke-linecap="round"/>'
    top += f'<path d="M {q(L * 0.18, th * 0.62)} Q {q(L * 0.5, th * 0.86)} {q(L * 0.80, th * 0.64)}" fill="none" stroke="{C["cream"]}" stroke-width="{3 * s:.1f}" stroke-linecap="round"/>'
    xs = [x - 36 * s, x + 36 * s, hx + vx * th, ex + vx * th, ex]
    ys = [y - 26 * s, hy + vy * th, ey + vy * th, ey]
    return base, top, (min(xs) - 2 * s, min(ys) - 2 * s, max(xs) + 2 * s, y + 2 * s)


def tap_seep(x, y, ground_y, s=1.0, f=1):
    """v0.56 (templates.BlockedHose, switch SEEP): water seeping where the hose leaves its reel, two drops and a small wet patch on the ground
    under them, on the side f of the joint: the tap is on."""
    svg = ell(x + f * 17 * s, ground_y, 16 * s, 4.4 * s, C["water_light"], OW * 0.5)
    svg += drop(x + f * 5 * s, y + 10 * s, s * 1.2)
    svg += drop(x + f * 11 * s, y + (ground_y - y) * 0.66, s * 1.1)
    return svg, (min(x, x + f * 34 * s) - 2 * s, y, max(x, x + f * 34 * s) + 2 * s, ground_y + 6 * s)


def wet_grass60(x, y, s=1.0, f=1):
    """v0.60 (templates.BlockedHose, the scene's switch SEEP of sw60, "B"): the wet place on the grass under the dry nozzle, where the water
    fell until the dog stood on the hose: a small flat pool and a few drops lying about it, strewn toward the side f (the way the nozzle points
    when it is in use). Nothing at the reel."""
    svg = ell(x + f * 6 * s, y, 46 * s, 9.5 * s, C["grass_dark"], 0)
    svg += shape(f"M {P(x - f * 27 * s, y + 0.5 * s)} Q {P(x - f * 23 * s, y - 6.5 * s)} {P(x - f * 4 * s, y - 5 * s)} Q {P(x + f * 10 * s, y - 8 * s)} {P(x + f * 22 * s, y - 2.5 * s)} "
                 f"Q {P(x + f * 31 * s, y + 2 * s)} {P(x + f * 16 * s, y + 5 * s)} Q {P(x - f * 6 * s, y + 8 * s)} {P(x - f * 27 * s, y + 0.5 * s)} Z", C["water_light"], OW * 0.5)
    for dx, dy, r in ((36, -5, 3.4), (43, 2.5, 2.6), (32, 6.5, 2.4), (-33, -4.5, 2.4)):
        svg += ell(x + f * dx * s, y + dy * s, r * 1.5 * s, r * s, C["water_light"], OW * 0.4)
    return svg, (min(x - f * 40 * s, x + f * 52 * s), y - 10 * s, max(x - f * 40 * s, x + f * 52 * s), y + 10 * s)


def wall_tap60(x, y, reel_x, reel_y):
    """v0.60 (templates.BlockedHose, the scene's switch SEEP of sw60, "C"): a tap on the house wall with its lever turned, and the short hose that
    feeds the reel hanging full from its spout. No water anywhere but the drop at the nozzle. (x, y) is the middle of the tap's plate on the wall."""
    svg = hose_path([(x, y + 16), (x + 2, y + 40), ((x + reel_x) / 2 + 3, (y + 16 + reel_y) / 2), (reel_x + 1, reel_y - 18), (reel_x, reel_y)], 0.9)
    svg += circ(x, y, 10, C["gray"], OW * 0.7)                                        # the plate on the wall
    svg += rect(x - 5.5, y - 4, 11, 21, C["gray"], 3, OW * 0.7)                       # the body and the spout
    svg += rect(x - 7.5, y + 12, 15, 8, C["yellow"], 2, OW * 0.6)                     # the hose's coupling on the spout
    svg += rect(x - 2.5, y - 14, 5, 11, C["gray"], 1, OW * 0.6)                       # the stem
    svg += rect(x - 16, y - 20, 32, 8, C["red"], 4, OW * 0.7)                         # the handle
    return svg, (min(x - 17, reel_x - 8), y - 22, max(x + 17, reel_x + 10), reel_y)


def wall_tap61(x, y, reel_x, reel_y, post=False):
    """v0.61 (templates.BlockedHose, the scene's switch TAP): the tap that feeds the reel, seen from the side. "B": a square plate screwed to the
    house wall and a short pipe from it to the tap. "C" (post): the pipe stands up out of the grass by the wall (base at reel_y - 12). (x, y) is
    the middle of the plate, or of the pipe at the tap's height. The hose hangs from the spout down to the reel."""
    tx = x + 24                                                                        # the spout, to the right of the plate
    svg = hose_path([(tx, y + 20), (tx + 1, y + 46), ((tx + reel_x) / 2 + 2, (y + 24 + reel_y) / 2 + 8), (reel_x + 1, reel_y - 18), (reel_x, reel_y)], 0.9)
    if post:
        svg += ell(x, reel_y - 16, 17, 5, C["grass_dark"], 0)
        svg += rect(x - 6, y - 12, 12, reel_y - 16 - (y - 12), C["gray"], 2, OW * 0.7)  # the pipe out of the ground
    else:
        svg += rect(x - 17, y - 19, 26, 38, C["gray"], 3, OW * 0.7)                     # the plate on the wall, with its two screws
        svg += circ(x - 4, y - 13, 1.6, OUT, 0) + circ(x - 4, y + 13, 1.6, OUT, 0)
    svg += rect(x + (4 if post else 2), y - 5, 26, 10, C["gray"], 3, OW * 0.7)          # the short pipe
    svg += rect(tx - 6, y - 5, 12, 22, C["gray"], 3, OW * 0.7)                          # the spout, bent down
    svg += rect(tx - 8, y + 14, 16, 8, C["yellow"], 2, OW * 0.6)                        # the hose's coupling
    svg += rect(tx - 2.5, y - 15, 5, 11, C["gray"], 1, OW * 0.6)                        # the stem and the handle
    svg += rect(tx - 15, y - 21, 30, 8, C["red"], 4, OW * 0.7)
    return svg, (min(x - 19, reel_x - 8), y - 24, max(tx + 17, reel_x + 10), reel_y)


# v0.28 bench (isolation_v028.md): "O" keeps the scoop in a puddle ("a pink hat or a pink frisbee", "flying saucer"); "A" a flat splat; "B" a splat with a low melted lump
SPLAT28 = "A"


def _sw56(name):
    """v0.56: the scene's switch NAME (scenegen.scene.sw56) for a drawing whose caller passes no flag: "O" under revision REV56, and "O"
    when the scene module is not loaded (a drawing made on its own)."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw56(name) if scn is not None and hasattr(scn, "sw56") else "O"


def _sw57(name):
    """v0.57: the scene's switch NAME (scenegen.scene.sw57), as _sw56 is for v0.56's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw57(name) if scn is not None and hasattr(scn, "sw57") else "O"


def _sw58(name):
    """v0.58: the scene's switch NAME (scenegen.scene.sw58), as _sw57 is for v0.57's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw58(name) if scn is not None and hasattr(scn, "sw58") else "O"


def _sw59(name):
    """v0.59: the scene's switch NAME (scenegen.scene.sw59), as _sw58 is for v0.58's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw59(name) if scn is not None and hasattr(scn, "sw59") else "O"


def _sw60(name):
    """v0.60: the scene's switch NAME (scenegen.scene.sw60), as _sw59 is for v0.59's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw60(name) if scn is not None and hasattr(scn, "sw60") else "O"


def _sw61(name):
    """v0.61: the scene's switch NAME (scenegen.scene.sw61), as _sw60 is for v0.60's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw61(name) if scn is not None and hasattr(scn, "sw61") else "O"


def _sw62(name):
    """v0.62: the scene's switch NAME (scenegen.scene.sw62), as _sw61 is for v0.61's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw62(name) if scn is not None and hasattr(scn, "sw62") else "O"


def _sw63(name):
    """v0.63: the scene's switch NAME (scenegen.scene.sw63), as _sw62 is for v0.62's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw63(name) if scn is not None and hasattr(scn, "sw63") else "O"


def _sw64(name):
    """v0.64: the scene's switch NAME (scenegen.scene.sw64), as _sw63 is for v0.63's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw64(name) if scn is not None and hasattr(scn, "sw64") else "O"


def _sw65(name):
    """v0.65: the scene's switch NAME (scenegen.scene.sw65), as _sw64 is for v0.64's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw65(name) if scn is not None and hasattr(scn, "sw65") else "O"


def _sw66(name):
    """v0.66: the scene's switch NAME (scenegen.scene.sw66), as _sw65 is for v0.65's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw66(name) if scn is not None and hasattr(scn, "sw66") else "O"


def _sw67(name):
    """v0.67: the scene's switch NAME (scenegen.scene.sw67), as _sw66 is for v0.66's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw67(name) if scn is not None and hasattr(scn, "sw67") else "O"


def _sw68(name):
    """v0.68: the scene's switch NAME (scenegen.scene.sw68), as _sw67 is for v0.67's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw68(name) if scn is not None and hasattr(scn, "sw68") else "O"


def _sw69(name):
    """v0.69: the scene's switch NAME (scenegen.scene.sw69), as _sw68 is for v0.68's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw69(name) if scn is not None and hasattr(scn, "sw69") else "O"


def _sw70(name):
    """v0.70: the scene's switch NAME (scenegen.scene.sw70), as _sw69 is for v0.69's."""
    scn = sys.modules.get("scenegen.scene")
    return scn.sw70(name) if scn is not None and hasattr(scn, "sw70") else "O"


def _splat28(x, y, s, col, lump):
    """v0.28: ice cream that has hit the ground and burst: a lobed splat lying flat, no dome, with flecks thrown clear of it and the sprinkles still on it."""
    rim = ((180, 47), (152, 27), (126, 42), (96, 24), (66, 40), (36, 26), (6, 48), (-24, 29), (-52, 40), (-88, 25), (-122, 39), (-154, 28))
    pts = [(x + r * math.cos(math.radians(a)) * s, y + r * 0.34 * math.sin(math.radians(a)) * s) for a, r in rim]
    mids = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(pts, pts[1:] + pts[:1])]
    d = f"M {P(*mids[-1])} " + " ".join(f"Q {P(*p)} {P(*m)}" for p, m in zip(pts, mids)) + " Z"
    svg = shape(d, col, OW * 0.8)
    if _sw56("SPLAT") != "O":
        # v0.56 (the scene's switch SPLAT; vision/flaws_v055.md G1): no pale wash over the splat's middle. Under it the pink (grey 134) was
        # 167 over most of the splat, on grass at 168: in the grey picture an outline round a patch of lawn. The pink is the scoop's own
        # (grey 134), flat, with the sprinkles on it; a small white glint in its place sat by the licking dog's muzzle like a tooth
        pass
    else:
        svg += ell(x - 8 * s, y - 2 * s, 21 * s, 5 * s, C["white"], 0).replace("/>", ' fill-opacity="0.28"/>')
    top = y - 2 * s
    if lump:
        top = y - 19 * s
        svg += shape(f"M {P(x - 20 * s, y + 1 * s)} Q {P(x - 24 * s, y - 10 * s)} {P(x - 10 * s, y - 13 * s)} Q {P(x - 3 * s, y - 20 * s)} {P(x + 7 * s, y - 13 * s)} "
                     f"Q {P(x + 22 * s, y - 11 * s)} {P(x + 19 * s, y + 1 * s)} Q {P(x, y + 5 * s)} {P(x - 20 * s, y + 1 * s)} Z", col, OW * 0.7)
        svg += ell(x - 7 * s, y - 10 * s, 4.5 * s, 2.4 * s, C["white"], 0, rot=-15)
    for (dx, dy, a, c) in ((-30, -2, 20, "yellow"), (-13, 3, -35, "blue"), (24, -3, 60, "green"), (31, 2, -20, "white"), (2, 5, 15, "yellow"), (14, -7, -50, "blue"), (-22, 5, 70, "green")):
        px_, py_ = x + dx * s, y + dy * s
        ux, uy = math.cos(math.radians(a)) * 3.2 * s, math.sin(math.radians(a)) * 1.8 * s
        svg += f'<path d="M {P(px_ - ux, py_ - uy)} L {P(px_ + ux, py_ + uy)}" stroke="{C[c]}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round"/>'
    for dx, dy, r in ((-55, -4, 3.0), (-50, 9, 2.2), (56, 6, 3.0), (52, -7, 2.2), (10, 17, 2.6), (-20, -17, 2.2)):
        svg += ell(x + dx * s, y + dy * s, r * s, r * 0.7 * s, col, OW * 0.4)
    return svg, (x - 58 * s, top, x + 59 * s, y + 19 * s)


def dropped_scoop(x, y, s=1.0, col=None, ball=1.0, style="O"):
    """A scoop of ice cream that has fallen on the ground: the round scoop (with the ridge left by the
    scoop and a highlight) sits in a melted puddle with drips. A flat blob read as a pink bag or a shoe.
    ball (v0.14) scales the scoop sitting in the puddle (full size it was "about as big as the dog's head")."""
    if style != "O":
        return _splat28(x, y, s, col or C["pink"], style == "B")
    if ball != 1.0:
        return _dropped_scoop_small(x, y, s, col or C["pink"], ball)
    col = col or C["pink"]
    svg = shape(f"M {P(x - 40 * s, y)} Q {P(x - 46 * s, y - 8 * s)} {P(x - 26 * s, y - 9 * s)} Q {P(x, y - 13 * s)} {P(x + 28 * s, y - 9 * s)} "
                f"Q {P(x + 48 * s, y - 7 * s)} {P(x + 40 * s, y + 1 * s)} Q {P(x + 30 * s, y + 9 * s)} {P(x + 12 * s, y + 6 * s)} "
                f"Q {P(x - 4 * s, y + 12 * s)} {P(x - 18 * s, y + 6 * s)} Q {P(x - 36 * s, y + 9 * s)} {P(x - 40 * s, y)} Z", col, OW * 0.8)
    # the scoop is a ball sitting in the puddle, with rainbow sprinkles (the plainest sign of ice cream)
    svg += ell(x, y - 17 * s, 22 * s, 19 * s, col)
    svg += f'<path d="M {P(x - 21 * s, y - 11 * s)} Q {P(x - 12 * s, y - 5 * s)} {P(x - 4 * s, y - 10 * s)} Q {P(x + 5 * s, y - 4 * s)} {P(x + 13 * s, y - 10 * s)} Q {P(x + 18 * s, y - 6 * s)} {P(x + 21 * s, y - 11 * s)}" fill="none" stroke="{OUT}" stroke-width="{OW * 0.7}"/>'
    svg += ell(x - 8 * s, y - 27 * s, 6 * s, 4 * s, C["white"], 0, rot=-25)
    for (dx, dy, a, c) in ((-10, -18, 30, "yellow"), (2, -29, -40, "blue"), (11, -20, 70, "green"), (-1, -15, -10, "white"), (9, -31, 15, "yellow"), (-14, -27, -60, "blue"), (15, -13, 40, "white")):
        cx, cy = x + dx * s, y + dy * s
        ux, uy = math.cos(math.radians(a)) * 3.2 * s, math.sin(math.radians(a)) * 3.2 * s
        svg += f'<path d="M {P(cx - ux, cy - uy)} L {P(cx + ux, cy + uy)}" stroke="{C[c]}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round"/>'
    for dx, dy in ((-30, 4), (33, 3), (6, 9)):
        svg += circ(x + dx * s, y + dy * s, 2.5 * s, col, OW * 0.4)
    return svg, (x - 46 * s, y - 37 * s, x + 48 * s, y + 12 * s)


def _dropped_scoop_small(x, y, s, col, m):
    """v0.14: the same puddle, with a smaller scoop sitting in it (its offsets from the puddle's middle scaled by m,
    outlines kept at full weight)."""
    svg = shape(f"M {P(x - 40 * s, y)} Q {P(x - 46 * s, y - 8 * s)} {P(x - 26 * s, y - 9 * s)} Q {P(x, y - 13 * s)} {P(x + 28 * s, y - 9 * s)} "
                f"Q {P(x + 48 * s, y - 7 * s)} {P(x + 40 * s, y + 1 * s)} Q {P(x + 30 * s, y + 9 * s)} {P(x + 12 * s, y + 6 * s)} "
                f"Q {P(x - 4 * s, y + 12 * s)} {P(x - 18 * s, y + 6 * s)} Q {P(x - 36 * s, y + 9 * s)} {P(x - 40 * s, y)} Z", col, OW * 0.8)
    by = y - 4 * s                     # the scoop rests in the puddle: offsets measured from here
    q = lambda dx, dy: (x + dx * m * s, by + (dy + 4) * m * s)
    cx, cy = q(0, -17)
    svg += ell(cx, cy, 22 * m * s, 19 * m * s, col)
    r = [q(-21, -11), q(-12, -5), q(-4, -10), q(5, -4), q(13, -10), q(18, -6), q(21, -11)]
    svg += f'<path d="M {P(*r[0])} Q {P(*r[1])} {P(*r[2])} Q {P(*r[3])} {P(*r[4])} Q {P(*r[5])} {P(*r[6])}" fill="none" stroke="{OUT}" stroke-width="{OW * 0.7}"/>'
    hx, hy = q(-8, -27)
    svg += ell(hx, hy, 6 * m * s, 4 * m * s, C["white"], 0, rot=-25)
    for (dx, dy, a, c) in ((-10, -18, 30, "yellow"), (2, -29, -40, "blue"), (11, -20, 70, "green"), (-1, -15, -10, "white"), (9, -31, 15, "yellow"), (-14, -27, -60, "blue"), (15, -13, 40, "white")):
        px, py = q(dx, dy)
        ux, uy = math.cos(math.radians(a)) * 3.2 * m * s, math.sin(math.radians(a)) * 3.2 * m * s
        svg += f'<path d="M {P(px - ux, py - uy)} L {P(px + ux, py + uy)}" stroke="{C[c]}" stroke-width="{2.4 * max(m, 0.85) * s:.1f}" stroke-linecap="round"/>'
    for dx, dy in ((-30, 4), (33, 3), (6, 9)):
        svg += circ(x + dx * s, y + dy * s, 2.5 * s, col, OW * 0.4)
    top = cy - 19 * m * s
    return svg, (x - 46 * s, top, x + 48 * s, y + 12 * s)


def scoop_splat(x, y, s=1.0, col=None):
    col = col or C["pink"]
    svg = shape(f"M {P(x - 30 * s, y)} Q {P(x - 34 * s, y - 14 * s)} {P(x - 14 * s, y - 16 * s)} Q {P(x, y - 30 * s)} {P(x + 16 * s, y - 16 * s)} "
                f"Q {P(x + 38 * s, y - 14 * s)} {P(x + 30 * s, y)} Q {P(x, y + 8 * s)} {P(x - 30 * s, y)} Z", col)
    return svg, (x - 38 * s, y - 30 * s, x + 38 * s, y + 8 * s)


def cone(x, y, s=1.0, rot=0):
    svg = f'<g transform="rotate({rot:.1f} {x:.1f} {y:.1f})">' + poly([(x - 12 * s, y), (x + 12 * s, y), (x, y + 34 * s)], C["wood_light"], OW * 0.8) + "</g>"
    return svg, (x - 14 * s, y - 2 * s, x + 14 * s, y + 36 * s)


# v0.56 (templates, switch TRAY; vision/flaws_v055.md G8 and C5): the tin's and the tray's body. Both were C["gray"], grey 159 on a lawn at 168,
# and the tray, a grey trough with a blue oval in it, "reads as a dog's water bowl". TIN56: a bright tin, grey 227, with a darker band
# under its rim; the tray below
TIN56 = "#dfe3e8"
TIN56_BAND = "#aeb5bf"


def paint_tin(x, y, s=1.0, col=None, v56=False):
    """A tin of paint standing on the ground at (x, y), lid off, a drip down the side (v0.9: a fence being
    painted with no paint anywhere read as odd)."""
    col = col or C["paint"]
    w, h = 30 * s, 30 * s
    if v56:
        svg = rect(x - w / 2, y - h, w, h, TIN56, 2 * s)
        svg += rect(x - w / 2, y - h + 3 * s, w, 5 * s, TIN56_BAND, 0, OW * 0.35)
        svg += ell(x, y - h, w / 2, 5 * s, col)
        svg += shape(f"M {P(x + w / 2 - 7 * s, y - h + 2 * s)} L {P(x + w / 2 - 7 * s, y - h + 15 * s)} Q {P(x + w / 2 - 4 * s, y - h + 19 * s)} {P(x + w / 2 - 1 * s, y - h + 15 * s)} L {P(x + w / 2 - 1 * s, y - h + 2 * s)} Z", col, OW * 0.35)
        svg += f'<path d="M {P(x - w / 2 + 2 * s, y - h)} Q {P(x, y - h - 22 * s)} {P(x + w / 2 - 2 * s, y - h)}" fill="none" stroke="{OUT}" stroke-width="{2.2 * s + 0.6:.1f}"/>'
        return svg, (x - w / 2 - 2, y - h - 22 * s, x + w / 2 + 2, y)
    svg = rect(x - w / 2, y - h, w, h, C["gray"], 2 * s)
    svg += ell(x, y - h, w / 2, 5 * s, col)
    svg += shape(f"M {P(x + w / 2 - 7 * s, y - h + 2 * s)} L {P(x + w / 2 - 7 * s, y - h + 13 * s)} Q {P(x + w / 2 - 4 * s, y - h + 16 * s)} {P(x + w / 2 - 1 * s, y - h + 13 * s)} L {P(x + w / 2 - 1 * s, y - h + 2 * s)} Z", col, 0)
    svg += f'<path d="M {P(x - w / 2 + 2 * s, y - h)} Q {P(x, y - h - 22 * s)} {P(x + w / 2 - 2 * s, y - h)}" fill="none" stroke="{OUT}" stroke-width="{2.2 * s + 0.6:.1f}"/>'
    return svg, (x - w / 2 - 2, y - h - 22 * s, x + w / 2 + 2, y)


def paint_tray(x, y, s=1.0, col=None, v56=False, f=1):
    col = col or C["paint"]
    if v56:
        # v0.56 (switch TRAY): a roller tray seen from above at a slant, its front wall toward the viewer: a square-cornered pan in the
        # tin's bright metal, the deep end (on the side f) full of paint and the shallow end a ramp with ribs across it and paint
        # smeared up its foot. Nothing round in it: the oval of paint in a trough was a bowl of water
        def X(dx):
            return x + f * dx * s
        svg = poly([(X(-46), y - 9 * s), (X(46), y - 9 * s), (X(43), y), (X(-43), y)], TIN56_BAND)              # the front wall
        svg += poly([(X(-46), y - 9 * s), (X(46), y - 9 * s), (X(38), y - 33 * s), (X(-38), y - 33 * s)], TIN56)   # the rim, seen from above
        svg += poly([(X(-41), y - 12 * s), (X(1), y - 12 * s), (X(1), y - 30 * s), (X(-35), y - 30 * s)], TIN56_BAND, OW * 0.5)   # the ramp
        for dx in (-33, -25, -17, -9):
            svg += line(X(dx), y - 13.5 * s, X(dx * 0.87), y - 28.5 * s, OUT, 1.6 * s + 0.4)
        svg += poly([(X(1), y - 12 * s), (X(41), y - 12 * s), (X(35), y - 30 * s), (X(1), y - 30 * s)], col, OW * 0.5)             # the well
        svg += shape(f"M {P(X(1), y - 12 * s)} L {P(X(-13), y - 12 * s)} Q {P(X(-8), y - 21 * s)} {P(X(-14), y - 30 * s)} L {P(X(1), y - 30 * s)} Z", col, OW * 0.5)
        return svg, (x - 48 * s, y - 35 * s, x + 48 * s, y)
    svg = poly([(x - 44 * s, y - 16 * s), (x + 44 * s, y - 16 * s), (x + 38 * s, y), (x - 38 * s, y)], C["gray"])
    svg += ell(x - 8 * s, y - 15 * s, 30 * s, 5 * s, col, OW * 0.6)
    return svg, (x - 46 * s, y - 20 * s, x + 46 * s, y)


def seed_tray(x, y, s=1.0, f=1, gap=3, bud=None):
    """v0.56 (templates, switch SEEDLING; vision/flaws_v055.md C6): a nursery tray standing on the ground at (x, y), earth in it and a row of
    seedlings, each a stem, two leaves and a bud; the place `gap` (counted from the side -f) is empty, its seedling being the one in the
    planter's hand. Dark, as such trays are: grey 60 on a lawn at 168."""
    bud = bud or C["pink"]
    svg = poly([(x - 42 * s, y - 15 * s), (x + 42 * s, y - 15 * s), (x + 38 * s, y), (x - 38 * s, y)], C["charcoal"])
    svg += poly([(x - 42 * s, y - 15 * s), (x + 42 * s, y - 15 * s), (x + 36 * s, y - 25 * s), (x - 36 * s, y - 25 * s)], C["soil"], OW * 0.7)
    for i, dx in enumerate((-27, -9, 9, 27)):
        if i == gap:
            svg += ell(x + f * dx * s, y - 20 * s, 6 * s, 2.6 * s, C["hole"], OW * 0.3)
            continue
        px = x + f * dx * s
        svg += stroke(poly_d([(px, y - 20 * s), (px, y - 38 * s)]), C["green"], 2.4 * s, OW * 0.45)
        svg += ell(px - 7.5 * s, y - 33 * s, 8.5 * s, 4.2 * s, C["green"], OW * 0.55, rot=32)
        svg += ell(px + 7.5 * s, y - 33 * s, 8.5 * s, 4.2 * s, C["green"], OW * 0.55, rot=-32)
        svg += ell(px, y - 43 * s, 5 * s, 6 * s, bud, OW * 0.55)
    return svg, (x - 44 * s, y - 50 * s, x + 44 * s, y)


def empty_pot65(x, y, s=1.0, f=1):
    """v0.65 (templates.PlantFlowers, the scene's switch PLANTCUE): a small empty flower pot lying on its side on the ground, its middle at x and
    its lowest line at y, the mouth turned to the side f and a little toward the viewer, dark inside. In the colour of the garden's pots (pot)."""
    col = "#c0643a"
    mx, bx = x + f * 15 * s, x - f * 20 * s
    svg = poly([(mx - f * 8 * s, y - 33 * s), (bx, y - 25 * s), (bx, y - 2 * s), (mx - f * 8 * s, y - 2.5 * s)], col, OW * 0.7)   # the body, narrowing to its base
    svg += poly([(mx - f * 10 * s, y - 36 * s), (mx, y - 36 * s), (mx, y), (mx - f * 10 * s, y)], col, OW * 0.7)                   # the rim's band
    svg += ell(mx, y - 18 * s, 4.5 * s, 18 * s, C["hole"], OW * 0.7)                                                               # the mouth, with nothing in it
    for dx, dy, r in ((10, 1.5, 2.6), (16, 4.5, 2.0), (21, 1.0, 1.7)):                                                             # crumbs of earth before it
        svg += ell(mx + f * dx * s, y - dy * s, r * s, r * 0.7 * s, C["soil"], OW * 0.4)
    return svg, (min(bx, mx + f * 23 * s) - 2 * s, y - 38 * s, max(bx, mx + f * 23 * s) + 2 * s, y + 1 * s)


PAW87_K = 4.0 / 7.0      # how much the ground's depth is squeezed on the picture: a print's pad is 7 wide and 4 deep
PAW87_P = dict(side=4.5, toes=((10.0, -6.6, 2.5), (12.6, 0.0, 2.7), (10.0, 6.6, 2.5)), toe_ry=0.62)
PAW87_P.update(__import__("json").loads(__import__("os").environ.get("TPDB_PAW87_P", "{}")))


def paw_prints(pts, s_fn, col=None, turned=False):
    """The paint tracks' paw prints, pts running from the tray to the dog.
    turned (v0.87, the scene's switch TRACKS; Sam, 2026-12-18: "tracks facing the wrong way"): each print's three toes lead the way the
    dog walked. The way is taken on the ground from the print before to the print after (a step up the picture is 1 / PAW87_K as long
    on the ground as it is drawn), the toes stand ahead of the pad along it (PAW87_P toes: how far ahead, how far to the side, the
    toe's radius), and the left and right paws fall to either side of the line walked (side). Without it, v0.86's prints: the toes
    above every pad, toward the top of the picture, whichever way the dog went, and the paws set apart along x. For a dog that walks
    straight up the picture the two drawings' toes stand in the same place."""
    col = col or C["paint"]
    svg = ""
    if turned:
        n, p = len(pts), PAW87_P
        for i, (x, y) in enumerate(pts):
            s = s_fn(y)
            ax, ay = pts[max(i - 1, 0)]
            bx, by = pts[min(i + 1, n - 1)]
            gx, gy = bx - ax, (by - ay) / PAW87_K
            ln = math.hypot(gx, gy) or 1.0
            ux, uy = gx / ln, gy / ln                      # along the walk, on the ground
            px, py = -uy, ux                               # across it
            side = p["side"] if i % 2 else -p["side"]
            svg += ell(x + side * px * s, y + side * py * PAW87_K * s, 7 * s, 4 * s, col, 0)
            for a, c, r in p["toes"]:
                c += side
                svg += ell(x + (a * ux + c * px) * s, y + (a * uy + c * py) * PAW87_K * s, r * s, r * p["toe_ry"] * s, col, 0)
        return svg
    for i, (x, y) in enumerate(pts):
        s = s_fn(y)
        off = (6 if i % 2 else -6) * s
        svg += ell(x + off, y, 7 * s, 4 * s, col, 0)
        for dx in (-6, 0, 6):
            svg += ell(x + off + dx * s, y - 7 * s, 2.6 * s, 2.0 * s, col, 0)
    return svg


def sprinkler(x, y, s=1.0, toward=1, reach=260, land=None, solid=False, v56=False):
    """land (v0.17): the point the longest arc comes down on (the soaked box's lid); the two shorter arcs fall on the
    grass short of it. solid (v0.19): unbroken arcs, outlined, with drops breaking off them (dashed arcs read as "a
    dotted trajectory rather than water").
    v56 (v0.56, the scene's switch SPRAY; vision/flaws_v055.md G3): in grey the arcs were 171 on grass at 168, two thin dark lines with
    the lawn's own grey between them. With it each arc has a white core and a slightly heavier edge, and the drops are white inside."""
    svg = ell(x, y - 6 * s, 20 * s, 8 * s, C["slate"]) + rect(x - 4 * s, y - 34 * s, 8 * s, 28 * s, C["charcoal"], 2 * s)
    svg += circ(x, y - 36 * s, 6 * s, C["gray"], OW * 0.6)
    arcs = ""
    for i, (h, d) in enumerate([(150, 0.75), (190, 1.0), (120, 0.55)]):
        ex, ey = x + toward * reach * d * s, y - 6 * s
        if land is not None:
            if d == 1.0:
                ex, ey = land
            else:
                # (the shorter arcs come down on the grass, a few drops bouncing where they land; ending a little above
                # the ground they "stop in mid-air")
                ex, ey = x + (land[0] - x) * d, y + 4 * s
                arcs += drops(ex, ey - 12 * s, s * 0.7, 2, 14)
        if solid and v56:
            q0, q1, q2 = (x, y - 38 * s), ((x + ex) / 2, y - h * s), (ex, ey)
            d_ = f"M {P(*q0)} Q {P(*q1)} {P(*q2)}"
            arcs += f'<path d="{d_}" fill="none" stroke="{OUT}" stroke-width="{5.0 * s + 3.0:.1f}" stroke-linecap="round"/>'
            arcs += f'<path d="{d_}" fill="none" stroke="{C["water_light"]}" stroke-width="{5.0 * s:.1f}" stroke-linecap="round"/>'
            arcs += f'<path d="{d_}" fill="none" stroke="{C["white"]}" stroke-width="{2.2 * s:.1f}" stroke-linecap="round"/>'
            for t in (0.58, 0.76):
                u = 1 - t
                qx = u * u * q0[0] + 2 * u * t * q1[0] + t * t * q2[0]
                qy = u * u * q0[1] + 2 * u * t * q1[1] + t * t * q2[1]
                arcs += circ(qx + toward * 4 * s, qy - 9 * s, 2.8 * s, C["white"], OW * 0.45)
            continue
        if solid:
            q0, q1, q2 = (x, y - 38 * s), ((x + ex) / 2, y - h * s), (ex, ey)
            d_ = f"M {P(*q0)} Q {P(*q1)} {P(*q2)}"
            arcs += f'<path d="{d_}" fill="none" stroke="{OUT}" stroke-width="{4.2 * s + 2.2:.1f}" stroke-linecap="round"/>'
            arcs += f'<path d="{d_}" fill="none" stroke="{C["water_light"]}" stroke-width="{4.2 * s:.1f}" stroke-linecap="round"/>'
            for t in (0.58, 0.76):
                u = 1 - t
                qx = u * u * q0[0] + 2 * u * t * q1[0] + t * t * q2[0]
                qy = u * u * q0[1] + 2 * u * t * q1[1] + t * t * q2[1]
                arcs += circ(qx + toward * 4 * s, qy - 9 * s, 2.4 * s, C["water_light"], OW * 0.4)
            continue
        arcs += f'<path d="M {P(x, y - 38 * s)} Q {P((x + ex) / 2, y - h * s)} {P(ex, ey)}" fill="none" stroke="{C["water"]}" stroke-width="{3.5 * s + 1:.1f}" stroke-dasharray="{10 * s:.1f} {8 * s:.1f}" stroke-linecap="round"/>'
    far = land[0] if land is not None else x + toward * reach * s
    return svg, arcs, (min(x, far) - 10, y - 200 * s, max(x, far) + 10, y)


# v0.59 (the scene's switch SPRAY of sw59, templates._sprinkler_place56; vision/flaws_v058.md O5): the water lands ON the parcel. In v0.58
# the longest arc's end lay under the parcel, which is drawn after the spray, so the arc stopped at the lid's corner, and the other two
# came down on the grass 60 and 110 units short of it: "the arcs land just short of it on the grass, so it could also be read as the edge
# of the spray only splashing it." Now the longest arc comes down on the lid, `lid` units in from its near edge, and its last stretch is
# drawn over the parcel; the middle arc ends on the parcel's near side, `side` units above its foot (on the side face where that face is
# seen, at the front's near edge where it is not); the shortest still falls on the grass, at `short` of the way to the lid's near edge,
# where it fell before. The sprinkler, its hose, its box and the parcel are where they were.
SPRAY59 = dict(lid=22.0, side=34.0, short=0.55)


def sprinkler59(x, y, s, toward, reach, land, box, bs):
    """v0.59 (SPRAY59): sprinkler(x, y, s, toward, reach, land=land, solid=True, v56=True) with two of its three arcs ending on the parcel
    parcel56(*box, bs). Returns the sprinkler, the arcs (drawn with it, before the parcel), the sprinkler's box as it was, the stretches
    of the arcs that lie over the parcel (drawn after it), and the two points where water meets the parcel: on the lid and on the near side."""
    svg, _, bb = sprinkler(x, y, s, toward, reach, land=land, solid=True, v56=True)
    px, py = box
    top = (px + (6 - toward * (37 - SPRAY59["lid"])) * bs, py - 56 * bs)
    side = (px - 36 * bs, py - SPRAY59["side"] * bs) if toward > 0 else (px + 43 * bs, py - SPRAY59["side"] * bs)
    q0 = (x, y - 38 * s)
    arcs = over = ""

    widths = ((OUT, 5.0 * s + 3.0), (C["water_light"], 5.0 * s), (C["white"], 2.2 * s))

    def strokes(d_, cap="round"):
        return "".join(f'<path d="{d_}" fill="none" stroke="{c_}" stroke-width="{w_:.1f}" stroke-linecap="{cap}"/>' for c_, w_ in widths)
    for h, q2, onto in ((150, side, toward < 0), (190, top, True), (120, (x + (land[0] - x) * SPRAY59["short"], y + 4 * s), None)):
        q1 = ((x + q2[0]) / 2, y - h * s)
        if onto is None:
            arcs += drops(q2[0], q2[1] - 12 * s, s * 0.7, 2, 14)        # (the arc that comes down on the grass, a few drops bouncing)
        arcs += strokes(f"M {P(*q0)} Q {P(*q1)} {P(*q2)}")

        def at(t):
            u = 1 - t
            return u * u * q0[0] + 2 * u * t * q1[0] + t * t * q2[0], u * u * q0[1] + 2 * u * t * q1[1] + t * t * q2[1]
        for t in (0.58, 0.76):
            qx, qy = at(t)
            arcs += circ(qx + toward * 4 * s, qy - 9 * s, 2.8 * s, C["white"], OW * 0.45)
        if onto:
            # the arc's last stretch again, over the parcel: from 7 units before the parcel's near edge to the arc's end (every stroke
            # with a flat start, so that nothing shows where it begins, and a round end drawn as a disc)
            edge = px - toward * 37 * bs if toward > 0 else px + 49 * bs
            t0 = 0.99
            while t0 > 0.5 and (edge - at(t0)[0]) * toward < 7 * bs:
                t0 -= 0.01
            d_ = f"M {P(*at(t0))} Q {P(q1[0] + (q2[0] - q1[0]) * t0, q1[1] + (q2[1] - q1[1]) * t0)} {P(*q2)}"
            for c_, w_ in widths:
                over += f'<path d="{d_}" fill="none" stroke="{c_}" stroke-width="{w_:.1f}" stroke-linecap="butt"/>'
                over += f'<circle cx="{q2[0]:.1f}" cy="{q2[1]:.1f}" r="{w_ / 2:.1f}" fill="{c_}"/>'
    return svg, arcs, bb, over, top, side


def wet_marks59(x, y, s, near, top, side, w=74, h=50):
    """v0.59 (SPRAY59): wet_marks56's marks with the drops where the water now meets the parcel: three bouncing off the lid round the point
    `top`, where the longest arc comes down, and two off the near side at `side`, where the middle one ends. The drip down the near third
    of the front is wet_marks56's. Its dashed line of water running off the near corner is left out: the middle arc now ends there."""
    svg = ""
    for dx, dy, r in ((-near * 11, -6, 3.0), (-near * 4, -15, 2.6), (near * 14, -4, 2.4)):
        svg += circ(top[0] + dx * s, top[1] + dy * s, r * s, C["white"], OW * 0.45)
    for dx, dy, r in ((near * 9, 3, 2.6), (near * 4, 13, 2.2)):
        svg += circ(side[0] + dx * s, side[1] + dy * s, r * s, C["white"], OW * 0.45)
    fx = x + near * 0.31 * w * s
    svg += f'<path d="M {P(fx, y - 0.98 * h * s)} L {P(fx, y - 0.60 * h * s)}" stroke="{C["water_light"]}" stroke-width="{3.4 * s:.1f}" stroke-linecap="round"/>'
    svg += f'<path d="M {P(fx, y - 0.94 * h * s)} L {P(fx, y - 0.70 * h * s)}" stroke="{C["white"]}" stroke-width="{1.3 * s:.1f}" stroke-linecap="round"/>'
    svg += circ(fx, y - 0.60 * h * s + 2 * s, 2.8 * s, C["water_light"], 0)
    return svg


def wet_marks(x, y, s=1.0, w=74, h=50):
    """v0.17: a cardboard box being soaked: two drips running down its front, a little water
    splashing off the lid's edges and a puddle at its foot (drops drawn above the lid read as "water coming out of the box")."""
    svg = ""      # (the puddle at its foot is drawn under the box by the template)
    # (no darker wet patches: on the bench the blotches made the box "a hay or straw bale", "a crate", "wood grain")
    # (v0.27: short, from the lid's edge: two lines down its whole front read as slats: "a wooden crate")
    for dx, top, bot in ((-0.30, -0.98, -0.66), (0.22, -0.98, -0.52)):
        svg += f'<path d="M {P(x + dx * w * s, y + top * h * s)} L {P(x + dx * w * s, y + bot * h * s)}" stroke="{C["water_light"]}" stroke-width="{3.2 * s:.1f}" stroke-linecap="round"/>'
        svg += circ(x + dx * w * s, y + bot * h * s + 2 * s, 2.6 * s, C["water_light"], 0)
    # water running off the lid's two front corners
    for side in (-1, 1):
        cx = x + side * (w / 2 + (6 if side > 0 else 0)) * s
        svg += f'<path d="M {P(cx, y - (h + 4) * s)} q {side * 9 * s:.1f} {4 * s:.1f} {side * 11 * s:.1f} {16 * s:.1f}" fill="none" stroke="{C["water"]}" stroke-width="{3 * s:.1f}" stroke-linecap="round" stroke-dasharray="{7 * s:.1f} {5 * s:.1f}"/>'
    return svg


def wet_marks56(x, y, s=1.0, near=-1, w=74, h=50):
    """v0.56 (the scene's switch PARCEL): the parcel the water has only just reached. near: the side the water comes from (-1 its left, 1 its
    right). Drops bouncing off the lid's near edge, where the longest arc comes down, one drip from that edge down the near third of the
    front, and water running off the near corner; the far half of the box is dry, and so is the label."""
    svg = ""
    ex = x + (6 + near * 31) * s            # the lid's near edge, where the template lands the arc
    for dx, dy, r in ((near * 7, -9, 3.0), (-near * 9, -13, 2.6), (near * 15, -2, 2.4)):
        svg += circ(ex + dx * s, y - (h + 6) * s + dy * s, r * s, C["white"], OW * 0.45)
    fx = x + near * 0.31 * w * s
    svg += f'<path d="M {P(fx, y - 0.98 * h * s)} L {P(fx, y - 0.60 * h * s)}" stroke="{C["water_light"]}" stroke-width="{3.4 * s:.1f}" stroke-linecap="round"/>'
    svg += f'<path d="M {P(fx, y - 0.94 * h * s)} L {P(fx, y - 0.70 * h * s)}" stroke="{C["white"]}" stroke-width="{1.3 * s:.1f}" stroke-linecap="round"/>'
    svg += circ(fx, y - 0.60 * h * s + 2 * s, 2.8 * s, C["water_light"], 0)
    cx = x + near * (w / 2 + (6 if near > 0 else 0)) * s
    svg += f'<path d="M {P(cx, y - (h + 4) * s)} q {near * 9 * s:.1f} {4 * s:.1f} {near * 11 * s:.1f} {16 * s:.1f}" fill="none" stroke="{C["water"]}" stroke-width="{3 * s:.1f}" stroke-linecap="round" stroke-dasharray="{7 * s:.1f} {5 * s:.1f}"/>'
    return svg


def drops(x, y, s=1.0, n=3, spread=18):
    svg = ""
    for i in range(n):
        dx = (i - (n - 1) / 2) * spread * s
        dy = (i % 2) * 14 * s
        svg += shape(f"M {P(x + dx, y + dy - 9 * s)} Q {P(x + dx + 6 * s, y + dy + 2 * s)} {P(x + dx, y + dy + 5 * s)} Q {P(x + dx - 6 * s, y + dy + 2 * s)} {P(x + dx, y + dy - 9 * s)} Z",
                     C["water_light"], OW * 0.5)
    return svg


def water_stream(p0, direction, s=1.0, length=170, upward=False, spread=0.0, splash=False, solid=False, style=None):
    """A stream leaving p0 along `direction`; it falls under gravity unless `upward` (the contradiction).
    v0.16 styles for falling water: "shower" (a fan of droplet lines from a watering can's rose) and "pour" (a stream
    from a pan's lip, wide at the lip and thinning as it falls, drops breaking off at its end)."""
    dx, dy = direction
    n = math.hypot(dx, dy) or 1
    dx, dy = dx / n, dy / n
    L = length * s
    if style in ("shower", "pour") and not upward:
        c1 = (p0[0] + dx * L * 0.45, p0[1] + dy * L * 0.45)
        end = (p0[0] + dx * L * 0.70, p0[1] + L * 0.85)
        c2 = (end[0] - dx * L * 0.05, end[1] - L * 0.35)
        if style == "pour":
            # poured water leaves the lip and falls almost straight down
            c1 = (p0[0] + dx * L * 0.16, p0[1] + max(0.0, dy) * L * 0.16)
            end = (p0[0] + dx * L * 0.30, p0[1] + L * 0.92)
            c2 = (end[0] - dx * L * 0.02, end[1] - L * 0.55)

        def bez(t, a=p0, b=c1, c=c2, d=end):
            u = 1 - t
            return (u ** 3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * c[0] + t ** 3 * d[0],
                    u ** 3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * c[1] + t ** 3 * d[1])
        svg = ""
        xs, ys = [p0[0], end[0]], [p0[1], end[1]]
        if style == "shower":
            # four lines of round drops fanning out from the rose, each falling under gravity
            for i, off in enumerate((-1.5, -0.5, 0.5, 1.5)):
                e = (end[0] + off * 11 * s, end[1] + abs(off) * 3 * s)
                k1 = (c1[0] + off * 3 * s, c1[1] + off * 2 * s)
                k2 = (c2[0] + off * 8 * s, c2[1])
                d = f"M {P(p0[0] + off * 2 * s, p0[1] + off * 1.5 * s)} C {P(*k1)} {P(*k2)} {P(*e)}"
                # (short streaks rather than dots: lines of round drops read as "a beaded chain or dotted line")
                svg += f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{3.2 * s + 1.6:.1f}" stroke-linecap="round" stroke-dasharray="{9 * s:.1f} {7 * s:.1f}" stroke-dashoffset="{i * 5 * s:.1f}"/>'
                svg += f'<path d="{d}" fill="none" stroke="{C["water_light"]}" stroke-width="{3.2 * s:.1f}" stroke-linecap="round" stroke-dasharray="{9 * s:.1f} {7 * s:.1f}" stroke-dashoffset="{i * 5 * s:.1f}"/>'
                xs.append(e[0]); ys.append(e[1])
            svg += drops(end[0], end[1] - 4 * s, s * 1.0, 3, 16)
        else:
            # a ribbon of water, 8 px wide at the lip and 3 px at its end, with a white glint, and drops breaking off below
            left, right = [], []
            N = 24
            for k in range(N + 1):
                t = k / N
                x0, y0 = bez(t)
                x1, y1 = bez(min(1.0, t + 0.01))
                tx_, ty_ = x1 - x0, y1 - y0
                nn = math.hypot(tx_, ty_) or 1
                nx, ny = -ty_ / nn, tx_ / nn
                w = (12.0 - 8.0 * t) * s / 2
                left.append((x0 + nx * w, y0 + ny * w))
                right.append((x0 - nx * w, y0 - ny * w))
            ribbon = "M " + " L ".join(P(*q) for q in left + right[::-1]) + " Z"
            svg += f'<path d="{ribbon}" fill="{C["water_light"]}" stroke="{OUT}" stroke-width="{OW * 0.55:.1f}" stroke-linejoin="round"/>'
            glint = " ".join(P(*bez(k / 20)) for k in range(1, 13))
            svg += f'<path d="M {glint}" fill="none" stroke="{C["white"]}" stroke-width="{1.8 * s:.1f}" stroke-linecap="round" stroke-opacity="0.85"/>'
            svg += drops(end[0], end[1] + 8 * s, s * 1.0, 3, 14)
        return svg, (min(xs) - 22 * s, min(ys) - 22 * s, max(xs) + 22 * s, max(ys) + 26 * s), end
    if style == "jet" and not upward:
        # v0.19 (revision 17): a hose's jet: an unbroken ribbon of water, wide at the nozzle and thinning as it arcs down,
        # with a white glint and drops breaking off its last third (dashed, it read as "a dashed line with gaps (could
        # read as a dotted line)"; one even-width line had read as "a solid bent tube")
        c1 = (p0[0] + dx * L * 0.45, p0[1] + dy * L * 0.45)
        end = (p0[0] + dx * L * 0.70, p0[1] + L * 0.85)
        c2 = (end[0] - dx * L * 0.05, end[1] - L * 0.35)

        def bez(t, a=p0, b=c1, c=c2, d=end):
            u = 1 - t
            return (u ** 3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * c[0] + t ** 3 * d[0],
                    u ** 3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * c[1] + t ** 3 * d[1])
        left, right = [], []
        N = 28
        for k in range(N + 1):
            t = k / N
            x0, y0 = bez(t)
            x1, y1 = bez(min(1.0, t + 0.01))
            tx_, ty_ = x1 - x0, y1 - y0
            nn = math.hypot(tx_, ty_) or 1
            nx, ny = -ty_ / nn, tx_ / nn
            # (widening as it goes, as a jet spreads: one even thin line read as "a thin second tube or wire")
            w = (8.0 + 6.0 * t) * s / 2
            left.append((x0 + nx * w, y0 + ny * w))
            right.append((x0 - nx * w, y0 - ny * w))
        ribbon = "M " + " L ".join(P(*q) for q in left + right[::-1]) + " Z"
        svg = f'<path d="{ribbon}" fill="{C["water_light"]}" stroke="{OUT}" stroke-width="{OW * 0.55:.1f}" stroke-linejoin="round"/>'
        glint = " ".join(P(*bez(k / 24)) for k in range(1, 16))
        svg += f'<path d="M {glint}" fill="none" stroke="{C["white"]}" stroke-width="{1.8 * s:.1f}" stroke-linecap="round" stroke-opacity="0.85"/>'
        # drops spraying off both sides of the arc's second half
        for t, off, side in ((0.48, 11, 1), (0.58, 13, -1), (0.66, 14, 1), (0.76, 15, -1), (0.84, 15, 1), (0.92, 14, -1)):
            x0, y0 = bez(t)
            x1, y1 = bez(t + 0.01)
            nn = math.hypot(x1 - x0, y1 - y0) or 1
            nx, ny = -(y1 - y0) / nn, (x1 - x0) / nn
            if ny > 0:
                nx, ny = -nx, -ny
            svg += circ(x0 + side * nx * off * s, y0 + side * ny * off * s, 2.8 * s, C["water_light"], OW * 0.45)
        svg += drops(end[0], end[1] + (-10 if splash else 12) * s, s * 1.2, 3, 18)
        xs = [p0[0], c1[0], c2[0], end[0]]
        ys = [p0[1], c1[1], c2[1], end[1]]
        return svg, (min(xs) - 16, min(ys) - 22 * s, max(xs) + 16, max(ys) + 22 * s), end
    if upward and solid and style == "up56":
        # v0.56 (the scene's switch UPW; vision/flaws_v055.md I8): the rising water drawn as the water that falls from a can is drawn
        # ("shower", above): four lines of short streaks leaving the rose and fanning out as they rise, drops above them, no ribbon and
        # no outline round the whole. The line it follows and its box are UPW47's, so nothing is placed differently.
        c1 = (p0[0] + dx * L * 0.30, p0[1] - L * 0.08)
        c2 = (p0[0] + dx * L * 0.48, p0[1] - L * 0.42)
        end = (p0[0] + dx * L * 0.50, p0[1] - L * 0.78)
        g_ = 1 if dx >= 0 else -1
        svg = ""
        for i, off in enumerate((-1.5, -0.5, 0.5, 1.5)):
            # (off > 0: the outer side of the bend, lower at the rose and farther out at the top)
            a_ = (p0[0], p0[1] + off * 2.0 * s)
            k1 = (c1[0] + g_ * off * 1.5 * s, c1[1] + off * 3.5 * s)
            k2 = (c2[0] + g_ * off * 7.0 * s, c2[1] + off * 1.5 * s)
            e = (end[0] + g_ * off * 9.0 * s, end[1] + abs(off) * 5.0 * s)
            d = f"M {P(*a_)} C {P(*k1)} {P(*k2)} {P(*e)}"
            svg += f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{3.6 * s + 1.6:.1f}" stroke-linecap="round" stroke-dasharray="{9 * s:.1f} {7 * s:.1f}" stroke-dashoffset="{i * 5 * s:.1f}"/>'
            svg += f'<path d="{d}" fill="none" stroke="{C["water_light"]}" stroke-width="{3.6 * s:.1f}" stroke-linecap="round" stroke-dasharray="{9 * s:.1f} {7 * s:.1f}" stroke-dashoffset="{i * 5 * s:.1f}"/>'
        # the drops above them, each with its point trailing below it: drops on their way up (drops() draws them falling, point up)
        ds = s * 1.1
        for i in range(3):
            qx, qy = end[0] + (i - 1) * 16 * ds, end[1] - 14 * s - (0 if i % 2 else 8) * ds
            svg += shape(f"M {P(qx, qy + 9 * ds)} Q {P(qx + 6 * ds, qy - 2 * ds)} {P(qx, qy - 5 * ds)} Q {P(qx - 6 * ds, qy - 2 * ds)} {P(qx, qy + 9 * ds)} Z",
                         C["water_light"], OW * 0.5)
        xs = [p0[0], c1[0], c2[0], end[0]]
        ys = [p0[1], c1[1], c2[1], end[1]]
        return svg, (min(xs) - 16, min(ys) - 30 * s, max(xs) + 16, max(ys) + 22 * s), end
    if upward and solid:
        # v0.10: the water leaves the spout already rising, like a pour turned upside down (starting
        # down toward the flowers and curving up, it read as a spray arcing over them)
        c1 = (p0[0] + dx * L * 0.30, p0[1] - L * 0.08)
        c2 = (p0[0] + dx * L * 0.48, p0[1] - L * 0.42)
        end = (p0[0] + dx * L * 0.50, p0[1] - L * 0.78)
        if WATER44 == "B":
            # v0.44 (WATER44): a ribbon 12 px wide at the spout and 4 px at its top, a white glint, drops breaking off both sides of its top third
            # and a few above it
            def bez(t, a=p0, b=c1, c=c2, d=end):
                u_ = 1 - t
                return (u_ ** 3 * a[0] + 3 * u_ * u_ * t * b[0] + 3 * u_ * t * t * c[0] + t ** 3 * d[0],
                        u_ ** 3 * a[1] + 3 * u_ * u_ * t * b[1] + 3 * u_ * t * t * c[1] + t ** 3 * d[1])
            left, right = [], []
            for k in range(25):
                t = k / 24
                x0, y0 = bez(t)
                x1, y1 = bez(min(1.0, t + 0.01))
                nn = math.hypot(x1 - x0, y1 - y0) or 1
                nx, ny = -(y1 - y0) / nn, (x1 - x0) / nn
                if UPW47 == "B" and k == 24:
                    # (the last point has no next one: the direction of the step before it; in O the ribbon closes to a point there)
                    xb, yb = bez(0.99)
                    nn = math.hypot(x0 - xb, y0 - yb) or 1
                    nx, ny = -(y0 - yb) / nn, (x0 - xb) / nn
                w = ((10.0 - 3.0 * t) if UPW47 == "B" else (12.0 - 8.0 * t)) * s / 2
                left.append((x0 + nx * w, y0 + ny * w))
                right.append((x0 - nx * w, y0 - ny * w))
            if UPW47 == "B":
                # (the round top: half a circle from the left edge's end over the stream's line to the right edge's)
                tx_, ty_ = -ny, nx
                if ty_ > 0:
                    tx_, ty_ = -tx_, -ty_
                left += [(end[0] + (nx * math.cos(a_) + tx_ * math.sin(a_)) * w, end[1] + (ny * math.cos(a_) + ty_ * math.sin(a_)) * w)
                         for a_ in (math.radians(k * 22.5) for k in range(1, 8))]
            ribbon = "M " + " L ".join(P(*q) for q in left + right[::-1]) + " Z"
            svg = f'<path d="{ribbon}" fill="{C["water_light"]}" stroke="{OUT}" stroke-width="{OW * 0.55:.1f}" stroke-linejoin="round"/>'
            glint = " ".join(P(*bez(k / 20)) for k in range(1, 14 if UPW47 != "B" else 18))
            svg += f'<path d="M {glint}" fill="none" stroke="{C["white"]}" stroke-width="{1.8 * s:.1f}" stroke-linecap="round" stroke-opacity="0.85"/>'
            for t, off, side in () if UPW47 == "B" else ((0.62, 10, 1), (0.72, 12, -1), (0.82, 12, 1), (0.92, 11, -1)):
                x0, y0 = bez(t)
                x1, y1 = bez(t + 0.01)
                nn = math.hypot(x1 - x0, y1 - y0) or 1
                nx, ny = -(y1 - y0) / nn, (x1 - x0) / nn
                svg += circ(x0 + side * nx * off * s, y0 + side * ny * off * s, 2.8 * s, C["water_light"], OW * 0.45)
            svg += drops(end[0], end[1] - 18 * s, s * 1.1, 3, 16)
            xs = [p0[0], c1[0], c2[0], end[0]]
            ys = [p0[1], c1[1], c2[1], end[1]]
            return svg, (min(xs) - 16, min(ys) - 30 * s, max(xs) + 16, max(ys) + 22 * s), end
    elif upward:
        c1 = (p0[0] + dx * L * 0.35, p0[1] + dy * L * 0.35)
        end = (p0[0] + dx * L * 0.55, p0[1] - L * 0.75)
        c2 = (end[0] + dx * L * 0.05, end[1] + L * 0.25)
    else:
        c1 = (p0[0] + dx * L * 0.45, p0[1] + dy * L * 0.45)
        end = (p0[0] + dx * L * 0.70, p0[1] + L * 0.85)
        c2 = (end[0] - dx * L * 0.05, end[1] - L * 0.35)
    d = f"M {P(*p0)} C {P(*c1)} {P(*c2)} {P(*end)}"
    if solid:
        # v0.10: one unbroken stream (the dashed upward stream read as "a string of beads")
        svg = f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{9 * s + 4:.1f}" stroke-linecap="round"/>'
        svg += f'<path d="{d}" fill="none" stroke="{C["water_light"]}" stroke-width="{9 * s:.1f}" stroke-linecap="round"/>'
        svg += f'<path d="{d}" fill="none" stroke="{C["white"]}" stroke-width="{2.5 * s:.1f}" stroke-linecap="round" stroke-opacity="0.85"/>'
        svg += drops(end[0], end[1] + (-18 if upward else (-10 if splash else 12)) * s, s * 1.2, 3, 18)
        xs = [p0[0], c1[0], c2[0], end[0]]
        ys = [p0[1], c1[1], c2[1], end[1]]
        return svg, (min(xs) - 12, min(ys) - 22 * s, max(xs) + 12, max(ys) + 22 * s), end
    # broken stream: short outlined dashes with gaps, plus a light core, so it reads as falling water
    svg = f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{9 * s + 4:.1f}" stroke-linecap="round" stroke-dasharray="{20 * s:.1f} {11 * s:.1f}"/>'
    svg += f'<path d="{d}" fill="none" stroke="{C["water_light"]}" stroke-width="{9 * s:.1f}" stroke-linecap="round" stroke-dasharray="{20 * s:.1f} {11 * s:.1f}"/>'
    svg += f'<path d="{d}" fill="none" stroke="{C["white"]}" stroke-width="{2.5 * s:.1f}" stroke-dasharray="{8 * s:.1f} {23 * s:.1f}" stroke-linecap="round" stroke-opacity="0.9"/>'
    svg += drops(end[0], end[1] + (-18 if upward else (-10 if splash else 12)) * s, s * 1.2, 3, 18)
    xs = [p0[0], c1[0], c2[0], end[0]]
    ys = [p0[1], c1[1], c2[1], end[1]]
    return svg, (min(xs) - 12, min(ys) - 22 * s, max(xs) + 12, max(ys) + 22 * s), end


def dirt_heap(x, y, s=1.0, w=50, h=46):
    """v0.27: a lumpy heap of dug soil with clods at its foot (one smooth curve read as "a neat flat-bottomed dome", "a thin brown arch")."""
    W, H_ = w * s, h * s
    d = (f"M {P(x - W, y)} Q {P(x - W * 0.86, y - H_ * 0.42)} {P(x - W * 0.52, y - H_ * 0.52)} Q {P(x - W * 0.40, y - H_ * 1.0)} {P(x - W * 0.02, y - H_ * 0.98)} "
         f"Q {P(x + W * 0.36, y - H_ * 0.96)} {P(x + W * 0.46, y - H_ * 0.56)} Q {P(x + W * 0.86, y - H_ * 0.46)} {P(x + W, y)} Z")
    svg = shape(d, C["soil"])
    svg += f'<path d="M {P(x - W * 0.30, y - H_ * 0.58)} q {W * 0.14:.1f} {-H_ * 0.14:.1f} {W * 0.30:.1f} {-H_ * 0.05:.1f} M {P(x + W * 0.02, y - H_ * 0.28)} q {W * 0.16:.1f} {-H_ * 0.10:.1f} {W * 0.30:.1f} {H_ * 0.02:.1f}" fill="none" stroke="{OUT}" stroke-width="{1.8 * s + 0.4:.1f}" stroke-linecap="round"/>'
    for dx, dy, r in ((-1.04, -0.03, 5.0), (1.06, -0.05, 5.5), (0.70, 0.03, 4.0), (-0.62, 0.04, 3.6)):
        svg += circ(x + dx * W, y + dy * H_, r * s, C["soil"], OW * 0.55)
    return svg


def dustpan(x, y, s=1.0, f=1, col=None):
    """v0.10: a dustpan lying on the ground, its open lip facing -f (toward the swept heap), its short
    handle toward +f."""
    col = col or C["red"]
    lip, back = x - f * 22 * s, x + f * 14 * s
    svg = poly([(lip, y + 2 * s), (lip, y - 5 * s), (back, y - 16 * s), (back, y + 2 * s)], col, OW * 0.8)
    svg += poly([(back, y - 13 * s), (back + f * 30 * s, y - 20 * s), (back + f * 31 * s, y - 15 * s), (back, y - 7 * s)], col, OW * 0.7)
    svg += line(lip + f * 3 * s, y - 1 * s, back - f * 2 * s, y - 1 * s, OUT, 1.6 * s)
    xs = (lip, back + f * 31 * s)
    return svg, (min(xs) - 2, y - 22 * s, max(xs) + 2, y + 4 * s)


def dustpan_open(x, y, s=1.0, f=1, col=None, dust=None, turn=60.0):
    """v0.47 (templates.FORK47): a dustpan lying on the ground with its mouth turned to the viewer and, by 90 - `turn` degrees, toward -f, so
    that its open tray shows: a wide lip, side walls rising to a back wall, a short thick handle standing up from the back wall toward +f
    and, with `dust`, sweepings of that colour already in the tray. (x, y) is the middle of the lip. (v0.10's pan, a flat wedge on a long
    thin handle seen from the side, was taken for a trowel.) Returns the drawing, its box and its far side's x."""
    col = col or C["red"]
    a = math.radians(turn)
    ax, ay = math.cos(a), math.sin(a)          # the pan's axis on the ground, from the lip to the handle
    nx, ny = -ay, ax
    wm, wb, L, hh = 15.0, 11.5, 24.0, 9.0      # half-widths at the lip and at the back wall, the tray's depth, the walls' height

    def pt(u, w, h=0.0):
        """u along the axis, w across it, h up; the ground's depth drawn at half its length"""
        return (x + f * (u * ax + w * nx) * s, y - (0.5 * (u * ay + w * ny) + h) * s)

    M1, M2, B1, B2, T1, T2 = pt(0, wm), pt(0, -wm), pt(L, wb), pt(L, -wb), pt(L, wb, hh), pt(L, -wb, hh)
    h0, h1 = pt(L, 0, hh * 0.5), pt(L + 15, 0, hh * 0.5 + 8)
    svg = poly([M1, M2, B2, B1], "#a53030", OW * 0.7)                                              # the tray's floor
    svg += line(h0[0], h0[1], h1[0], h1[1], OUT, 9.0 * s) + line(h0[0], h0[1], h1[0], h1[1], col, 9.0 * s - 2 * OW * 0.7)   # the handle
    svg += poly([M1, B1, T1], col, OW * 0.7)                                                       # the far side wall
    svg += poly([B1, B2, T2, T1], col, OW * 0.7)                                                   # the back wall
    if dust:
        c = pt(L * 0.45, -1.0)
        svg += ell(c[0], c[1], 9.5 * s, 3.8 * s, dust, OW * 0.45)
    svg += poly([M2, B2, T2], col, OW * 0.7)                                                       # the near side wall
    pts = [M1, M2, B1, B2, T1, T2, (h1[0] - 5 * s, h1[1] - 5 * s), (h1[0] + 5 * s, h1[1] + 5 * s)]
    end = max(p[0] * f for p in pts) * f
    return svg, (min(p[0] for p in pts) - 2, min(p[1] for p in pts) - 2, max(p[0] for p in pts) + 2, max(p[1] for p in pts) + 2), end


def dustpan_flat(x, y, s=1.0, f=1, col=None, turn=22.0):
    """v0.89 (the scene's switch PANFLAT of sw89; vision/flaws_v088.md R10): a dustpan lying flat on the ground, let go of. dustpan_open's short handle stood
    up from the back wall, so the pan looked held by someone who was not there. Here the wide tray opens toward -f, `turn` degrees off the picture's
    own line, its floor and low walls in full view, and the handle, a flat bar with a round end and a hole to hang it by, lies on the ground beyond the
    back wall. The tray is empty (dust in it made it harder to make out). (x, y) is the middle of the lip. Returns the drawing, its box and the point on
    the ground under the handle's end."""
    col, dark = col or C["red"], "#a53030"
    a = math.radians(turn)
    ax, ay = math.cos(a), math.sin(a)          # the pan's axis on the ground, from the lip to the handle's end
    nx, ny = -ay, ax
    L, wm, wb, hh = 22.0, 16.0, 12.5, 5.5      # the tray's depth, its half-widths at the lip and at the back wall, the walls' height
    e, hw, th = L + 15.5, 4.4, 2.2             # the handle's end, half its width, its thickness

    def pt(u, w, h=0.0):
        """u along the axis, w across it, h up; the ground's depth drawn at a little over half its length"""
        return (x + f * (u * ax + w * nx) * s, y - (0.55 * (u * ay + w * ny) + h) * s)

    def bar(h):
        tip = [pt(e - hw + hw * math.sin(math.pi * i / 10), hw * math.cos(math.pi * i / 10), h) for i in range(11)]
        return [pt(L - 1, 3.0, h), pt(L + 4, hw * 0.9, h)] + tip + [pt(L + 4, -hw * 0.9, h), pt(L - 1, -3.0, h)]

    M1, M2, B1, B2, T1, T2 = pt(0, wm), pt(0, -wm), pt(L, wb), pt(L, -wb), pt(L, wb, hh), pt(L, -wb, hh)
    under = [pt(-1, -wm - 2.0), pt(L + 1.5, -wb - 3.0), pt(L + 3, -hw - 3.2), pt(e, -hw - 3.2), pt(e + 2.5, -1), pt(e, hw), pt(L, hw)]
    lo, li = OW * 0.62, OW * 0.42
    svg = '<path d="M ' + " L ".join(P(*q) for q in under) + ' Z" fill="#000" fill-opacity="0.16"/>'       # its shadow on the ground
    svg += poly(bar(0), dark, lo) + poly(bar(th), col, lo)                                         # the handle: its edge, then its face
    c = pt(e - hw - 0.3, 0, th)
    svg += f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{1.9 * s:.1f}" ry="{1.15 * s:.1f}" fill="{OUT}"/>'
    svg += poly([M1, M2, B2, T2, T1], dark, lo)                                                    # the whole tray, in its floor's colour
    svg += poly([M1, B1, T1], col, li) + poly([B1, B2, T2, T1], col, li)                           # the far side wall and the back wall
    svg += poly([M2, B2, T2], col, lo)                                                             # the near side wall
    pts = [M1, M2, B1, B2, T1, T2] + bar(0) + bar(th) + under
    return svg, (min(p[0] for p in pts) - 2, min(p[1] for p in pts) - 2, max(p[0] for p in pts) + 2, max(p[1] for p in pts) + 2), pt(e, 0)


def hose_tail(pts, start, s=1.0, col=None):
    """v0.30: the last of a hose_through from point `start` on, to draw over a figure: the same curve, its fill starting a point further back than its edge, so no seam crosses the hose."""
    col = col or C["hose"]

    def d_from(k):
        d = "M " + P(*pts[k])
        for i in range(k, len(pts) - 1):
            p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            d += f" C {P(*c1)} {P(*c2)} {P(*p2)}"
        return d
    w, ow = 9 * s, OW * 0.8
    return (f'<path d="{d_from(start)}" fill="none" stroke="{OUT}" stroke-width="{w + 2 * ow:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d_from(start - 1)}" fill="none" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def hose_through(pts, s=1.0, col=None):
    """v0.29: a hose as a smooth curve through the points (each piece of hose_path bends to a point of its own, so a slack run came out as one tight arc)."""
    col = col or C["hose"]
    d = "M " + P(*pts[0])
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C {P(*c1)} {P(*c2)} {P(*p2)}"
    return stroke(d, col, 9 * s, OW * 0.8)


def hose_path(pts, s=1.0, col=None):
    col = col or C["hose"]
    d = "M " + P(*pts[0])
    for i in range(1, len(pts) - 1, 2):
        d += f" Q {P(*pts[i])} {P(*pts[i + 1])}"
    return stroke(d, col, 9 * s, OW * 0.8)


def facade(x0, x1, top, base, wall, trim, awning=None, door_at=0.5, windows=2, roof=None, glass=None):
    """Front of a small two-storey building; no text anywhere. glass (v0.61, the scene's switch GLASS): the colour of the panes."""
    w = x1 - x0
    pane = glass or C["glass"]
    svg = rect(x0, top, w, base - top, wall, 0)
    svg += rect(x0 - 6, top - 14, w + 12, 18, roof or trim, 2)
    h = base - top
    # upper windows: plain panes (v0.5 simplified the facades so the street is no busier than the park)
    for i in range(windows):
        wx = x0 + w * (i + 0.5) / windows - 34
        wy = top + h * 0.12
        svg += rect(wx, wy, 68, 76, pane, 3)
    # shop window + door
    dx = x0 + w * door_at
    svg += rect(dx - 30, base - 128, 60, 128, trim, 3)
    svg += circ(dx + 18, base - 62, 4.5, C["yellow"], OW * 0.6)
    sw0 = x0 + 18 if door_at > 0.5 else dx + 46
    sw1 = dx - 46 if door_at > 0.5 else x1 - 18
    if sw1 - sw0 > 60:
        svg += rect(sw0, base - 118, sw1 - sw0, 88, pane, 3) + rect(sw0 - 4, base - 30, sw1 - sw0 + 8, 10, trim, 2, OW * 0.8)
    if awning:
        ay = base - 150
        n = max(3, int(w / 84))
        aw = (w + 16) / n
        for i in range(n):
            col = awning if i % 2 == 0 else C["white"]
            svg += poly([(x0 - 8 + i * aw, ay), (x0 - 8 + (i + 1) * aw, ay), (x0 - 8 + (i + 1) * aw + 6, ay + 34), (x0 - 8 + i * aw + 6, ay + 34)], col, OW * 0.8)
    return svg


def fruit_stall(x, base_y, s=1.0):
    w = 260 * s
    top = base_y - 96 * s
    svg = rect(x - w / 2 + 10 * s, base_y - 70 * s, 12 * s, 70 * s, C["wood"], 2 * s) + rect(x + w / 2 - 22 * s, base_y - 70 * s, 12 * s, 70 * s, C["wood"], 2 * s)
    svg += rect(x - w / 2, top, w, 30 * s, C["wood_light"], 3 * s)
    cols = [C["red"], C["orange"], C["yellow"], C["green"]]
    for i in range(4):
        cx = x - w / 2 + (i + 0.5) * w / 4
        svg += rect(cx - 28 * s, top - 22 * s, 56 * s, 24 * s, C["tan"], 2 * s, OW * 0.8)
        for j in range(5):
            svg += circ(cx - 20 * s + j * 10 * s, top - 24 * s - (j % 2) * 7 * s, 8 * s, cols[i], OW * 0.6)
    # awning poles + canopy
    svg += rect(x - w / 2 - 4 * s, top - 140 * s, 8 * s, 140 * s, C["charcoal"], 2 * s) + rect(x + w / 2 - 4 * s, top - 140 * s, 8 * s, 140 * s, C["charcoal"], 2 * s)
    n = 6
    for i in range(n):
        col = C["teal"] if i % 2 == 0 else C["white"]
        svg += poly([(x - w / 2 - 14 * s + i * (w + 28 * s) / n, top - 150 * s), (x - w / 2 - 14 * s + (i + 1) * (w + 28 * s) / n, top - 150 * s),
                     (x - w / 2 - 14 * s + (i + 1) * (w + 28 * s) / n, top - 118 * s), (x - w / 2 - 14 * s + i * (w + 28 * s) / n, top - 118 * s)], col, OW * 0.8)
    return svg, {"counter_y": top - 24 * s, "bbox": (x - w / 2 - 16 * s, top - 152 * s, x + w / 2 + 16 * s, base_y)}


def cafe_chair(x, y, s=1.0, f=1):
    """Bistro chair seen from the side; f = +1 back on the right."""
    svg = stroke(poly_d([(x - f * 18 * s, y), (x - f * 16 * s, y - 44 * s)]), C["charcoal"], 4 * s, OW * 0.7)
    svg += stroke(poly_d([(x + f * 16 * s, y), (x + f * 16 * s, y - 92 * s)]), C["charcoal"], 4 * s, OW * 0.7)
    svg += rect(x - 22 * s, y - 50 * s, 44 * s, 8 * s, C["charcoal"], 2 * s, OW * 0.7)
    svg += rect(x + f * 10 * s - 5 * s, y - 92 * s, 10 * s, 42 * s, C["charcoal"], 2 * s, OW * 0.7)
    return svg


def cafe_table(x, y, s=1.0):
    svg = cafe_chair(x - 62 * s, y + 4 * s, s, -1) + cafe_chair(x + 62 * s, y + 4 * s, s, 1)
    svg += rect(x - 4 * s, y - 70 * s, 8 * s, 70 * s, C["charcoal"], 2 * s) + ell(x, y - 2 * s, 22 * s, 6 * s, C["charcoal"], OW * 0.7)
    svg += ell(x, y - 72 * s, 46 * s, 10 * s, C["white"])
    # v0.7: no cup on the empty table (a cup with nobody there read as someone gone missing)
    return svg, (x - 86 * s, y - 84 * s, x + 86 * s, y + 4 * s)


def tree_planter(x, y, s=1.0):
    """Raised round planter the street tree grows from (not a dark hole in the paving)."""
    svg = rect(x - 64 * s, y - 26 * s, 128 * s, 26 * s, C["slate"], 4 * s)
    svg += ell(x, y - 26 * s, 64 * s, 15 * s, C["soil"])
    return svg


def rock(x, y, s=1.0):
    d = f"M {P(x - 46 * s, y)} Q {P(x - 50 * s, y - 26 * s)} {P(x - 18 * s, y - 40 * s)} Q {P(x + 14 * s, y - 50 * s)} {P(x + 38 * s, y - 28 * s)} Q {P(x + 52 * s, y - 8 * s)} {P(x + 40 * s, y)} Z"
    svg = shape(d, C["rock"])
    svg += f'<path d="M {P(x - 26 * s, y - 28 * s)} Q {P(x - 8 * s, y - 38 * s)} {P(x + 12 * s, y - 34 * s)}" fill="none" stroke="{C["white"]}" stroke-width="{4 * s:.1f}" stroke-linecap="round" stroke-opacity="0.8"/>'
    svg += f'<path d="M {P(x + 6 * s, y)} Q {P(x + 18 * s, y - 14 * s)} {P(x + 36 * s, y - 16 * s)}" fill="none" stroke="{C["rock_dark"]}" stroke-width="{3 * s:.1f}"/>'
    return svg, (x - 52 * s, y - 50 * s, x + 52 * s, y + 2)


def laundry_basket(x, y, s=1.0, cloth=False):
    """Wicker basket with folded clothes heaped in it. cloth (v0.38, the hanger's basket only): a fold drawn in each bundle and a sleeve hanging
    over the front rim (the smooth bundles were "balls or cushions" to three bench readers of six)."""
    svg = ""
    for dx, col in ((-24, C["blue"]), (4, C["white"]), (28, C["pink"])):
        svg += ell(x + dx * s, y - 50 * s, 24 * s, 14 * s, col, OW * 0.8)
        if cloth:
            svg += f'<path d="M {P(x + (dx - 14) * s, y - 52 * s)} Q {P(x + dx * s, y - 58 * s)} {P(x + (dx + 13) * s, y - 50 * s)}" fill="none" stroke="{OUT}" stroke-width="{1.6 * s:.1f}" stroke-linecap="round"/>'
    # v0.56 (the scene's switch BASKET; vision/flaws_v055.md G8): the wicker a darker brown, grey 131 for 159 on grass at 168
    wick_, weave_ = ("#b07d42", "#85592a") if _sw56("BASKET") != "O" else ("#c99a5a", "#a87a3c")
    svg += shape(f"M {P(x - 50 * s, y - 46 * s)} L {P(x + 50 * s, y - 46 * s)} L {P(x + 40 * s, y)} L {P(x - 40 * s, y)} Z", wick_)
    for k in (1, 2):
        svg += line(x - 48 * s + k * 2, y - 46 * s + k * 15 * s, x + 48 * s - k * 2, y - 46 * s + k * 15 * s, weave_, 3 * s)
    if cloth:
        # a sleeve of the blue bundle over the rim, its cuff down the basket's front
        svg += shape(f"M {P(x - 30 * s, y - 49 * s)} Q {P(x - 22 * s, y - 40 * s)} {P(x - 25 * s, y - 24 * s)} L {P(x - 13 * s, y - 23 * s)} "
                     f"Q {P(x - 10 * s, y - 40 * s)} {P(x - 16 * s, y - 50 * s)} Z", C["blue"], OW * 0.8)
        svg += line(x - 25.5 * s, y - 28 * s, x - 12.5 * s, y - 27 * s, OUT, 1.4 * s)
        # and a drop forming at its cuff: the washing in the basket is wet too (under the dripping shirt, dry-looking clothes read as "about to get wet")
        svg += drop(x - 19 * s, y - 23.5 * s, s, forming=True)
    return svg, (x - 54 * s, y - 66 * s, x + 54 * s, y)


def drop(x, y, s=1.0, forming=False):
    """v0.38: a water drop under wet washing; forming hangs from the hem or cuff at (x, y), otherwise it falls, centred at (x, y)."""
    if forming:
        return shape(f"M {P(x - 3 * s, y - 1 * s)} Q {P(x - 1.5 * s, y + 5 * s)} {P(x - 4.2 * s, y + 8 * s)} "
                     f"Q {P(x, y + 13 * s)} {P(x + 4.2 * s, y + 8 * s)} Q {P(x + 1.5 * s, y + 5 * s)} {P(x + 3 * s, y - 1 * s)} Z", C["water_light"], OW * 0.5)
    return shape(f"M {P(x, y - 6 * s)} Q {P(x + 4.5 * s, y + 1 * s)} {P(x, y + 4 * s)} Q {P(x - 4.5 * s, y + 1 * s)} {P(x, y - 6 * s)} Z", C["water_light"], OW * 0.5)


def blowing_leaves(x0, y0, x1, y1, s=1.0, n=4):
    """A few leaves tumbling along with the wind lines."""
    svg = ""
    for i in range(n):
        t = (i + 0.5) / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t + (12 if i % 2 else -12) * s
        svg += ell(x, y, 9 * s, 4.5 * s, [C["leaf_green"], C["grass_dark"], C["leaf_brown"]][i % 3], OW * 0.5, rot=30 + 50 * i)
    return svg


POND50 = {"bank": "#e2cf9b", "water": "#4a9bd4", "light": "#7cc0ea"}


def pond(cx, cy, rx, ry, bank=False):
    if bank:
        # revision 50 (settings BANK): the near bank drawn. The water lies inside a sandy shore that is widest at the near side, so that
        # a figure in front of the pond stands plainly on this side of the shore (v0.55: a figure whose body overlapped the flat oval
        # was doubted in 23 readings of 13 pictures, "at a glance she could look as if she is standing in the water"). And the water
        # darker: in grey it was 155 on grass at 168; now the shore is 207 and the water 142
        d, m = 0.115 * ry, 0.03 * rx
        wy, wrx, wry = cy - d, rx - m, ry - d
        svg = ell(cx, cy, rx, ry, POND50["bank"])
        svg += ell(cx, wy, wrx, wry, POND50["water"], OW * 0.7)
        svg += f'<ellipse cx="{cx - wrx * 0.25:.1f}" cy="{wy - wry * 0.25:.1f}" rx="{wrx * 0.35:.1f}" ry="{wry * 0.18:.1f}" fill="{POND50["light"]}"/>'
        svg += f'<ellipse cx="{cx + wrx * 0.35:.1f}" cy="{wy + wry * 0.25:.1f}" rx="{wrx * 0.22:.1f}" ry="{wry * 0.12:.1f}" fill="{POND50["light"]}"/>'
        for i, (dx, h) in enumerate([(-0.92, 50), (-0.86, 38), (0.88, 46), (0.93, 34)]):
            x = cx + dx * rx
            y = cy + ry * 0.25
            svg += stroke(poly_d([(x, y), (x + (i - 1.5) * 3, y - h)]), C["grass_dark"], 5, OW * 0.6)
            svg += ell(x + (i - 1.5) * 3, y - h, 4, 10, C["brown"], OW * 0.6)
        return svg
    svg = ell(cx, cy, rx, ry, C["pond"])
    svg += f'<ellipse cx="{cx - rx * 0.25:.1f}" cy="{cy - ry * 0.25:.1f}" rx="{rx * 0.35:.1f}" ry="{ry * 0.18:.1f}" fill="{C["water_light"]}"/>'
    svg += f'<ellipse cx="{cx + rx * 0.35:.1f}" cy="{cy + ry * 0.25:.1f}" rx="{rx * 0.22:.1f}" ry="{ry * 0.12:.1f}" fill="{C["water_light"]}"/>'
    for i, (dx, h) in enumerate([(-0.92, 50), (-0.86, 38), (0.88, 46), (0.93, 34)]):
        x = cx + dx * rx
        y = cy + ry * 0.25
        svg += stroke(poly_d([(x, y), (x + (i - 1.5) * 3, y - h)]), C["grass_dark"], 5, OW * 0.6)
        svg += ell(x + (i - 1.5) * 3, y - h, 4, 10, C["brown"], OW * 0.6)
    return svg


def hills(y, col=None):
    col = col or C["hill"]
    d = f"M -10 {y + 40} Q 200 {y - 70} 420 {y + 10} Q 640 {y - 60} 900 {y + 15} Q 1150 {y - 80} 1350 {y} Q 1480 {y - 40} 1610 {y + 10} L 1610 {y + 80} L -10 {y + 80} Z"
    return shape(d, col, OW * 0.8)


def tree_line(y, x0=-20, x1=1620, step=70):
    parts = []
    x = x0
    i = 0
    while x < x1:
        r = 46 + (i * 17) % 22
        parts.append((x, y - r * 0.6, r))
        x += step
        i += 1
    return blob(parts, "#5aa35a", OW * 0.8)


# ----------------------------------------------------------------- playground
def railing(y_top, y_base, x0=-10, x1=1610, step=58, col=None, mids=None):
    """Metal railing along the back of the playground (v0.16: `mids` gives the heights of the lower rails as fractions
    of the railing, for the taller railing)."""
    col = col or C["slate"]
    svg = ""
    x = x0 + 20
    while x < x1:
        svg += rect(x - 4, y_top, 8, y_base - y_top, col, 2, OW * 0.7)
        x += step
    svg += rect(x0, y_top - 6, x1 - x0, 11, col, 3, OW * 0.8)
    for f in (mids or (0.55,)):
        svg += rect(x0, y_top + (y_base - y_top) * f, x1 - x0, 8, col, 2, OW * 0.7)
    return svg


# v0.61 (SLIDEFOOT "C"): how far the far side's rail lies above the near side's rim, in units (12 in "B", as before)
SLIDE61_FLOOR = 19.0


def slide(x, base_y, s=1.0, f=1, ladder2=False, ladder3=False):
    """Playground slide seen from the side: ladder at x, platform, chute running down toward +f.
    ladder3 (revision 43, settings.SLIDE45): the ladder is the frame's own end, in the frame's red: two rails to the ground with slate rungs between,
    the near rail running on up into the hand rail over the deck, and no upright behind it (the slate ladder leaning across the red upright was
    "drawn in front of/beside the red frame", "slightly separate from/behind the red frame")."""
    ladder2 = ladder2 and not ladder3
    h = 230 * s              # platform height
    pw = 70 * s              # platform width
    lx0, lx1 = x - f * 46 * s, x
    top = base_y - h
    svg = ""
    # chute (behind the near rail)
    cx0, cx1 = x + f * pw, x + f * (pw + 260 * s)
    chute = [(cx0, top - 4 * s), (cx1, base_y - 26 * s), (cx1 + f * 34 * s, base_y - 22 * s), (cx1 + f * 34 * s, base_y - 10 * s),
             (cx1, base_y - 12 * s), (cx0, top + 14 * s)]
    # v0.61 (SLIDEFOOT; vision/flaws_v060.md O10): "B" the chute runs on down until its flat end lies on the grass, where it stopped 10 units above
    # it with nothing under it ("The bottom end of the slide stops above the grass with nothing holding it up", v060 pic_34). "C" that, and the
    # chute's floor shows between its two sides, on which the slider sits (templates.SlidePlay). "O": v0.60's
    foot61 = _sw61("SLIDEFOOT")
    if foot61 != "O":
        chute = [(cx0, top - 4 * s), (cx1, base_y - 18 * s), (cx1 + f * 34 * s, base_y - 13 * s), (cx1 + f * 34 * s, base_y),
                 (cx1 - f * 4 * s, base_y), (cx0, top + 14 * s)]
        up61 = 12 * s if foot61 != "C" else SLIDE61_FLOOR * s
        rail61 = [(cx0, top - 4 * s - up61), (cx1, base_y - 18 * s - up61), (cx1 + f * 30 * s, base_y - 13 * s - up61)]
        if foot61 == "C":
            svg += poly([chute[0], chute[1], chute[2], (cx1 + f * 34 * s, base_y - 13 * s - up61), rail61[1], rail61[0]], C["khaki"], OW * 0.6)
        svg += poly(chute, C["yellow"])
        svg += stroke(poly_d(rail61), C["orange"], 7 * s, OW * 0.7)
    else:
        svg += poly(chute, C["yellow"])
        svg += stroke(poly_d([(cx0, top - 16 * s), (cx1, base_y - 38 * s), (cx1 + f * 30 * s, base_y - 34 * s)]), C["orange"], 7 * s, OW * 0.7)
    # platform posts and deck
    for px in ((x + f * pw,) if ladder3 else (x, x + f * pw)):
        svg += rect(px - 6 * s, top, 12 * s, h, C["red"], 2 * s, OW * 0.8)
    if ladder3:
        ty3 = top + 2 * s
        nb, nt = x - f * 80 * s, x - f * 30 * s         # the near rail's foot and top
        fb, ft = x - f * 52 * s, x - f * 2 * s          # the far rail's, its top under the deck's end
        for k in range(1, 7):
            t = k / 7
            ay = base_y + (ty3 - base_y) * t
            svg += stroke(poly_d([(nb + (nt - nb) * t, ay), (fb + (ft - fb) * t, ay)]), C["slate"], 5 * s, OW * 0.6)
        svg += stroke(poly_d([(fb, base_y), (ft, ty3)]), C["red"], 7 * s, OW * 0.7)
    if ladder2:
        # v0.12: one ladder leaning on the platform end, both rails parallel and tucked under the deck,
        # hand-hooks curling over it (the rails crossing the post read as "doubled ... detached")
        b0, b1 = x - f * 64 * s, x - f * 44 * s
        t0, t1 = x - f * 14 * s, x + f * 6 * s
        for (bx, tx) in ((b0, t0), (b1, t1)):
            svg += stroke(poly_d([(bx, base_y), (tx, top + 2 * s)]), C["slate"], 7 * s, OW * 0.7)
        for k in range(1, 6):
            t = k / 6
            ax, ay = b0 + (t0 - b0) * t, base_y + (top + 2 * s - base_y) * t
            svg += line(ax, ay, ax + (b1 - b0), ay, OUT, 4 * s)
        for tx in (t0, t1):
            svg += stroke(f"M {P(tx, top + 2 * s)} Q {P(tx - f * 4 * s, top - 34 * s)} {P(tx + f * 12 * s, top - 30 * s)}", C["slate"], 6 * s, OW * 0.7)
    svg += rect(min(x, x + f * pw) - 8 * s, top - 10 * s, pw + 16 * s, 14 * s, C["blue"], 3 * s)
    # safety rail
    svg += stroke(poly_d([(x, top - 10 * s), (x, top - 58 * s), (x + f * pw, top - 58 * s), (x + f * pw, top - 10 * s)]), C["red"], 7 * s, OW * 0.7)
    if ladder3:
        # the near rail, on up along its own line and over into the hand rail's corner
        svg += stroke(poly_d([(nb, base_y), (nt, ty3), (nt + f * 8.5 * s, top - 38 * s)])
                      + f" Q {P(nt + f * 13 * s, top - 58 * s)} {P(x - f * 2 * s, top - 58 * s)}", C["red"], 7 * s, OW * 0.7)
    # ladder
    if not ladder2 and not ladder3:
        svg += stroke(poly_d([(lx0, base_y), (lx1 - f * 4 * s, top)]), C["slate"], 7 * s, OW * 0.7)
        svg += stroke(poly_d([(lx0 + f * 16 * s, base_y), (lx1 + f * 12 * s, top)]), C["slate"], 7 * s, OW * 0.7)
        for k in range(1, 6):
            t = k / 6
            ax, ay = lx0 + (lx1 - f * 4 * s - lx0) * t, base_y - h * t
            svg += line(ax, ay, ax + f * 16 * s, ay, OUT, 4 * s)
    xs = [lx0 - 10 * s, cx1 + f * 40 * s] if not ladder2 else [x - f * 74 * s, cx1 + f * 40 * s]
    if ladder3:
        xs = [x - f * 90 * s, cx1 + f * 40 * s]
    info = {"platform": (x + f * pw / 2, top - 10 * s), "bottom": (cx1 + f * 50 * s, base_y), "depth": base_y,
            "chute": ((cx0, top - 4 * s), (cx1, base_y - (26 if foot61 == "O" else 18) * s)), "chute_poly": chute,
            "bbox": (min(xs), top - 62 * s, max(xs), base_y)}
    return svg, info


# v0.28 bench (isolation_v028.md): riders this far in from the plank's end ("sitting very near the end of the plank, almost past it"), 0 before
SEESAW_IN28 = 22


# v0.56 (templates LOWEND; vision/flaws_v055.md R2): a rubber stop on the ground under each end of the seesaw, on which the low end rests
SEESAW_STOP56 = dict(inn=16.0, w=24.0, half=10.6)   # how far in from the plank's end it stands, its width, and half the plank's drawn thickness, in units


# v0.61 (HANDLE2): how far on from the end of a low rider's pad, toward the pivot, his handle's post stands, in units
HANDLE61_AHEAD = 25.0


def seesaw_rest(bumper, L=212):
    """v0.56: the tilt, in degrees, at which the plank's underside lies on a stop `bumper` units tall (0: the plank's end on the ground, as
    before: asin(82 / L))."""
    if not bumper:
        return math.degrees(math.asin(82 / L))
    lo, hi = 0.0, math.asin(82 / L)
    for _ in range(40):
        r = (lo + hi) / 2
        under = 82 - (L - SEESAW_STOP56["inn"]) * math.sin(r) - SEESAW_STOP56["half"] / math.cos(r)
        lo, hi = (r, hi) if under > bumper else (lo, r)
    return math.degrees((lo + hi) / 2)


# v0.57 (templates SEAT; vision/flaws_v056.md R3 and O4): the seat drawn on each end of the plank and the buffer fixed under it, in units.
#   seat: the pad lies on the plank from u0 to u1 units in from the end, its middle line h units above the plank's axis, w thick, and turns up
#   at the end into a back that reaches back_h above the axis and back_u past the end. buffer: `inn` in from the end (SEESAW_STOP56's), w wide,
#   hanging `deep` under the plank's underside when nothing presses on it; on the ground it is `wide` wide and as tall as the gap
SEESAW_SEAT57 = dict(u0=10.0, u1=60.0, h=10.5, w=7.0, back_h=42.0, back_u=5.0, col="yellow", deep=21.0, bw=24.0, wide=31.0,
                     back_d=38.0)      # (back_d: how far above the axis the back of a seat drawn where its rider sits reaches, SEAT "D")


def seesaw(cx, base_y, s=1.0, tilt=0.0, L=212, inset=0, ground=False, pad=False, up=(0, 0), arch=(False, False), bumper=0.0, backs=False, seat57=False, hide57=(), grip62=None,
           bare63=()):
    """Seesaw on a pivot; tilt > 0 lifts the right end. Returns svg and the two seat points.
    inset (v0.28) moves the seats and handles in from the plank's ends; ground (v0.28) casts one shadow under the whole plank, for the riders too.
    up (v0.32): how much taller each end's handle stands, in units (left, right), for a rider raised onto the plank who grips it.
    bumper (v0.56): the height, in units, of a rubber stop drawn on the ground under each end (the plank rests on one at the tilt `seesaw_rest`
    gives). backs (v0.56): a low seat back standing on the plank at each end, behind the rider.
    seat57 (v0.57, with bumper): a seat with a back on each end of the plank (SEESAW_SEAT57), and the stops no longer blocks on the ground: a
    rubber buffer hangs under each end and goes up with it, and the one that the low end rests on is pressed flat and wide.
    hide57 (v0.57): the ends ("left", "right") whose handle is not drawn: it stands between the thighs of a grown rider who sits on the low
    end and is hidden by him but for its foot, which showed as two dark pegs under his thigh.
    bare63 (v0.63): the ends of hide57 that have no handle at all (v0.61's HANDLE2 drew one ahead of the rider's knees)."""
    ph = 82 * s
    a = math.radians(tilt)
    dx, dy = math.cos(a) * L * s, -math.sin(a) * L * s
    pv = (cx, base_y - ph)
    left, right = (pv[0] - dx, pv[1] - dy), (pv[0] + dx, pv[1] + dy)
    svg = f'<ellipse cx="{cx:.1f}" cy="{base_y + 2:.1f}" rx="{abs(dx) * 1.04:.1f}" ry="{13 * s:.1f}" fill="{OUT}" fill-opacity="0.16"/>' if ground else ""
    if bumper and seat57:
        q57 = SEESAW_SEAT57
        for (ex_, ey_), sg_ in ((left, 1), (right, -1)):
            ux_, uy_ = sg_ * math.cos(a), -sg_ * math.sin(a)        # along the plank, in from this end
            nx_, ny_ = -math.sin(a), -math.cos(a)                    # square to it, upward
            mx_, my_ = ex_ + ux_ * SEESAW_STOP56["inn"] * s, ey_ + uy_ * SEESAW_STOP56["inn"] * s

            def at_(du, dh, mx_=mx_, my_=my_, ux_=ux_, uy_=uy_, nx_=nx_, ny_=ny_):
                return (mx_ + (ux_ * du + nx_ * dh) * s, my_ + (uy_ * du + ny_ * dh) * s)
            hw_ = q57["bw"] / 2
            low_ = max(at_(-hw_, -7 - q57["deep"])[1], at_(hw_, -7 - q57["deep"])[1])
            if low_ >= base_y - 1.0 * s:
                # this end is down: the buffer pressed between the plank and the ground, flat underneath and bulging at its sides
                t0_, t1_ = at_(-q57["wide"] / 2, -5), at_(q57["wide"] / 2, -5)
                b0_, b1_ = (t0_[0], base_y), (t1_[0], base_y)
                g0_, g1_ = (t0_[1] + base_y) / 2, (t1_[1] + base_y) / 2
                o_ = 5 * s * (1 if t1_[0] > t0_[0] else -1)
                svg += shape(f"M {P(*t0_)} Q {P(t0_[0] - o_, g0_)} {P(*b0_)} L {P(*b1_)} Q {P(t1_[0] + o_, g1_)} {P(*t1_)} Z", C["charcoal"], OW * 0.7)
            else:
                c0_, c1_, c2_, c3_ = at_(-hw_, -5), at_(hw_, -5), at_(hw_, -7 - q57["deep"]), at_(-hw_, -7 - q57["deep"])
                k0_, k1_ = at_(hw_ * 0.45, -7 - q57["deep"]), at_(-hw_ * 0.45, -7 - q57["deep"])
                m0_, m1_ = at_(hw_, -7 - q57["deep"] * 0.55), at_(-hw_, -7 - q57["deep"] * 0.55)
                svg += shape(f"M {P(*c0_)} L {P(*c1_)} L {P(*m0_)} Q {P(*c2_)} {P(*k0_)} L {P(*k1_)} Q {P(*c3_)} {P(*m1_)} Z", C["charcoal"], OW * 0.7)
    elif bumper:
        rr_ = math.radians(seesaw_rest(bumper, L))
        for sg_ in (-1, 1):
            bx_ = cx + sg_ * (L - SEESAW_STOP56["inn"]) * math.cos(rr_) * s
            svg += rect(bx_ - SEESAW_STOP56["w"] / 2 * s, base_y - bumper * s, SEESAW_STOP56["w"] * s, bumper * s, C["charcoal"], rx=5 * s, ow=OW * 0.7)
    svg += poly([(cx - 34 * s, base_y), (cx + 34 * s, base_y), (cx + 8 * s, base_y - ph), (cx - 8 * s, base_y - ph)], C["slate"])
    svg += stroke(poly_d([left, right]), C["red"], 14 * s, OW * 0.8)
    seats = {}
    for name, (x, y), sg in (("left", left, 1), ("right", right, -1)):
        x, y = x + sg * inset * s * math.cos(a), y - sg * inset * s * math.sin(a)
        hx, hy = x + sg * 34 * s * math.cos(a), y - sg * 34 * s * math.sin(a)
        ht = 42 + (up[0] if name == "left" else up[1])
        if seat57:
            # (v0.57) the seat: a pad on the plank that turns up into a back at the plank's end, behind the rider's hips
            q57 = SEESAW_SEAT57
            e0_ = (x - sg * inset * s * math.cos(a), y + sg * inset * s * math.sin(a))          # the plank's end

            def st_(du, dh, e0_=e0_, sg=sg):
                return (e0_[0] + (sg * math.cos(a) * du - math.sin(a) * dh) * s, e0_[1] + (-sg * math.sin(a) * du - math.cos(a) * dh) * s)
            d57 = (f"M {P(*st_(q57['u1'], q57['h']))} L {P(*st_(q57['u0'], q57['h']))} Q {P(*st_(0.5, q57['h']))} {P(*st_(-1.0, q57['h'] + 11))} "
                   f"L {P(*st_(-q57['back_u'], q57['back_h']))}")
            g57 = seat57.get(name) if isinstance(seat57, dict) else None
            if g57:
                # (templates SEAT "D") the seat where its rider sits: the back at g57["ub"] units in from the end, the pad on to g57["u1"].
                # The back stands upright in the picture whatever the tilt: square to the plank it leaned away from a rider on the low
                # end, who sits upright, and a wedge of air and pad showed between them
                b57 = st_(g57["ub"], q57["h"])
                d57 = (f"M {P(*st_(g57['u1'], q57['h']))} L {P(*st_(g57['ub'] + 15, q57['h']))} Q {P(*b57)} "
                       f"{P(b57[0], b57[1] - 15 * s)} L {P(b57[0], b57[1] - (q57['back_d'] - q57['h']) * s)}")
            svg += stroke(d57, C[q57["col"]], q57["w"] * s, OW * 0.7)
        # v0.61 (HANDLE2; vision/flaws_v060.md O4 and O20): "B" the end whose handle is not drawn (hide57) has the same handle ahead of its
        # rider's knees, HANDLE61_AHEAD units on from the end of his pad, where he does not hide it ("black handle at the girl's end", v060
        # pic_34). "C" that, and the handles of both ends in grey metal, against which a dark hand shows. "O": v0.60's
        h61 = _sw61("HANDLE2")
        col61 = C["gray"] if h61 == "C" else C["charcoal"]
        # v0.62 (the scene's switch HANDLE, templates.SeesawPlay.ride; vision/flaws_v061.md R3): grip62 gives, for an end whose rider's fists close on his handle
        # (the cast's GRIP62), the fists' middle: the handle's bar stands there, its post straight under it on the plank
        fist62 = (grip62 or {}).get(name)
        if name in bare63 and name in hide57:
            pass       # (v0.63, the scene's switch HANDLE "C", templates.SeesawPlay.ride) no handle at all at this end: its rider's hands stay on his knees
        elif fist62 and name in hide57 and h61 != "O":
            e62 = left if name == "left" else right
            px62, py62 = fist62[0], e62[1] - (fist62[0] - e62[0]) * math.tan(a)
            qx62 = px62 + sg * 22 * s * math.cos(a)
            qy62 = e62[1] - (qx62 - e62[0]) * math.tan(a) - 6 * s
            svg += stroke(poly_d([(px62, py62 - 6 * s), (px62, fist62[1])]), col61, 6 * s, OW * 0.7)
            svg += stroke(f"M {P(px62 - sg * 9 * s, fist62[1])} L {P(px62 + sg * 7 * s, fist62[1])} Q {P(qx62, fist62[1])} {P(qx62, qy62)}", col61, 6 * s, OW * 0.7)
        elif name in hide57 and h61 != "O":
            g61 = seat57.get(name) if isinstance(seat57, dict) else None
            e61 = left if name == "left" else right
            u61 = (g61["u1"] if g61 else 92.0) + HANDLE61_AHEAD
            px61, py61 = e61[0] + sg * u61 * s * math.cos(a), e61[1] - sg * u61 * s * math.sin(a)
            qx61, qy61 = px61 + sg * 22 * s * math.cos(a), py61 - sg * 22 * s * math.sin(a) - 6 * s
            svg += stroke(poly_d([(px61, py61 - 6 * s), (px61, py61 - 42 * s)]), col61, 6 * s, OW * 0.7)
            svg += stroke(f"M {P(px61 - sg * 9 * s, py61 - 42 * s)} L {P(px61 + sg * 7 * s, py61 - 42 * s)} Q {P(qx61, py61 - 42 * s)} {P(qx61, qy61)}", col61, 6 * s, OW * 0.7)
        if name not in hide57:
            svg += stroke(poly_d([(hx, hy - 6 * s), (hx, hy - ht * s)]), col61, 6 * s, OW * 0.7)
            svg += stroke(poly_d([(hx - 9 * s, hy - ht * s), (hx + 9 * s, hy - ht * s)]), col61, 6 * s, OW * 0.7)
        if arch[0 if name == "left" else 1] and name not in hide57:
            # (v0.50, templates.SEAT50) the handle is a grab bar: from its top it comes down to the plank ahead of the rider's knees, where it
            # shows (a rider who sits on the plank hides the post in the lap: "Neither child seems to have handles to hold", bench round 1)
            fx, fy = hx + sg * 22 * s * math.cos(a), hy - sg * 22 * s * math.sin(a) - 6 * s
            svg += stroke(f"M {P(hx + sg * 7 * s, hy - ht * s)} Q {P(fx, hy - ht * s)} {P(fx, fy)}", col61, 6 * s, OW * 0.7)
        if pad:
            # (v0.31 bench) a seat on the plank, under the rider
            nx_, ny_ = -math.sin(a) * 9 * s, -math.cos(a) * 9 * s
            p0_ = (x - sg * 6 * s * math.cos(a) + nx_, y + sg * 6 * s * math.sin(a) + ny_)
            p1_ = (x + sg * 28 * s * math.cos(a) + nx_, y - sg * 28 * s * math.sin(a) + ny_)
            svg += stroke(poly_d([p0_, p1_]), C["wood"], 9 * s, OW * 0.7)
        if backs:
            # (v0.56) a low seat back on the plank, 5 units in from its end: it stands behind the rider and shows that the end is a seat
            ex_, ey_ = x - sg * (inset - 5) * s * math.cos(a), y + sg * (inset - 5) * s * math.sin(a)
            nx_, ny_ = -math.sin(a), -math.cos(a)
            svg += stroke(poly_d([(ex_ + nx_ * 4 * s, ey_ + ny_ * 4 * s), (ex_ + nx_ * 30 * s, ey_ + ny_ * 30 * s)]), C["red"], 9 * s, OW * 0.7)
        seats[name] = (x + sg * 8 * s, y - 6 * s)
        seats[name + "_handle"] = (hx, hy - ht * s)
    svg += circ(pv[0], pv[1], 8 * s, C["gray"], OW * 0.7)
    ys = [left[1], right[1], base_y]
    return svg, {"seats": seats, "bbox": (cx - dx - 20 * s, min(ys) - (50 + max(up)) * s, cx + dx + 20 * s, base_y), "pivot": pv}


def sandbox(cx, cy, s=1.0, w=330, d=88):
    """Wooden sandbox in perspective."""
    w, d = w * s, d * s
    top = [(cx - w / 2 + 40 * s, cy - d), (cx + w / 2 - 40 * s, cy - d), (cx + w / 2, cy), (cx - w / 2, cy)]
    svg = poly(top, C["wood"])
    inner = [(cx - w / 2 + 52 * s, cy - d + 10 * s), (cx + w / 2 - 52 * s, cy - d + 10 * s), (cx + w / 2 - 16 * s, cy - 10 * s), (cx - w / 2 + 16 * s, cy - 10 * s)]
    svg += poly(inner, C["sand"], OW * 0.7)
    svg += rect(cx - w / 2, cy, w, 18 * s, C["wood_light"], 2 * s)
    return svg, {"center": (cx, cy - d / 2), "inner": inner, "bbox": (cx - w / 2, cy - d, cx + w / 2, cy + 18 * s)}


# v0.26 bench: what the sweeper has swept (all four v0.25 pictures of `sweep` had "no visible rubbish or leaf pile for the old man
# to sweep"): "A" a heap of leaves at the broom's head, "B" a heap of dust and grit, "O" nothing. v0.26: A, on the bench
# (isolation_v026.md: "sweeping up leaves"; B was "a dustpan-like shape", "a small rock or mound")
SWEEP26 = "A"
# v0.35 bench: the swing swung out ("O" hanging straight, as v0.34; "S" 8 and "T" 12 degrees, in a wider frame)
SWING35 = "T"           # chosen on the v0.35 bench (vision/isolation_v035.md)


# v0.39 (revision 37, vision/flaws_v038.md O1): the broom's heap for summer. "A" autumn leaves as v0.38 ("a small seasonal inconsistency", seven
# pictures from five readers in v0.38), "S" cut grass, twigs and a few brown leaves, "B" grit and dust as the fork's. By the bench (isolation_v039.md).
HEAP39 = "S"
# v0.40 (revision 38, vision/flaws_v039.md O1): "S" v0.39's heap ("Some of the raked leaves are green rather than brown or autumn-coloured, which looks
# a little odd for raked fallen leaves", five pictures from four readers), "D" dry leaves and twigs, no green, "G" cut grass. By the bench.
HEAP40 = "D"


def leaf(cx, cy, L, W, rot, fill):
    """v0.40: a leaf, pointed at both ends, with a midrib and a short stalk, centred at (cx, cy), length L, width W, turned rot degrees."""
    r = math.radians(rot)
    ux, uy = math.cos(r), math.sin(r)
    vx, vy = -uy, ux
    tip = (cx + ux * L / 2, cy + uy * L / 2)
    base = (cx - ux * L / 2, cy - uy * L / 2)
    c1 = (cx + vx * W * 2, cy + vy * W * 2)      # (a quadratic's control point at 2W gives the leaf a half-width of W)
    c2 = (cx - vx * W * 2, cy - vy * W * 2)
    stalk = (base[0] - ux * L * 0.22, base[1] - uy * L * 0.22)
    svg = (f'<path d="M {P(*base)} Q {P(*c1)} {P(*tip)} Q {P(*c2)} {P(*base)} Z" fill="{fill}" stroke="{OUT}" stroke-width="{OW * 0.45:.1f}" stroke-linejoin="round"/>'
           f'<path d="M {P(*stalk)} L {P(*tip)}" stroke="{OUT}" stroke-width="{OW * 0.35:.1f}" stroke-opacity="0.8" stroke-linecap="round"/>')
    return svg


def sweep_heap(x, y, s=1.0, f=1, style="A"):
    """A small heap ahead of the broom's head, on the ground at y."""
    bb = (x - 40 * s, y - 34 * s, x + 40 * s, y + 6 * s)
    if style == "D":
        # v0.40: dry leaves and twigs, browns and tans with one yellowed leaf, no green; each leaf pointed with a midrib and a stalk (as ovals
        # they were "seeds, nuts, beans", "peanuts", "wood chips" on the bench)
        svg = ""
        cols = (C["leaf_brown"], C["khaki"], C["tan"], C["brown"], C["wood_light"], C["leaf_brown"],
                C["khaki"], C["wood"], C["leaf_brown"], C["tan"], C["khaki"], C["brown"])
        pts = ((-30, 0, 12), (-14, 1, -28), (2, 2, 18), (18, 1, -14), (32, 0, 30), (-22, -8, -20), (-6, -9, 24), (10, -9, -34), (24, -7, 10), (-11, -17, 8), (6, -18, -18), (-2, -26, 30))
        for (dx, dy, rot), c in zip(pts, cols):
            svg += leaf(x + dx * s, y + dy * s, 17 * s, 3.8 * s, rot, c)
        for (ax, ay, bx_, by_) in ((-26, -6, -6, -14), (4, -4, 26, -12), (-10, -20, 8, -22), (-32, 1, -18, -4)):
            svg += stroke(poly_d([(x + ax * s, y + ay * s), (x + bx_ * s, y + by_ * s)]), C["brown"], 2.2 * s, OW * 0.4)
        return svg, bb
    if style == "G":
        # v0.40: cut grass, a low mound of clippings with short blades across it
        svg = (f'<path d="M {P(x - 38 * s, y + 3 * s)} Q {P(x - 30 * s, y - 20 * s)} {P(x - 6 * s, y - 24 * s)} Q {P(x + 20 * s, y - 26 * s)} {P(x + 38 * s, y + 3 * s)} Z" '
               f'fill="{C["leaf_green"]}" stroke="{OUT}" stroke-width="{OW * 0.6:.1f}" stroke-linejoin="round"/>')
        for k, (dx, dy, ang) in enumerate(((-28, -2, 20), (-20, -10, -35), (-12, -4, 60), (-6, -17, 10), (2, -8, -50), (8, -19, 35), (14, -3, -15),
                                           (20, -13, 55), (27, -4, -40), (-16, -16, -70), (12, -12, 80), (-2, -1, 25))):
            r = math.radians(ang)
            ux, uy = math.cos(r) * 6 * s, math.sin(r) * 6 * s
            svg += f'<path d="M {P(x + dx * s - ux, y + dy * s - uy)} L {P(x + dx * s + ux, y + dy * s + uy)}" stroke="{C["grass_dark"] if k % 2 else C["green"]}" stroke-width="{2.0 * s:.1f}" stroke-linecap="round"/>'
        return svg, bb
    if style == "S":
        svg = ""
        cols = (C["leaf_green"], C["grass_dark"], C["khaki"], C["leaf_green"], C["leaf_brown"], C["grass_dark"],
                C["leaf_green"], C["khaki"], C["grass_dark"], C["leaf_green"], C["leaf_brown"], C["grass_dark"])
        pts = ((-30, 0, 12), (-14, 1, -28), (2, 2, 18), (18, 1, -14), (32, 0, 30), (-22, -8, -20), (-6, -9, 24), (10, -9, -34), (24, -7, 10), (-11, -17, 8), (6, -18, -18), (-2, -26, 30))
        for (dx, dy, rot), c in zip(pts, cols):
            svg += f'<ellipse cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" rx="{10 * s:.1f}" ry="{4.6 * s:.1f}" fill="{c}" stroke="{OUT}" stroke-width="{OW * 0.45:.1f}" ' \
                   f'transform="rotate({rot} {x + dx * s:.1f} {y + dy * s:.1f})"/>'
        for (ax, ay, bx_, by_) in ((-26, -6, -6, -14), (4, -4, 26, -12), (-10, -20, 8, -22)):
            svg += stroke(poly_d([(x + ax * s, y + ay * s), (x + bx_ * s, y + by_ * s)]), C["brown"], 2.2 * s, OW * 0.4)
        return svg, bb
    if style == "B":
        svg = (f'<path d="M {P(x - 36 * s, y + 3 * s)} q {36 * s:.1f} {-48 * s:.1f} {72 * s:.1f} 0 z" fill="{C["gray"]}" '
               f'stroke="{OUT}" stroke-width="{OW * 0.6:.1f}" stroke-linejoin="round"/>')
        for k, (dx, dy) in enumerate(((-18, -2), (-9, -9), (2, -5), (11, -11), (20, -2), (-1, 0), (9, 1), (-25, 1), (-3, -16), (5, -19))):
            svg += f'<circle cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" r="{(1.6 + (k % 3) * 0.6) * s:.1f}" fill="{C["brown"] if k % 2 else C["charcoal"]}"/>'
        return svg, bb
    svg = ""
    cols = (C["orange"], C["brown"], C["yellow"], C["red"], C["wood"], C["orange"], C["yellow"], C["brown"], C["orange"], C["wood"], C["red"], C["yellow"])
    pts = ((-30, 0, 12), (-14, 1, -28), (2, 2, 18), (18, 1, -14), (32, 0, 30), (-22, -8, -20), (-6, -9, 24), (10, -9, -34), (24, -7, 10), (-11, -17, 8), (6, -18, -18), (-2, -26, 30))
    for (dx, dy, rot), c in zip(pts, cols):
        svg += f'<ellipse cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" rx="{11 * s:.1f}" ry="{5.5 * s:.1f}" fill="{c}" stroke="{OUT}" stroke-width="{OW * 0.45:.1f}" ' \
               f'transform="rotate({rot} {x + dx * s:.1f} {y + dy * s:.1f})"/>'
    return svg, bb


def sandcastle(x, y, s=1.0, heaped=False):
    if heaped:
        # v0.26 bench: heaped sand with bucket-shaped towers ("very straight, boxy edges ... a cardboard or wooden model")
        sd = C["sand_dark"]
        svg = f'<path d="M {P(x - 42 * s, y)} Q {P(x - 40 * s, y - 26 * s)} {P(x - 22 * s, y - 32 * s)} Q {P(x, y - 38 * s)} {P(x + 22 * s, y - 32 * s)} Q {P(x + 40 * s, y - 26 * s)} {P(x + 42 * s, y)} Z" fill="{sd}" stroke="{OUT}" stroke-width="{OW * 0.8:.1f}" stroke-linejoin="round"/>'
        for tx, ty, th, tw in ((-24, -24, 34, 12), (22, -24, 26, 11), (-1, -32, 44, 13)):
            tp = y + ty * s - th * s
            svg += (f'<path d="M {P(x + (tx - tw) * s, y + ty * s)} L {P(x + (tx - tw * 0.72) * s, tp)} Q {P(x + tx * s, tp - 7 * s)} {P(x + (tx + tw * 0.72) * s, tp)} '
                    f'L {P(x + (tx + tw) * s, y + ty * s)} Q {P(x + tx * s, y + (ty + 5) * s)} {P(x + (tx - tw) * s, y + ty * s)} Z" fill="{sd}" stroke="{OUT}" stroke-width="{OW * 0.7:.1f}" stroke-linejoin="round"/>')
        for dx, dy in ((-30, -7), (-14, -16), (6, -9), (28, -11), (16, -21), (-5, -24), (-34, -14), (33, -5)):
            svg += f'<circle cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" r="{1.5 * s:.1f}" fill="{OUT}" fill-opacity="0.35"/>'
        top = y - 83 * s
        svg += stroke(poly_d([(x - 1 * s, top), (x - 1 * s, top - 20 * s)]), OUT, 1.5 * s, 0)
        svg += poly([(x - 1 * s, top - 20 * s), (x + 13 * s, top - 15 * s), (x - 1 * s, top - 10 * s)], C["red"], OW * 0.5)
        return svg, (x - 44 * s, top - 22 * s, x + 44 * s, y)
    svg = rect(x - 34 * s, y - 34 * s, 68 * s, 34 * s, C["sand_dark"], 2 * s)
    for dx in (-22, 0, 22):
        svg += rect(x + dx * s - 9 * s, y - 52 * s, 18 * s, 20 * s, C["sand_dark"], 1 * s, OW * 0.7)
    svg += rect(x - 26 * s, y - 72 * s, 20 * s, 40 * s, C["sand_dark"], 1 * s, OW * 0.7)
    svg += stroke(poly_d([(x - 16 * s, y - 72 * s), (x - 16 * s, y - 92 * s)]), OUT, 1.5 * s, 0)
    svg += poly([(x - 16 * s, y - 92 * s), (x - 2 * s, y - 87 * s), (x - 16 * s, y - 82 * s)], C["red"], OW * 0.5)
    return svg, (x - 36 * s, y - 94 * s, x + 36 * s, y)


def sand_pail(x, y, s=1.0, col=None):
    col = col or C["red"]
    svg = poly([(x - 16 * s, y - 30 * s), (x + 16 * s, y - 30 * s), (x + 12 * s, y), (x - 12 * s, y)], col, OW * 0.8)
    svg += ell(x, y - 30 * s, 16 * s, 4 * s, C["sand"], OW * 0.6)
    svg += f'<path d="M {P(x - 14 * s, y - 29 * s)} Q {P(x, y - 50 * s)} {P(x + 14 * s, y - 29 * s)}" fill="none" stroke="{OUT}" stroke-width="2.5"/>'
    svg += stroke(poly_d([(x + 22 * s, y - 2 * s), (x + 36 * s, y - 44 * s)]), C["blue"], 4 * s, OW * 0.6)
    svg += poly([(x + 16 * s, y), (x + 30 * s, y - 4 * s), (x + 26 * s, y - 14 * s), (x + 14 * s, y - 10 * s)], C["blue"], OW * 0.6)
    return svg, (x - 18 * s, y - 50 * s, x + 38 * s, y)


# v0.62 (BABY): the cast's skin colours (assets/palette.json), by the label a cast member carries
SKIN62 = {"skin1": "#f2cba8", "skin2": "#c98b5e", "skin3": "#8a5536", "skin4": "#e2a97f"}


def stroller(x, y, s=1.0, f=1, grip=None, short=False, face=False, skin="skin1"):
    """Baby stroller seen from the side, handle toward -f (the pusher stands on that side).
    grip: the pusher's hands; the handle bar is drawn up to them. skin (v0.62, BABY): the baby's skin colour, a key of SKIN62."""
    r = 20 * s
    svg = circ(x - f * 46 * s, y - r, r, C["charcoal"]) + circ(x + f * 40 * s, y - r, r, C["charcoal"])
    # v0.61 (two switches of sw61; vision/flaws_v060.md O5 and O19). PRAMAXLE: the wheels hung under the body with a gap and nothing between
    # ("a gap with no visible axle or legs", pictures 44, 58, 121, 135, 138). "B": a metal strut runs from under the body to each wheel's hub, as
    # on the wheelbarrow. "O": no struts. SHADE: the pram had no shadow while its pusher had one (44, 121). "B": one under both wheels. "O": none
    if _sw61("PRAMAXLE") != "O":
        for wx61, top61 in ((x - f * 46 * s, x - f * 34 * s), (x + f * 40 * s, x + f * 28 * s)):
            svg += stroke(poly_d([(top61, y - 52 * s), (wx61, y - r)]), C["slate"], 6 * s, OW * 0.8)
    if _sw61("SHADE") != "O":
        svg = shadow(x - f * 3 * s, y, 132 * s) + svg
    svg += circ(x - f * 46 * s, y - r, r * 0.3, C["gray"], OW * 0.6) + circ(x + f * 40 * s, y - r, r * 0.3, C["gray"], OW * 0.6)
    body = [(x - f * 62 * s, y - 50 * s), (x + f * 58 * s, y - 50 * s), (x + f * 50 * s, y - 92 * s), (x - f * 56 * s, y - 92 * s)]
    svg += poly(body, C["teal"])
    hood = f"M {P(x - f * 56 * s, y - 92 * s)} Q {P(x - f * 58 * s, y - 150 * s)} {P(x + f * 10 * s, y - 146 * s)} L {P(x + f * 4 * s, y - 92 * s)} Z"
    svg += shape(hood, C["navy"])
    svg += circ(x - f * 20 * s, y - 102 * s, 13 * s, SKIN62.get(skin, C["skin1"]), OW * 0.7)      # the baby, under the hood
    if face:
        # v0.16: a sleeping baby's face, closed eyes and a small mouth, and a curl of hair (a plain round head "has no face
        # drawn", "could be read as a pillow or ball")
        bx, by = x - f * 20 * s, y - 102 * s
        for ex in (-4.6, 4.6):
            svg += f'<path d="M {P(bx + ex * s - 2.6 * s, by - 1.2 * s)} Q {P(bx + ex * s, by + 1.6 * s)} {P(bx + ex * s + 2.6 * s, by - 1.2 * s)}" fill="none" stroke="{OUT}" stroke-width="{max(1.2, 1.5 * s):.1f}" stroke-linecap="round"/>'
        svg += f'<circle cx="{bx:.1f}" cy="{by + 5.2 * s:.1f}" r="{1.6 * s:.1f}" fill="{C["mouth"] if "mouth" in C else OUT}"/>'
        svg += f'<path d="M {P(bx - 3 * s, by - 11.5 * s)} q {2 * s:.1f} {-4 * s:.1f} {5 * s:.1f} {-1 * s:.1f}" fill="none" stroke="{OUT}" stroke-width="{max(1.2, 1.6 * s):.1f}" stroke-linecap="round"/>'
    if face:
        # v0.16: a quilt over the baby's body, rising over it and hanging down the pram's side in soft folds, with a
        # stitched hem (the flat cream oval on top read as "a flat disc or lid sitting on top", "a tray or a cake")
        q = (f"M {P(x - f * 8 * s, y - 95 * s)} Q {P(x + f * 20 * s, y - 112 * s)} {P(x + f * 52 * s, y - 95 * s)} "
             f"L {P(x + f * 52 * s, y - 77 * s)} Q {P(x + f * 44 * s, y - 72 * s)} {P(x + f * 36 * s, y - 77 * s)} "
             f"Q {P(x + f * 28 * s, y - 72 * s)} {P(x + f * 20 * s, y - 77 * s)} Q {P(x + f * 12 * s, y - 72 * s)} {P(x + f * 4 * s, y - 77 * s)} "
             f"L {P(x + f * 4 * s, y - 92 * s)} Z")
        svg += shape(q, C["pink"], OW * 0.7)
        svg += (f'<path d="M {P(x + f * 6 * s, y - 82 * s)} L {P(x + f * 50 * s, y - 82 * s)}" fill="none" stroke="{C["white"]}" '
                f'stroke-width="{max(1.2, 1.8 * s):.1f}" stroke-dasharray="{4 * s:.1f} {3 * s:.1f}" stroke-linecap="round"/>')
        for dx, dy in ((12, -98), (28, -101), (42, -96), (20, -89), (36, -88)):
            svg += f'<circle cx="{x + f * dx * s:.1f}" cy="{y + dy * s:.1f}" r="{1.8 * s:.1f}" fill="{C["white"]}"/>'
    else:
        svg += ell(x + f * 16 * s, y - 92 * s, 34 * s, 9 * s, C["cream"], OW * 0.7)    # blanket
    handle = grip or (x - f * 96 * s, y - 128 * s)
    # v0.13 (short): the handle rises from the top of the body, behind the hood, to the hands (from low on the
    # body it ran "very long and steeply angled")
    h0 = (x - f * 60 * s, y - 96 * s) if short else (x - f * 56 * s, y - 70 * s)
    svg += stroke(poly_d([h0, handle]), C["charcoal"], 6 * s, OW * 0.7)
    svg += stroke(poly_d([(handle[0] - f * 4 * s, handle[1]), (handle[0] + f * 10 * s, handle[1] + 4 * s)]), C["charcoal"], 9 * s, OW * 0.7)
    xs = [x - f * 100 * s, x + f * 64 * s, handle[0]]
    return svg, {"handle": handle, "bbox": (min(xs), min(y - 152 * s, handle[1] - 6), max(xs), y)}


def ladder(x, y, s=1.0, lean=14, h=300, rungs63=False):
    """A step ladder leaning on nothing (the contradiction): feet at (x, y), top leaning toward +x.
    rungs63 (v0.63, the scene's switch RUNGS, templates.LadderNothing; vision/flaws_v062.md O10: "the ladder's rungs stick out a little past
    its sides", v062 pic_13 and 70): the rungs in wood behind the rails, their ends hidden by them (they were dark lines drawn over the rails
    from middle to middle, whose round ends showed on the rails' outer edges)."""
    a = math.radians(lean)
    H = h * s
    tx = x + math.sin(a) * H
    ty = y - math.cos(a) * H
    w = 46 * s
    if rungs63:
        svg = ""
        for k in range(1, 7):
            t = k / 7
            ax, ay = x + (tx - x) * t, y + (ty - y) * t
            bx = x + w + (tx + w * 0.8 - x - w) * t
            svg += stroke(poly_d([(ax, ay), (bx, ay)]), C["wood_light"], 5 * s, OW * 0.8)
        svg += stroke(poly_d([(x, y), (tx, ty)]), C["wood_light"], 8 * s, OW * 0.8)
        svg += stroke(poly_d([(x + w, y), (tx + w * 0.8, ty)]), C["wood_light"], 8 * s, OW * 0.8)
        return svg, (min(x, tx) - 8 * s, ty - 8 * s, max(x + w, tx + w) + 8 * s, y + 2)
    svg = stroke(poly_d([(x, y), (tx, ty)]), C["wood_light"], 8 * s, OW * 0.8)
    svg += stroke(poly_d([(x + w, y), (tx + w * 0.8, ty)]), C["wood_light"], 8 * s, OW * 0.8)
    for k in range(1, 7):
        t = k / 7
        ax, ay = x + (tx - x) * t, y + (ty - y) * t
        bx = x + w + (tx + w * 0.8 - x - w) * t
        svg += line(ax, ay, bx, ay, OUT, 5 * s)
    return svg, (min(x, tx) - 8 * s, ty - 8 * s, max(x + w, tx + w) + 8 * s, y + 2)


def newspaper(x, y, s=1.0, f=1, style=6):
    """An opened newspaper (ruled lines only, never readable text), held up near (x, y). style 7 (v0.9)
    adds a headline bar on each page, a photo block and narrow columns (with ruled lines alone it read
    as a notebook or a ring binder)."""
    w, h = 74 * s, 58 * s
    pts = [(x - w / 2, y - h / 2), (x, y - h / 2 + f * 6 * s), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x, y + h / 2 + f * 6 * s), (x - w / 2, y + h / 2)]
    svg = poly(pts, C["paper"])
    svg += line(x, y - h / 2 + f * 6 * s, x, y + h / 2 + f * 6 * s, OUT, 2.5)
    if style >= 7:
        for side in (-1, 1):
            xa, xb = (x - w / 2 + 5 * s, x - 5 * s) if side < 0 else (x + 5 * s, x + w / 2 - 5 * s)
            top = y - h / 2 + (6 * s if side * f > 0 else 3 * s) + 4 * s
            svg += rect(xa, top, xb - xa, 7 * s, OUT, 0)                       # headline bar
            if side == -f:
                if style >= 8:
                    # v0.26: a pale photo with no outline (the darker one was "a dark square ... a dark object or something the paw is
                    # holding", three pictures)
                    svg += rect(xa, top + 11 * s, (xb - xa) * 0.55, 17 * s, "#dcdbd2", 1.5, 0)
                else:
                    svg += rect(xa, top + 11 * s, (xb - xa) * 0.55, 17 * s, C["rock"], 1.5)      # photo
                cols = [(xa + (xb - xa) * 0.62, xb)]
                rows = [(top + 12 * s + k * 5 * s) for k in range(4)]
                for (c0, c1) in cols:
                    for yy in rows:
                        svg += line(c0, yy, c1, yy, C["rock_dark"], 1.6 * s)
                for k in range(3):
                    yy = top + 33 * s + k * 5 * s
                    svg += line(xa, yy, xb, yy, C["rock_dark"], 1.6 * s)
            else:
                mid = (xa + xb) / 2
                for (c0, c1) in ((xa, mid - 2 * s), (mid + 2 * s, xb)):
                    for k in range(7):
                        yy = top + 12 * s + k * 5 * s
                        svg += line(c0, yy, c1, yy, C["rock_dark"], 1.6 * s)
        return svg, (x - w / 2 - 3, y - h / 2 - 8 * s, x + w / 2 + 3, y + h / 2 + 8 * s)
    for side in (-1, 1):
        for k in range(5):
            yy = y - h / 2 + 12 * s + k * 9 * s
            x0, x1 = (x - w / 2 + 6 * s, x - 6 * s) if side < 0 else (x + 6 * s, x + w / 2 - 6 * s)
            svg += line(x0, yy, x1 - (10 * s if k == 4 else 0), yy, C["rock_dark"], 2.2 * s)
    return svg, (x - w / 2 - 3, y - h / 2 - 8 * s, x + w / 2 + 3, y + h / 2 + 8 * s)
