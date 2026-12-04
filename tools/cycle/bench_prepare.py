"""(v0.61's own script: its rows, arms and paths are written in. Edit them.)
bench_prepare.py : v0.61's whole-picture bench (vision/isolation_v061/bench). v0.60's pictures in up to three arms:
  O  as v0.60 screened them (scenes, probes): the screen's own reading (arm S, printed by bench_tally.py) stands beside these;
  B  built again on the record's own plan with the trial cast and v0.61's drawings of the scene (tools/cycle/bench_build.py B);
  C  the alternatives, for the rows that have one (bench_build.py C).
Six stuck-ball pictures are new, on the same seeds in both arms (bench/ball_O, bench/ball_B). Twenty-four readers of eight pictures, one of
each of eight rows: eight readings and eight readers an arm where a row has three arms, twelve and twelve where it has two. The arms are
balanced within each row and crossed between the rows (a seeded search for the least dependence). The arms of a row hold the same pictures.
No reader has a scene twice. Writes the blind pictures under shuffled numbers, the map outside the folder
(tpdb_work/v061/maps/bench_map.json) and one prompt a reader: the screen's own reader prompt."""
import collections, json, os, random, shutil
ROOT = "E:/Cognitive_Test_Scene_Creator"
os.chdir(ROOT)
OUT, MAP, PR, W = "vision/isolation_v061/bench", "tpdb_work/v061/maps/bench_map.json", "tpdb_work/v061/bench_prompts", "tpdb_work/v061/bench/"
km = json.load(open("vision/v060/key_map.json"))
N_READERS = 24
# row: [v0.59's pictures (numbers of its screen), arms, pictures a reader]
BALL = ["T3_garden_s61000", "T3_garden_s63000", "T3_park_s61000", "T3_park_s64000", "T3_street_s61000", "T3_street_s62000"]
ROWS = collections.OrderedDict([
    ("heavy", [[129, 34, 60, 89, 97], "OBC", 1]),
    ("swing", [[43, 51, 59, 78], "OBC", 1]),
    ("duck", [[9, 138, 56, 67, 92, 124, 70, 75], "OBC", 1]),
    ("jump", [[120, 88, 94, 98], "OB", 1]),
    ("tap", [[38, 74, 84, 109], "OB", 1]),
    ("thief", [[20, 50, 90, 131], "OB", 1]),
    ("ball", [[128] + BALL, "OB", 1]),
    ("mends", [[12, 31, 44, 121, 1, 11, 46, 29, 23, 55, 71, 79], "OB", 1]),
])
import sys
for row, v in ROWS.items():   # a picture that failed in an arm is left out of its row
    for p in list(v[0]):
        n = p if isinstance(p, str) else km["pic_%02d" % p]
        for a in v[1][1:]:
            if not os.path.exists(f"{W}{'ball' if isinstance(p, str) else 'sc'}_{a}/{n}.png"):
                print("left out:", row, p, n, a); v[0].remove(p); break
# the arm of reader i in each row: balanced in the row, the rows crossed as evenly as a seeded search finds
best = None
for seed in range(4000):
    r_ = random.Random(seed); d = {}
    for row, (pics, arms, k) in ROWS.items():
        x = [arms[i % len(arms)] for i in range(N_READERS)]; r_.shuffle(x); d[row] = x
    s = 0
    rr = list(ROWS)
    for i1 in range(len(rr)):
        for i2 in range(i1):
            c = collections.Counter(zip(d[rr[i1]], d[rr[i2]])); m1, m2 = len(ROWS[rr[i1]][1]), len(ROWS[rr[i2]][1])
            e = N_READERS / (m1 * m2)
            s += sum((c[(u, v)] - e) ** 2 / e for u in ROWS[rr[i1]][1] for v in ROWS[rr[i2]][1])
    if best is None or s < best[0]:
        best = (s, seed, d)
ARM = best[2]
print("arms: search's best chi-square sum %.1f (seed %d)" % best[:2])
allp = [p for v in ROWS.values() for p in v[0]]
assert len(allp) == len(set(allp)), "a picture serves one row"


def name(p):
    return p if isinstance(p, str) else km["pic_%02d" % p]


def src(n, arm):
    if n in BALL:
        return f"{W}ball_{arm}/{n}.png"
    if arm == "O":
        return next(f"{d}/{n}.png" for d in ("scenes", "probes") if os.path.exists(f"{d}/{n}.png"))
    return f"{W}sc_{arm}/{n}.png"


readers = [[] for _ in range(N_READERS)]
for row, (pics, arms, k) in ROWS.items():
    for ai, arm in enumerate(arms):
        mine = [i for i in range(N_READERS) if ARM[row][i] == arm]
        assert abs(len(mine) - N_READERS / len(arms)) < 1, (row, arm, len(mine))
        for j, i in enumerate(mine):
            for t in range(k):
                p = pics[(k * j + t) % len(pics)]
                readers[i].append((name(p), arm, row, p))
out_rows = []
for i, r in enumerate(readers, 1):
    assert len(r) == 8 and len({x[0].replace('_iso', '') for x in r}) == 8, (i, r)
    for n, arm, row, p in r:
        s = src(n, arm)
        assert os.path.exists(s), s
        out_rows.append({"name": n, "pick": "" if isinstance(p, str) else "pic_%02d" % p, "arm": arm, "reader": i, "src": s, "rows": [row]})
rng = random.Random(6161)
rng.shuffle(out_rows)
if os.path.exists(OUT + "/blind"):
    raise SystemExit("blind folder exists: " + OUT)
os.makedirs(OUT + "/blind")
for k, r in enumerate(out_rows, 1):
    r["pic"] = "pic_%03d" % k
    shutil.copyfile(r["src"], f"{OUT}/blind/{r['pic']}.png")
os.makedirs(os.path.dirname(MAP), exist_ok=True)
json.dump(out_rows, open(MAP, "w"), indent=1)
tpl = open("tools/cycle/prompts/reader_template.txt", encoding="utf-8").read().replace("/home/claude/tpdb", ROOT)
head, rest = tpl.split("Images (open each with the Read tool):\n", 1)
tail = rest[rest.index("For each picture"):]
os.makedirs(PR, exist_ok=True)
for rd in range(1, N_READERS + 1):
    mine = sorted(r["pic"] for r in out_rows if r["reader"] == rd)
    sz = len(mine)
    h = head.replace("Look at 7 cartoon", f"Look at {sz} cartoon").replace("only the 7 image", f"only the {sz} image")
    t = tail.replace(f"{ROOT}/vision/v09/desc_pic_NN.md", f"{ROOT}/{OUT}/desc_pic_NNN.md").replace("just the 7 file", f"just the {sz} file") \
        .replace("(NN = the picture number)", "(NNN = the picture number, as in the image's name)")
    assert "/v09/" not in t and (sz == 7 or " 7 " not in h + t)
    open(f"{PR}/reader_{rd}.txt", "w", encoding="utf-8", newline="\n").write(
        h + "Images (open each with the Read tool):\n" + "\n".join(f"{ROOT}/{OUT}/blind/{p}.png" for p in mine) + "\n\n" + t)
print(len(set(r["name"] for r in out_rows)), "scenes;", len(out_rows), "readings", dict(collections.Counter(r["arm"] for r in out_rows)), "by", N_READERS, "readers")
print("by row and arm:", {row: dict(collections.Counter(r["arm"] for r in out_rows if row in r["rows"])) for row in ROWS})
print("readers by row and arm:", {row: dict(collections.Counter(a for (rd, a) in {(r["reader"], r["arm"]) for r in out_rows if row in r["rows"]})) for row in ROWS})
print("readings a picture and arm:", dict(collections.Counter(collections.Counter((r["name"], r["arm"]) for r in out_rows).values())))
