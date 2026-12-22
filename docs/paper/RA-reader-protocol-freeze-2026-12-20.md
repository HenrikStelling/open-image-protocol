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
