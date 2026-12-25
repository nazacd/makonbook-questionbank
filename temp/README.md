> **Moved:** the finished tests DAY63 to DAY100 and their figures are now in the repository root
> (`DAY63/` … `DAY100/`, `figures/`). The scripts here expect them inside `temp/`, so to run one
> again, first link them back: `for d in ../DAY{63..100} ../figures; do ln -s $d .; done`

# Claude Code cloud · three parallel assignments

Open https://claude.ai/code in each account, select nazacd/makonbook-questionbank and start from main. Each worker should have repository access and permission to create a branch. No SSH key or VPS environment variable is needed. Paste only the matching prompt.

## Asadbek · DAY63–DAY70

You are Asadbek’s worker for DAY63–DAY70 in nazacd/makonbook-questionbank. Read temp/Asadbek.md and temp/PROCESS.md. Start now with DAY63 and work through DAY70 in order, independently of the other workers. Use the supplied PDFs, DAY1–DAY62 baseline and earlier completed tests in your range. Extract 98 items per test, independently verify answers, replace confirmed duplicates, redraw every figure and validate bulk eligibility for all yellow flags. Keep evidence and report gaps honestly. Commit each checked DAY to your own session branch and open one draft PR. Never merge, access the VPS or modify other ranges.

## Ulugbek · DAY71–DAY78

You are Ulugbek’s worker for DAY71–DAY78 in nazacd/makonbook-questionbank. Read temp/Ulugbek.md and temp/PROCESS.md. Start now with DAY71 and work through DAY78 in order, independently of the other workers. Use the supplied PDFs, DAY1–DAY62 baseline and earlier completed tests in your range. Extract 98 items per test, independently verify answers, replace confirmed duplicates, redraw every figure and validate bulk eligibility for all yellow flags. Keep evidence and report gaps honestly. Commit each checked DAY to your own session branch and open one draft PR. Never merge, access the VPS or modify other ranges.

## Mirakhmad · DAY79–DAY85

You are Mirakhmad’s worker for DAY79–DAY85 in nazacd/makonbook-questionbank. Read temp/Mirakhmad.md and temp/PROCESS.md. Start now with DAY79 and work through DAY85 in order, independently of the other workers. Use the supplied PDFs, DAY1–DAY62 baseline and earlier completed tests in your range. Extract 98 items per test, independently verify answers, replace confirmed duplicates, redraw every figure and validate bulk eligibility for all yellow flags. Keep evidence and report gaps honestly. Commit each checked DAY to your own session branch and open one draft PR. Never merge, access the VPS or modify other ranges.

## Integration

After all three PRs are ready, compare all 23 DAYS together following temp/PROCESS.md. The earliest DAY keeps a confirmed duplicate. Recheck the replacement in the later DAY before merging.

## Inventory

The 78 PDFs in pdfs/ are named by source ID. catalog.csv maps them to the original file names. DAY61 and DAY62 are included in baseline.jsonl alongside DAY1–DAY60. There are 23 assigned full candidates and 53 unassigned files. The files and repository history are public.
