# DAY179 report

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

- english-m1-11 (editor): Corrected the garbled column heading.
- english-m2-17 (editor): The dust now lands on remote islands, which “where” can logically place in the ocean, and the wording was changed to avoid a similar new item.
- english-m2-20 (editor): The second sentence is recast so that only the plural “cut ends” can be the antecedent; the suggested wording still let “its” refer to the pile.
- math-m1-14 (editor): New ratio, and the lilies are now given and the roses asked for.

## Blueprint

- Reading and Writing M1: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 14 / medium 12 / hard 1; key letters A6 B7 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 14 / medium 7 / hard 1; key letters A5 B4 C4 D4; grid-ins 5; figures 3
- Math M2: Algebra 8, Advanced Math 8, Problem-Solving and Data Analysis 3, Geometry and Trigonometry 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D5; grid-ins 5; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY176-200/DAY179/svg/`.

## Checks

```
$ python3 tools/review.py check DAY179
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY179/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY179/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY179 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.022s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
