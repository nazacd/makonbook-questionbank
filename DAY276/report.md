# DAY276 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 12. Adjudicated in their final version: 0.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m1-16 (editor): Swapped choices B and C so that the correct text stands at key letter C; explanation rewritten to match.
- english-m2-08 (editor): Swapped choices A and B so that the correct text stands at key letter B; explanation rewritten to match.
- english-m2-09 (editor): Swapped choices B and C so that the correct text stands at key letter C; explanation rewritten to match.
- english-m2-10 (editor): Swapped choices B and C so that the correct text stands at key letter C; explanation rewritten to match. / Made the re-entries use the front door that is counted.
- english-m2-11 (editor): Swapped choices C and D so that the correct text stands at key letter D; explanation rewritten to match.
- english-m2-12 (editor): Swapped choices A and B so that the correct text stands at key letter B; explanation rewritten to match.
- english-m2-14 (editor): Swapped choices C and D so that the correct text stands at key letter D; explanation rewritten to match.
- english-m2-16 (editor): Swapped choices B and C so that the correct text stands at key letter C; explanation rewritten to match.
- english-m2-17 (editor): Swapped choices A and B so that the correct text stands at key letter B; explanation rewritten to match.
- english-m2-24 (editor): Swapped choices A and B so that the correct text stands at key letter B; explanation rewritten to match. Replaced “For instance,” which could be read as an instance.
- english-m2-25 (editor): Swapped choices C and D so that the correct text stands at key letter D; explanation rewritten to match. / Made a distractor give only an advantage, so it cannot be read as a trade-off.
- english-m2-27 (editor): Swapped choices B and C so that the correct text stands at key letter C; explanation rewritten to match.

## Blueprint

- Reading and Writing M1: Information and Ideas 9, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 5; easy 14 / medium 12 / hard 1; key letters A7 B7 C7 D6; figures 1
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 7, Expression of Ideas 6, Standard English Conventions 5; easy 9 / medium 14 / hard 4; key letters A7 B7 C7 D6; figures 1
- Math M1: Algebra 7, Advanced Math 7, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 9, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY276-300/DAY276/svg/`.

## Checks

```
$ python3 tools/review.py check DAY276
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY276/questions.jsonl)
exit 0

makonbook-api c1589e24b31fd68dc1cb2887abf7228cf54ac52f, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY276/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY276 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.023s
go: downloading github.com/jackc/pgx/v5 v5.11.0
go: downloading golang.org/x/image v0.30.0
go: downloading golang.org/x/text v0.43.0
go: downloading golang.org/x/crypto v0.58.0
go: downloading github.com/nyaruka/phonenumbers v1.8.1
go: downloading github.com/chromedp/cdproto v0.157.8
go: downloading github.com/chromedp/chromedp/remote v0.1.0
go: downloading github.com/chromedp/chromedp v0.20.0
go: downloading golang.org/x/sync v0.24.0
go: downloading github.com/jackc/puddle/v2 v2.2.3
go: downloading github.com/jackc/pgpassfile v1.0.0
go: downloading github.com/jackc/pgservicefile v0.0.0-20240606120523-5a60cdf6a761
go: downloading github.com/anthropics/anthropic-sdk-go/v2 v2.18.0
go: downloading google.golang.org/protobuf v1.36.12
go: downloading golang.org/x/sys v0.49.0
go: downloading github.com/gobwas/ws v1.4.0
go: downloading github.com/pressly/goose/v3 v3.29.0
go: downloading github.com/tidwall/sjson v1.2.5
go: downloading go.opentelemetry.io/otel/trace v1.47.0
go: downloading go.opentelemetry.io/otel v1.47.0
go: downloading github.com/gobwas/httphead v0.1.0
go: downloading github.com/buger/jsonparser v1.1.2
go: downloading go.yaml.in/yaml/v4 v4.0.0-rc.2
go: downloading github.com/tidwall/pretty v1.2.1
go: downloading github.com/mfridman/interpolate v0.0.2
go: downloading github.com/go-logr/logr v1.4.4
go: downloading go.opentelemetry.io/otel/log v1.47.0
go: downloading go.opentelemetry.io/otel/metric v1.47.0
go: downloading github.com/cespare/xxhash/v2 v2.3.0
go: downloading github.com/go-logr/stdr v1.2.2
go: downloading go.opentelemetry.io/auto/sdk v1.2.1
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
