import json,os,collections,re
co=json.load(open("vision/v060/carry_over.json",encoding="utf-8"))
def flat(c):
    return c
print(type(co), list(co.items())[:2] if isinstance(co,dict) else co[:1])
km={r:json.load(open(f"vision/v{r}/key_map.json")) for r in ("057","058","059","060") if os.path.exists(f"vision/v{r}/key_map.json")}
inv={r:{v:k for k,v in m.items()} for r,m in km.items()}
same=[n for n,v in co.items() if (v if isinstance(v,str) else v.get("verdict",""))=="SAME"] if isinstance(co,dict) else []
print("same",len(same))
for r in km:
    s=json.load(open(f"vision/v{r}/scores.json",encoding="utf-8"))
    c=collections.Counter(); L=0; n=0; dd=0;clouds=0; uns=0;odd=0
    for nm in same:
        p=inv[r].get(nm)
        if not p: continue
        n+=1
        for k,i in s[p]["items"].items():
            c[i.get("call")]+=1
            if i["score"]==0: c["zero"]+=1
        odd+=len(s[p].get("unintended",[]))
        f=f"vision/v{r}/desc_{p}.md"
        if os.path.exists(f):
            t=open(f,encoding="utf-8").read(); L+=len(t.split()); dd+=1
            m=re.split(r"(?im)^#*\W*\**unsure",t); 
            if len(m)>1: uns+=len(m[-1].split())
    print(r,"pictures",n,dict(c),"oddities",odd,"words/desc",round(L/max(dd,1)),"unsure words",round(uns/max(dd,1)),dd)
