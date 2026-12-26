# DAY338 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 2. Adjudicated in their final version: 0.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m1-07 (editor): The roof is now named in the first sentence. / Changed "can" to "may" so "trash can" is not read as one noun.
- english-m2-17 (review): Moved "his" into the choices so the keyed sentence is capitalized.

## Blueprint

- Reading and Writing M1: Information and Ideas 9, Craft and Structure 7, Expression of Ideas 6, Standard English Conventions 5; easy 13 / medium 13 / hard 1; key letters A7 B6 C7 D7; figures 2
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Expression of Ideas 7, Standard English Conventions 5; easy 8 / medium 15 / hard 4; key letters A7 B7 C6 D7; figures 0
- Math M1: Algebra 7, Advanced Math 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 4
- Math M2: Advanced Math 9, Algebra 7, Problem-Solving and Data Analysis 3, Geometry and Trigonometry 3; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY326-350/DAY338/svg/`.

## Checks

```
$ python3 tools/review.py check DAY338
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY338/questions.jsonl)
exit 0

makonbook-api 6f61eaef97601fde67c5dd02b4e2829c92af0fb5, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY338/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY338 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.037s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
