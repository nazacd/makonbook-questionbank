# DAY151-175: original MakonBook practice tests

Built 2026-12-25 08:21 UTC

## Counts

- Authored: 2450 questions in 25 tests.
- Verified (two blind solves, explanation, adjudication of flags, exact computation for Math, checks and offline importer): 2450 in 25 import-ready tests.
- Pending: 0.
- Changed after review: 187 items, 154 of them rewritten completely. Reasons: similarity 162, editor 26, classification 17, review 2, solver split 1.
- Final risk: green 2450, yellow 0, red 0.

## Review evidence

- 2650 item versions were solved blind by Opus and by Sonnet, in separate runs that saw only the question. opus differs from key: 0, sonnet differs from key: 1, a solver below high confidence: 2, computation differs from key: 0, adjudicated: 4.
- A separate adversarial editor pass (Opus, with keys) read all 2,450 items. It flagged 26 (two of them by the coordinator's look at the figures) that both blind solvers had passed: factual slips, a second defensible answer, unclear wording, figure flaws; they were fixed, re-solved and read again.
- The transcripts of all blind solver and computation runs were audited: none opened a file that could hold a key (`evidence/blind-audit.log`).
- The solvers are language models of one family, so agreement between them is weaker evidence than agreement with an outside expert. A teacher's look is still advisable.
- Difficulty tags are estimates, not a psychometric calibration. A classifier that did not see the plan agreed with it on 1883 of 2450 items, rated 394 easier and 173 harder.
- "bank_key" in the records is the author's intended key. There is no partner key, PDF page or scan.

## Originality

- Compared with 12250 live items: 9800 of DAY1-100 (DAY61 and DAY62 from temp/baseline.jsonl) and 2,450 of DAY101-125, 588 items of DAY126-DAY131 from an unfinished checkpoint of a parallel session (origin/claude/practical-ptolemy-o14sw2 a133bb2d21ab86f333dc5dd2a1e76aa05dceec3f (unfinished checkpoint)), 2757 original or replaced wordings, and all items of this batch: exact and fuzzy text, sorted choices, number-masked templates, equivalent equations, diagram structure, topic wording.
- 675 candidate pairs were read by an inspector; 161 were judged repeats (many of them of one subject inside this batch) and the later item was rewritten.
- Final sweep: repeated rounds of a semantic sweep, until none found a new pair, read one-line digests of all 2,450 items together with those of DAY101-125 and of the DAY126-131 checkpoint; each candidate pair was then read in full. After the last round no judged repeat remains. The comparison with DAY1-100 used text, choices, templates, equations, topic wording and subject keywords, not a full semantic reading of all 9,800 items, so a loosely paraphrased overlap with an older item could remain.
- `evidence/cross-session-DAY126-131-vs-DAY101-125.csv` lists 43 pairs that an inspector judged repeats between that checkpoint and the first batch (DAY101-125), which was already delivered. They need a decision in the combined deduplication.
- Not compared: DAY132-DAY150 (the parallel session had published only an unfinished checkpoint with DAY126-DAY131), DAY176 and higher, and any other range being generated in other sessions. Global uniqueness is therefore **not** certified; `fingerprints.jsonl` is meant for the combined check.

## Source

- Base: main at d66bc8531b8979188f0f7058d71010df1c679d59. Local branch claude/nifty-wright-3c3b02 at 493db8d9f7f3a37fe872869688233193bb91788c. Nothing was pushed, merged, uploaded or imported.

## Tests

| DAY | state | green | yellow | red | changed |
|---|---|---:|---:|---:|---:|
| DAY151 | import ready | 98 | 0 | 0 | 5 |
| DAY152 | import ready | 98 | 0 | 0 | 6 |
| DAY153 | import ready | 98 | 0 | 0 | 5 |
| DAY154 | import ready | 98 | 0 | 0 | 3 |
| DAY155 | import ready | 98 | 0 | 0 | 3 |
| DAY156 | import ready | 98 | 0 | 0 | 7 |
| DAY157 | import ready | 98 | 0 | 0 | 11 |
| DAY158 | import ready | 98 | 0 | 0 | 15 |
| DAY159 | import ready | 98 | 0 | 0 | 9 |
| DAY160 | import ready | 98 | 0 | 0 | 7 |
| DAY161 | import ready | 98 | 0 | 0 | 10 |
| DAY162 | import ready | 98 | 0 | 0 | 5 |
| DAY163 | import ready | 98 | 0 | 0 | 8 |
| DAY164 | import ready | 98 | 0 | 0 | 8 |
| DAY165 | import ready | 98 | 0 | 0 | 4 |
| DAY166 | import ready | 98 | 0 | 0 | 9 |
| DAY167 | import ready | 98 | 0 | 0 | 6 |
| DAY168 | import ready | 98 | 0 | 0 | 11 |
| DAY169 | import ready | 98 | 0 | 0 | 9 |
| DAY170 | import ready | 98 | 0 | 0 | 10 |
| DAY171 | import ready | 98 | 0 | 0 | 6 |
| DAY172 | import ready | 98 | 0 | 0 | 10 |
| DAY173 | import ready | 98 | 0 | 0 | 3 |
| DAY174 | import ready | 98 | 0 | 0 | 10 |
| DAY175 | import ready | 98 | 0 | 0 | 7 |

## Contents

- `import-ready/DAYxxx/`: questions.jsonl, original.jsonl (first authored wording), audit.csv, overlap.csv, report.md, preview.html
- `import-ready/figures/`: the PNG files the records reference as `mb/<name>`; copy beside the DAY folders at the repository root
- `unresolved/`: tests with open checks, if any
- `evidence/`: per-test solver, explanation, adjudication and computation outputs of every round, SVG and data specs, check logs, tools and prompts, seeds, manifest, revisions, similarity decisions
- `fingerprints.jsonl`, `progress.md`, `SHA256SUMS`
