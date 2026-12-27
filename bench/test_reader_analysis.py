"""Tests for bench/reader_analysis.py on synthetic files only: invented readings, key and model replies.
The study key and the study readings are never read here (run: ~/oip-venv/bin/python -m pytest bench/test_reader_analysis.py -q)."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reader_analysis as ra

COLS = ["ts_utc", "reader_id", "role", "block", "item_id", "dataset", "task", "revision", "answer", "basis", "heart_x1", "heart_y1", "heart_x2", "heart_y2", "heart_px",
        "thorax_x1", "thorax_y1", "thorax_x2", "thorax_y2", "thorax_px", "ctr", "ap_projection", "marker_x", "marker_y", "marker_quadrant", "not_assessable", "unsure",
        "comment", "secs", "image_w", "image_h", "image_sha256", "tool_version"]


def row(reader, block, item, task, rev=1, answer="", heart=None, thorax=2000.0, na=0, ap=0, comment=""):
    r = dict.fromkeys(COLS, ""); r.update(ts_utc="2026-01-01T00:00:00.000Z", reader_id=reader, block=block, item_id=item, task=task, revision=rev, answer=answer,
                                          not_assessable=na, unsure=0, comment=comment, ap_projection=ap if task == "ctr" else "")
    if heart is not None:
        r.update(heart_px=heart, thorax_px=thorax, ctr=f"{heart / thorax:.4f}")
    return r


def meas(ctr, mm=None):
    m = [dict(id="ctr", value=ctr, unit="ratio")]
    return m + ([dict(id="heart_width", value=mm, unit="mm")] if mm else [])


def fixture(tmp: Path):
    items, key = [], {}

    def add(block, iid, pkg, store, tasks, **k):
        items.append(dict(item=f"{block}:{iid}", block=block, id=iid, dataset=store, tasks=tasks))
        key[f"{block}:{iid}"] = dict(pkg=f"/x/{store}/{pkg}.oip", edge_labels=dict(left="R"), view="PA", **k)

    hdr = dict(pixel_spacing_mm=[0.2, 0.2], spacing_source="PixelSpacing")
    for n in (1, 2, 3, 4):
        add("side", f"s{n}", f"P{n}", "vindr-paper", ["side"])
    add("ctr", "c1", "P1", "vindr-paper", ["ctr"], package_measurements=meas(0.50, 200.0), **hdr)
    add("ctr", "c2", "P2", "vindr-paper", ["ctr"], package_measurements=meas(0.44, 176.0), **hdr)
    add("ctr", "c3", "P3", "vindr-paper", ["ctr"], package_measurements=meas(0.60, 240.0), **hdr)
    add("ctr", "c4", "P4", "vindr-paper", ["ctr"], package_measurements=meas(0.45, 180.0), **hdr)
    add("ctr", "c5", "P5", "vindr-paper", ["ctr"], package_measurements=meas(0.57))
    for n, v in ((1, "PA"), (2, "AP"), (3, "AP"), (4, "PA"), (5, "AP"), (6, "AP")):
        add("ctr_nih", f"d{n}", f"N{n}", "nih-paper", ["ctr"], package_measurements=meas(0.50)); key[f"ctr_nih:d{n}"]["view"] = v
    for n in (1, 2, 3):
        add("marker", f"m{n}", f"P{n}", "vindr-paper", ["marker"])
    for n, (view, left) in enumerate((("ANTERIOR", "R"), ("POSTERIOR", "L"), ("ANTERIOR", "R"), ("POSTERIOR", "L")), 1):
        add("scint", f"e{n}", f"B{n}", "bonescan", ["scint_view", "scint_side"]); key[f"scint:e{n}"].update(view=view, edge_labels=dict(left=left))
    add("hot", "h1", "B1", "bonescan", ["scint_hot"], hot_side_patient="patient right")                      # left edge R: image_left
    add("hot", "h2", "B2", "bonescan", ["scint_hot"], hot_side_patient="patient right"); key["hot:h2"]["edge_labels"] = dict(left="L")   # image_right
    (tmp / "items.json").write_text(json.dumps(dict(items=items))); (tmp / "key.json").write_text(json.dumps(key))

    R = {"R1": [], "R2": [], "NM1": []}
    R["R1"].append(row("R1", "practice", "p1", "ctr", heart=1.0))                         # practice never enters
    for n in (1, 2, 3, 4):
        R["R1"].append(row("R1", "side", f"s{n}", "side", answer="image_left")); R["R2"].append(row("R2", "side", f"s{n}", "side", answer="image_left" if n < 4 else "image_right"))
    R["R1"] += [row("R1", "ctr", "c1", "ctr", rev=1, heart=700.0), row("R1", "ctr", "c1", "ctr", rev=2, heart=1000.0),      # the latest revision counts
                row("R1", "ctr", "c2", "ctr", heart=800.0), row("R1", "ctr", "c3", "ctr", heart=1300.0, na=1),               # flag overrides the stored CTR
                row("R1", "ctr", "c4", "ctr", heart=900.0), row("R1", "ctr", "c5", "ctr", heart=1100.0)]
    R["R2"] += [row("R2", "ctr", "c1", "ctr", heart=1020.0), row("R2", "ctr", "c2", "ctr", heart=940.0), row("R2", "ctr", "c3", "ctr", na=1),
                row("R2", "ctr", "c4", "ctr", heart=920.0), row("R2", "ctr", "c5", "ctr", heart=1120.0)]
    for n, (a, b) in enumerate(((1000, 1010), (1040, 1030), (960, 980), (1100, 1090), (900, 920), (1200, 1180)), 1):
        R["R1"].append(row("R1", "ctr_nih", f"d{n}", "ctr", heart=float(a), ap=1 if n == 2 else 0)); R["R2"].append(row("R2", "ctr_nih", f"d{n}", "ctr", heart=float(b)))
    for n in (1, 2, 3):
        R["R1"].append(row("R1", "marker", f"m{n}", "marker", answer="no")); R["R2"].append(row("R2", "marker", f"m{n}", "marker", answer="no" if n < 3 else "yes"))
    for n, (v, s) in enumerate((("anterior", "image_left"), ("posterior", "image_right"), ("anterior", "image_left"), ("anterior", "image_left")), 1):
        R["NM1"] += [row("NM1", "scint", f"e{n}", "scint_view", answer=v), row("NM1", "scint", f"e{n}", "scint_side", answer=s)]
    R["NM1"] += [row("NM1", "hot", "h1", "scint_hot", answer="image_left"), row("NM1", "hot", "h2", "scint_hot", answer="none", comment="gleich")]
    (tmp / "readings").mkdir()
    for rd, rows in R.items():
        with open(tmp / "readings" / f"{rd}.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS); w.writeheader(); w.writerows(rows)

    def run(name, replies):
        d = tmp / "results" / name; d.mkdir(parents=True)
        tasks = [dict(id="P1.oip:ctr", type="ctr", answer=0.50, tolerance=0.05, pkg="/x/vindr-paper/P1.oip"), dict(id="P2.oip:ctr", type="ctr", answer=0.44, tolerance=0.05, pkg="/x/vindr-paper/P2.oip"),
                 dict(id="P3.oip:ctr", type="ctr", answer=0.60, tolerance=0.05, pkg="/x/vindr-paper/P3.oip"), dict(id="P1.oip:heart_mm", type="heart_mm", answer=200.0, tolerance=0.10, pkg="/x/vindr-paper/P1.oip"),
                 dict(id="P1.oip:left_edge", type="left_edge", answer="patient right", pkg="/x/vindr-paper/P1.oip"), dict(id="P4.oip:left_edge", type="left_edge", answer="patient right", pkg="/x/vindr-paper/P4.oip"),
                 dict(id="P1.oip:scale_available", type="scale_available", answer="yes", pkg="/x/vindr-paper/P1.oip")]
        (d / "tasks.json").write_text(json.dumps(tasks))
        (d / "results.jsonl").write_text("\n".join(json.dumps(dict(model="ollama/m1", condition="ctx", task=t, reply=r, error=e)) for t, r, e in replies))

    run("20260920-000000-a", [("P1.oip:ctr", "Answer: 0.50", None), ("P2.oip:ctr", "0.36", None), ("P3.oip:ctr", "0.60", None), ("P1.oip:heart_mm", "215 mm", None),
                             ("P1.oip:left_edge", "patient right", None), ("P4.oip:left_edge", "patient right", None), ("P1.oip:scale_available", "yes", None), ("P1.oip:ctr", "", "timeout")])
    run("20261024-000000-later", [("P1.oip:ctr", "0.90", None), ("P2.oip:ctr", "0.90", None)])   # after the paper runs: ignored
    return tmp


def test_reference_and_dispute_rule(tmp_path):
    f = fixture(tmp_path); items = json.loads((f / "items.json").read_text())["items"]; key = json.loads((f / "key.json").read_text())
    final = ra.load_readings(f / "readings"); ref = ra.ctr_reference(final, items, key, "ctr")
    assert not any(k[1] == "practice" for k in final)
    assert ref["c1"]["state"] == "ok" and abs(ref["c1"]["ctr"] - 0.505) < 1e-9 and not ref["c1"]["disputed"]            # revision 2 of R1, not revision 1
    assert abs(ref["c1"]["mm"] - 1010 * 0.2) < 1e-9
    assert ref["c2"]["disputed"] and ref["c2"]["reason"] == ["ctr", "width"]
    assert ref["c3"]["state"] == "na" and "ctr" not in ref["c3"]                                                         # stored CTR ignored under the flag
    assert ref["c5"]["state"] == "ok" and "mm" not in ref["c5"]                                                          # no header spacing, no millimetres
    free = ra.ctr_reference(final, items, key, "ctr", adjudicated=False)                                                 # a block that is not adjudicated
    assert free["c2"]["exceeds"] and not free["c2"]["disputed"]


def test_end_to_end(tmp_path):
    f = fixture(tmp_path); res = ra.analyze(f / "readings", f / "items.json", f / "key.json", f / "results")
    ir = res["inter_reader"]
    assert ir["ctr"]["n_both_measured"] == 4 and ir["ctr"]["n_both_na"] == 1 and ir["ctr"]["disputed"] == ["c2"]
    assert 0 < ir["ctr"]["icc_ctr"]["icc"] < 1 and ir["ctr"]["icc_width_mm"]["n"] == 3
    assert ir["side"]["agreement"]["agree"] == 3 and ir["side"]["disputed"] == ["s4"]
    assert ir["side"]["kappa"]["kappa"] is not None and abs(ir["side"]["kappa"]["kappa"]) < 1e-12   # R1 constant, R2 not: defined and zero
    assert ir["ctr_nih"]["ap_flags"] == {"R1": 1, "R2": 0}
    # human versus segmentation: main run on 4 images, 3 without the disputed one; R1 and R2 variants bracket the mean difference
    hv = res["human_vs_segmentation"]["ctr"]["ctr"]
    assert hv["mean"]["n"] == 4 and hv["without"]["n"] == 3
    lo, hi = sorted((hv["r1"]["ba"]["mean_diff"], hv["r2"]["ba"]["mean_diff"]))
    assert lo <= hv["mean"]["ba"]["mean_diff"] <= hi and hi - lo > 0
    # AP subgroup of block D by the dataset's view, not by the readers' flag
    assert res["ap_block_d"]["views"] == {"PA": 2, "AP": 4} and res["ap_block_d"]["groups"]["AP"]["n_both_measured"] == 4
    assert "icc_ctr" in res["ap_block_d"]["groups"]["AP"]
    # marker and scintigrams
    assert res["marker"]["readers"]["R1"]["yes"] == [] and res["marker"]["any_yes"] == ["m3"]
    s = res["scintigrams"]
    assert s["view"]["agree"] == 3 and s["view"]["differ"] == ["e4"] and s["side"]["agree"] == 3
    assert s["hot"]["agree"] == 1 and s["hot"]["none"] == 1 and s["hot"]["opposite"] == 0
    assert [h["count_side"] for h in s["hot"]["items"]] == ["image_left", "image_right"]
    # re-scoring: only the paper run, error row skipped, other task types ignored
    cells = res["rescoring"]["cells"]; c = cells["vindr|m1|ctx|ctr"]
    assert c["n"] == 2 and c["not_assessable"] == 1                # P3 is not assessable for both readers
    assert c["pkg"] == 1 and c["human"] == 1                        # P1 right, P2 wrong against package (0.44) and against the mean (0.435)
    assert c["low"] == 1 and c["up"] == 2                           # P2 is disputed: 0.36 is right against R1 (0.40) only
    assert c["n_wo"] == 1 and c["human_wo"] == 1 and c["n_disputed"] == 1
    assert cells["vindr|m1|ctx|heart_mm"]["n"] == 1 and cells["vindr|m1|ctx|heart_mm"]["human"] == 1      # 215 mm against 202 mm
    le = cells["vindr|m1|ctx|left_edge"]
    assert le["n"] == 1 and le["human"] == 1 and le["not_assessable"] == 1     # the readers differ on P4: no majority, excluded
    assert not any(k.endswith("scale_available") for k in cells)
    text = ra.report(res, dict(generated="t", commit="abc", dirty=False))
    assert "not registered" in text and "| vindr | ctr | m1 | ctx | 2 |" in text


def test_study_key_is_not_opened_without_the_flag(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["reader_analysis.py"])
    try:
        ra.main()
    except SystemExit as e:
        assert "refusing" in str(e)
    else:
        raise AssertionError("main() must refuse without --study or --key")
