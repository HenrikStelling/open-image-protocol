# OIP image reference — Radiograph, chest, PA (from PNG)
OIP 0.1.0 · profile `measured` · layers L0, L1, L2, L3, L4, L5 · de-identification: deidentified

## What this is
This package describes a projection radiograph (X-ray): pixel brightness relates to X-ray attenuation along the beam; the image is a 2D shadow, not a slice.
- Modality: [external] DX · body part: [external] CHEST · view: [external] frontal, posteroanterior (PA) · laterality: [unknown] unknown
- Subject (de-identified): age band 55-59, sex F

## How to read the renders
- `renders/canonical.png` (canonical): source is already 8-bit; no window applied; assumed display polarity (bone bright) from the dataset. No rotation/flip/crop/resample.
- `renders/annotated.png` (annotated): canonical render pasted into a dark margin; image content unchanged and pixel-aligned at the stated offset. Annotations: margin_offset_px: 61 (subtract from annotated coords to get frame coords); edge labels: left=R, right=L, top=H, bottom=F; scale bar: 50 mm = 146 px, bottom-left; mark 1 = clavicle; mark 2 = clavicle; mark 3 = left lung; mark 4 = right lung; mark 5 = heart; mark 6 = aorta; mark 7 = diaphragm; mark 8 = mediastinum; mark 9 = vertebral column.
- `renders/thumbnail.png` (thumbnail): canonical render downsampled to fit 256 px; preview only.
- Polarity guarantee: in the canonical render, higher attenuation is BRIGHTER.
- Orientation [inferred]: image LEFT edge = R, RIGHT edge = L, TOP = H, BOTTOM = F. No orientation metadata; assumed conventional display for view PA (patient's right on image left).
- Scale [external]: 0.4175 × 0.342 mm per pixel (row × column), source `dataset_metadata`, valid in the detector plane, confidence low. Image extent ≈ 428 × 350 mm (height × width). Anatomy is magnified relative to the detector; absolute sizes may be over-estimated by roughly 5–10 % unless corrected.
- Pixel values: 8-bit stored, units `relative`; window for the canonical render: full_range (range 0–255).

## Measured facts
Facts read directly from the source metadata (assertion: measured).
- Image size: 1024 rows × 1024 columns.
- DICOM ImageType: DERIVED / SECONDARY.

## Computed measurements
| id | name | value | unit | method | confidence | validation |
|---|---|---|---|---|---|---|
| ctr | Cardiothoracic ratio | 0.4795 | 1 | max horizontal heart-mask width / max horizontal width of the union of both lung masks (PSPNet, inferred masks); spacing independent | 0.6 | cross-checked against CheXmask 1.0.0 (n = 50, CCC 0.8, bias -0.021); not a reference measurement |
| heart_width | Transverse cardiac diameter | 119.7 | mm | max horizontal width of inferred heart mask × column spacing (dataset_metadata, detector plane) | 0.5 | cross-checked against CheXmask 1.0.0 (n = 50, CCC 0.789, bias -21 px (-5.5 %)); not a reference measurement |
| thorax_width | Internal thoracic width (lung-mask extent) | 249.7 | mm | max horizontal width of inferred lungs mask × column spacing (dataset_metadata, detector plane) | 0.5 | cross-checked against CheXmask 1.0.0 (n = 50, CCC 0.967, bias -10.9 px (-1.5 %)); not a reference measurement |

## Inferred
- Orientation was inferred: No orientation metadata; assumed conventional display for view PA (patient's right on image left).
- Region `clavicle_left` = clavicle (mark 1, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)
- Region `clavicle_right` = clavicle (mark 2, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)
- Region `lung_left` = left lung (mark 3, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)
- Region `lung_right` = right lung (mark 4, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)
- Region `heart` = heart (mark 5, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)
- Region `aorta` = aorta (mark 6, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)
- Region `diaphragm` = diaphragm (mark 7, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)
- Region `mediastinum` = mediastinum (mark 8, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)
- Region `spine` = vertebral column (mark 9, tool torchxrayvision-pspnet-chestx-det, confidence 0.7)

## Unknowns and cautions
- no display window in the source; the render window is automatic
- source was not DICOM; metadata is from dataset documentation
- left/right labels are inferred from the view, not read from the header
- spacing is at the detector plane; anatomy magnified ~5–10 %
- Image was resized anisotropically from 2048x2500 to 1024x1024: horizontal and vertical scales differ (0.342 vs 0.4175 mm/px). Shapes are distorted; use per-axis spacing.
- A radiograph is a projection: overlapping structures superimpose; depth cannot be measured.

## External context
UNVERIFIED information from outside the image (dataset files, prior reports). Such labels are wrong in a substantial fraction of cases. Do not repeat any of it unless the pixels clearly show it; if the image does not support a statement below, say so explicitly.
- Dataset: prior report note
- Report text [external, UNVERIFIED]: Cardiomegaly

## Self-check
Before answering questions about this image, confirm you can answer these from the package:
1. Which anatomical side is on the image's left edge? → R
2. What is the modality? → DX
3. Can sizes be given in mm? → yes, 0.342 mm/px (column)
4. Is bright = high attenuation in the canonical render? → yes

## Machine-readable
- Manifest: `oip.json` (schema https://open-image-protocol.org/schemas/0.1/oip-manifest.schema.json). Lossless pixels: `pixels/frame-0000.png`.
