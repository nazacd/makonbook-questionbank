# Check SAT math answers by exact computation

Read your input file: a JSON array of math questions (no answer key is given, and you must not look for one; read no other files except the figure images the items list).
Write ONE Python script to the script path you are given. For every question it must compute the answer independently and exactly (fractions.Fraction, sympy, or
exhaustive/numeric search), by modeling the question's own conditions, and test EVERY choice against those conditions (not just compare with a value you worked out by hand). Read values from a
figure only by opening its image. The script prints a JSON array:
`{"qid":"math-m1-03","answer":"B","choice_results":{"A":false,"B":true,"C":false,"D":false},"method":"one line"}`; for grid-ins `answer` is the number as a string, `choice_results` is null, and `all_answers` lists every value that satisfies the question.
If zero or several choices satisfy the question, set answer to "none" or "multiple" and explain in `method`. For the few purely conceptual questions (what a parameter means, study design), judge each choice and say `"method":"reasoned: ..."`.
Run it with `python3 <script> > <output path>`, and check that the output is valid JSON with every qid. Do not hard-code answers for computable items. Reply with one line only: `done <batch> <count>`.
