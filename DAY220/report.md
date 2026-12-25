# DAY220 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 29. Adjudicated in their final version: 0.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m1-03 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-06 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-08 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-11 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-12 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-13 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-14 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-15 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-20 (review): The word after the blank moved into the choices so that the new sentence is capitalized.
- english-m1-21 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-22 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-23 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-24 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-26 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m1-27 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-01 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-02 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-03 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-04 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-06 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-08 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-09 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-12 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-13 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-22 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-24 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-25 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-26 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.
- english-m2-27 (editor): Choices restored to the order in which they were written; the build script had moved the correct one off the key letter.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Expression of Ideas 7, Standard English Conventions 5; easy 13 / medium 12 / hard 2; key letters A7 B7 C6 D7; figures 1
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 9 / medium 15 / hard 3; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Algebra 8, Advanced Math 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 4

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY201-225/DAY220/svg/`.

## Checks

```
$ python3 tools/review.py check DAY220
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY220/questions.jsonl)
exit 0

makonbook-api 20577cedbb0cac4285403b5ae3a03424e79a0288, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY220/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY220 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.024s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
