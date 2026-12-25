# DAY101-125: original MakonBook practice tests

Built 2026-12-25 02:38 UTC

## Counts

- Authored: 2450 questions in 25 tests.
- Verified (two blind solves, explanation, adjudication of flags, exact computation for Math, checks and offline importer): 2450 in 25 import-ready tests.
- Pending: 0.
- Changed after review: 282 items, 248 of them rewritten completely. Reasons: similarity 274, classification 26, editor 25.
- Final risk: green 2450, yellow 0, red 0.

## Review evidence

- 2751 item versions were solved blind by Opus and by Sonnet, in separate runs that saw only the question. opus differs from key: 0, sonnet differs from key: 0, a solver below high confidence: 1, computation differs from key: 0, adjudicated: 1.
- A separate adversarial editor pass (Opus, with keys) read all 2,450 items. It flagged 25 that both blind solvers had passed (factual slips, a second defensible answer, unclear wording); they were fixed, re-solved and read again.
- The transcripts of all blind solver and computation runs were audited: none opened a file that could hold a key (`evidence/blind-audit.log`).
- The solvers are language models of one family, so agreement between them is weaker evidence than agreement with an outside expert. A teacher's look is still advisable.
- Difficulty tags are estimates, not a psychometric calibration. A classifier that did not see the plan agreed with it on 1918 of 2450 items, rated 414 easier and 118 harder.
- "bank_key" in the records is the author's intended key. There is no partner key, PDF page or scan.

## Originality

- Compared with 9800 live items of DAY1-100 (DAY61 and DAY62 from temp/baseline.jsonl), 2499 original or replaced wordings, and all items of this batch: exact and fuzzy text, sorted choices, number-masked templates, equivalent equations, diagram structure, topic wording.
- 1016 candidate pairs were read by an inspector; 271 were judged repeats (many of them of one subject inside this batch) and the later item was rewritten.
- Final sweep: three rounds of a whole-batch semantic sweep by reading one-line digests of all 2,450 items, each candidate pair then read in full; after the last round no judged repeat remains. The comparison with DAY1-100 used text, choices, templates, equations and topic wording, not a full semantic reading of all 9,800 items, so a loosely paraphrased overlap with an older item could remain.
- Not compared: DAY126-DAY150 and any other range being generated in other sessions: no branch or file of it was present when this was written. Global uniqueness is therefore **not** certified; `fingerprints.jsonl` is meant for the combined check.

## Source

- Base: main at d66bc8531b8979188f0f7058d71010df1c679d59. Local branch claude/nifty-wright-3c3b02 at 12063885ccb54c19669309b8441bf16677c7ecd9. Nothing was pushed, merged, uploaded or imported.

## Tests

| DAY | state | green | yellow | red | changed |
|---|---|---:|---:|---:|---:|
| DAY101 | import ready | 98 | 0 | 0 | 4 |
| DAY102 | import ready | 98 | 0 | 0 | 1 |
| DAY103 | import ready | 98 | 0 | 0 | 7 |
| DAY104 | import ready | 98 | 0 | 0 | 10 |
| DAY105 | import ready | 98 | 0 | 0 | 10 |
| DAY106 | import ready | 98 | 0 | 0 | 12 |
| DAY107 | import ready | 98 | 0 | 0 | 20 |
| DAY108 | import ready | 98 | 0 | 0 | 10 |
| DAY109 | import ready | 98 | 0 | 0 | 12 |
| DAY110 | import ready | 98 | 0 | 0 | 18 |
| DAY111 | import ready | 98 | 0 | 0 | 11 |
| DAY112 | import ready | 98 | 0 | 0 | 12 |
| DAY113 | import ready | 98 | 0 | 0 | 14 |
| DAY114 | import ready | 98 | 0 | 0 | 21 |
| DAY115 | import ready | 98 | 0 | 0 | 19 |
| DAY116 | import ready | 98 | 0 | 0 | 9 |
| DAY117 | import ready | 98 | 0 | 0 | 7 |
| DAY118 | import ready | 98 | 0 | 0 | 13 |
| DAY119 | import ready | 98 | 0 | 0 | 13 |
| DAY120 | import ready | 98 | 0 | 0 | 9 |
| DAY121 | import ready | 98 | 0 | 0 | 11 |
| DAY122 | import ready | 98 | 0 | 0 | 9 |
| DAY123 | import ready | 98 | 0 | 0 | 8 |
| DAY124 | import ready | 98 | 0 | 0 | 8 |
| DAY125 | import ready | 98 | 0 | 0 | 14 |

## Contents

- `import-ready/DAYxxx/`: questions.jsonl, original.jsonl (first authored wording), audit.csv, overlap.csv, report.md, preview.html
- `import-ready/figures/`: the PNG files the records reference as `mb/<name>`; copy beside the DAY folders at the repository root
- `unresolved/`: tests with open checks, if any
- `evidence/`: per-test solver, explanation, adjudication and computation outputs of every round, SVG and data specs, check logs, tools and prompts, seeds, manifest, revisions, similarity decisions
- `fingerprints.jsonl`, `progress.md`, `SHA256SUMS`
