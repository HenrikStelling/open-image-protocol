# Handover for the RA session: data record v0.4.0 adds files and removes none (2026-12-30)

Replaces `docs/paper/RA-data-record-v0.4.0-2026-12-29.md` where that note describes a version without the VinDr-CXR run
directories. Nothing was written into the RA repository. Nothing was uploaded; the draft is on the first author's machine.

## 1. The decision

Decided by the first author on 2026-12-30:

1. The published versions v0.2.0, v0.2.1 and v0.3.0 stay as they are. No request to restrict a file goes to Zenodo and no
   request goes to the organiser of the competition.
2. v0.4.0 is a version that adds files to v0.3.0 and removes none.
3. His reason: he does not read section 7.B of the competition rules as broken by these files; the data are used in academic
   research, which section 7.A allows, and not for model training.

What the files contain has not changed and is not in dispute: section 2 of the note of 2026-12-29 stays valid. The check
tool now reports instead of deciding what enters, and the version says in its README and manifest what it holds (section 3).

## 2. The draft

`dist/v0.4.0/` of the working clone (git-ignored), 16 files, 139.6 MB. Built by
`python scripts/export_record_version.py --additive --tag v0.4.0 --analysis-dir <export> [--doi <DOI>]`.

| file | origin | bytes | sha256 |
|---|---|---|---|
| the eleven files of v0.3.0 | unchanged; md5 of each compared with the published record 10.5281/zenodo.25677540 | 135,427,884 | as published |
| `oip-bench-v0.4.0-analysis.zip` | new: the analysis package exported from the RA repository at ea8d717, 517 files | 2,948,439 | 356bc3c1f36eae052fae66a08d5e460b9ca223fb767524d443f5de0962b629f2 |
| `oip-bench-v0.4.0-replies-repeats.zip` | new: the five repeat run directories, 15 files, 6,960 rows | 1,122,265 | e193647aa0f0361b2ea53b82ba4e0580b20c1c604aa12147cdff30db1c21ed20 |
| `oip-bench-v0.4.0-reader-data-dictionary.md` | new: copy of `bench/reader_readings/DATA_DICTIONARY.md` | 8,602 | db7e15fef6cac570a39d93b3560b451062615751b80ac0d6ff52fded66282ccb |
| `oip-bench-v0.4.0-MANIFEST.json` | new; changes with the final build (commit, date, DOI) | | |
| `oip-bench-v0.4.0-README.md` | new; changes with the final build (DOI) | | |

Where the 96 run directories of the study are:

| group | run directories | rows | archive |
|---|---|---|---|
| paper runs (dated up to 2026-09-22) | 41 | 67,546 | `oip-bench-v0.2.1-replies.zip` |
| run discarded under the no-leakage rule | 1 | 454 | `oip-bench-v0.2.1-replies-excluded.zip` |
| post-hoc runs | 39 | 58,536 | `oip-bench-v0.2.1-replies-round3.zip` |
| repeat runs | 5 | 6,960 | `oip-bench-v0.4.0-replies-repeats.zip` |
| confirmatory round | 10 | 32,700 | `oip-bench-confirmatory-2026-11.zip` |
| total | 96 | 166,196 | |

The reader archive stays the file published in v0.3.0, so the data dictionary is a file of its own and is not inside
that archive. The analysis archive of v0.2.1 stays in the record; the README says that the new one supersedes it.

## 3. What the version says about VinDr-CXR

`scripts/check_record_competition_data.py` read every file of the draft. Result, written into the manifest (`check`) and
summarised in the README:

| | count |
|---|---|
| files with VinDr-CXR pixel data | 0 |
| VinDr-CXR images whose findings a file states | 199 |
| result rows with a score computed from the reference answer | 14,170 (paper runs 8,071, discarded run 100, repeat runs 1,199, confirmatory round 4,800) |
| lines with a box row of the training set | 805, all in the confirmatory archive |
| package files that name a finding | 132, all in the confirmatory archive |

The repeat run directories add no image: they run on 20 of the 100 images of the paper set.

The README of the version carries one sentence that needs the first author's approval before the upload: the statements
about single VinDr-CXR images are not covered by the CC-BY-4.0 licence of the record and remain subject to the competition
rules. The record as a whole is published under CC-BY-4.0, which allows commercial use; the rules allow non-commercial use
only. Without that sentence the licence of the record would say more than the rules give.

## 4. What RA has to do

1. **Data sharing statement.** All run directories the analysis reads are in the record from v0.4.0 on. The sentence on
   access on request, written for the earlier draft, goes. The statement must not say that findings of VinDr-CXR images
   are withheld. It can say that no VinDr-CXR image is in the record and that the images are obtained from the competition.
2. **README of the analysis package.** Its steps 1 to 3 now match the record again (replies, round 3 with the repeat runs,
   confirmatory round). Name the archives: `oip-bench-v0.2.1-replies.zip`, `oip-bench-v0.2.1-replies-round3.zip`,
   `oip-bench-v0.4.0-replies-repeats.zip`, `oip-bench-confirmatory-2026-11.zip`. If the README was already adapted to the
   earlier draft, take that back. Its paragraph "Not bundled, on purpose" says that the finding rows of the packages may not
   be passed on; the confirmatory archive of the record holds those rows. The wording of that paragraph has to fit the
   decision of section 1; that is for the first author and RA.
3. **Document 17 and the task list.** The request to Zenodo and the request to the organiser are dropped by the decision
   of section 1.
4. **Statement on the terms of use of VinDr-CXR in the manuscript.** Stays with the first author.
5. **Export the analysis package again** after the last change to the analysis or its README (the addendum of 2026-12-30
   on the wrong-label replies changes one number), and name the commit. The final build takes that export.
6. **DOI.** `availability.lancet_deposit` in `oipbench/config_oip.yaml` gets the DOI of v0.4.0 once it is reserved.

## 5. Order of the remaining steps

1. RA exports the analysis package again and names the commit.
2. The first author approves or changes the licence sentence of section 3 and reserves the DOI (new version of
   10.5281/zenodo.25677540, saved as a draft).
3. Final build with `--doi`; file list with the final checksums to the first author.
4. The first author adds the five new files to the Zenodo draft, which already carries the eleven files of v0.3.0, and
   publishes.
5. Addendum to this note with DOI, version and final checksums; `README.md` ("Data and code availability"), the citation
   file and the changelog follow.

## 6. What stays from the earlier work

- The check tool and its tests, unchanged.
- The export without `--additive` still builds the version that leaves the VinDr-CXR run directories out. Its draft of
  2026-12-29 is kept on the first author's machine and is not published.
- The data dictionary and the corrections to `bench/reader_readings/README.md` and `REPRODUCE.md` of 2026-12-29.
- No evidence exists on the retention or training settings of the provider accounts (section 10 of the earlier note).
