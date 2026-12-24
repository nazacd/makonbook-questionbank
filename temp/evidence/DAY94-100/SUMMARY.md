# DAY94 to DAY100: summary

Seven tests of 98 questions, 686 in total: 378 Reading and Writing and 308 Math. All numbers below are counted from the packages by `tools/summary94.py`.

| DAY | PDF ID | Extracted | Missing | Duplicates | AI replacements | Corrected keys | Figures redrawn | Green | Bulk-ready yellow | Red | Verification status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DAY94 | 621555 | 96 | 2 | 15 | 17 | 0 | 4 | 75 | 23 | 0 | all offline checks passed |
| DAY95 | 621564 | 98 | 0 | 32 | 32 | 2 | 10 | 59 | 39 | 0 | all offline checks passed |
| DAY96 | 621546 | 97 | 1 | 35 | 36 | 2 | 14 | 43 | 55 | 0 | all offline checks passed |
| DAY97 | 621551 | 96 | 2 | 18 | 21 | 0 | 11 | 69 | 29 | 0 | all offline checks passed |
| DAY98 | 621502 | 96 | 2 | 42 | 47 | 0 | 6 | 28 | 70 | 0 | all offline checks passed |
| DAY99 | 621563 | 97 | 1 | 42 | 43 | 0 | 4 | 52 | 46 | 0 | all offline checks passed |
| DAY100 | 621540 | 96 | 2 | 47 | 49 | 3 | 8 | 44 | 54 | 0 | all offline checks passed |
| Total | | **676** | **10** | **231** | **245** | **7** | **57** | **370** | **316** | **0** | |

AI replacements = duplicates + questions missing from the PDF + questions too damaged to restore (DAY97: 1, DAY98: 3).

## Where the answers come from

| DAY | Printed key | Partner key confirmed | Partner key corrected | AI-derived answer to a partner question | AI-written question |
|---|---|---|---|---|---|
| DAY94 | none | 0 | 0 | 81 | 17 |
| DAY95 | Reading and Writing only | 29 | 2 | 35 | 32 |
| DAY96 | Reading and Writing only | 22 | 2 | 38 | 36 |
| DAY97 | none | 0 | 0 | 77 | 21 |
| DAY98 | none | 0 | 0 | 51 | 47 |
| DAY99 | Reading and Writing only | 17 | 0 | 38 | 43 |
| DAY100 | Reading and Writing and Math | 46 | 3 | 0 | 49 |
| Total | | 114 | 7 | 320 | 245 |

Every question was solved twice without the key, its explanation was checked, and disputed, damaged or changed questions were judged again. "AI-derived" answers were never confirmed by the partner; the packages say so per question.

## Source decisions

| PDF | Role | Used for | Why |
|---|---|---|---|
| 621502 | primary DAY94 | DAY98 | Primary of DAY94, first set aside there because 52 of 97 screens strongly match existing questions (26 of them DAY92, 10 DAY93); reserve 621555 took DAY94. Later used for DAY98, because 621528 turned out to repeat DAY37 almost completely and 621502 was the PDF with the most new questions left. |
| 621564 | primary DAY95 | DAY95 | Primary source used as planned. |
| 621546 | primary DAY96 | DAY96 | Primary source used as planned. |
| 621551 | primary DAY97 | DAY97 | Primary source used as planned. |
| 621528 | primary DAY98 | none | Rejected as primary of DAY98 after full transcription and solving: all 97 questions it contains (one slot is missing) repeat an existing question (92 matched automatically, 5 on reading), most of them the same slot of DAY37. The early OCR screen missed this (poor OCR). See rejected-621528/. Replaced by 621502. |
| 621563 | primary DAY99 | DAY99 | Primary source used as planned. |
| 621562 | primary DAY100 | none | Rejected as primary of DAY100: 91 of 97 screens strongly match existing questions, 83 of them DAY25. Replaced by reserve 621540. |
| 621555 | reserve | DAY94 | First reserve in the given order, used for DAY94 because 621502 is largely a repeat. |
| 621540 | reserve | DAY100 | Second reserve in the given order, used for DAY100 because 621562 is largely a repeat. It overlaps DAY51/DAY52 too, but many matches are the same problem type with other numbers; every slot was checked and confirmed duplicates were replaced. |
| 621535 | reserve | none | Reserve not used. 78 of 99 screens match existing questions, mostly the same slots of DAY49/DAY48 word for word. When DAY98 needed another source, 621502 had more new questions. |

## Duplicate check

Compared with every live question (DAY1-62 baseline: 6,076; DAY63-93: 3,038; the seven new tests; 9,800 in all) and 1,456 older originals that had already been replaced. The comparison used shared word sequences, answers and choices, and, for Math, equal numbers; doubtful pairs were read. An independent audit then rejected 12 more pairs that differed only in their numbers; those 12 were replaced in the final quality pass (`final-qa/`). Other questions of a familiar type with other numbers remain and are listed in `final-qa/remaining-candidates.csv`. After the last test all seven final texts were compared again with everything (`tools/final94.py`, output in `verification.log`).

## Branches read

All at the last fetch; none is changed except `main` and the working branch.

| Branch | Commit | Date | Highest DAY in temp/ |
|---|---|---|---|
| origin/claude/affectionate-einstein-ij9smq | bfed3d4d0f | 2026-10-20 | none |
| origin/claude/affectionate-lovelace-5prrvd | 1ff0cdf90a | 2026-10-20 | none |
| origin/claude/amazing-archimedes-6godo0 | 3afb5dd73f | 2026-10-20 | none |
| origin/claude/beautiful-cannon-33v9uj | 94b5723892 | 2026-10-20 | none |
| origin/claude/blissful-franklin-3qmwzd | d770e44d64 | 2026-10-20 | none |
| origin/claude/bold-goldberg-sf18sd | 8fc49aaaae | 2026-10-20 | none |
| origin/claude/dazzling-feynman-1lwzkh | fcf82a8a28 | 2026-12-24 | DAY100 |
| origin/claude/fervent-noether-gd48as | c1d85f615f | 2026-10-20 | none |
| origin/claude/festive-sagan-92czem | 5f30d88667 | 2026-10-20 | none |
| origin/claude/intelligent-rubin-sqxaor | ab2ab16297 | 2026-10-16 | none |
| origin/claude/lucid-tesla-mq2y1p | 661c90953a | 2026-10-20 | none |
| origin/claude/peaceful-keller-4bafig | 730f9a50be | 2026-10-20 | none |
| origin/claude/sleepy-ramanujan-yc2m44 | e5239af7b5 | 2026-10-22 | none |
| origin/claude/tender-bohr-yaaklp | ca274aa353 | 2026-10-20 | none |
| origin/claude/tender-ramanujan-xabxtq | f3e4963ad0 | 2026-12-24 | DAY70 |
| origin/claude/vocab-pictures-batch-50-1wfcsn | 1ecd4739af | 2026-10-22 | none |
| origin/day1-run2 | 821f2e6bdd | 2026-10-15 | none |
| origin/main | fcf82a8a28 (this task started at ade92db038) | 2026-12-24 | DAY100 |

## Not done

- The offline import test (`TestPartnerOffline`) of makonbook-api passed for all seven tests (`final-qa/importer-results.log`). Nothing has been imported or published.
- The figure PNGs are in `temp/figures/` and are not uploaded to R2.
- Each `report.md` lists the damaged source pages and what was reconstructed.
