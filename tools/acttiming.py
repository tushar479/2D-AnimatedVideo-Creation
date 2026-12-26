#!/usr/bin/env python3
"""acttiming.py day.json words.json  -- does the acting land on the narration?
 1. TALK-OUTSIDE: an actor's a.talk interval that does not overlap its scene's narration window (a.talk is ABSOLUTE narration seconds, not scene-local - the Day 24 bug).
 2. For action words in the narration (threw, ground, scattered, gave ...), some actor in that scene must start a matching gesture/do/link within [-0.9, +0.3] s of the word.
 Exit code 1 on any TALK-OUTSIDE or MISS/OFF."""
import json,sys,re
day=json.load(open(sys.argv[1]));W=json.load(open(sys.argv[2]))
CUE={'threw':{'throw','chop','fistup'},'throw':{'throw'},'ground':{'grind','rub'},'scattered':{'scatter','sweep'},'gave':{'give','cupgive','reach','present','handshake'},'give':{'give','cupgive','reach','present'},
 'bowed':{'bowlow','bowto','bow'},'pointed':{'point','pointup','pointdown','pointat'},'embraced':{'embrace','holdhands'},'prayed':{'pray','plead','handsup'},'blessed':{'bless'},'lifted':{'lift','handsup','fistup','pointup'},
 'shouted':{'fistup','handsup','open2'},'beckon':{'beckon','welcome'},'waved':{'wave'},'wept':{'facehands','mourn','headhold'},'covered':{'covermouth','facehands'},'reached':{'reach','present','open2'},
 'poured':{'pour','anoint'},'pour':{'pour','anoint'},'pouring':{'pour','anoint'},'anointed':{'pour','anoint'},'anointing':{'pour','anoint'},'washed':{'wash','pour','rub'},'washing':{'wash','pour'},'clothed':{'dress'},'dressed':{'dress'},'dabbed':{'dab'},'sprinkled':{'dab','pour'},'faces':{'prostrate'},'prostrate':{'prostrate'}}
norm=lambda t:re.sub(r"[^a-z']","",str(t).lower())
# --- engine 19: stem matching + more verbs (a narrated physical verb with no matching action FAILS) ---
STEM={'pour':{'pour','anoint'},'anoint':{'pour','anoint'},'wash':{'wash','pour','rub'},'clothed':{'dress'},'clothing':{'dress'},'dress':{'dress'},'dab':{'dab'},'sprinkl':{'dab','pour','scatter'},'prostrat':{'prostrate'},
 'laid':{'touch','give','present','handoff','bless','carry','lift'},'lay':{'touch','give','present','bless','carry'},'place':{'touch','give','present','handoff','carry'},'plac':{'touch','give','present','handoff','carry'},
 'brought':{'carry','give','present','handoff','walk','reach'},'carri':{'carry','lift','handoff'},'carr':{'carry','lift','handoff'},'slaughter':{'touch','chop','throw','fistup'},'struck':{'chop','fistup','throw'},
 'stretch':{'reach','open2','present','touch'},'touch':{'touch','bless','pat','comfort'},'knelt':{'kneel','bowlow','prostrate'},'kneel':{'kneel','bowlow','prostrate'},'embrac':{'embrace','holdhands'}}
WARN={'took','take','put','held','hold','gather','burn','offer','kill','enter','sat','stood','ran','fell','fall','tore','rend','kiss','shook'}
def stem_cues(k):
    if k in CUE:return CUE[k]
    for st,v in STEM.items():
        if k.startswith(st):return v
    return None
IGN=set()
import os
if len(sys.argv)>3 and os.path.exists(sys.argv[3]):
    for ln in open(sys.argv[3]):
        p=ln.split()
        if len(p)>=2 and p[0].isdigit():IGN.add((int(p[0]),norm(p[1])))
bad=0;n=0
for si,sc in enumerate(day['scenes']):
    if sc.get('card'):continue
    n0=sc.get('n0',sc['t0']);a0,a1=n0,n0+sc['dur']
    for a in sc.get('actors',[]):
        for iv in a.get('talk',[]) if isinstance(a.get('talk'),list) else []:
            if iv[1]<=iv[0]:print(f"TALK-REVERSED scene {si} {a['char']} talk {iv} (end before start: wrong word occurrence)");bad+=1;continue
            if iv[1]<a0-.05 or iv[0]>a1+.05:print(f"TALK-OUTSIDE scene {si} {a['char']} talk {iv} not in narration window {a0:.1f}-{a1:.1f}");bad+=1
    acts=[]
    for a in sc.get('actors',[]):
        for g in a.get('gest',[]) or []:acts.append((n0+g[0],g[1]))
        for d in a.get('do',[]) or []:acts.append((n0+d[0],d[1]))
        for l in a.get('link',[]) or []:acts.append((n0+l[0],l[2]))
    for w in W:
        if not(a0<=w[0]<a1):continue
        k=norm(w[3])
        if (si,k) in IGN:continue
        cue=stem_cues(k)
        if cue is None:
            if any(k.startswith(x) for x in WARN):print(f"WARN scene {si} '{w[3]}' @{w[0]:.1f}s: physical verb has no action mapping - check by eye that it is acted")
            continue
        n+=1;ok=[x for x in acts if x[1] in cue]
        if not ok:print(f"MISS scene {si} '{w[3]}' @{w[0]:.1f}s: no {sorted(cue)[:4]} action by any actor");bad+=1
        else:
            d=min(ok,key=lambda x:abs(x[0]-(w[0]-.3)))[0]-w[0]
            if not(-.9<=d<=.3):print(f"OFF scene {si} '{w[3]}' @{w[0]:.1f}s: action starts {d:+.2f}s from the word");bad+=1
print(f"acttiming: {n} action words checked, {bad} problem(s)");sys.exit(1 if bad else 0)
