# Pixel-side orientation check (`oip check` 0.1.0) on vindr-confirm-plus-reserve, n = 90

> Note added by hand, 2026-12-28: post hoc run for `docs/paper/RA-review-answers-2026-12-28.md`, point 4. The 90 packages are the confirmatory set (80) and its reserve (10), linked into one folder. None was used when the two-pass rule was written, but all 90 had passed the eligibility gate of the confirmatory draw (single pass on the stored masks, offset of at least 5 % of the thoracic width), so weak cardiac cues are under-represented. Everything below this note is the unedited output of the script.

Generated 2026-12-28 16:06 by scripts/check_mirror_eval.py; packages not modified. The check compares the column centroid of the unsided heart (and aortic-arch) mask with the thoracic midline (lung-union bbox centre) and the edge labelled L; |offset| < 2% of thoracic width is indeterminate, ≥ 5% is confident. It does not use the segmentation model's left/right class labels.

| condition | consistent | inconsistent | indeterminate |
|---|---|---|---|
| stored masks, image as shipped | 90 | 0 | 0 |
| masks mirrored (geometry only) | 0 | 90 | 0 |
| canonical render mirrored, re-segmented | 2 | 78 | 10 |

Heart centroid offset toward the L edge, as shipped: min +0.050, median +0.081, max +0.154 of thoracic width (positive = toward L).
After mirroring and re-segmenting: min -0.117, median -0.062, max +0.044.

Packages where the single-pass check points the wrong way: 2: 9dc791ac7b91, fa035c7decfb
Indeterminate as shipped: []

Reading: a correct check reads consistent on the shipped image and inconsistent on the mirrored copy. The single pass under-reads the flip because the segmentation model has a positional prior: on a mirrored image the heart mask is pulled back toward the conventional side.

## Two-pass, prior-free check (default of `oip check` 0.1.0)

s = (offset on the image − offset on its mirror) / 2 cancels the model's prior p = their mean. On the shipped images: s min +0.0164, median +0.0713, max +0.1288; p min -0.0054, median +0.0083, max +0.0728.

| verdict on the shipped image (mirrored input: the same counts with consistent and inconsistent swapped) | n |
|---|---|
| consistent (correct) | 88 |
| inconsistent (wrong) | 0 |
| indeterminate (|s| < 2%) | 2 |

Weakest five (smallest s): c5f612ff593f, 9dc791ac7b91, fa035c7decfb, 4b91d54f3170, b22bd21cfb32.
