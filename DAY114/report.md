# DAY114 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- Revised after review or similarity inspection: 13. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 86 of 98 and rated 11 items easier and 1 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-04 (similarity): The slow-growing stalactite duplicated another item; replaced it with a passage about the stable temperature inside caves.
- english-m1-05 (similarity): The Kuleshov face example duplicated another item; replaced it with a passage about dyed scenes in silent films.
- english-m1-15 (similarity): The ha-ha duplicated two other items; replaced it with an inference about where to place a patterned hedge garden.
- english-m1-21 (similarity): The casts of distant and weathered statues duplicated two other items; replaced it with a contrast between fossil and cast skeletons.
- english-m1-22 (similarity): The visitors switching off phones duplicated another item; replaced it with an example transition about wire-mesh dishes.
- english-m1-23 (similarity): The exchange of phosphorus and sugar duplicated another item; replaced it with a passage about how puffballs release spores.
- english-m1-24 (similarity): The item repeated another item’s point about warm Fair Isle fabric; replaced it with a new item contrasting cut nalbound and knitted fabric.
- english-m2-08 (similarity): The item repeated the alum-versus-iron comparison used in two other items; replaced it with a new passage on why a material’s looks do not predict its value as a dye.
- english-m2-15 (similarity): The poem shared its inherited hand plane with another item; replaced it with a new poem about a printer’s reusable letters and a new inference.
- english-m2-20 (similarity): The item shared its ridged-coin and clipping content with another item; replaced it with a new item on tally sticks that tests paired dashes and a dependent clause.
- english-m2-24 (similarity): The item repeated another item’s idea of one name spelled three ways; replaced it with a new item on what a one-night census can and cannot show.
- math-m1-12 (classification): The original asked only for a rate of change, which reads as a linear functions question; it now gives a linear equation in two variables and asks for one variable when the other is known.
- math-m2-17 (classification): The shadow problem could be solved with similar triangles alone; replaced it with a problem that requires finding the sine from a cosine and applying it to a right triangle.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Expression of Ideas 7, Standard English Conventions 5; easy 14 / medium 12 / hard 1; key letters A7 B6 C7 D7; figures 2
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A6 B7 C7 D7; figures 1
- Math M1: Algebra 8, Advanced Math 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 4; easy 14 / medium 7 / hard 1; key letters A4 B5 C4 D4; grid-ins 5; figures 3
- Math M2: Algebra 7, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 4; easy 10 / medium 9 / hard 3; key letters A4 B5 C4 D4; grid-ins 5; figures 2

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY114/svg/`.

## Checks

```
$ python3 tools/review.py check DAY114
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY114/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY114/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY114 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.03s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.070s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
