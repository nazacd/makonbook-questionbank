# DAY119 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 13. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 73 of 98 and rated 18 items easier and 7 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-18 (similarity): The heavy-fossil-versus-light-replica contrast repeated DAY114/english-m1-21, so it was replaced with an introductory modifier about paper squeezes of inscriptions.
- english-m1-20 (similarity): The reverse-order loading scenario repeated DAY109/english-m1-05, so it was replaced with agreement in an inverted sentence about container corner fittings.
- english-m1-27 (similarity): The Karuk and Yurok hazel burning repeated two other items; wrote new notes about how the Menominee harvest timber while keeping their forest.
- english-m2-03 (similarity): The guide-mark alignment argument repeated DAY109/english-m2-20, so it was replaced with a word-in-context item on the fading burr of drypoint plates.
- english-m2-08 (similarity): The truffle passage repeated another item; wrote a new passage about fungi carrying nitrogen into fresh leaf litter.
- english-m2-15 (similarity): The tree-stump support argument repeated an older item, so this is a new question about statues roughed out at the quarry.
- english-m2-22 (similarity): The short-versus-long pile contrast repeated DAY114/english-m1-18 and DAY118/english-m2-15, so it was replaced with a transition about the fringe being the warp ends.
- english-m2-25 (similarity): The penny-farthing content repeated an older item, so this is a new question about bicycle lights powered by a dynamo.
- math-m1-03 (classification): The table fit a rule exactly, so the item read as a linear-function question; the data are now measured values that only approximately follow a line, and the ask is for the best model.
- math-m1-11 (similarity): The square-root equation repeated DAY106/math-m2-19, so it was replaced with finding the first integer input at which an exponential function passes a given value.
- math-m2-01 (similarity): The item repeated an older find-the-intercept question, so this is a new question that compares the rates of four linear functions.
- math-m2-03 (similarity): The item shared its frame with another percent-of-n question, so this is a new question about a tank's capacity found from a rise in its percent-full reading.
- math-m2-13 (similarity): The item reused the regroup-240-objects template, so this is a new question about total receipts from two nights when a price falls and sales rise.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Expression of Ideas 7, Craft and Structure 6, Standard English Conventions 6; easy 14 / medium 12 / hard 1; key letters A7 B6 C7 D7; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 3; easy 14 / medium 7 / hard 1; key letters A4 B5 C4 D4; grid-ins 5; figures 3
- Math M2: Advanced Math 8, Algebra 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 3; easy 10 / medium 9 / hard 3; key letters A4 B5 C4 D4; grid-ins 5; figures 2

## Figures (5)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY119/svg/`.

## Checks

```
$ python3 tools/review.py check DAY119
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY119/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY119/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY119 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.030s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 5, missing or mismatched assets [] -> ok
```
