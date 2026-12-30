# Handover for the RA session: data record v0.4.0 adds files and removes none (2026-12-30)

Replaces `docs/paper/RA-data-record-v0.4.0-2026-12-29.md` where that note describes a version without the VinDr-CXR run
directories. Nothing was written into the RA repository. Nothing was uploaded; the draft is on the first author's machine.

**Status, later on 2026-12-30: published.** v0.4.0 is public at https://doi.org/10.5281/zenodo.25787416. Section 7 gives the DOI,
the final checksums and what is left for RA. Sections 2 and 5 describe the draft and the order of steps before the upload.

**Status, 2026-12-30, 13:22 CET: v0.4.1 is published** at https://doi.org/10.5281/zenodo.25790666 and is the current
version. It is v0.4.0 plus the extended tables of the article. Section 8 gives the DOI, the checksums and what is left for RA.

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

## 7. Addendum: v0.4.0 is published

| | |
|---|---|
| DOI of the version | 10.5281/zenodo.25787416 (https://doi.org/10.5281/zenodo.25787416) |
| All versions | 10.5281/zenodo.23040046 |
| Version, date | v0.4.0, published 2026-12-30 by the first author |
| Type, access, licence | dataset, open, CC-BY-4.0 with the exception stated in the README of the version (section 3) |
| Files | 16, 139,640,714 bytes |
| Built from | this repository at commit 0534ef4; analysis package exported from the RA repository at commit eb0756c |

The eleven files of v0.3.0 were imported into the new version on Zenodo and are byte for byte the published ones. The five
new files:

| file | bytes | sha256 | md5 (as Zenodo states it) |
|---|---|---|---|
| `oip-bench-v0.4.0-analysis.zip` | 2,992,421 | 1b48276b903cbfea8036aec22569549d8c1ecdde0288bd35f9fc0298e61e2a1e | 0f653313f58430932f8d31772e6a2465 |
| `oip-bench-v0.4.0-replies-repeats.zip` | 1,122,265 | e193647aa0f0361b2ea53b82ba4e0580b20c1c604aa12147cdff30db1c21ed20 | 0289e24d084ce92aa3b4c8d882f5aa7e |
| `oip-bench-v0.4.0-reader-data-dictionary.md` | 8,602 | db7e15fef6cac570a39d93b3560b451062615751b80ac0d6ff52fded66282ccb | 23f658e3cbb9067707e4573649382fe9 |
| `oip-bench-v0.4.0-MANIFEST.json` | 85,628 | 982f3e44886757f1d595e2ad9ab4773fcd1bb3fe92dabc99d90be978fa0df529 | 75e982b954accc75332f1ebda0f4aca3 |
| `oip-bench-v0.4.0-README.md` | 3,914 | 1e2fbaf347990c15118247bbd59bcba69820fcc5961ccde39351907e49491047 | 0abc9ddd1ef491583bf6493d5cbb1b34 |

Check after publication: the public record was read through the Zenodo API and compared with the local files; all 16 md5
values and sizes are equal.

Against the draft of section 2 only the analysis archive, the manifest and the README differ. The analysis archive is the
export at eb0756c (524 files). It now carries `oipbench/data/raw/review_2026-12-28/box_rows.json`, which names the finding
rows of the 44 confirmatory packages; the manifest lists the archive with 44 images accordingly. The counts of section 3
are unchanged: findings of 199 VinDr-CXR images in all, 14,170 scored result rows, 805 lines with a box row, no pixel data.

Left for RA:

1. `availability.lancet_deposit` in `oipbench/config_oip.yaml`: 10.5281/zenodo.25787416.
2. The data sharing statement cites this DOI.
3. If the analysis or its README changes again before the submission, the archive in the record no longer equals the
   state of the manuscript; that would need a further version of the record.

## 8. Addendum: v0.4.1 is published

v0.4.1 adds one document to v0.4.0 and removes nothing. The Data sharing statement of the article says that extended
tables are in the record, and the appendix cites their tables as X<n>; v0.4.0 did not hold that document.

| | |
|---|---|
| DOI of the version | 10.5281/zenodo.25790666 (https://doi.org/10.5281/zenodo.25790666) |
| All versions | 10.5281/zenodo.23040046 |
| Version, date | v0.4.1, published 2026-12-30 (12:22 UTC, 13:22 CET) |
| Type, access, licence | dataset, open, CC-BY-4.0 with the exception stated in the README of the version (unchanged wording) |
| Files | 19, 139,970,931 bytes |
| Built from | this repository at commit cd13383 (`scripts/export_record_version.py --extended-tables`); the PDF is `oipbench/PAPER/extended_tables_oip_lancet.pdf` of the RA repository at commit 030fc29, byte for byte |

The sixteen files of v0.4.0 were imported into the new version on Zenodo and are byte for byte the published ones (md5 and
size compared with the public record of v0.4.0 before the build and with the public record of v0.4.1 after publication).
The three new files:

| file | bytes | sha256 | md5 (as Zenodo states it) |
|---|---|---|---|
| `oip-bench-v0.4.1-extended-tables.pdf` | 236,885 | dbe37fcad23c89b4140193948901c86fd65f85e5253481cc34c25ab0860ad117 | 77423c21a73ff211d5107b5dfbeef1a3 |
| `oip-bench-v0.4.1-MANIFEST.json` | 89,350 | 76071855d28652f2f682e1030905af5d88de4b5ef6813b3dd84888d035377b95 | 1d10aec22f2b63663a20df2b7ba0a198 |
| `oip-bench-v0.4.1-README.md` | 3,982 | 330f47ae29c36d342f6ac1552f8827802b62febe638ca98a31d88805d61c29f4 | dad85a3289ad770dcbc15e3cb3b29a16 |

The PDF (41 pages) heads its tables "Extended Table X<n>", so a citation X<n> of the article, the appendix or the
checklists names a table of the document. It was built from the results file that the analysis package holds
(`oipbench/RESULTS/oip/results.json`, sha256 763614aab7d497334670eb515a47062f05a8913c1851ac5d2f59289ec201bfe3 in the
package and at RA commit 030fc29). Two earlier builds of the PDF (RA commits 78607be and 46cd621) were replaced before
the upload and are in no version of the record.

The analysis package is `oip-bench-v0.4.0-analysis.zip`, unchanged; it was not exported again. Two of its files differ
from the RA repository at 030fc29: `oipbench/config_oip.yaml` (the block on availability, which now names the record and
the terms of NIH ChestX-ray14) and `oipbench/tools/make_short_appendix.py` (assembles the short appendix). RA judged on
2026-12-30 that neither is read by the analysis code and that the package stays as published.

What the check reads in v0.4.1: `scripts/check_record_competition_data.py` now reads a PDF as its text. In the extended
tables it finds no statement about a single VinDr-CXR image, and the document embeds no image; its example reference file
is that of one NIH ChestX-ray14 image. Read as text for the first time, the two PDFs inside the archives of v0.3.0 (the
registration of the confirmatory round and the reader information) hold nothing either. The counts of section 3 are
unchanged: findings of 199 VinDr-CXR images, 14,170 scored result rows, 805 lines with a box row, no pixel data.

Left for RA:

1. `availability.lancet_deposit` in `oipbench/config_oip.yaml`: 10.5281/zenodo.25790666, version v0.4.1, available from
   30 December 2026.
2. The Data sharing statement cites this DOI and version.
3. If the extended tables, the analysis or its README change again before the submission, the record no longer equals the
   state of the manuscript; that would need a further version of the record.

