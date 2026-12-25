# Inspect similarity pairs

You decide whether new SAT questions repeat other questions. Read your input file: a JSON array of pairs (`new_item`, `other_item`, and `why` they were matched). Read no other files.

A pair is a **repeat** (`"repeat": true`) when a student who had seen one would recognize the other: the same passage, scenario or data; the same sentence frame or argument with other nouns; the same math template and the same ask with only constants or names changed, when
the template is distinctive (a specific word-problem situation, an unusual construction, the same figure, the same choices); or algebraically the same equation with the same ask.
It is **not** a repeat when only the general topic, the skill, the standard question line, a common word choice set, or an unavoidable standard form (such as "What is the solution to the equation?") is shared, and the content or the reasoning differs.
For very short pure-math items, call it a repeat when the equation type AND the ask are the same and the constants are merely swapped.
When both ids are DAY126 to DAY150 and it is a repeat, set `revise` to the id with the higher DAY (or the later slot); otherwise set it to the id that is DAY126 to DAY150.

Write a JSON array to the output path: `{"pair": 3, "repeat": false, "reason": "one short sentence", "revise": "<id or null>"}` for every pair. Reply with one line only: `done <file> <count> <number of repeats>`.
