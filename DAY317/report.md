# DAY317 report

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

- english-m2-08 (editor): Replaced the inaccurate “short chain of nerve cells” with the blink’s speed and matched choice C to it.

## Yellow items

- english-m2-27: sonnet disagrees with the key. D names the bedside-only assumption and corrects it with her data analysis, while C never mentions the assumption; solver 2's reasoning for C is about snails, so it does not belong to this question.

## Blueprint

- Reading and Writing M1: Information and Ideas 9, Craft and Structure 7, Expression of Ideas 6, Standard English Conventions 5; easy 15 / medium 11 / hard 1; key letters A7 B7 C6 D7; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A6 B7 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 15 / medium 6 / hard 1; key letters A3 B4 C4 D4; grid-ins 7; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A4 B4 C4 D3; grid-ins 7; figures 3

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY301-325/DAY317/svg/`.

## Checks

```
$ python3 tools/review.py check DAY317
98 questions: green 97, yellow 1, red 0 | key_correct 98
check: ok (DAY317/questions.jsonl)
exit 0

makonbook-api 6f61eaef97601fde67c5dd02b4e2829c92af0fb5, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY317/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY317 98 items, 1 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.036s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
