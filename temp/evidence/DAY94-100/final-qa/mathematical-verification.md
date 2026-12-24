# Mathematical verification of the 12 replacements

Exact arithmetic with Python fractions and sympy (`scripts/math12.py`). Each choice is tested by itself against the question. Where a choice is a sentence, the quantity it names is computed and compared; the one non-numeric case (DAY99/math-m1-05, choice C) is judged from the rule itself.

## DAY95/math-m1-02 (stored key D)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | 1 | (1-4)^3 = -27 | no |
| B | 3 | (3-4)^3 = -1 | no |
| C | 5 | (5-4)^3 = 1 | no |
| D | 7 | (7-4)^3 = 27 | **yes** |

Exactly one correct choice, equal to the stored key: yes.

## DAY95/math-m1-07 (stored key A)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | The estimated average number of pears each tree will produce in a year if \(n\) additional trees are planted | P(n)/(40+n) = 600 - 8*n | **yes** |
| B | The estimated total number of pears the field will produce in a year if \(n\) additional trees are planted | P(n) = -8*n**2 + 280*n + 24000 | no |
| C | The estimated number of pears the \(n\) additional trees will produce in a year | n(600-8n) = -8*n**2 + 600*n | no |
| D | The estimated decrease in the average number of pears each tree will produce in a year if \(n\) additional trees are planted | 600-(600-8n) = 8n | no |

Exactly one correct choice, equal to the stored key: yes.

## DAY96/math-m1-13 (stored key C)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | The depth of the water in a tank goes down by 3 centimeters each minute, and the two quantities are the time and the depth of the water. | linear, decreasing | no |
| B | The number of seats in each row of a hall is 2 more than in the row in front of it, and the two quantities are the row number and the number of seats in the row. | linear, not decreasing | no |
| C | Each time water passes through a filter, \(\frac{3}{5}\) of the sand in it remains, and the two quantities are the number of passes and the amount of sand remaining. | exponential, ratio 3/5, decreasing | **yes** |
| D | A stone thrown straight up rises and then falls to the ground, and the two quantities are the time and the height of the stone. | neither, not decreasing | no |

Exactly one correct choice, equal to the stored key: yes.

## DAY96/math-m2-04 (stored key A)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | When 8 pumps are running, it takes 30 hours to drain the full reservoir. | curve at 8 pumps: 30 h | **yes** |
| B | When 30 pumps are running, it takes 8 hours to drain the full reservoir. | describes (30, 8), not (8, 30) | no |
| C | Each of the 8 pumps running alone would take 30 hours to drain the full reservoir. | one pump alone: 240 h | no |
| D | Running 8 more pumps reduces the time it takes to drain the full reservoir by 30 hours. | 4 to 12 pumps: 40 h; 8 to 16: 15 h (no constant change) | no |

Exactly one correct choice, equal to the stored key: yes.

## DAY97/math-m2-20 (stored key D)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | 18 | f(11) = 81/2 | no |
| B | 34.5 | f(11) = 81/2 | no |
| C | 36 | f(11) = 81/2 | no |
| D | 40.5 | f(11) = 81/2 | **yes** |

Exactly one correct choice, equal to the stored key: yes.

## DAY98/math-m1-15 (stored key A)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | 41% | in 37-43: True; in 40-52: True | **yes** |
| B | 44% | in 37-43: False; in 40-52: True | no |
| C | 46% | in 37-43: False; in 40-52: True | no |
| D | 50% | in 37-43: False; in 40-52: True | no |

Exactly one correct choice, equal to the stored key: yes.

## DAY98/math-m2-21 (stored key D)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | 12 | x+y = 108 for every a | no |
| B | 24 | x+y = 108 for every a | no |
| C | 36 | x+y = 108 for every a | no |
| D | 108 | x+y = 108 for every a | **yes** |

Exactly one correct choice, equal to the stored key: yes.

## DAY99/math-m1-05 (stored key A)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | The estimated temperature, in degrees Celsius, inside the furnace 20 minutes after it is switched off | T(20) = 640 | **yes** |
| B | The estimated temperature, in degrees Celsius, inside the furnace at the moment it is switched off | the rule would give 710 (outside the domain) | no |
| C | The estimated decrease, in degrees Celsius, in the temperature inside the furnace during the first 20 minutes after it is switched off | 640 is a value of T, and the rule gives no drop before m = 20 | no |
| D | The estimated temperature, in degrees Celsius, inside the furnace 120 minutes after it is switched off | T(120) = 290 | no |

Exactly one correct choice, equal to the stored key: yes.

## DAY100/math-m1-19 (stored key A)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | 16.5 | f(0) = 9 + (-3/4)(-10) = 16.5 | **yes** |
| B | 19 | f(0) = 9 + (-3/4)(-10) = 16.5 | no |
| C | 22 | f(0) = 9 + (-3/4)(-10) = 16.5 | no |
| D | 39 | f(0) = 9 + (-3/4)(-10) = 16.5 | no |

Exactly one correct choice, equal to the stored key: yes.

## DAY100/math-m1-21 (stored key D)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | 5 | x = -2, 8; distance 10 | no |
| B | 6 | x = -2, 8; distance 10 | no |
| C | 8 | x = -2, 8; distance 10 | no |
| D | 10 | x = -2, 8; distance 10 | **yes** |

Exactly one correct choice, equal to the stored key: yes.

## DAY100/math-m2-18 (stored key C)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | \(k\) | vertex x = a + k, g = k**3 | no |
| B | \(k^2\) | vertex x = a + k, g = k**3 | no |
| C | \(k^3\) | vertex x = a + k, g = k**3 | **yes** |
| D | \(4k^3\) | vertex x = a + k, g = k**3 | no |

Exactly one correct choice, equal to the stored key: yes.

## DAY100/math-m2-21 (stored key D)

| Choice | Text | Computed | Correct |
|---|---|---|---|
| A | \(-3\) | the lines meet at {(8/9, -7/3)}; needed exactly one point with s = r + 3 | no |
| B | \(-1\) | the lines meet at {(8/7, -11/7)}; needed exactly one point with s = r + 3 | no |
| C | \(\frac{5}{2}\) | the lines meet at {(16/7, 13/7)}; needed exactly one point with s = r + 3 | no |
| D | 4 | the lines meet at {(4, 7)}; needed exactly one point with s = r + 3 | **yes** |

Exactly one correct choice, equal to the stored key: yes.
