# DAY172 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 10. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 73 of 98 and rated 11 items easier and 14 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-11 (similarity): The warm-air and two-openings argument repeated an existing item; replaced with a claim about why herders' wooden chests are painted only on the front.
- english-m2-20 (editor): Choice A (“it”) was defensible because the pronoun could be read from context; replaced with a subject-verb agreement item in which every wrong choice is plural after a singular subject.
- math-m1-01 (similarity): Extending a constant-rate time graph to a limit repeated two existing items; replaced with a depth-to-volume graph for a cistern that asks for the change in volume for a given change in depth.
- math-m1-02 (similarity): Pedal turns, wheel turns, and distance repeated an existing item; replaced with tire thickness and wheel diameter, asking for the difference in one variable from a difference in the other.
- math-m1-06 (similarity): The tea-shop cost setup repeated an existing item; replaced with moving tea between two bowls until their masses are equal.
- math-m1-07 (similarity): A perpendicular line with the same y-intercept repeated an existing item; replaced with an elevator-time graph that compares one long ride with two shorter rides.
- math-m1-12 (similarity): The item asked for the expression for \(f(kx)\) of a quadratic, like an older item; replaced with an exponential function for black paint in a row of jars and a question about the first jar to pass a given amount.
- math-m1-21 (similarity): Dividing a trinomial by a monomial repeated an existing item; replaced with a glaze total and a question asking which factored form is not equivalent.
- math-m2-05 (similarity): Two funicular cars with a fixed sum of heights repeated an existing item; replaced with the positions of numbered cable car towers and the distance between two of them.
- math-m2-22 (editor): A drink can 5 inches tall with a 3-inch radius is not realistic; the object is now a cookie tin, with the numbers and key unchanged.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 15 / medium 11 / hard 1; key letters A7 B7 C7 D6; figures 2
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 15 / medium 6 / hard 1; key letters A3 B4 C4 D4; grid-ins 7; figures 3
- Math M2: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A4 B4 C3 D4; grid-ins 7; figures 3

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY172/svg/`.

## Checks

```
$ python3 tools/review.py check DAY172
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY172/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY172/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY172 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.034s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
