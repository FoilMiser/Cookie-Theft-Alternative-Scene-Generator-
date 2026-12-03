"""(v0.60's own script: its rows, arms and paths are written in. Edit them.)
bench_prepare.py : v0.60's whole-picture bench (vision/isolation_v060/bench). v0.59's pictures in up to three arms:
  O  as v0.59 screened them (scenes, probes): the screen's own reading (arm S, printed by bench_tally.py) stands beside these;
  B  built again on the record's own plan with the trial cast and v0.60's drawings of the scene (tools/cycle/bench_build.py B);
  C  the alternatives, for the rows that have one (bench_build.py C).
A READER HAS A ROW'S PICTURES IN ONE ARM ONLY, and the arms cross between the rows (ARM_OF). Eighteen readers of eight pictures, two of
each of four rows: twelve readings and six readers an arm where a row has three arms, eighteen and nine where it has two. A picture that
holds two rows' things (21: jump and cat; 109: hose and cat) is given to the cat only. No reader has a scene twice. Writes the blind
pictures under shuffled numbers, the map outside the folder (tpdb_work/v060/maps/bench_map.json) and one prompt a reader: the screen's own
reader prompt. BENCH_ROWS can name the arms of a row (heavy=OBC,hose=OB)."""
import collections, json, os, random, shutil
ROOT = "E:/Cognitive_Test_Scene_Creator"
os.chdir(ROOT)
OUT, MAP, PR, W = "vision/isolation_v060/bench", "tpdb_work/v060/maps/bench_map.json", "tpdb_work/v060/bench_prompts", "tpdb_work/v060/bench/"
km = json.load(open("vision/v059/key_map.json"))
N_READERS = 18
# row: [v0.59's pictures (numbers of its screen), arms, pictures a reader]
ROWS = collections.OrderedDict([
    ("heavy", [[129, 34, 60, 89, 97], "OBC", 2]),
    ("jump", [[120, 88, 94], "OBC", 2]),
    ("cat", [[109, 110, 137, 21], "OB", 2]),
    ("hose", [[38, 74, 84, 99], "OBC", 2]),
])
for kv in os.environ.get("BENCH_ROWS", "").split(","):
    if "=" in kv:
        ROWS[kv.split("=")[0]][1] = kv.split("=")[1]
# the arm of reader i (from 0) in each row, crossed so that no two rows go together
ARM_OF = {"heavy": lambda i, m: i % m, "jump": lambda i, m: (i // 3) % m, "cat": lambda i, m: (i + i // 3) % 3 if m == 3 else (i + i // 6) % 2,
          "hose": lambda i, m: (2 * i + i // 6) % 3 if m == 3 else i // 9}
allp = [p for v in ROWS.values() for p in v[0]]
assert len(allp) == len(set(allp)), "a picture serves one row"


def name(p):
    return km["pic_%02d" % p]


def src(n, arm):
    if arm == "O":
        return next(f"{d}/{n}.png" for d in ("scenes", "probes") if os.path.exists(f"{d}/{n}.png"))
    return f"{W}sc_{arm}/{n}.png"


readers = [[] for _ in range(N_READERS)]
for row, (pics, arms, k) in ROWS.items():
    for ai, arm in enumerate(arms):
        mine = [i for i in range(N_READERS) if ARM_OF[row](i, len(arms)) == ai]
        assert abs(len(mine) - N_READERS / len(arms)) < 1, (row, arm, len(mine))
        for j, i in enumerate(mine):
            for t in range(k):
                p = pics[(k * j + t + ai) % len(pics)]
                readers[i].append((name(p), arm, row, p))
out_rows = []
for i, r in enumerate(readers, 1):
    assert len(r) == 8 and len({x[0] for x in r}) == 8, (i, r)
    for n, arm, row, p in r:
        s = src(n, arm)
        assert os.path.exists(s), s
        out_rows.append({"name": n, "pick": "pic_%02d" % p, "arm": arm, "reader": i, "src": s, "rows": [row]})
rng = random.Random(6060)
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
print(len(set(r["name"] for r in out_rows)), "pictures of v0.59;", len(out_rows), "readings", dict(collections.Counter(r["arm"] for r in out_rows)), "by", N_READERS, "readers")
print("by row and arm:", {row: dict(collections.Counter(r["arm"] for r in out_rows if row in r["rows"])) for row in ROWS})
print("readers by row and arm:", {row: dict(collections.Counter(a for (rd, a) in {(r["reader"], r["arm"]) for r in out_rows if row in r["rows"]})) for row in ROWS})
print("readings a picture and arm:", dict(collections.Counter(collections.Counter((r["name"], r["arm"]) for r in out_rows).values())))
print("arms of the first six readers (heavy, jump, cat, hose):", {i: "".join(next(r["arm"] for r in out_rows if r["reader"] == i and row in r["rows"]) for row in ROWS) for i in range(1, 7)})
