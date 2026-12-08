# DAY35 AI review

Test ids DAY35: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 44 | 9 | 1 | 54 |
| Math | 43 | 1 | 0 | 44 |
| **Total** | **87** | **10** | **1** | **98** |

Verdicts: key_correct 97, broken 1. Adjudicated: 23.

## Red: a teacher decides before publishing

- **R&W M1 #26 (csv 1935)**: broken. Broken: the attached image is the Boym notes from a different question, so the Basquiat sentences are missing (C is only inferable from the choices); the duplicate content-level missing_info issue was dropped as redundant with the blocking one.

## Yellow

- solver medium: 7
- solver disagrees with the key: 2
- content: typo: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 0, with the final key on 0; confidence high 96, medium 2, low 0.
- solve_b (sonnet): disagrees with the bank key on 2, with the final key on 2; confidence high 91, medium 7, low 0.
- Both disagree with the bank key: 0.
- The two solvers disagree with each other: 2.

## Transcription

- Confidence: high 97, medium 0, low 1.
- Question and choice images: 132; kept as figures 9 (graph 4, geometry 3, scatterplot 1, chart 1), the rest turned into text.
- Upscaled for the models: 126.

## Explanations

- Bank explanation: usable 52, minor_issue 29, wrong 12, mismatch 1, missing 4.
- Final: drafted 58, kept from the bank 40.

## Usage

Not logged.

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M2 #20 (csv 1600)** (yellow, no change, high): No change needed: the stem matches the screenshot and the key 155 is verified.
- **R&W M1 #5 (csv 1914)** (yellow, no change, high): No change needed: the text is complete, the choices are clean, and B is the only correct purpose.
- **R&W M1 #19 (csv 1928)** (yellow, corrected, high): Removed the stray period after the blank so each choice supplies the only punctuation there.
- **R&W M1 #21 (csv 1930)** (yellow, corrected, high): Italicized the sculpture title *knotty stilts* (the artist styles it in lowercase); the key A is unchanged.
- **R&W M1 #26 (csv 1935)** (red, restored, invented, corrected, high): Replaced the wrong (Boym) image with the Basquiat notes, rebuilt from the facts stated in the choices; choice B now uses a note fact (completion order) instead of an unstated size comparison, and the titles are italicized.
- **R&W M2 #11 (csv 1947)** (yellow, corrected, high): Restored the missing article 'A' at the start of all four choices.
- **R&W M2 #14 (csv 1950)** (yellow, corrected, high): Lowercased the choices and dropped their final periods, since each completes the sentence that already ends with a period after the blank.
- **R&W M2 #15 (csv 1951)** (yellow, corrected, high): Lowercased the choices and dropped their final periods, since each completes the sentence that already ends with a period after the blank.
- **R&W M2 #21 (csv 1957)** (yellow, corrected, high): Removed the period after the blank, because every choice already ends the sentence with a period.
- **R&W M2 #24 (csv 1960)** (yellow, no change, high): No change needed: the passage and choices are complete and clear, and the key is right.
- **R&W M2 #25 (csv 1961)** (yellow, no change, high): No change needed: the question is clear and the key is right; the explanation already gives the conclusion reading of "then."
