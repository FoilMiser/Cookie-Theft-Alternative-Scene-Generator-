import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import ROOT, WORK, TAG, PREV  # noqa: E402
import glob, json, os, random, sys
S = WORK
# v0.68 (vision/flaws_v067.md R1 and K7): dealt by the order of the names, one reader held three of an event's five pictures and failed it on
# its own two zeros. With --spread the pictures are dealt again before the prompts are written: each reader keeps the number of pictures it
# would have had, and pictures are swapped between readers (a seeded search) until no reader holds more than two pictures of an event, nor more
# than half of its pictures (one picture of an event that has two or three). An event is a template of a record's scored items, as
# deal_check.py counts them. Without --spread the deal is the old one.
SPREAD = "--spread" in sys.argv
if SPREAD:
    sys.argv.remove("--spread")
# v0.71 (vision/flaws_v070.md, "For the way the test is run"): the same seed deals the same bundles, so a screen of the same pictures reads
# the last screen's bundles again. --seed N (with --spread) starts the swap search from another seed: the same pictures in other bundles.
# 68 is the seed of v0.68 to v0.70 and stays the default, so their deals rebuild; v0.71 used --seed 71.
SEED = 68
for a_ in list(sys.argv):
    if a_.startswith("--seed"):
        SEED = int(a_.split("=", 1)[1]) if "=" in a_ else int(sys.argv[sys.argv.index(a_) + 1])
        if "=" not in a_:
            sys.argv.pop(sys.argv.index(a_) + 1)
        sys.argv.remove(a_)
V = os.path.join(ROOT, "vision", "v" + TAG)
pics = sorted(glob.glob(f"{V}/blind/pic_*.png"))
n = len(pics); k = int(sys.argv[1]) if len(sys.argv) > 1 else 9
sizes = [n // k + (1 if i < n % k else 0) for i in range(k)]
tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prompts", "reader_template.txt")).read().replace("/home/claude/tpdb", ROOT)
head, rest = tpl.split("Images (open each with the Read tool):\n", 1)
tail = rest[rest.index("For each picture"):]
os.makedirs(f"{S}/v{TAG}prompts", exist_ok=True)
deal, i = [], 0
for sz in sizes:
    deal.append(pics[i:i + sz]); i += sz
if SPREAD:
    km = json.load(open(os.path.join(V, "key_map.json")))
    ev = {}
    for pth in pics:
        name = km[os.path.basename(pth)[:-4]]
        f = next(q for q in (os.path.join(ROOT, d, name + ".json") for d in ("scenes", "probes")) if os.path.exists(q))
        ev[pth] = sorted({it.get("template") for it in json.load(open(f, encoding="utf-8"))["items"]} - {None, "setting"})
    tot = {}
    for pth in pics:
        for e in ev[pth]:
            tot[e] = tot.get(e, 0) + 1
    cap = {e: min(2, max(1, n // 2)) for e, n in tot.items()}

    def cost(dl):
        c = 0
        for mine_ in dl:
            h = {}
            for pth in mine_:
                for e in ev[pth]:
                    h[e] = h.get(e, 0) + 1
            c += sum(max(0, n - cap[e]) for e, n in h.items())
        return c
    rng = random.Random(SEED)
    c0 = cost(deal)
    for step in range(200000):
        if c0 == 0:
            break
        a, b = rng.sample(range(len(deal)), 2)
        ia, ib = rng.randrange(len(deal[a])), rng.randrange(len(deal[b]))
        deal[a][ia], deal[b][ib] = deal[b][ib], deal[a][ia]
        c1 = cost(deal)
        if c1 <= c0:
            c0 = c1
        else:
            deal[a][ia], deal[b][ib] = deal[b][ib], deal[a][ia]
    for mine_ in deal:
        mine_.sort()
    print("spread: events over their cap after the search:", c0, "(steps", step, "; seed", SEED, ")")
    assert c0 == 0, "the search did not spread every event"
for r, mine in enumerate(deal, 1):
    sz = len(mine)
    h = head.replace("Look at 7 cartoon", f"Look at {sz} cartoon").replace("only the 7 image", f"only the {sz} image")
    t = tail.replace("/v09/", f"/v{TAG}/").replace("just the 7 file", f"just the {sz} file")
    txt = h + "Images (open each with the Read tool):\n" + "\n".join(mine) + "\n\n" + t
    open(f"{S}/v{TAG}prompts/reader_{r}.txt", "w").write(txt)
    print(r, sz, os.path.basename(mine[0]), os.path.basename(mine[-1]))
