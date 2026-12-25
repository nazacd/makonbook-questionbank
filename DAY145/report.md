# DAY145 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- The questions were written and first reviewed in a parallel session (its saved state: `temp/evidence/DAY126-150/checkpoint/`); the review of this test was done in this session.
- A separate adversarial editor or critic pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 3. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 77 of 98 and rated 11 items easier and 10 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-08 (similarity): Prince Rupert’s drops and a very similar glass item exist elsewhere; replaced with a new passage on wire rope.
- english-m1-23 (editor): "Each" was false because some characters stand for vowels alone; changed it to "Most" and tied the next sentence to the consonant-vowel pairs.
- english-m2-09 (editor): Choice B also showed unequal scores and so could weaken the claim; it now states an accurate fact that shows no difference.

## Known similarities, kept

17 items share a subject or a standard question format with another test (or got a neighboring skill tag from the classifier). They are correct and usable; see `temp/evidence/DAY126-150/finish/similar-items-kept.csv`.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 13 / hard 1; key letters A7 B6 C7 D7; figures 1
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 10 / medium 12 / hard 5; key letters A6 B7 C7 D7; figures 1
- Math M1: Advanced Math 7, Algebra 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 4
- Math M2: Algebra 8, Advanced Math 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 10 / medium 8 / hard 4; key letters A4 B4 C5 D4; grid-ins 5; figures 4

## Figures (10)

Editable SVG and data specs: `temp/evidence/DAY126-150/finish/DAY145/svg/`.

## Checks

```
$ python3 tools/review.py check DAY145
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY145/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY145/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY145 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.03s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.040s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 10, missing or mismatched assets [] -> ok
```
