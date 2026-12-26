# DAY307 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 3. Adjudicated in their final version: 0.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m1-22 (editor): Corrected the comparison to the length of a grain of rice.
- english-m2-04 (editor): Removed the ventilation clue that supported “hazardous” and replaced the defensible “delicate” with “unrewarding”.
- english-m2-12 (editor): Completed the key with South’s total and removed North’s total from choice C, so that only the key shows both parts of the claim.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 15 / medium 11 / hard 1; key letters A7 B6 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A7 B7 C6 D7; figures 1
- Math M1: Algebra 7, Advanced Math 7, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 15 / medium 6 / hard 1; key letters A4 B3 C4 D4; grid-ins 7; figures 3
- Math M2: Advanced Math 9, Algebra 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A3 B4 C4 D4; grid-ins 7; figures 3

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY301-325/DAY307/svg/`.

## Checks

```
$ python3 tools/review.py check DAY307
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY307/questions.jsonl)
exit 0

makonbook-api 6f61eaef97601fde67c5dd02b4e2829c92af0fb5, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY307/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY307 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.034s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
