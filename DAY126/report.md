# DAY126 report

98 original questions written by AI for this slot range (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source: no PDF, no partner key, no transcription. Every answer is AI-derived and was checked as described below. Nothing here has been imported, published or approved by a person.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

## How it was checked

- Two blind solves (Opus and Sonnet roles) of every final question, without key, explanation or tags.
- A separate Sonnet role checked the explanation, wrote the Math explanations and assigned skill and difficulty.
- Math: another Sonnet role derived every answer in code from the blind input and tested every choice; the code was run again by the adapter.
- An Opus adjudicator decided every flagged item. Any item with a wrong solve, an upheld content issue or a requested change was rewritten and reviewed again from the start.
- Rewritten after review: 13 (english-m1-17, english-m1-18, english-m2-01, english-m2-02, english-m2-03, english-m2-04, english-m2-07, english-m2-17, english-m2-20, english-m2-21, math-m1-05, math-m1-22, math-m2-15). First versions are in `original.jsonl`; reasons in `audit.csv`.
- Every yellow item carries a completed `fix` with no pending change.

## Make-up

| Module | Domains | Difficulty (estimate) |
|---|---|---|
| english-m1 | Craft and Structure 8, Information and Ideas 7, Standard English Conventions 6, Expression of Ideas 6 | easy 15, medium 11, hard 1 |
| english-m2 | Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6 | medium 13, easy 11, hard 3 |
| math-m1 | Algebra 9, Advanced Math 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3 | easy 14, medium 7, hard 1 |
| math-m2 | Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3 | easy 10, medium 9, hard 3 |

Difficulty is an estimate by the review role, not a psychometric calibration.

Figures: 7 (editable SVG in `temp/evidence/DAY126/svg/`). Grid-ins: 11.

## Similarity

`overlap.csv` lists the closest items of every slot in the comparison corpus and in this batch, with the decision for each flagged pair. See the batch summary for the ranges that could not be compared.

## Checks

```
$ python3 tools/review.py check DAY126
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY126/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1 (disposable checkout, no database), bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY126/questions.jsonl go test ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY126 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.027s
exit 0

slots, ids, figures and bulk eligibility: ok
```

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

