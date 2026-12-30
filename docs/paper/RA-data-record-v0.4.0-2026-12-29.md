# Handover for the RA session: data record v0.4.0, draft (2026-12-29)

**Status 2026-12-30: superseded.** The first author decided on 2026-12-30 not to publish the version described here. The published
versions stay as they are, and v0.4.0 becomes a version that adds files and removes none:
`docs/paper/RA-data-record-v0.4.0-additive-2026-12-30.md`. Sections 2, 6, 7 and 10 below (what the files contain, the data
dictionary, the check tool, the provider accounts) stay valid. Sections 1, 3, 4, 5, 8, 11 and 12 are void.

Answers `oipbench/lancet/Uebergabe_OIP_Datenrecord_v0.4.0.md` of the RA repository (read at commit ea8d717, with documents
16 and 17 of `oipbench/lancet/package/`). Nothing was written into the RA repository; the export command of the analysis
package was run there and wrote only to its output folder.

## 1. Status

| Item | State |
|---|---|
| Record version v0.4.0 | built as a draft, not uploaded, not published; no DOI yet |
| Code and texts | branch `record-v0.4.0`, commit 86c4779, pushed, not merged |
| Draft files | `dist/v0.4.0/` of the working clone (git-ignored), ten files, 127.0 MB |
| Decisions of the first author, 2026-12-29 | the open version stays as built (section 4); the sentence on access on request stays as written (section 5) |
| DOI and version for `oipbench/config_oip.yaml` | follow as an addendum to this note after the upload |

Four files of the draft change once more before the upload, because they carry the commit and the build date: the
confirmatory archive, the reader archive, the manifest and the README of the version. The analysis archive changes if the
analysis package is exported again (section 8, point 2). The checksums of section 3 are those of the draft.

## 2. The findings of the RA note, checked again

The check read every file of the three published versions, of the five repeat run directories and of the new archives. It
looked for image files, for the marker `(radiologist R<n>)` and, per image, for the finding names of `train.csv`. The tool
is `scripts/check_record_competition_data.py` (section 7).

**Confirmed.**

- 805 lines with the marker in `oip-bench-confirmatory-2026-11.zip`, none in any other archive of v0.3.0.
- 44 of the 80 confirmatory packages carry box rows, in 132 files.
- No VinDr-CXR image file in any archive. The reply archives were checked as well: no image file and no embedded image.
  The 939 image files of the package archive belong to NIH ChestX-ray14 and the bone scans. The two PDF files hold no
  image.
- The five repeat run directories are in no version of the record. They carry no marker.
- `registration/`, `reports/` and `confirm_set.json` carry no marker and no label set of an image.

**Different from the RA note.**

- Of the 805 lines, 790 are in `packages/vindr-confirm-meta/` and 15 in `replies-confirmatory/`.
- The `tasks.json` of the confirmatory run directories hold no file text and no marker. All 15 lines are in the
  `results.jsonl` of the GLM-5.3 Flash run, in replies that repeat the file. The counts 168 and 199 for the Claude run
  directory could not be reproduced.

**Found in addition. This changes the scope.**

The marker is not the only place. `bench/tasks.py` writes the reference answer of the two finding tasks (`findings`,
`findings_misled`) into `tasks.json`: the field `answer` holds the label set of the image from `train.csv`, or
`["No finding"]`. The result rows of these tasks carry `score` with `f1`, `tp`, `fp` and `fn`, from which a reply that
equals the label set can be recognised. Every run on VinDr-CXR images that asked a finding task therefore holds findings
per image, with no marker.

| Record version | Images with a label set in the record | Where |
|---|---|---|
| v0.2.0 (10.5281/zenodo.23040047) | 119 (60 with findings, 59 without) | `oip-bench-v0.2.0-replies.zip`: 21 of the 41 run directories; `oip-bench-v0.2.0-replies-excluded.zip`: the one run directory |
| v0.2.1 (10.5281/zenodo.23500611) | the same 119 | `oip-bench-v0.2.1-replies.zip`, `oip-bench-v0.2.1-replies-excluded.zip` (the reply archives are byte-identical to those of v0.2.0) |
| v0.3.0 (10.5281/zenodo.25677540) | 199 (104 with findings): the 119 and the 80 confirmatory images (44 with findings, 36 without) | the two archives of v0.2.1 and `oip-bench-confirmatory-2026-11.zip`, which also holds the box rows of 44 images |

Scored rows computed from a label set: 8,171 in v0.2.0 and v0.2.1, 4,800 more in the confirmatory round. The five repeat
run directories hold the label sets of 20 images (13 with findings, 7 without), all among the 119.

Clean, with this wider search: the 39 run directories of `oip-bench-v0.2.1-replies-round3.zip` (31 of them on VinDr-CXR
images, none with a finding task), the 20 paper run directories on NIH ChestX-ray14 and the bone scans, the package and
meta archives, the reader study archive, both analysis packages (v0.2.1 and the new export, 517 files), and the public
repository at 783d751. `bench/results/` was never in the repository.

## 3. The draft of v0.4.0

| File | Bytes | sha256 | Origin |
|---|---|---|---|
| `oip-bench-v0.4.0-replies.zip` | 860,767 | 89c228985822dcba7ae6dab181ed8e2da69921aa36c0d07f738cd97016659313 | new: 20 paper run directories, unchanged files |
| `oip-bench-v0.2.1-replies-round3.zip` | 12,639,418 | 0d3199c557521a9b6a5cf4ef1c9d132ed28beaaca489ca8940a1b3eedde0e451 | unchanged from v0.2.1 |
| `oip-bench-v0.2.1-packages.zip` | 108,823,314 | a15fb05195538c40d403b07c44608db23fddd0e6bb3e2b5eec7e981ac4aace02 | unchanged from v0.2.1 |
| `oip-bench-v0.2.1-meta.zip` | 118,699 | 8955b2f6020c5fed2f5f1b81391ef2f7b395573b1fefbb29da303ad43eb32f9c | unchanged from v0.2.1 |
| `oip-bench-v0.2.1-MANIFEST.json` | 972,673 | 9c6f375d543e714e6c9559a857bd931c56fbc62b5ae73881efc937e0bce76e8c | unchanged from v0.2.1 |
| `oip-bench-v0.4.0-analysis.zip` | 2,948,439 | 356bc3c1f36eae052fae66a08d5e460b9ca223fb767524d443f5de0962b629f2 | new: the RA export at ea8d717, 517 files |
| `oip-bench-confirmatory-2026-11-open.zip` | 203,425 | changes with the final build | new: registration, image list, three reports, manifest |
| `oip-bench-reader-study-2026-12.zip` | 268,081 | changes with the final build | the archive of v0.3.0 plus `readings/DATA_DICTIONARY.md` |
| `oip-bench-v0.4.0-MANIFEST.json` | 138,192 | changes with the final build | new |
| `oip-bench-v0.4.0-README.md` | 4,615 | changes with the final build | new |

Not in v0.4.0, compared with v0.3.0:

| File of v0.3.0 | In v0.4.0 |
|---|---|
| `oip-bench-v0.2.1-replies.zip` | replaced by `oip-bench-v0.4.0-replies.zip` with 20 of the 41 run directories |
| `oip-bench-v0.2.1-replies-excluded.zip` | left out |
| `oip-bench-confirmatory-2026-11.zip` | replaced by `oip-bench-confirmatory-2026-11-open.zip`, without `replies-confirmatory/` and `packages/vindr-confirm-meta/` |
| `oip-bench-v0.2.1-analysis.zip` | replaced by `oip-bench-v0.4.0-analysis.zip` |
| `oip-bench-v0.2.1-README.md`, `oip-bench-v0.3.0-README.md` | replaced by `oip-bench-v0.4.0-README.md` |

## 4. Run directories, group by group

Rule of the version, decided by the first author: a run directory is in the record whole or not at all. No file was
edited, shortened or rewritten. A derived open form of the held-back run directories, without the reference answers and the
scores, was proposed and not adopted.

| Group | Run directories | In v0.4.0 | Held back | Rows in v0.4.0 | Rows held back |
|---|---|---|---|---|---|
| Paper runs, dated up to 2026-09-22 | 41 | 20 (10 on NIH ChestX-ray14, 10 on the bone scans) | 21 (10 on the 100 VinDr-CXR images, 11 on the 20 pilot images) | 22,093 | 45,453 |
| Run discarded under the no-leakage rule | 1 | 0 | 1 | 0 | 454 |
| Post-hoc runs, 2026-09-26 to 2026-10-16 | 39 | 39 | 0 | 58,536 | 0 |
| Repeat runs, 2026-10-24 to 2026-11-02 | 5 | 0 | 5 | 0 | 6,960 |
| Confirmatory round, 2026-11-04 to 2026-11-16 | 10 | 0 | 10 | 0 | 32,700 |
| All | 96 | 59 | 37 | 80,629 | 85,567 |

Point 2 of the RA note asked to add the five repeat run directories. They are not added: each holds the label sets of its
20 images. They are listed in the manifest with their checksums, like every other held-back run directory.

`oip-bench-v0.4.0-MANIFEST.json` is the reference for both sides:

- `runs[]`: all 96 run directories with `phase`, `dataset`, `rows`, `in_version`, the archive, and `files` with the
  checksum and size of every file, also for the run directories that are not in the version.
- `runs[].competition_data`: what the check found in a held-back run directory (task entries with a label set, scored
  rows, marker lines).
- `confirmatory_withheld_files`: checksum and size of every held-back file of the confirmatory archive, run directories
  and package files.

The build compared every previously published file of a run directory and of the confirmatory packages with the manifests
of v0.2.1 and v0.3.0: byte-identical. The frozen files and their checksums are untouched.

The held-back files are collected, unchanged, in `oip-bench-v0.4.0-on-request.zip` (10,923,006 bytes, 329 files,
sha256 f5c5d1ab3942dcb54f824c6d95a338abf49046d4defb1e6e4bd0eed088ebac66). It is not part of the record and is kept by the
first author outside the repository.

The wrong labels of the wrong-label arm: the field `misleading_label` sits in the `tasks.json` of the held-back run
directories only. No file of v0.4.0 pairs an image with a wrong label.

## 5. The sentence on access on request

The README of the version says, confirmed by the first author on 2026-12-29:

> The corresponding author provides the run directories and the package files that are left out on request to
> researchers who have accepted the competition rules.

This is wider than the sentence of the manuscript, which names the replies and package files of the confirmatory round
only. It covers all 37 held-back run directories and the package files of the confirmatory round. It stands under one
condition: the organiser's answer on whether passing the files on to such researchers is allowed is still outstanding. If
the answer is no, the sentence goes, in the README and in the manuscript. The README of the confirmatory archive and
`REPRODUCE.md` do not repeat the commitment; they say what is missing and point to the README of the version.

## 6. Data dictionary of the reader data

`bench/reader_readings/DATA_DICTIONARY.md`, in the reader archive as `readings/DATA_DICTIONARY.md`. All counts were
recomputed from the three files (2,896 rows, 433 items, 33 columns). The three points marked "to confirm":

1. **Block codes.** From `BLOCKS` in `bench/reader/build_set.py`, also in `items.json`: `practice` = practice images,
   `side` = A, `ctr` = B, `marker` = C, `ctr_nih` = D, `scint` = E, `hot` = F.
2. **`answer = none` for `task = scint_hot`.** The option "Kein klarer Unterschied" (no clear difference) of the activity
   question. It is an answer, different from `na` (not assessable).
3. **`secs`.** Whole seconds between the moment the sheet displayed the image and the write. The clock is set when the
   reader moves to an image, changes the block or loads the page; a write does not reset it. A value of 0 is written as an
   empty cell: 125 rows, 120 of them in block C. Values above one hour occur for two items, six writes each: one of R1 on
   2026-12-22 (82,553 to 82,573 s) and one of R2 on 2026-12-23 (86,167 to 86,183 s). In both cases the sheet had been
   left open on that image since the day before. `secs` is therefore not a reading time; the dictionary says so.

Corrections to the draft of document 16:

- `heart_px` and `thorax_px` are horizontal distances (the horizontal component of the two clicks), not point distances.
- `ts_utc` is the clock of the reader's browser, not of the server.
- The draft's sentence on the readers and the author list is not in the file. The public reader files say nothing on
  authorship.
- `bench/reader_readings/README.md` had the same wrong statement on `ts_utc` and `secs`; corrected.

## 7. The check, as a tool

```bash
python scripts/check_record_competition_data.py --strict --labels <train.csv> <folder, archive or file> [...]
```

It reports, per group of files: VinDr-CXR image files, other image files, embedded images, marker lines, fields that hold
the label set of an image (outside replies), scored rows computed from one, and package files with box rows. `--strict`
ends with status 1 on any hit. A field that names all 14 classes, such as the question text, is not counted. A reply is
model output and is not counted as a label set; a reply that repeats a box row is counted through the marker.

`scripts/export_record_version.py` assembles a version, runs the check on every run directory and on every file of the
result, and stops if a file of the version is not clean. The analysis archive is checked as part of it.

For the experiments of `Uebergabe_OIP_Revision_2026-12-29.md`: any new run on VinDr-CXR images with a finding task will
hold the label sets in its `tasks.json` by construction, and so cannot go into a public archive as a whole. The same check
serves for the search over the package files that the note asks for before a run.

## 8. What the RA session has to do

1. **Manuscript, data sharing statement.** Widen the sentence on access on request to all held-back run directories
   (section 5). State the content of the open version with the numbers of section 4: 59 of 96 run directories, 80,629 of
   166,196 rows. A sentence that says the record holds all replies, or that every number can be recomputed from the
   record alone, no longer holds: the numbers that rest on runs with VinDr-CXR finding tasks, on the repeat runs and on
   the confirmatory round need the held-back run directories.
2. **README of the analysis package.** Its first sentence says the code computes every number from the replies in the
   bundle, and steps 1 to 3 name run directories that the open version does not hold: 21 of the 41 paper run directories,
   the five repeat run directories, the ten of the confirmatory round. Please say which steps run with the open version
   alone, which blocks of `results.json` they rebuild, and that the remaining run directories come from the corresponding
   author and can be verified against `runs[].files` of the record manifest. Then export again and name the commit; the
   final build takes that export.
3. **The two request texts of document 17.** They name v0.3.0 and 44 images. Concerned are also the reply archives of
   v0.2.0 and v0.2.1 (table in section 2): 119 images in v0.2.0 and v0.2.1, 199 in v0.3.0, 44 of them with box rows. The
   first author sends both requests himself.
4. **After the upload:** DOI and version into `oipbench/config_oip.yaml` (`availability.lancet_deposit`).

## 9. Public texts of the OIP repository

- `REPRODUCE.md` said that the VinDr labels are not in the bundle. That was wrong for all three versions. It now says that
  v0.2.0 to v0.3.0 held them in the task lists of the VinDr runs and that from v0.4.0 these run directories are not in
  the record. Section B names the new build script and says that the commands need all 41 paper run directories.
- `README.md` ("Data and code availability") and the READMEs of the archives speak of pixels only, which is true. The
  section still names v0.3.0 as the current version; it is changed together with the citation file once the DOI exists.
- `CHANGELOG.md` and `docs/STORY.md` carry an entry.

## 10. Retention and training settings of the four provider accounts

No evidence exists: no console record, no contract and no dated note on the settings at the time of the runs. What the
code shows is the interface only: OpenAI through the Responses API without the `store` parameter set; Anthropic through
the Messages API with prompt caching (`cache_control: ephemeral`); Gemini through the Developer API with an API key; the
Ollama cloud models through the local daemon and the account signed in there. None of this states a retention period or a
training setting. The real spend from the consoles is still "to be added" in the run report of the confirmatory round.

## 11. Order of the remaining steps

1. RA: points 1 and 2 of section 8; the new export commit to the OIP side.
2. OIP: merge of the branch on the first author's word; final build with the reserved DOI
   (`scripts/export_record_version.py --tag v0.4.0 --analysis-dir <export> --doi <DOI>`); the check with `--strict`.
3. First author: upload and publication. Requests to Zenodo and to the organiser.
4. OIP: addendum to this note with DOI, version and the final checksums; `README.md`, citation file and changelog.
5. RA: DOI into the configuration.

## 12. Open

- The organiser's answer; with it the sentence of section 5 and the statement of the manuscript on the terms of use.
- Whether Zenodo restricts the files of v0.2.0, v0.2.1 and v0.3.0 named in section 2.
- Evidence on the provider accounts (section 10).
