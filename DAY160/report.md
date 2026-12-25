# DAY160 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 7. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 77 of 98 and rated 19 items easier and 2 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-08 (editor): The key called Benno a singer, which the text did not state, so the text now identifies him as one of the choir’s basses.
- english-m2-27 (editor): The period in the stem stood outside the closing quotation mark and has been moved inside.
- math-m1-09 (similarity): The shed roof with a 5-in-12 rise repeated another item; replaced with sloped roof insulation and a question about how one variable changes with the other.
- math-m1-13 (similarity): Solving a craft formula for its input repeated another item; replaced with building an equation for the width of a book's cover cloth.
- math-m1-22 (similarity): The round-robin tournament repeated two other items; replaced with a shelter-building time model in which two group sizes share one output. / The a/n + bn model with a second equal input repeated an older item; replaced it with an absolute value scoring function and the distance between two guesses. / The jar-guessing scenario with absolute-distance scoring repeated an older item; replaced it with a rational function for the mean age of a skit group, where a parameter must be found before solving for the input.
- math-m2-02 (editor): Choice B, y > y - 45, was true for every y and so could be defended as a necessary condition; it is now y > 45 + y, which is never true.
- math-m2-04 (similarity): The printing break-even situation repeated another item; replaced with a press counter that starts above zero and equal stacks of covers.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Expression of Ideas 7, Craft and Structure 6, Standard English Conventions 6; easy 13 / medium 12 / hard 2; key letters A7 B7 C7 D6; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 15 / hard 3; key letters A7 B7 C6 D7; figures 1
- Math M1: Algebra 9, Advanced Math 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Algebra 8, Advanced Math 8, Problem-Solving and Data Analysis 3, Geometry and Trigonometry 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY160/svg/`.

## Checks

```
$ python3 tools/review.py check DAY160
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY160/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY160/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY160 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.04s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.060s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
