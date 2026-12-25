# DAY123 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 8. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 75 of 98 and rated 18 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-02 (editor): The text wrongly said that photographs make Hyperion look like solid rock; the opening now describes its spongelike look.
- english-m1-15 (similarity): The residents’ map details and the “For example” boundary repeated another item, so this new text on a map of sounds tests the closing comma of an appositive.
- english-m2-04 (similarity): The blended Moon and Sun rhythms repeated another item, so this new text concerns the agreed zero level in tide tables and tests a less common sense of “conventional.”
- english-m2-07 (similarity): The old-windowpane myth repeated an earlier item, so these new paired texts concern the strength of thin glass fibers.
- math-m1-11 (similarity): The tangent line and parabola repeated another item, so this new item uses a rational cost model and asks for a second input that gives the same cost.
- math-m1-14 (similarity): The item repeated another question about a falling line with a positive y-intercept, so it was replaced with building a two-variable equation from battery use.
- math-m2-15 (similarity): The item repeated another question about finding a rectangle’s length from its area and width, so it was replaced with finding a common factor of two expressions.
- math-m2-22 (similarity): The item repeated another question about a three-point quadratic table with equal outputs, so it was replaced with a rational function whose constants come from an undefined value and one output.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Standard English Conventions 7, Craft and Structure 6, Expression of Ideas 6; easy 13 / medium 13 / hard 1; key letters A7 B7 C6 D7; figures 2
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Expression of Ideas 7, Standard English Conventions 5; easy 8 / medium 15 / hard 4; key letters A6 B7 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 9, Algebra 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY123/svg/`.

## Checks

```
$ python3 tools/review.py check DAY123
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY123/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY123/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY123 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.031s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
