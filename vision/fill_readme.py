"""Fill tools/cycle/README.template.md with the generated set, counts, the seventy-nine screens and the gate.

    python vision/fill_readme.py
Text that depends on reading the screen (the introduction's result and the screen narrative) lives in
vision/readme_v082_text.json, written after the screen.
"""
import glob
import json
import os

T = open("tools/cycle/README.template.md", encoding="utf-8").read()
TXT = json.load(open("vision/readme_v082_text.json", encoding="utf-8")) if os.path.exists("vision/readme_v082_text.json") else {}
order = {"garden": 0, "park": 1, "street": 2, "playground": 3}


def load(d):
    return [json.load(open(f)) for f in sorted(glob.glob(os.path.join(d, "T*.json")))]


def n_items(k):
    return f"{k} item" + ("" if k == 1 else "s")


recs = load("scenes")
recs.sort(key=lambda r: (r["tier"], order[r["setting"]], bool(r.get("isomorph_of"))))
rows = ["| Scene | Content items | Inference units (contradictions) | Scene load | Content completeness | Inference completeness | Drawn objects | Edge density | Templates |",
        "|---|---|---|---|---|---|---|---|---|"]
for r in recs:
    p = r["predicted"]["theta_0"]
    name = r["name"] + (f" (isomorph of {r['isomorph_of']})" if r.get("isomorph_of") else "")
    inf = "—" if p["inference"] is None else f"{p['inference']:.3f}"
    rows.append(f"| {name} | {r['counts']['content']} | {r['counts']['inference_units']} ({r['counts']['contradictions']}) | {r['scene_load']} | "
                f"{p['content']:.3f} | {inf} | {r['clutter']['objects']} | "
                f"{r['clutter']['edge_density']:.3f} | {', '.join(t['id'].replace('_', ' ') for t in r['templates'])} |")
main = [r for r in recs if not r.get("isomorph_of")]
intier = sum(1 for r in recs if r["in_tier"])
T = T.replace("__SCENES_TABLE__", f"{len(main)} showcase pictures (one per setting and tier) and {len(recs) - len(main)} isomorphs. "
              f"{intier} of {len(recs)} meet every row of their tier's band and every placement and legibility rule.\n\n" + "\n".join(rows))
isos = [r for r in recs if r.get("isomorph_of")]
if isos:
    dc = max(r["isomorph_check"]["content_diff"] for r in isos)
    di = max(r["isomorph_check"]["inference_diff"] for r in isos)
    T = T.replace("__ISO_TEXT__", f"Isomorph pairs differ by at most {dc:.3f} in content and {di:.3f} in inference completeness, with identical item signatures.")
else:
    T = T.replace("__ISO_TEXT__", "")
C = json.load(open("combos.json"))
C = list(C.values()) if isinstance(C, dict) else C
crow = ["| Setting | Tier | Structures | Signatures | Largest isomorph pool | Scenes (order of magnitude) |", "|---|---|---|---|---|---|"]
for c in sorted(C, key=lambda c: (order[c["setting"]], c["tier"])):
    crow.append(f"| {c['setting']} | {c['tier']} | {c['structures']:,} | {c['signatures']} | {c['largest_isomorph_pool']:,} | 10^{c['log10_scenes']} |")
tot = sum(c["structures"] for c in C)
T = T.replace("__COMBOS_TABLE__", "\n".join(crow) + f"\n\nIn all {tot:,} structures over four settings. Structures are template sets that fit a tier's plan and can reach its content band, counted before placement.")
T = T.replace("__GALLERY_N__", str(len(glob.glob("assets/cast/gallery082/*.json"))))

# ------------------------------------------------------------------ the seventy-nine screens and the gate
S = json.load(open("vision/screen_summary.json"))
vs = [("v04", "v0.4"), ("v05", "v0.5"), ("v06", "v0.6"), ("v07", "v0.7"), ("v08", "v0.8"), ("v09", "v0.9"), ("v010", "v0.10"), ("v011", "v0.11"), ("v012", "v0.12"), ("v013", "v0.13"), ("v014", "v0.14"), ("v015", "v0.15"), ("v016", "v0.16"), ("v017", "v0.17"), ("v018", "v0.18"), ("v019", "v0.19"), ("v020", "v0.20"), ("v021", "v0.21"), ("v022", "v0.22"), ("v023", "v0.23"), ("v024", "v0.24"), ("v025", "v0.25"), ("v026", "v0.26"), ("v027", "v0.27"), ("v028", "v0.28"), ("v029", "v0.29"), ("v030", "v0.30"), ("v031", "v0.31"), ("v032", "v0.32"), ("v033", "v0.33"), ("v034", "v0.34"), ("v035", "v0.35"), ("v036", "v0.36"), ("v037", "v0.37"), ("v038", "v0.38"), ("v039", "v0.39"), ("v040", "v0.40"), ("v041", "v0.41"), ("v042", "v0.42"), ("v043", "v0.43"), ("v044", "v0.44"), ("v045", "v0.45"), ("v046", "v0.46"), ("v047", "v0.47"), ("v048", "v0.48"), ("v049", "v0.49"), ("v050", "v0.50"), ("v051", "v0.51"), ("v052", "v0.52"), ("v053", "v0.53"), ("v054", "v0.54"), ("v055", "v0.55"), ("v056", "v0.56"), ("v057", "v0.57"), ("v058", "v0.58"), ("v059", "v0.59"), ("v060", "v0.60"), ("v061", "v0.61"), ("v062", "v0.62"), ("v063", "v0.63"), ("v064", "v0.64"), ("v065", "v0.65"), ("v066", "v0.66"), ("v067", "v0.67"), ("v068", "v0.68"), ("v069", "v0.69"), ("v070", "v0.70"), ("v071", "v0.71"), ("v072", "v0.72"), ("v073", "v0.73"), ("v074", "v0.74"), ("v075", "v0.75"), ("v076", "v0.76"), ("v077", "v0.77"), ("v078", "v0.78"), ("v079", "v0.79"), ("v080", "v0.80"), ("v081", "v0.81"), ("v082", "v0.82")]
lab = [("entity", "Things"), ("action", "Actions"), ("inference", "Inferences"), ("contradiction", "Contradictions"), ("overall", "All items")]
tr = ["| | " + " | ".join(f"{n} ({S[k]['pictures']} pictures)" for k, n in vs) + " |", "|---" * (len(vs) + 1) + "|"]
for k, l in lab:
    tr.append(f"| {l}, mean score | " + " | ".join(format(S[v]["mean"].get(k, 0), ".2f") for v, _ in vs) + " |")
tr.append("| Items misread | " + " | ".join(f"{S[v]['misreads']} of {S[v]['items']}" for v, _ in vs) + " |")
tr.append("| Oddities per picture, as logged by the scorers | " + " | ".join(f"{S[v]['oddities'] / S[v]['pictures']:.1f}" for v, _ in vs) + " |")
tr.append("| Readers' remarks per picture (recounted in v0.26) | " + " | ".join(f"{S[v]['remarks']:.1f}" if S[v].get("remarks") else "—" for v, _ in vs) + " |")
pr = S["v082"].get("probes", {})
b6, b7 = S["v081"]["by_template"], S["v082"]["by_template"]
REDRAWN = []
red = ["| Template | v0.81 | v0.82 | v0.82 meaning items |", "|---|---|---|---|"]
for t in REDRAWN:
    a, b = b6.get(t), b7.get(t)
    red.append(f"| `{t}` | " + (f"{a['mean']:.2f} ({n_items(a['items'])})" if a else "—") + " | "
               + (f"{b['mean']:.2f} ({n_items(b['items'])})" if b else "not drawn") + " | "
               + ("—" if not b or b["meaning_mean"] is None else f"{b['meaning_mean']:.2f} ({b['meaning_items']})") + " |")
G = json.load(open("vision/v082/gate.json"))
by = {st: sorted(t for t, v in G.items() if v["status"] == st) for st in ("pass", "too_few", "fail")}
g6 = json.load(open("vision/v010/gate.json")) if os.path.exists("vision/v010/gate.json") else {}
g7 = json.load(open("vision/v011/gate.json")) if os.path.exists("vision/v011/gate.json") else {}
g8 = json.load(open("vision/v012/gate.json")) if os.path.exists("vision/v012/gate.json") else {}
g5 = json.load(open("vision/v09/gate.json")) if os.path.exists("vision/v09/gate.json") else {}
g9 = json.load(open("vision/v013/gate.json")) if os.path.exists("vision/v013/gate.json") else {}
gr = json.load(open("vision/v09_retest/gate.json")) if os.path.exists("vision/v09_retest/gate.json") else {}
g10 = json.load(open("vision/v014/gate.json")) if os.path.exists("vision/v014/gate.json") else {}
g11 = json.load(open("vision/v015/gate.json")) if os.path.exists("vision/v015/gate.json") else {}
g12 = json.load(open("vision/v016/gate.json")) if os.path.exists("vision/v016/gate.json") else {}
g13 = json.load(open("vision/v017/gate.json")) if os.path.exists("vision/v017/gate.json") else {}
g14 = json.load(open("vision/v018/gate.json")) if os.path.exists("vision/v018/gate.json") else {}
g15 = json.load(open("vision/v019/gate.json")) if os.path.exists("vision/v019/gate.json") else {}
g16 = json.load(open("vision/v020/gate.json")) if os.path.exists("vision/v020/gate.json") else {}
g17 = json.load(open("vision/v021/gate.json")) if os.path.exists("vision/v021/gate.json") else {}
g18 = json.load(open("vision/v022/gate.json")) if os.path.exists("vision/v022/gate.json") else {}
g19 = json.load(open("vision/v023/gate.json")) if os.path.exists("vision/v023/gate.json") else {}
g20 = json.load(open("vision/v024/gate.json")) if os.path.exists("vision/v024/gate.json") else {}
g21 = json.load(open("vision/v025/gate.json")) if os.path.exists("vision/v025/gate.json") else {}
g22 = json.load(open("vision/v026/gate.json")) if os.path.exists("vision/v026/gate.json") else {}
g23 = json.load(open("vision/v027/gate.json")) if os.path.exists("vision/v027/gate.json") else {}
g24 = json.load(open("vision/v028/gate.json")) if os.path.exists("vision/v028/gate.json") else {}
g25 = json.load(open("vision/v029/gate.json")) if os.path.exists("vision/v029/gate.json") else {}
g26 = json.load(open("vision/v030/gate.json")) if os.path.exists("vision/v030/gate.json") else {}
g27 = json.load(open("vision/v031/gate.json")) if os.path.exists("vision/v031/gate.json") else {}
g28 = json.load(open("vision/v032/gate.json")) if os.path.exists("vision/v032/gate.json") else {}
g29 = json.load(open("vision/v033/gate.json")) if os.path.exists("vision/v033/gate.json") else {}
g30 = json.load(open("vision/v034/gate.json")) if os.path.exists("vision/v034/gate.json") else {}
g31 = json.load(open("vision/v035/gate.json")) if os.path.exists("vision/v035/gate.json") else {}
g32 = json.load(open("vision/v036/gate.json")) if os.path.exists("vision/v036/gate.json") else {}
g33 = json.load(open("vision/v037/gate.json")) if os.path.exists("vision/v037/gate.json") else {}
g34 = json.load(open("vision/v038/gate.json")) if os.path.exists("vision/v038/gate.json") else {}
g35 = json.load(open("vision/v039/gate.json")) if os.path.exists("vision/v039/gate.json") else {}
g36 = json.load(open("vision/v040/gate.json")) if os.path.exists("vision/v040/gate.json") else {}
g37 = json.load(open("vision/v041/gate.json")) if os.path.exists("vision/v041/gate.json") else {}
g38 = json.load(open("vision/v042/gate.json")) if os.path.exists("vision/v042/gate.json") else {}
g39 = json.load(open("vision/v043/gate.json")) if os.path.exists("vision/v043/gate.json") else {}
g40 = json.load(open("vision/v044/gate.json")) if os.path.exists("vision/v044/gate.json") else {}
g41 = json.load(open("vision/v045/gate.json")) if os.path.exists("vision/v045/gate.json") else {}
g42 = json.load(open("vision/v046/gate.json")) if os.path.exists("vision/v046/gate.json") else {}
g43 = json.load(open("vision/v047/gate.json")) if os.path.exists("vision/v047/gate.json") else {}
g44 = json.load(open("vision/v048/gate.json")) if os.path.exists("vision/v048/gate.json") else {}
g45 = json.load(open("vision/v049/gate.json")) if os.path.exists("vision/v049/gate.json") else {}
g46 = json.load(open("vision/v050/gate.json")) if os.path.exists("vision/v050/gate.json") else {}
g47 = json.load(open("vision/v051/gate.json")) if os.path.exists("vision/v051/gate.json") else {}
g48 = json.load(open("vision/v052/gate.json")) if os.path.exists("vision/v052/gate.json") else {}
g49 = json.load(open("vision/v053/gate.json")) if os.path.exists("vision/v053/gate.json") else {}
g50 = json.load(open("vision/v054/gate.json")) if os.path.exists("vision/v054/gate.json") else {}
g51 = json.load(open("vision/v055/gate.json")) if os.path.exists("vision/v055/gate.json") else {}
g52 = json.load(open("vision/v056/gate.json")) if os.path.exists("vision/v056/gate.json") else {}
g53 = json.load(open("vision/v057/gate.json")) if os.path.exists("vision/v057/gate.json") else {}
g54 = json.load(open("vision/v058/gate.json")) if os.path.exists("vision/v058/gate.json") else {}
g55 = json.load(open("vision/v059/gate.json")) if os.path.exists("vision/v059/gate.json") else {}
g56 = json.load(open("vision/v060/gate.json")) if os.path.exists("vision/v060/gate.json") else {}
g57 = json.load(open("vision/v061/gate.json")) if os.path.exists("vision/v061/gate.json") else {}
g58 = json.load(open("vision/v062/gate.json")) if os.path.exists("vision/v062/gate.json") else {}
g59 = json.load(open("vision/v063/gate.json")) if os.path.exists("vision/v063/gate.json") else {}
g60 = json.load(open("vision/v064/gate.json")) if os.path.exists("vision/v064/gate.json") else {}
g61 = json.load(open("vision/v065/gate.json")) if os.path.exists("vision/v065/gate.json") else {}
g62 = json.load(open("vision/v066/gate.json")) if os.path.exists("vision/v066/gate.json") else {}
g63 = json.load(open("vision/v067/gate.json")) if os.path.exists("vision/v067/gate.json") else {}
g64 = json.load(open("vision/v068/gate.json")) if os.path.exists("vision/v068/gate.json") else {}
g65 = json.load(open("vision/v069/gate.json")) if os.path.exists("vision/v069/gate.json") else {}
g66 = json.load(open("vision/v070/gate.json")) if os.path.exists("vision/v070/gate.json") else {}
g67 = json.load(open("vision/v071/gate.json")) if os.path.exists("vision/v071/gate.json") else {}
g68 = json.load(open("vision/v072/gate.json")) if os.path.exists("vision/v072/gate.json") else {}
g69 = json.load(open("vision/v073/gate.json")) if os.path.exists("vision/v073/gate.json") else {}
g70 = json.load(open("vision/v074/gate.json")) if os.path.exists("vision/v074/gate.json") else {}
g71 = json.load(open("vision/v075/gate.json")) if os.path.exists("vision/v075/gate.json") else {}
g72 = json.load(open("vision/v076/gate.json")) if os.path.exists("vision/v076/gate.json") else {}
g73 = json.load(open("vision/v077/gate.json")) if os.path.exists("vision/v077/gate.json") else {}
g74 = json.load(open("vision/v078/gate.json")) if os.path.exists("vision/v078/gate.json") else {}
g75 = json.load(open("vision/v079/gate.json")) if os.path.exists("vision/v079/gate.json") else {}
g76 = json.load(open("vision/v080/gate.json")) if os.path.exists("vision/v080/gate.json") else {}
g77 = json.load(open("vision/v081/gate.json")) if os.path.exists("vision/v081/gate.json") else {}
gl = [f"| Gate outcome | v0.9 | v0.9 retest | v0.10 | v0.11 | v0.12 | v0.13 | v0.14 | v0.15 | v0.16 | v0.17 | v0.18 | v0.19 | v0.20 | v0.21 | v0.22 | v0.23 | v0.24 | v0.25 | v0.26 | v0.27 | v0.28 | v0.29 | v0.30 | v0.31 | v0.32 | v0.33 | v0.34 | v0.35 | v0.36 | v0.37 | v0.38 | v0.39 | v0.40 | v0.41 | v0.42 | v0.43 | v0.44 | v0.45 | v0.46 | v0.47 | v0.48 | v0.49 | v0.50 | v0.51 | v0.52 | v0.53 | v0.54 | v0.55 | v0.56 | v0.57 | v0.58 | v0.59 | v0.60 | v0.61 | v0.62 | v0.63 | v0.64 | v0.65 | v0.66 | v0.67 | v0.68 | v0.69 | v0.70 | v0.71 | v0.72 | v0.73 | v0.74 | v0.75 | v0.76 | v0.77 | v0.78 | v0.79 | v0.80 | v0.81 | v0.82 |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for st, l in (("pass", "Pass (mean at least 0.9, at least two pictures, no misread)"), ("too_few", "Read well, but in fewer than two pictures"), ("fail", "Fail")):
    cnt = lambda g: sum(1 for v in g.values() if v['status'] == st) if g else '—'
    gl.append(f"| {l} | {cnt(g5)} | {cnt(gr)} | {cnt(g6)} | {cnt(g7)} | {cnt(g8)} | {cnt(g9)} | {cnt(g10)} | {cnt(g11)} | {cnt(g12)} | {cnt(g13)} | {cnt(g14)} | {cnt(g15)} | {cnt(g16)} | {cnt(g17)} | {cnt(g18)} | {cnt(g19)} | {cnt(g20)} | {cnt(g21)} | {cnt(g22)} | {cnt(g23)} | {cnt(g24)} | {cnt(g25)} | {cnt(g26)} | {cnt(g27)} | {cnt(g28)} | {cnt(g29)} | {cnt(g30)} | {cnt(g31)} | {cnt(g32)} | {cnt(g33)} | {cnt(g34)} | {cnt(g35)} | {cnt(g36)} | {cnt(g37)} | {cnt(g38)} | {cnt(g39)} | {cnt(g40)} | {cnt(g41)} | {cnt(g42)} | {cnt(g43)} | {cnt(g44)} | {cnt(g45)} | {cnt(g46)} | {cnt(g47)} | {cnt(g48)} | {cnt(g49)} | {cnt(g50)} | {cnt(g51)} | {cnt(g52)} | {cnt(g53)} | {cnt(g54)} | {cnt(g55)} | {cnt(g56)} | {cnt(g57)} | {cnt(g58)} | {cnt(g59)} | {cnt(g60)} | {cnt(g61)} | {cnt(g62)} | {cnt(g63)} | {cnt(g64)} | {cnt(g65)} | {cnt(g66)} | {cnt(g67)} | {cnt(g68)} | {cnt(g69)} | {cnt(g70)} | {cnt(g71)} | {cnt(g72)} | {cnt(g73)} | {cnt(g74)} | {cnt(g75)} | {cnt(g76)} | {cnt(g77)} | {len(by[st])} |")
fails = ["| Template | v0.82 mean | Pictures | Misreads |", "|---|---|---|---|"] + [
    f"| `{t}` | {G[t]['mean']:.2f} ({n_items(G[t]['items'])}) | {G[t]['pictures']} | {G[t]['misreads']} |" for t in sorted(by["fail"] + by["too_few"], key=lambda t: G[t]["mean"])]
probes = load("probes")
sec = ["## The seventy-ninth blind screen", "",
       f"{TXT.get('readers', 'Fresh')} readers, who had never seen the key, described every picture of the set and "
       f"{len(probes)} probe pictures; {TXT.get('scorers', 'two')} separate scorers, each given part of the pictures and the same prompt, marked each "
       "scored item against the key, as in the earlier screens and on v0.81's prompts, word for word but the folder, the count and the pictures dealt (`vision/screen_prompts.md`). "
       f"The headline figures cover the set; the probe pictures count only toward the templates they carry. Every template "
       "appeared in at least five screened pictures (in at least three in v0.10 to v0.71).", "",
       "\n".join(tr), "", TXT.get("screen", ""), "", "No event's drawing changed in this release, and none was tested.", "", TXT.get("redrawn", ""), "",
       "### The legibility gate", "", "\n".join(gl), "", TXT.get("gate", ""), ""]
if len(fails) > 2:
    sec += ["Templates that did not pass (`vision/flaws_v082.md` gives what the readers saw and the next fix):", "", "\n".join(fails), ""]
T = T.replace("__SCREEN_SECTION__", "\n".join(s for s in sec).rstrip())
DESIGN = TXT.get("design", "")
REBUILD = "scenes/" + sorted(r["name"] for r in recs if r["tier"] == 3 and r["setting"] == "park" and not r.get("isomorph_of"))[0] + ".json"
T = T.replace("__INTRO_RESULT__", TXT.get("intro", ""))
T = T.replace("__LIMITS__", open("vision/limits.txt").read().strip())
T = T.replace("__DESIGN_TESTS__", DESIGN)
T = T.replace("__REBUILD_EXAMPLE__", REBUILD)
T = T.replace("__INSPECTION__", TXT.get("inspection", ""))
T = T.replace("__ZIP_MB__", TXT.get("zip_mb", "150"))
T = T.replace("__CALIB_NOTE__", TXT.get("calib", ""))
open("README_v0.82.md", "w", encoding="utf-8", newline="\n").write(T)
print("README_v0.82.md written")
