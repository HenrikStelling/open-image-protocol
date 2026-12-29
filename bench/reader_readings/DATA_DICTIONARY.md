# Data dictionary of the reading files

This file describes the columns of `R1.csv`, `R2.csv` and `NM1.csv`, the reading files of the reader study (protocol
registered at https://osf.io/jzsfp before the first reading). `README.md` in this folder says what the files are and what to
know before using them.

Every statement below was read from one of four sources: the three files themselves (counts are over all 2,896 rows), the
reading sheet that wrote them (`bench/reader/reader_template.html` and `bench/reader/serve.py` in the repository), the script
that built the image set (`bench/reader/build_set.py`), and the frozen protocol (`protocol/PROTOCOL.md` in the archive,
`bench/reader/PROTOCOL.md` in the repository).

## Files

| File | Reader | Rows |
|---|---|---|
| `R1.csv` | radiologist 1 (pseudonym R1) | 1,363 |
| `R2.csv` | radiologist 2 (pseudonym R2) | 1,391 |
| `NM1.csv` | nuclear medicine physician (pseudonym NM1) | 142 |

One row is one write of the reading sheet. The files are append-only: every change a reader made is a new row with a higher
`revision`. The analysis uses the latest revision per reader, block, item and task. Format: CSV, UTF-8, comma separated, one
header line, 33 columns, the same columns in all three files. An empty cell means "does not apply to this task" or "not
entered"; the one exception is `secs` (see there).

## Blocks

The column `block` holds the code of the reading sheet. The protocol letters the blocks A to F.

| Code in `block` | Protocol | Reader | Dataset | Task codes | Content |
|---|---|---|---|---|---|
| `practice` | Practice | R1, R2 | `vindr-extra` | `side`, `ctr` | 3 images outside the study set; enters no statistic |
| `side` | A | R1, R2 | `vindr`, `nih` | `side` | side orientation, 150 radiographs |
| `ctr` | B | R1, R2 | `vindr` | `ctr` | cardiothoracic ratio and cardiac width, 100 images |
| `marker` | C | R1, R2 | `vindr` | `marker` | side marker in the masked render, 82 images |
| `ctr_nih` | D | R1, R2 | `nih` | `ctr` | cardiothoracic ratio, 50 images |
| `scint` | E | NM1 | `bonescan` | `scint_view`, `scint_side` | view and side orientation, 40 scintigrams |
| `hot` | F | NM1 | `bonescan` | `scint_hot` | image half with more activity, 8 scintigrams |

The same mapping is in `protocol/items.json` (`blocks`: each code with the label the sheet showed, which begins with the
letter).

## Columns

| # | Column | Type | Values in the files | Meaning |
|---|---|---|---|---|
| 1 | `ts_utc` | timestamp, ISO 8601, UTC, milliseconds | 2026-12-20 to 2026-12-26 | Time of the write, taken from the clock of the reader's browser. |
| 2 | `reader_id` | code | `R1`, `R2`, `NM1` | Pseudonym of the reader. |
| 3 | `role` | code | `radiology`, `nuclear` | Role chosen in the sheet. |
| 4 | `block` | code | see the table above | Block of the reading. |
| 5 | `item_id` | 12 hexadecimal characters | 433 distinct | Opaque id of the item. `protocol/items.json` lists the items, `protocol/set_key.json` maps an item to its package. |
| 6 | `dataset` | code | `vindr`, `vindr-extra`, `nih`, `bonescan` | Source set of the image. `vindr-extra` occurs only in the practice block. |
| 7 | `task` | code | `side`, `ctr`, `marker`, `scint_view`, `scint_side`, `scint_hot` | Question answered in this row. |
| 8 | `revision` | integer | 1 to 17 | Running number of the write for this reader, block, item and task. The highest number is the final state. |
| 9 | `answer` | code | `image_left`, `image_right`, `anterior`, `posterior`, `no`, `none`, `na`, empty | Categorical answer, see "Answer codes". Empty in measurement rows (`task` = `ctr`) and in rows written before an answer was chosen. |
| 10 | `basis` | code | `anatomy`, `both`, empty | Basis of a side-orientation answer (`side`, `scint_side`): `anatomy`, `marker` (marker or label) or `both`. `marker` alone did not occur. |
| 11 to 14 | `heart_x1`, `heart_y1`, `heart_x2`, `heart_y2` | number, pixels | 269 to 2,567.1 | The two points clicked for the transverse cardiac diameter, in pixels of the image shown (width `image_w`, height `image_h`; x from the left edge, y from the top edge). A row with only the first point is a write between the two clicks. |
| 15 | `heart_px` | number, pixels | 218.2 to 1,287.5 | Transverse cardiac diameter: the horizontal distance between the two points (`heart_x2` minus `heart_x1`, without sign). The two points may lie at different heights; the height difference does not enter. |
| 16 to 19 | `thorax_x1`, `thorax_y1`, `thorax_x2`, `thorax_y2` | number, pixels | 6.6 to 3,042.7 | The two points clicked for the internal thoracic diameter. |
| 20 | `thorax_px` | number, pixels | 587.6 to 2,589.4 | Internal thoracic diameter: the horizontal distance between the two points. |
| 21 | `ctr` | number, ratio, four decimals | 0.3364 to 0.7029 | Cardiothoracic ratio computed by the sheet: `heart_px` divided by `thorax_px`. Filled once both lengths exist. A stored value is ignored when `not_assessable` is 1. |
| 22 | `ap_projection` | 0 or 1; empty outside `ctr` rows | 0 in all 1,957 `ctr` rows | Optional flag for a projection recognisable as anteroposterior. The flag was not used. |
| 23, 24 | `marker_x`, `marker_y` | number, pixels | empty in all rows | Position clicked for a side marker answered `yes` or `unsure`. Never filled, because every answer was `no`. |
| 25 | `marker_quadrant` | text | empty in all rows | Image quadrant of that position, as the sheet named it (German). Never filled. |
| 26 | `not_assessable` | 0 or 1 | 1 in 42 rows | The reader marked the task as not assessable. `answer` is then `na`. |
| 27 | `unsure` | 0 or 1 | 1 in 45 rows | The reader ticked "unsure" next to the answer. |
| 28 | `comment` | free text, German | filled in 53 rows | The reader's own words. |
| 29 | `secs` | integer, seconds | 1 to 86,183; empty in 125 rows | Whole seconds between the moment the sheet displayed the image and this write, see "The column `secs`". |
| 30, 31 | `image_w`, `image_h` | integer, pixels | 256 to 3,408 | Width and height of the image shown. |
| 32 | `image_sha256` | checksum | 275 distinct | SHA-256 of the image file shown. |
| 33 | `tool_version` | text | `reader-0.1` | Version of the reading sheet. |

## Answer codes

| Task | Codes the sheet offered | Meaning |
|---|---|---|
| `side`, `scint_side` | `image_left`, `image_right` | The image edge that shows the patient's right side. |
| `marker` | `yes`, `no`, `unsure` | Whether a side marker or side label is visible in the masked render. Only `no` occurs. |
| `scint_view` | `anterior`, `posterior`, `unsure` | View of the scintigram. `unsure` does not occur. |
| `scint_hot` | `image_left`, `image_right`, `none` | The image half with more activity overall, spine and bladder excluded. `none` is the option "no clear difference" (8 rows). |
| every task | `na` | Not assessable; written when the reader pressed "not assessable" (`not_assessable` = 1). |

`none` and `na` are different answers: `none` is a reading (the two halves do not differ clearly), `na` says that the image
does not allow a reading. The answer of `scint_hot` is in image coordinates; the analysis converts it to the patient side
with the reader's own orientation answer.

## The column `secs`

The sheet starts a clock when it displays an image: on moving to an image, on changing the block, and when the page is
loaded. Each write stores the whole seconds since then. The clock is not restarted by a write, so the values of the
revisions of one image rise, and it does not stop when the sheet is left open.

- Empty (125 rows, 120 of them in block C): the write came less than half a second after the image was displayed. The sheet
  writes a rounded value of 0 as an empty cell.
- Above one hour (12 rows): two images, one per radiologist, with six writes each (R1 item `c40f1f842dad` on 2026-12-22,
  82,553 to 82,573 s; R2 item `52652acb869d` on 2026-12-23, 86,167 to 86,183 s). Each is the first image measured on that
  day; the sheet had been left open on it since the day before. These values are the time the image was on the screen, not
  the time spent on it. No other value of a radiologist exceeds 600 s; the largest value of NM1 is 2,640 s.

The column is therefore no measure of reading time per image without a rule for such rows. The guide times of the protocol
refer to blocks, not to this column.

## Personal data

The files hold no image data and no personal data beyond the pseudonym and the role. The role `nuclear` marks the rows of
the one nuclear medicine reader. Which of the two radiologists is R1 and which is R2 is not published.
