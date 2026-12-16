#!/usr/bin/env python3
"""solocheck.py day.json [maxrun=14]  -- how much of the video is one person alone on screen?
A scene is SOLO when it has <=1 non-extra actor and no group/crowd extras.  Reports the solo share and every run of solo scenes longer than maxrun seconds.
Fix with beats2.witness / followers / companion (company that reacts) or a second principal."""
import json,sys,re
d=json.load(open(sys.argv[1]))['scenes'];mx=float(sys.argv[2]) if len(sys.argv)>2 else 14
tot=0;solo=0;run=0;rs=None;bad=0
for i,s in enumerate(d):
    if s.get('card'):
        if run>mx:print(f"SOLO RUN {rs:.0f}-{s['t0']:.0f}s ({run:.0f}s)");bad+=1
        run=0;continue
    A=s.get('actors',[]);pr=[a for a in A if not re.match(r'xa\d',a.get('char',''))]
    ext=len(A)-len(pr)
    tot+=s['dur'];is_solo=len(pr)==1 and ext==0
    if is_solo:
        solo+=s['dur']
        if run==0:rs=s['t0']
        run+=s['dur']
    else:
        if run>mx:print(f"SOLO RUN {rs:.0f}-{s['t0']:.0f}s ({run:.0f}s)");bad+=1
        run=0
if run>mx:print(f"SOLO RUN {rs:.0f}-end ({run:.0f}s)");bad+=1
print(f"solocheck: solo scenes {solo:.0f}s of {tot:.0f}s ({100*solo/max(1,tot):.0f}%), {bad} long run(s)");sys.exit(1 if bad else 0)
