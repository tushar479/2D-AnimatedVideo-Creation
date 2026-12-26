"""Cast QA: checks a day JSON's characters against culture / setting / body rules.
   python3 castqa.py day16.json [--plan cast16.json]
Plan file (optional): {"char":"culture"} overrides; cultures: egyptian, hebrew, other.
FAIL = wrong for the story, WARN = review. Exit 1 on FAIL."""
import json,sys,re
CULT={'egSoldier':'egyptian','egSoldier2':'egyptian','egGuard':'egyptian','egTaskmaster':'egyptian','egOfficial':'egyptian','egMagician':'egyptian','egQueen':'egyptian','egMaid':'egyptian','pharaohN':'egyptian','mosesPrince':'egyptian',
 'hebSlave1':'hebrew','hebSlave2':'hebrew','hebSlave3':'hebrew','hebWorker':'hebrew','hebMother':'hebrew','midwife1':'hebrew','midwife2':'hebrew','moses':'hebrew','mosesOld':'hebrew','aaron':'hebrew','zipporah':'midian','jethro':'midian',
 'childA':'any','childB':'any','girlA':'any','toddler':'any','elderBent':'any','heavyMan':'any','thinMan':'any'}
for k in 'b1 b2 b3 b4 b5 benjamin laban elder elder2 servant servant2 jacob josephK joseph pharaoh isaac rebekah rachel leah esau'.split():CULT.setdefault(k,'any')
for k in 'kidA kidB kidC kidD kidE kidF judah reuben maid'.split():CULT.setdefault(k,'any')
for i in range(120):CULT.setdefault('xa%d'%i,'any')
CULT.setdefault('man','hebrew')
CHILD={'childA','childB','girlA','toddler'}
# which scene bg expects which culture-of-crowd: Egyptian court places must not be filled only by plain hebrew costumes
EGBG={'throne':'egyptian'}
def main():
    d=json.load(open(sys.argv[1]));plan=json.load(open(sys.argv[sys.argv.index('--plan')+1])) if '--plan' in sys.argv else {}
    cult={**CULT,**plan};fails=[];warns=[];used={}
    for i,s in enumerate(d['scenes']):
        acts=s.get('actors',[])
        for a in acts:
            used.setdefault(a['char'],[]).append(i)
        # court scenes: need at least one egyptian-dressed actor besides the king set
        if s.get('bg')=='throne':
            ch=[a['char'] for a in acts]
            if ch and all(cult.get(c)=='hebrew' for c in ch):warns.append(f"scene {i}: throne hall with only Hebrew-dressed cast {ch} (add guards/officials?)")
        # kids must be small
        for a in acts:
            if a['char'] in CHILD and a.get('s',1)>1.0:warns.append(f"scene {i}: child {a['char']} scale {a.get('s')} > 1 (looks adult-sized)")
        # many identical characters side by side
        ch=[a['char'] for a in acts]
        for c in set(ch):
            if len(acts)>=3 and ch.count(c)>=4 and not any('costume' in a for a in acts if a['char']==c):
                warns.append(f"scene {i}: {ch.count(c)}x {c} (crowd of clones; use crowd() with several presets)")
    unknown=[c for c in used if c not in cult]
    for c in unknown:warns.append(f"{c}: not in culture table (used in scenes {used[c][:5]}) - add to CULT in castqa.py")
    # a day should not reuse one preset for two different named people
    print('characters used:',', '.join(f"{c}({cult.get(c,'?')},{len(v)})" for c,v in used.items()))
    for w in warns:print('WARN',w)
    for f in fails:print('FAIL',f)
    print(f'{len(fails)} FAIL, {len(warns)} WARN');sys.exit(1 if fails else 0)
main()
