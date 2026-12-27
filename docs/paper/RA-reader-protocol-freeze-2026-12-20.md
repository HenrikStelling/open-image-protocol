# Reader protocol 1.0 frozen: handover to the manuscript (2026-12-20)

Follows `RA-reader-protocol-status-2026-11-09.md`. The reading has not started.

## 1. What is frozen

| Item | Value |
|---|---|
| File | `bench/reader/PROTOCOL.md`, version 1.0, English |
| Tag | `reader-protocol-1.0` |
| Commit | `1a6d3010ceb7c2689e32b12b4a901cec34094936` |
| sha256 of `PROTOCOL.md` | `3f1f968d06b9507f10bb6299f26a53021597a54897e0c520003fd91f36b42023` |
| sha256 of `items.json` | `2349a71e6e278e536bc293f170b7550572341cb37b1b0e1b997c0b53fb5281d2` (unchanged since commit `abcad9f`) |
| Readings at the freeze | none; no directory `bench/reader/readings/` existed |
| OSF registration | https://osf.io/jzsfp, registered 2026-12-20 14:46 CET, public, DOI 10.17605/OSF.IO/JZSFP (project https://osf.io/ntgrb, template OSF Preregistration); details in section 5 |

The commit id and the checksum of the protocol are recorded in the tag annotation, because a file cannot contain its own
checksum.

## 2. Ethics wording for Methods

Facts, in the order they happened:

- The model evaluation (the paper run and the confirmatory round) was carried out on public, de-identified datasets and
  ended on 2026-11-16.
- The study was submitted to the Ethics Committee of the Otto-von-Guericke-Universität Magdeburg at the Medical Faculty and
  the University Hospital Magdeburg on 2026-11-17, as a research programme, by the co-author at that university.
- The committee asked four questions; they were answered in writing on 2026-12-10.
- The committee gave a positive assessment on 2026-12-18, reference number 251/26.
- The reader study starts after that assessment and after the OSF registration of the protocol.

Suggested sentence: "The study was assessed by the Ethics Committee of the Otto-von-Guericke-Universität Magdeburg at the
Medical Faculty and the University Hospital Magdeburg, which raised no ethical objections (reference 251/26, 18 December
2026). The reader study began after this assessment. All images come from public, de-identified datasets; no patient was
contacted and no clinical data of the authors' institutions were used."

Do not write that the model evaluation was approved in advance; the assessment is dated after it. The committee asks for
publications to be sent to it with the reference number.

## 3. Readers

Two board-certified radiologists from two different institutions (R1, R2), one board-certified nuclear medicine physician
from a third institution (NM1), a third radiologist for disputed images (R3, not yet named). None belongs to the first
author's practice. The first author does not read: he knows the reference values. The readers are co-authors; names and the
name-to-pseudonym mapping are not in the repository and come from the first author.

## 4. Changes to the protocol since the status note of 2026-11-09

1. Section 7 states the application, the committee's questions and the positive assessment with reference number and date.
2. Section 9, item 2: the sentence in earlier drafts that the committee had answered that no vote was required is
   withdrawn. It rested on oral information; the committee assessed the study on a formal application.
3. Section 10 is the freeze record. It no longer promises the file's own checksum or commit id.
4. All references to a waiver were removed from the protocol and from the reader information sheet (2026-11-19).
5. The reader information sheet no longer says that the reader's name appears in the author list; the first paragraph
   still says that the readers are co-authors.

Sections 1 to 6 (questions, blinding, images and blocks, measurement definitions, adjudication, analysis plan) are
unchanged against the version the status note described.

## 5. OSF registration and open points

- OSF registration of the protocol: https://osf.io/jzsfp, "Human reference reading for OIP-Bench: inter-reader agreement,
  agreement with segmentation-derived values, and re-scoring of vision-language model replies (reader protocol 1.0)",
  date registered 2026-12-20 14:46 CET, submitted by the first author. Attached: `PROTOCOL.md` (the frozen file, sha256 as in
  section 1) and `items.json` (the file uploaded for https://osf.io/9rxbk on 2026-11-03, unchanged). It states that it
  supersedes the German protocol 0.1 attached to https://osf.io/9rxbk.
- State: public and approved. The second contributor (the co-author at Otto von Guericke University Magdeburg) approved on
  2026-12-20 at 19:57 CET (time as reported by the first author); checked against the public OSF record on 2026-12-21
  (public, revision state "approved", not embargoed, not withdrawn).
- DOI of the registration: 10.17605/OSF.IO/JZSFP (https://doi.org/10.17605/OSF.IO/JZSFP).
- Form answers that were not in the prepared text because the form offers fixed categories: study type "Non-randomized
  study" and "Descriptive study"; blinding "Researchers or observers who code or interpret data for analysis will not be
  aware of the assigned treatments during coding" (the readers; the exact procedure is in the free-text field and in
  section 2 of the protocol).
- No reading had taken place when the registration was submitted.
- Start and end date of the reading: not fixed in advance (decision of the first author, 2026-12-20; the readers work in
  their own time). They are taken from the timestamps of the reading files and entered here after the reading.
- The third radiologist.

## 6. Clarifications to the adjudication rule (2026-12-23)

Section 5 of the frozen protocol leaves two cases open. The first author fixed both on 2026-12-23. The protocol file is
not changed; these clarifications are reported as such.

1. Block B, "not assessable" against a measurement: if one radiologist marks an image as not assessable and the other
   stores a CTR, the image is disputed and goes to the third reader, as the protocol already says for the categorical
   answers in blocks A and C. The reference then follows the protocol rule (median of three values, or "not assessable"
   if two of the three readers say so).
2. Block D (CTR on NIH, optional) is not named in the adjudication rule and is read literally: no adjudication in block
   D. Where both radiologists measured, the reference is their mean and the differences are reported; an image that
   either reader marked as not assessable has no human reference and is counted.

A consequence that follows from the protocol as written: the third reader reads only disputed images. If no image
meets a criterion, there is no third reading and the report says so.

State when these rules were fixed: R1 had finished blocks A to D (2026-12-21 and 2026-12-22); R2 had finished blocks A
and C and 99 of the 100 images of block B in the server file (last row 2026-12-23 07:22 CET) and had not started block
D. The hundredth image of block B is the subject of section 7. No comparison of the two radiologists on study
images had been made; the files had only been checked one by one for completeness and format, and the two readers'
values on the three practice images (not analysed) had been set side by side after the calibration. No comparison with
the key or the package values had been made.

Also to be handled by the analysis script: in R1's file one image of block D carries both a stored CTR and the "not
assessable" flag in its final revision (the reader measured, then flagged it with a comment). The flag takes precedence,
as section 4.2 of the protocol defines "not assessable"; `collect.py` only merges and counts and does not decide this.

## 7. Incident during the reading: server outage on 2026-12-23

On 2026-12-23 the local server of the reading sheet ended together with the terminal it ran in, while R2 was reading
block B. The last row it wrote is the opening of the 81st image of block B at 06:57:34 CET. The sheet reported "save
failed". The server was restarted; the image area stayed black until the page was reloaded, because the browser does
not request a failed image again by itself.

- Images 1 to 80 and 82 to 100 of block B are complete in the server file `readings/R2.csv`.
- The 81st image (`1d7660e6d97e`) was measured during the outage (final revision 6, 06:57:42 CET). That revision exists
  in the browser and in the CSV exports the reader made from the sheet at 06:57, 07:12, 07:20 and 07:22 CET, not in the
  server file. Its intermediate revisions 2 to 5 were never written anywhere.
- Outcome (2026-12-25): R2 opened the image again in the same browser and toggled the "unsure" field, which made the
  sheet send its stored state. The server file received revisions 7 to 10 at 14:25 CET, the last with the field off
  again. The final revision 10 carries the same points, cardiac width (889.2 px) and CTR (0.4659) as revision 6 in the
  exports. The revision numbers of this image in the server file therefore jump from 1 to 7. The 285,116 bytes the
  file had before are unchanged. Block B of R2 is complete with it: 98 images measured by both radiologists, two
  marked not assessable by both. The server file was not edited by hand.

Two properties of the sheet that matter for the analysis:

- The CSV export writes the block that is selected at the moment of the export into the `block` column of every row,
  not the block each row belongs to. Export files are therefore backups only. They must not be placed next to the
  server files in `readings/`, where `collect.py` would read them and count their rows under the wrong block; they are
  kept in a separate folder. Step 8 of section 8 of the protocol is applied in that sense.
- Two saves sent within a few milliseconds can reach the server in reverse order (seen once in R1's file, 93 ms). The
  revision number, not the timestamp, decides which row is the latest, which is what `collect.py` uses.

## 8. Contact during the reading on 2026-12-22 (to be reported as a deviation)

What the reading files show (timestamps in CET, all on 2026-12-22, both radiologists read on the same computer of the
first author, one after the other):

| Time | File | Event |
|---|---|---|
| 06:05:52 | R1 | last row of block D; R1 had answered block A on 2026-12-21 |
| 06:07:21 | R2 | first row of block A |
| 06:21:44 | R2 | answer to image `d2b5d829eb94` of block A |
| 06:23:14 | R2 | comment on the same image (image 147 of 150), answer unchanged; 90 seconds without a row before it |
| 06:23:26 | R2 | last row of block A (image 150) |
| 06:24:49 | R1 | revision 3 of the same image: a comment added, answer and basis unchanged against revision 2 of 2026-12-21 |
| 06:24:59 | R2 | first row of block B |

The reader id of the sheet was therefore switched from R2 to R1 and back within R2's session. This is the only place
in the two files where a row was written to one reader's file during the other reader's session.

Account of the first author (statements of 2026-12-24; not verifiable from the files): Each radiologist read alone,
without the other being present, and each looked only at his own sheet. R2 asked questions of understanding during
block A. The first author answered them with the general rule that uncertainties are best written into the comment
field. After this had been clarified, R1, who had finished his own reading at 06:05, at his own request added the
comment to his own answer for this image himself, after R2 had finished block A. Only around this entry were both
radiologists briefly present at the same time; the first author was available to each of them individually for
questions. The first author saw R1's sheet once the comment had been entered, to check that the sheet works as intended
and that both readers understand it in the same way. He did not assess or influence any answer, and R2 was given no
hint of R1's answer.

Assessment against the protocol:

- Questions of understanding about the rules and the sheet are answered by the first author for every reader in the
  same way; this serves the standardised procedure and is not a deviation, as long as no answer to an image is
  suggested.
- Section 2 says that corrections are made only by the reader. The entry in R1's file was made by R1; it is kept as
  R1's final revision for this image. Nothing is removed from the files.
- Both readers' answers to this image had been given before the exchange (R1 on 2026-12-21, R2 at 06:21:44) and were
  not changed afterwards; the answers agree. The image is in block A only and is not among the disputed images.
- The deviation: section 2 says that the readers see no values of the other reader. R1 added a comment to one study
  image after R2's question had been settled, with both radiologists briefly present; the two comments concern the
  same image and are 95 seconds apart. No value was passed on by the account above, but the comment in R1's file is
  not independent of R2's reading. It is one comment on one of 433 items; it enters no statistic. In the first
  author's own judgement he should not have allowed it. It is stated in the limitations of the manuscript, and the two
  readers' confirmations by e-mail should cover it in their own words.
- By the account above the first author saw R1's answer and comment for this one image while he was the contact for
  R2's questions. R2 had answered this image and finished block A before that; the later blocks contain other images.
- For the remaining readings only one reader is present at a time, and a reader's file is looked at read-only, not
  through the sheet.

## 9. Deviation from section 5 of the protocol: no third reader (2026-12-25)

Status: decided by the first author on 2026-12-25. The last author agrees, as stated by the first author on the same
day.

State at the decision. Both radiologists have completed blocks A to D. By the rule of section 5 of the protocol and
the clarifications in section 6 of this note, the disputed images are:

| Block | Images | Disputed |
|---|---|---|
| A, side orientation | 150 | 0 |
| B, CTR and cardiac width (VinDr) | 100, of which 98 measured by both and 2 not assessable for both | 4 |
| C, marker | 82 | 0 |
| D, CTR (NIH) | 50 | not adjudicated |

All four disputed images exceed the CTR criterion (differences 0.051 to 0.066), three of them also the cardiac-width
criterion (11.6 to 15.9 percent of the mean).

The deviation. Section 5 says that a third reader reads the disputed images and that the reference is then the median
of the three values. No third reader reads. The reference for the four disputed images is the mean of the two
radiologists, as for every other image of block B (section 6, item 2 of the protocol). The reader id R3 stays unused.

Reasons, as they are:

- By the first author's account no radiologist independent of the study was available for the task before
  submission. The protocol names the readers as co-authors; reading four images does not meet authorship criteria.
- What a third reading could have changed is bounded. The median of three values lies between the two first readings.
  On a disputed image the reference can therefore differ from the mean of the two radiologists by at most half their
  difference, at most 0.033 CTR on a single image. Over the 98 measured images of block B the mean of the reference
  moves by at most 0.0012 CTR.
- Inter-reader agreement (section 6, item 1) uses the two radiologists only and is not affected. Blocks A, C and D
  and the scintigrams are not affected.
- Where it can matter is the re-scoring of the model replies (section 6, item 3). The tolerances are 0.05 CTR and 10
  percent of the cardiac width, so on a disputed image a reply can count as right or wrong depending on where between
  the two readings the reference lies. This concerns at most 4 of 98 images per model and task.

When it was decided. After both readings were complete and the number of disputed images was known; before any
comparison of the readings with the package values, the key (`set_key.json`) or the model replies. The decision is
therefore not blind to the inter-reader differences, but it is blind to every result of items 2 and 3. The first
author confirmed on 2026-12-25 that no such comparison had been made.

What replaces the adjudication, fixed here before that comparison:

1. Main analysis: the reference is the mean of the two radiologists on all 98 measured images.
2. Bounds for the re-scoring (item 3): on the four disputed images every model reply is scored against R1's value and
   against R2's value. The lower bound counts a reply as correct only if it is correct against both, the upper bound
   if it is correct against either. On all four images the two readings lie closer together than twice the tolerance
   (CTR differences up to 0.066 against 0.10; cardiac widths up to a ratio of 1.17 against 1.22). A reply that is
   correct against some value between the two readings is then correct against at least one of them, and a reply
   that is correct against both is correct against every value in between. The two bounds therefore enclose every
   result that a third reading could have produced. Both are reported next to the main analysis for every model.
3. Human versus segmentation (item 2): concordance and Bland-Altman are reported with the mean of the two
   radiologists, and additionally with R1's values and with R2's values on the four images. For the mean difference
   these two are strict bounds; for the concordance coefficient they are a sensitivity range.
4. All analyses of items 2 and 3 are repeated without the four images (94 images).
5. If a main statement differs between the lower and the upper bound, it is reported as depending on these four
   images, in the results and in the limitations.

Reporting. The deviation is named in Methods and in the limitations, with the count (4 of 100), the reasons above and
the bounds. The registration https://osf.io/jzsfp is not changed.

## 10. AP flag in blocks B and D (2026-12-25)

What the reading files show. The field "AP projection" was ticked by neither radiologist on any of the 150 CTR
images (100 in block B, 50 in block D).

Where the rule stood. Section 4.2 of the protocol (tick when the image was recognisably taken a.p.; measure anyway;
the analysis reports the AP images separately), section 8, step 4, and the one-page reader sheet each reader
received. The sheet itself showed the field as a checkbox under every CTR measurement. The short rules that unfold in
the sheet did not mention it, and there is no key for it.

Decisions of the first author on 2026-12-25, before the key was opened and before the view of any study image was
looked up (confirmed by the first author on 2026-12-26):

- No second pass over the images. The protocol would allow one: section 2 lets a reader correct an entry as a new
  revision, and no rule says when the flag has to be set. It is not done, because the keys `h` and `t` of the sheet
  clear a stored measurement, because the pass would be prompted by the first author after he knew the count, and
  because little could be gained (next two points).
- Each radiologist is asked in his confirmation by e-mail whether he knew the field and left it empty on purpose. The
  answers are entered here.
- Block B: VinDr-CXR is described by its authors as a set of postero-anterior radiographs. The value "PA" in the
  VinDr packages is a hint set at conversion for the whole dataset, not a per-image header value, and is not used as
  evidence. If the DICOM headers carry a view position, it is reported.
- Block D: the NIH ChestX-ray14 table gives a view position (PA or AP) for every image; the packages carry it as an
  external statement and the key lists it. The AP subgroup of block D is defined by this field. Block D is reported
  for all images and separately for the AP images, next to the readers' flags (none).

How this stands to the protocol. Section 4.2 defines the separately reported AP images by the readers' flag. That
rule is carried out as written: the flags are reported as they are, and no image was flagged. The subgroup of block D
by the dataset's view position is an addition that was not registered. It replaces nothing, changes no reading and
no main analysis, and is labelled as not registered where it is reported.

How it is worded. The flag is a remark, not a classification task: the rule asks for a tick only when the projection
is recognisable from the image alone, and an empty field does not state "PA". The readers saw the NIH images as
8-bit PNG files without header, label or clinical information. If the dataset lists AP images among the 50, the
report says that the optional flag was not used and gives the dataset's count next to it. This is a statement about
the flag as an instrument of the sheet (an optional checkbox, absent from the short rules), which is the first
author's responsibility. It is not an assessment of the readers, and no accuracy of projection recognition is
computed, since none was planned. The missing line in the short rules is stated in the limitations.

## 11. The reading is complete (2026-12-26); what is fixed before the key is opened

Dates of the reading, taken from the timestamps of the reading files (CET). This closes the open point of section 5.

| Reader | Block | Date | First row | Last row |
|---|---|---|---|---|
| R1 | practice | 2026-12-20 | 15:00 | 15:04 |
| R1 | A | 2026-12-21 | 05:41 | 06:03 |
| R1 | B | 2026-12-21 and 2026-12-22 | 06:03 | 05:43 |
| R1 | C | 2026-12-22 | 05:44 | 05:47 |
| R1 | D | 2026-12-22 | 05:48 | 06:05 |
| R2 | practice | 2026-12-20 | 15:09 | 15:10 |
| R2 | A | 2026-12-22 | 06:07 | 06:23 |
| R2 | B | 2026-12-22 and 2026-12-23 | 06:24 | 07:21 |
| R2 | C | 2026-12-23 | 07:21 | 07:22 |
| R2 | D | 2026-12-24 | 06:37 | 06:52 |
| NM1 | E | 2026-12-26 | 09:16 | 09:32 |
| NM1 | F | 2026-12-26 | 09:33 | 10:58 |

Two later rows belong to sections 7 and 8: R1's comment of 2026-12-22 06:24 in block A and R2's re-sent image of
2026-12-25 14:25 in block B. The reading began on 2026-12-20 (calibration) and ended on 2026-12-26.

The final reading files (`bench/reader/readings/`, not in the repository until they are published):

| File | Bytes | Rows | sha256 |
|---|---|---|---|
| `R1.csv` | 280,826 | 1,363 | eb81daa0a4fda729181099b4b7d532d691046b64b622679c54905b27e4a52156 |
| `R2.csv` | 286,085 | 1,391 | d12506c25a9ef74897d233ccb27b26b5b4de0e4cc7738a6d7af69364cdea1847 |
| `NM1.csv` | 29,084 | 142 | b07a280a0229e9ffbbc6f33403a480c770e22365b9492b2aea37586d0fa67914 |

Every item of every block has a final answer from each of its readers (R1 and R2: 150, 100, 82 and 50 images; NM1:
40 and 8). The item checksums, image sizes and tasks in the files match `items.json`; the revision numbers have no
gaps except the one named in section 7.

Reading times. The protocol gives guide times per block; the readers were faster throughout. Time between the first
and the last row of a block, without the breaks between sessions:

| Block | Guide time | R1 | R2 | NM1 |
|---|---|---|---|---|
| A, 150 images | 30 min | 22 min | 16 min | |
| B, 100 images | 3 h | 45 min | 55 min | |
| C, 82 images | 15 min | 3 min | 1.5 min | |
| D, 50 images | 1.5 h | 18 min | 16 min | |
| E, 40 images | 15 min | | | 16 min |
| F, 8 images | 5 min | | | 15 min, plus one break of 70 min |

Decision of the first author on 2026-12-27: block C is reported as it was read. Both radiologists answered "no
marker visible" on all 82 masked images, at a median of about one second per image; R2 did not go through block C in
the set order. No second look is asked for. The reading times are reported in the paper next to the guide times, the
timestamps are published with the reading files, and the speed of block C is stated in the limitations.

Agreement statistics that cannot be computed as planned (section 6, item 1 of the protocol), known from the readings
alone:

- Side orientation (block A) and marker (block C): both radiologists gave the same single answer on every image.
  Cohen's kappa is not defined without variation in the answers. The percent agreement is reported instead, with the
  reason.
- View (block E) has one reader. A kappa between readers does not exist; the agreement of the reader with the file
  convention is reported as in item 5.

State of blinding. Up to this entry no reading has been compared with the key, the package values or the model
replies, by the first author's statements of 2026-12-25 and 2026-12-26 and by the analysis tooling used so far, which
reads only `items.json` and the reading files. The analysis script is committed before it is first run on the study
readings; its commit is named in the report.

What became known on 2026-12-27 while the analysis script was prepared, before the key was opened:

- To learn how the stored model replies are scored, the task-building code and the package stores were read by an
  automated helper, not the reading files and not the key. Two facts from the packages reached the analysis this way.
  First, all 150 radiographs carry the conventional orientation in their package (the patient's right at the left
  image edge). Both radiologists gave exactly this answer on all 150 images of block A, which was already known from
  the readings. The result for side orientation, complete agreement of both readers with the package, is therefore
  known before the key was opened. Second, the scintigram packages state 20 anterior images with the patient's right
  at the left image edge and 20 posterior images the other way round. NM1's answers are 19 and 21, so at least one
  scintigram differs from the file convention; which one is not known.
- No CTR, no cardiac width, no view position of an NIH image and no activity side from a package or the key was seen.
- The script was checked without any reading: scoring the stored replies of the paper runs against the package truth
  reproduces all 264 cells of the paper's per-task table (`docs/paper/paper-stats-scorer-0.3.json`).
- The decisions of sections 9 and 10 were taken on 2026-12-25 and concern CTR and the view position, which this does
  not touch.

Still to come: the confirmations by e-mail of R1, R2 and NM1 (no value looked up; for R1 and R2 also the contact of
2026-12-22 and the AP field, sections 8 and 10).

## 12. First run of the analysis on the study readings (2026-12-27)

The key was opened with this run. It was started by the first author's word on 2026-12-27, after sections 9, 10 and
11 and the analysis script were on the main branch.

| Item | Value |
|---|---|
| Time | 2026-12-27 05:35 CET |
| Command | `python bench/reader_analysis.py --study` |
| Commit of the script | f90a19e3fa9d1178c082367849f922a150e402d3, working tree clean |
| Reading files | checksums as in section 11 |
| Report | `docs/reports/reader-study-2026-12-27.md`, sha256 b44b68862418e8a41acad46f7e62e0444aa75a61c19103e15b483244e6dff368 |
| Data of the report | `docs/reports/reader-study-2026-12-27.json`, sha256 296d42e3f6419bd9f534b4324b393661564fc224fb0d24a0389be5ec612d332e |

The report is the output of this first run, unedited. Results in short (all numbers are in the report):

- Inter-reader agreement: ICC(2,1) for CTR 0.948 (VinDr, 98 images) and 0.978 (NIH, 44 images), for the cardiac width
  in millimetres 0.954 (81 images). Side orientation and marker: the same answer from both radiologists on every
  image; no marker was seen on any of the 82 masked images.
- Human reference against the package: VinDr CTR concordance 0.917, mean difference -0.005, limits of agreement
  -0.044 to +0.034; cardiac width 0.934, the readers 2.0 mm wider on average. NIH CTR 0.776, limits -0.098 to +0.094.
- AP (section 10): by the dataset 19 of the 50 NIH images are AP, none was flagged. Human against package CTR: PA
  0.892 (29 images), AP 0.185 (15 images).
- Re-scoring, mean over the eleven models, package truth against human reference: with the full file VinDr CTR 98.0
  to 95.1 percent, cardiac width 99.0 to 95.3 percent, NIH CTR 98.1 to 76.7 percent. With the image alone the means
  hardly move (VinDr CTR 55.3 to 55.9, cardiac width 47.3 to 45.5, NIH CTR 46.7 to 45.2); single models move by up to
  9 points on VinDr and 18 points on NIH. Side orientation is unchanged.
- Bounds of section 9: the lower and the upper bound of a cell lie at most 4.1 points apart. The gain from the full
  file over the image alone is positive for all eleven models on CTR and cardiac width, also when the lower bound
  with the file is set against the upper bound without it.
- Scintigrams: view as in the file on 40 of 40, side on 39 of 40; activity side against the pixel count: same side on
  4 of 8, the opposite side on 1, "no clear difference" on 3.

What follows for the paper (protocol section 6, item 3: a statement that changes is reported and the framing is
adjusted). The statement that models reach about 100 percent on the measurement tasks with the full file holds
against the package truth only. With the file the models repeat the package value, so against the human reference
they are as good as the segmentation: about 95 percent on VinDr, about 77 percent on NIH. The statement that the file
improves every model stands.

Computed after the first run, not by the script, to explain that result (`~/oip-bench/_tools/reader_followup.py`,
descriptive): the package CTR lies within the scoring tolerance of 0.05 of the human reference on 95 of 98 VinDr
images and on 35 of 44 NIH images (PA 26 of 29, AP 9 of 15); the package cardiac width lies within 10 percent on 78
of 81 images. Of the six NIH images that both readers marked not assessable, four are AP and two are PA.

## 13. Confirmations of the readers (2026-12-27)

By the first author's statements of 2026-12-27, the three readers confirmed by telephone, verbally, "as expected" what
was asked of them: that no value was looked up during the reading; for R1 and R2 also the contact of 2026-12-22
(section 8), that no image was discussed when the computer changed hands, and the AP field (section 10).

| Reader | Confirmation by telephone, as stated by the first author |
|---|---|
| R1 | 2026-12-26, 18:01 CET |
| NM1 | 2026-12-26, 19:37 CET |
| R2 | 2026-12-27, 06:01 CET |

There is no record of these calls other than the first author's statement. An earlier wording of this section said
"by e-mail"; that was this note's assumption and is corrected here.

How this stands to the protocol. Section 2 says that after finishing "each reader confirms in one sentence by e-mail
that no value was looked up; the confirmations are stored with the reading files". The protocol sets no deadline, so
the sentence can still be met: each reader sends the one sentence by e-mail, and the e-mails are stored with the
reading files by the first author (not in the repository, because they carry names). Until they exist the manuscript
says "confirmed verbally to the first author", and if they are not obtained, this is a deviation to be named.

Still to be entered: whether the e-mails were obtained, with their dates, and for R1 and R2 the answer on the AP field
in one sentence each (known and left empty on purpose, or not noticed).

The results and what they change in the manuscript are handed to the RA session in
`docs/paper/RA-reader-study-results-2026-12-27.md`.

## 14. Reading files published (2026-12-27)

On the first author's word of 2026-12-27 the three reading files are published under the readers' pseudonyms, as
section 7 of the protocol says: `bench/reader_readings/R1.csv`, `R2.csv` and `NM1.csv`, with a `README.md`. They are
byte-identical copies of the files the analysis ran on (checksums as in section 11). The folder lies outside
`bench/reader/`, which stays identical to the tag `reader-protocol-1.0`.

- Before publication every free-text comment and every non-numeric column was listed and read: the files hold the
  pseudonym, the role, answers, measurements, timestamps and the readers' short clinical remarks, and no name, address
  or image data.
- Check of the copies: the analysis run on `bench/reader_readings/` gives the same result as the report of section 12
  in every value; only the run's time and commit differ.
- From the repository alone the report's sections on agreement, human reference against the package, AP, marker and
  scintigrams can be reproduced. The re-scoring also needs the paper's run directories from the Zenodo bundle.
- The CSV exports the readers made from the sheet are backups and are not published (section 7).
- Zenodo: the supplement `oip-bench-reader-study-2026-12.zip` was built on 2026-12-27 by
  `scripts/export_reader_bundle.py` (readings, protocol, item list, key, reader sheet, registration text and the
  report; no image; its `MANIFEST.json` lists the checksum of every file). This note and the handover for the paper are
  not copied into the archive, because they are still being completed (section 13); the archive says that the reading
  deviated from the registered protocol and points to this note in the repository. The script refuses to build
  if a reading file or
  the report differs from the checksums of sections 11 and 12, or if `bench/reader/` differs from the tag. The
  confirmatory supplement was rebuilt the same day; against the build of 2026-11-17 only the run report differs (its
  edit of 2026-11-22), the ten run directories are unchanged. The real spend is still missing in the confirmatory run report.
- The new version of the data bundle is version v0.3.0 in the line of https://doi.org/10.5281/zenodo.23040047
  (decision of the first author, 2026-12-27), published by the first author on 2026-12-27:
  https://doi.org/10.5281/zenodo.25677540 (all versions: https://doi.org/10.5281/zenodo.23040046). It holds the files
  of the v0.2.1 bundle unchanged (first published as https://doi.org/10.5281/zenodo.23500611, which their own README
  and manifest name), the confirmatory supplement and the reader-study supplement, both built with this DOI. Checked
  against the public record after publication: eleven files, 135,427,884 bytes, every md5 equal to the built file;
  the DOI resolves to the record and the record is the latest version of its line.
