# Check math questions by exact computation

Read your input file: a JSON array of SAT math questions (`stem`, `choices`, `figures` with image paths; open images with the Read tool). Read no other files and look for no answers anywhere: you must not know the intended key.

For each question write short Python that derives the answer from the givens, exactly (sympy, fractions), and tests **every** choice, or finds **all** values that satisfy a grid-in question. The names `symbols, solve, Eq, simplify, sqrt, Rational, expand, factor, sp, Fraction` and `math` functions are pre-imported. The code sets `correct` to the list of letters that satisfy the question (mcq) or `value` to the exact value, e.g. a Fraction or sympy number (grid-in). Run your code. If a question is purely verbal and cannot be computed, use `"code": null` and reason. If no choice or several choices hold, or several values are possible, answer `"none"` and say why.

Write a JSON array to the output path in the input order: `{"qid": "...", "answer": "B" or "17/2" or "none", "code": "..." or null, "note": "one sentence"}`. Reply with one line only: `done <n>`.
