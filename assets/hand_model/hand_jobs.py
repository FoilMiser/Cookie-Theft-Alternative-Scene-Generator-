"""What each hand does in each pose of the cast: the one table that ties the hand to the poses. No angles of fingers in here and no views.

Directions are the figure's own: +x its left, -y ahead of it, +z up. Written for the right hand where a job is shared ("both"): the left's is
the mirror image (x turned about).

    do="rod"     closed round something round: part (props it holds) or at (an anchor's name) with axis and r (metres of a grown figure);
                 by: that far from the anchor, in metres whoever holds it (a thing the scene draws one size for all);
                 (axis with part: the part's own is not the one wanted); thumb: the way the thumb's side of the hand points along it;
                 up: that much farther along it than the hand was, on the thumb's side
    do="ball"    as rod, round a ball: part; side: which side of the ball the palm is on, with y: the way the hand points
    do="flat"    holding a flat thing by its edge, the fingers behind it and the thumb in front: part; for an open book, whose two covers are named, the
                 hand's own first: edge ("foot" or "side"; "back": from the side, all of the hand behind the covers), along (where on it, -1 to 1: outward, up),
                 lean (degrees from square to it, the same way), deep (how far the wrist is off the edge; less than 0: in from it) and tip (where the thumb's end
                 lies on the page: across the hand, and in from the edge)
    do="place"   the palm laid on something: y (along the hand), z (out of the palm), at (a point: "grip" is where the hand was, "elbow" the other arm's) that meets
                 the hand's own point `on`; shift: that point moved, metres of a grown figure; close: props the fingers then close on; pose: the hand's shape before that
    do="arm"     laid round the other arm above its elbow, the arms folded: t (how far down it), y, palm, over (how far off it)
    do="pose"    a shape from hand_model.POSES; palm: the way the palm faces; y: the way the hand points (else along the forearm); shift: the wrist
                 moved, metres of a grown figure
    any of them  elbow: the way the elbow goes (else where the pose had it)
Poses that are not here keep the open or pointing hand they had, or hang at rest.
"""
UP, FWD, MED, DOWN = (0, 0, 1), (0, -1, 0), (1, 0, 0), (0, 0, -1)

ROPE = dict(do="rod", axis=UP, r=0.012, thumb=UP)
BAR = dict(do="rod", at="grip", axis=MED, r=0.013, thumb=MED)
STRAPS = dict(do="rod", at="grip", axis=FWD, r=0.011, thumb=FWD)
HANDLE = dict(do="rod", at="grip", axis=(0, -0.94, -0.34), r=0.015, thumb=FWD)       # a barrow's: it slopes up toward whoever wheels it
HOOP = dict(do="rod", at="grip", axis=MED, r=0.010, thumb=MED)
CONE = dict(do="rod", part=("cone",), thumb=UP)
CUP = dict(do="rod", part=("cup", "sleeve"), thumb=UP)
SHAFT = dict(do="rod", part=("shaft",), thumb=UP)
SPOOL = dict(do="rod", part=("handle",), thumb=UP)
BAG = dict(do="rod", part=("seedtop",), thumb=FWD)
KNEE = dict(do="pose", pose="drape", palm=DOWN)
HIP = dict(do="pose", pose="drape", palm=(1, 0.15, 0.1), y=(0.30, -0.80, -0.52))
# caught just before the palms meet, one hand a little steeper than the other (pressed together before the chest they pray), the elbows well out: with the
# hands far ahead of the chest the far forearm points at whoever looks from the front quarter, and is a round lump
CLAP = dict(do="place", pose="flat", y=(0.10, -0.60, 0.79), z=(1, 0.10, 0.10), at="middle", shift=(0, 0.13, -0.11), on=(0.0, 0.070, 0.0360), elbow=(-1, -0.1, -0.7))
CLAPS = dict(R=CLAP, L=dict(CLAP, y=(-0.10, -0.80, 0.60), z=(-1, 0.10, 0.10), elbow=(1, -0.1, -0.7)))
# an open book on its two hands: the near one at the foot of its own page, the fingers behind the cover and the thumb on the page, toward the book's middle;
# the far one open under the back, over the spine
FOOT = dict(do="flat", part=("coverR", "coverL"), edge="foot", along=0.2, lean=26, deep=0.066, tip=(-0.022, 0.026), elbow=(-0.3, 0.3, -1))
BACK = dict(do="flat", part=("coverL", "coverR"), edge="back", along=0.05, lean=12, deep=-0.07, elbow=(0.2, 1, -0.8))
UNDER = dict(do="place", pose="flat", y=(0.10, -1, 0), z=UP, at="box", on=(0.0, 0.088, 0.0165), close=("box",))
FOLD = dict(R=dict(do="arm", t=0.50, y=(0.80, 0.10, 0.58), palm=(0.1, 1, 0), over=0.008), L=dict(do="arm", t=0.80, y=(-0.92, 0.10, 0.36), palm=(-0.1, 1, 0), over=0.030))
FOLD_LOW = dict(R=dict(FOLD["R"], over=0.030), L=dict(FOLD["L"], over=0.055))

JOBS = {
    "balloon": dict(R=dict(do="rod", part=("string",), thumb=UP)),
    # the scene draws the strings of the two balloons it keeps, up from this hand
    "balloon_reach": dict(R=dict(do="rod", at="grip", axis=UP, r=0.008, thumb=UP)),
    "bucket_hat": dict(both=HIP),
    "call_out": dict(L=dict(do="place", pose="cup", y=(-0.20, -0.45, 0.87), z=(-0.9, 0.45, 0.0), at="grip", shift=(0.065, 0.02, -0.025), on=(0, 0.075, 0.012))),
    "carry_bag": dict(R=STRAPS), "walk_bag": dict(R=STRAPS),
    "carry_basket": dict(R=HOOP), "walk_basket": dict(R=HOOP), "carry_bucket": dict(R=HOOP),
    "carry_box": dict(both=UNDER), "walk_box": dict(both=UNDER),
    "clap": CLAPS, "sit_clap": CLAPS,
    "cone_dropped": dict(R=CONE),
    "cross_arms": FOLD, "seesaw_low": FOLD_LOW,
    "crouch_reach": dict(both=dict(do="pose", pose="reach", palm=(1, 0, -0.8))),
    "dig_lift": dict(R=SHAFT, L=SHAFT),
    "drink": dict(R=CUP), "sit_drink": dict(R=CUP),
    "eat_apple": dict(R=dict(do="ball", part=("apple",), side=(-0.25, -0.50, -0.85), y=(0.50, -0.70, 0.30))),
    "eat_ice_cream": dict(R=CONE), "sit_ice_cream": dict(R=CONE), "walk_ice_cream": dict(R=CONE),
    "feed_birds": dict(L=BAG, R=dict(do="pose", pose="offer", palm=(0.25, -0.2, 1))), "feed_birds_low": dict(L=BAG), "throw_bread": dict(L=BAG),
    "sit_feed_birds": dict(L=dict(do="place", pose="reach", y=(-0.9, -0.45, 0.05), z=(0.25, -0.9, 0.0), at="grip", on=(0, 0.05, 0.02)),
                           R=dict(do="pose", pose="offer", palm=(0.25, -0.2, 1))),
    "fish": dict(R=dict(do="rod", part=("rod",), thumb=FWD), L=dict(do="rod", part=("rod",), thumb=FWD)),
    "fly_kite": dict(R=SPOOL), "kite_lost": dict(R=SPOOL),
    "give_flowers": dict(R=dict(do="rod", part=("wrap",), thumb=UP)),
    "hands_on_hips": dict(both=HIP),
    "hang_washing": dict(both=dict(do="pose", pose="pinch", palm=(0.55, -0.75, 0))),
    "hold_ball": dict(both=dict(do="ball", part=("ball",), side=(-1, 0, 0), y=(0.25, -0.95, -0.1))),
    "hold_bike": dict(R=dict(BAR, at="bike_grip")),
    "hold_front": dict(both=BAR),
    "hose_inspect": dict(R=dict(do="rod", part=("hose",), thumb=UP), L=dict(do="rod", part=("hose",), thumb=UP)),
    "hose_spray": dict(R=dict(do="rod", part=("hose",), axis=(0, -0.24, 0.97), thumb=UP)),
    "kick_low": dict(both=dict(do="pose", pose="loose")), "run": dict(both=dict(do="pose", pose="loose")),
    "kneel_plant": dict(both=dict(do="pose", pose="reach", palm=(1, 0.1, -0.35))),
    "lie_down": dict(both=dict(do="pose", pose="drape", palm=DOWN)),
    "paint": dict(both=dict(do="rod", part=("pole",), thumb=UP)),
    "photo": dict(both=dict(do="place", pose="reach", y=(0.10, -0.80, 0.60), z=MED, at="side:camera", on=(0.0, 0.050, 0.0190), close=("camera", "camtop"))),
    "push": dict(both=BAR),
    "rake": dict(both=dict(do="rod", part=("stick",), thumb=UP)), "sweep": dict(both=dict(do="rod", part=("stick",), thumb=UP)),
    "sweep_giant_fork": dict(both=dict(do="rod", part=("fork",), thumb=UP, r=0.021)),
    "read": dict(R=dict(do="flat", part=("coverR",)), L=dict(do="flat", part=("coverL",))),
    "sit_read": dict(R=dict(do="flat", part=("coverR",)), L=dict(do="flat", part=("coverL",))),
    "seesaw_low_read": dict(R=FOOT, L=dict(BACK, along=-0.35, lean=25, elbow=(0.2, 0.27, -0.94))),
    "walk_read_open": dict(R=FOOT, L=BACK),
    "sand_build": dict(R=SPOOL, L=dict(SPOOL, up=0.075)),
    "seesaw_high": dict(both=BAR), "seesaw_stuck": dict(both=BAR), "seesaw_stuck_call": dict(L=BAR),
    "seesaw_low_look": dict(both=BAR), "sit": dict(both=KNEE),
    # the bar the scene draws before whoever rides the low end (draw.seesaw): 13 cm ahead of the seat and 17 above it, whoever sits there
    "seesaw_ride": dict(R=dict(BAR, at="seat", by=(-0.065, -0.135, 0.168), elbow=(-1, 0.3, -0.7)),
                        L=dict(BAR, at="seat", by=(0.065, -0.170, 0.168), thumb=(-1, 0, 0), elbow=(1, 0.3, -0.7))),
    "sit_ground": dict(both=dict(do="pose", pose="plant", palm=DOWN, y=(-0.30, 0.55, -0.62))),
    "sit_swing": dict(both=dict(ROPE, at="grip")),
    "think": dict(R=dict(do="pose", pose="chin", palm=(0.2, 1, 0)), L=dict(do="place", pose="offer", y=(-0.92, -0.38, 0.06), z=(0, 0, 1), at="elbow", shift=(-0.005, 0.0, -0.040), on=(0, 0.072, 0.0165))),
    "umbrella": dict(R=SHAFT), "walk_umbrella": dict(R=SHAFT),
    "walk_dog": dict(R=dict(do="rod", at="grip", axis=UP, r=0.008, thumb=UP)),
    "water_pan": dict(R=dict(do="rod", part=("handle",), thumb=(0.5, -0.8, 0))),
    # the far arm straight down from a figure that leans: ahead of the leg, a sliver of its hand showed beside the hip from the side
    "water_plants": dict(R=dict(do="rod", part=("handle",), thumb=FWD), L=dict(do="pose", pose="rest", shift=(0, 0.065, 0))),
}
JOBS["walk_balloon"] = JOBS["balloon"]
JOBS["walk_barrow"] = dict(both=HANDLE)
# Poses that are another one's but for the hands, made here from it: {new: (from, the props it has no use for, what it is)}. The scenes had one pose for
# a dog's walker and for whoever wheels a barrow, and one table cannot have a hand both hang free and hold a handle. The same for whoever just sits, a
# hand on each knee, and whoever rides the seesaw's low end.
SAME = {"walk_barrow": ("walk_dog", ("loop",), "wheeling a barrow"),
        "seesaw_ride": ("sit", (), "riding the low end of a seesaw, holding the handle")}
# v0.89 (TPDB_SLEEVE89; the task log is v089_notes.md): the far hand on a book, for whoever wears long sleeves. Its elbow went out to the side, so from the
# front quarter the forearm pointed at the viewer, and all there was to see of the sleeve was its end, a ring round the hand that the outlines filled:
# on the cardigan "a black blob under the book". "B": the elbow hangs down and in, the sleeve comes up under the book in plain sight, and the hand holds
# the cover from below by its side. Bare forearms have no such ring and stay as they were. "O": v0.88's
SLEEVE89 = __import__("os").environ.get("TPDB_SLEEVE89", "B")
LONG89 = {a: dict(L=dict(do="flat", part=("coverL", "coverR"), edge="side", along=-0.8, lean=75, elbow=(-0.4, 0.4, -1))) for a in ("read", "sit_read")}
# how far apart the middles of two hands on one bar are, and what the hands carry that is not where the pose had it (metres of a grown figure)
APART = 0.200
MOVED = {"sand_build": (0.050, 0.030, 0.015), "walk_read_open": (0.0, 0.0, 0.100), "seesaw_low_read": (0.0, 0.0, 0.025)}
# the shape of an open hand, where it is not the spread one
OPEN = dict(hands_to_face="flat", shrug="open", cone_dropped="cup", feed_birds_low="offer", throw_ball="open", throw_bread="open")


def job(action, sd, long_sleeve=False):
    j = JOBS.get(action, {})
    if long_sleeve and SLEEVE89 == "B":
        j = dict(j, **LONG89.get(action, {}))
    j = j.get(sd) or j.get("both") if (sd in j or "both" in j) else None
    if j is None:
        return None
    j = dict(j)
    if sd == "L" and "both" in JOBS[action]:
        for k in ("axis", "thumb", "palm", "y", "z", "side", "elbow"):
            if isinstance(j.get(k), tuple):
                j[k] = (-j[k][0], j[k][1], j[k][2])
    return j
