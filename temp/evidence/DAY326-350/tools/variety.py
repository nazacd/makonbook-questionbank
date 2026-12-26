"""variety.py : script-made variety, no agent needed. Every Reading and Writing slot gets an angle (no area+angle pair twice in a batch) and words to avoid;
every Math slot gets a recipe (what is asked), numbers to build around, and context or not. Run by blueprint through setup.sh."""
import random;from collections import Counter,defaultdict
from common import *
R=random.Random('variety-'+DAYS[0])
ANG="a common mistake about it|how it is repaired|two methods compared|its cost or effort|how beginners learn it|a rule and its exception|how it changed over time|a surprising use|what happens when conditions change|how it is measured or counted|who decides, and how|a small detail that matters|a trade-off|how it is stored or carried|its sound, smell or feel|a problem and a partial solution|how it is described to outsiders|a test someone could make|why people disagree about it|what is left unsaid or unknown|its timing or season|how two parts work together|an unexpected cause|a habit around it|waste, reuse or leftovers|its size or scale|safety and risk|how it spreads or travels|a name and what it hides|the last step of the process".split('|')
LIT="an ordinary object that changes the mood|someone waits|a small lie or omission|advice that is not followed|a return after a long time|someone is better than expected|a disagreement without anger|a gift that is not wanted|a job done for the first time|something noticed too late|pride and its cost|an apology in actions|a plan that changes|two people remember differently|courage in a small thing".split('|')
RX={'Linear equations in one variable':'solve, then give the value of another expression|find the constant that gives no or infinitely many solutions|set up from two equal totals|work backwards from a final amount|unknown on both sides in a situation|fraction of a whole with a remainder|spot which equation models the situation|a sum of consecutive or evenly spaced numbers',
'Linear functions':'interpret the slope|interpret the intercept or a value|build the function from two data points|table with a missing value|find the input for a given output|compare two functions|a shifted or scaled input|graph to equation|domain or range in context|units changed inside the function',
'Linear equations in two variables':'interpret one term|intercept meaning|point with an unknown coordinate|parallel or perpendicular line|trade-off between the two variables|equation from a description|combine two rates into one total|graph to equation in standard form',
'Systems of two linear equations in two variables':'value of a combination without solving for each|constant for no or infinitely many solutions|two totals in a situation|read the solution from a graph and interpret it|check which pair satisfies both|before and after a change|one equation in words, one given',
'Linear inequalities in one or two variables':'greatest or least whole number|which point satisfies a system|region on a graph|model with two limits|interpret a boundary value|table whose rows all satisfy it',
'Nonlinear functions':'interpret a constant of an exponential model|time or input when a value is reached|vertex and its meaning|zeros from factored form|value at a shifted input|compare growth over different periods|table to function|graph feature to equation|equal outputs at two inputs|effect of changing a parameter|rational or root function value|build from two points',
'Nonlinear equations in one variable and systems of equations in two variables':'sum or product of solutions|discriminant with a constant|root equation with an extraneous solution|rational equation|line and curve intersection|solve a formula for a variable|absolute value equation|equal bases|positive solution in a situation',
'Equivalent expressions':'factor completely|find an unknown coefficient|combine rational expressions|rational exponents|rewrite to show a feature|expand and collect|difference of squares in disguise|common factor of a longer expression',
'Area and volume':'missing dimension|scale factor effect|composite shape|remaining part after removal|density or filling time|surface area versus volume|compare two solids',
'Lines, angles, and triangles':'angles written with a variable|similar triangles, missing side|exterior angle|parallel lines with two steps|isosceles triangle|what must be true|polygon angles',
'Right triangles and trigonometry':'side from a ratio|ratio from two sides|cofunction relation|special triangle|two triangles that share a side|height or distance situation|area through a ratio',
'Circles':'center and radius from general form|arc length|sector area|central and inscribed angle|tangent line|point on, inside or outside|radians',
'Ratios, rates, proportional relationships, and units':'two-step unit conversion|squared units|combined ratios|speed with a stop|scale drawing|density',
'Percentages':'percent change backwards|two changes in a row|percent of a percent|percent greater than|part of a group within a group',
'One-variable data: distributions and measures of center and spread':'effect of adding or removing a value|compare spread without computing|missing value from a mean|median from a frequency table|combined mean',
'Two-variable data: models and scatterplots':'prediction from the line|actual minus predicted|meaning of the slope|points above or below the line|which model fits',
'Probability and conditional probability':'conditional from a table|complement|find a missing count|two groups compared',
'Inference from sample statistics and margin of error':'plausible range|estimate a count|which group the result covers|effect of sample size',
'Evaluating statistical claims: observational studies and experiments':'what random assignment allows|what random selection allows'}
def main():
    m=rj(EV/'manifest.json');used=set();deck=defaultdict(list)
    from sklearn.feature_extraction.text import TfidfVectorizer
    import screen
    old=[(r['id'],screen.body(r)) for r in rows(WK/'corpus.jsonl') if 'english' in r['id'] and int(re.match(r'DAY(\d+)',r['id'])[1])>100]
    V=TfidfVectorizer(stop_words='english',max_df=.01,min_df=1,token_pattern=r'[a-z]{4,}');X=V.fit_transform([t for _,t in old]) if old else None;F=V.get_feature_names_out() if old else []
    GEN=set('titled bars chart graph axis vertical horizontal hypothetical fictional'.split());av={}
    def avoid(t):
        if t in av or not old: return av.get(t,[])
        ws=[w[:5] for w in re.findall(r'[a-z]{4,}',t.lower()) if w not in('poem','fiction')];ids=[i for i,(_,b) in enumerate(old) if any(re.search(r'\b'+w,b) for w in ws)][:400] if ws else []
        c=Counter()
        for i in ids:
            r=X.getrow(i)
            for s,j in sorted(zip(r.data,r.indices),reverse=True)[:3]: c[F[j]]+=1
        av[t]=[w for w,_ in c.most_common(14) if w not in GEN];return av[t]
    for k,s in m.items():
        t=s['territory']
        if 'english' in k:
            for a in R.sample(LIT if re.match('poem|fiction',t) else ANG,15 if re.match('poem|fiction',t) else len(ANG)):
                if (t,a) not in used: break
            used.add((t,a));s['angle']=a;s['avoid']=avoid(t)
        else:
            d=deck[s['skill']]
            if not d: d+=RX[s['skill']].split('|');R.shuffle(d)
            s['recipe']=d.pop();lo,hi={'easy':(3,60),'medium':(4,140),'hard':(3,90)}[s['difficulty']]
            s['numbers']=sorted(R.sample([n for n in range(lo,hi) if n%10],4))
            if t.startswith('pure'): s['territory']='pure mathematics: no context'
    wj(EV/'manifest.json',m);print(len(used),'different area+angle pairs;',sum(bool(s.get('avoid')) for s in m.values()),'slots with words to avoid')
if __name__=='__main__': main()
