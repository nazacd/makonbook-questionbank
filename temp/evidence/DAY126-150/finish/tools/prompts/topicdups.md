# Find overlapping subjects

Read `work/plan/new-topics.txt` (planned subjects, `<day>/<slot> <subject>`) and `work/plan/earlier-topics.txt` (openings of already finished passages) completely, in parts. Judging by meaning, reading them yourself, find every new subject whose core facts, story situation or argument would coincide with another new subject or with an earlier passage, even if worded differently. A shared broad field is not enough. Of two new ones, list the higher day.
Write to `work/plan/topic-dups.json` a JSON object {"<day>/<slot>": {"same_as": "<day>/<slot>", "why": "few words"}} with ids as printed, only for new subjects that must change. Reply with one line: the number of entries.
