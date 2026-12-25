# Semantic sweep over a whole batch

Read your digest file completely, in parts (all lines; it is long). Each line is one finished question: `<day>/<slot> [skill] beginning of the text => beginning of the correct answer`. Judge by meaning, reading the list yourself, not only by string matching.
Find every pair of lines that a student who takes many of these tests could recognize as the same question or the same passage content: same concrete subject with the same core facts or the same argument; same story situation; for math, the same distinctive situation or the same
construction with the same kind of ask, only constants or names changed (e.g. two items that give two of three angles around a point and ask for the third; two scatterplots asking for the same reading; two "find the constant so that the system has no solution" items built the same way).
Do not list pairs that share only a broad field, a skill or a standard question line. For very common short algebra forms, list only pairs whose equation form AND ask are the same.
Lines of days 126-150 are the batch under review. Lines of days 101-125 or 151-175 belong to finished batches: list a pair only if at least one line has a day from 126 to 150, unless you are told more below.
Write a JSON array to the output path: `["<day>/<slot>", "<day>/<slot>", "few words why"]` per pair, ids exactly as printed, the line of days 126-150 first. Reply with one line: the number of pairs.
