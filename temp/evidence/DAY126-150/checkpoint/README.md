# Unfinished checkpoint: not import-ready

`work-state.tar.gz` is the working state of the DAY126 to DAY150 batch (`tar xzf` it at the repository root; it restores `work/`).

- DAY126 to DAY141: written and reviewed. The last rewritten items in DAY132, 135 and 137 to 141 still need the critic and similarity re-check, and these days still have to be merged and packaged.
- DAY142 to DAY150: written drafts whose review is not complete. Do not import.
- `DAY126/` to `DAY131/` at the root are not final packages: run `finalize.py package` again (DAY126 has an empty `overlap.csv`; DAY127 to DAY131 have no audit, report or preview, and their figures are only in the archive).

After unpacking, rebuild the corpus with `python3 ../tools/corpus.py build`, then see `../PROGRESS.json` (refresh it with `../tools/progress.py`).

**Superseded:** the batch was finished afterwards. The final tests are the root folders DAY126 to DAY150; tools, evidence and the batch report are in `temp/evidence/DAY126-150/finish/`. This archive is kept as the starting state only.
