"""Location-fit QA: run BEFORE rendering.  python3 locqa.py day16.json [plan.json] [--lines <dayDir>/data/lines.json]
(--lines also runs mkplaces.py: narration words vs scene backgrounds)
Rules (generic):
 1. A seated king/ruler (char pharaoh/abimelech with sit) must be in bg 'throne' with a throne prop.
 2. Anyone lying (|rot|>=1) or sitting-sick in a bed must be in bg 'chamber' with a bed or coffin prop.
 3. Old/sick/dying characters (plan 'indoor' list) may not be in outdoor bgs (camp/field/wild/gate/night/mountain).
 4. Plan file (optional): {"scenes":[{"from":t0,"to":t1,"bg":["throne"],"why":"Pharaoh's court"}]} - every scene overlapping must use one of the listed bgs.
Prints FAIL lines; exit 1 if any."""
import json,sys
OUT={'camp','desert','field','wild','gate','night','mountain'}
args=[a for a in sys.argv[1:] if not a.startswith('--')];LINES=sys.argv[sys.argv.index('--lines')+1] if '--lines' in sys.argv else None
if LINES:args=[a for a in args if a!=LINES]
d=json.load(open(args[0]))['scenes'];plan=json.load(open(args[1])) if len(args)>1 else {}
bad=[]
def kf(v):
    return v[-1][1] if isinstance(v,list) and v and isinstance(v[0],list) else v
for i,s in enumerate(d):
    if s.get('card'):continue
    bg=s.get('bg');pt={p['t'] for p in s.get('props',[])};t=round(s['t0'],1)
    for a in s.get('actors',[]):
        ch=a['char'];sit=a.get('sit');rot=a.get('rot');mx=0
        if isinstance(rot,list):mx=max(abs(r[1]) for r in rot)
        elif rot:mx=abs(rot)
        if ch in('pharaoh','abimelech') and sit and (bg!='throne' or 'throne' not in pt):bad.append(f'scene {i} t={t}: {ch} seated but bg={bg} props={sorted(pt)} (needs bg throne + throne prop)')
        if mx>=1 and not a.get('slain') and not(bg=='chamber' and (pt&{'bed','coffin'})):bad.append(f'scene {i} t={t}: {ch} lying down but bg={bg} props={sorted(pt)} (needs chamber + bed/coffin)')
        if ch in plan.get('indoor',[]) and bg in OUT:bad.append(f'scene {i} t={t}: {ch} is old/sick/dying but bg={bg} is outdoors')
for r in plan.get('scenes',[]):
    for i,s in enumerate(d):
        if s.get('card'):continue
        if s['t0']<r['to']-.15 and s['t0']+s['dur']>r['from']+.15 and s.get('bg') not in r['bg']:bad.append(f"scene {i} t={round(s['t0'],1)}: bg={s.get('bg')} but plan says {r['bg']} ({r.get('why','')})")
print('\n'.join('FAIL '+b for b in bad) or 'location QA: all scenes fit')
if LINES:
    import mkplaces;bad+=['text']*mkplaces.run(LINES,args[0])
sys.exit(1 if bad else 0)
