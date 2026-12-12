# ---- crowd v2 (2026-12-11): many different faces, heights, clothes; reactions start at different moments. Needs engine7_acting.js (xa0..xa59).
KIDS=[i for i in range(60) if i%6==5]
def crowdx(A,x0,x1,n=14,rows=3,y0=830,dy=44,s0=.6,ds=.2,face=.5,seed=1,mood=None,react=None,hands_up=None,focus=None,mix=None,kids=.12,**kw):
    """n people from 60 different extras (+ optional named chars in `mix`, ~25%).
    react=(t0,'joy'|'fear'|..): everyone reacts, each starting 0..1.2 s apart.  hands_up=t0 likewise staggered.
    focus=x : about half the crowd looks at that x (speaker / event), the rest glance around."""
    import random
    r=random.Random(seed);ids=list(range(60));r.shuffle(ids);out=[];per=[n//rows+(1 if k<n%rows else 0) for k in range(rows)];idx=0
    for row in range(rows):
        m=per[row];step=(x1-x0)/max(1,m)
        for j in range(m):
            i=ids[idx%60];idx+=1
            isk=i in KIDS
            if isk and r.random()>kids*5:i=ids[(idx+7)%60]
            nm='xa%d'%i if not (mix and r.random()<.25) else r.choice(mix)
            kid=nm.startswith('xa') and int(nm[2:]) in KIDS
            xx=x0+step*(j+.5)+(step*.5 if row%2 else 0)+r.uniform(-.2,.2)*step
            sc=(s0+ds*row/max(1,rows-1))*(r.uniform(.9,1.1))*(.78 if kid else 1)
            d=dict(s=round(sc,3),y=y0+dy*row+r.randint(-8,8),x=round(min(max(xx,x0),x1),1),face=face if r.random()>.1 else -face*.6,seed=round(r.uniform(0,9),2),sy=round(r.uniform(.95,1.06),3))
            if mood:d['mood']=mood
            if react:
                t=react[0]+r.uniform(0,1.2);d.update(merge(emo(round(t,2),react[1],1)))
            if focus is not None and r.random()<.55:d['look']=round(.6*(1 if focus>xx else -1),2)
            if hands_up is not None:
                t=hands_up+r.uniform(0,1.2);d['aw']=[[0,0],[t,0],[t+.5,1]];d['armN']=[[t+.5,[105+r.randint(-10,14),-250+r.randint(-14,8)]]];d['armF']=[[t+.5,[-100+r.randint(-14,10),-250+r.randint(-14,8)]]]
            d.update(kw);out.append(A(nm,**d))
    return out
