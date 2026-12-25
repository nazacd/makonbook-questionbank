# DAY262 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 97 | 1 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 2. Adjudicated in their final version: 1.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m1-20 (editor): Changed the unidiomatic progressive in the key to the simple past.
- english-m2-09 (editor): Made the habit an overlong rest after each word, so that there is something to explain, and matched choice A to it.

## Yellow items

- math-m2-17: opus medium. The key D stands because the question asks for the greatest zero of the function A(x), whose zeros are 17.5 and 27.5; it does not ask for the greatest border that fits the paper, which would be limited by 17.5.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 15 / medium 11 / hard 1; key letters A7 B7 C7 D6; figures 0
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 6, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 15 / medium 6 / hard 1; key letters A4 B4 C4 D3; grid-ins 7; figures 4
- Math M2: Advanced Math 7, Algebra 7, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A4 B3 C4 D4; grid-ins 7; figures 5

## Figures (9)

Editable SVG and data specs: `temp/evidence/DAY251-275/DAY262/svg/`.

## Checks

```
$ python3 tools/review.py check DAY262
98 questions: green 97, yellow 1, red 0 | key_correct 98
check: ok (DAY262/questions.jsonl)
exit 0

makonbook-api 20577cedbb0cac4285403b5ae3a03424e79a0288, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY262/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY262 98 items, 1 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.029s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 9, missing or mismatched assets [] -> ok
```
