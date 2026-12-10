"""deal_check.py [LIMIT] : before the readers start, count for each event how many of its screened pictures one reader holds.

`make_readers.py` deals the pictures in the order their blind names sort as text, so an event's pictures can fall to one reader. In v0.67's
screen one reader held three of the five pictures of one event, read all three the same way, and the event failed the gate on that reader's
two zero marks in pictures that had full marks one test before. Run this after `make_readers.py`. It prints every event of which one reader
holds more than LIMIT of the pictures (default 0.5, and at least two pictures), and the largest share of all. It reads the prompts, the key
map and the records; it changes nothing. What to do with a line it prints is the builder's call: deal again by hand, or say in the record
that the event rests on that reader."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import ROOT, WORK, TAG  # noqa: E402
import collections, glob, json, re

LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
V = os.path.join(ROOT, "vision", "v" + TAG)
km = json.load(open(os.path.join(V, "key_map.json")))
reader = {}
for f in glob.glob(os.path.join(WORK, f"v{TAG}prompts", "reader_*.txt")):
    k = int(re.search(r"reader_(\d+)\.txt$", f).group(1))
    for p in set(re.findall(r"pic_\d+", open(f, encoding="utf-8").read())) - {"pic_NN"}:
        assert p not in reader, ("two readers hold", p)
        reader[p] = k
assert set(reader) == set(km), sorted(set(reader) ^ set(km))[:5]
held = collections.defaultdict(collections.Counter)
for pic, name in km.items():
    f = next(p for p in (os.path.join(ROOT, d, name + ".json") for d in ("scenes", "probes")) if os.path.exists(p))
    for t in {i.get("template") for i in json.load(open(f, encoding="utf-8"))["items"]} - {None, "setting"}:
        held[t][reader[pic]] += 1
rows = []
for t, c in held.items():
    k, n = c.most_common(1)[0]
    rows.append((n / sum(c.values()), n, sum(c.values()), t, k))
rows.sort(reverse=True)
over = [r for r in rows if r[0] > LIMIT and r[1] >= 2]
print(f"{len(km)} pictures, {len(set(reader.values()))} readers, {len(held)} events; one reader holds more than {LIMIT:.0%} of an event's pictures: {len(over)}")
for share, n, tot, t, k in over:
    print(f"  {t}: reader {k} holds {n} of {tot}")
share, n, tot, t, k = rows[0]
print(f"largest share: {t}, reader {k}, {n} of {tot}")
