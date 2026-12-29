# Reading files of the reader study

The three files are the readers' answers as the reading sheet wrote them (`bench/reader/serve.py`), published under the
readers' pseudonyms as section 7 of the reader protocol says (`bench/reader/PROTOCOL.md`, registered at
https://osf.io/jzsfp before the first reading). They are byte-identical copies of the files the analysis ran on.

| File | Reader | Blocks | Rows | sha256 |
|---|---|---|---|---|
| `R1.csv` | radiologist 1 | practice, A, B, C, D | 1,363 | eb81daa0a4fda729181099b4b7d532d691046b64b622679c54905b27e4a52156 |
| `R2.csv` | radiologist 2 | practice, A, B, C, D | 1,391 | d12506c25a9ef74897d233ccb27b26b5b4de0e4cc7738a6d7af69364cdea1847 |
| `NM1.csv` | nuclear medicine physician | E, F | 142 | b07a280a0229e9ffbbc6f33403a480c770e22365b9492b2aea37586d0fa67914 |

What the files are:

- Append-only: every change a reader made is a row with a new `revision`; nothing was overwritten, removed or edited by
  hand. The analysis uses the latest revision per reader, block, item and task. The practice block of R1 and R2 is in
  the files and does not enter any statistic.
- `item_id` is the opaque id of `bench/reader/items.json`; `bench/reader/set_key.json` maps it to the package.
  `image_sha256` is the checksum of the image that was shown. Lengths are in pixels of the source grid; `ctr` is the
  ratio the sheet computed; a stored `ctr` is ignored when `not_assessable` is 1.
- `ts_utc` is the time of the write by the clock of the reader's browser, `secs` the time since the sheet displayed
  the image. Comments are the readers' own words (German). `DATA_DICTIONARY.md` describes every column, the block
  codes and the answer codes.
- The files contain no image data and no personal data beyond the pseudonym and the role.

Things to know before using them (details in `docs/paper/RA-reader-protocol-freeze-2026-12-20.md`):

- R2, block B, item `1d7660e6d97e`: the revision numbers jump from 1 to 7, because the server was down while the image
  was measured and the reader sent the stored state again later (section 7).
- R1, block A, item `d2b5d829eb94`: the last revision is a comment added on 2026-12-22 (section 8).
- R1: one pair of rows arrived 93 ms apart in reverse order; the revision number decides (section 7).
- The field `ap_projection` was not used by either radiologist (section 10).

Reproducing the analysis (`docs/reports/reader-study-2026-12-27.md`):

```bash
python bench/reader_analysis.py --study --readings bench/reader_readings
```

Sections 1, 2, 4 and 5 of the report and the AP table need only this repository. The re-scoring (section 3) also needs
the paper's run directories under `bench/results/` (the Zenodo bundle, see `REPRODUCE.md`), and the CXAS column the
file `bench/results/_chexmask/itw_cxas_100.json` written by `bench/itw_cxas_eval.py`.

Licence: CC BY 4.0, as the reports of this repository (`LICENSE-docs.md`).
