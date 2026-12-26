# DAY355 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 4. Adjudicated in their final version: 0.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m1-01 (editor): Replaced “borrowed,” which fit the line about owing, with “forgotten,” and “shared,” open to a similar argument, with “hidden.”
- english-m1-04 (editor): Replaced “estimate by eye,” which did not fit the blank grammatically, with “exclude.”
- english-m2-11 (editor): Reworded the opening so that it no longer promises poem lines that are not shown.
- english-m2-24 (editor): Changed choice B so that it no longer says the solar wind reaches beyond Neptune, which also met the goal.

## Blueprint

- Reading and Writing M1: Craft and Structure 7, Information and Ideas 7, Expression of Ideas 7, Standard English Conventions 6; easy 13 / medium 12 / hard 2; key letters A7 B7 C7 D6; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Expression of Ideas 7, Standard English Conventions 5; easy 9 / medium 15 / hard 3; key letters A7 B6 C7 D7; figures 0
- Math M1: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 9, Algebra 7, Geometry and Trigonometry 3, Problem-Solving and Data Analysis 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (5)

Editable SVG and data specs: `temp/evidence/DAY351-375/DAY355/svg/`.

## Checks

```
$ python3 tools/review.py check DAY355
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY355/questions.jsonl)
exit 0

makonbook-api 6f61eaef97601fde67c5dd02b4e2829c92af0fb5, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY355/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY355 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.037s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 5, missing or mismatched assets [] -> ok
```
