# DAY126-150: original MakonBook practice tests

Built 2026-12-25 14:10 UTC

## Counts

- Authored: 2450 questions in 25 tests.
- Verified (two blind solves, explanation, adjudication of flags, exact computation for Math, checks and offline importer): 2450 in 25 import-ready tests.
- Pending: 0.
- Changed after review: 40 items, 24 of them rewritten completely. Reasons: similarity 29, editor 15, review 2, solver split 2.
- Final risk: green 2449, yellow 1, red 0.

## Review evidence

- 2490 item versions were solved blind by Opus and by Sonnet, in separate runs that saw only the question. opus differs from key: 0, sonnet differs from key: 2, a solver below high confidence: 1, computation differs from key: 0, adjudicated: 4.
- A separate adversarial pass (Opus, with keys) read all 2,450 items: for DAY126-141 mostly the critic of the parallel session, for DAY142-150 and all later changes the editor of this session. The latter flagged 15 (one of them from the coordinator's look at the figures) that both blind solvers had passed: factual slips, a second defensible answer, unclear wording, figure flaws; they were fixed, re-solved and read again.
- DAY126-144 were solved blind in the parallel session that wrote the batch; those outputs were taken over (their transcripts could not be audited here) and all 704 of its saved computations were run again. DAY145-150 and every changed item were reviewed in this session.
- The solvers are language models of one family, so agreement between them is weaker evidence than agreement with an outside expert. A teacher's look is still advisable.
- Difficulty tags are estimates, not a psychometric calibration. A classifier that did not see the plan agreed with it on 1999 of 2450 items, rated 285 easier and 166 harder.
- "bank_key" in the records is the author's intended key. There is no partner key, PDF page or scan.

## Originality

- Compared with 14700 live items (DAY1-125 and DAY151-175), 2916 original or replaced wordings, and all items of this batch: exact and fuzzy text, sorted choices, number-masked templates, equivalent equations, diagrams, topic wording, and one semantic sweep read against DAY101-125 and DAY151-175.
- 1697 candidate pairs were read by an inspector under a strict rule; 367 were judged similar. The near-copies were rewritten. The others share only a subject or a standard question format with another test; at the owner's wish they were kept to save effort and are listed in `evidence/similar-items-kept.csv`.
- Final sweep: one semantic sweep; no further sweep was run after the final rewrites, to save effort. They passed the text, choice, template and equation checks.
- Not compared: DAY176 and higher, and any unpublished work of other sessions. Global uniqueness is therefore **not** certified; `fingerprints.jsonl` is meant for the combined check.

## Source

- Base: main at 3795ae93cfc74377cfd748b7561434b93d70bdfd. Local branch claude/nifty-wright-3c3b02 at 50ed163db4c13a68a0fb337a1c42891ca261a261. Nothing was pushed, merged, uploaded or imported.

## Tests

| DAY | state | green | yellow | red | changed |
|---|---|---:|---:|---:|---:|
| DAY126 | import ready | 98 | 0 | 0 | 1 |
| DAY127 | import ready | 98 | 0 | 0 | 0 |
| DAY128 | import ready | 98 | 0 | 0 | 0 |
| DAY129 | import ready | 98 | 0 | 0 | 1 |
| DAY130 | import ready | 98 | 0 | 0 | 1 |
| DAY131 | import ready | 98 | 0 | 0 | 1 |
| DAY132 | import ready | 98 | 0 | 0 | 1 |
| DAY133 | import ready | 98 | 0 | 0 | 1 |
| DAY134 | import ready | 98 | 0 | 0 | 2 |
| DAY135 | import ready | 98 | 0 | 0 | 0 |
| DAY136 | import ready | 98 | 0 | 0 | 2 |
| DAY137 | import ready | 98 | 0 | 0 | 1 |
| DAY138 | import ready | 98 | 0 | 0 | 3 |
| DAY139 | import ready | 98 | 0 | 0 | 2 |
| DAY140 | import ready | 98 | 0 | 0 | 1 |
| DAY141 | import ready | 98 | 0 | 0 | 1 |
| DAY142 | import ready | 98 | 0 | 0 | 3 |
| DAY143 | import ready | 98 | 0 | 0 | 4 |
| DAY144 | import ready | 98 | 0 | 0 | 2 |
| DAY145 | import ready | 98 | 0 | 0 | 3 |
| DAY146 | import ready | 98 | 0 | 0 | 3 |
| DAY147 | import ready | 97 | 1 | 0 | 2 |
| DAY148 | import ready | 98 | 0 | 0 | 0 |
| DAY149 | import ready | 98 | 0 | 0 | 3 |
| DAY150 | import ready | 98 | 0 | 0 | 2 |

## Contents

- `import-ready/DAYxxx/`: questions.jsonl, original.jsonl (first authored wording), audit.csv, overlap.csv, report.md, preview.html
- `import-ready/figures/`: the PNG files the records reference as `mb/<name>`; copy beside the DAY folders at the repository root
- `unresolved/`: tests with open checks, if any
- `evidence/`: per-test solver, explanation, adjudication and computation outputs of every round, SVG and data specs, check logs, tools and prompts, seeds, manifest, revisions, similarity decisions
- `fingerprints.jsonl`, `progress.md`, `SHA256SUMS`
