# DAY107 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 20. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 77 of 98 and rated 16 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-09 (similarity): The item repeated another item’s argument about twelve fifths and seven octaves; it is replaced by a new item on how a clavichord’s mechanism lets a player vary pitch.
- english-m1-10 (similarity): The item reused the classroom token game with visible contributions; it is replaced by a new item on a refund promise in a town’s footbridge campaign.
- english-m1-13 (similarity): The item repeated vent tubeworms fed by internal bacteria; it is replaced by a new inference about how an uncabled deep-sea vehicle sends messages.
- english-m1-14 (similarity): The item reused madder with alum and iron from one dye bath; it is replaced by a new inference about dyers who gather only fallen lichen.
- english-m1-17 (similarity): The passage repeated the salmon-and-fish-ladder scenario of another item; replaced it with a new one on cofferdams that tests punctuation between a verb and its object.
- english-m1-21 (similarity): The passage repeated the ha-ha scenario of another item; replaced it with a new one on topiary that tests a time relationship.
- english-m1-22 (similarity): The Saturn’s rings passage repeated an older question, so a new cause-and-effect passage on the Martian moon Phobos replaces it.
- english-m1-23 (similarity): The narrow-ring drought inference repeated an older question, so a new passage on preparing a tree core, with a sequence transition, replaces it.
- english-m1-25 (similarity): The coral bleaching notes repeated an older question’s facts and point, so new notes on how two mangroves handle salt, with a contrast goal, replace them.
- english-m2-06 (similarity): The passage repeated the argument about ready-made epic phrases found in another item; replaced it with a new text on a folktale opening and a sentence-function question.
- english-m2-16 (editor): Choice D was a sensible literal comparison of widths; the text now compares depth, which makes D illogical.
- english-m2-20 (similarity): The passage repeated the “went”/“goed” example of another item; replaced it with a new one on infant pointing that tests agreement in an inverted sentence.
- math-m1-04 (similarity): The item repeated another item’s falling repair-fund graph and y-intercept ask; it is replaced by a rising cost graph read from a given cost to a number of miles.
- math-m1-11 (classification similarity): Finding a cube’s edge from its volume was tagged as geometry, so a new item that solves a stated quadratic equation about rows of photographs replaces it. / The equation and answer matched a DAY102 item, so a new system about the areas of two exhibit boards replaces it.
- math-m1-12 (classification similarity): The second condition made the item a system of equations, so the question now asks how the two variables trade off within the single equation. / The trade-off between two counts with a fixed total repeated a DAY103 item, so a new item that uses the slope to find an unknown price and then an intercept replaces it.
- math-m1-13 (similarity): The item repeated another item’s bare number puzzle and answer; it is replaced by a shelter-credit situation with a different equation and answer.
- math-m1-14 (similarity): The y-intercept question copied the form of a DAY102 item, so a new item about how a tube’s flow rate scales with its diameter replaces it.
- math-m1-22 (classification): The surface-area wording made the item look like geometry, so it now gives a quadratic function with an unknown constant and asks for a function value.
- math-m2-13 (classification): An absolute value equation belongs to the nonlinear equations skill, so a new item that requires setting up and solving a linear equation from a midpoint replaces it.
- math-m2-20 (similarity): The setup of distance left to travel repeated a DAY105 ferry item, so a new item about fuel used on a loaded crossing and an empty return replaces it.

## Blueprint

- Reading and Writing M1: Craft and Structure 7, Information and Ideas 7, Expression of Ideas 7, Standard English Conventions 6; easy 15 / medium 11 / hard 1; key letters A6 B7 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A7 B7 C6 D7; figures 1
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 15 / medium 6 / hard 1; key letters A4 B4 C4 D3; grid-ins 7; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A3 B4 C4 D4; grid-ins 7; figures 3

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY107/svg/`.

## Checks

```
$ python3 tools/review.py check DAY107
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY107/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY107/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY107 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.034s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
