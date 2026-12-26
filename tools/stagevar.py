#!/usr/bin/env python3
"""stagevar.py dayNNf.json [max=2]  -- VARIETY RULE: the same stage + pose may appear at most MAX (2) times in one video.
 STAGE = background + which characters + where they stand (200 px buckets) + which way they face + prop types + camera zoom bucket.
 POSE  = STAGE + the gesture names each actor uses.
 More than MAX scenes with the same STAGE or POSE = FAIL. Fix: change the camera (zoom/focus/side), swap who stands where,
 use a different place, add or move props, give the actors different actions, or merge/cut scenes.
 Cards and scenes with no actors are ignored. Exit code 1 on FAIL."""
import json,sys,collections
day=json.load(open(sys.argv[1]));MAX=int(sys.argv[2]) if len(sys.argv)>2 else 2
def x0(a):
    x=a.get('x',0)
    if isinstance(x,list):
        x=x[0]
        if isinstance(x,list):x=x[1]
    return x or 0
def fsgn(a):
    f=a.get('face',1)
    if isinstance(f,list):f=f[0][1] if isinstance(f[0],list) else f[0]
    return 1 if (f or 0)>=0 else -1
def zb(s):
    d=s.get('dir') or []
    try:
        z=d[0][1] if isinstance(d[0],list) else (d[0] if isinstance(d[0],(int,float)) else 1)
    except Exception:z=1
    return round(float(z or 1)*4)/4
stage=collections.defaultdict(list);pose=collections.defaultdict(list)
for i,s in enumerate(day['scenes']):
    A=s.get('actors') or []
    if s.get('card') or not A:continue
    st=(s.get('bg'),tuple(sorted((a.get('char',''),round(x0(a)/200),fsgn(a)) for a in A)),
        tuple(sorted(p.get('t','') for p in s.get('props',[]) if p.get('t') not in('label','text','lbl'))),zb(s))
    gs=tuple(sorted((a.get('char',''),tuple(sorted({g[1] for g in a.get('gest') or []}|{d[1] for d in a.get('do') or []}))) for a in A))
    stage[st].append(i);pose[(st,gs)].append(i)
bad=0
for nm,D in(('STAGE',stage),('POSE',pose)):
    for k,v in sorted(D.items(),key=lambda kv:-len(kv[1])):
        if len(v)>MAX:
            st=k if nm=='STAGE' else k[0]
            print(f"FAIL {nm} used {len(v)}x (max {MAX}): scenes {v}  bg={st[0]} cast={[c[0] for c in st[1]]} props={list(st[2])}");bad+=1
print(f"stagevar: {len(stage)} distinct stages, {len(pose)} distinct poses, {bad} repeat problem(s)");sys.exit(1 if bad else 0)
