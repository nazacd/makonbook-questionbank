# DAY142 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- The questions were written and first reviewed in a parallel session (its saved state: `temp/evidence/DAY126-150/checkpoint/`); that session also ran the blind solves and explanations, which were taken over for unchanged items.
- A separate adversarial editor or critic pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 3. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 77 of 98 and rated 16 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-16 (similarity): La Rance is used in two older items; replaced with a new subject (wind catchers) and a different point, no punctuation between subject and verb.
- math-m1-05 (editor): 5 kilograms per meter is unrealistic for wire; the material is now heavy chain in the stem, figure and explanation.
- math-m1-21 (editor review): The plate size was missing, so the radius was not determined; the side length of 20 centimeters is now given.

## Known similarities, kept

17 items share a subject or a standard question format with another test (or got a neighboring skill tag from the classifier). They are correct and usable; see `temp/evidence/DAY126-150/finish/similar-items-kept.csv`.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 12 / hard 2; key letters A6 B7 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A7 B7 C7 D6; figures 2
- Math M1: Algebra 8, Advanced Math 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 4; easy 15 / medium 6 / hard 1; key letters A4 B4 C4 D5; grid-ins 5; figures 4
- Math M2: Algebra 9, Advanced Math 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 4

## Figures (11)

Editable SVG and data specs: `temp/evidence/DAY126-150/finish/DAY142/svg/`.

## Checks

```
$ python3 tools/review.py check DAY142
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY142/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY142/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY142 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.039s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 11, missing or mismatched assets [] -> ok
```
