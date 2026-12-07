# Draft a must-see manifest from a day's lines+words. Usage: python3 mkneeds.py <datadir> <out.py>
# Review the draft: delete entries that are not literally shown, add missing ones, fix actor keys.
import json,re,sys
from lexicon import *
D=sys.argv[1].rstrip('/')+'/';out=sys.argv[2]
W=json.load(open(D+'words.json'));norm=lambda w:re.sub(r"[^a-z']","",w.lower())
seen={};N=[]
for w in W:
    k=norm(w['w']).replace("'s","");key=(w['line'],k)
    nth=seen.get(key,0);seen[key]=nth+1
    if nth>0:continue
    if k in CHARS:
        sp=CHARS[k];spec=sp if sp.startswith('chars') else '|'.join('char:'+c for c in sp.split('|'))
    elif k in PROPS:spec=PROPS[k]
    elif k in VERBS:spec=VERBS[k]
    else:continue
    N.append((w['line'],k,0,spec))
open(out,'w').write('# AUTO-DRAFT manifest: review before use\nN=[\n'+',\n'.join(repr(n) for n in N)+']\n')
print(len(N),'entries ->',out)
