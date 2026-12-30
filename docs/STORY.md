# The OIP story

A plain-language account of what we built, how it is layered, what an image goes through, and what went wrong on the way.
No code. Written for the owner to re-read before explaining the project to a clinician, a scientist or an engineer.
Every section ends with where to look for the detail. The last section is an append-only log that each working session
extends (see "How this file is kept" at the end).

Last full rewrite: 2026-11-12.

---

## 1. What OIP is, in one breath

A medical image on its own tells a vision-language model very little that is reliable: which side is the patient's left,
how many millimetres a pixel is, whether bright means dense or the opposite. The Open Image Protocol wraps the image in a
small folder, the *package*, that states those facts, says how each fact was obtained, and refuses to state what it does
not know. The model reads the package, not the bare image. OIP is about **understanding**, not diagnosis: it carries
observations and measurements, never interpretations (D-015, D-025).

- **For a clinician:** it is the technologist's note that travels with the image, written so that a machine cannot
  misread it: side, scale, polarity, what was measured by a tool, what was only guessed, what is unknown.
- **For a scientist:** it is a self-describing data format plus a benchmark that measures whether the description
  changes what models get right, and whether it makes them *check* the image or merely copy the text.
- **For an engineer:** a directory with a JSON manifest validated by a schema, a generated Markdown reference file,
  lossless pixels and canonical renders; a CLI and a stub MCP server expose the same verbs.

Detail: `docs/00-vision-and-scope.md`, `spec/oip-v0.1-draft.md` section 1.

---

## 2. The pipeline: from a medical image to an image with landmarks

Seven stages. Each is one module in `src/oip/`. The first six run inside `oip convert`; measurement and the pixel check
are separate verbs because they run a neural network and can be rerun later.

```mermaid
flowchart LR
    A[DICOM or PNG + metadata] --> B[1 De-identify]
    B --> C[2 Geometry: spacing + orientation]
    C --> D[3 Renders: canonical + annotated]
    D --> E[4 Manifest oip.json\nwith assertion levels]
    E --> F[5 Reference file context.md]
    F --> G[6 Validate against schema]
    G -.oip measure.-> H[7a Anatomy: regions + CTR]
    G -.oip check.-> I[7b Pixel check of orientation]
    H --> E
    I --> E
```

1. **De-identify** (`deid.py`). Names, IDs, birth dates and private tags are removed; UIDs are hashed; age becomes a
   five-year band. The package records how many tags were dropped.
2. **Geometry** (`geometry.py`). The two decisions everything else depends on. *Spacing:* which of several DICOM tags, if
   any, gives millimetres per pixel, in which plane (detector or patient), with what confidence. *Orientation:* which
   image edge is the patient's left, derived from the view and the header, and flagged as inferred when it is a guess.
   A plausibility rule compares the computed body width with the expected range and lowers confidence when they
   disagree.
3. **Renders** (`render.py`). The canonical render is an 8-bit image with one guarantee: dense tissue (or high counts)
   is bright, whatever the source stored. Nothing is rotated, flipped, cropped or resampled (D-005, D-006). The annotated
   render pastes the same pixels into a dark margin with edge labels (which side is L) and a scale bar, or the words
   "no calibrated scale". Nuclear-medicine packages also get the conventional inverted render.
4. **Manifest** (`convert.py`, `adapters.py`). Everything known is written to `oip.json`. Every fact that could be wrong
   carries an assertion level: `measured` (from the header), `computed` (by a deterministic tool), `inferred` (by a model
   or a rule), `external` (from a dataset file or report), or `unknown` (D-007). Quality flags name what is missing or
   suspicious. Non-DICOM inputs go through `convert_image.py`, where everything from a CSV is marked `external`.
5. **Reference file** (`context.py`). The manifest is turned into `context.md`, the text a model actually reads: what
   this is, how to read the renders, measured facts, computed measurements, inferred items, unknowns and cautions, and a
   self-check the model must pass before answering. External labels are *not* rendered by default (D-027). The template
   has a version; the paper runs used 0.2, current is 0.2.1.
6. **Validate** (`validate.py`). The manifest must pass the JSON Schema; the converter refuses to write a package that
   does not.
7. **Landmarks, two ways.**
   - **7a, anatomy** (`anatomy.py`, `measure.py`). A segmentation network (TorchXRayVision PSPNet) finds lungs, heart,
     aorta and other structures on frontal chest films. From the masks the tools compute the cardiothoracic ratio and, if
     spacing is calibrated, widths in millimetres. The model never computes a measurement; the tools never state a
     millimetre without a calibrated spacing (D-008, `CalibrationError`). Regions are `inferred`, measurements
     `computed`, and both stay `unvalidated` until a second source agrees (CheXmask cross-check since 2026-10-17).
     A second anatomy source, CXAS, runs in its own environment and gives rib-based thoracic widths.
   - **7b, pixel check** (`check.py`). `oip check` asks the pixels whether the stated orientation is plausible: on a
     frontal chest film the heart and aortic arch sit on the patient's left, so their centroid should fall on the side
     labelled L. It runs twice, once on the image and once mirrored, so the segmentation model's own left-right prior
     cancels out. The verdict is written into the manifest and into the reference file. This is the protocol's
     guarantee that the orientation was checked, because models mostly do not check (section 5).

After that, read-only verbs (`tools.py`) can re-window, crop or overlay regions; each produces a new render and a
transform record, and never touches the canonical pixels.

Detail: `spec/oip-v0.1-draft.md` sections 2, 5, 6, 7; any example in `spec/examples/` (read its `context.md` first).

---

## 3. The layers of the application

The word "layer" is used for two different things. Keep them apart when explaining.

### 3.1 Package layers (inside one `.oip` folder, spec section 3)

| Layer | What it holds | Who fills it |
|---|---|---|
| L0 | identity, provenance, de-identification, subject | converter |
| L1 | geometry, intensity semantics, acquisition, quality flags | converter |
| L2 | renders and lossless pixels | converter |
| L3 | semantic regions (masks, boxes, landmarks) | `oip measure` |
| L4 | measurements | `oip measure` |
| L5 | narrative reference file and external context | converter (`context.md`), dataset labels |

Profiles are named layer sets: `core` = L0–L2, `measured` = L0–L4, `full` = L0–L5. A package must not claim a layer it
did not fill. The benchmark's "layer ablation" means feeding a model a reference file cut at L2 versus the full one.

### 3.2 Application tiers (the repository)

| Tier | Where | Owns | Must never |
|---|---|---|---|
| Protocol | `spec/` (draft, JSON Schema, examples), `docs/01-reference-protocols/` (rules R1–R10), `docs/03-brainstorm/decisions-log.md` | what a package *is*; the change process (OEPs) | depend on one implementation |
| Reference implementation | `src/oip/` (converter, renders, context, anatomy, check, tools, CLI, MCP stub), `scripts/` (batch builders) | producing and reading packages | interpret an image; state mm without spacing |
| Evidence | `bench/` (task builder, runner, scorer, reports), `docs/reports/` | whether packages help models, and whether models check | let evaluation labels into a package (no-leakage rule) |
| Paper and governance | `docs/paper/`, `PLAN.md`, `CHANGELOG.md`, `CITATION.cff`, Zenodo and OSF records | the claims, the pre-registration, the releases | change code or packages under a running or pre-registered run |

The rules that hold the tiers together, in one line each: the model never computes (D-008); the tools never interpret
(D-025); no millimetre without a calibrated spacing; external text stays out of the reference file by default (D-027);
safety lives in the driver, not in the model (R4, `oip check`); the benchmark never sees labels (bench README); numbers in
the paper come only from the reference sheet.

Detail: `docs/README.md` (the documentation map), `docs/01-reference-protocols/comparison-and-lessons.md`.

---

## 4. How the benchmark works (because every colleague asks)

OIP-Bench shows the same image to a model under several conditions: the raw render alone, the render plus the reference
file, the annotated render plus the file, and variants with a wrong label injected either as a bare note or inside the
file. Tasks are of two kinds. *Understanding* tasks have truth in the manifest (which side is the left edge, is a scale
available, the cardiothoracic ratio, heart width) and gate releases. *Finding* tasks use dataset labels and are reported
only. Since round 3 the hard question is whether a model **compares the file with the pixels**: a four-cell design
crosses "file states the truth or a lie" with "image normal or mirrored", and only a model that looks passes all four.

Result in one sentence: every capable model answers the stated facts at 99–100 % with the full file (raw baselines
36–74 %), but only two of ten (Gemini, GPT) compare file and pixels; the rest follow one source. Hence `oip check`.

A confirmatory round was pre-registered on OSF on 2026-11-03 (osf.io/9rxbk) with code frozen at a tag; it started
2026-11-04.

Detail: `bench/README.md`, `docs/reports/round3a-2026-09-30.md`, `docs/paper/preregistration-draft-2026-11-02.md`.

---

## 5. Scars: what went wrong, by lesson

Ordered by what we learned, not by date. Each entry: what we saw, what it was, what we do now, where it is recorded.

### Lesson A: text inside an authoritative file is believed, so keep unverified text out of it

- **Wrong labels became more credible, not less.** A wrong finding placed in the file's External section, tagged
  "verify against the pixels", was adopted by gemma4 31B 100 % of the time versus 75 % as a bare note. A caution tag is
  not a safeguard. Now: external labels are not rendered by default; when requested they come after cautions with
  base-rate wording. OEP-001, D-027, 2026-09-08/09.
- **The benchmark leaked its own answers.** The first pilot packages carried radiologist boxes whose names contained the
  finding class ("Long axis of box F1 (Aortic enlargement)"); findings F1 jumped from 0.62 to 0.93. Now: benchmark
  packages are built with convert + measure only, and a keyword leak check runs after generation. Bench README,
  "No-leakage rule", 2026-09-08.
- **It leaked them a second time, in the pre-registered round.** The 80 confirmatory images were drawn from the
  conversion store, whose packages still carry those boxes, and the draw script had no leak check. For the 44 images
  with a finding the file named the true findings, so the models copied them and adopted the wrong label less often.
  The fall of adoption between the first run and the confirmatory round is this, not a property of new images. Found
  on 2026-12-28 while answering a referee, eight weeks after the run. Now: the flaw is disclosed next to the
  registered result; a leak check belongs in every script that stages a benchmark set, not only in the one that
  builds packages. `docs/paper/RA-review-answers-2026-12-28.md`, section 0.1.
- **The public record carried the reference answers.** A run directory holds the replies and, next to them, the task
  list, and the task list holds the reference answer of every task. For the finding tasks on VinDr-CXR that answer is
  the image's label set from the competition's training file, and section 7.B of the competition rules restricts
  passing competition data on.
  Every version of the data record since September held it: 119 images in v0.2.0 and v0.2.1, 199 in v0.3.0, which
  also held the box rows of the confirmatory packages. The repository said in one sentence that the labels were not
  in the bundle; no tool had ever looked. Found on 2026-12-29, when a second look at the record searched with the
  finding names of each image and not only for the box rows. Now: `scripts/check_record_competition_data.py` reads
  every file meant for the record, and a version states in its manifest and README what the tool found. The first
  author decided on 2026-12-30 to keep these files in the record (delta of that day); the first draft of v0.4.0,
  which left them out, was not published.
- **The check that reads every file did not read PDFs.** `scripts/check_record_competition_data.py` took a PDF for
  binary data and counted it as "not text". Two PDFs in published archives (the registered pre-registration and the
  reader information) had therefore never been read by it. Found on 2026-12-30, when the extended tables of the
  article were to enter the record as a PDF. Now: the script reads a PDF as its text and counts embedded images; the
  build stops on a PDF that embeds images or cannot be read, so that a person looks first. In the two older PDFs and
  in the extended tables it finds nothing.

### Lesson B: models do not look at the image unless something forces them, so the tool must look

- **Cues and instructions did not make models check.** A cue-bearing template ("the cardiac apex should point toward
  the edge labelled L") plus a verify sentence lifted two of ten models by 12–16 points on the mirrored-image check,
  short of the 20-point gate, and cost four weaker models up to 59 points on the plain left-edge question because the
  cue confused image edge with patient side. OEP-003/004, not adopted, 2026-09-26 to 10-02.
- **Bigger, clearer renders did not help either.** A 1536-px inspection sheet with large side badges changed nothing;
  the models that partly pass use anatomy and the burned-in source marker, not our annotations. OEP-005 / D-030,
  2026-09-28.
- Consequence: the guarantee is tool-side (`oip check`, D-029: 94/100 decided, 0 wrong), the flip check was
  replaced by the four-cell conflict design, and burned-in markers are masked in the benchmark renders (D-032).

### Lesson C: a measurement is only as good as its definition and its truth

- **"CTR biased high" was raised, withdrawn, raised again and closed.** The lung-mask union seemed to underestimate
  thoracic width (Phase 2). CXAS rib margins agreed within 1 % (2026-09-09), so the caveat was withdrawn. CheXmask
  cross-check then showed thorax agreement (CCC 0.99) but hearts 4–5 % narrower (2026-10-17). Final: rib inner margin is
  1.5–3.4 % narrower than lung union, package CTR separates the cardiomegaly label with AUC 0.95, the lung-union
  definition stands and the 22 % label prevalence explains the share above 0.5. D-034.
- **A truth derived from the file measures compliance, not accuracy.** NIH heart width in millimetres used the same
  nominal spacing the file states, so that endpoint only shows whether the model used the stated scale. Guards of that
  kind need calibrated or second-source truth. 2026-09-29.
- **Models computing from self-estimated pixel coordinates got worse with more information.** Two of eleven models
  dropped on quantitative questions when given geometry without computed measurements. Now: the file says "judge it
  from the picture as a ratio; do not compute from your own pixel estimates" (template 0.2.1, D-031), and `oip
  describe` warns when a `core` package is used for quantitative questions.
- **A rule that sets aside cut-off replies also sets aside answers.** One model writes its reasoning into the reply and
  often reaches the output cap. The rule "at the cap and reasoning not closed means no answer" was used to correct its
  adoption count. A human reading of the 23 replies the rule set aside found a commitment to an answer in 10 of them
  (7 adopt the wrong label, 3 reject it). Now: a mechanical rule on prose replies gives a bound, not the number; the
  replies it removes are read, and both values are reported. 2026-12-30.

### Lesson D: at scale, the harness fails in ways that look like model behaviour

- **Reasoning ate the answer.** glm-5.3-flash reasons inside the content field even with thinking off; an 800-token
  cap truncated up to 57 of 82 replies in a paper cell and they were scored as wrong. Now: `done_reason` is recorded per
  row, a cut-off reply counts as no answer, the cap is 8,000 for such models, and the limitation is in the paper
  (amendment 12). 2026-09-29, 10-05.
- **A retired model tag returned HTTP 410 on every call; rate limits returned 429 for hours.** Now: a model aborts after
  five identical errors, a 429 "usage limit" aborts at once, and transient cloud errors get 20 tries. 2026-09-08, 09-11,
  10-07.
- **Two cloud lanes starved each other.** Parallel Ollama cloud runs hit the daily allowance faster and aborted into
  each other's back-off, even across Claude sessions. Now: one cloud model at a time, enforced by a file lock. 2026-09-28.
- **The template changed under a running multi-day ablation.** The working clone moved to template 0.2.1 while the
  Claude arm of an ablation was paused; resuming from HEAD would have changed the prompts mid-experiment. Now: resume
  from the harness commit that produced the control arm, in a detached worktree; every row carries the harness commit,
  prompt hash and scorer version. 2026-10-02.
- **A "latest run wins" report rule overwrote a control arm.** Another session reused the control condition name on a
  smaller run. Now: ablation controls get their own condition names and the report selects four-arm runs explicitly.
  2026-09-28.
- **An Ollama update changed a default.** gemma4 e4b started thinking by default; the harness now sends thinking off
  explicitly and records the daemon version and environment in every run. 2026-10-07.
- **A waiting loop waited far longer than it said, and a tiny probe passed while the real run could not.** During the
  confirmatory round a subscription's weekly cap stopped one model for days; the one-hour wait between probes stretched
  to 31 hours because the computer slept, and three times a one-word probe got through although every real request
  was still refused. Now: keep the machine awake for unattended collection, judge a resume by the rows it adds and not
  by the probe, and plan a registered collection window with a subscription's weekly cap in mind. 2026-11-17.

### Lesson E: the machine lies quietly; record the environment and keep work off synced folders

- **A workaround that did nothing was carried for five weeks.** The Metal flag set on 2026-09-08 for garbled local
  output made no difference under a later Ollama; a controlled comparison dropped it. Now: never re-set it; every run
  records the daemon's environment. D-033, 2026-10-16.
- **iCloud evicted the repository.** With low disk, files under `~/Desktop/OIP` were evicted and reads blocked, even
  importing torch. Now: work only in `~/oip-work` with `~/oip-venv`; the Desktop clone is stale. 2026-09-08.
- **Small macOS traps:** `.pth` files in a venv got the hidden flag (editable install broken, 2026-09-06); launching
  Ollama with `open -a` from a shell hands it the shell's environment (launch from Spotlight); lane scripts kept in
  `/tmp` were lost in a reboot (keep set-aside run dirs under `bench/results/_aside/`, 2026-10-08).
- **The local models' weights were never written down.** The harness stores no digest for Ollama tags, so the only
  record of what the two local lanes ran is the files on the owner's Mac; a disk clean-up could have removed them.
  Now: the digests are in section 8.1 of the confirmatory run report and both models stay installed until
  publication; the harness still does not record them. 2026-11-22.

Detail: `docs/03-brainstorm/decisions-log.md` for every D and OEP; `bench/README.md` for the harness lessons;
`CHANGELOG.md` for what shipped.

---

## 6. Where the work stands (2026-12-20)

- Protocol 0.1 draft, implementation 0.2.1, released on GitHub and Zenodo (software DOI 10.5281/zenodo.23490342,
  concept DOI 10.5281/zenodo.23052074, data bundle DOI 10.5281/zenodo.23040047).
- Paper: revised manuscript produced in the separate Research Automation study; handover to the Lancet track on
  2026-11-02; co-author review actions from 2026-10-23 in `docs/paper/`.
- Confirmatory round pre-registered on OSF (osf.io/9rxbk, 2026-11-03), code frozen at tag `prereg-confirm-2026-11`,
  run 2026-11-04 to 11-16: ten models, 80 fresh images, three replies each. Three of six statements confirmed (two
  models check the file against the image; the OIP file is believed less often than a plain note; scale cannot be
  read from the image alone), three not confirmed, each short by one or two models. Final report and addendum for the
  paper written 2026-11-17.
- Reader study: protocol 1.0 frozen on 2026-12-20 at tag `reader-protocol-1.0` (`bench/reader/PROTOCOL.md`), after
  the ethics committee's positive assessment (251/26, 2026-12-18). Two radiologists and one nuclear medicine
  physician from other institutions read; the OSF registration comes before the first reading.
- Open on the owner: the OSF registration of the reader protocol, the readings, a third radiologist for disputed
  images, the provider invoices for the real spend, the Zenodo data-bundle version with the ten run directories,
  the registration DOI.

Detail: `PLAN.md` section 0 and the run log; the project memory in the Claude session.

---

## 7. Story deltas (append-only)

One entry per working session that changed behaviour, moved a responsibility between tiers, or added a scar.
Three sentences: what changed, why, which section above it touches. Newest at the bottom.

- 2026-11-12 — File created from the repository, the decisions log, the bench README and the session memory.
  Sections 2 and 3 describe the code as of commit 2fc68bf. No behaviour changed.
- 2026-11-17 — The confirmatory round closed with three replies for all ten models and the final analysis was
  written; the verdicts did not move against the interim run. One new scar under Lesson D (a waiting loop stretched by
  computer sleep, a probe that passed while real requests were refused). Section 6 brought up to date.
- 2026-11-22 — The weights digests of the two local models (MedGemma, Gemma 4 e4b) were read from the Ollama store,
  re-hashed and written into section 8.1 of the confirmatory run report. A disk clean-up showed that no run records
  them and that the files on the Mac were the only pin. One new scar under Lesson E; no behaviour changed.
- 2026-12-20 — The reader protocol 1.0 was frozen at tag `reader-protocol-1.0` after the ethics committee's positive
  assessment (251/26). Drafts had said, from oral information, that no vote was needed; the committee instead
  assessed the study on a formal application, so that sentence was withdrawn in the protocol. Section 6 brought up
  to date; no pipeline behaviour changed.
- 2026-12-23 — The readings began (R1 complete, R2 through blocks A to C). New pitfall: the reading sheet's server
  ended together with the terminal it ran in, in the middle of R2's block B. The sheet showed "save failed", and after
  the restart the image stayed black until the page was reloaded, because the browser does not retry a failed image by
  itself. One measurement made during the outage reached only the browser and the reader's CSV export, not the server
  file. The export in turn labels every row with the block selected at export time, so exports are backups and must
  not sit next to the server files. Two gaps in the adjudication rule were closed in the freeze note before the two
  radiologists were compared (not assessable against a measurement in block B is disputed; block D is not
  adjudicated). No pipeline behaviour changed.
- 2026-12-25 — Both radiologists are complete. The measurement lost in the outage was sent again by the reader from
  the same browser and matches his export. Two deviations from the reader protocol are on record in the freeze note.
  First, on 2026-12-22 one reader added a comment to an image shortly after the other had commented on it, with both
  briefly present; no answer changed. Second, four of the hundred heart images are disputed between the two
  radiologists, and no third reader reads them: none was available, and four images do not carry an authorship. The
  reference for these four stays the mean of the two, and the analysis reports a lower and an upper bound that
  enclose whatever a third reading could have produced. This changes what the later analysis script must do; it was
  fixed before any reading was compared with the package values or the model replies.
- 2026-12-27 — All three readers are done. A new last stage exists: the reader analysis (`bench/reader_analysis.py`
  with `bench/reader_stats.py`). It lives outside the frozen reader folder and was written, tested on invented files
  only and committed before it ever read the key. It was checked against the past instead: scoring the stored model
  replies against the package truth reproduces all 264 cells of the paper's per-task table exactly. Pitfall found on
  the way: "the latest run per model and condition" no longer means the paper runs, because later repeat runs reused
  the paper packages and the same condition names; anything that re-reads the paper results must stop at run
  directories dated 2026-09-22.
- 2026-12-27 — The reader analysis ran once on the study readings; the key is open. The two radiologists agree
  closely with each other, and the file's benefit holds for every model. One sentence of the story changes: "with
  the full file the models are right about the measurements" was true against the package's own values only. With
  the file a model repeats the package value, so against the radiologists it is exactly as good as the segmentation
  behind that value: about 95 in 100 on the VinDr images, about 77 in 100 on the NIH images, and weakest on the NIH
  images taken a.p. This belongs under lesson C: a measurement is only as good as its truth. The report is
  `docs/reports/reader-study-2026-12-27.md`; the freeze note, section 12, records the run.
- 2026-12-28 — An independent referee read the Lancet draft, and answering the points only this side can settle
  turned up three things. First, the confirmatory packages named the true findings in the file for 44 of 80 images
  (lesson A, new scar); the registered wrong-label results stand as registered but cannot be read as a clean test on
  new images. Second, the one cell the registration uses for "does the model check the file against the image" is
  also passed by a model that only compares the file with the display convention; the four-cell table shows that
  only two models compare, and that the four "in between" do not. Third, one model writes its thinking into the
  reply, and the scorer counted labels it discussed and rejected as adopted; its replies were read and its numbers
  roughly halve. Nothing in the frozen code changed and no model was called. The answers are in
  `docs/paper/RA-review-answers-2026-12-28.md`, the tables in `docs/reports/review-sensitivity-2026-12-28.md`.
- 2026-12-29 — The public data record was checked for VinDr-CXR competition data before a new version is built.
  The box rows of the confirmatory round were where they had been reported, but the larger find was older: the task
  lists of every VinDr run carry each image's label set as the reference answer, so all three published versions
  held labels of single images (lesson A, new scar). A tool now reads every file meant for the record, and a version
  is assembled by one script that leaves out whatever does not pass; applied without editing any file, that takes
  every run on VinDr images with a finding task out of the open record. What the open record finally holds, and
  whether a form of those runs without the reference answers is published, is the authors' decision and is not
  settled here. The reading files of the reader study gained a data dictionary.
- 2026-12-30 — The first author read the 70 wrong-label replies behind the correction of 2026-12-28: the 47 that had
  been re-classified by a language model, and the 23 of the paper run that a rule had set aside as cut off. All 47
  readings were confirmed. Of the 23, ten contain an answer after all, so the corrected paper-run count of that model
  is 43 to 47 of 100 and not 36 (lesson C, new scar). The confirmatory counts and "six of eleven models" stand. The
  judgments are in `docs/reports/review-2026-12-30-wrong-label-human-check.json`, the note for the manuscript side in
  `docs/paper/RA-review-answers-addendum-2026-12-30.md`. The blinded check across all models that the referee asks
  for is not done and comes after the submission.
- 2026-12-30 — The question left open on 2026-12-29 is decided. The first author keeps the published versions of
  the data record as they are and sends no request to restrict them: he reads the competition rules as covering this
  use in academic research. v0.4.0 therefore adds files and removes none: the analysis package of the article, the
  five repeat run directories and the data dictionary of the reading files, next to every file of v0.3.0 byte for
  byte. `scripts/export_record_version.py --additive` builds it; the check tool no longer decides what enters but
  writes what it finds into the manifest and the README (findings of 199 images, no pixel data). The README says
  that these statements are outside the CC-BY licence. Built as a draft, not uploaded. Note for the manuscript side:
  `docs/paper/RA-data-record-v0.4.0-additive-2026-12-30.md`.
- 2026-12-30, later — Data record v0.4.0 is published: https://doi.org/10.5281/zenodo.25787416, sixteen files, the public record
  compared with the local files. The DOI is in the README, the citation file and the note for the manuscript side.
- 2026-12-30, v0.4.1 — The article's extended tables (one PDF, built on the manuscript side) are to enter the record:
  v0.4.1 is v0.4.0 byte for byte plus that PDF, a manifest and a README; the analysis package stays the one of v0.4.0.
  `scripts/export_record_version.py --extended-tables` builds it, and the check now reads PDFs (new scar under
  lesson A). The counts about VinDr-CXR images are those of v0.4.0. Built as a draft, not uploaded.
- 2026-12-30, v0.4.1 published — https://doi.org/10.5281/zenodo.25790666, nineteen files, the public record compared
  with the local files. The PDF changed twice on the manuscript side before the upload; each time the build was
  redone against the stated checksum and the commit the file belongs to. The DOI is in the README, the citation file
  and the note for the manuscript side.

---

## How this file is kept

- **Audience and altitude.** This file is read by a person, aloud, to colleagues. Plain words, no code, no tables of
  numbers beyond what a sentence needs. Detail lives in the files each section points to.
- **Session rule** (in the project `CLAUDE.md`): a session that changes what the pipeline does, moves a responsibility
  between tiers, or hits a new pitfall appends a story delta to section 7 before it ends. When a delta makes a section
  above wrong, that section is corrected in the same session; a scar gets its own bullet under the lesson it belongs
  to, or a new lesson if none fits.
- **Story map.** `python scripts/story_map.py` (optionally `--days 30 --open`) writes `docs/story-map.html`: the
  pipeline stages and tiers above, each shaded by how many commits touched its files in the window, the latest commit
  under each, uncommitted files flagged, the delta timeline, scars per lesson, and a warning when pipeline or protocol
  commits are newer than the last delta. Open it before explaining the project to see which part of the story moved.
  The page is generated and not committed.
- **Teach-back.** A few times a week the owner explains one section to Claude in their own words without reading it;
  Claude compares the explanation with the code and the file and names what drifted. Misses are fixed in the file, not
  only in the owner's head.
