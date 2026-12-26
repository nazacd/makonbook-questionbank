# DAY360 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 97 | 1 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 4. Adjudicated in their final version: 1.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m2-08 (editor): The reservoir is no longer called new, so it can explain a long-standing delay.
- english-m2-13 (editor): The ice is now frozen to the walls below the surface, so it really raises the water level.
- english-m2-24 (editor): Choices A and C are now standard transitions, and the key no longer repeats the hot-weather condition.
- english-m2-25 (editor): Reworded the key so that the air, not the fabric, is heated.

## Yellow items

- english-m1-21: sonnet medium. The opening modifier must describe "the old woman," and only "Reading it," does; the other three describe the letter and dangle, so B stands.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 12 / hard 2; key letters A7 B6 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 15 / hard 3; key letters A6 B7 C7 D7; figures 1
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 4
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY351-375/DAY360/svg/`.

## Checks

```
$ python3 tools/review.py check DAY360
98 questions: green 97, yellow 1, red 0 | key_correct 98
check: ok (DAY360/questions.jsonl)
exit 0

makonbook-api 6f61eaef97601fde67c5dd02b4e2829c92af0fb5, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY360/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY360 98 items, 1 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.045s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
