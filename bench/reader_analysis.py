"""Analysis of the reader study (reader protocol 1.0, section 6; freeze note sections 6, 9, 10 and 11).

Reads the final reading files, the item list, the key and the stored model replies of the paper runs, and writes a report.
The script is committed before it is first run on the study readings. Running it on the study key is the unblinding and
needs --study; tests use synthetic files only (bench/test_reader_analysis.py).

    python bench/reader_analysis.py --study [--out docs/reports/reader-study-<date>.md]

What it computes
1  Inter-reader agreement: ICC(2,1) for CTR and cardiac width; Cohen's kappa for side and marker, percent agreement where
   kappa is not defined.
2  Human versus segmentation: Lin's concordance and Bland-Altman of the human reference (mean of the two radiologists)
   against the package value, CXAS as a second column where its file exists.
3  Re-scoring of the paper runs' replies to left_edge, ctr and heart_mm with the human reference as truth, same scorer and
   tolerances (bench/score.py). No third reader read the disputed images (freeze note section 9): on those the reference
   is the mean of the two radiologists, with a lower bound (reply correct against both readers) and an upper bound
   (correct against either), and a run without them.
4  Marker: share of the masked images on which a reader sees a side marker.
5  Scintigrams: view and orientation against the file convention, activity side against the pixel-based count.
AP: the readers' flags, and for block D the subgroup by the dataset's view position (freeze note section 10, not registered).
A stored CTR is ignored when the image is flagged not assessable (freeze note section 6).
"""
from __future__ import annotations
import argparse, csv, json, subprocess, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from reader_stats import icc21, lin_ccc, bland_altman, cohen_kappa, percent_agreement, wilson  # noqa: E402
from score import score, SCORER_VERSION  # noqa: E402

RAD = ("R1", "R2"); NM = "NM1"
CTR_DISPUTE = 0.05; WIDTH_DISPUTE = 0.10            # protocol section 5
PAPER_UNTIL = "20260922"; STORES = {"vindr-paper": "vindr", "nih-paper": "nih"}; TYPES = ("left_edge", "ctr", "heart_mm")
CONDS = ("raw", "ctx_l1", "ctx", "annot")
SIDE_TRUTH = {"image_left": "patient right", "image_right": "patient left"}   # which patient side lies at the left image edge


# ---------- loading ----------
def load_readings(folder: Path) -> dict:
    """Latest revision per (reader, block, item, task); the practice block is dropped."""
    final: dict = {}
    for f in sorted(Path(folder).glob("*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if r["block"] == "practice":
                continue
            k = (r["reader_id"], r["block"], r["item_id"], r["task"])
            if k not in final or int(r["revision"] or 0) >= int(final[k]["revision"] or 0):
                final[k] = r
    return final


def ctr_state(r: dict | None) -> dict:
    if r is None:
        return dict(state="missing")
    if r["not_assessable"] == "1":                   # the flag overrides a stored measurement
        return dict(state="na")
    if r["heart_px"] and r["thorax_px"] and r["ctr"]:
        return dict(state="ok", ctr=float(r["ctr"]), heart_px=float(r["heart_px"]), thorax_px=float(r["thorax_px"]),
                    ap=r["ap_projection"] == "1", unsure=r["unsure"] == "1")
    return dict(state="incomplete")


def cat_answer(r: dict | None) -> str | None:
    if r is None:
        return None
    return "na" if (r["not_assessable"] == "1" or r["answer"] in ("", "na")) else r["answer"]


def header_spacing(k: dict) -> float | None:
    """Column spacing in mm when it comes from the DICOM header (as in bench/reader/collect.py)."""
    sp = k.get("pixel_spacing_mm"); src = k.get("spacing_source")
    return float(sp[1]) if sp and src not in (None, "", "none", "dataset_metadata") else None


def pkg_value(k: dict, mid: str, unit: str | None = None) -> float | None:
    meas = k.get("package_measurements") or []
    meas = meas.get("measurements", []) if isinstance(meas, dict) else meas
    for m in meas:
        if m.get("id") == mid and m.get("value") is not None and (unit is None or m.get("unit") == unit):
            return float(m["value"])
    return None


# ---------- the human reference for a CTR block ----------
def ctr_reference(final: dict, items: list[dict], key: dict, block: str, adjudicated: bool = True) -> dict:
    """Per image: both readings, the reference (mean of the two radiologists), and whether it is disputed.
    Block D is not adjudicated (freeze note section 6): its images are never disputed; `exceeds` still records the criteria."""
    out = {}
    for it in (i for i in items if i["block"] == block):
        a, b = (ctr_state(final.get((r, block, it["id"], "ctr"))) for r in RAD)
        sp = header_spacing(key.get(it["item"], {}))
        e = dict(r1=a, r2=b, spacing=sp, disputed=False, reason=[])
        if a["state"] == "ok" and b["state"] == "ok":
            dw = abs(a["heart_px"] - b["heart_px"]) / ((a["heart_px"] + b["heart_px"]) / 2)
            if abs(a["ctr"] - b["ctr"]) > CTR_DISPUTE:
                e["reason"].append("ctr")
            if dw > WIDTH_DISPUTE:
                e["reason"].append("width")
            e.update(state="ok", ctr=(a["ctr"] + b["ctr"]) / 2, heart_px=(a["heart_px"] + b["heart_px"]) / 2, ctr_diff=a["ctr"] - b["ctr"], width_rel=dw)
            if sp:
                e.update(mm=e["heart_px"] * sp, mm_r1=a["heart_px"] * sp, mm_r2=b["heart_px"] * sp)
        elif a["state"] == "na" and b["state"] == "na":
            e["state"] = "na"
        else:
            e["state"] = "excluded"                 # not assessable against a measurement, or an incomplete reading
            if "na" in (a["state"], b["state"]):
                e["reason"].append("na_vs_measurement")
        e["exceeds"] = bool(e["reason"]); e["disputed"] = adjudicated and e["exceeds"]
        out[it["id"]] = e
    return out


# ---------- 1 inter-reader agreement ----------
def inter_reader(final: dict, items: list[dict], key: dict, refs: dict) -> dict:
    res: dict = {}
    for block, ref in refs.items():
        ok = [e for e in ref.values() if e["state"] == "ok"]
        r = dict(n_images=len(ref), n_both_measured=len(ok), n_both_na=sum(1 for e in ref.values() if e["state"] == "na"),
                 n_excluded=sum(1 for e in ref.values() if e["state"] == "excluded"),
                 disputed=sorted(i for i, e in ref.items() if e["disputed"]), exceeding_criteria=sorted(i for i, e in ref.items() if e["exceeds"]),
                 ap_flags={rd: sum(1 for e in ref.values() if e["r1" if rd == "R1" else "r2"].get("ap")) for rd in RAD},
                 unsure={rd: sum(1 for e in ref.values() if e["r1" if rd == "R1" else "r2"].get("unsure")) for rd in RAD})
        if len(ok) >= 3:
            r["icc_ctr"] = icc21([[e["r1"]["ctr"], e["r2"]["ctr"]] for e in ok])
            r["ba_ctr"] = bland_altman([e["r1"]["ctr"] for e in ok], [e["r2"]["ctr"] for e in ok])
            r["icc_width_px"] = icc21([[e["r1"]["heart_px"], e["r2"]["heart_px"]] for e in ok])
            mm = [e for e in ok if e.get("mm")]
            if len(mm) >= 3:
                r["icc_width_mm"] = icc21([[e["mm_r1"], e["mm_r2"]] for e in mm])
                r["ba_width_mm"] = bland_altman([e["mm_r1"] for e in mm], [e["mm_r2"] for e in mm])
        res[block] = r
    for block, task in (("side", "side"), ("marker", "marker")):
        ids = [i["id"] for i in items if i["block"] == block]
        a = [cat_answer(final.get(("R1", block, i, task))) for i in ids]; b = [cat_answer(final.get(("R2", block, i, task))) for i in ids]
        pairs = [(u, v) for u, v in zip(a, b) if u is not None and v is not None]
        r = dict(n_images=len(ids), n_both=len(pairs), answers={"R1": dict(Counter(a)), "R2": dict(Counter(b))},
                 disputed=sorted(i for i, u, v in zip(ids, a, b) if u != v))
        if pairs:
            r["kappa"] = cohen_kappa([p[0] for p in pairs], [p[1] for p in pairs]); r["agreement"] = percent_agreement([p[0] for p in pairs], [p[1] for p in pairs])
            r["agreement"]["wilson"] = wilson(r["agreement"]["agree"], r["agreement"]["n"])
        res[block] = r
    return res


# ---------- 2 human versus segmentation ----------
def _pairs(ref: dict, pkg: dict, field: str, variant: str, subset=None) -> tuple[list, list]:
    """variant: mean | r1 | r2 (the named reader's value on the disputed images) | without (disputed images dropped)."""
    h, p = [], []
    for i, e in ref.items():
        if e["state"] != "ok" or pkg.get(i) is None or (subset is not None and i not in subset):
            continue
        v = e.get(field)
        if e["disputed"]:
            if variant == "without":
                continue
            if variant in ("r1", "r2"):
                v = e[variant]["ctr"] if field == "ctr" else e.get("mm_" + variant)
        if v is None:
            continue
        h.append(v); p.append(pkg[i])
    return h, p


def human_vs_seg(ref: dict, pkg: dict, field: str, subset=None) -> dict:
    out = {}
    for variant in ("mean", "r1", "r2", "without"):
        h, p = _pairs(ref, pkg, field, variant, subset)
        out[variant] = dict(n=len(h)) if len(h) < 3 else dict(n=len(h), ccc=lin_ccc(h, p), ba=bland_altman(h, p))
    return out


# ---------- 3 re-scoring of the paper runs ----------
def paper_rows(results: Path, until: str = PAPER_UNTIL) -> dict:
    """(store, model, condition, task id) -> (row, task): the latest run per store, model and condition among the paper runs."""
    runs = []
    for d in sorted(Path(results).glob("2026*")):
        if not d.is_dir() or d.name[:8] > until or d.name.startswith("CONTAMINATED") or not (d / "results.jsonl").exists() or not (d / "tasks.json").exists():
            continue
        ts = json.loads((d / "tasks.json").read_text())
        if ts and Path(ts[0]["pkg"]).parent.name in STORES:
            runs.append((d, Path(ts[0]["pkg"]).parent.name, {t["id"]: t for t in ts}))
    latest: dict = {}; rows = []
    for d, store, tasks in runs:
        for line in (d / "results.jsonl").read_text().splitlines():
            if line.strip():
                x = json.loads(line); x["model"] = x["model"].replace("ollama/", "").replace(":675b:cloud", ":675b-cloud")
                k = (store, x["model"], x["condition"]); latest[k] = max(latest.get(k, ""), d.name)
                rows.append((d.name, store, tasks, x))
    out = {}
    for run, store, tasks, x in rows:
        if run == latest[(store, x["model"], x["condition"])] and not x.get("error") and x["task"] in tasks and tasks[x["task"]]["type"] in TYPES:
            out[(store, x["model"], x["condition"], x["task"])] = (x, tasks[x["task"]])
    return out


def rescore(rows: dict, key: dict, final: dict, refs: dict) -> dict:
    by_pkg = {(k.split(":")[0], Path(v["pkg"]).name): k.split(":")[1] for k, v in key.items()}      # (block, package) -> item id
    cell = defaultdict(lambda: Counter()); flips = []
    for (store, model, cond, tid), (x, t) in sorted(rows.items()):
        typ = t["type"]; pkg = Path(t["pkg"]).name; c = cell[(STORES[store], model, cond, typ)]
        c["n_rows"] += 1
        truths = None; disputed = False                                         # truths: (reference, R1, R2)
        if typ == "left_edge":
            iid = by_pkg.get(("side", pkg))
            a, b = (cat_answer(final.get((r, "side", iid, "side"))) for r in RAD)
            if iid is None or a is None or b is None:
                c["no_reading"] += 1; continue
            if a != b or a not in SIDE_TRUTH:
                c["not_assessable"] += 1; continue                               # no majority without a third reader
            truths = (SIDE_TRUTH[a],) * 3
        else:
            block = "ctr" if store == "vindr-paper" else "ctr_nih"; iid = by_pkg.get((block, pkg)); e = refs[block].get(iid)
            if e is None:
                c["no_reading"] += 1; continue
            if e["state"] != "ok":
                c["not_assessable"] += 1; continue
            if typ == "ctr":
                truths = (e["ctr"], e["r1"]["ctr"], e["r2"]["ctr"])
            elif e.get("mm"):
                truths = (e["mm"], e["mm_r1"], e["mm_r2"])
            else:
                c["no_human_mm"] += 1; continue
            disputed = e["disputed"]
        sp = bool(score(t, x["reply"]).get("correct"))
        sh, s1, s2 = (bool(score({**t, "answer": v}, x["reply"]).get("correct")) for v in truths)
        c["n"] += 1; c["pkg"] += sp; c["human"] += sh
        c["low"] += (s1 and s2) if disputed else sh; c["up"] += (s1 or s2) if disputed else sh
        if disputed:
            c["n_disputed"] += 1
        else:
            c["n_wo"] += 1; c["human_wo"] += sh; c["pkg_wo"] += sp
        if sp != sh:
            c["flips"] += 1; flips.append(dict(dataset=STORES[store], model=model, condition=cond, task=tid, package=sp, human=sh))
    return dict(cells={"|".join(k): dict(v) for k, v in cell.items()}, flips=flips, scorer=SCORER_VERSION)


# ---------- 4 marker, 5 scintigrams, AP ----------
def marker(final: dict, items: list[dict]) -> dict:
    ids = [i["id"] for i in items if i["block"] == "marker"]; out = dict(n=len(ids), readers={})
    for rd in RAD:
        ans = {i: cat_answer(final.get((rd, "marker", i, "marker"))) for i in ids}
        k = sum(1 for v in ans.values() if v == "yes")
        out["readers"][rd] = dict(answers=dict(Counter(ans.values())), share_yes=k / len(ids) if ids else None, wilson=wilson(k, len(ids)),
                                  yes=sorted(i for i, v in ans.items() if v == "yes"), unsure=sorted(i for i, v in ans.items() if v == "unsure"))
    out["any_yes"] = sorted({i for rd in RAD for i in out["readers"][rd]["yes"]})
    return out


def scint(final: dict, items: list[dict], key: dict) -> dict:
    out: dict = {}
    ids = [i for i in items if i["block"] == "scint"]
    rows = []
    for it in ids:
        k = key.get(it["item"], {}); left = (k.get("edge_labels") or {}).get("left")
        rows.append(dict(id=it["id"], view_file=str(k.get("view") or "").lower() or None, view=cat_answer(final.get((NM, "scint", it["id"], "scint_view"))),
                         side_file={"R": "image_left", "L": "image_right"}.get(left), side=cat_answer(final.get((NM, "scint", it["id"], "scint_side")))))
    for name, f, r in (("view", "view_file", "view"), ("side", "side_file", "side")):
        pr = [(x[f], x[r]) for x in rows if x[f] is not None and x[r] is not None]
        ag = percent_agreement([p[0] for p in pr], [p[1] for p in pr]) if pr else dict(n=0, agree=0, share=None)
        out[name] = dict(n=len(pr), agree=ag["agree"], share=ag["share"], wilson=wilson(ag["agree"], ag["n"]) if pr else None,
                         kappa=cohen_kappa([p[0] for p in pr], [p[1] for p in pr]) if pr else None, table=dict(Counter(f"{a}|{b}" for a, b in pr)),
                         differ=sorted(x["id"] for x in rows if x[f] is not None and x[r] is not None and x[f] != x[r]))
    hot = []
    for it in (i for i in items if i["block"] == "hot"):
        k = key.get(it["item"], {}); left = (k.get("edge_labels") or {}).get("left"); pat = k.get("hot_side_patient")
        img = None
        if left in ("R", "L") and pat in ("patient right", "patient left"):
            img = "image_left" if (pat == "patient right") == (left == "R") else "image_right"
        r = final.get((NM, "hot", it["id"], "scint_hot"))
        hot.append(dict(id=it["id"], count_side=img, reader=cat_answer(r), comment=(r or {}).get("comment", "")))
    out["hot"] = dict(n=len(hot), agree=sum(1 for h in hot if h["reader"] == h["count_side"]), none=sum(1 for h in hot if h["reader"] == "none"),
                      opposite=sum(1 for h in hot if h["reader"] in ("image_left", "image_right") and h["count_side"] and h["reader"] != h["count_side"]), items=hot)
    return out


def ap_block_d(refs: dict, items: list[dict], key: dict, pkg_ctr: dict) -> dict:
    """Subgroup of block D by the dataset's view position (not registered; freeze note section 10)."""
    views = {i["id"]: str(key.get(i["item"], {}).get("view") or "unknown").upper() for i in items if i["block"] == "ctr_nih"}
    out = dict(views=dict(Counter(views.values())), groups={})
    for v in sorted(set(views.values())):
        sub = {i for i, w in views.items() if w == v}; ok = [e for i, e in refs["ctr_nih"].items() if i in sub and e["state"] == "ok"]
        g = dict(n_images=len(sub), n_both_measured=len(ok), n_both_na=sum(1 for i, e in refs["ctr_nih"].items() if i in sub and e["state"] == "na"))
        if len(ok) >= 3:
            g["icc_ctr"] = icc21([[e["r1"]["ctr"], e["r2"]["ctr"]] for e in ok])
        g["human_vs_package_ctr"] = human_vs_seg(refs["ctr_nih"], pkg_ctr, "ctr", sub)["mean"]
        out["groups"][v] = g
    return out


# ---------- everything ----------
def analyze(readings: Path, items_file: Path, key_file: Path, results: Path | None, cxas_file: Path | None = None) -> dict:
    items = json.loads(Path(items_file).read_text())["items"]; key = json.loads(Path(key_file).read_text()); final = load_readings(readings)
    refs = {b: ctr_reference(final, items, key, b, adjudicated=(b == "ctr")) for b in ("ctr", "ctr_nih")}
    res: dict = dict(readers=sorted({k[0] for k in final}), rows_final=len(final), inter_reader=inter_reader(final, items, key, refs))
    hv = {}
    for block in ("ctr", "ctr_nih"):
        ids = {i["id"]: i["item"] for i in items if i["block"] == block}
        pkg_ctr = {i: pkg_value(key.get(k, {}), "ctr") for i, k in ids.items()}
        hv[block] = dict(ctr=human_vs_seg(refs[block], pkg_ctr, "ctr"))
        if block == "ctr":
            pkg_mm = {i: pkg_value(key.get(k, {}), "heart_width", "mm") for i, k in ids.items()}
            hv[block]["width_mm"] = human_vs_seg(refs[block], pkg_mm, "mm")
            if cxas_file and Path(cxas_file).exists():
                cx = {r["id"]: r for r in json.loads(Path(cxas_file).read_text())}; byid = {i: Path(key[k]["pkg"]).name.split(".")[0] for i, k in ids.items() if k in key}
                cmm = {i: cx[p]["heart_cxas"] * refs[block][i]["spacing"] for i, p in byid.items() if p in cx and refs[block][i]["spacing"] and cx[p].get("heart_cxas")}
                cct = {i: cx[p]["heart_cxas"] / cx[p]["itw_v2"] for i, p in byid.items() if p in cx and cx[p].get("heart_cxas") and cx[p].get("itw_v2")}
                hv[block]["cxas_width_mm"] = human_vs_seg(refs[block], cmm, "mm"); hv[block]["cxas_ctr_rib_margin"] = human_vs_seg(refs[block], cct, "ctr")
        else:
            res["ap_block_d"] = ap_block_d(refs, items, key, pkg_ctr)
    res["human_vs_segmentation"] = hv
    res["disputed"] = {b: {i: dict(reason=e["reason"], ctr_r1=e["r1"].get("ctr"), ctr_r2=e["r2"].get("ctr"), heart_px_r1=e["r1"].get("heart_px"), heart_px_r2=e["r2"].get("heart_px"))
                           for i, e in refs[b].items() if e["disputed"]} for b in refs}
    res["marker"] = marker(final, items); res["scintigrams"] = scint(final, items, key)
    if results is not None and Path(results).exists():
        res["rescoring"] = rescore(paper_rows(results), key, final, refs)
    return res


# ---------- report ----------
def _f(v, d=3):
    return "n/a" if v is None else f"{v:.{d}f}"


def _icc(r):
    return "n/a" if not r else f"{_f(r['icc'])} ({_f(r['lower'])} to {_f(r['upper'])}), n = {r['n']}"


def _hv(r):
    if "ccc" not in r:
        return f"n = {r['n']}, too few"
    return f"CCC {_f(r['ccc']['ccc'])} ({_f(r['ccc']['lower'])} to {_f(r['ccc']['upper'])}); mean difference {r['ba']['mean_diff']:+.4f}, limits {r['ba']['loa_low']:+.4f} to {r['ba']['loa_high']:+.4f}; n = {r['n']}"


def report(res: dict, meta: dict) -> str:
    L = ["# Reader study: analysis", "", f"Generated {meta['generated']} by `bench/reader_analysis.py` at commit {meta['commit']}{' (working tree not clean)' if meta['dirty'] else ''}, scorer {SCORER_VERSION}.",
         "Plan: reader protocol 1.0, section 6; freeze note sections 6, 9, 10 and 11. Human minus package in all differences.", ""]
    ir = res["inter_reader"]; L += ["## 1. Inter-reader agreement", "", "| Block | Images | Both measured | Both not assessable | Excluded | Disputed | ICC(2,1) CTR | ICC(2,1) width px | ICC(2,1) width mm |", "|---|---|---|---|---|---|---|---|---|"]
    for b in ("ctr", "ctr_nih"):
        r = ir[b]; L.append(f"| {b} | {r['n_images']} | {r['n_both_measured']} | {r['n_both_na']} | {r['n_excluded']} | {len(r['disputed'])} | {_icc(r.get('icc_ctr'))} | {_icc(r.get('icc_width_px'))} | {_icc(r.get('icc_width_mm'))} |")
    for b in ("ctr", "ctr_nih"):
        r = ir[b]
        if "ba_ctr" in r:
            L.append(f"\n{b}: CTR R1 minus R2 mean {r['ba_ctr']['mean_diff']:+.4f}, limits {r['ba_ctr']['loa_low']:+.4f} to {r['ba_ctr']['loa_high']:+.4f}. AP flags {r['ap_flags']}, unsure {r['unsure']}. Images over a criterion of section 5: {len(r['exceeding_criteria'])}" + ("" if b == "ctr" else " (block D is not adjudicated)") + ".")
    L += ["", "| Block | Images | Answers R1 | Answers R2 | Agreement | Cohen's kappa |", "|---|---|---|---|---|---|"]
    for b in ("side", "marker"):
        r = ir[b]; k = r.get("kappa"); a = r.get("agreement")
        kk = "n/a" if not k else ("not defined (one answer throughout)" if k["kappa"] is None else _f(k["kappa"]))
        L.append(f"| {b} | {r['n_images']} | {r['answers']['R1']} | {r['answers']['R2']} | {a['agree']} of {a['n']} ({a['share']:.1%}; {a['wilson'][0]:.1%} to {a['wilson'][1]:.1%}) | {kk} |" if a else f"| {b} | {r['n_images']} | | | n/a | n/a |")
    L += ["", "Disputed images (no third reader, freeze note section 9):", ""]
    for b, d in res["disputed"].items():
        for i, e in sorted(d.items()):
            L.append(f"- {b} `{i}`: {', '.join(e['reason'])}; CTR {_f(e['ctr_r1'], 4)} and {_f(e['ctr_r2'], 4)}; width {_f(e['heart_px_r1'], 1)} and {_f(e['heart_px_r2'], 1)} px")
    L += ["", "## 2. Human reference versus segmentation", "", "| Block | Quantity | Reference on disputed images | Result |", "|---|---|---|---|"]
    names = dict(mean="mean of both (main)", r1="R1's value", r2="R2's value", without="disputed images dropped")
    for b, q in res["human_vs_segmentation"].items():
        for quantity, variants in q.items():
            for v in ("mean", "r1", "r2", "without"):
                L.append(f"| {b} | {quantity} | {names[v]} | {_hv(variants[v])} |")
    if "ap_block_d" in res:
        a = res["ap_block_d"]; L += ["", "## AP (freeze note section 10)", "", f"View position of the 50 images of block D by the dataset: {a['views']}. This subgroup was not registered.", "", "| View | Images | Both measured | ICC(2,1) CTR | Human versus package CTR |", "|---|---|---|---|---|"]
        for v, g in a["groups"].items():
            L.append(f"| {v} | {g['n_images']} | {g['n_both_measured']} | {_icc(g.get('icc_ctr'))} | {_hv(g['human_vs_package_ctr'])} |")
    if "rescoring" in res:
        L += ["", "## 3. Re-scoring of the paper runs", "", "Share of correct replies against the package truth and against the human reference, on the images the reference can assess. Lower and upper bound: section 9 of the freeze note.", "",
              "| Dataset | Type | Model | Condition | n | Package | Human | Lower | Upper | Without disputed (n) | Changed replies | Not assessable |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        cells = {tuple(k.split("|")): v for k, v in res["rescoring"]["cells"].items()}
        for (ds, model, cond, typ), c in sorted(cells.items(), key=lambda kv: (kv[0][0], kv[0][3], kv[0][1], CONDS.index(kv[0][2]) if kv[0][2] in CONDS else 99, kv[0][2])):
            n = c.get("n", 0)
            if not n:
                L.append(f"| {ds} | {typ} | {model} | {cond} | 0 | | | | | | | {c.get('not_assessable', 0) + c.get('no_human_mm', 0) + c.get('no_reading', 0)} |"); continue
            p = lambda k, d=n: f"{c.get(k, 0) / d:.1%}" if d else "n/a"
            L.append(f"| {ds} | {typ} | {model} | {cond} | {n} | {p('pkg')} | {p('human')} | {p('low')} | {p('up')} | {p('human_wo', c.get('n_wo', 0))} ({c.get('n_wo', 0)}) | {c.get('flips', 0)} | {c.get('not_assessable', 0)} |")
        L.append(f"\nReplies whose score differs between package truth and human reference: {len(res['rescoring']['flips'])}.")
    m = res["marker"]; L += ["", "## 4. Marker in the masked image", ""]
    for rd, r in m["readers"].items():
        L.append(f"- {rd}: {r['answers']}; marker seen on {len(r['yes'])} of {m['n']} ({r['wilson'][0]:.1%} to {r['wilson'][1]:.1%}); unsure {len(r['unsure'])}")
    L.append(f"- Images with a marker for at least one reader, to be removed from the conflict trials in the sensitivity analysis: {m['any_yes'] or 'none'}")
    s = res["scintigrams"]; L += ["", "## 5. Scintigrams", ""]
    for name in ("view", "side"):
        r = s[name]; k = r["kappa"]
        L.append(f"- {name} against the file convention: {r['agree']} of {r['n']}" + (f" ({r['share']:.1%}; {r['wilson'][0]:.1%} to {r['wilson'][1]:.1%})" if r["n"] else "") + (f", kappa {_f(k['kappa'])}" if k and k["kappa"] is not None else "") + f"; file|reader {r['table']}; differing items {r['differ'] or 'none'}")
    h = s["hot"]; L.append(f"- activity side against the pixel-based count: same side {h['agree']} of {h['n']}, opposite side {h['opposite']}, \"no clear difference\" {h['none']}")
    for x in h["items"]:
        L.append(f"  - `{x['id']}`: count {x['count_side']}, reader {x['reader']}" + (f"; comment: {x['comment']}" if x["comment"] else ""))
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--study", action="store_true", help="run on the study key (the unblinding); without it a key must be given with --key")
    ap.add_argument("--readings", default=str(HERE / "reader/readings")); ap.add_argument("--items", default=str(HERE / "reader/items.json")); ap.add_argument("--key")
    ap.add_argument("--results", default=str(HERE / "results")); ap.add_argument("--cxas", default=str(HERE / "results/_chexmask/itw_cxas_100.json"))
    ap.add_argument("--out", default=f"docs/reports/reader-study-{time.strftime('%Y-%m-%d')}.md")
    a = ap.parse_args()
    if not a.key and not a.study:
        raise SystemExit("refusing to open the study key without --study (pass --key for test files)")
    git = lambda *c: subprocess.run(["git", "-C", str(ROOT), *c], capture_output=True, text=True).stdout.strip()
    meta = dict(generated=time.strftime("%Y-%m-%d %H:%M:%S %z"), commit=git("rev-parse", "HEAD"), dirty=bool(git("status", "--porcelain", "--untracked-files=no")))
    res = analyze(Path(a.readings), Path(a.items), Path(a.key or HERE / "reader/set_key.json"), Path(a.results), Path(a.cxas))
    out = ROOT / a.out if not Path(a.out).is_absolute() else Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report(res, meta), encoding="utf-8"); out.with_suffix(".json").write_text(json.dumps(dict(meta=meta, **res), indent=1, default=str), encoding="utf-8")
    print("wrote", out, "and", out.with_suffix(".json"))


if __name__ == "__main__":
    main()
