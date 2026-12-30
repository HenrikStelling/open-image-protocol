# Changelog

All notable changes to the specification, the reference implementation and the benchmark. Versions of the parts are tracked separately because they move at different speeds:

| Part | Version | Where |
|---|---|---|
| specification | 0.1 draft | `spec/oip-v0.1-draft.md`, `oip.version` in every manifest |
| manifest schema | 0.1 | `spec/schemas/oip-manifest.schema.json` |
| reference-file template | 0.2.1 (0.2 + the estimation caution of OEP-002; verification cues of the 0.3 draft remain behind a flag) | `src/oip/context.py` `TEMPLATE_VERSION` |
| Python package | 0.2.1 | `pyproject.toml`, `provenance.producer_version` in every manifest |
| benchmark scorer | 0.3 | `bench/score.py` `SCORER_VERSION`, recorded per row |
| harness commit used for the paper runs | 050769a | `run_meta.json` (runs from 2026-09-26), otherwise by run date |

## Unreleased

- Data record v0.4.1, draft (2026-12-30): `scripts/export_record_version.py --extended-tables PDF --ra-commit C` builds a version that is v0.4.0 byte for byte (md5 of the sixteen files compared with the published record) plus the extended tables of the article as one PDF, a manifest and a README; the analysis package is not exported again. `scripts/check_record_competition_data.py` now reads a PDF as its text (`pdftotext -layout`) and counts images embedded in it; before, a PDF was counted as binary and not read. Read this way, the two PDFs of the published archives and the extended tables hold no statement about a single VinDr-CXR image; the counts of the version equal those of v0.4.0. `REPRODUCE.md`: a sentence left from the unpublished draft of v0.4.0 ("from v0.4.0 these run directories are not in the record") corrected. Test: `tests/test_record_check.py`.
- Data bundle v0.4.0 published on Zenodo (2026-12-30): https://doi.org/10.5281/zenodo.25787416, latest version of the data line (all versions 10.5281/zenodo.23040046). Sixteen files: the eleven of v0.3.0 byte for byte, the analysis package of the article, the five repeat run directories, the data dictionary of the reading files, a manifest and a README. Built by `scripts/export_record_version.py --additive` at commit 0534ef4; the public record was compared with the local files (all md5 equal).
- Data record v0.4.0, changed plan (2026-12-30): the first author keeps the published versions unchanged; v0.4.0 adds files and removes none. `scripts/export_record_version.py --additive` copies the eleven files of v0.3.0 byte for byte (md5 compared with the published record), adds the analysis package, the five repeat run directories and the reader data dictionary, and writes the result of `scripts/check_record_competition_data.py` into the manifest and README. The earlier draft that left out the VinDr-CXR run directories was not published. `REPRODUCE.md` section B corrected; note for RA in `docs/paper/RA-data-record-v0.4.0-additive-2026-12-30.md`.
- Human check of the wrong-label replies (2026-12-30): the first author read the 47 replies re-classified on 2026-12-28 and the 23 paper-run replies set aside by the cut-off rule. All 47 readings confirmed; 10 of the 23 contain an answer. GLM-5.3 Flash, paper run, OIP file: 43/100 to 47/100 after reading (36/100 by the rule, 71/100 by scorer 0.3). Judgments in `docs/reports/review-2026-12-30-wrong-label-human-check.json`, note for RA in `docs/paper/RA-review-answers-addendum-2026-12-30.md`. No model call, frozen code unchanged.
- Data record (2026-12-29): `scripts/check_record_competition_data.py` reads files meant for the public record for VinDr-CXR competition data (pixels, box rows of the training set, the label set of an image as a task's reference answer, scores computed from it); tests in `bench/test_check_record.py`. `scripts/export_record_version.py` assembles a record version in one folder, takes a run directory whole or not at all, and refuses a file that does not pass the check. `scripts/export_confirmatory_bundle.py --open` builds the confirmatory archive without run directories and package files and lists their checksums. Reader study: `bench/reader_readings/DATA_DICTIONARY.md` (columns, block codes, answer codes, the `secs` column); the readings README said `ts_utc` was the server's time, it is the browser's. Found: the task lists of the VinDr runs carry each image's label set, so the record versions v0.2.0 to v0.3.0 hold labels of single images.
- Review answers (2026-12-28): `docs/paper/RA-review-answers-2026-12-28.md` answers the points of an independent referee report on the Lancet draft that need this repository. Post hoc re-tabulations of frozen replies in `bench/review_sensitivity.py` (report `docs/reports/review-sensitivity-2026-12-28.md`); no model call, frozen code unchanged. Found on the way: 44 of the 80 confirmatory packages name the image's true findings in the reference file (radiologist box rows from the conversion store; the draw script has no leak check), which confounds the registered wrong-label results; the scorer counts labels that glm-5.3-flash names only to reject as adopted. Pixel-side orientation check run on 90 further images (`docs/reports/orientation-pixel-check-confirm-90-2026-12-28.md`).

- Data bundle v0.3.0 published on Zenodo (2026-12-27): https://doi.org/10.5281/zenodo.25677540, in the line of the v0.2.0 bundle (all versions 10.5281/zenodo.23040046). It adds the confirmatory round (`scripts/export_confirmatory_bundle.py`) and the reader study (`scripts/export_reader_bundle.py`) to the unchanged v0.2.1 files.

- Reader study read and analysed (2026-12-20 to 2026-12-27): analysis `bench/reader_analysis.py` with `bench/reader_stats.py`, committed before the key was opened; report of the single run `docs/reports/reader-study-2026-12-27.md`; reading files under the readers' pseudonyms in `bench/reader_readings/`; deviations and the record of the run in `docs/paper/RA-reader-protocol-freeze-2026-12-20.md`, sections 6 to 14.

- Reader study: protocol 1.0 frozen on 2026-12-20 at tag `reader-protocol-1.0` (`bench/reader/PROTOCOL.md`, English; ethics committee assessment 251/26 of 2026-12-18 in section 7; freeze record in section 10). No reading had taken place. The German `PROTOKOLL.md` stays as the historical version.

Documentation only, from the co-author review of 2026-10-23 (`docs/paper/coauthor-review-2026-10-23-actions.md`):
- Vision and specification state the position relative to DICOM (derived from it, not a replacement; input side, findings excluded), that OIP is a protocol and schema with the `.oip` directory as one transport, the one-package-one-image limit, and the planned transports (OIP in DICOM, service response, viewer export), none implemented.
- Manifest rule 8: layers L3 and L4 carry no detection of their own; every region and measurement names its tool and version, and its assertion level follows from the tool.
- `bench/README.md`: how the misleading label was drawn in the paper run and where it is stored; what the harness records about model identity, the two retired cloud tags and the observed drift.
- Bench: reader study tooling (`bench/reader/`): blind reading sheet (local server, append-only CSV per reader), set builder with sha256 item list, merge script, and the reading protocol with measurement definitions and analysis plan (`PROTOKOLL.md`) for the human reference reading of the Lancet revision. Protocol 0.2 (2026-11-04): the blinding is stated as procedural (the key file and the package values are public as part of the open data), readers attest after the reading that they looked nothing up, the sheet shows a running number instead of the item id.
- Bench: confirmatory-round tooling (`bench/confirm/`): deterministic draw of fresh VinDr packages with a sha256 list (`draw_set.py`, `confirm_set.json`) and the frozen pre-registered analysis (`analyze.py`); registration draft `docs/paper/preregistration-draft-2026-11-02.md` (six directional statements with thresholds from the exploratory data, n = 80, power table, procedure and cost). Thresholds and n approved by the owner and the set drawn on 2026-11-02 (728 eligible of 1,000, 80 + 10 reserve, hash list in `confirm_set.json`); reader study gains its practice block (3 VinDr packages outside every set). Registered on OSF on 2026-11-03 (https://osf.io/9rxbk, public; OSF copy of the text `docs/paper/preregistration-confirmatory-2026-11-03-osf.md`, form text `docs/paper/osf-form-text-2026-11-03.md`).
- Confirmatory round run 2026-11-04 to 11-16 (registration https://osf.io/9rxbk): ten lanes, 80 fresh VinDr images, three replies per item for every model (kimi-k3 closed 2026-11-16). Final analysis `docs/reports/confirmatory-2026-11-17.md` (H1b, H2b, H3b confirmed; H1a, H2a, H3a not confirmed; primary tables identical to the interim output `confirmatory-2026-11-06.md`), run report with deviations and spend `docs/reports/confirmatory-2026-11-17-run.md`, RA addendum `docs/paper/RA-confirmatory-addendum-2026-11-17.md`.
- Bench: `repeat_report.py` and the repeat subset of 2026-10-24 (`docs/reports/repeat-subset-2026-10-24.md`): three replies per item on 20 VinDr paper packages for seven Ollama models, claude, gpt and gemini (6,960 replies); full-file fact cells identical across repeats for eight of ten models, image-only size cells and wrong-label adoption move by 3–4 items in 20.

## 0.2.1 (2026-10-20): round 3a closed, the measurements cross-checked, the CTR denominator settled

Source code of this release: https://doi.org/10.5281/zenodo.23490342 (GitHub release v0.2.1, archived by Zenodo; concept DOI 10.5281/zenodo.23052074). Frozen benchmark replies: the v0.2.0 bundle (10.5281/zenodo.23040047) still holds the paper runs only; the round-3 replies go into its next version.

### Specification and reference file
- Measurement `validation_status` gains `cross_checked`, with a `cross_check` record (source, version, DOI, date, study-level agreement: n, Lin's CCC, bias, limits of agreement, share within 10 %; the source's value and mask overlap for this image). The reference file spells the record out in the measurements table. Applied to the paper package stores after the CheXmask 1.0.0 comparison (VinDr-100: thorax width CCC 0.99, heart width CCC 0.90 with the package 4 % narrower, CTR CCC 0.76 with the package 0.023 lower; NIH-50: 0.97 / 0.79 / 0.80). `validated` remains reserved for phantom, reference or expert measurements.
- CTR denominator settled (D-034): the lung-union thoracic width equals the inner rib margin from CXAS masks within 2–3 % on 100 images; the package CTR separates the VinDr cardiomegaly label with AUC 0.95; `anatomy_cxas.internal_thoracic_width_px` rewritten (q25 / v2 conventions), `bench/itw_cxas_eval.py`.
- Bench round 3a (four-cell orientation conflict design, marker-masked render, label-reading control, three replies per cell; D-032), the runtime experiment (D-033: the Metal workaround is dropped) and the CheXmask validation script `bench/chexmask_validate.py`.

## 0.2.0 (2026-09-29): the state of the paper, its audits and the first benchmark-driven revisions

Source code of this release: https://doi.org/10.5281/zenodo.23052075 · frozen benchmark replies and packages: https://doi.org/10.5281/zenodo.23040047

### Specification and reference file
- OEP-001 / D-027: external labels and report text are omitted from `context.md` by default; when requested, cautions precede them and they carry unverified-label wording (template 0.2). Evidence: the benchmark's misleading-text test.
- OEP-002 / D-031: the estimation caution ("judge it directly from the picture, do not compute it from pixel coordinates you estimate yourself") is on by default (template 0.2.1); it repairs the L0–L2 CTR drop on low-confidence spacing for the three of seven Ollama models that showed it and changes nothing for the others. The low-confidence-scale guard was not adopted (it cost cardiac-width answers).
- D-029: pixel-side orientation check `oip check` (`quality.checks[]`, flag `orientation_pixel_inconsistent`), two-pass and prior-free; schema extended. 94 of 100 mirrored packages decided, 0 wrong.
- OEP-003/004 (verification cues, a "how to use this file" instruction, a self-check mirror item; template 0.3 draft behind a flag): no effect on the frontier models, a net cost for the two small local models, one open model moved +16 points; not adopted as default. Round 3 closed on eleven models.
- OEP-005 / D-030: an encoder-safe inspection sheet (1536 px, large R/L badges, heart inset, ruler) does not change whether models check the pixels; not adopted, the render stays optional and non-normative.
- Deterministic package identity under `SOURCE_DATE_EPOCH` (`src/oip/identity.py`); example packages are byte-reproducible.

### Reference implementation
- Non-DICOM adapter (PNG plus dataset metadata) for NIH ChestX-ray14; planar scintigraphy adapter for stretched 16-bit PNG bone scans with count recovery.
- Chest anatomy adapter (TorchXRayVision PSPNet): regions, marks, CTR, cardiac and thoracic width; CXAS bridge in an isolated venv as a second source.
- CLI verbs `describe`, `validate`, `convert`, `window`, `crop`, `overlay`, `measure`, `check`; the MCP server remains a stub.
- All machine-specific paths moved to environment variables (`OIP_KAGGLE_CACHE`, `OIP_BENCH_DIR`, `OIP_VINDR_LABELS`, `OIP_CXAS_PYTHON`); optional dependency groups `measure`, `bench`, `all`; CI on GitHub Actions.

### Benchmark (OIP-Bench)
- Harness v2: layer ablation (`ctx_l1`), annotated-render tasks (heart mark, mark side), balanced flip check, misleading test through the shipped template, abstention and cost capture; NM task set; no-leakage rule and leak check.
- Paper run: 11 models × 3 sets (VinDr-100, NIH-50, 40 bone scans), 60,483 replies, frozen; scoreboard `bench/report.py`; statistics `bench/paper_stats.py`.
- Scorer 0.3 after the independent audits: abstention flag independent of correctness, centimetre answers normalised, flip parser reads the final line and more negations, reasoning before `</think>` not scored, abstention pattern narrowed. `bench/rescore.py` keeps the previous score per row and writes a diff report.
- Run provenance: `run_meta.json` and per-row harness commit and scorer version; Ollama thinking text separated from the answer and `done_reason` recorded per row; one-cloud-model-at-a-time lock.
- Ablation conditions for OEP-002 to OEP-005 (`raw_ctl`, `ctx_l1_ctl`, `ctx_l1_oep2`, `ctx_l1_oep2e`, `ctx_ctl`, `ctx_cue`, `ctx_instr`, `ctx_cue_instr`, render-probe conditions) with their own names, so the paper's cells are never overwritten by the latest-run rule; reports under `docs/reports/`.

### Documentation and release
- `REPRODUCE.md` (four levels), `docs/README.md` (documentation map), `CITATION.cff`, `LICENSE-docs.md`, release bundle script for Zenodo (`scripts/export_release_bundle.py`).

## 0.1.0 (2026-09-08)
- First public structure: specification draft, JSON Schema, converter for DX/CR, NM multi-frame and single-frame CT/MR, renders, reference file (template 0.1), synthetic phantoms with exact truth, example packages, Tier-0 tests.
