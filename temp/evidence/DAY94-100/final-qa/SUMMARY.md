# Final quality pass, DAY94 to DAY100

The 12 near-duplicates found by the independent audit are replaced, every question of the seven tests was solved again, and the offline import test passes. All numbers are counted by `scripts/qa_report.py`.

**Still open: 182 other questions share a problem template with a live question** (144 of them are numeric variants of the same kind as the 12). They were outside this task, so they are listed in `remaining-candidates.csv` and not changed.

## The 12 replacements

| DAY | QID | Previous duplicate | Previous similarity | New skill | New difficulty | New answer | Closest new match | Final verdict |
|---|---|---|---|---|---|---|---|---|
| DAY95 | math-m1-02 | DAY31/math-m1-03 | 93.88% | Nonlinear equations in one variable and systems of equations in two variables | easy | D | DAY76/math-m1-06, 59.42% | key_correct, yellow |
| DAY95 | math-m1-07 | DAY6/math-m1-10 | 98.45% | Nonlinear functions | medium | A | DAY61/math-m1-17, 55.65% | key_correct, yellow |
| DAY96 | math-m1-13 | DAY80/math-m1-14 | 93.23% | Nonlinear functions | easy | C | DAY91/math-m1-09, 44.76% | key_correct, yellow |
| DAY96 | math-m2-04 | DAY6/math-m1-10 | 98.45% | Nonlinear functions | easy | A | DAY63/math-m1-03, 57.02% | key_correct, yellow |
| DAY97 | math-m2-20 | DAY1/math-m2-20 | 98.58% | Nonlinear functions | hard | D | DAY70/math-m2-21, 78.44% | key_correct, yellow |
| DAY98 | math-m1-15 | DAY50/math-m1-15 | 99.52% | Inference from sample statistics and margin of error | medium | A | DAY76/math-m1-13, 53.88% | key_correct, yellow |
| DAY98 | math-m2-21 | DAY92/math-m2-21 | 98.21% | Systems of two linear equations in two variables | hard | D | DAY64/math-m1-21, 67.07% | key_correct, yellow |
| DAY99 | math-m1-05 | DAY3/math-m2-03 | 99.45% | Linear functions | medium | A | DAY46/math-m1-04, 61.69% | key_correct, yellow |
| DAY100 | math-m1-19 | DAY52/math-m1-19 | 99.67% | Linear functions | medium | A | DAY59/math-m1-14, 57.74% | key_correct, yellow |
| DAY100 | math-m1-21 | DAY57/math-m1-21 | 96.55% | Nonlinear equations in one variable and systems of equations in two variables | medium | D | DAY63/math-m2-04, 71.72% | key_correct, yellow |
| DAY100 | math-m2-18 | DAY52/math-m2-17 | 97.90% | Nonlinear functions | hard | C | DAY70/math-m2-21, 60.78% | key_correct, yellow |
| DAY100 | math-m2-21 | DAY52/math-m2-21 | 96.43% | Systems of two linear equations in two variables | medium | D | DAY21/math-m1-22, 73.99% | key_correct, yellow |

The new scores are fuzzy similarity of question and choices from `duplicate-screen-after.csv`, which is not the same formula as the audit. On this scale the 12 old questions scored 96.6 to 99.8; the new ones score 44.8 to 78.4. One new question, DAY97/math-m2-20, passes the template threshold against DAY70/math-m2-21; the two were read and are different problems (exponential against quadratic).

## The seven tests

| DAY | Questions | AI replacements | Green | Yellow | Red | Schema | Deduplication | Importer | Bulk eligible |
|---|---|---|---|---|---|---|---|---|---|
| DAY94 | 98 | 17 | 75 | 23 | 0 | pass | the 12: clear; 27 other candidates listed | pass | 98 |
| DAY95 | 98 | 32 | 59 | 39 | 0 | pass | the 12: clear; 22 other candidates listed | pass | 98 |
| DAY96 | 98 | 36 | 43 | 55 | 0 | pass | the 12: clear; 27 other candidates listed | pass | 98 |
| DAY97 | 98 | 21 | 69 | 29 | 0 | pass | the 12: clear; 22 other candidates listed | pass | 98 |
| DAY98 | 98 | 47 | 28 | 70 | 0 | pass | the 12: clear; 24 other candidates listed | pass | 98 |
| DAY99 | 98 | 43 | 52 | 46 | 0 | pass | the 12: clear; 28 other candidates listed | pass | 98 |
| DAY100 | 98 | 49 | 44 | 54 | 0 | pass | the 12: clear; 32 other candidates listed | pass | 98 |
| Total | 686 | 245 | 370 | 316 | 0 | | 182 candidates | | 686 |

Live corpus: 9,800 questions. Replaced originals also compared: 1,456 (the 12 removed questions are among them). Figures: 57.

## Answers solved again

Two blind solvers saw only the text a student sees. Solver A matched the stored answer on 686 of 686 questions, solver B on 685, both on 685. Four replacements were rewritten after the re-solve of the whole test had begun; for those the solves of their own review round are counted.

- **DAY94/math-m1-16** (stored -563/6300): first pass -563/6300 (high) and -563/6300 (medium); second fresh pair -563/6300 and -563/6300; adjudicator: Key stands: 0.7w - 0.57 = 7w - 0.007 gives w = -0.563/6.3 = -563/6300 (about -0.08937), and the accepted list already holds the decimal forms that fit the grid.
- **DAY95/english-m2-15** (stored C): first pass C (high) and B (high); second fresh pair C and C; adjudicator: Key C stands: rare, varied and poorly tracked supplementation means the null result cannot show that supplements have no promise, while B is what the authors' caution supports and A and D do not depend on the supplement data.
- **DAY98/english-m2-09** (stored A): first pass A (medium) and A (high); second fresh pair A and A; adjudicator: Key A stands: Poe suffered "by his originality" though he was the "growth of his locality" ("pine from your own yard"); B wrongly credits readers with seeing him as quintessentially American, C has no support, and D is contradicted by "Gape at him they did".

DAY95/english-m2-15 is the item the task asked to reconfirm. The solvers were not told about it. C is confirmed, but one solver in this pass and one in the first review chose B, so real students may be tripped by "caution against concluding".

DAY94/math-m1-16 is correct as printed, but its exact answer is too long for the answer box; the accepted list holds the decimals that fit.

## Remaining duplicate candidates

| Pair | Count |
|---|---|
| other numbers and other answer | 167 |
| same answer, other numbers | 14 |
| same numbers in the question | 1 |

The thresholds are those of `scripts/screen_qa.py`: question and choices at least 88% alike, or at least 93% alike after numbers and names are masked. No Reading and Writing question is flagged.

## Rejected drafts

6 drafts were dropped during the review: DAY98/math-m1-15 (same reasoning as DAY70/math-m2-16: percentage and margin of error turned into a plausible total); DAY100/math-m1-19 (same reasoning as DAY95/math-m2-12: length left after n equal uses); DAY100/math-m2-18 (rated medium by the classifier, the slot is hard); DAY100/math-m2-21 (rated easy by the classifier, the slot is medium); DAY100/math-m1-19 (rated easy by the classifier, the slot is medium); DAY100/math-m2-21 (broken, found by the adjudicator: c = 6 makes both equations the same line, so the graphs do not meet at one point).

## Not done

- Nothing was pushed to main, merged, imported, uploaded to R2 or published.
- The remaining candidates need a decision by the owner of the bank.
