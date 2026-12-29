"""Assemble one version of the Zenodo data record from v0.4.0 on: every archive of the version in one folder, checked.

Usage: python scripts/export_record_version.py --tag v0.4.0 --analysis-dir DIR [--results bench/results]
       [--bench-dir $OIP_BENCH_DIR] [--prev dist] [--out dist/v0.4.0] [--doi DOI]

A file enters the open version only if scripts/check_record_competition_data.py finds no VinDr-CXR competition data in it
(pixels, box rows of the training set, the label set of an image, scores computed from it). Run directories are taken whole
or not at all; no file is edited. What the check holds back is written to <out>-on-request/ and is not for upload.

<out>/ (the files of the version)
  oip-bench-<tag>-replies.zip             run directories dated up to 20260922 that pass the check (replies/)
  oip-bench-v0.2.1-replies-round3.zip     unchanged from v0.2.1, copied from --prev
  oip-bench-v0.2.1-packages.zip           unchanged
  oip-bench-v0.2.1-meta.zip               unchanged
  oip-bench-v0.2.1-MANIFEST.json          unchanged; lists the checksum of every file of the v0.2.1 bundle
  oip-bench-confirmatory-2026-11-open.zip registration, image list, reports, manifest (export_confirmatory_bundle.py --open)
  oip-bench-reader-study-2026-12.zip      reading files with the data dictionary (export_reader_bundle.py)
  oip-bench-<tag>-analysis.zip            --analysis-dir (Research_Automation `python -m oipbench.tools.export_analysis`)
  oip-bench-<tag>-MANIFEST.json           every archive with size and sha256; every run directory, in the version or not,
                                          with the checksum of its files
  oip-bench-<tag>-README.md
<out>-on-request/
  oip-bench-<tag>-on-request.zip          the run directories held back (paper runs, excluded run, repeat runs, confirmatory
                                          round) and packages/vindr-confirm-meta/, unchanged
Nothing is uploaded.
"""
from __future__ import annotations
import argparse, json, os, shutil, subprocess, sys, time, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_record_competition_data import Scan, labels_path, load_labels  # noqa: E402
from export_release_bundle import META_ONLY, ROOT, run_info, sha  # noqa: E402

REPEATS = ("20261024-080342-ollama_gemma4_31b-cloud+ollama_glm-5.3-flash_cloud+ollama_ki-46689",
           "20261024-080342-ollama_gemma4_e4b-it-qat+ollama_medgemma1.5_4b-46693",
           "20261031-033634-claude-30493", "20261102-063129-gpt-74275", "20261102-071221-gemini-89051")
UNCHANGED = ("oip-bench-v0.2.1-replies-round3.zip", "oip-bench-v0.2.1-packages.zip", "oip-bench-v0.2.1-meta.zip", "oip-bench-v0.2.1-MANIFEST.json")
RUN_FILES = ("results.jsonl", "tasks.json", "run_meta.json")
GROUP = {"paper": "replies", "excluded": "replies-excluded", "repeats": "replies-repeats", "confirmatory": "replies-confirmatory"}
SETS = {"paper-vindr-100": "the 100 VinDr-CXR images", "pilot-vindr-20": "the 20 VinDr-CXR pilot images", "paper-nih-50": "NIH ChestX-ray14",
        "bonescan-40": "the bone scans", "vindr-confirm": "the 80 VinDr-CXR images of the confirmatory round"}
RULES = 'the rules of the Kaggle competition "VinBigData Chest X-ray Abnormalities Detection"'


def phase_of(d: Path) -> str | None:
    if d.name.startswith("CONTAMINATED"):
        return "excluded"
    if d.name in REPEATS:
        return "repeats"
    meta = json.loads((d / "run_meta.json").read_text()) if (d / "run_meta.json").exists() else {}
    if str(meta.get("label", "")).startswith("confirm:"):
        return "confirmatory"
    date = d.name[:8]
    return "paper" if date <= "20260922" else ("round3" if date <= "20261016" else None)


def zip_tree(z: Path, pairs: list[tuple[Path, str]]) -> None:
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for src, arc in sorted(pairs, key=lambda x: x[1]):
            zf.write(src, arc)


def clean(scan_args: tuple, p: Path) -> tuple[bool, dict]:
    s = Scan(*scan_args); s.path(p); rep = s.report()
    return all(g["clean"] for g in rep.values()), rep


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--analysis-dir", required=True)
    ap.add_argument("--results", default=str(ROOT / "bench/results"))
    ap.add_argument("--bench-dir", default=os.environ.get("OIP_BENCH_DIR", str(Path.home() / "oip-bench")))
    ap.add_argument("--prev", default=str(ROOT / "dist"), help="folder with the archives of the earlier versions")
    ap.add_argument("--out", default="")
    ap.add_argument("--doi", default="", help="Zenodo DOI of this version (reserve it first)")
    ap.add_argument("--labels", default="")
    a = ap.parse_args()
    results, bench, prev = Path(a.results), Path(a.bench_dir), Path(a.prev)
    out = Path(a.out) if a.out else ROOT / "dist" / a.tag
    hold = out.parent / (out.name + "-on-request")
    for d in (out, hold):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
    git = lambda *args: subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()
    commit = git("rev-parse", "--short", "HEAD"); dirty = bool(git("status", "--porcelain", "--untracked-files=no"))
    labels, classes = load_labels(labels_path(a.labels)); scan_args = (labels, classes, 1)
    v021 = json.loads((prev / "oip-bench-v0.2.1-MANIFEST.json").read_text())["bundled_files"]
    v030c = json.loads((prev / "oip-bench-confirmatory-2026-11/MANIFEST.json").read_text())["bundled_files"]

    # 1. run directories: phase, check, checksums; a directory published before must be byte-identical to that copy
    runs, held_pairs, open_pairs = [], [], []
    for d in sorted(results.glob("*")):
        if d.name.startswith("_") or not (d / "results.jsonl").exists():
            continue
        phase = phase_of(d)
        if phase is None:
            continue
        ok, rep = clean(scan_args, d)
        g = next(iter(rep.values()))
        files = {n: {"sha256": sha(d / n), "bytes": (d / n).stat().st_size} for n in RUN_FILES if (d / n).exists()}
        for n, f in files.items():
            before = v021.get(f"{'replies-round3' if phase == 'round3' else GROUP.get(phase, '')}/{d.name}/{n}") or v030c.get(f"replies-confirmatory/{d.name}/{n}")
            if phase != "repeats" and (before is None or before["sha256"] != f["sha256"]):
                raise SystemExit(f"{d.name}/{n}: differs from the copy in the earlier version of the record")
        info = run_info(d); info.update(phase=phase, files=files, in_version=ok or phase == "round3",
                                        competition_data=None if ok else {"label_sets_of_images": sum(v["images"] for v in g["label_fields"].values()),
                                                                          "scored_rows": g["scored_rows"], "marker_lines": g["marker_lines"]})
        if phase == "round3":
            if not ok:
                raise SystemExit(f"{d.name}: a run directory of the unchanged round-3 archive does not pass the check")
            info["archive"] = "oip-bench-v0.2.1-replies-round3.zip"
        elif ok:
            info["archive"] = f"oip-bench-{a.tag}-replies.zip"
            open_pairs += [(d / n, f"{GROUP[phase]}/{d.name}/{n}") for n in files]
        else:
            info["archive"] = None
            held_pairs += [(d / n, f"{GROUP[phase]}/{d.name}/{n}") for n in files]
        runs.append(info)
    missing = [r for r in REPEATS if r not in {x["run"] for x in runs}]
    if missing:
        raise SystemExit(f"repeat run directories not found: {missing}")

    # 2. archives of the version
    if open_pairs:
        zip_tree(out / f"oip-bench-{a.tag}-replies.zip", open_pairs)
    for n in UNCHANGED:
        shutil.copy2(prev / n, out / n)
    py = sys.executable; here = Path(__file__).resolve().parent
    sub = lambda *args: subprocess.run([py, *map(str, args)], check=True, capture_output=True, text=True)
    tmp = out / "_build"; tmp.mkdir()
    sub(here / "export_confirmatory_bundle.py", "--open", "--results", results, "--bench-dir", bench, "--out", tmp, *(["--doi", a.doi] if a.doi else []))
    sub(here / "export_reader_bundle.py", "--out", tmp, *(["--doi", a.doi] if a.doi else []))
    for n in ("oip-bench-confirmatory-2026-11-open.zip", "oip-bench-reader-study-2026-12.zip"):
        shutil.move(str(tmp / n), out / n)
    confirm_manifest = json.loads((tmp / "oip-bench-confirmatory-2026-11-open/MANIFEST.json").read_text())
    for rel, f in confirm_manifest["withheld_files"].items():
        if v030c.get(rel, {}).get("sha256") != f["sha256"]:
            raise SystemExit(f"{rel}: differs from the copy in v0.3.0 of the record")
    shutil.rmtree(tmp)
    src = Path(a.analysis_dir)
    if not (src / "README.md").exists():
        raise SystemExit(f"--analysis-dir has no README.md: {src}")
    zip_tree(out / f"oip-bench-{a.tag}-analysis.zip", [(f, "analysis/" + str(f.relative_to(src))) for f in src.rglob("*") if f.is_file()])

    # 3. what is held back, for sharing on request
    pkgs = sorted(p for p in (bench / "vindr-confirm").glob("*.oip") if (p / "oip.json").exists())
    held_pairs += [(p / rel, f"packages/vindr-confirm-meta/{p.name}/{rel}") for p in pkgs for rel in META_ONLY if (p / rel).exists()]
    hz = hold / f"oip-bench-{a.tag}-on-request.zip"
    zip_tree(hz, held_pairs)

    # 4. check every file of the version, then manifest and readme
    archives = []
    notes = {f"oip-bench-{a.tag}-replies.zip": "new", "oip-bench-confirmatory-2026-11-open.zip": "new", "oip-bench-reader-study-2026-12.zip": "new content under the name used in v0.3.0",
             f"oip-bench-{a.tag}-analysis.zip": "new"}
    for f in sorted(out.iterdir()):
        ok, rep = clean(scan_args, f)
        if not ok:
            raise SystemExit(f"{f.name}: competition data found: {[k for k, g in rep.items() if not g['clean']]}")
        n_files = len(zipfile.ZipFile(f).namelist()) if zipfile.is_zipfile(f) else 1
        archives.append({"file": f.name, "bytes": f.stat().st_size, "sha256": sha(f), "files": n_files,
                         "origin": notes.get(f.name, "unchanged from v0.2.1 (https://doi.org/10.5281/zenodo.23500611)")})
    by = lambda phase, inv: [r for r in runs if r["phase"] == phase and r["in_version"] == inv]
    manifest = {"record_version": a.tag, "built": time.strftime("%Y-%m-%dT%H:%M:%S"), "repo": "https://github.com/HenrikStelling/open-image-protocol",
                "repo_commit": commit + ("-dirty" if dirty else ""), "doi": a.doi or None, "archives": archives, "runs": runs,
                "on_request": {"file": hz.name, "bytes": hz.stat().st_size, "sha256": sha(hz), "files": len(held_pairs),
                               "contents": "the run directories with in_version = false and packages/vindr-confirm-meta/, unchanged"},
                "confirmatory_withheld_files": confirm_manifest["withheld_files"],
                "check": {"script": "scripts/check_record_competition_data.py", "result": "no file of this version carries VinDr-CXR pixels, box rows of the training set, the label set of an image or a score computed from it"},
                "notes": ["A run directory is in the version whole or not at all; no file was edited. `runs[].files` gives the checksum of every file of every run directory, also of those that are not in the version.",
                          "`runs[].competition_data` says what the check found in a run directory that is not in the version: task entries that carry the label set of an image, result rows with a score computed from it, lines with a box row of the training set.",
                          "Versions v0.2.0, v0.2.1 and v0.3.0 of the record held the run directories that this version leaves out."]}
    (out / f"oip-bench-{a.tag}-MANIFEST.json").write_text(json.dumps(manifest, indent=1))
    n = lambda phase, inv: len(by(phase, inv))
    rows = lambda phase, inv: sum(r["rows"] for r in by(phase, inv))
    ds = lambda rs: ", ".join(f"{v} on {SETS.get(k, k)}" for k, v in sorted({d: sum(1 for r in rs if r["dataset"] == d) for d in {r["dataset"] for r in rs}}.items()))
    (out / f"oip-bench-{a.tag}-README.md").write_text(f"""# OIP-Bench data bundle {a.tag}

Frozen model replies, benchmark packages, the registration and reports of the confirmatory round, the reader study and the
analysis code of the Open Image Protocol paper. {('DOI of this version: https://doi.org/' + a.doi) if a.doi else 'DOI of this version: see the Zenodo record'} (all versions:
https://doi.org/10.5281/zenodo.23040046). Repository: https://github.com/HenrikStelling/open-image-protocol

## What is new

- `oip-bench-{a.tag}-analysis.zip`: the code that computes the numbers of the paper from the replies, the analysis plan with all
  amendments and the results file. It replaces `oip-bench-v0.2.1-analysis.zip`. Its `README.md` names the steps and the inputs.
- `oip-bench-reader-study-2026-12.zip` now holds `readings/DATA_DICTIONARY.md`: every column of the three reading files, the
  block codes and the answer codes. The reading files, the protocol and the report are unchanged.
- `oip-bench-{a.tag}-MANIFEST.json`: every archive with size and checksum, and every run directory of the study with the checksum
  of its files, whether it is in this version or not.

## What is missing compared with v0.3.0, and why

VinDr-CXR was obtained under {RULES}. The rules do not allow passing
competition data on to parties that have not accepted them. Versions v0.2.0 to v0.3.0 of this record held files that state
findings of single VinDr-CXR images. This version leaves these files out. No file was edited: a run directory is in the version
whole or not at all.

What the files state: the task list of a run on VinDr-CXR (`tasks.json`) carries the label set of each image as the reference
answer of the finding tasks, and the result rows (`results.jsonl`) carry scores computed from it. In the confirmatory round the
reference files of 44 of the 80 packages also list box rows of the training set, and replies repeat them.

| Group | In v0.3.0 | In this version | Not in this version |
|---|---|---|---|
| Paper runs (dated up to 2026-09-22) | 41 run directories, `oip-bench-v0.2.1-replies.zip` | {n('paper', True)} ({ds(by('paper', True))}), {rows('paper', True):,} rows, `oip-bench-{a.tag}-replies.zip` | {n('paper', False)} ({ds(by('paper', False))}), {rows('paper', False):,} rows |
| Run discarded under the no-leakage rule | 1, `oip-bench-v0.2.1-replies-excluded.zip` | {n('excluded', True)} | {n('excluded', False)} |
| Post-hoc runs (2026-09-26 to 2026-10-16) | 39, `oip-bench-v0.2.1-replies-round3.zip` | {n('round3', True)}, the same file | 0 |
| Repeat runs (2026-10-24 to 2026-11-02) | not in the record | {n('repeats', True)} | {n('repeats', False)}, on 20 of the 100 VinDr-CXR images, {rows('repeats', False):,} rows |
| Confirmatory round (2026-11-04 to 2026-11-16) | 10 run directories and the manifests, reference files and measurements of 80 packages, `oip-bench-confirmatory-2026-11.zip` | registration, image list, reports and manifest, `oip-bench-confirmatory-2026-11-open.zip` | {n('confirmatory', False)} run directories, {rows('confirmatory', False):,} rows, and the package files |

`oip-bench-v0.2.1-README.md` is not in this version either; this file replaces it.

Consequences. The numbers of the paper that rest on runs with VinDr-CXR images cannot be recomputed from this version alone:
the analysis code reads the run directories that are left out. The run table in `oip-bench-{a.tag}-MANIFEST.json` lists them with
the checksum of every file, so that a copy can be verified. The corresponding author provides the run directories and the
package files that are left out on request to researchers who have accepted the competition rules.

## Unchanged files

Byte for byte as first published in v0.2.1 (https://doi.org/10.5281/zenodo.23500611, built 2026-10-20):

- `oip-bench-v0.2.1-replies-round3.zip`: 39 post-hoc run directories (verification ablation, render probe, OEP-002, round 3a,
  runtime experiment).
- `oip-bench-v0.2.1-packages.zip`: full packages for NIH ChestX-ray14 and the bone scans; for VinDr-CXR manifests, reference
  files and measurements only.
- `oip-bench-v0.2.1-meta.zip`: CheXmask and CXAS per-image cross-check files, pilot package list.
- `oip-bench-v0.2.1-MANIFEST.json`: the manifest of the v0.2.1 bundle. It also lists files that are not in this version.

## Check

Every file of this version was read by `scripts/check_record_competition_data.py` of the repository. It found no VinDr-CXR
pixel data, no box row of the training set, no label set of an image and no score computed from one. Replies are model output;
where a model names a finding of an image without having been given one, that is its own reading.

Licence: replies, readings, reports and manifests CC-BY-4.0; the NIH and bone-scan packages inherit their sources' licences;
the analysis code Apache-2.0.
""")
    for f in (out / f"oip-bench-{a.tag}-MANIFEST.json", out / f"oip-bench-{a.tag}-README.md"):
        if not clean(scan_args, f)[0]:
            raise SystemExit(f"{f.name}: competition data found")
    print(f"{'file':<46} {'bytes':>11}  sha256")
    for f in sorted(out.iterdir()):
        print(f"{f.name:<46} {f.stat().st_size:>11}  {sha(f)}")
    print(f"\nnot for upload: {hz}  {hz.stat().st_size} bytes  {sha(hz)}")
    for phase in ("paper", "excluded", "round3", "repeats", "confirmatory"):
        print(f"{phase:<13} in version {n(phase, True):>2}   not in version {n(phase, False):>2}")


if __name__ == "__main__":
    main()
