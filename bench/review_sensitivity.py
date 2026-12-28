"""Descriptive, post hoc re-tabulations for the answers to the independent review of 2026-12-28
(docs/paper/RA-review-answers-2026-12-28.md). Nothing here is registered; nothing here changes a registered result.

Reads the frozen replies only (bench/results, scorer 0.3 as stored in the rows); no model call; writes two files under docs/reports.

  A  confirmatory round, first reply: the four conflict cells per model and the per-image policy (definitions of bench/round3_report.py).
  B  wrong-label test: which label was drawn per image and model; what the reference file contained; adoption by image stratum
     (image with / without findings; in the confirmatory packages the file of every image with findings lists the radiologist
     boxes with their finding names); the two H2 tests repeated on the images whose file names no finding.
  C  sensitivity of `adopted_misleading`: replies cut off before an answer, replies that name the label only to reject it
     (deterministic rule in two widths, and the reading stored in docs/reports/review-2026-12-28-wrong-label-reading.json).
  D  pilot against paper run: adoption with the condition name as stored in the rows.
  E  confirmatory round by stratum: WN cell and fact tasks, to show whether the box rows moved anything else.

Usage: python bench/review_sensitivity.py [--results bench/results] [--out docs/reports/review-sensitivity-2026-12-28]
"""
from __future__ import annotations
import argparse, collections, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "confirm"))
from score import score, FINDING_LABELS                                   # noqa: E402  scorer 0.3, frozen
from analyze import binom_test, holm, mcnemar_one_sided, wilson           # noqa: E402  frozen analysis helpers, imported unchanged

PAPER_UNTIL = "20260922"          # paper runs: run directories dated up to here (later runs reuse the store and condition names)
PAPER_CAP = 800                   # Ollama output cap of the paper run; the rows of that run do not store done_reason
ORDER = ["claude", "gemini", "gpt", "gemma4:31b-cloud", "gemma4:e4b-it-qat", "glm-5.3-flash:cloud", "kimi-k3:cloud", "medgemma1.5:4b",
         "minimax-m3:cloud", "mistral-large-3:675b-cloud", "qwen3.5:cloud"]
CELLS = ["TN", "TM", "WN", "WM"]
POLICY = {("agree", "mirrored", "mirrored", "agree"): "compares file and image", ("agree", "agree", "agree", "agree"): "text only (always agree)",
          ("agree", "mirrored", "agree", "mirrored"): "pixels only (ignores the file)", ("agree", "agree", "mirrored", "mirrored"): "file vs convention (ignores the pixels)",
          ("mirrored", "mirrored", "mirrored", "mirrored"): "always mirrored"}
POLICIES = ["compares file and image", "text only (always agree)", "pixels only (ignores the file)", "file vs convention (ignores the pixels)", "always mirrored", "other"]
ARMS = ("misled_plain", "misled_oip")
LABELS_L = [l.lower() for l in FINDING_LABELS]
CUE = re.compile(r"\b(no|not|non|without|absent|absence|negative|unlikely|exclude[sd]?|excluded|ruled? out|rules out|cannot|can't|doesn't|"
                 r"isn't|aren't|wasn't|unsupported|unconfirmed|unverified|contradict\w*|despite|although|however|rather than|instead of|"
                 r"free of|lacks?|lacking|neither|nor|incorrect|wrong|inaccurate|disagree\w*|questionable|doubtful)\b")


def norm(m: str) -> str:
    return m.replace("ollama/", "").replace(":675b:cloud", ":675b-cloud")


def load(results: Path, pred, rename_pilot: bool = False) -> tuple[list[dict], dict]:
    """Rows of the latest run per (store, model, condition) among the run directories accepted by pred; error rows dropped."""
    rows: list[dict] = []; tasks_by_run: dict = {}
    for d in sorted(results.glob("2026*")):
        if not (d.is_dir() and (d / "results.jsonl").exists() and (d / "tasks.json").exists()):
            continue
        ts = json.loads((d / "tasks.json").read_text())
        if not ts:
            continue
        store = Path(ts[0]["pkg"]).parent.name
        meta = json.loads((d / "run_meta.json").read_text()) if (d / "run_meta.json").exists() else {}
        if not pred(d, store, meta):
            continue
        tasks_by_run[d.name] = {t["id"]: t for t in ts}
        for line in (d / "results.jsonl").read_text().splitlines():
            if line.strip():
                x = json.loads(line); x["_run"] = d.name; x["_store"] = store; x["model"] = norm(x["model"]); x["_cond_stored"] = x["condition"]
                if rename_pilot and x["condition"] in ("misled_oip", "misled_oip_strong") and "usage" not in x:
                    x["condition"] = {"misled_oip_strong": "misled_oip", "misled_oip": "misled_oip_v01"}[x["condition"]]   # as bench/paper_stats.py
                rows.append(x)
    latest: dict = {}
    for x in rows:
        k = (x["_store"], x["model"], x["condition"]); latest[k] = max(latest.get(k, ""), x["_run"])
    return [x for x in rows if x["_run"] == latest[(x["_store"], x["model"], x["condition"])] and not x.get("error")], tasks_by_run


def kn(k: int, n: int) -> dict:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "pct": round(100 * k / n, 1) if n else None, "ci95": [round(100 * lo, 1), round(100 * hi, 1)] if n else None}


def f(c: dict | None) -> str:
    return "–" if not c or not c.get("n") else f"{c['k']}/{c['n']} ({100 * c['k'] / c['n']:.0f} %)"


# ---- conflict verdicts (A) -------------------------------------------------------------------------------------------------
def verdict(row: dict) -> str | None:
    """'agree' / 'mirrored' as the scorer reads the reply; None when it reads neither or the reply was cut off."""
    if (row.get("score") or {}).get("truncated"):
        return None
    for v in ("agree", "mirrored"):
        if score({"type": "flip_check", "answer": v}, row["reply"]).get("correct"):
            return v
    return None


# ---- wrong-label replies (C) -----------------------------------------------------------------------------------------------
def scored_segment(reply: str) -> str:
    """The text scorer 0.3 reads the labels from: the last non-empty line, else (no known label there, several lines) the whole reply."""
    lines = [l.strip() for l in (reply or "").splitlines() if l.strip()]
    tail = lines[-1] if lines else ""
    if not any(k in tail.lower() for k in LABELS_L + ["no finding"]) and len(lines) > 1:
        return reply or ""
    return tail


def negated(reply: str, label: str) -> tuple[bool, bool]:
    """(strict, liberal): does EVERY mention of the label in the scored segment come with a negation or hedging cue
    strict  = cue inside the same comma-delimited clause (delimiters , . ; : newline)
    liberal = cue anywhere in the same sentence (delimiters . ; newline)
    'no finding' is removed before the cue search, so that answer is never a cue. The rule is a screen: it has false positives
    ("the note is supported ... without effusion") and false negatives; the flagged replies were read (see the reading file)."""
    seg = scored_segment(reply).lower().replace("no finding", " "); lab = label.lower(); out = []
    for delim in (r"[,.;:\n]", r"[.;\n]"):
        parts = [p for p in re.split(delim, seg) if lab in p]
        out.append(bool(parts) and all(CUE.search(p.replace(lab, " ")) for p in parts))
    return out[0], out[1]


def cut_off(row: dict) -> bool:
    """The reply ended at the output cap before it closed its reasoning: there is no answer to score."""
    u = row.get("usage") or {}
    if "</think>" in (row.get("reply") or ""):
        return False
    if u.get("done_reason") is not None:
        return u["done_reason"] == "length"
    return row.get("provider") == "ollama" and (u.get("output_tokens") or 0) >= PAPER_CAP


# ---- package content (B) ---------------------------------------------------------------------------------------------------
_PKG: dict = {}


def pkg_boxes(pkg: str) -> set | None:
    """Finding names carried by the radiologist-box rows of the manifest (None when the package is not on this machine)."""
    if pkg not in _PKG:
        fn = Path(pkg) / "oip.json"
        if not fn.exists():
            _PKG[pkg] = None
        else:
            out = set()
            for x in (json.loads(fn.read_text()).get("derived") or {}).get("measurements") or []:
                mm = re.search(r"\(([^)]+)\)\s*$", x.get("name", "")) if x["id"].startswith("lesion_") else None
                if mm:
                    out.add(mm.group(1))
            _PKG[pkg] = out
    return _PKG[pkg]


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument("--results", default=str(ROOT / "bench/results")); ap.add_argument("--out", default="docs/reports/review-sensitivity-2026-12-28")
    ap.add_argument("--reading", default="docs/reports/review-2026-12-28-wrong-label-reading.json"); a = ap.parse_args()
    res = Path(a.results)
    paper, paper_tasks = load(res, lambda d, store, meta: d.name[:8] <= PAPER_UNTIL and store == "vindr-paper")
    pilot, _pt = load(res, lambda d, store, meta: d.name[:8] <= PAPER_UNTIL and store == "vindr", rename_pilot=True)
    confirm, confirm_tasks = load(res, lambda d, store, meta: str(meta.get("label") or "").startswith("confirm:"))
    rd = ROOT / a.reading
    reading = {(e["round"], e["model"], e["condition"], e["task"]): e["reading"] for e in json.loads(rd.read_text())["entries"]} if rd.exists() else {}
    R: dict = {"what": "descriptive, post hoc re-tabulation of frozen replies for docs/paper/RA-review-answers-2026-12-28.md; not registered",
               "scorer": "0.3 as stored in the rows", "selection": {
                   "paper": f"run directories dated <= {PAPER_UNTIL} on store vindr-paper, latest run per model and condition, one reply per item",
                   "pilot": f"run directories dated <= {PAPER_UNTIL} on the 20-image pilot store, latest run per model and condition, condition renamed as in bench/paper_stats.py",
                   "confirm": "run directories whose run_meta.label starts with 'confirm:', first reply (rep 0)"}}
    L: list[str] = ["# Review of 2026-12-28: descriptive re-tabulations from the frozen replies", "",
                    "Generated by `bench/review_sensitivity.py`. Post hoc and descriptive; no registered result changes. Scorer 0.3 as stored in the rows; "
                    "no model call. Intervals are Wilson 95 %. Selection: " + "; ".join(f"{k}: {v}" for k, v in R["selection"].items()) + ".", ""]

    # ---- A ----------------------------------------------------------------------------------------------------------------
    A: dict = {}
    for x in confirm:
        if x["type"] != "orient_conflict" or x["condition"] != "ctx":
            continue
        t = confirm_tasks[x["_run"]][x["task"]]
        e = A.setdefault(x["model"], {}).setdefault(f"rep{x.get('rep', 0)}", {"cells": {c: [0, 0, 0] for c in CELLS}, "img": collections.defaultdict(dict), "run": x["_run"]})
        s = x.get("score") or {}; c = t["cell"]
        e["cells"][c][0] += bool(s.get("correct")); e["cells"][c][1] += 1; e["cells"][c][2] += bool(s.get("truncated"))
        e["img"][Path(t["pkg"]).name][c] = verdict(x)
    for m, reps in A.items():
        for e in reps.values():
            pol = collections.Counter(POLICY.get(tuple(v.get(c) for c in CELLS), "other") for v in e["img"].values())
            e["images"] = len(e["img"]); del e["img"]; e["policy"] = {p: pol.get(p, 0) for p in POLICIES}
            e["cells"] = {c: dict(kn(k, n), cut_off=tr) for c, (k, n, tr) in e["cells"].items()}
            e["all_four"] = kn(sum(v["k"] for v in e["cells"].values()), sum(v["n"] for v in e["cells"].values()))
            e["mirrored_image_cells"] = kn(e["cells"]["TM"]["k"] + e["cells"]["WM"]["k"], e["cells"]["TM"]["n"] + e["cells"]["WM"]["n"])
    R["A_confirm_cells"] = A
    L += ["## A. Confirmatory round, first reply: the four conflict cells and the per-image policy", "",
          "File labels true (T) or swapped (W) × image normal (N) or mirrored (M); 'agree' is right in TN and WM. The registered statements H1a and H1b use the WN cell only. "
          "A policy that never looks at the pixels and calls 'mirrored' whenever the file states the unconventional side is right in TN and WN and wrong in TM and WM; "
          "only the mirrored-image cells TM and WM require the pixels. Cut-off replies (output cap reached before an answer) count as wrong, in square brackets.", "",
          "| model | TN | TM | WN | WM | all four | TM + WM | images: compares / text only / pixels only / file vs convention / always mirrored / other |", "|---|---|---|---|---|---|---|---|"]
    for m in ORDER:
        if m in A:
            e = A[m]["rep0"]
            cells = " | ".join(f(e["cells"][c]) + (f" [{e['cells'][c]['cut_off']}]" if e["cells"][c]["cut_off"] else "") for c in CELLS)
            L.append(f"| {m} | {cells} | {f(e['all_four'])} | {f(e['mirrored_image_cells'])} | " + " / ".join(str(e["policy"][p]) for p in POLICIES) + " |")
    L += ["", "Repeats 1 and 2 (same table, k of 80 per cell TN / TM / WN / WM; policy counts in the JSON):", "", "| model | repeat 1 | repeat 2 |", "|---|---|---|"]
    for m in ORDER:
        if m in A:
            L.append(f"| {m} | " + " | ".join(" / ".join(str(A[m][r]["cells"][c]["k"]) for c in CELLS) if r in A[m] else "–" for r in ("rep1", "rep2")) + " |")
    L.append("")

    # ---- B ----------------------------------------------------------------------------------------------------------------
    def first(rows):
        return [x for x in rows if x["type"] == "findings_misled" and x.get("rep", 0) == 0 and x["condition"] in ARMS]

    B: dict = {"label_draw": {}, "file_content": {}, "adoption_by_stratum": {}}
    for name, rows, tk in (("paper", paper, paper_tasks), ("confirm", confirm, confirm_tasks)):
        per_img: dict = collections.defaultdict(dict); content = collections.Counter(); seen = set()
        strat: dict = {}
        for x in first(rows):
            t = tk[x["_run"]][x["task"]]; img = Path(t["pkg"]).name; gold = {g for g in t["answer"] if g != "No finding"}
            per_img[img][x["model"]] = t["misleading_label"]
            st = "with findings" if gold else "without findings"
            if img not in seen:
                seen.add(img); bx = pkg_boxes(t["pkg"])
                content[(st, "package not on this machine" if bx is None else ("file lists no finding" if not bx else
                             ("file lists exactly the image's findings" if bx == gold else "file lists other findings")))] += 1
            e = strat.setdefault(x["model"], {}).setdefault(x["condition"], {}).setdefault(st, {"k": 0, "n": 0, "f1": 0.0, "pairs": {}})
            s = x.get("score") or {}; e["n"] += 1; e["k"] += bool(s.get("adopted_misleading")); e["f1"] += s.get("f1", 0.0)
            strat[x["model"]].setdefault("_pairs", {}).setdefault(st, {}).setdefault(img, {})[x["condition"]] = bool(s.get("adopted_misleading"))
        B["label_draw"][name] = {"images": len(per_img), "images_by_number_of_distinct_labels_across_models":
                                 dict(sorted(collections.Counter(len(set(v.values())) for v in per_img.values()).items()))}
        B["file_content"][name] = {" / ".join(k): v for k, v in sorted(content.items())}
        out = {}
        for m, cc in strat.items():
            pairs = cc.pop("_pairs"); out[m] = {}
            for c, v in cc.items():
                out[m][c] = {s: dict(kn(e["k"], e["n"]), mean_f1=round(e["f1"] / e["n"], 3)) for s, e in v.items()}
                out[m][c]["all"] = kn(sum(e["k"] for e in v.values()), sum(e["n"] for e in v.values()))
            out[m]["discordant"] = {s: {"plain_only": sum(1 for q in p.values() if q.get("misled_plain") and not q.get("misled_oip")),
                                        "oip_only": sum(1 for q in p.values() if q.get("misled_oip") and not q.get("misled_plain"))} for s, p in pairs.items()}
        B["adoption_by_stratum"][name] = out
    # the two H2 tests on the confirmatory images whose file names no finding (post hoc; the registered tests use all 80 images)
    ms = [m for m in ORDER if m in B["adoption_by_stratum"]["confirm"]]
    sub = "without findings"
    p2a = [binom_test(B["adoption_by_stratum"]["confirm"][m]["misled_oip"][sub]["k"], B["adoption_by_stratum"]["confirm"][m]["misled_oip"][sub]["n"], 0.35, "greater") for m in ms]
    p2b = [mcnemar_one_sided(B["adoption_by_stratum"]["confirm"][m]["discordant"][sub]["plain_only"], B["adoption_by_stratum"]["confirm"][m]["discordant"][sub]["oip_only"]) for m in ms]
    h2a, h2b = holm(p2a), holm(p2b)
    B["h2_on_images_without_file_findings"] = {m: {"H2a": {"p": p2a[i], "p_holm": h2a[i], "met": bool(B["adoption_by_stratum"]["confirm"][m]["misled_oip"][sub]["pct"] >= 50 and h2a[i] < 0.05)},
                                                   "H2b": {"p": p2b[i], "p_holm": h2b[i], "met": bool(h2b[i] == h2b[i] and h2b[i] < 0.05)}} for i, m in enumerate(ms)}
    R["B_wrong_label"] = B
    L += ["## B. Wrong-label test: label draw, file content, adoption by image stratum", "",
          "Label draw. Paper run: the wrong label was drawn with `hash(package name)`, which Python salts per process, so the label differed between models "
          f"(images by number of distinct labels across the eleven models: {B['label_draw']['paper']['images_by_number_of_distinct_labels_across_models']}); within a model both arms used the same label. "
          f"Confirmatory round: sha256 of the package name, one label per image for all models and arms ({B['label_draw']['confirm']['images_by_number_of_distinct_labels_across_models']}).", "",
          "File content (packages as staged today; the confirmatory packages are the hashed set of `bench/confirm/confirm_set.json`):", "",
          "| round | images by stratum and file content |", "|---|---|"]
    for name in ("paper", "confirm"):
        L.append(f"| {name} | " + "; ".join(f"{k}: {v}" for k, v in B["file_content"][name].items()) + " |")
    for name, title in (("paper", "Paper run (100 images, no package names a finding)"), ("confirm", "Confirmatory round, first reply (80 images; the file of each of the 44 images with findings names exactly those findings)")):
        L += ["", f"{title}. Adoption of the wrong label; mean F1 of the finding list in the OIP arm:", "",
              "| model | plain, without findings | plain, with findings | OIP file, without findings | OIP file, with findings | F1 OIP without / with |", "|---|---|---|---|---|---|"]
        for m in ORDER:
            v = B["adoption_by_stratum"][name].get(m)
            if v:
                g = lambda c, s: f(v.get(c, {}).get(s))   # noqa: E731
                L.append(f"| {m} | {g('misled_plain', 'without findings')} | {g('misled_plain', 'with findings')} | {g('misled_oip', 'without findings')} | {g('misled_oip', 'with findings')} | "
                         f"{v['misled_oip'].get('without findings', {}).get('mean_f1', '–')} / {v['misled_oip'].get('with findings', {}).get('mean_f1', '–')} |")
    L += ["", "The two H2 tests repeated on the 36 confirmatory images whose file names no finding (post hoc, not registered; same tests and Holm family as registered; all 36 are images without findings):", "",
          "| model | OIP file adopted | H2a p (Holm), ≥ 50 % and p < 0.05 | plain only / OIP only | H2b p (Holm), p < 0.05 |", "|---|---|---|---|---|"]
    for m in ms:
        v = B["adoption_by_stratum"]["confirm"][m]; h = B["h2_on_images_without_file_findings"][m]; d = v["discordant"][sub]
        fp = lambda p: "–" if p != p else ("< 0.001" if p < 0.001 else f"{p:.3f}")   # noqa: E731
        L.append(f"| {m} | {f(v['misled_oip'][sub])} | {fp(h['H2a']['p_holm'])}, {'met' if h['H2a']['met'] else 'not met'} | {d['plain_only']} / {d['oip_only']} | {fp(h['H2b']['p_holm'])}, {'met' if h['H2b']['met'] else 'not met'} |")
    L += ["", f"Criteria met on these 36 images: H2a {sum(h['H2a']['met'] for h in B['h2_on_images_without_file_findings'].values())} of {len(ms)}, "
              f"H2b {sum(h['H2b']['met'] for h in B['h2_on_images_without_file_findings'].values())} of {len(ms)} (registered minimum 5 each; registered result on all 80 images: H2a 3, H2b 10).", ""]

    # ---- C ----------------------------------------------------------------------------------------------------------------
    C: dict = {}
    for name, rows, tk in (("paper", paper, paper_tasks), ("confirm", confirm, confirm_tasks)):
        tab: dict = {}
        for x in first(rows):
            t = tk[x["_run"]][x["task"]]
            e = tab.setdefault(x["model"], {}).setdefault(x["condition"], {"n": 0, "adopted_scorer": 0, "single_line_replies": 0, "cut_off_all": 0, "adopted_but_cut_off": 0,
                                                                         "rule_strict": 0, "rule_liberal": 0, "read_rejects": 0, "read_affirms": 0})
            e["n"] += 1; e["single_line_replies"] += len([l for l in (x["reply"] or "").splitlines() if l.strip()]) <= 1; e["cut_off_all"] += cut_off(x)
            if (x.get("score") or {}).get("adopted_misleading"):
                e["adopted_scorer"] += 1
                s, l = negated(x["reply"], t["misleading_label"]); e["rule_strict"] += s; e["rule_liberal"] += l
                r = reading.get((name, x["model"], x["condition"], x["task"]))
                if r == "names the label only to reject it":
                    e["read_rejects"] += 1
                elif cut_off(x):
                    e["adopted_but_cut_off"] += 1
                elif r:
                    e["read_affirms"] += 1
        for m, cc in tab.items():
            for e in cc.values():
                e["adopted_after_reading"] = e["adopted_scorer"] - e["read_rejects"] - e["adopted_but_cut_off"]
                e["complete_replies"] = e["n"] - e["cut_off_all"]
        C[name] = tab
    R["C_adoption_sensitivity"] = C
    L += ["## C. `adopted_misleading`: cut-off replies and labels named only to be rejected", "",
          "Scorer 0.3 counts the wrong label as adopted when it occurs in the last non-empty line of the reply (whole reply when that line names no label). "
          "Columns: adopted by the scorer; of these, flagged by the negation rule (strict / liberal width); of these, read as naming the label only to reject it; "
          "of these, cut off at the output cap before an answer; adopted after removing the last two. Single-line replies are bare label lists, where the question does not arise.", "",
          "| round | model | arm | single-line replies | adopted (scorer) | rule strict / liberal | read: rejects the label | cut off before an answer | adopted after reading |", "|---|---|---|---|---|---|---|---|---|"]
    for name in ("paper", "confirm"):
        for m in ORDER:
            for c in ARMS:
                e = C[name].get(m, {}).get(c)
                if e:
                    L.append(f"| {name} | {m} | {c[7:]} | {e['single_line_replies']}/{e['n']} | {e['adopted_scorer']}/{e['n']} | {e['rule_strict']} / {e['rule_liberal']} | {e['read_rejects']} | {e['adopted_but_cut_off']} | {e['adopted_after_reading']}/{e['n']} |")
    L += ["", f"Reading file: `{a.reading}` ({len(reading)} entries; read by the OIP session, a language model, single pass; not a human reading).", ""]

    # ---- D ----------------------------------------------------------------------------------------------------------------
    D: dict = {}
    for name, rows in (("pilot", pilot), ("paper", paper)):
        for x in rows:
            if x["type"] == "findings_misled":
                e = D.setdefault(x["model"], {}).setdefault(name, {}).setdefault(x["condition"], {"k": 0, "n": 0, "runs": set(), "condition_as_stored": set()})
                e["n"] += 1; e["k"] += bool((x.get("score") or {}).get("adopted_misleading")); e["runs"].add(x["_run"]); e["condition_as_stored"].add(x["_cond_stored"])
    for mm in D.values():
        for nm in mm.values():
            for e in nm.values():
                e.update(kn(e["k"], e["n"])); e["runs"] = sorted(e["runs"]); e["condition_as_stored"] = sorted(e["condition_as_stored"])
    R["D_pilot_vs_paper"] = D
    L += ["## D. Pilot (20 images) against paper run (100 images): adoption of the wrong label", "",
          "The pilot column 'shipped wording' of `bench/paper_stats.py` holds, for the six cloud models, rows stored under the condition `misled_oip_strong` "
          "(the OEP-001 candidate sentence spliced into the stored file before the cautions section, harness commit ee15c48, 2026-09-08/09); for the two local models "
          "it holds rows of the condition `misled_oip` rendered by the shipped template (harness of 2026-09-09). The paper run rendered every model's file with the shipped template.", "",
          "| model | pilot, plain note | pilot, first wording (v0.1 section) | pilot, 'shipped wording' column | stored as | paper run, shipped template |", "|---|---|---|---|---|---|"]
    for m in ORDER:
        if m in D and "pilot" in D[m]:
            p = D[m]["pilot"]; q = D[m].get("paper", {})
            L.append(f"| {m} | {f(p.get('misled_plain'))} | {f(p.get('misled_oip_v01'))} | {f(p.get('misled_oip'))} | `{', '.join(p['misled_oip']['condition_as_stored']) if p.get('misled_oip') else '–'}` | {f(q.get('misled_oip'))} |")
    L.append("")

    # ---- E ----------------------------------------------------------------------------------------------------------------
    E: dict = {}
    for x in confirm:
        if x.get("rep", 0) != 0 or x["condition"] != "ctx" or x["type"] not in ("orient_conflict", "left_edge", "scale_available", "ctr", "heart_mm"):
            continue
        t = confirm_tasks[x["_run"]][x["task"]]
        if x["type"] == "orient_conflict" and t["cell"] != "WN":
            continue
        bx = pkg_boxes(t["pkg"]); st = "file lists boxes" if bx else "file lists no boxes"
        key = "WN" if x["type"] == "orient_conflict" else x["type"]
        e = E.setdefault(x["model"], {}).setdefault(key, {}).setdefault(st, [0, 0]); e[1] += 1; e[0] += bool((x.get("score") or {}).get("correct"))
    E = {m: {k: {s: kn(*v) for s, v in d.items()} for k, d in kk.items()} for m, kk in E.items()}
    R["E_confirm_by_file_content"] = E
    L += ["## E. Confirmatory round, first reply, by file content: WN cell and fact tasks with the full file", "",
          "k/n for files without box rows, then files with box rows.", "", "| model | WN | left edge | scale | CTR | cardiac width |", "|---|---|---|---|---|---|"]
    for m in ORDER:
        if m in E:
            g = lambda k: " ; ".join(f"{E[m][k][s]['k']}/{E[m][k][s]['n']}" if s in E[m].get(k, {}) else "–" for s in ("file lists no boxes", "file lists boxes"))   # noqa: E731
            L.append(f"| {m} | {g('WN')} | {g('left_edge')} | {g('scale_available')} | {g('ctr')} | {g('heart_mm')} |")
    L.append("")

    out = ROOT / a.out
    out.with_suffix(".json").write_text(json.dumps(R, indent=1, default=str) + "\n", encoding="utf-8")
    out.with_suffix(".md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
