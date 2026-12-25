# DAY125 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 14. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 73 of 98 and rated 21 items easier and 4 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-16 (editor): The tense shifted between past and present without reason; the description is now in the present, with the historical sentence at the end.
- english-m2-07 (similarity): The item shared its scenario of a grandchild and a late grandparent’s recipe with another question, so it was replaced with an informational text about cookbook indexes.
- english-m2-08 (editor): The adjustable opening was wrongly placed behind the lens; it is now inside the lens.
- english-m2-09 (editor): The thumb seemed to move to an earlier year although the story needs the following one; it now moves back out one ring.
- english-m2-12 (similarity): The scenario repeated two other items about observatory signals traced to nearby equipment; replaced with a new subject (radio noise and the sense of direction of migrating birds) and new reasoning (isolating one of several causes).
- english-m2-15 (similarity): The argument about minute hands on inaccurate clocks was already stated in another item; replaced with a new subject (a ship’s chronometer and its recorded daily rate) and new reasoning.
- english-m2-24 (editor): “For example,” could be defended; it is replaced with “In other words,”.
- english-m2-26 (similarity): The curved-wall explanation repeated another item almost word for word; replaced with new notes on two animal-home dioramas and a new goal (emphasizing a similarity).
- math-m1-05 (similarity): The nine-point plot and the count of points below the line repeated an older item; replaced with a woodworking studio’s fees and a new ask (a new fee set a given amount below the line’s prediction).
- math-m1-16 (similarity): The fixed-total question had the same structure and choices as another item; replaced with a proportional alum recipe that asks how the output changes when the input is 4 times as great.
- math-m2-04 (classification): The item read as a circle-area question; the quadratic equation is now given, so that the task is to solve it.
- math-m2-05 (classification): The item only asked students to solve n² = 196; it now defines a quadratic function and asks students to compare two of its values.
- math-m2-07 (classification): The item was a reverse-percentage question; the relationship is now a fraction plus a constant, which leads to a two-step linear equation.
- math-m2-16 (similarity): The constant-multiple-of-an-exponential construction repeated another item; replaced with a quadratic model of drilling time and a question that asks which 10-meter section takes a given time.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 12 / hard 2; key letters A6 B7 C7 D7; figures 2
- Reading and Writing M2: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 9 / medium 15 / hard 3; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY125/svg/`.

## Checks

```
$ python3 tools/review.py check DAY125
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY125/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY125/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY125 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.030s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
