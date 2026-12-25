"""planslots.py : slot files for the seed planners (work/plan/<name>.json)."""
from common import *
G={'wic':['Words in Context'],'tsp':['Text Structure and Purpose'],'cross-cid':['Cross-Text Connections','Central Ideas and Details'],'coe-text':['Command of Evidence (Textual)'],'coe-quant':['Command of Evidence (Quantitative)'],
'inference':['Inferences'],'boundaries':['Boundaries'],'form':['Form, Structure, and Sense'],'transitions':['Transitions'],'synthesis':['Rhetorical Synthesis'],
'lin1':['Linear equations in one variable'],'linfun':['Linear functions'],'lin2sys':['Linear equations in two variables','Systems of two linear equations in two variables'],
'ineq-ratio-pct':['Linear inequalities in one or two variables','Ratios, rates, proportional relationships, and units','Percentages'],'nonlinfun':['Nonlinear functions'],'nonlineq':['Nonlinear equations in one variable and systems of equations in two variables'],
'equiv':['Equivalent expressions'],'area-lines':['Area and volume','Lines, angles, and triangles'],'trig-circles':['Right triangles and trigonometry','Circles'],
'data':['Two-variable data: models and scatterplots','One-variable data: distributions and measures of center and spread','Probability and conditional probability','Inference from sample statistics and margin of error','Evaluating statistical claims: observational studies and experiments']}
if __name__=='__main__':
    m=rj(EV/'manifest.json');n=0
    for g,sk in G.items():
        S=[dict(id=k,skill=s['skill'],difficulty=s['difficulty'],type=s['type'],visual=s['visual'],territory=s['territory']) for k,s in m.items() if s['skill'] in sk];n+=len(S);(WK/'plan').mkdir(exist_ok=True)
        (WK/'plan'/f'{g}.json').write_text('[\n'+',\n'.join(json.dumps(x) for x in S)+'\n]\n');print(g,len(S))
    assert n==2450
