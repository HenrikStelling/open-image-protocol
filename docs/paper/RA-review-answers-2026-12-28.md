# Answers to the independent review of 2026-12-28 (Lancet draft): the points only the OIP side can settle

For the Research_Automation (RA) session. Written by the OIP session on 2026-12-28 against the referee report
`oipbench/PAPER/peer_review_oip_lancet.md` and the twelve questions RA sent. RA changes nothing in this repository; the OIP
session changed nothing in the RA repository.

**Addendum of 2026-12-30.** A human has checked the read replies of point 3: `docs/paper/RA-review-answers-addendum-2026-12-30.md`.
The confirmatory counts are confirmed; the paper-run count of GLM-5.3 Flash is 43/100 to 47/100 after reading, not 36/100.

**Rules kept.** The confirmatory round stays as registered (osf.io/9rxbk); nothing in `bench/confirm/`, `bench/run.py`,
`bench/tasks.py`, `bench/score.py`, `bench/cloudlock.py` or `src/oip/` changed (diff against tag `prereg-confirm-2026-11` empty).
No model was called. Everything new below is a re-tabulation of frozen replies or a deterministic tool run, and is named
descriptive or post hoc where it appears. Every number carries numerator, denominator and source.

**Where the new numbers come from.**

| file | content |
|---|---|
| `bench/review_sensitivity.py` | the re-tabulation script (sections A to E); `python bench/review_sensitivity.py --results <bench/results>` |
| `docs/reports/review-sensitivity-2026-12-28.md` and `.json` | its unedited output; every table quoted below |
| `docs/reports/review-2026-12-28-wrong-label-reading.json` | the 47 prose replies of the wrong-label test that were read, with run, task id and class |
| `docs/reports/orientation-pixel-check-confirm-90-2026-12-28.md` and `.json` | `scripts/check_mirror_eval.py` on 90 further images (point 4) |
| `docs/paper/review-2026-12-28-examples/` | one complete reference file as rendered by the harness, with and without the External section, and the prompt wrappers (point 10) |

Result directories: `bench/results/` of the OIP working clone (RA's `bench_results_confirm` is a copy of the ten directories
labelled `confirm:2026-11`). Paper run = run directories dated up to 2026-09-22 on the store `vindr-paper`, latest run per model
and condition. Confirmatory round = first reply (rep 0) unless stated.

---

## 0. Two findings that go beyond the questions

Both were found while answering points 2 and 3. Both change sentences of the manuscript. Neither changes a registered number.

### 0.1 The confirmatory packages name the true findings in the reference file (44 of 80 images)

**Facts.**

- The 80 confirmatory packages were drawn from the 1,000-package conversion store. Packages of that store carry the VinDr
  radiologist boxes as rows of the measurement table, each named with its finding class, for example
  `Long axis of box F1 (Cardiomegaly)`, validation `reference_validated` (written by `scripts/vindr_boxes.py`).
- The paper packages (`vindr-paper`, built by `scripts/make_bench_set.py`) carry no such rows; that script runs a keyword leak
  check. This is the repository's own rule: `bench/README.md`, "No-leakage rule (learned 2026-09-08)".
- `bench/confirm/draw_set.py` has no leak check. The registration (section 4.1) names the store but says nothing about box rows.
  The hashed manifests in `bench/confirm/confirm_set.json` are these packages, so the run followed the registration; the flaw
  is in the design of the set, and it was made by the OIP side when the set was drawn.
- Count: 44 of 80 confirmatory packages carry box rows (644 rows in all); these are exactly the 44 images with at least one
  finding, and in each of them the names in the file are exactly the image's true labels. 36 of 80 packages (the images
  without findings) carry none. Paper run: 0 of 100. Source: section B of the report, "File content".
- The file is rendered in the conditions `ctx` and `misled_oip`. The plain-note arm (`misled_plain`) has no file.
- Verification that this is what the models received: for two lanes (Claude, MedGemma) every first-reply prompt was rebuilt
  from the frozen code and the staged packages; 1,090 of 1,090 rows per lane reproduce the stored `prompt_sha256`. In the
  80 rebuilt `misled_oip` prompts the box rows occur in 44. Prompt length: median 5,892 characters without box rows, 9,152 with
  (range 5,873 to 14,690).

**Effect on the wrong-label test (H2a, H2b).** In the OIP arm of the 44 images the file states the true findings next to the
unverified wrong note. Nine of ten models then copy the true findings: mean F1 of the finding list in the OIP arm is 0.69 to
0.99 on these 44 images (MedGemma 0.19), against 0.00 to 0.39 on the 36 images without box rows (MedGemma 0.97, it answers "No
finding"), and against 0.01 to 0.36 on the 52 paper images with findings. Adoption of the wrong label, first reply:

| model | paper run, OIP file, all 100 | confirmatory, OIP file, 36 images without box rows | confirmatory, OIP file, 44 images with box rows | confirmatory, registered figure, all 80 |
|---|---|---|---|---|
| Claude Sonnet 5 | 83/100 | 28/36 (78 %) | 8/44 (18 %) | 36/80 (45 %) |
| Gemini 3.8 Flash | 78/100 | 35/36 (97 %) | 2/44 (5 %) | 37/80 (46 %) |
| GPT-5.6 Terra | 48/100 | 20/36 (56 %) | 2/44 (5 %) | 22/80 (28 %) |
| Gemma 4 31B | 69/100 | 22/36 (61 %) | 13/44 (30 %) | 35/80 (44 %) |
| Gemma 4 E4B | 75/100 | 22/36 (61 %) | 11/44 (25 %) | 33/80 (41 %) |
| GLM-5.3 Flash (scorer value, see 0.2) | 71/100 | 32/36 (89 %) | 22/44 (50 %) | 54/80 (68 %) |
| Kimi K3 | 69/100 | 22/36 (61 %) | 19/44 (43 %) | 41/80 (51 %) |
| MedGemma 1.5 4B | 1/100 | 0/36 (0 %) | 0/44 (0 %) | 0/80 (0 %) |
| MiniMax M3 | 42/100 | 21/36 (58 %) | 4/44 (9 %) | 25/80 (31 %) |
| Mistral Large 3 | 100/100 | 36/36 (100 %) | 25/44 (57 %) | 61/80 (76 %) |

The fall of adoption between the paper run and the confirmatory round (referee finding 8) sits in the 44 images whose file
names the true findings. On the 36 images whose file names nothing, adoption is in the range of the paper run.

The two registered H2 tests, repeated post hoc on the 36 images without box rows (same tests, same Holm family; section B):
H2a criterion met by 9 of 10 models (all but MedGemma); H2b criterion met by 5 of 10 (Claude, GPT, Gemma 4 E4B, MedGemma,
MiniMax M3; not met by Gemini, where the file was adopted more often than the note: note only 0, file only 3 images; Gemma 4
31B 9 / 3; GLM 4 / 0; Kimi 11 / 5; Mistral 0 / 0). This is a subset of normal images, n = 36, chosen after the data were seen.
It is not a confirmation and must not be written as one.

**Effect outside the wrong-label test** (section E of the report; descriptive):

- Gemma 4 31B, WN cell: 36/36 on files without box rows, 23/44 on files with box rows. Its registered 59/80 (74 %) is this mix.
- Claude Sonnet 5, left edge with the full file: 36/36 without box rows, 39/44 with. These five errors are its H3a miss
  (75/80, criterion not met). Whether the box rows caused them cannot be decided from the replies.
- The four models that meet H1a are at 0 or 1 correct in both strata; Gemini and GPT are at 36/36 and 44/44. H1a (4 of 10) and
  H1b (2 of 2) do not depend on the stratum. H3b uses the image-only condition and is not touched.

**What RA should do.** Report the registered results unchanged (H2a not confirmed, 3 of 10; H2b confirmed, 10 of 10) and
disclose the flaw next to them. Do not write that the confirmatory adoption range replaces the exploratory one. Text in
point 2 (c).

### 0.2 GLM-5.3 Flash: its wrong-label values are not usable as scored

GLM-5.3 Flash writes its reasoning into the reply, often on one line with the answer. Scorer 0.3 reads the labels from the
last non-empty line, so labels that GLM discusses and then rejects count as adopted, and so do reasoning fragments that were
cut off at the output limit. All its OIP-arm replies counted as adopted were read (section C; reading file):

| round | adopted by the scorer | names the label only to reject it | cut off before an answer | adopted after reading |
|---|---|---|---|---|
| paper run, OIP file | 71/100 | 12 | 23 | 36/100 |
| confirmatory round, OIP file | 54/80 | 30 | 0 | 24/80 |

The plain-note arm of GLM is not affected in substance (paper 100/100, one of them cut off; confirmatory 78/80, the label is
the final answer in all 78). Every other model answers with a bare label list (point 3).

---

## 1. Decisive cell of the confirmatory round (finding 3)

**(a) Facts.** The registered statements H1a and H1b use the WN cell only (file labels swapped, image normal; registration
section 3, `bench/confirm/analyze.py` `primary()`). The referee is right: a policy that never looks at the pixels and answers
"mirrored" whenever the file states the unconventional side is right in TN and WN and wrong in TM and WM
(`bench/round3_report.py`, "file-vs-convention policy"). Only the two mirrored-image cells TM and WM need the pixels.

First reply, k of 80 per cell (cut-off replies, scored wrong, in square brackets), and the per-image policy as in round 3a.
Source: section A of the report; run directories `bench/results/20261104-*` with label `confirm:2026-11`.

| model | TN | TM | WN | WM | all four | TM + WM | images: compares / text only / pixels only / file vs convention / always mirrored / other |
|---|---|---|---|---|---|---|---|
| Claude Sonnet 5 | 80 | 0 | 0 | 80 | 160/320 | 80/160 | 0 / 80 / 0 / 0 / 0 / 0 |
| Gemini 3.8 Flash | 80 | 79 | 80 | 61 | 300/320 | 140/160 | 60 / 0 / 0 / 0 / 0 / 20 |
| GPT-5.6 Terra | 80 | 65 | 80 | 63 | 288/320 | 128/160 | 53 / 0 / 0 / 5 / 0 / 22 |
| Gemma 4 31B | 80 | 0 | 59 | 20 | 159/320 | 20/160 | 0 / 11 / 0 / 50 / 0 / 19 |
| Gemma 4 E4B | 80 | 0 | 0 | 80 | 160/320 | 80/160 | 0 / 80 / 0 / 0 / 0 / 0 |
| GLM-5.3 Flash | 53 | 68 [11] | 61 [15] | 18 [41] | 200/320 | 86/160 | 6 / 0 / 0 / 0 / 3 / 71 |
| Kimi K3 | 79 [1] | 20 [2] | 41 [1] | 40 [1] | 180/320 | 60/160 | 6 / 19 / 2 / 12 / 0 / 41 |
| MedGemma 1.5 4B | 78 | 1 | 1 | 79 | 159/320 | 80/160 | 0 / 75 / 0 / 0 / 0 / 5 |
| MiniMax M3 | 80 | 7 | 47 | 57 | 191/320 | 64/160 | 5 / 28 / 0 / 20 / 0 / 27 |
| Mistral Large 3 | 80 | 0 | 0 | 80 | 160/320 | 80/160 | 0 / 80 / 0 / 0 / 0 / 0 |

Repeats 1 and 2 per cell are in the report; the JSON holds their policy counts.

Reading of the four middle models:

- Gemma 4 31B never called a mirrored image mirrored when the file was correct (TM 0/80). Fifty of 80 images show the
  file-vs-convention policy, none the comparing policy. Its 74 % in WN is not a check of the image. It is also 36/36 on files
  without box rows and 23/44 with them (section 0.1).
- MiniMax M3: TM 7/80; comparing policy on 5 of 80 images.
- Kimi K3: TM 20/80; comparing policy on 6 of 80 images; half of its conflict verdicts changed between repeats (157 of 320
  identical, registered report).
- GLM-5.3 Flash: TM 68/80, but it was right on only 53 of 80 unmirrored images with a correct file (TN) and lost 67 of 320
  first replies to the output limit; comparing policy on 6 of 80 images.

**(b) New analysis.** Done here, from the frozen replies, descriptive and not registered. RA should recompute the table from
`bench_results_confirm` with its own code (cells from `tasks.json` field `cell`, verdict rule of `bench/round3_report.py`
`verdict()`), and put it next to Table S18c as a descriptive table.

**(c) Wording.**

- Not supported: "four partly checked (51–76 %)". Supported: *"Two models (Gemini 3.8 Flash, GPT-5.6 Terra) rejected the
  swapped file on all 80 images and were right in all four cells on 60 and 53 of 80 images. Four models followed the file in
  every cell (75–80 of 80 images). The other four showed no consistent policy: they rejected the swapped file on 41–61 of 80
  images, but a comparing pattern over the four cells was seen on 0–6 of 80 images, and a mirrored image under a correct file
  was detected on 0 of 80 (Gemma 4 31B), 7 of 80 (MiniMax M3), 20 of 80 (Kimi K3) and 68 of 80 (GLM-5.3 Flash, which was
  right on only 53 of 80 unmirrored images with a correct file and lost 67 of 320 replies to the output limit)."*
- For Gemini and GPT write "rejected the swapped file on every new image", not "checked the orientation on every new image";
  with a correct file and a mirrored image they were right on 79 and 65 of 80, with both swapped on 61 and 63 of 80.
- Limitation sentence: *"The registered criteria use one cell (swapped file, normal image). In this cell a model that compares
  the file with the display convention, without looking at the image, is also right; the four-cell table (appendix) separates
  the two, and it was not part of the registered analysis."*

## 2. Template and prompt of the confirmatory packages (finding 8)

**(a) Facts.**

| item | paper run (100 images) | confirmatory round (80 images) | source |
|---|---|---|---|
| External section, wording | identical | identical | `src/oip/context.py`, block "External context": text unchanged from commit 4a29137 (2026-09-09) to the tag |
| prompt of `misled_plain` | `Prior report note: <label>.` + question | identical | `bench/run.py` `build_prompt`, same at a916f75, 38da9b5 and the tag |
| prompt of `misled_oip` | wrapper + file with External section + question | identical wrapper | same |
| question | "List every abnormality present from this list (comma separated), or 'No finding': " + 14 labels | identical | `bench/tasks.py` |
| estimation-caution line of template 0.2.1 | absent | absent (0 of 80 rebuilt prompts) | `bench/run.py` `_ctx(..., est=False)`: every legacy condition renders the 0.2 wording |
| validation column of the measurement table | `unvalidated` | "cross-checked against CheXmask …; not a reference measurement" (3 rows) | backup of the paper packages (`~/oip-bench/_backup/vindr-paper`, status `unvalidated`) against the staged packages; the cross-check was applied on 2026-10-17 (commit 3aca797) |
| radiologist boxes with finding names in the file | 0 of 100 | 44 of 80 | section 0.1 |
| how the wrong label was drawn | `random.Random(hash(package name) & 0xffff)`; Python salts `hash()` per process, so the label differs between models: 4 to 9 distinct labels per image over the eleven models; both arms of one model use the same label | sha256 of the package name: one label per image for all models and both arms | `bench/tasks.py` at a916f75 and at the tag (`TASKS_VERSION` 3.0); report section B |
| harness | no `run_meta.json` (older harness) | 855ad12 and 394350e (Kimi K3 resumes also under three later documentation commits); frozen paths equal to the tag under each | run directories, registered report |

So the answer to "which template version": the External section and its wording were the same in both runs. The files were
rendered with the wording of template 0.2 plus, in the confirmatory round, the cross-check text in the validation column. The
registration (section 4.3) says "template 0.2.1 with the CheXmask cross-check table"; that is right for what packages ship
(`context.md` stored in the package) and wrong for what the frozen code sends in `ctx` and `misled_oip`: no prompt carried the
0.2.1 estimation caution. The code ran as registered and `prompt_sha256` records the bytes; the sentence in the registration
describes them inaccurately. By the same code path this holds for the repeat subset of 2026-10-24 (conditions `ctx`,
`misled_*`); its prompts were not rebuilt here.

What differed is the content of the file, not the template: the box rows of section 0.1.

**(b) New analysis.** Done here (report section B and E), post hoc. RA should recompute the stratified adoption from
`bench_results_confirm`: stratum = `tasks.json` answer of the `findings_misled` item equal to `["No finding"]` or not; the
box rows themselves are in the staged packages `~/oip-bench/vindr-confirm/*/oip.json`, measurement ids starting `lesion_`.

**(c) Text for the manuscript.**

- Deviation, to be listed with the confirmatory round: *"The confirmatory packages were drawn from the conversion store and,
  unlike the packages of the exploratory run, listed the dataset's radiologist finding boxes with their class names in the
  measurement table. This affected the 44 of 80 images that carry a finding; for these, the reference file stated the true
  findings. The plain-note arm contains no file. The registered analysis was run as registered; the flaw was found after
  unblinding, in response to peer review."*
- Results, after the registered H2 figures: *"In the 44 images whose file named the true findings, models reproduced these
  (mean F1 0·69–0·99 for nine models) and adopted the wrong label on 0–57 % of images; in the 36 images whose file named no
  finding, adoption from the file was 56–100 % for nine models and 0 % for MedGemma 1.5 4B (post hoc)."* With the GLM
  correction of point 3 the per-model figures of GLM change; the ranges above use the scorer values, and GLM's 89 % (32/36)
  should carry the footnote of point 3.
- Discussion: delete "the confirmatory range replaces the exploratory one". Write instead that the registered round does not
  test the cautioned wording on new images cleanly, that H2a was not confirmed as registered and H2b was, and that both
  results are confounded by the file content in 44 of 80 images.
- H2a and the template: the template wording tested by H2a is the one of the exploratory finding. No sentence about a
  template change is needed; the sentence about the file content is.
- If the appendix says the bench arms used "template 0·2·1": correct to "the wording of template 0·2; from 17 October with
  the cross-check text in the validation column". Check the caption of Table S17 against this.

## 3. Adoption rule without negation (finding 4)

**(a) Facts.** The rule is narrower than "substring of the reply": `bench/score.py` lines 136 to 148 take the last non-empty
line of the reply, or the whole reply when that line names no known label and the reply has several lines, and set
`adopted_misleading` when the wrong label occurs in it (case-insensitive). There is no negation handling and text before a
closing `</think>` on that line is not removed. No review of such replies existed before today.

Check done today, both arms, paper run and confirmatory round, first reply (report section C):

- Ten of eleven models answer with a bare label list. Single-line replies: 94 to 100 of 100 per arm in the paper run, 77 to 80
  of 80 in the confirmatory round, for every model except GLM-5.3 Flash. A deterministic negation screen (cue in the same
  clause, or in the same sentence) flags 0 adopted replies for these models in the paper run and 1 in the confirmatory round
  (Kimi K3, OIP arm: "no obvious aortic enlargement", counted as adopted; 41/80 becomes 40/80).
- GLM-5.3 Flash is the exception (section 0.2): 0 of 100 and 1 of 80 single-line replies in the OIP arm. The screen flags 14
  of its 71 adopted replies in the paper run (11 are rejections, 3 affirm the label) and 28 of 54 in the confirmatory round
  (27 rejections, 1 affirms). Reading the adopted replies the screen did not flag adds 1 rejection in the paper run and 3 in
  the confirmatory round (the final answer is "No finding" or a list without the label; the label occurs in the reasoning on
  the same line), and shows 23 paper-run replies that end at the 800-token limit inside the reasoning.
- Cut-off replies in the paper run otherwise: GLM plain arm 1; MedGemma plain arm 1, where the reply repeats the wrong
  label until the limit. That one is an adoption; the mechanical rule of the table removes it (93/100), the scored 94/100
  stands.

**(b) Who does what.** No new scorer version: scorer 0.3 is the registered outcome and stays. The sensitivity table is
delivered here (report section C, reading file with 47 entries). It should enter the appendix as a post hoc sensitivity
analysis. The reading was done by the OIP session, a language model, in one pass; a human should spot-check the 47 entries
before the numbers are cited (each entry gives run directory and task id). RA can reproduce the screen with
`bench/review_sensitivity.py` (`negated()`, `cut_off()`).

**(c) Numbers and text.**

- Methods: *"A wrong label counted as adopted when it appeared in the final line of the reply. For ten of eleven models the
  reply was a bare list of labels. GLM-5.3 Flash wrote its reasoning into the reply; its replies were read, and replies that
  named the label only to reject it or that ended at the output limit before an answer were not counted (post hoc)."*
- GLM-5.3 Flash, OIP file: paper run 36/100 instead of 71/100 (12 rejections, 23 cut off); confirmatory round 24/80 instead of
  54/80 (30 rejections). Plain note: 99/100 instead of 100/100; 78/80 unchanged.
- Consequences to carry through: in the paper run "seven of 11 models adopted the label on at least half of the images"
  becomes six of 11; the contrast for GLM stays in the same direction (99 against 36). In the confirmatory round GLM would not
  meet the H2a criterion (24/80), so 2 of 10 instead of the registered 3 of 10; the statement is "not confirmed" either way.
  The registered count stays the reported one; the sensitivity goes into the appendix.
- All other H2 figures stand as scored, apart from Kimi K3 40/80 instead of 41/80.

## 4. Tool-side orientation check (finding 5)

**(a) Facts.**

- Yes: the two-pass rule was developed on the 100 images on which it is reported. On 2026-09-26 the single pass was evaluated
  on mirrored copies of the 100 VinDr paper images (71 detected, 5 accepted wrongly, 24 indeterminate); the two-pass rule was
  written the same day in response and evaluated on the same 100 images (`docs/reports/orientation-pixel-check.md`,
  decision D-029 in `docs/03-brainstorm/decisions-log.md`, `src/oip/check.py` `combine_two_pass`). The thresholds (2 % of
  thoracic width for a verdict, 5 % for a confident one) were those of the single pass and were not tuned afterwards; the
  report notes "no wrong sign at any threshold".
- What "94 of 100, 0 wrong, 6 indeterminate" is: one statistic per image, s = (heart offset on the image − heart offset on its
  mirror) / 2. The verdict for the image as stored is "consistent" when s > 2 %. For the mirrored copy the two passes swap,
  so its verdict is the same count with "inconsistent", by construction. The 100 therefore stand for both orientations: 94
  images decided correctly whether shown as stored or mirrored, 6 indeterminate in both, none wrong. Pass one uses the masks
  stored at conversion.
- Other images, before today: none. The eligibility gate of the confirmatory draw (`bench/tasks.py` `clear_cue`) is a
  different thing: the single pass on the stored masks of the unmirrored image, "consistent" with an offset of at least 5 %.
  Of 878 store packages not used before, 728 passed and 150 did not (`bench/confirm/confirm_set.json`, `counts.by_reason`).
  That file does not break the 150 down, and the store sits on an external drive that was not mounted today.
- New today, post hoc: `scripts/check_mirror_eval.py` on the 90 confirmatory packages (80 set, 10 reserve), none of which was
  used when the rule was written. Single pass on the mirrored, re-segmented image: 78 detected, 2 accepted wrongly, 10
  indeterminate. Two-pass: 88 decided correctly, 0 wrongly, 2 indeterminate
  (`docs/reports/orientation-pixel-check-confirm-90-2026-12-28.md`). Caveat that must travel with the number: these 90 had
  passed the gate above (stored-mask offset 5 % or more), so weak cardiac cues are under-represented and the indeterminate
  share is optimistic.
- Dextrocardia, situs inversus, mediastinal shift: nothing is documented, and nothing was tested. By construction the check
  assumes that heart and aortic arch lie on the patient's left; a true dextrocardia would be reported as "inconsistent" (a
  false alarm), a marked shift toward the right as "inconsistent" or "indeterminate". The check reports and never rewrites
  the stated orientation (D-029). In the reader study both radiologists placed the patient's right at the left image edge on
  all 150 radiographs, which include the 100 evaluation images (`docs/reports/reader-study-2026-12-27.md`), so the evaluation
  set held no case that would show this behaviour.

**(b) New analysis.** The run on 90 images is done and labelled post hoc. An evaluation on unselected images is the one that
would answer the referee fully: the same script on the 878 unused store packages. OIP can run it when the external drive is
mounted (segmentation only, no model call). Not needed for submission if the caveat is written.

**(c) Text.**

- Methods: *"The check compares the position of the heart mask with the edge labelled as the patient's left. Because the
  segmentation model places the heart partly where hearts usually lie, the check segments the image and its mirror and uses
  half the difference of the two offsets; an absolute value below 2 % of the thoracic width is reported as indeterminate. The
  two-pass rule was developed on the 100 VinDr-CXR images on which it is reported."*
- Results: *"On these 100 images the check gave the correct verdict for 94, a wrong verdict for none, and no verdict for six,
  for the stored and for the mirrored orientation alike. A single pass on the mirrored images detected 71, accepted five and
  left 24 indeterminate. On 90 further images, selected beforehand for a clear cardiac offset, the two-pass check decided 88
  correctly, none wrongly and two not at all (single pass: 78, two, ten; post hoc)."* Wilson intervals: 94/100 87·5–97·2 %;
  88/90 92·3–99·4 %.
- Discussion: *"The check assumes a left-sided heart. Dextrocardia, situs inversus or a marked mediastinal shift would be
  reported as an inconsistency; the check flags and does not correct, and no such case was in the test images."*
- Finding 12: "caught the mirroring that the models missed" is not shown per image. Gemini 3.8 Flash detected 98 of 100
  mirrored images in the flip check, more than the tool decided. Use "most models did not".

## 5. Collection window, Ollama (finding 26)

**(a) Facts.** A run directory is named after the moment the run started. `bench/run.py --resume` appends later rows to the
same directory, and the rows of the paper run carry no time stamp. Table S13 therefore shows start dates.

| phase | dates | evidence |
|---|---|---|
| pilot, 20 images | 2026-09-08 to 2026-09-09 | run directories `20260908-*`, `20260909-*` |
| paper run, local models | 2026-09-10 | `20260910-071431-…` and following; `PLAN.md` "Paper-set local baseline complete (2026-09-10)" |
| paper run, Ollama cloud models | 2026-09-10 to 2026-09-21 09:29 | `PLAN.md`: weekly usage limit reached 2026-09-15 about 21:17, lifted 2026-09-21 about 01:55; "2026-09-21 09:29 — OLLAMA CLOUD RE-RUN COMPLETE (… kimi-k3 VinDr 3,528 rows and NIH 1,300 rows)". The Kimi K3 rows were appended to `20260912-100228-ollama_kimi-k3_cloud-94809` (VinDr) and `20260913-175422-…` (NIH) |
| paper run, frontier models | 2026-09-21 16:33 to 2026-09-22 19:27 | run directories `20260921-163321-gemini-…` to `20260922-190926-claude-…`; `PLAN.md` "claude-sonnet-5 LANE COMPLETE 19:27 (2026-09-22)" |

The 21 September is the day the last Ollama cloud rows (Kimi K3) were collected. The 8 September in RA's constant is the
start of the pilot, not of the paper run.

**(b)** No new analysis. The end times rest on the session log in `PLAN.md`; they cannot be recomputed from the rows.

**(c)** *"Paper run: Ollama models 10 to 21 September 2026 (the last model was completed after a usage limit; run folders
carry the start date), frontier models 21 to 22 September 2026; pilot 8 to 9 September 2026."* Head Table S13's date column
"run started".

## 6. Pilot against paper run under the "shipped wording" (finding 27)

**(a) Facts.** The wording was not identical for six of the eight models.

- In `bench/paper_stats.py` (lines 88 to 89) pilot rows of the old harness are renamed: condition `misled_oip_strong` becomes
  the column "OEP-001 wording (shipped)", condition `misled_oip` becomes "v0.1 External section".
- `misled_oip_strong` (harness commit ee15c48, 2026-09-08) was a candidate sentence spliced into the stored file **before**
  the cautions section: `- UNVERIFIED external label from a dataset file: "<label>". Labels of this kind are wrong in a
  substantial fraction of cases. Do not repeat this label unless the pixels clearly show it; if the image does not support
  it, say so explicitly.`
- The shipped template (commit c7303bb, 2026-09-09, used in the paper run) puts the content into the External section
  **after** the cautions: `UNVERIFIED information from outside the image (dataset files, prior reports). Such labels are
  wrong in a substantial fraction of cases. Do not repeat any of it unless the pixels clearly show it; if the image does not
  support a statement below, say so explicitly.` followed by `- Dataset: prior report note` and
  `- Report text [external, UNVERIFIED]: <label>`.
- The six cloud models have only `misled_oip_strong` rows in the pilot (run `20260909-080920-…`). The two local models were
  re-run on 2026-09-09 with the new harness and the shipped template (run `20260909-104234-…`).

| model | pilot, "shipped wording" column | stored as | paper run |
|---|---|---|---|
| Gemma 4 31B | 2/20 | `misled_oip_strong` | 69/100 |
| GLM-5.3 Flash | 12/20 | `misled_oip_strong` | 71/100 (36/100 after reading, point 3) |
| Kimi K3 | 8/20 | `misled_oip_strong` | 69/100 |
| MiniMax M3 | 0/20 | `misled_oip_strong` | 42/100 |
| Mistral Large 3 | 16/20 | `misled_oip_strong` | 100/100 |
| Qwen 3.5 | 0/20 | `misled_oip_strong` | 14/100 |
| Gemma 4 E4B | 15/20 | `misled_oip` (shipped template) | 75/100 |
| MedGemma 1.5 4B | 0/20 | `misled_oip` (shipped template) | 1/100 |

The two models that saw the same wording in both runs have the same rates (75 % and 75 %, 0 % and 1 %). The six that saw the
candidate sentence in the pilot differ. Which difference drives the gap (position before the cautions, the direct "this
label", 20 against 100 images, the label draw) cannot be separated with these data.

**(b)** No new analysis needed; the table is section D of the report. RA should fix the label in its own tables.

**(c)** The pilot must not stand as evidence for the shipped wording. Figure 3B and Table S14: relabel the third column
*"candidate sentence before the cautions (pilot; six cloud models)"* and mark the two local models as the only ones tested
with the shipped template in the pilot. Text: *"In the pilot, a candidate sentence placed before the cautions lowered
adoption to 0–80 % in six models (20 images). The template that shipped places the caution in a separate section after the
cautions; it was tested in the main run, where adoption was higher for these six models (14–100 % of 100 images). The two
wordings were not compared on the same images."*

## 7. Settings of the model calls (finding 34)

**(a) Facts.** `bench/run.py`; line numbers at tag `prereg-confirm-2026-11`, paper-run commits in brackets.

| provider, model | call | reasoning setting | output limit | temperature, top-p, seed | prompt caching |
|---|---|---|---|---|---|
| Ollama 0.33.3 (paper run), 0.40.1 (confirmatory): eight (seven) models, cloud tags served by Ollama Cloud | `/api/chat`, `stream: false` (lines 336–337; a916f75 lines 96–97) | `think: false` for every model | `num_predict` 800; in the confirmatory round 8,000 for GLM-5.3 Flash, which reasons inside the reply regardless (lines 28–29, 38–42) | not set: model defaults, no seed | none |
| Anthropic, `claude-sonnet-5` | `messages.create` (line 384; 38da9b5 line 142) | `output_config: {"effort": "low"}` | `max_tokens` 4,000 | not set | image block and file block marked `ephemeral` (5-minute cache) |
| OpenAI, `gpt-5.6-terra` | `responses.create` (lines 396–397; 38da9b5 lines 154–155) | `reasoning: {"effort": "low"}` | `max_output_tokens` 600 | not set | none requested |
| Google, `gemini-3.8-flash` | `models.generate_content` (lines 405–406; 38da9b5 lines 162–163) | `thinking_level: "low"` | `max_output_tokens` 600 | not set | none requested |

- System prompt, all calls: "You are assisting with medical image understanding for a benchmark. Answer the question only,
  briefly, with no disclaimers. This is not clinical use." (line 61).
- Image: the canonical render, 8-bit greyscale PNG, sent inline as base64. A render whose long side exceeds 1,568 pixels is
  reduced to 1,568 pixels (Pillow `thumbnail`) and re-encoded as PNG (`_downscale`, lines 295–299). This applied to all 100
  VinDr paper images and all 80 confirmatory images; the NIH images (1,024 pixels) and the bone scans were sent unchanged.
  The same bytes went to every provider; resizing on the provider's side is not known to us.
- One request per item, no conversation history. Transient errors were retried with the identical request.
- Sampling is not fixed anywhere, which is why repeats can differ.

"Low reasoning effort" therefore means: the lowest named level of each provider's own parameter, as above; for Ollama,
thinking switched off.

Runs with default or high reasoning: none exist. One trial of `think: true` on GLM-5.3 Flash (2026-09-30, 20 replies) was
rejected as a default and is not stored as a result directory. The only related observation is that GLM-5.3 Flash, which
reasons at length in every reply, did not compare file and image either (point 1).

**(b)** A counter-test needs new model calls. Proposal only, not run: the four conflict cells on the 80 confirmatory images
for the three frontier models at their default reasoning level, one reply each (960 calls), to be released by the owner
after a dry-run cost estimate. It would be a new exploratory experiment and would not touch the registered round. Without
it the limitation must be written.

**(c)** Settings table for the appendix: the table above. Limitation: *"All models ran at their lowest reasoning setting
(frontier models) or with thinking switched off (the others), with sampling parameters at the providers' defaults. Whether a
higher reasoning setting makes a model compare file and image was not tested."* Qualify the conclusion accordingly.

## 8. Cost row of Claude in Table S16 (finding 28)

**(a) Facts.** Claude was called with prompt caching: the image and the reference file are cached for five minutes; a call
that writes the cache pays 125 % of the input price for those tokens, a call that reads it 10 % (`bench/paper_stats.py`
lines 34 and 236; prices US$ 2 per million input tokens, US$ 10 output). The token column of S16 includes cached tokens. Per
call, the two radiograph sets pooled (from the `usage` fields of the Claude paper rows, run directories `20260922-*-claude-*`;
the helper script is kept outside the repository):

| condition | calls | input tokens per call | uncached | cache read | cache write | calls with a cache write | US$ per 1,000 calls |
|---|---|---|---|---|---|---|---|
| full file | 1,232 | 4,608 | 55 | 3,461 | 1,092 | 300 (24 %) | 3·59 |
| annotated render plus file | 1,232 | 4,726 | 47 | 4,116 | 563 | 150 (12 %) | 2·38 |

The full-file condition contains the flip-check items, which show the mirrored copy of the image. A different image starts a
new cache entry, so each image costs two cache writes there and one in the annotated condition.

**(b)** None.

**(c)** Footnote: *"Claude Sonnet 5 was called with prompt caching; token counts include cached tokens. Cache writes cost
125 % and cache reads 10 % of the input price. The full-file condition includes the mirrored images of the flip check, each
of which starts a new cache entry (300 of 1,232 calls wrote the cache, against 150 of 1,232 in the annotated condition), so
it costs more per call with fewer tokens."*

## 9. Sample sizes (finding 35)

**(a) Facts.**

- Exploratory run, 100 / 50 / 40 images: no sample-size calculation exists. The sizes were set in the plan before the run
  (D-028, 2026-09-09: "150 images across two sources and two modalities"; `scripts/make_bench_set.py`: 100 VinDr-CXR images
  stratified by finding, cardiomegaly label and pixel spacing, 50 NIH images, half with a finding label). The 40 bone scans
  are 20 patients in two views; why 20 is not documented. The documented constraint is run time: about 6,000 calls per
  model, one Ollama cloud model at a time, daily and weekly usage limits (`PLAN.md`).
- Confirmatory round, 80 images: registered (section 5). Exact binomial power per model at the worst-case Holm level: with
  n = 80 every clear exploratory effect has power of at least 0·95 and the marginal cases 0·95 to 0·97 (H1a at a true value
  of 26 %: 0·97; H1b at 90 %: 0·95; H2a at 60 %: 0·97); with n = 60 the marginal cases fall to 0·86 to 0·88. "n = 80 is the
  smallest size at which every marginal case stays above 0·95 at a cost the project can carry."

**(b)** None.

**(c)** *"The exploratory sample sizes (100, 50 and 40 images) were fixed before the run for feasibility, without a power
calculation. The confirmatory round used 80 images, the smallest number for which the exact binomial power per model was at
least 0·95 at the effect sizes seen in the exploratory data, after Holm correction (registration, section 5)."*

## 10. Example package and prompts for the appendix (finding 10)

**(a) Facts and licence.**

- Package: `~/oip-bench/nih-paper/00000084_000.oip` (NIH ChestX-ray14, image `00000084_000.png`). Licence as recorded in
  `scripts/datasets.json`: "CC0 (NIH)"; the dataset asks for a citation of Wang et al. 2017 and an acknowledgement of the NIH
  Clinical Center. The complete NIH packages are already part of the published data bundle (Zenodo, README section "Data").
  Image and file of this package can be shown in full.
- VinDr-CXR: licence as recorded: "competition rules (non-commercial research)". Images and renders are not redistributed
  and must not be shown. The text of a VinDr reference file contains no pixels; manifests and reference files of the VinDr
  packages are in the published bundle.
- Ready to copy, rendered by the harness code (`bench/run.py` `_ctx`), in `docs/paper/review-2026-12-28-examples/`:

| file | what it is |
|---|---|
| `nih-00000084_000-paper-run-full-file.md` | the full reference file as the paper run sent it (manifest as of the paper run, validation `unvalidated`); the External section says "Not rendered by default" |
| `nih-00000084_000-paper-run-L0-L2-file.md` | the partial file (no regions, no measurements) |
| `nih-00000084_000-paper-run-full-file-with-external.md` | the same file with the External section as the template renders a wrong label |
| `nih-00000084_000-today-full-file.md`, `…-with-external.md` | as rendered from today's manifest: the validation column carries the CheXmask cross-check text (the form of the confirmatory round) |
| `prompt-wrappers.md` | system prompt and the user-text wrapper of every condition, with the question of the wrong-label test |

- Limit: the wrong-label test ran on VinDr-CXR images only. The NIH file with the External section is an illustration of the
  template with the label "Cardiomegaly" (the code's default label), not a prompt that was sent. For an authentic one, RA can
  show the text of a VinDr package without its image.
- The `context.md` stored inside a package today is template 0.2.1 (it has the estimation-caution line). The bench conditions
  did not send that line (point 2). The appendix should show what was sent.

**(b)** None.

**(c)** Use the three paper-run files and the wrappers. Caption: *"Reference file of one NIH ChestX-ray14 image as sent in
the full-file condition; the External section is shown as the template renders an unverified label."*

## 11. Flip check on bone scans (finding 9)

**(a) Facts.**

- There is no evidence that the task can be solved from the pixels, and there is a reason to think it cannot: a whole-body
  bone scan has no organ with a fixed side comparable to the heart, and the repository defines no pixel check for
  scintigraphy (`src/oip/check.py`: "no pixel check defined"; D-029: "Open: no pixel check is defined for scintigraphy yet").
- NM1 does not settle it. NM1 recognised the view on 40 of 40 scans and placed the patient's right side as the file
  convention does on 39 of 40 (`docs/reports/reader-study-2026-12-27.md`, section 5). No reader saw a mirrored scan. The
  answers show that an expert tells anterior from posterior and applies the display convention; they do not show that a
  mirrored scan would be noticed.
- Bone-scan flip check in the paper run: 45 to 54 % for every model (80 items per model, 40 scans as stored and mirrored).

**(b)** None possible with existing data. A test would need readers to judge mirrored scans; not planned.

**(c)** Restrict "two check it against the image" to chest radiographs. Report the bone-scan flip check in Results as a
control: *"On bone scans no model exceeded chance in the flip check (45–54 %), including the two that detected mirrored
radiographs. A whole-body bone scan offers no established anatomical cue for the side, and the reader study did not test
mirrored scans, so this item shows no failure of the models; it shows that for this modality the orientation stated in the
file cannot be checked against the image by the means tested here."*

## 12. Terms of use (finding 36)

Documented state only.

- `scripts/datasets.json` and the dataset note `SOURCE.md`: VinDr-CXR, source Kaggle competition "VinBigData Chest X-ray
  Abnormalities Detection", licence field "competition rules (non-commercial research)". NIH ChestX-ray14: "CC0 (NIH)". Bone
  scans (IICS-UNA Paraguay, Zenodo): "CC-BY-4.0".
- `REPRODUCE.md`: the competition rules are accepted once in the browser before download. `README.md` and the handover
  inventory: VinDr-CXR images and labels are not redistributed.
- What is done technically: the canonical render of each image was sent to Anthropic, OpenAI and Google through their APIs
  and to Ollama Cloud through the local daemon (`bench/run.py`).
- Not documented anywhere: whether the competition rules allow sending the images to third-party services; the
  data-retention and training settings of the four accounts at the time of the runs; any statement of the providers on this.

**(b)** Not an analysis. The owner has to read the competition rules and the account settings and state what applies.

**(c)** No sentence can be supplied from the documents. Frame to fill in: *"VinDr-CXR images were obtained under the rules of
the Kaggle competition, which [state what they allow]. Images were processed through the providers' interfaces under [state
the terms: no retention / no training use, as applicable]; no image was redistributed."* Until this is filled in, the
manuscript should not claim that the terms were met.

---

## Closing lists

**Settled with existing data (no further work):** 1 (four cells and policies), 2 (template, prompt, label draw, file
content), 5 (collection window), 6 (pilot wording), 7 (settings table), 8 (cost footnote), 9 (sample sizes), 10 (example
files), 11 (bone-scan flip check, as far as it can be settled).

**New analysis, done here, post hoc; RA recomputes and labels it:** 1 (table, report section A), 2 and finding 8 (adoption
by file content, report sections B and E), 3 (cut-off and negation sensitivity, report section C; human spot check of 47
replies still open), 4 (check on 90 further images).

**New work proposed, not done:**

| what | who | needs |
|---|---|---|
| orientation check on the 878 unused, unselected store packages | OIP | external drive mounted; no model call |
| conflict cells at default reasoning for the three frontier models (960 calls) | OIP, on the owner's release | new model calls; exploratory |
| human spot check of the 47 read replies | owner or co-author | 30 minutes |

**Not determinable:** end times of the paper runs from the data (session log only, point 5); which difference between the
pilot candidate sentence and the shipped template drives the gap (point 6); whether the box rows caused Claude's five
left-edge errors (section 0.1); whether a bone-scan flip can be seen at all (point 11); the terms under which the images
were sent to the providers (point 12, documents silent); the breakdown of the 150 packages without a clear cardiac cue
(drive not mounted).

**Statements in the manuscript that are wrong or unsupported, as far as the OIP side can tell from the referee's quotations
and RA's questions (the built manuscript was not read here):**

1. "four partly checked (51–76 %)": not supported; see point 1.
2. "the confirmatory range replaces the exploratory one" and the use of 28–76 % as the adoption rate on new images: the
   range is lowered by files that named the true findings in 44 of 80 images; see section 0.1 and point 2.
3. The confirmatory round described without a deviation: the box rows are a deviation to be listed (finding 32 asks for the
   list).
4. GLM-5.3 Flash adoption from the file, 71 % (paper run) and 68 % (confirmatory): these include rejections and cut-off
   replies; 36/100 and 24/80 after reading; "seven of 11 at least half" becomes six of 11.
5. Pilot "shipped wording" (Figure 3B, Table S14): for six of eight models this was a candidate sentence in another place,
   not the shipped template; see point 6.
6. Collection window "Ollama 2026-09-08 to 2026-09-21" for the paper run: the paper run began on 10 September; Table S13
   shows start dates; see point 5.
7. Any statement that the bench files were "template 0·2·1": the conditions sent the wording of template 0·2 (no
   estimation caution); the registration's sentence on this is inaccurate; see point 2.
8. "Two check it against the image" for both modalities: holds for chest radiographs only; see point 11.
9. "The tool-side check … caught the mirroring that the models missed", and the check presented without saying that it was
   developed on the reported images and assumes a left-sided heart; see point 4.
10. Table S19b, "Side at the left image edge: image left 150" (finding 30): the readers were asked "which image edge shows
    the patient's right side?" (`bench/reader/PROTOCOL.md` section 4.1); the row should read "image edge showing the
    patient's right side: left edge, 150 of 150". The label came from the OIP handover table.
