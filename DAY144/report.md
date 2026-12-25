# DAY144 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- The questions were written and first reviewed in a parallel session (its saved state: `temp/evidence/DAY126-150/checkpoint/`); that session also ran the blind solves and explanations, which were taken over for unchanged items.
- A separate adversarial editor or critic pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 2. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 82 of 98 and rated 12 items easier and 4 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-23 (similarity): Salted cabbage fermentation matched an older item; replaced it with poi and a consequence relationship.
- english-m2-02 (editor): The claim about geometric solids was too broad for the whole set; added "largely" and matched the rationale.

## Known similarities, kept

14 items share a subject or a standard question format with another test (or got a neighboring skill tag from the classifier). They are correct and usable; see `temp/evidence/DAY126-150/finish/similar-items-kept.csv`.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 14 / medium 11 / hard 2; key letters A6 B7 C7 D7; figures 0
- Reading and Writing M2: Craft and Structure 8, Information and Ideas 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 13 / hard 5; key letters A6 B7 C7 D7; figures 1
- Math M1: Algebra 9, Advanced Math 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 15 / medium 5 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 2
- Math M2: Advanced Math 8, Algebra 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 4; easy 11 / medium 7 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 7

## Figures (10)

Editable SVG and data specs: `temp/evidence/DAY126-150/finish/DAY144/svg/`.

## Checks

```
$ python3 tools/review.py check DAY144
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY144/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY144/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY144 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.041s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 10, missing or mismatched assets [] -> ok
```
