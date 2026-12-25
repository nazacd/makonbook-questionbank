# DAY147 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 97 | 1 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- The questions were written and first reviewed in a parallel session (its saved state: `temp/evidence/DAY126-150/checkpoint/`); the review of this test was done in this session.
- A separate adversarial editor or critic pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 2. Adjudicated in their final version: 1.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 76 of 98 and rated 16 items easier and 6 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-06 (editor): The claim that the rider is seated was doubtful; removed "seated."
- english-m1-09 (similarity): The tomato flower and buzzing bumblebee are used in an older item; replaced with a new passage on how wild arum traps and releases flies.

## Yellow items

- english-m2-26: sonnet disagrees with the key. The key D is right: it alone gives the title, says what the book is, and identifies the author as a British hand weaver; solver 2 wrote C, but its reasoning (“names the title first … British hand weaver”) describes D, so the letter was a slip.

## Known similarities, kept

12 items share a subject or a standard question format with another test (or got a neighboring skill tag from the classifier). They are correct and usable; see `temp/evidence/DAY126-150/finish/similar-items-kept.csv`.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 14 / medium 11 / hard 2; key letters A7 B7 C7 D6; figures 2
- Reading and Writing M2: Information and Ideas 8, Expression of Ideas 7, Craft and Structure 6, Standard English Conventions 6; easy 9 / medium 14 / hard 4; key letters A7 B7 C7 D6; figures 0
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 2
- Math M2: Advanced Math 9, Algebra 9, Geometry and Trigonometry 3, Problem-Solving and Data Analysis 1; easy 10 / medium 8 / hard 4; key letters A4 B4 C3 D4; grid-ins 7; figures 1

## Figures (5)

Editable SVG and data specs: `temp/evidence/DAY126-150/finish/DAY147/svg/`.

## Checks

```
$ python3 tools/review.py check DAY147
98 questions: green 97, yellow 1, red 0 | key_correct 98
check: ok (DAY147/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY147/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY147 98 items, 1 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.031s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 5, missing or mismatched assets [] -> ok
```
