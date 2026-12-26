"""style.py DAY.. : batch-level habits: repeated openings, longest-key rate, transition and stem spread"""
from common import *;import screen,lint
from collections import Counter
D={k:v for k,v in screen.drafts().items() if not sys.argv[1:] or k.split('/')[0] in sys.argv[1:]};M=lint.MAN
E={k:v for k,v in D.items() if 'english' in k}
op=Counter(' '.join(re.sub(r'^[\s\S]*?\n\n(?=\w)','',screen.IMG.sub('',v['passage'])).split()[:4]) if '|--' in v['passage'] else ' '.join(v['passage'].split()[:4]) for k,v in E.items() if M[k]['skill']!='Rhetorical Synthesis')
print('openings',op.most_common(14));print('hypothetical/fictional/imagine',{w:sum(w in v['passage'].lower() for v in E.values()) for w in('hypothetical','fictional','imagine','suppose','class','survey')},'of',len(E))
C=[v for k,v in E.items() if M[k]['skill'] not in('Boundaries','Form, Structure, and Sense','Words in Context','Transitions')]
print('key longest',round(sum(max(v['choices'],key=lambda c:len(v['choices'][c]))==v['key'] for v in C)/len(C),2),'shortest',round(sum(min(v['choices'],key=lambda c:len(v['choices'][c]))==v['key'] for v in C)/len(C),2))
print('transitions',Counter(v['choices'][v['key']].strip(' ,').lower() for k,v in E.items() if M[k]['skill']=='Transitions').most_common(12))
print('wic answers repeated',[x for x in Counter(v['choices'][v['key']].lower() for k,v in E.items() if M[k]['skill']=='Words in Context').most_common(6) if x[1]>1])
