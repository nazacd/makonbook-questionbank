# DAY116 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 9. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 82 of 98 and rated 14 items easier and 2 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-05 (similarity): The passage on corrections for small coves matched an existing one; replaced it with a passage that explains a negative height in a tide table.
- english-m1-13 (similarity): The padded-seat rehearsal scenario matched an existing item; replaced it with data on direct and ceiling-reflected sound paths.
- english-m1-15 (editor): “Alignment” suggested the positions that cause the strongest tides; replaced it with “relative positions.”
- english-m1-27 (similarity): The shared-pot classroom game matched an existing scenario; replaced it with notes on barn raisings and a new goal.
- english-m2-07 (similarity): The argument about details missing from old recipes repeated existing items; replaced it with a debate over what stained cookbook pages show.
- english-m2-18 (similarity): The register-mark passage matched an existing scenario; replaced it with a mezzotint passage that tests a long subject followed directly by its verb.
- english-m2-23 (similarity): The item repeated another question’s point about the Underground diagram; it is replaced by a contrast between a one-line strip map and a full system map.
- math-m1-08 (similarity): The total-and-multiple template matched another item; it is replaced by finding an empty tank’s mass from its full and half-full masses.
- math-m1-13 (similarity): The rain-from-a-shed-roof volume repeated another item; it is replaced by the coated interior area of an open cylindrical cistern of known volume.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 14 / medium 12 / hard 1; key letters A7 B7 C6 D7; figures 0
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 7, Expression of Ideas 6, Standard English Conventions 5; easy 9 / medium 14 / hard 4; key letters A7 B6 C7 D7; figures 1
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 9, Algebra 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY116/svg/`.

## Checks

```
$ python3 tools/review.py check DAY116
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY116/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY116/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY116 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.054s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
