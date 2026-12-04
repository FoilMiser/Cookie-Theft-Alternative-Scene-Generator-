"""merge_scores.py FOLDER LETTERS : checks every item and score of the scorers' files and joins them into FOLDER/scores.json."""
import json, sys
D=sys.argv[1].rstrip("/")+"/"
L=sys.argv[2]
keys=json.load(open(D+"keys.json",encoding="utf-8"))
out={}
for x in L:
    s=json.load(open(D+f"scores_{x}.json",encoding="utf-8"))
    assert not set(s)&set(out); out.update(s)
def items(v):
    it=v["items"]
    return {i["id"] for i in it} if isinstance(it,list) else set(it)
bad=[]
for p,v in keys.items():
    a=items(v); b=set(out[p]["items"])
    if a!=b: bad.append((p,a^b))
    for k,r in out[p]["items"].items():
        if r["score"] not in (0,0.5,1,"misread"): bad.append((p,k,r["score"]))
        if r.get("call") not in (None,"two","unsure","near"): bad.append((p,k,r["call"]))
print(len(out),sum(len(v["items"]) for v in out.values()),"bad",bad, set(out)^set(keys))
json.dump(out,open(D+"scores.json","w",encoding="utf-8",newline="\n"),indent=1,ensure_ascii=False)
