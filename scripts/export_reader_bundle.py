"""Build the reader-study supplement of the Zenodo data bundle (reader protocol 1.0, registration https://osf.io/jzsfp).

Usage: python scripts/export_reader_bundle.py [--out dist] [--doi DOI]

Produces dist/oip-bench-reader-study-2026-12/ with
  readings/R1.csv, R2.csv, NM1.csv, README.md   the reading files under the readers' pseudonyms (bench/reader_readings)
  readings/DATA_DICTIONARY.md                   every column, the block codes and the answer codes
  protocol/                                     the frozen protocol, the item list with the checksum of every image shown,
                                                the key, the one-page reader sheet and the text of the OSF registration
  reports/                                      the unedited output of the single analysis run (md, json)
  MANIFEST.json, README.md
The record of the reading with the deviations from the registered protocol, and the handover for the paper, are living
documents of the repository; the archive does not copy them and points to them instead.
and one zip next to it. No image is bundled: the VinDr-CXR renders may not be redistributed, and the NIH and bone-scan
packages are in the main bundle. Nothing is uploaded; the author adds the zip to a new version of the data bundle on Zenodo.
"""
from __future__ import annotations
import argparse, json, shutil, subprocess, sys, time, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from export_release_bundle import ROOT, sha  # noqa: E402

NAME = "oip-bench-reader-study-2026-12"
REGISTRATION = "https://osf.io/jzsfp"; REGISTRATION_DOI = "10.17605/OSF.IO/JZSFP"; TAG = "reader-protocol-1.0"
ANALYSIS_COMMIT = "f90a19e3fa9d1178c082367849f922a150e402d3"     # commit of the single run (freeze note, section 12)
READINGS = {   # checksums recorded before the key was opened (freeze note, section 11)
    "R1.csv": "eb81daa0a4fda729181099b4b7d532d691046b64b622679c54905b27e4a52156",
    "R2.csv": "d12506c25a9ef74897d233ccb27b26b5b4de0e4cc7738a6d7af69364cdea1847",
    "NM1.csv": "b07a280a0229e9ffbbc6f33403a480c770e22365b9492b2aea37586d0fa67914",
}
REPORT = {     # checksums of the run's output (freeze note, section 12)
    "docs/reports/reader-study-2026-12-27.md": "b44b68862418e8a41acad46f7e62e0444aa75a61c19103e15b483244e6dff368",
    "docs/reports/reader-study-2026-12-27.json": "296d42e3f6419bd9f534b4324b393661564fc224fb0d24a0389be5ec612d332e",
}
DOCS = {
    "readings": ["bench/reader_readings/R1.csv", "bench/reader_readings/R2.csv", "bench/reader_readings/NM1.csv", "bench/reader_readings/README.md",
                 "bench/reader_readings/DATA_DICTIONARY.md"],
    "protocol": ["bench/reader/PROTOCOL.md", "bench/reader/items.json", "bench/reader/set_key.json", "bench/reader/leserinformation.pdf",
                 "docs/paper/osf-form-text-reader-protocol-1.0.md"],
    "reports": [*REPORT],
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "dist"))
    ap.add_argument("--doi", default="", help="Zenodo DOI of the bundle version, written into README.md and MANIFEST.json")
    a = ap.parse_args()
    git = lambda *args: subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()
    frozen = git("diff", TAG, "--stat", "--", "bench/reader/")
    if frozen:
        raise SystemExit(f"bench/reader/ differs from tag {TAG}:\n" + frozen)
    for name, want in READINGS.items():
        got = sha(ROOT / "bench/reader_readings" / name)
        if got != want:
            raise SystemExit(f"{name}: sha256 {got} is not the checksum recorded before the key was opened ({want})")
    for rel, want in REPORT.items():
        if sha(ROOT / rel) != want:
            raise SystemExit(f"{rel}: not the output of the run recorded in the freeze note, section 12")
    out = Path(a.out) / NAME
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for group, files in DOCS.items():
        (out / group).mkdir()
        for rel in files:
            shutil.copy2(ROOT / rel, out / group / Path(rel).name)
    commit = git("rev-parse", "--short", "HEAD"); tag_commit = git("rev-parse", "--short", TAG + "^{commit}")
    items = json.loads((ROOT / "bench/reader/items.json").read_text())["items"]
    rows = {n: sum(1 for _ in open(ROOT / "bench/reader_readings" / n, encoding="utf-8")) - 1 for n in READINGS}
    files = {str(f.relative_to(out)): {"sha256": sha(f), "bytes": f.stat().st_size} for f in sorted(out.rglob("*")) if f.is_file()}
    manifest = {"bundle": NAME, "built": time.strftime("%Y-%m-%dT%H:%M:%S"), "repo": "https://github.com/HenrikStelling/open-image-protocol",
                "repo_commit": commit, "frozen_tag": TAG, "frozen_commit": tag_commit, "registration": REGISTRATION, "registration_doi": REGISTRATION_DOI,
                "analysis_commit": ANALYSIS_COMMIT, "doi": a.doi or None, "readings": {n: {"rows": rows[n], "sha256": READINGS[n]} for n in READINGS},
                "items": len(items), "image_files": len({i["sha256"] for i in items}), "bundled_files": files,
                "notes": ["No image is bundled. `protocol/items.json` lists the sha256 of every image the readers saw; `bench/reader/build_set.py` rebuilds the set from the packages.",
                          "VinDr-CXR pixels and renders are Kaggle competition data and are not redistributed; the NIH and bone-scan packages are in the main bundle.",
                          "The reading files are append-only and unedited: every revision is a row, the practice block is included, the analysis uses the latest revision.",
                          "The analysis ran once, at the commit named here, after it had been committed and tested on synthetic files; `reports/reader-study-2026-12-27.md` is its unedited output.",
                          "The reading deviated from the registered protocol in several points. The record of the reading and of every deviation is kept in the repository, not in this archive, because it is still being completed: `docs/paper/RA-reader-protocol-freeze-2026-12-20.md` (sections 6 to 14); the results as handed to the manuscript: `docs/paper/RA-reader-study-results-2026-12-27.md`.",
                          "`protocol/set_key.json` holds local paths of the machine the set was built on; the package directory names in them identify the packages."]}
    (out / "MANIFEST.json").write_text(json.dumps(manifest, indent=1))
    (out / "README.md").write_text(f"""# OIP-Bench reader study, 2026-12 (supplement to the data bundle)

Human reference reading for the Open Image Protocol study: two radiologists and one nuclear medicine physician read {len(items)} items
on {manifest['image_files']} image files between 2026-12-20 and 2026-12-26. Protocol frozen at tag `{TAG}` (commit {tag_commit}) and registered
before the first reading: {REGISTRATION} (DOI {REGISTRATION_DOI}). Built {manifest['built']} from repository commit {commit}.
{('DOI: https://doi.org/' + a.doi) if a.doi else 'DOI: see the Zenodo record.'}

- `readings/`: `R1.csv` ({rows['R1.csv']} rows), `R2.csv` ({rows['R2.csv']} rows), `NM1.csv` ({rows['NM1.csv']} rows), the readers' answers as the reading
  sheet wrote them, under pseudonyms, with every revision; `README.md` says what the files are and four things to know,
  `DATA_DICTIONARY.md` describes every column, the block codes and the answer codes.
- `protocol/`: `PROTOCOL.md` (frozen), `items.json` (every item with the checksum of the image shown), `set_key.json` (item to
  package, package values; the readers did not see it), the one-page reader sheet (German) and the text of the OSF registration.
- `reports/`: `reader-study-2026-12-27.md` and `.json` (unedited output of the single run of `bench/reader_analysis.py` at commit
  {ANALYSIS_COMMIT[:7]}).

The reading deviated from the registered protocol in several points. The record of the reading and of every deviation is kept
in the repository, not in this archive, because it is still being completed: `docs/paper/RA-reader-protocol-freeze-2026-12-20.md`
(sections 6 to 14). The results as handed to the manuscript: `docs/paper/RA-reader-study-results-2026-12-27.md`. Read them at
repository commit {commit} or later.

No image is bundled. VinDr-CXR pixels are not redistributed; the NIH and bone-scan packages are in the main bundle.

Reproduce the report: check out the repository, then `python bench/reader_analysis.py --study --readings bench/reader_readings`.
The re-scoring also needs the paper's run directories (`replies/` of the main bundle) under `bench/results/`, and the CXAS column
the file `meta/chexmask/itw_cxas_100.json` of the main bundle under `bench/results/_chexmask/`.

Licence: readings, reports and protocol CC-BY-4.0.
""")
    z = out.parent / f"{NAME}.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(out.rglob("*")):
            if f.is_file():
                zf.write(f, f.relative_to(out.parent))
    print(f"{z.name}: {z.stat().st_size/1e6:.2f} MB | files: {len(files)} | readings rows: {rows}")


if __name__ == "__main__":
    main()
