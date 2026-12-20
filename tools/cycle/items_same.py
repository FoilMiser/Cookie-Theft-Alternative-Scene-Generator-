"""items_same.py OLD_SCENES NEW_SCENES : the scored items of every picture that both folders hold, old beside new: type and text,
in order. A cast drawn again can tip the planner's choice of scored setting things (finalize picks them to land the content band's
centre from each item's measured size), so a carried picture can keep its plan, its cast and its places and still ask other things.
carry_over.py does not look at the items; run this after it and say every picture it prints. Reads only."""
import glob, io, json, os, sys
old, new = sys.argv[1], sys.argv[2]
names = sorted(os.path.basename(p)[:-5] for p in glob.glob(new + "/T*.json") if os.path.exists(os.path.join(old, os.path.basename(p))))
same = 0; differ = []
for n in names:
    a = json.load(io.open(os.path.join(old, n + ".json"), encoding="utf-8"))["items"]
    b = json.load(io.open(os.path.join(new, n + ".json"), encoding="utf-8"))["items"]
    ta = [(i["type"], i["text"]) for i in a]; tb = [(i["type"], i["text"]) for i in b]
    if ta == tb:
        same += 1; continue
    differ.append(n)
    print("ITEMS DIFFER", n, "| old", len(ta), "new", len(tb))
    for x in ta:
        if x not in tb: print("   only old:", x[0], "|", x[1])
    for x in tb:
        if x not in ta: print("   only new:", x[0], "|", x[1])
    if sorted(ta) == sorted(tb): print("   the same items in another order")
print("pictures in both %d | items the same %d | differ %d %s" % (len(names), same, len(differ), differ))
