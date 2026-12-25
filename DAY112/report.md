# DAY112 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 12. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 79 of 98 and rated 14 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-03 (similarity): The pre-ticked form scenario matched another item, so it was replaced with a new text about what a coin toss can reveal.
- english-m1-09 (similarity): The account of railways spreading standard time matched another item, so it was replaced with a new text on spare minutes in timetables.
- english-m1-16 (similarity): The squash bee passage matched another item, so it was replaced with a new one on beetles and magnolias testing a semicolon after “however.”
- english-m1-17 (similarity): The oyster-reef passage repeated another day's content, so a new modifier-placement question about pipefish in eelgrass replaces it.
- english-m1-21 (similarity): The Rance tidal station repeated another day's subject, so a new question on joining clauses, about a windmill's fantail, replaces it.
- english-m1-25 (similarity): Call and response repeated another day's content, so a new set of notes on shape-note singing with a different goal replaces it.
- english-m1-26 (editor): The period stood outside the closing quotation mark in the stem; moved it inside.
- english-m2-05 (similarity): The fiddler crab subject repeated DAY107/english-m2-16; replaced with a new item on saltmarsh sparrow nesting that asks for the function of an underlined sentence.
- english-m2-17 (similarity): The khipu passage repeated two other questions, so a new subject-verb punctuation question about Guna molas replaces it.
- math-m1-08 (similarity): The average-cost-per-booklet model repeated another question, so a new quadratic function for the material cost of a square sign replaces it.
- math-m2-03 (classification similarity): The old question mainly tested the Pythagorean theorem, so a new question that requires solving a quadratic equation about a drone formation replaces it. / Too similar to an item on another day; replaced with a completely new question that solves an absolute value equation about a hovering drone.
- math-m2-05 (similarity): Too similar to an item on another day; replaced with a completely new question about volunteer shifts, where adding the equations gives the requested total.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 15 / medium 11 / hard 1; key letters A6 B7 C7 D7; figures 2
- Reading and Writing M2: Craft and Structure 8, Information and Ideas 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A7 B7 C7 D6; figures 1
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 15 / medium 6 / hard 1; key letters A4 B3 C4 D4; grid-ins 7; figures 3
- Math M2: Advanced Math 8, Algebra 6, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A4 B4 C4 D3; grid-ins 7; figures 3

## Figures (9)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY112/svg/`.

## Checks

```
$ python3 tools/review.py check DAY112
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY112/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY112/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY112 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.032s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 9, missing or mismatched assets [] -> ok
```
