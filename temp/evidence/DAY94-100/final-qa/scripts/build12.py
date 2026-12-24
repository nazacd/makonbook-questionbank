"""build12.py : the 12 replacement questions (AI-written), with one SVG. Writes work/<DAY>/fixN.json for the normal fix step."""
import json,sys,os
B='\\'
def svg():
  X=lambda x:60+x*22;Y=lambda y:330-y*4.6;L=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 400" width="560" height="400" font-family="Arial, Helvetica, sans-serif">','<rect x="0" y="0" width="560" height="400" fill="#ffffff"/>']
  for x in range(2,21,2): L+=[f'<line x1="{X(x)}" y1="{Y(0)}" x2="{X(x)}" y2="{Y(60)}" stroke="#c4c4c4" stroke-width="1"/>',f'<text x="{X(x)}" y="{Y(0)+20}" font-size="15" text-anchor="middle">{x}</text>']
  for y in range(10,61,10): L+=[f'<line x1="{X(0)}" y1="{Y(y)}" x2="{X(20)}" y2="{Y(y)}" stroke="#c4c4c4" stroke-width="1"/>',f'<text x="{X(0)-8}" y="{Y(y)+5}" font-size="15" text-anchor="end">{y}</text>']
  L+=[f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(20)+14}" y2="{Y(0)}" stroke="#111111" stroke-width="2"/>',f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(0)}" y2="{Y(60)-14}" stroke="#111111" stroke-width="2"/>',
   f'<path d="M {X(20)+22} {Y(0)} l -10 -5 l 0 10 z" fill="#111111"/>',f'<path d="M {X(0)} {Y(60)-22} l -5 10 l 10 0 z" fill="#111111"/>',f'<text x="{X(0)-8}" y="{Y(0)+18}" font-size="15" text-anchor="end">0</text>',
   '<polyline fill="none" stroke="#111111" stroke-width="2.5" points="'+' '.join(f'{X(4+i*.1):.2f},{Y(240/(4+i*.1)):.2f}' for i in range(161))+'"/>',
   f'<circle cx="{X(8)}" cy="{Y(30)}" r="5" fill="#111111"/>',f'<text x="{X(8)+10}" y="{Y(30)-10}" font-size="17">(8, 30)</text>',
   f'<text x="{X(10)}" y="{Y(0)+48}" font-size="16" text-anchor="middle">Number of pumps</text>',f'<text x="20" y="{Y(30)}" font-size="16" text-anchor="middle" transform="rotate(-90 20 {Y(30)})">Time (hours)</text>','</svg>']
  return '\n'.join(L)
ALT='Graph with number of pumps on the horizontal axis, from 0 to 20, and time in hours on the vertical axis, from 0 to 60. A smooth decreasing curve starts at (4, 60), passes through the labeled point (8, 30), and ends at (20, 12).'
Q={
'DAY95/math-m1-02':dict(stem=r'''When each edge of a wooden cube is shortened by 4 centimeters, the result is a smaller cube with a volume of 27 cubic centimeters. The equation \((x - 4)^3 = 27\) represents this situation, where \(x\) is the length, in centimeters, of each edge of the original cube. What is the value of \(x\)?''',c=['1','3','5','7'],k='D',
 e=r'''The volume of a cube is the cube of its edge length, so \(x - 4\) is the edge length of the smaller cube.

Take the cube root of both sides of \((x - 4)^3 = 27\): \(x - 4 = 3\).

Add 4 to both sides: \(x = 7\).

Check: \((7 - 4)^3 = 3^3 = 27\). Choice B, 3, is the edge length of the smaller cube, not of the original cube.

**Answer:** D''',chk='(x-4)^3 at 1, 3, 5, 7 is -27, -1, 1, 27; only 7 works.'),
'DAY95/math-m1-07':dict(stem=r'''A farmer has 40 pear trees in a field and is considering planting more. The function \(P(n) = (40 + n)(600 - 8n)\) estimates the total number of pears the field will produce in a year if the farmer plants \(n\) additional trees, where \(0 \le n \le 30\). In the function, \(40 + n\) represents the total number of trees in the field. Which of the following is the best interpretation of \(600 - 8n\) in this context?''',c=['The estimated average number of pears each tree will produce in a year if \\(n\\) additional trees are planted','The estimated total number of pears the field will produce in a year if \\(n\\) additional trees are planted','The estimated number of pears the \\(n\\) additional trees will produce in a year','The estimated decrease in the average number of pears each tree will produce in a year if \\(n\\) additional trees are planted'],k='A',
 e=r'''The total number of pears equals the number of trees times the average number of pears per tree.

In \(P(n) = (40 + n)(600 - 8n)\), the factor \(40 + n\) is the number of trees. So the other factor, \(600 - 8n\), must be the average number of pears each tree produces.

This fits the context: with no additional trees, each tree produces an average of 600 pears, and the average drops by 8 for each additional tree. The decrease alone is \(8n\), so choice D is not correct. The total, in choice B, is the whole product \(P(n)\).

**Answer:** A''',chk='trees x (pears per tree) = pears; at n = 0 the factor is 600 and P = 24,000 = 40 x 600. The decrease is 8n, the total is P(n), the share of the new trees is n(600 - 8n).'),
'DAY96/math-m1-13':dict(stem='In which of the following situations is the relationship between the two quantities best modeled by a decreasing exponential function?',c=['The depth of the water in a tank goes down by 3 centimeters each minute, and the two quantities are the time and the depth of the water.','The number of seats in each row of a hall is 2 more than in the row in front of it, and the two quantities are the row number and the number of seats in the row.','Each time water passes through a filter, \\(\\frac{3}{5}\\) of the sand in it remains, and the two quantities are the number of passes and the amount of sand remaining.','A stone thrown straight up rises and then falls to the ground, and the two quantities are the time and the height of the stone.'],k='C',
 e=r'''In a decreasing exponential relationship, equal steps in one quantity multiply the other quantity by the same factor between 0 and 1.

With each pass through the filter, the amount of sand is multiplied by \(\frac{3}{5}\). So if the water starts with \(s\) grams of sand, \(s\left(\frac{3}{5}\right)^n\) grams remain after \(n\) passes. This is a decreasing exponential function.

The depth in choice A drops by the same amount each minute, so it is linear. The number of seats in choice B grows by the same amount each row, so it is also linear. The height in choice D goes up and then down, so it is not a decreasing function.

**Answer:** C''',chk='A: constant difference -3 (linear). B: constant difference +2 (linear). C: constant ratio 3/5 (exponential, decreasing). D: rises, then falls (quadratic).'),
'DAY96/math-m2-04':dict(stem='![%s](new:fig1)\n\nSeveral identical pumps are used to drain a reservoir. The graph shows the time, in hours, it takes to drain the full reservoir as a function of the number of pumps running. Which statement is the best interpretation of the point \\((8, 30)\\) in this context?'%ALT,c=['When 8 pumps are running, it takes 30 hours to drain the full reservoir.','When 30 pumps are running, it takes 8 hours to drain the full reservoir.','Each of the 8 pumps running alone would take 30 hours to drain the full reservoir.','Running 8 more pumps reduces the time it takes to drain the full reservoir by 30 hours.'],k='A',fig=1,
 e=r'''The horizontal axis shows the number of pumps, and the vertical axis shows the time, in hours.

So at the point \((8, 30)\), the number of pumps is 8 and the time is 30 hours. When 8 pumps are running, it takes 30 hours to drain the full reservoir.

Choice B switches the two coordinates. In choice C, the 30 hours is the time for 8 pumps working together, not for one pump.

**Answer:** A''',chk='The curve is y = 240/x: 8 pumps, 30 h. B: 30 pumps would need 8 h by the same model, but that is the point (30, 8), not (8, 30). C: one pump alone needs 240 h. D: going from 4 to 12 pumps, for example, saves 40 h, and a point gives no change.'),
'DAY97/math-m2-20':dict(stem=r'''The function \(f\) is defined by \(f(x) = ab^x\), where \(a\) and \(b\) are positive constants. If \(f(2) = 12\) and \(f(8) = 27\), what is the value of \(f(11)\)?''',c=['18','34.5','36','40.5'],k='D',
 e=r'''For \(f(x) = ab^x\), increasing \(x\) by 3 always multiplies the function value by the same factor, \(b^3\).

From \(x = 2\) to \(x = 8\), \(x\) increases by 6, so \(f(8) = f(2) \cdot b^6\). That gives \(b^6 = \frac{27}{12} = \frac{9}{4}\).

Since \(b\) is positive, \(b^3 = \sqrt{\frac{9}{4}} = \frac{3}{2}\).

From \(x = 8\) to \(x = 11\), \(x\) increases by 3, so \(f(11) = f(8) \cdot b^3 = 27 \cdot \frac{3}{2} = 40.5\).

Choice A, 18, is \(f(5)\). Choice B, 34.5, treats \(f\) as linear.

**Answer:** D''',chk='b^6 = 27/12 = 9/4, b^3 = 3/2, f(11) = 27*3/2 = 40.5. 18 = f(5); 34.5 = linear extrapolation; 36 = 27 + (f(8) - f(5)).'),
'DAY98/math-m1-15':dict(stem='A city has 5,000 streetlights. Based on a random sample of 400 of these streetlights, it is estimated that 36% of all the streetlights in the city use LED bulbs, with an associated margin of error of 4%. Based on the estimate and associated margin of error, which of the following is the most plausible value for the total number of streetlights in the city that use LED bulbs?',c=['1,650','2,200','3,200','4,600'],k='A',
 e=r'''The margin of error gives a range of plausible values for the percentage: from \(36\% - 4\% = 32\%\) to \(36\% + 4\% = 40\%\).

Apply these percentages to all 5,000 streetlights: \(0.32(5{,}000) = 1{,}600\) and \(0.40(5{,}000) = 2{,}000\).

So a plausible total is between 1,600 and 2,000. Only 1,650 is in this range.

Choice C, 3,200, is the estimated number of streetlights that do not use LED bulbs.

**Answer:** A''',chk='0.32*5000 = 1600, 0.40*5000 = 2000; of 1650, 2200, 3200, 4600 only 1650 lies between. 2200 = 1800 + 400 (sample size added), 3200 = 64% of 5000, 4600 = 5000 - 400.'),
'DAY98/math-m2-21':dict(stem=r'''\[ax + by = 14\]
\[bx + ay = 22\]

In the given system of equations, \(a\) and \(b\) are constants such that \(a \ne b\) and \(a + b = \frac{1}{3}\). The system has exactly one solution, \((x, y)\). What is the value of \(x + y\)?''',c=['12','24','36','108'],k='D',
 e=r'''Add the two equations: \(ax + bx + by + ay = 14 + 22\).

Group the terms: \((a + b)x + (a + b)y = 36\), so \((a + b)(x + y) = 36\).

Substitute \(a + b = \frac{1}{3}\): \(\frac{1}{3}(x + y) = 36\). Multiply both sides by 3 to get \(x + y = 108\).

Choice C, 36, is the value of \((a + b)(x + y)\), not of \(x + y\). Choice A comes from multiplying 36 by \(\frac{1}{3}\) instead of dividing.

**Answer:** D''',chk='(a+b)(x+y) = 36, so x+y = 108 for every a, b with a+b = 1/3 and a != b. 12 = 36/3; 24 = 3(22-14); 36 = the sum.'),
'DAY99/math-m1-05':dict(stem=r'''\[T(m) = 640 - 3.5(m - 20)\]

The given function \(T\) estimates the temperature, in degrees Celsius, inside a glass furnace \(m\) minutes after the furnace is switched off, where \(20 \le m \le 120\). What is the best interpretation of 640 in this context?''',c=['The estimated temperature, in degrees Celsius, inside the furnace 20 minutes after it is switched off','The estimated temperature, in degrees Celsius, inside the furnace at the moment it is switched off','The estimated decrease, in degrees Celsius, in the temperature inside the furnace during the first 20 minutes after it is switched off','The estimated temperature, in degrees Celsius, inside the furnace 120 minutes after it is switched off'],k='A',
 e=r'''The term \(3.5(m - 20)\) equals 0 when \(m = 20\).

So \(T(20) = 640 - 3.5(0) = 640\). The estimated temperature is 640 degrees Celsius when \(m = 20\), which is 20 minutes after the furnace is switched off.

The value 640 does not belong to \(m = 0\): the function is given only for \(20 \le m \le 120\), and the constant 640 is paired with \(m - 20 = 0\), not with \(m = 0\). At \(m = 120\), the estimate is \(640 - 3.5(100) = 290\) degrees Celsius.

**Answer:** A''',chk='T(20) = 640; T(120) = 290; m = 0 is outside the domain (the rule would give 710 there); 640 is a temperature, not a decrease.'),
'DAY100/math-m1-19':dict(stem=r'''A technician has a reel with 150 meters of cable. The first 6 meters of the cable are damaged and are cut off and thrown away. The technician then uses 0.8 meter of the cable for each sensor she installs. Which function gives the length \(r(n)\), in meters, of the cable remaining on the reel after \(n\) sensors are installed, where \(n \le 180\)?''',c=['\\(r(n) = 144 - 0.8n\\)','\\(r(n) = 156 - 0.8n\\)','\\(r(n) = 150 - 6.8n\\)','\\(r(n) = 144 + 0.8n\\)'],k='A',
 e=r'''The reel starts with 150 meters of cable. After the damaged part is cut off, \(150 - 6 = 144\) meters remain.

Each sensor uses 0.8 meter, so \(n\) sensors use \(0.8n\) meters. Subtract this from 144: \(r(n) = 144 - 0.8n\).

Choice C subtracts 6 meters for every sensor, but the 6 meters are cut off only once.

**Answer:** A''',chk='r(0) = 144, r(1) = 143.2, r(180) = 0. B gives r(0) = 156, C gives r(1) = 143.2 but r(0) = 150 and r(2) = 136.4, D increases.'),
'DAY100/math-m1-21':dict(stem=r'''\[y = (x - 3)^2 + 2\]
\[y = 27\]

In the \(xy\)-plane, the graphs of the given equations intersect at two points. What is the distance between these two points?''',c=['5','6','8','10'],k='D',
 e=r'''At a point of intersection, both equations give the same \(y\), so \((x - 3)^2 + 2 = 27\).

Subtract 2 from both sides: \((x - 3)^2 = 25\). So \(x - 3 = 5\) or \(x - 3 = -5\), which gives \(x = 8\) or \(x = -2\).

The points are \((-2, 27)\) and \((8, 27)\). They have the same \(y\)-coordinate, so the distance between them is \(8 - (-2) = 10\).

Choice A, 5, is the distance from each point to the line \(x = 3\). Choice B, 6, is the sum of the two \(x\)-coordinates.

**Answer:** D''',chk='x = -2 and x = 8, distance 10. 5 = half the distance, 6 = sum of the solutions, 8 = larger solution.'),
'DAY100/math-m2-18':dict(stem=r'''The function \(g\) is defined by \(g(x) = -2(x - a)(x - a - 10)\), where \(a\) is a constant. What is the maximum value of \(g(x)\)?''',c=['5','25','50','200'],k='C',
 e=r'''The factors show that \(g(x) = 0\) when \(x = a\) and when \(x = a + 10\).

The graph of \(g\) is a parabola that opens downward, so the maximum value occurs halfway between the zeros, at \(x = a + 5\).

Substitute \(x = a + 5\): \(g(a + 5) = -2(a + 5 - a)(a + 5 - a - 10) = -2(5)(-5) = 50\).

Choice B, 25, leaves out the factor 2. Choice D, 200, uses the whole distance between the zeros, 10, instead of half of it.

**Answer:** C''',chk='g(a+5) = -2(5)(-5) = 50 for every a. 5 = half the distance between the zeros, 25 = without the factor 2, 200 = 2*10*10.'),
'DAY100/math-m2-21':dict(stem=r'''\[y = 3x - 5\]
\[cx - 2y = 10\]

In the given system of equations, \(c\) is a constant. In the \(xy\)-plane, the graphs of the two equations intersect at a point with an \(x\)-coordinate of 4. What is the value of \(c\)?''',c=[r'\(-1\)','1',r'\(\frac{9}{2}\)','6'],k='D',
 e=r'''The point of intersection is on both graphs. Use the first equation to find its \(y\)-coordinate: \(y = 3(4) - 5 = 7\).

Substitute \(x = 4\) and \(y = 7\) into the second equation: \(4c - 2(7) = 10\).

Add 14 to both sides: \(4c = 24\). Divide both sides by 4: \(c = 6\).

Choice A, \(-1\), comes from subtracting 14 from 10 instead of adding it.

**Answer:** D''',chk='y = 7, 4c - 14 = 10, c = 6. -1: 4c = 10 - 14; 1: y taken as 3(4 - 5) = -3; 9/2: y taken as 4.')}
DISCARDED={'DAY98/math-m1-15':dict(Q['DAY98/math-m1-15'],why='same reasoning as DAY70/math-m2-16: percentage and margin of error turned into a plausible total'),
 'DAY100/math-m1-19':dict(Q['DAY100/math-m1-19'],why='same reasoning as DAY95/math-m2-12: length left after n equal uses')}
Q['DAY98/math-m1-15']=dict(stem=r'''Two random samples were selected from all the households in a town to estimate the percentage of the households that have a rain barrel. Based on sample 1, the percentage is estimated to be 40%, with an associated margin of error of 3%. Based on sample 2, the percentage is estimated to be 46%, with an associated margin of error of 6%. Which of the following is a plausible value for the percentage of all the households in the town that have a rain barrel according to both samples?''',c=['41%','44%','46%','50%'],k='A',
 e=r'''An estimate and its margin of error give a range of plausible values.

Sample 1: from \(40\% - 3\% = 37\%\) to \(40\% + 3\% = 43\%\).

Sample 2: from \(46\% - 6\% = 40\%\) to \(46\% + 6\% = 52\%\).

A value that is plausible according to both samples must be in both ranges, so it must be from 40% to 43%. Only 41% is.

The other choices are in the range of sample 2 but above the range of sample 1.

**Answer:** A''',chk='Ranges 37 to 43 and 40 to 52 share 40 to 43; of 41, 44, 46, 50 only 41 lies in both.')
Q['DAY100/math-m1-19']=dict(stem=r'''For the linear function \(f\), the value of \(f(x)\) increases by 2 each time the value of \(x\) increases by 5. If \(f(0) = 7\), what is the value of \(f(20)\)?''',c=['15','27','47','57'],k='A',
 e=r'''From \(x = 0\) to \(x = 20\), the value of \(x\) increases by 20. That is \(\frac{20}{5} = 4\) increases of 5.

Each increase of 5 in \(x\) raises \(f(x)\) by 2, so \(f(x)\) increases by \(4 \cdot 2 = 8\) in total.

So \(f(20) = 7 + 8 = 15\). In other words, the slope of the graph of \(y = f(x)\) is \(\frac{2}{5}\), and \(f(x) = \frac{2}{5}x + 7\).

Choice C, 47, uses a slope of 2, and choice D, 57, uses \(\frac{5}{2}\) instead of \(\frac{2}{5}\).

**Answer:** A''',chk='f(x) = 2x/5 + 7, f(20) = 15. 27 = 7 + 20 (slope 1), 47 = 7 + 2*20, 57 = 7 + (5/2)*20.')
DISCARDED['DAY100/math-m2-18']=dict(Q['DAY100/math-m2-18'],why='rated medium by the classifier, the slot is hard')
DISCARDED['DAY100/math-m2-21']=dict(Q['DAY100/math-m2-21'],why='rated easy by the classifier, the slot is medium')
Q['DAY100/math-m2-18']=dict(stem=r'''The function \(g\) is defined by \(g(x) = -k(x - a)(x - a - 2k)\), where \(a\) and \(k\) are constants and \(k > 0\). Which expression represents the maximum value of \(g(x)\)?''',c=[r'\(k\)',r'\(k^2\)',r'\(k^3\)',r'\(4k^3\)'],k='C',
 e=r'''The factors show that \(g(x) = 0\) when \(x = a\) and when \(x = a + 2k\).

Since \(-k\) is negative, the graph of \(g\) is a parabola that opens downward. Its maximum occurs halfway between the zeros, at \(x = a + k\).

Substitute \(x = a + k\): \(g(a + k) = -k(a + k - a)(a + k - a - 2k) = -k(k)(-k) = k^3\).

Choice B, \(k^2\), leaves out the factor \(-k\) in front. Choice D, \(4k^3\), uses the whole distance between the zeros, \(2k\), instead of half of it.

**Answer:** C''',chk='g(a+k) = -k(k)(-k) = k^3 for every a. k = half the distance between the zeros, k^2 = without the leading factor, 4k^3 = k(2k)(2k).')
Q['DAY100/math-m2-21']=dict(stem=r'''\[y = 3x - 5\]
\[cx - 2y = 10\]

In the given system of equations, \(c\) is a constant. In the \(xy\)-plane, the graphs of the two equations intersect at the point \((r, s)\), where \(s = r + 3\). What is the value of \(c\)?''',c=[r'\(-1\)','1',r'\(\frac{9}{2}\)','6'],k='D',
 e=r'''The point \((r, s)\) is on the graph of \(y = 3x - 5\), so \(s = 3r - 5\). It is also given that \(s = r + 3\).

Set the two expressions for \(s\) equal: \(3r - 5 = r + 3\). Then \(2r = 8\), so \(r = 4\) and \(s = 4 + 3 = 7\).

The point \((4, 7)\) is also on the graph of \(cx - 2y = 10\), so \(4c - 2(7) = 10\).

Add 14 to both sides: \(4c = 24\). Divide both sides by 4: \(c = 6\).

Choice A, \(-1\), comes from subtracting 14 from 10 instead of adding it.

**Answer:** D''',chk='r = 4, s = 7, 4c - 14 = 10, c = 6. -1: 4c = 10 - 14; 1: s taken as 4 - 7 = -3; 9/2: s taken as 4.')
SECOND=dict(Q['DAY100/math-m1-19'],why='rated easy by the classifier, the slot is medium')
Q['DAY100/math-m1-19']=dict(stem=r'''For the linear function \(f\), the value of \(f(x)\) decreases by 3 each time the value of \(x\) increases by 4. If \(f(10) = 9\), what is the \(y\)-coordinate of the \(y\)-intercept of the graph of \(y = f(x)\) in the \(xy\)-plane?''',c=['16.5','19','22','39'],k='A',
 e=r'''The slope of the graph is the change in \(f(x)\) divided by the change in \(x\): \(\frac{-3}{4} = -0.75\).

The \(y\)-intercept is the point where \(x = 0\). From \(x = 10\) to \(x = 0\), the change in \(x\) is \(-10\), so \(f(x)\) changes by \(-0.75(-10) = 7.5\).

So \(f(0) = 9 + 7.5 = 16.5\).

Choice C, 22, is the \(x\)-coordinate of the \(x\)-intercept. Choice D, 39, uses a slope of \(-3\) instead of \(-\frac{3}{4}\).

**Answer:** A''',chk='f(x) = 16.5 - 0.75x: f(10) = 9, f(0) = 16.5, f(22) = 0. 19 = 9 + 10 (slope -1), 22 = x-intercept, 39 = 9 + 3*10.')
THIRD=dict(Q['DAY100/math-m2-21'],why='broken, found by the adjudicator: c = 6 makes both equations the same line, so the graphs do not meet at one point')
Q['DAY100/math-m2-21']=dict(stem=r'''\[y = 3x - 5\]
\[cx - 2y = 2\]

In the given system of equations, \(c\) is a constant. In the \(xy\)-plane, the graphs of the two equations intersect at exactly one point, \((r, s)\), where \(s = r + 3\). What is the value of \(c\)?''',c=[r'\(-3\)',r'\(-1\)',r'\(\frac{5}{2}\)','4'],k='D',
 e=r'''The point \((r, s)\) is on the graph of \(y = 3x - 5\), so \(s = 3r - 5\). It is also given that \(s = r + 3\).

Set the two expressions for \(s\) equal: \(3r - 5 = r + 3\). Then \(2r = 8\), so \(r = 4\) and \(s = 4 + 3 = 7\).

The point \((4, 7)\) is also on the graph of \(cx - 2y = 2\), so \(4c - 2(7) = 2\).

Add 14 to both sides: \(4c = 16\). Divide both sides by 4: \(c = 4\).

Choice A, \(-3\), comes from subtracting 14 from 2 instead of adding it.

**Answer:** D''',chk='r = 4, s = 7, 4c - 14 = 2, c = 4; then y = 2x - 1 meets y = 3x - 5 only at (4, 7). -3: 4c = 2 - 14; -1: s taken as 4 - 7 = -3; 5/2: s taken as 4.')
PRIOR=dict(l.split()[:2] for l in '''DAY95/math-m1-02 DAY31/math-m1-03
DAY95/math-m1-07 DAY6/math-m1-10
DAY96/math-m1-13 DAY80/math-m1-14
DAY96/math-m2-04 DAY6/math-m1-10
DAY97/math-m2-20 DAY1/math-m2-20
DAY98/math-m1-15 DAY50/math-m1-15
DAY98/math-m2-21 DAY92/math-m2-21
DAY99/math-m1-05 DAY3/math-m2-03
DAY100/math-m1-19 DAY52/math-m1-19
DAY100/math-m1-21 DAY57/math-m1-21
DAY100/math-m2-18 DAY52/math-m2-17
DAY100/math-m2-21 DAY52/math-m2-21'''.split('\n'))
SIM=dict(zip(PRIOR,[93.88,98.45,93.23,98.45,98.58,99.52,98.21,99.45,99.67,96.55,97.90,96.43]))
if __name__=='__main__':
  out={}
  for k,q in Q.items():
    d,i=k.split('/');ch=dict(stem=q['stem'],explanation=q['e'],key=q['k'],**{f'choices.{L}':v for L,v in zip('ABCD',q['c'])})
    out.setdefault(d,[]).append(dict(qid=i,kinds=['invented']+(['redrawn'] if q.get('fig') else []),changes=ch,figures=[dict(name='fig1',kind='graph',alt=ALT,svg=svg())] if q.get('fig') else [],needs_person=None,
      note=f'Replaced: the question was the same as {PRIOR[k]} except for its numbers; the slot now holds a new AI-written question on the same skill.',check=q['chk'],confidence='high'))
  LATE=[('DAY98',4,['math-m1-15']),('DAY100',3,['math-m1-19']),('DAY100',4,['math-m2-18','math-m2-21']),('DAY100',5,['math-m1-19']),('DAY100',6,['math-m2-21'])]   # second versions, in rounds of their own
  if '--late' in sys.argv:
    for d,n,I in LATE:
      if os.path.exists(f'work/{d}/fix{n}.json'): continue
      sf=f'work/{d}/state{n-1}.json';st=json.load(open(sf))
      for i in I: st[i]['fix']['note']=''
      json.dump(st,open(sf,'w'),ensure_ascii=False,indent=1)
      json.dump([x for x in out[d] if x['qid'] in I],open(f'work/{d}/fix{n}.json','w'),ensure_ascii=False,indent=1);print(d,'round',n,I)
    sys.exit()
  for d,v in out.items():
    n=3 if d=='DAY98' else 2;json.dump(v,open(f'work/{d}/fix{n}.json','w'),ensure_ascii=False,indent=1);print(d,'round',n,[x['qid'] for x in v])
