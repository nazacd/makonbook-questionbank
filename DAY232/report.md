# DAY232 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 97 | 1 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 1. Adjudicated in their final version: 1.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m2-22 (editor): Corrected the unidiomatic phrase to “a barge on the same stretch of river.”

## Yellow items

- english-m2-02: opus medium. A tremor too weak to feel is a less likely-seeming cause than the assumed rain, so “improbable” fits, while “familiar”, “conspicuous” and “deliberate” all contradict the text.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Expression of Ideas 7, Craft and Structure 6, Standard English Conventions 6; easy 15 / medium 11 / hard 1; key letters A7 B7 C7 D6; figures 0
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 5; easy 10 / medium 13 / hard 4; key letters A7 B7 C7 D6; figures 0
- Math M1: Algebra 8, Advanced Math 8, Geometry and Trigonometry 3, Problem-Solving and Data Analysis 3; easy 15 / medium 6 / hard 1; key letters A3 B4 C4 D4; grid-ins 7; figures 3
- Math M2: Advanced Math 8, Algebra 6, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A4 B4 C4 D3; grid-ins 7; figures 3

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY226-250/DAY232/svg/`.

## Checks

```
$ python3 tools/review.py check DAY232
98 questions: green 97, yellow 1, red 0 | key_correct 98
check: ok (DAY232/questions.jsonl)
exit 0

makonbook-api 20577cedbb0cac4285403b5ae3a03424e79a0288, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY232/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY232 98 items, 1 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.045s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
