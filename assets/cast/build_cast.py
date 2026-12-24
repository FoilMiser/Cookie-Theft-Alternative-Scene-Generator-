"""
TPDB stand-in cast builder, v0.4 (Blender 5.2, bpy).

    python build_cast.py <out_dir> [family ...]
    python build_cast.py --hands <cast_dir> <out_dir> [person ...]     the hands alone, put on a finished cast (v0.88)

Builds every family (10 people, 5 quadrupeds, 3 birds) as <family>.blend plus a render
config <family>.json, and writes cast_catalog.json: labels, actions (with their props,
descriptions and tags), poses and expressions per family.

Modules (castlib/):
  core.py     materials, rig, skin bodies, primitives, frames
  face.py     face kit v2 and the 19 people expressions
  people.py   skeleton, body builds, wardrobe, hair, hats, facial hair, anchors
  actions.py  lower-body postures x upper-body activities, props built prop-first
  animals.py  parameterized quadruped (dog, cat, goat) and birds (songbird, duck)
  specs.py    the cast
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import blender_run  # noqa: E402

blender_run.ensure(__file__)

import bpy  # noqa: E402

from castlib.core import reset_scene  # noqa: E402
from castlib.face import PEOPLE_EXPRESSIONS  # noqa: E402
from castlib.people import build_person  # noqa: E402
from castlib.actions import make_people_actions  # noqa: E402
from castlib.animals import build_bird, build_quadruped  # noqa: E402
from castlib.specs import BIRDS, PEOPLE, PERSON_AFFORDANCES, QUAD_AFFORDANCES, QUADRUPEDS  # noqa: E402

BUILDER_VERSION = "0.71.0"      # (v0.89: the ten people are built anew, and these differ from v0.88's: sweep_giant_fork (actions.FORK89), Mei's dress in run and dig_lift (people.SKIRT89), and read and sit_read in long sleeves (hand_jobs.SLEEVE89); the animals
                                # are v0.88's files. Before it, v0.88: the people's hands are the one jointed model of assets/hand_model, TPDB_HAND88 "B". They were put on v0.87's
                                # people with --hands, so all but the hands, the arms that carry them and where two things are held (a spade, a book) is v0.87's; the animals are v0.87's files. Before it, v0.87: the dogs', the cats' and the goat's backs, animals.BACK87 "B", taken. Only those five families were built
                                # again, into a copy of v0.86's folder; the people, the birds and the duck are v0.86's files, and their configs still say
                                # 0.68.0. Before it, v0.68's: the wave's open hand, actions.WAVE68 "B", taken; DUCKLOOK68 not taken. Before it, v0.63's: v0.64 changed no
                                # figure (WALK64, LIP64 and SITAIR64 were tested and not taken), v0.65 neither (ROD65, ROLLER65), v0.66 had no cast
                                # switch, and v0.67's one, PUSH67, was tested and not taken.)
# the postures with both thighs swung forward of the trunk, in which a skirt is drawn as a wrap of the thighs (people.py, TPDB_SEAT47)
SEATED47 = {"sit", "sit_swing", "sit_ground", "sit_dangle", "sit_hang", "sit_low", "sit_slide", "crouch", "jump_tuck"}
# v0.89 (people.py, TPDB_SKIRT89): the poses in which a dress that ends below the knee is drawn over the leading leg's bent knee
KNEE89 = {"run", "dig_lift"}
# v0.55: the postures drawn with the seated lower body (people.py, TPDB_SEAT55): on a seat, the thighs forward of the trunk and the knees bent
SEATED55 = set(os.environ.get("TPDB_SEATED55", "sit,sit_swing,sit_dangle,sit_hang,sit_low,sit_slide").split(","))
# v0.56 (people.py, TPDB_SKIRT56): postures of SEATED47 that are not in SEATED55 in which a skirt would be drawn as the seated postures' sheet
# over the standing legs. None by default: TPDB_SEATED56G=sit_ground is the trial that was looked at and left (people.py says why; crouching
# was tried too, where the thighs slope steeply and the sheet's fold between them drew stray lines)
SEATED56G = set(x for x in os.environ.get("TPDB_SEATED56G", "").split(",") if x)

# v0.46 bench switch (vision/isolation_v046.md), "O" for v0.45's drawing. TPDB_STYLE46 "B": the whole figure's outer edge
# is drawn at 9.5 px (4.5 px in a picture at the set's median scale, the settings' own line) and the lines inside it at
# 5.5 px; and the cel shading has two tones, a shadow and the flat colour, with no pool of light on top. v0.45's figures
# had one 5 px line, under half the weight of the settings' line, and three soft tones against the settings' flat fills.
STYLE46 = os.environ.get("TPDB_STYLE46", "B")
# (after round 3, TPDB_SHADE46 "B": the shadow tone 0.86 of the flat colour for 0.72. As a hard-edged band the darker tone was read as a
# mark on the cloth: "a darker, dull yellow band that looks like a stain or a shadow pasted on", "dark shading patches on the trousers
# look like stains rather than folds". "O" keeps the first three rounds' tone.)
SHADE46 = {"O": 0.72, "B": 0.86}[os.environ.get("TPDB_SHADE46", "B")]
# (after the validator's first run on the release renders, TPDB_INK46 "B": the line is drawn unlit, in the palette's outline colour, which
# is the settings' own line colour. Lit like a surface it came out darker, (28, 28, 34) for (38, 38, 46): render_assets.setup_outline.
# "O" keeps the lit line of every release before, and of the bench's rounds 1 to 3.)
INK46 = os.environ.get("TPDB_INK46", "B")
# v0.48 (TPDB_FLAT48 "B"; vision/isolation_v048.md): one flat tone, no shadow tone. The second tone is laid by a surface's normal, so wherever a
# surface folds away it left a small island of the darker tone: at a trouser's crotch, on a child's shorts, under a jaw. Reviewers of v0.46 had
# such a patch as "a stain", of v0.47 as "her arm drawn faintly through her body", and of this release's first pairs as "a faint lighter
# triangular mark on the far thigh, like a stray patch". The settings are flat fills. "O": v0.46's two tones
FLAT48 = os.environ.get("TPDB_FLAT48", "B")
if FLAT48 == "B":
    SHADE46 = 1.0


# v0.88 (Sam, 2026-12-20: "what is actually needed is a model of a hand whish is used for everything"): one jointed hand for every person, pose and
# view, put on each finished person by assets/hand_model/fit_cast.py. "O": the hands of v0.87 and before, made of parts pose by pose
HAND88 = os.environ.get("TPDB_HAND88", "B")


def put_hands(src, out_dir, fams=None):
    """The hands on the people of the finished cast in src, into out_dir (which may be src): one Blender a person, five side by side. The other
    files of src are copied, unless persons are named."""
    import shutil
    from concurrent.futures import ThreadPoolExecutor
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "hand_model"))
    import fit_cast
    src, out_dir = os.path.abspath(src), os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if fams and len(fams) == 1:
        fit_cast.main(src, fams[0], out_dir)
        p = os.path.join(out_dir, fams[0] + ".json")
        cfg = json.load(open(p))
        cfg["builder_version"] = BUILDER_VERSION
        json.dump(cfg, open(p, "w"), indent=1)
        return
    people = list(fams or PEOPLE)
    if not fams and os.path.abspath(src) != os.path.abspath(out_dir):
        for f in sorted(os.listdir(src)):
            if f.endswith((".blend", ".json")) and f.rsplit(".", 1)[0] not in PEOPLE and f != "cast_catalog.json":
                shutil.copy2(os.path.join(src, f), os.path.join(out_dir, f))
    head = [bpy.app.binary_path, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__), "--"] if bpy.app.binary_path \
        else [sys.executable, os.path.abspath(__file__)]

    def one(fam):
        return fam, subprocess.run(head + ["--hands", src, out_dir, fam], capture_output=True, text=True, encoding="utf-8", errors="replace")
    bad = []
    with ThreadPoolExecutor(5) as ex:
        for fam, r in ex.map(one, people):
            print("\n".join(x for x in r.stdout.splitlines() if x.startswith(("NOTE", "FITTED"))), flush=True)
            if r.returncode:
                bad.append(fam)
                print(fam, "FAILED", r.stdout[-1500:], r.stderr[-1500:], flush=True)
    if bad:
        raise RuntimeError(f"no hands on {bad}")
    fit_cast.fit_catalog(src, out_dir)
    p = os.path.join(out_dir, "cast_catalog.json")
    cat = json.load(open(p))
    cat["builder_version"] = BUILDER_VERSION
    json.dump(cat, open(p, "w"), indent=1)


def write_config(out_dir, fam, cls, labels, poses, expressions, states, affordances, prop_objects=(), extra=None):
    cfg = {
        "family_id": fam, "class": cls, "root": "ROOT", "builder_version": BUILDER_VERSION,
        "labels": dict(labels, animate=True),
        "poses": poses,
        "prop_objects": sorted(prop_objects),
        "expressions": expressions,
        "expression_states": states,
        "yaws": [0, 45, 90],
        "mirror_ok": True,
        "outline": ({"method": "lineart", "width_px": 5.5, "silhouette_px": 9.5, **({"unlit": True} if INK46 == "B" else {})} if STYLE46 == "B"
                    else {"method": "lineart", "width_px": 5.0}),
        **({"cel": {"shadow": SHADE46, "light": 1.0, **({"rest": True} if os.environ.get("TPDB_SHADE47", "B") == "B" else {})}} if STYLE46 == "B" else {}),
        "affordances": affordances,
        "contradiction_roles": [],
        "license": {"source": "original", "author": "TPDB stand-in cast (procedural)"},
    }
    if extra:
        cfg.update(extra)
    json.dump(cfg, open(os.path.join(out_dir, fam + ".json"), "w"), indent=1)


def main(out_dir, only=None):
    os.makedirs(out_dir, exist_ok=True)
    catalog = {"builder_version": BUILDER_VERSION, "families": {}, "actions": {}, "people_expressions": list(PEOPLE_EXPRESSIONS)}
    cat_path = os.path.join(out_dir, "cast_catalog.json")
    if only and os.path.exists(cat_path):
        catalog = json.load(open(cat_path))
        catalog["builder_version"] = BUILDER_VERSION
    for fam, spec in PEOPLE.items():
        if only and fam not in only:
            continue
        reset_scene()
        if fam == "person.mei" and os.environ.get("TPDB_HAIR34", "L") == "L":
            # v0.34, chosen on the bench: the woman in yellow with long hair, tied back. With the bob, seated reading, she was "a child with
            # short dark hair" or "a boy"; with it, "a woman", "a girl or young woman" (vision/isolation_v034.md). O keeps the bob
            spec = dict(spec, hair="long")
        rig, states, ctx = build_person(dict(spec, family=fam))
        P = make_people_actions(rig, ctx)
        if bpy.data.objects.get("SkirtPanel"):
            # v0.34 bench: the cloth across the lap shows only seated on a bench or the ground's edge (lower "sit", "sit_low")
            for _n, _m in P.meta.items():
                if _m["lower"] not in ("sit", "sit_low"):
                    P.hides.setdefault(_n, []).append("SkirtPanel")
        if bpy.data.objects.get("SkirtSeat"):
            # v0.47 (TPDB_SEAT47): a skirt is the wrap of the thighs in the seated postures and the bell in the rest
            for _n, _m in P.meta.items():
                # (the lobes over the thighs lie inside the wrap and are not needed with it)
                P.hides.setdefault(_n, []).extend(["Skirt", "SkirtLap"] if _m["lower"] in SEATED47 else ["SkirtSeat", "SkirtSeatLid"])
        if bpy.data.objects.get("SkirtKnee"):
            # v0.89 (TPDB_SKIRT89): the dress over a bent knee in KNEE89, the bell in the rest; the form under it is never drawn
            for _n in P.meta:
                P.hides.setdefault(_n, []).extend(["KneeForm"] + (["Skirt", "SkirtLap"] if _n in KNEE89 else ["SkirtKnee"]))
        if getattr(ctx, "sit55", None):
            # v0.55 (TPDB_SEAT55): the seated lower body in the seated postures, the standing one in the rest
            for _n, _m in P.meta.items():
                P.hides.setdefault(_n, []).extend(ctx.std55 if _m["lower"] in SEATED55 else ctx.sit55)
        if getattr(ctx, "gnd56", None):
            # v0.56 (people.SKIRT56): sitting on the ground, a skirt is the seated postures' sheet over the standing legs
            for _n, _m in P.meta.items():
                _h = P.hides.setdefault(_n, [])
                if _m["lower"] in SEATED56G:
                    _h[:] = [_x for _x in _h if _x not in ctx.gnd56["show"]] + ctx.gnd56["hide"]
                else:
                    _h.extend(ctx.gnd56["only"])
        poses = {}
        props = []
        hideable = set()
        for name, meta in P.meta.items():
            shown = P.props.get(name, [])
            props += shown
            parts = sorted(n[len(f"PROP_{name}_"):] for n in shown)
            hide = sorted(set(P.hides.get(name, [])))
            hideable |= set(hide)
            poses[name] = {"action": name, "frame": 1, "show": shown, "hide": hide, "props": parts, "airborne": bool(meta.get("airborne"))}
            if name + "__p" in bpy.data.actions:
                poses[name]["action_profile"] = name + "__p"
            if getattr(P, "profile_face", {}).get(name):
                poses[name]["profile_face"] = True      # v0.48 (face.PROF48)
            catalog["actions"][name] = {"lower": meta["lower"], "upper": meta["upper"], "description": meta["description"],
                                        "tags": meta["tags"], "props": parts,
                                        "prop_anchors": sorted(set(P.anchors.get(name, [])))}
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, fam + ".blend"))
        write_config(out_dir, fam, "person", spec["labels"], poses, list(PEOPLE_EXPRESSIONS), states, PERSON_AFFORDANCES, props,
                     extra={"hideable_objects": sorted(hideable),
                            # v0.48 (face.PROF48): the face of a side view whose pose has the side view's twin
                            **({"expression_states_profile": ctx.states_profile} if getattr(ctx, "states_profile", None) else {})})
        catalog["families"][fam] = {"class": "person", "kind": spec["age"], "labels": spec["labels"],
                                    "wardrobe": {k: spec.get(k) for k in ("top", "bottom", "hair", "hat", "facial_hair", "glasses")},
                                    "poses": list(poses), "expressions": list(PEOPLE_EXPRESSIONS)}
        miss = {a: m for a, m in P.misses.items()}
        print("built", fam, len(poses), "actions", len(props), "props", ("reach misses: " + json.dumps(miss)) if miss else "")
    for fam, spec in QUADRUPEDS.items():
        if only and fam not in only:
            continue
        reset_scene()
        rig, states, names = build_quadruped(spec)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, fam + ".blend"))
        pp = getattr(rig, "pose_props", {})        # v0.47: a quadruped's pose may hold a thing of its own (the reading dog's paper)
        poses = {p: {"action": p, "frame": 1, "show": sorted(pp.get(p, [])), "airborne": False} for p in names}
        ph = getattr(rig, "pose_hides", {})        # v0.47: and may hide a part of the standing animal (the collar, redrawn for the upright neck)
        for p in names:
            if ph.get(p):
                poses[p]["hide"] = sorted(ph[p])
        exprs = list(states)
        write_config(out_dir, fam, "animal", spec["labels"], poses, exprs, states, QUAD_AFFORDANCES[spec["kind"]],
                     sorted(n for v in pp.values() for n in v),
                     extra={"hideable_objects": sorted({n for v in ph.values() for n in v})} if ph else None)
        catalog["families"][fam] = {"class": "animal", "kind": spec["kind"], "labels": spec["labels"], "poses": names, "expressions": exprs}
        print("built", fam, len(names), "poses")
    for fam, spec in BIRDS.items():
        if only and fam not in only:
            continue
        reset_scene()
        rig, states, names = build_bird(spec)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, fam + ".blend"))
        poses = {p: {"action": p, "frame": 1, "show": [], "airborne": p == "fly"} for p in names}
        exprs = list(states)
        write_config(out_dir, fam, "animal", spec["labels"], poses, exprs, states, ["perch", "fly", "peck", "sing", "swim"])
        catalog["families"][fam] = {"class": "animal", "kind": spec["kind"], "labels": spec["labels"], "poses": names, "expressions": exprs}
        print("built", fam, len(names), "poses")
    json.dump(catalog, open(cat_path, "w"), indent=1)
    built = [f for f in PEOPLE if not only or f in only]
    if HAND88 == "B" and built:
        put_hands(out_dir, out_dir, built)
        from fit_cast import fit_catalog
        fit_catalog(out_dir, out_dir)


if __name__ == "__main__" and sys.argv[1:2] == ["--hands"]:
    put_hands(sys.argv[2], sys.argv[3], sys.argv[4:] or None)
elif __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out4", sys.argv[2:] or None)
