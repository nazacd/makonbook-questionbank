# DAY278 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 96 | 2 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 2. Adjudicated in their final version: 2.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m1-11 (editor): Replaced the doubtful bowstring mechanism with a weakening wooden bow and made choices A and B separate bow use from arm fatigue.
- english-m1-16 (editor): Removed the wording that presupposed turning on a lathe. / Limited the claim to an ordinary lathe.

## Yellow items

- english-m1-20: opus medium; sonnet medium. Key D stands: "were having ... made" is the only plural past form, and the past time is fixed by "changed" and "spread".
- english-m1-24: sonnet disagrees with the key. Key C stands: sending the owl to a library departs from the stated purpose of entertaining crowds at games, so it is a contrast and not an instance of it as B would claim.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 13 / medium 13 / hard 1; key letters A7 B7 C7 D6; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 8 / medium 15 / hard 4; key letters A6 B7 C7 D7; figures 0
- Math M1: Algebra 9, Advanced Math 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 7, Algebra 7, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 4

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY276-300/DAY278/svg/`.

## Checks

```
$ python3 tools/review.py check DAY278
98 questions: green 96, yellow 2, red 0 | key_correct 98
check: ok (DAY278/questions.jsonl)
exit 0

makonbook-api c1589e24b31fd68dc1cb2887abf7228cf54ac52f, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY278/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY278 98 items, 2 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.024s
go: downloading github.com/jackc/pgx/v5 v5.11.0
go: downloading golang.org/x/image v0.30.0
go: downloading golang.org/x/text v0.43.0
go: downloading golang.org/x/crypto v0.58.0
go: downloading github.com/nyaruka/phonenumbers v1.8.1
go: downloading github.com/chromedp/cdproto v0.157.8
go: downloading github.com/chromedp/chromedp v0.20.0
go: downloading github.com/chromedp/chromedp/remote v0.1.0
go: downloading golang.org/x/sync v0.24.0
go: downloading github.com/jackc/puddle/v2 v2.2.3
go: downloading github.com/jackc/pgpassfile v1.0.0
go: downloading github.com/jackc/pgservicefile v0.0.0-20240606120523-5a60cdf6a761
go: downloading github.com/anthropics/anthropic-sdk-go/v2 v2.18.0
go: downloading google.golang.org/protobuf v1.36.12
go: downloading golang.org/x/sys v0.49.0
go: downloading github.com/gobwas/ws v1.4.0
go: downloading github.com/pressly/goose/v3 v3.29.0
go: downloading github.com/invopop/jsonschema v0.14.0
go: downloading github.com/pb33f/ordered-map/v2 v2.3.1
go: downloading github.com/standard-webhooks/standard-webhooks/libraries v0.0.1
go: downloading github.com/tidwall/gjson v1.18.0
go: downloading go.opentelemetry.io/otel v1.47.0
go: downloading github.com/gobwas/pool v0.2.1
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
