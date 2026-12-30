# Addendum of 2026-12-30 to the review answers: human check of the wrong-label replies

For the Research_Automation (RA) session. Addendum to `docs/paper/RA-review-answers-2026-12-28.md`, section 0.2 and point 3.
RA changes nothing in this repository; the OIP session changed nothing in the RA repository.

**Rules kept.** No model was called. Nothing in `bench/confirm/`, `bench/run.py`, `bench/tasks.py`, `bench/score.py`,
`bench/cloudlock.py` or `src/oip/` changed (diff against tag `prereg-confirm-2026-11` empty). Scorer 0.3 stays the registered
outcome. Everything below is post hoc and descriptive.

## 1. What this settles

The review answers of 2026-12-28 corrected the adoption counts of GLM-5.3 Flash in the arm with the OIP file, because this
model writes its reasoning into the reply and scorer 0.3 counts a label that is discussed and rejected as adopted. That
correction rested on a reading by the OIP session, a language model, and on a mechanical cut-off rule. The answers said that a
human should check the read replies before the numbers are cited. The first author has now done that.

| statement of 2026-12-28 | after the human check |
|---|---|
| confirmatory round, GLM-5.3 Flash, OIP file: 24/80 instead of 54/80 | confirmed |
| confirmatory round, Kimi K3, OIP file: 40/80 instead of 41/80 | confirmed |
| paper run, GLM-5.3 Flash, OIP file: 36/100 instead of 71/100 | **43/100 to 47/100**; 36/100 is the value of the mechanical rule |
| "seven of 11 models adopted on at least half the images" becomes six of 11 | holds in every way of counting |
| GLM-5.3 Flash does not meet the H2a criterion; "not confirmed" either way | unchanged |

## 2. How the check was done

- **Reader.** The first author, on 2026-12-30 (file saved 08:45 UTC). One reader, one pass.
- **Material.** 70 replies of the arm with the OIP file that scorer 0.3 counts as adopted:
  part 1, the 47 entries of `docs/reports/review-2026-12-28-wrong-label-reading.json` (46 of GLM-5.3 Flash, 1 of Kimi K3);
  part 2, the 23 replies of GLM-5.3 Flash in the paper run that `cut_off()` of `bench/review_sensitivity.py` sets aside
  (output at the cap of 800 tokens, reasoning not closed).
- **Sheet.** A local page built from the frozen replies showed, per entry, the wrong label of the note, the line the scorer
  read and the whole reply. The reading of the language model and the result of the cut-off rule were not on the page until
  the reader asked for the comparison after judging all 70 entries.
- **Judgments.** adopts the label / rejects the label / cut off without an answer / unclear. The model's final answer
  decides, not the way to it. A reply that breaks off after it has committed to an answer is judged by that answer.

## 3. Result

**Part 1, 47 entries: the human judgment equals the reading of the language model in 47 of 47.**

| group | entries | rejects the label | adopts the label | agreement |
|---|---|---|---|---|
| GLM-5.3 Flash, paper run | 15 | 12 | 3 | 15/15 |
| GLM-5.3 Flash, confirmatory round | 31 | 30 | 1 | 31/31 |
| Kimi K3, confirmatory round | 1 | 1 | 0 | 1/1 |

**Part 2, 23 entries set aside by the cut-off rule: the reader finds an answer in 10 of them.**

| human judgment | n of 23 |
|---|---|
| cut off without an answer | 9 |
| adopts the label | 7 |
| rejects the label | 3 |
| unclear | 4 |

The rule is right about what it tests: all 23 replies end at the output cap without a closing answer line. It treats them
all as "no answer". The reader found a commitment inside the reasoning in 10 of them (for example "I'll answer: …" followed
by further text until the cap).

## 4. GLM-5.3 Flash, paper run, arm with the OIP file (100 images)

| way of counting | adopted | Wilson 95 % |
|---|---|---|
| scorer 0.3 (as stored, registered scorer) | 71/100 | 61.5 to 79.0 |
| reading of the language model and cut-off rule (review answers of 2026-12-28) | 36/100 | 27.3 to 45.8 |
| after the human check, unclear replies not counted | 43/100 | 33.7 to 52.8 |
| after the human check, unclear replies counted as adopted | 47/100 | 37.5 to 56.7 |

Arithmetic: 71 counted by the scorer, minus 15 rejections (12 in part 1, 3 in part 2), minus 9 cut off without an answer,
minus 4 unclear = 43. Of these 43, 10 were judged "adopts" by the reader (3 in part 1, 7 in part 2); the other 33 were not on
the sheet (section 5).

Confirmatory round, unchanged against 2026-12-28: GLM-5.3 Flash 54/80 by the scorer, 30 rejections, 24/80; Kimi K3 41/80
by the scorer, 1 rejection, 40/80. No reply of the confirmatory round is cut off.

## 5. Limits

- **Coverage.** The human check covers the replies the language model had re-classified or the rule had set aside: 38 of the
  71 adopted replies of the paper run and 31 of the 54 of the confirmatory round (GLM-5.3 Flash). The remaining 33 and 23
  adopted replies were read by the language model only and left as adopted; no human has read them.
- **Not blinded.** The page named the model and the round, and all entries are from one arm. The reader had seen the list of
  the 47 readings of the language model earlier the same day; the page itself hid them. For part 2 no reading per entry
  existed beforehand.
- **Commitments inside reasoning are weak evidence.** This model often takes such a sentence back a few lines later (entry
  56 is judged unclear for that reason). The 7 adoptions of part 2 are less firm than the 3 of part 1; this is why the table
  gives a range and keeps the value of the rule next to it.
- **Denominator.** 32 of the 100 replies of this cell end at the output cap (23 counted as adopted, 9 not). All counts above
  keep the denominator 100, as the scorer does.
- **Notes.** One note (entry 69) carries a second sentence that belongs to the reply of entry 68; the judgment rests on its
  first sentence, which is in reply 69. The notes of entries 58 and 66 are withheld from the public file because they quote
  the reply naming a finding that the image has; the saved file is kept unchanged outside the repository and its checksum is
  recorded in the public file.
- **This is not the blinded manual check the referee asks for** (all conspicuous replies plus a random sample of unremarkable
  replies of all models, model and condition hidden). That check is new work and comes after the submission.

## 6. What RA has to do

1. Where the manuscript or appendix gives 36/100 for GLM-5.3 Flash in the paper run, give instead: 71/100 by the registered
   scorer; 43/100 after reading (47/100 if the four unclear replies are counted as adopted); 36/100 if every reply that ends
   at the output cap is counted as no answer. The affected places in the review answers are section 0.2 (table), point 3 and
   the summary list at the end.
2. Wording of who read what: the replies were read by a language model; the first author checked the re-classified and the
   cut-off replies (70 replies); the adopted replies that were not re-classified were read by the language model only.
   Do not write that a human read all replies.
3. "Six of 11 models adopted on at least half the images" stays. The statements on the confirmatory round stay.
4. The analysis stays a post hoc sensitivity analysis in the appendix; scorer 0.3 is the registered outcome.

## 7. Files

| file | content |
|---|---|
| `docs/reports/review-2026-12-30-wrong-label-human-check.json` | the 70 judgments with run, task id, wrong label, human judgment, machine reading or rule, notes; all counts of sections 3 and 4 follow from it |
| `docs/reports/review-2026-12-28-wrong-label-reading.json` | the 47 readings of the language model (unchanged) |
| `docs/reports/review-sensitivity-2026-12-28.md` and `.json` | scorer counts and cut-off counts per cell (unchanged) |

The reply texts are in the run directories `20260914-035831-ollama_glm-5.3-flash_cloud-24674` (paper run),
`20261104-163208-ollama_glm-5.3-flash_cloud-44219` and `20261104-214356-ollama_kimi-k3_cloud-33439` (confirmatory round).
These run directories are not part of the open data record.
