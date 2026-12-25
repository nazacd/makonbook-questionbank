# DAY168 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 11. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 77 of 98 and rated 14 items easier and 7 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m2-10 (editor): Choice C had Dario turn away credit and so could be defended; he now claims credit for the lesson.
- english-m2-16 (similarity): The harbor leading lights repeated an older item; replaced with the red and green sidelights of a ship and a different boundary, a semicolon before a clause that opens with “because.”
- math-m1-02 (similarity): The item reused an earlier comparison of a monthly pass with single rides; replaced with an age-eligibility question about riders who qualify for neither pass.
- math-m1-08 (similarity): The item repeated an earlier balance function for an instrument paid off to a relative; replaced with a payment-versus-balance function that asks for the change in output.
- math-m1-15 (similarity): The item shared its data and interpretation task with an earlier air-temperature model; replaced with a cloud-formation problem in which two falling quantities become equal.
- math-m1-19 (similarity): The item was a verbal number puzzle like an earlier one; replaced with a brick-position problem in which a counting rule gives a linear equation.
- math-m2-02 (similarity): The item used the same fraction-used, amount-left template as an earlier one; replaced with a route that covers one branch of a forked trail twice.
- math-m2-12 (similarity): The item mirrored an earlier search for the extreme constant at a discriminant boundary; replaced with a repeated paint-replacement problem that leads to a squared factor.
- math-m2-16 (similarity): The item used the same estimate-the-other-group template as an earlier one; replaced with a club total estimated from a sample mean.
- math-m2-18 (classification): The item asked for a surface-area formula; the function is now given and the student evaluates it at two inputs and compares the outputs, which tests nonlinear functions.
- math-m2-21 (similarity): The item repeated an older template (a radius grows, the area is multiplied, find the original length); replaced with a linear-quadratic comparison of blade widths that asks for the distance between the two solutions.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Expression of Ideas 6, Standard English Conventions 5; easy 13 / medium 13 / hard 1; key letters A7 B7 C7 D6; figures 1
- Reading and Writing M2: Information and Ideas 8, Standard English Conventions 7, Craft and Structure 6, Expression of Ideas 6; easy 8 / medium 15 / hard 4; key letters A7 B7 C6 D7; figures 0
- Math M1: Algebra 8, Advanced Math 8, Problem-Solving and Data Analysis 3, Geometry and Trigonometry 3; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 3; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY168/svg/`.

## Checks

```
$ python3 tools/review.py check DAY168
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY168/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY168/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY168 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.03s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.072s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
