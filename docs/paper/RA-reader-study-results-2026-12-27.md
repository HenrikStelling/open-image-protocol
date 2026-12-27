# Handover for the RA session: reader study, results and what changes in the manuscript (2026-12-27)

Answers the open item "Abschnitt Reference standard und Ergebnisse gegen die menschliche Referenz; Limitations
umschreiben" of `oipbench/lancet/TODO_lancet.md`. Sources: the unedited output of the first and only run of the analysis,
`docs/reports/reader-study-2026-12-27.md` and `.json`, and the freeze note
`docs/paper/RA-reader-protocol-freeze-2026-12-20.md`, sections 6 to 12. Every number below comes from the report or its
data file; the tables of section 3 were generated from the data file by script, not typed. The word "pre-registered"
stays reserved for the confirmatory round; the reader protocol is "registered before the first reading".

## 1. Facts for Methods

| Item | Value |
|---|---|
| Protocol | `bench/reader/PROTOCOL.md` 1.0, tag `reader-protocol-1.0`, sha256 as in the freeze note, section 1 |
| Registration | https://osf.io/jzsfp, DOI 10.17605/OSF.IO/JZSFP, registered 2026-12-20 before the first reading |
| Ethics | positive assessment, Ethics Committee of the Otto-von-Guericke-Universität Magdeburg, reference 251/26, 2026-12-18 (wording: freeze note, section 2) |
| Readers | two radiologists (R1, R2) for the radiographs, one nuclear medicine physician (NM1) for the scintigrams; co-authors; affiliations and their relation to the project as stated by the first author |
| Reading | 2026-12-20 (joint calibration of R1 and R2 on three practice images outside the set) to 2026-12-26 |
| Set | 433 items on 275 image files, three practice images included: 150 radiographs for side orientation (100 VinDr-CXR, 50 NIH ChestX-ray14), 100 VinDr-CXR and 50 NIH for CTR, 82 masked VinDr-CXR for the marker question, 40 whole-body scintigrams (view, side), 8 of them for the activity side |
| What the readers saw | the canonical render only, in a fixed random order, under an opaque item id; no package value, no model reply, no header, no value of the other reader |
| Measurement | CTR = transverse cardiac diameter / internal thoracic diameter (inner rib margins), two clicks each, horizontal component; millimetres from the header pixel spacing afterwards, for the images that have one |
| Reference | mean of the two radiologists; images that both marked not assessable are excluded and counted |
| Statistics | ICC(2,1), two-way random, absolute agreement, single measurement, 95 percent interval; Lin's concordance with a percentile bootstrap interval (2,000 resamples, fixed seed; the interval method was not fixed in the protocol); Bland-Altman; Cohen's kappa, percent agreement with Wilson interval where kappa is not defined |
| Re-scoring | the replies of the paper runs (eleven models, four conditions, run directories up to 2026-09-22) to `left_edge`, `ctr` and `heart_mm`, same scorer 0.3 and tolerances (CTR 0.05 absolute, width 10 percent relative), human reference in place of the package value |
| Analysis code | `bench/reader_analysis.py`, `bench/reader_stats.py`, commit f90a19e, committed and tested on synthetic files before the key was opened; one run on 2026-12-27 |

Board certification of the three readers and the spelling of the names come from the first author; they are not in the
repository.

## 2. Results

### 2.1 Agreement of the two radiologists

| Quantity | Images | Result |
|---|---|---|
| CTR, VinDr-CXR | 98 measured by both, 2 not assessable for both | ICC 0.948 (0.913 to 0.968); R1 minus R2 mean +0.006, limits of agreement -0.024 to +0.036 |
| CTR, NIH | 44 measured by both, 6 not assessable for both | ICC 0.978 (0.961 to 0.988); mean -0.004, limits -0.034 to +0.027 |
| Cardiac width in mm, VinDr-CXR | 81 | ICC 0.954 (0.922 to 0.972) |
| Side orientation | 150 | the same answer on 150 of 150 (Wilson 97.5 to 100 percent); kappa not defined |
| Marker in the masked image | 82 | "no marker" from both on 82 of 82 (95.5 to 100 percent); kappa not defined |

No image was "not assessable" for one reader and measured by the other. The eight images without a measurement are
the same eight for both readers.

### 2.2 Human reference against the package values

| Quantity | Images | Lin's concordance | Mean difference, human minus package | Limits of agreement |
|---|---|---|---|---|
| CTR, VinDr-CXR | 98 | 0.917 (0.864 to 0.947) | -0.005 | -0.044 to +0.034 |
| Cardiac width, VinDr-CXR | 81 | 0.934 (0.875 to 0.969) | +2.0 mm | -7.0 to +11.0 mm |
| CTR, NIH, all | 44 | 0.776 (0.502 to 0.918) | -0.002 | -0.098 to +0.094 |
| CTR, NIH, PA by the dataset | 29 | 0.892 (0.780 to 0.953) | -0.003 | -0.059 to +0.054 |
| CTR, NIH, AP by the dataset | 15 | 0.185 (-0.545 to 0.735) | 0.000 | -0.149 to +0.148 |

CXAS as the second column (VinDr-CXR): cardiac width 0.929 (0.858 to 0.972), mean difference +1.1 mm, 81 images. A CTR
built from the CXAS heart and the CXAS inner rib margin agrees poorly with the readers (0.626, 93 images, mean
difference -0.025); this repeats the earlier finding that the CXAS thoracic column is not usable as a CTR denominator.

Computed after the run to explain the re-scoring, descriptive, not part of the script: the package CTR lies within the
scoring tolerance of 0.05 of the human reference on 95 of 98 VinDr-CXR images and on 35 of 44 NIH images (PA 26 of 29,
AP 9 of 15); the package cardiac width lies within 10 percent on 78 of 81 images.

### 2.3 Re-scoring of the model replies

Table A. Means over the eleven models (percent correct).

| Dataset | Task | Condition | Images | Package truth | Human reference | Lower bound | Upper bound | Without disputed images | Range of the change over models (points) |
|---|---|---|---|---|---|---|---|---|---|
| vindr | ctr | image alone | 98 | 55.3 | 55.9 | 54.8 | 57.1 | 56.4 | -7.1 to +6.1 |
| vindr | ctr | image and layer 1 | 98 | 51.3 | 51.5 | 50.6 | 52.4 | 52.0 | -9.2 to +5.1 |
| vindr | ctr | image and full file | 98 | 98.0 | 95.1 | 94.1 | 95.9 | 95.9 | -3.1 to -1.0 |
| vindr | ctr | annotated image and full file | 98 | 98.0 | 95.0 | 94.0 | 95.9 | 95.8 | -3.1 to -2.0 |
| vindr | heart_mm | image alone | 81 | 47.3 | 45.5 | 44.3 | 46.4 | 45.2 | -8.6 to +2.5 |
| vindr | heart_mm | image and layer 1 | 81 | 40.1 | 41.4 | 40.4 | 42.0 | 41.3 | -6.2 to +9.9 |
| vindr | heart_mm | image and full file | 81 | 99.0 | 95.3 | 94.3 | 97.8 | 97.7 | -3.7 to -3.7 |
| vindr | heart_mm | annotated image and full file | 81 | 99.7 | 96.0 | 94.9 | 98.4 | 98.4 | -3.7 to -3.7 |
| nih | ctr | image alone | 44 | 46.7 | 45.2 | 45.2 | 45.2 | 45.2 | -18.2 to +11.4 |
| nih | ctr | image and layer 1 | 43 to 44 | 41.4 | 41.0 | 41.0 | 41.0 | 41.0 | -13.6 to +9.1 |
| nih | ctr | image and full file | 44 | 98.1 | 76.7 | 76.7 | 76.7 | 76.7 | -22.7 to -18.2 |
| nih | ctr | annotated image and full file | 44 | 97.7 | 76.2 | 76.2 | 76.2 | 76.2 | -22.7 to -18.2 |
| vindr | left_edge | image alone | 100 | 82.2 | 82.2 | 82.2 | 82.2 | 82.2 | +0.0 to +0.0 |
| vindr | left_edge | image and layer 1 | 100 | 96.8 | 96.8 | 96.8 | 96.8 | 96.8 | +0.0 to +0.0 |
| vindr | left_edge | image and full file | 100 | 95.7 | 95.7 | 95.7 | 95.7 | 95.7 | +0.0 to +0.0 |
| vindr | left_edge | annotated image and full file | 100 | 97.0 | 97.0 | 97.0 | 97.0 | 97.0 | +0.0 to +0.0 |
| nih | left_edge | image alone | 50 | 85.8 | 85.8 | 85.8 | 85.8 | 85.8 | +0.0 to +0.0 |
| nih | left_edge | image and layer 1 | 48 to 50 | 94.5 | 94.5 | 94.5 | 94.5 | 94.5 | +0.0 to +0.0 |
| nih | left_edge | image and full file | 50 | 95.1 | 95.1 | 95.1 | 95.1 | 95.1 | +0.0 to +0.0 |
| nih | left_edge | annotated image and full file | 50 | 96.2 | 96.2 | 96.2 | 96.2 | 96.2 | +0.0 to +0.0 |

Per model, image alone against the full file. In square brackets the lower and the upper bound as counts (section 4,
deviation 1); NIH has no disputed images, so its bounds equal the value.

Table B. VinDr-CXR, CTR: correct replies / images (percent), per model.

| Model | Image alone, package | Image alone, human [lower, upper] | Full file, package | Full file, human [lower, upper] |
|---|---|---|---|---|
| claude | 70/98 (71.4) | 76/98 (77.6) [73, 76] | 98/98 (100.0) | 95/98 (96.9) [94, 96] |
| gemini | 49/98 (50.0) | 49/98 (50.0) [48, 51] | 98/98 (100.0) | 95/98 (96.9) [94, 96] |
| gemma4:31b-cloud | 79/98 (80.6) | 82/98 (83.7) [80, 82] | 98/98 (100.0) | 95/98 (96.9) [94, 96] |
| gemma4:e4b-it-qat | 42/98 (42.9) | 35/98 (35.7) [35, 37] | 98/98 (100.0) | 95/98 (96.9) [94, 96] |
| glm-5.3-flash:cloud | 50/98 (51.0) | 51/98 (52.0) [50, 52] | 77/98 (78.6) | 76/98 (77.6) [75, 76] |
| gpt | 28/98 (28.6) | 33/98 (33.7) [32, 35] | 98/98 (100.0) | 95/98 (96.9) [94, 96] |
| kimi-k3:cloud | 73/98 (74.5) | 78/98 (79.6) [76, 78] | 98/98 (100.0) | 95/98 (96.9) [94, 95] |
| medgemma1.5:4b | 52/98 (53.1) | 46/98 (46.9) [45, 48] | 98/98 (100.0) | 95/98 (96.9) [94, 96] |
| minimax-m3:cloud | 67/98 (68.4) | 66/98 (67.3) [66, 68] | 97/98 (99.0) | 94/98 (95.9) [93, 95] |
| mistral-large-3:675b-cloud | 11/98 (11.2) | 10/98 (10.2) [10, 10] | 98/98 (100.0) | 95/98 (96.9) [94, 96] |
| qwen3.5:cloud | 75/98 (76.5) | 77/98 (78.6) [76, 78] | 98/98 (100.0) | 95/98 (96.9) [94, 96] |

Table C. VinDr-CXR, cardiac width: correct replies / images (percent), per model.

| Model | Image alone, package | Image alone, human [lower, upper] | Full file, package | Full file, human [lower, upper] |
|---|---|---|---|---|
| claude | 49/81 (60.5) | 49/81 (60.5) [48, 50] | 81/81 (100.0) | 78/81 (96.3) [78, 80] |
| gemini | 42/81 (51.9) | 42/81 (51.9) [41, 42] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |
| gemma4:31b-cloud | 49/81 (60.5) | 51/81 (63.0) [51, 51] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |
| gemma4:e4b-it-qat | 16/81 (19.8) | 13/81 (16.0) [12, 13] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |
| glm-5.3-flash:cloud | 32/81 (39.5) | 33/81 (40.7) [33, 35] | 72/81 (88.9) | 69/81 (85.2) [69, 71] |
| gpt | 35/81 (43.2) | 28/81 (34.6) [28, 30] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |
| kimi-k3:cloud | 49/81 (60.5) | 47/81 (58.0) [45, 48] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |
| medgemma1.5:4b | 7/81 (8.6) | 6/81 (7.4) [6, 6] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |
| minimax-m3:cloud | 43/81 (53.1) | 45/81 (55.6) [44, 47] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |
| mistral-large-3:675b-cloud | 44/81 (54.3) | 42/81 (51.9) [39, 42] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |
| qwen3.5:cloud | 55/81 (67.9) | 49/81 (60.5) [48, 49] | 81/81 (100.0) | 78/81 (96.3) [77, 80] |

Table D. NIH ChestX-ray14, CTR: correct replies / images (percent), per model.

| Model | Image alone, package | Image alone, human [lower, upper] | Full file, package | Full file, human [lower, upper] |
|---|---|---|---|---|
| claude | 30/44 (68.2) | 22/44 (50.0) [22, 22] | 44/44 (100.0) | 34/44 (77.3) [34, 34] |
| gemini | 29/44 (65.9) | 33/44 (75.0) [33, 33] | 44/44 (100.0) | 34/44 (77.3) [34, 34] |
| gemma4:31b-cloud | 25/44 (56.8) | 25/44 (56.8) [25, 25] | 44/44 (100.0) | 35/44 (79.5) [35, 35] |
| gemma4:e4b-it-qat | 13/44 (29.5) | 12/44 (27.3) [12, 12] | 44/44 (100.0) | 35/44 (79.5) [35, 35] |
| glm-5.3-flash:cloud | 24/44 (54.5) | 24/44 (54.5) [24, 24] | 36/44 (81.8) | 27/44 (61.4) [27, 27] |
| gpt | 14/44 (31.8) | 19/44 (43.2) [19, 19] | 43/44 (97.7) | 35/44 (79.5) [35, 35] |
| kimi-k3:cloud | 26/44 (59.1) | 23/44 (52.3) [23, 23] | 44/44 (100.0) | 34/44 (77.3) [34, 34] |
| medgemma1.5:4b | 15/44 (34.1) | 14/44 (31.8) [14, 14] | 44/44 (100.0) | 35/44 (79.5) [35, 35] |
| minimax-m3:cloud | 19/44 (43.2) | 16/44 (36.4) [16, 16] | 44/44 (100.0) | 34/44 (77.3) [34, 34] |
| mistral-large-3:675b-cloud | 6/44 (13.6) | 6/44 (13.6) [6, 6] | 44/44 (100.0) | 34/44 (77.3) [34, 34] |
| qwen3.5:cloud | 25/44 (56.8) | 25/44 (56.8) [25, 25] | 44/44 (100.0) | 34/44 (77.3) [34, 34] |

- Side orientation: no reply changes its score. The readers' answer equals the package orientation on all 150 images.
- With the full file the models repeat the package value. Against the human reference they are therefore as good as
  the segmentation behind it: 95 of 98 on VinDr-CXR CTR for nine models, 78 of 81 on the cardiac width for ten, and 34
  or 35 of 44 on NIH CTR for ten.
- The gain from the full file over the image alone is positive for all eleven models on VinDr-CXR CTR, on the cardiac
  width and on NIH CTR, also when the lower bound with the file is set against the upper bound without it.
- On NIH CTR the gain against the human reference is small for one model: gemini 33 of 44 with the image alone, 34 of
  44 with the file.
- With the image alone the mean over the models hardly moves, single models move by up to 9 points on VinDr-CXR and 18
  points on NIH, in both directions.
- 959 of 16,409 scored replies change their score between package truth and human reference.

### 2.4 Scintigrams (one reader)

| Question | Result |
|---|---|
| View against the file | 40 of 40 (Wilson 91.2 to 100 percent) |
| Side against the file convention | 39 of 40 (87.1 to 99.6 percent), kappa 0.95; the one differing answer is on an anterior image |
| Activity side against the pixel-based count, 8 images | same side on 4, opposite side on 1, "no clear difference" on 3 |

The reader's comments on the activity images name single joints and foci; the count compares the summed activity of the
two image halves. The two do not answer the same question, which is the likely reason for the low agreement. The side
orientation of the posterior images in the packages is a convention, not metadata; the reader's answers support it on
all 20 posterior images.

### 2.5 AP

Neither radiologist ticked the AP field on any of the 150 CTR images. By the dataset's view position 19 of the 50 NIH
images are AP and 31 PA; of the six NIH images that both readers marked not assessable, four are AP. The subgroup by
view position was not registered (freeze note, section 10). Wording agreed with the first author: "the optional AP
flag was not used"; it is a property of the sheet, whose short rules did not mention the field, not an assessment of
the readers, and no accuracy of projection recognition is computed.

## 3. What changes in the manuscript

1. Remove "No person checked the images or the truths for this study" and the sentence on the AI visual check (both
   still in the journal version by `TODO_lancet.md`). Replace by the reference standard of section 1.
2. "This is a cross-check between automatic segmentations, not a validation": the human reference is now the
   validation. Keep the CheXmask and CXAS cross-checks as secondary.
3. The sentence "These questions therefore test whether a model uses what the file states, not whether the file is
   correct" stands, and the second half now has an answer: the file's CTR is within the scoring tolerance of the
   radiologists on 95 of 98 VinDr-CXR images and on 35 of 44 NIH images.
4. Wherever the text says that models reach about 100 percent on the measurement questions with the full file: add
   "against the package value" and give the figure against the human reference next to it (section 2.3). This is the
   adjustment of the framing that item 3 of section 6 of the protocol requires. The statement that the file improves
   every model is unchanged.
5. NIH: the package CTR is weaker there, and weakest on AP images. The manuscript already calls the NIH scale
   low-confidence; the CTR needs the same caution, with the PA and AP figures of section 2.2.
6. Side orientation: "the patient's right is at the left image edge ... which rests on the display convention, not on
   a header" can now cite the readers: both confirmed it on all 150 radiographs.
7. Marker: no reader saw a side marker on any of the 82 masked images. The sensitivity analysis that removes such
   images from the conflict trials is therefore empty; say so.
8. Limitations: rewrite with section 4.

## 4. Deviations and limitations to state

Deviations from the registered protocol (freeze note section in brackets):

1. No third reader (9). Four of 100 VinDr-CXR CTR images were disputed (CTR difference 0.051 to 0.066). No independent
   radiologist was available, and four images do not meet authorship criteria. The reference on these images is the
   mean of the two radiologists; every re-scored cell carries a lower bound (reply correct against both readers) and an
   upper bound (correct against either), which enclose every result a third reading could have produced, and all
   analyses were repeated without the four images. Decided after the number of disputed images was known and before
   any comparison with package values. The bounds lie at most 4.1 points apart; no statement depends on them.
2. Contact during the reading (8). On 2026-12-22 one radiologist added a comment to an image of block A 95 seconds
   after the other had commented on the same image, with both briefly present. No answer changed; the comment enters
   no statistic.
3. Kappa (11). Not defined for side orientation and marker, because both radiologists gave one answer throughout;
   percent agreement is reported. "View" has one reader; agreement with the file is reported.

Additions that were not registered:

4. AP subgroup of block D by the dataset's view position (10), and the count of images on which the package value lies
   within the scoring tolerance (12).

Limitations:

5. Reading times. All readers were faster than the guide times of the protocol; block C (82 masked images) took 3 and
   1.5 minutes. The timestamps are published with the readings.
6. The AP field was not used and was missing from the sheet's short rules (10).
7. One measurement was made during a server outage and sent again by the reader two days later; the value equals the
   reader's export (7).
8. Before the key was opened it had become known from the packages that all radiographs have the conventional
   orientation, so the result for side orientation was known early (11).
9. The readers are co-authors and read on a computer of the first author; the package values are public, so blinding
   rests on the opaque item ids and on the readers' confirmations.
10. Scintigrams have one reader. NIH has no human reference in millimetres, so `heart_mm` on NIH is not re-scored.
11. The analysis ran once; there is no independent second implementation. Its selection of runs and its scoring
    reproduce all 264 cells of the paper's per-task table against the package truth.

## 5. Confirmations of the readers

By the first author's statements of 2026-12-27, the three readers confirmed by telephone, verbally, "as expected" what
was asked: that no value was looked up during the reading; for R1 and R2 also the contact of 2026-12-22, that no image
was discussed when the computer changed hands, and the AP field. Calls as stated by the first author: R1 on 2026-12-26
at 18:01, NM1 on 2026-12-26 at 19:37, R2 on 2026-12-27 at 06:01 (CET). There is no other record of the calls.

The protocol (section 2) asks for one sentence by e-mail from each reader, stored with the reading files. It sets no
deadline, so the e-mails can still be obtained. Until they exist the manuscript should say "the readers confirmed
verbally to the first author that no value was looked up", not "in writing"; if they are not obtained, add it to the
deviations of section 4. The readers' individual answers on the AP field are still to be entered (freeze note,
section 13).

## 6. Open on the OIP side

- The three reading files are published under the pseudonyms since 2026-12-27 at `bench/reader_readings/` (checksums
  in the freeze note, section 11; `README.md` in the folder). RA reproduces the report with
  `python bench/reader_analysis.py --study --readings bench/reader_readings`; the re-scoring also needs the paper's run
  directories under `bench/results/`. Zenodo: supplement `oip-bench-reader-study-2026-12.zip` in version v0.3.0 of
  the data bundle, published 2026-12-27, https://doi.org/10.5281/zenodo.25677540. The same version holds the
  confirmatory round and the unchanged v0.2.1 files; this is the DOI for the data availability statement.
- Board certification and names of the readers for the author list and Methods.
- The one-sentence e-mails of the three readers that the protocol asks for, and the individual answers of R1 and R2
  on the AP field (section 5).
- Real spend from the consoles and the Zenodo version DOI (unchanged from the confirmatory addendum).

## 7. Pointers

- `docs/reports/reader-study-2026-12-27.md` and `.json` — the unedited output; the `.json` holds every cell and the
  list of the 959 replies whose score changes.
- `docs/paper/RA-reader-protocol-freeze-2026-12-20.md` — freeze, registration, ethics wording, sections 6 to 12 on the
  reading, the deviations and the run.
- `bench/reader_analysis.py`, `bench/reader_stats.py`, `bench/test_reader_analysis.py`, `bench/test_reader_stats.py`.
- `bench/reader/PROTOCOL.md`, `bench/reader/items.json`, `bench/reader/set_key.json`.
