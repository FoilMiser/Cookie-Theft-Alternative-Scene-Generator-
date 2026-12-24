"""Fill tools/cycle/README.template.md with the generated set, counts, the eighty-six screens and the gate.

    python vision/fill_readme.py
Text that depends on reading the screen (the introduction's result and the screen narrative) lives in
vision/readme_v089_text.json, written after the screen.
"""
import glob
import json
import os


def old_gate(path):
    """An earlier screen's gate. From v0.83 git leaves the screens' folders out (vision/RECORDS.md says where they
    are), so stop rather than print an empty column when one is not on this computer."""
    if not os.path.exists(path):
        raise SystemExit(f"{path} is missing: put the test records back first (vision/RECORDS.md)")
    return json.load(open(path))


T = open("tools/cycle/README.template.md", encoding="utf-8").read()
TXT = json.load(open("vision/readme_v089_text.json", encoding="utf-8")) if os.path.exists("vision/readme_v089_text.json") else {}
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
T = T.replace("__GALLERY_N__", str(len(glob.glob("assets/cast/gallery089/*.json"))))

# ------------------------------------------------------------------ the eighty-six screens and the gate
S = json.load(open("vision/screen_summary.json"))
vs = [("v04", "v0.4"), ("v05", "v0.5"), ("v06", "v0.6"), ("v07", "v0.7"), ("v08", "v0.8"), ("v09", "v0.9"), ("v010", "v0.10"), ("v011", "v0.11"), ("v012", "v0.12"), ("v013", "v0.13"), ("v014", "v0.14"), ("v015", "v0.15"), ("v016", "v0.16"), ("v017", "v0.17"), ("v018", "v0.18"), ("v019", "v0.19"), ("v020", "v0.20"), ("v021", "v0.21"), ("v022", "v0.22"), ("v023", "v0.23"), ("v024", "v0.24"), ("v025", "v0.25"), ("v026", "v0.26"), ("v027", "v0.27"), ("v028", "v0.28"), ("v029", "v0.29"), ("v030", "v0.30"), ("v031", "v0.31"), ("v032", "v0.32"), ("v033", "v0.33"), ("v034", "v0.34"), ("v035", "v0.35"), ("v036", "v0.36"), ("v037", "v0.37"), ("v038", "v0.38"), ("v039", "v0.39"), ("v040", "v0.40"), ("v041", "v0.41"), ("v042", "v0.42"), ("v043", "v0.43"), ("v044", "v0.44"), ("v045", "v0.45"), ("v046", "v0.46"), ("v047", "v0.47"), ("v048", "v0.48"), ("v049", "v0.49"), ("v050", "v0.50"), ("v051", "v0.51"), ("v052", "v0.52"), ("v053", "v0.53"), ("v054", "v0.54"), ("v055", "v0.55"), ("v056", "v0.56"), ("v057", "v0.57"), ("v058", "v0.58"), ("v059", "v0.59"), ("v060", "v0.60"), ("v061", "v0.61"), ("v062", "v0.62"), ("v063", "v0.63"), ("v064", "v0.64"), ("v065", "v0.65"), ("v066", "v0.66"), ("v067", "v0.67"), ("v068", "v0.68"), ("v069", "v0.69"), ("v070", "v0.70"), ("v071", "v0.71"), ("v072", "v0.72"), ("v073", "v0.73"), ("v074", "v0.74"), ("v075", "v0.75"), ("v076", "v0.76"), ("v077", "v0.77"), ("v078", "v0.78"), ("v079", "v0.79"), ("v080", "v0.80"), ("v081", "v0.81"), ("v082", "v0.82"), ("v083", "v0.83"), ("v084", "v0.84"), ("v085", "v0.85"), ("v086", "v0.86"), ("v087", "v0.87"), ("v088", "v0.88"), ("v089", "v0.89")]
lab = [("entity", "Things"), ("action", "Actions"), ("inference", "Inferences"), ("contradiction", "Contradictions"), ("overall", "All items")]
tr = ["| | " + " | ".join(f"{n} ({S[k]['pictures']} pictures)" for k, n in vs) + " |", "|---" * (len(vs) + 1) + "|"]
for k, l in lab:
    tr.append(f"| {l}, mean score | " + " | ".join(format(S[v]["mean"].get(k, 0), ".2f") for v, _ in vs) + " |")
tr.append("| Items misread | " + " | ".join(f"{S[v]['misreads']} of {S[v]['items']}" for v, _ in vs) + " |")
tr.append("| Oddities per picture, as logged by the scorers | " + " | ".join(f"{S[v]['oddities'] / S[v]['pictures']:.1f}" for v, _ in vs) + " |")
tr.append("| Readers' remarks per picture (recounted in v0.26) | " + " | ".join(f"{S[v]['remarks']:.1f}" if S[v].get("remarks") else "—" for v, _ in vs) + " |")
pr = S["v089"].get("probes", {})
b6, b7 = S["v088"]["by_template"], S["v089"]["by_template"]
REDRAWN = []
red = ["| Template | v0.88 | v0.89 | v0.89 meaning items |", "|---|---|---|---|"]
for t in REDRAWN:
    a, b = b6.get(t), b7.get(t)
    red.append(f"| `{t}` | " + (f"{a['mean']:.2f} ({n_items(a['items'])})" if a else "—") + " | "
               + (f"{b['mean']:.2f} ({n_items(b['items'])})" if b else "not drawn") + " | "
               + ("—" if not b or b["meaning_mean"] is None else f"{b['meaning_mean']:.2f} ({b['meaning_items']})") + " |")
G = json.load(open("vision/v089/gate.json"))
by = {st: sorted(t for t, v in G.items() if v["status"] == st) for st in ("pass", "too_few", "fail")}
g6 = old_gate("vision/v010/gate.json")
g7 = old_gate("vision/v011/gate.json")
g8 = old_gate("vision/v012/gate.json")
g5 = old_gate("vision/v09/gate.json")
g9 = old_gate("vision/v013/gate.json")
gr = old_gate("vision/v09_retest/gate.json")
g10 = old_gate("vision/v014/gate.json")
g11 = old_gate("vision/v015/gate.json")
g12 = old_gate("vision/v016/gate.json")
g13 = old_gate("vision/v017/gate.json")
g14 = old_gate("vision/v018/gate.json")
g15 = old_gate("vision/v019/gate.json")
g16 = old_gate("vision/v020/gate.json")
g17 = old_gate("vision/v021/gate.json")
g18 = old_gate("vision/v022/gate.json")
g19 = old_gate("vision/v023/gate.json")
g20 = old_gate("vision/v024/gate.json")
g21 = old_gate("vision/v025/gate.json")
g22 = old_gate("vision/v026/gate.json")
g23 = old_gate("vision/v027/gate.json")
g24 = old_gate("vision/v028/gate.json")
g25 = old_gate("vision/v029/gate.json")
g26 = old_gate("vision/v030/gate.json")
g27 = old_gate("vision/v031/gate.json")
g28 = old_gate("vision/v032/gate.json")
g29 = old_gate("vision/v033/gate.json")
g30 = old_gate("vision/v034/gate.json")
g31 = old_gate("vision/v035/gate.json")
g32 = old_gate("vision/v036/gate.json")
g33 = old_gate("vision/v037/gate.json")
g34 = old_gate("vision/v038/gate.json")
g35 = old_gate("vision/v039/gate.json")
g36 = old_gate("vision/v040/gate.json")
g37 = old_gate("vision/v041/gate.json")
g38 = old_gate("vision/v042/gate.json")
g39 = old_gate("vision/v043/gate.json")
g40 = old_gate("vision/v044/gate.json")
g41 = old_gate("vision/v045/gate.json")
g42 = old_gate("vision/v046/gate.json")
g43 = old_gate("vision/v047/gate.json")
g44 = old_gate("vision/v048/gate.json")
g45 = old_gate("vision/v049/gate.json")
g46 = old_gate("vision/v050/gate.json")
g47 = old_gate("vision/v051/gate.json")
g48 = old_gate("vision/v052/gate.json")
g49 = old_gate("vision/v053/gate.json")
g50 = old_gate("vision/v054/gate.json")
g51 = old_gate("vision/v055/gate.json")
g52 = old_gate("vision/v056/gate.json")
g53 = old_gate("vision/v057/gate.json")
g54 = old_gate("vision/v058/gate.json")
g55 = old_gate("vision/v059/gate.json")
g56 = old_gate("vision/v060/gate.json")
g57 = old_gate("vision/v061/gate.json")
g58 = old_gate("vision/v062/gate.json")
g59 = old_gate("vision/v063/gate.json")
g60 = old_gate("vision/v064/gate.json")
g61 = old_gate("vision/v065/gate.json")
g62 = old_gate("vision/v066/gate.json")
g63 = old_gate("vision/v067/gate.json")
g64 = old_gate("vision/v068/gate.json")
g65 = old_gate("vision/v069/gate.json")
g66 = old_gate("vision/v070/gate.json")
g67 = old_gate("vision/v071/gate.json")
g68 = old_gate("vision/v072/gate.json")
g69 = old_gate("vision/v073/gate.json")
g70 = old_gate("vision/v074/gate.json")
g71 = old_gate("vision/v075/gate.json")
g72 = old_gate("vision/v076/gate.json")
g73 = old_gate("vision/v077/gate.json")
g74 = old_gate("vision/v078/gate.json")
g75 = old_gate("vision/v079/gate.json")
g76 = old_gate("vision/v080/gate.json")
g77 = old_gate("vision/v081/gate.json")
g78 = old_gate("vision/v082/gate.json")
g79 = old_gate("vision/v083/gate.json")
g80 = old_gate("vision/v084/gate.json")
g81 = old_gate("vision/v085/gate.json")
g82 = old_gate("vision/v086/gate.json")
g83 = old_gate("vision/v087/gate.json")
g84 = old_gate("vision/v088/gate.json")
gl = [f"| Gate outcome | v0.9 | v0.9 retest | v0.10 | v0.11 | v0.12 | v0.13 | v0.14 | v0.15 | v0.16 | v0.17 | v0.18 | v0.19 | v0.20 | v0.21 | v0.22 | v0.23 | v0.24 | v0.25 | v0.26 | v0.27 | v0.28 | v0.29 | v0.30 | v0.31 | v0.32 | v0.33 | v0.34 | v0.35 | v0.36 | v0.37 | v0.38 | v0.39 | v0.40 | v0.41 | v0.42 | v0.43 | v0.44 | v0.45 | v0.46 | v0.47 | v0.48 | v0.49 | v0.50 | v0.51 | v0.52 | v0.53 | v0.54 | v0.55 | v0.56 | v0.57 | v0.58 | v0.59 | v0.60 | v0.61 | v0.62 | v0.63 | v0.64 | v0.65 | v0.66 | v0.67 | v0.68 | v0.69 | v0.70 | v0.71 | v0.72 | v0.73 | v0.74 | v0.75 | v0.76 | v0.77 | v0.78 | v0.79 | v0.80 | v0.81 | v0.82 | v0.83 | v0.84 | v0.85 | v0.86 | v0.87 | v0.88 | v0.89 |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for st, l in (("pass", "Pass (mean at least 0.9, at least two pictures, no misread)"), ("too_few", "Read well, but in fewer than two pictures"), ("fail", "Fail")):
    cnt = lambda g: sum(1 for v in g.values() if v['status'] == st) if g else '—'
    gl.append(f"| {l} | {cnt(g5)} | {cnt(gr)} | {cnt(g6)} | {cnt(g7)} | {cnt(g8)} | {cnt(g9)} | {cnt(g10)} | {cnt(g11)} | {cnt(g12)} | {cnt(g13)} | {cnt(g14)} | {cnt(g15)} | {cnt(g16)} | {cnt(g17)} | {cnt(g18)} | {cnt(g19)} | {cnt(g20)} | {cnt(g21)} | {cnt(g22)} | {cnt(g23)} | {cnt(g24)} | {cnt(g25)} | {cnt(g26)} | {cnt(g27)} | {cnt(g28)} | {cnt(g29)} | {cnt(g30)} | {cnt(g31)} | {cnt(g32)} | {cnt(g33)} | {cnt(g34)} | {cnt(g35)} | {cnt(g36)} | {cnt(g37)} | {cnt(g38)} | {cnt(g39)} | {cnt(g40)} | {cnt(g41)} | {cnt(g42)} | {cnt(g43)} | {cnt(g44)} | {cnt(g45)} | {cnt(g46)} | {cnt(g47)} | {cnt(g48)} | {cnt(g49)} | {cnt(g50)} | {cnt(g51)} | {cnt(g52)} | {cnt(g53)} | {cnt(g54)} | {cnt(g55)} | {cnt(g56)} | {cnt(g57)} | {cnt(g58)} | {cnt(g59)} | {cnt(g60)} | {cnt(g61)} | {cnt(g62)} | {cnt(g63)} | {cnt(g64)} | {cnt(g65)} | {cnt(g66)} | {cnt(g67)} | {cnt(g68)} | {cnt(g69)} | {cnt(g70)} | {cnt(g71)} | {cnt(g72)} | {cnt(g73)} | {cnt(g74)} | {cnt(g75)} | {cnt(g76)} | {cnt(g77)} | {cnt(g78)} | {cnt(g79)} | {cnt(g80)} | {cnt(g81)} | {cnt(g82)} | {cnt(g83)} | {cnt(g84)} | {len(by[st])} |")
fails = ["| Template | v0.89 mean | Pictures | Misreads |", "|---|---|---|---|"] + [
    f"| `{t}` | {G[t]['mean']:.2f} ({n_items(G[t]['items'])}) | {G[t]['pictures']} | {G[t]['misreads']} |" for t in sorted(by["fail"] + by["too_few"], key=lambda t: G[t]["mean"])]
probes = load("probes")
sec = ["## The eighty-sixth blind screen", "",
       f"{TXT.get('readers', 'Fresh')} readers, who had never seen the key, described every picture of the set and "
       f"{len(probes)} probe pictures; {TXT.get('scorers', 'two')} separate scorers, each given part of the pictures and the same prompt, marked each "
       "scored item against the key, as in the earlier screens and on v0.88's prompts, word for word but the folder, the count and the pictures dealt (`vision/screen_prompts.md`). "
       f"The headline figures cover the set; the probe pictures count only toward the templates they carry. Every template "
       "appeared in at least five screened pictures (in at least three in v0.10 to v0.71).", "",
       "\n".join(tr), "", TXT.get("screen", ""), "", "Four drawings changed in this release, with no drawing test of their own; this screen is their check.", "", TXT.get("redrawn", ""), "",
       "### The legibility gate", "", "\n".join(gl), "", TXT.get("gate", ""), ""]
if len(fails) > 2:
    sec += ["Templates that did not pass (`vision/flaws_v089.md` gives what the readers saw and the next fix):", "", "\n".join(fails), ""]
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
open("README_v0.89.md", "w", encoding="utf-8", newline="\n").write(T)
print("README_v0.89.md written")
