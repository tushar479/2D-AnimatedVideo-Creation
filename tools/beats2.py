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

# ---- engine 12 helpers (2026-12-15) ----
import re as _re
_SAYV={'said','asked','begged','answered','prayed','called','cried','shouted','replied','told','whispered'}
def TQ(c,k,line,who=None):
    """talk intervals (ABSOLUTE narration seconds, what a.talk wants) for quoted speech in `line` that overlap scene k (window c[k]..c[k+1]).
    A quote starts after "said," / "asked," / "called out," ... and ends at the next . ? !  `who`: only quotes whose speech verb is preceded by this word (e.g. 'aaron')."""
    ws=[w for w in WJ if w['line']==line];out=[];i=0
    norm=lambda t:_re.sub(r"[^a-z']","",t.lower())
    while i<len(ws):
        v=norm(ws[i]['w']);m=None
        if v in _SAYV:
            for q in range(i,min(i+5,len(ws))):
                if ws[q]['w'].endswith(','):m=q;break
                if q>i and norm(ws[q]['w']) in _SAYV:break
        if m is not None and who and not any(norm(ws[j]['w'])==who for j in range(max(0,i-3),i)):m=None
        if m is not None and m+1<len(ws):
            j=m+1;st=ws[j]['s'];e=j
            while e<len(ws)-1 and not _re.search(r"[.?!]$",ws[e]['w']):e+=1
            out.append([round(st,3),round(ws[e]['e']+.1,3)]);i=e
        i+=1
    a,b=c[k],c[k+1]
    return [[max(s,a),min(e,b)] for s,e in out if e>a and s<b]
def throw_arc(char_x,face,s,t_rel,land,y_feet=925,dur=.65,hand=(325,-355),peak=90):
    """prop x/y keyframes for something thrown by an actor at char_x (facing `face`>0 right) starting at its hand at t_rel; pair with prop attach t1=t_rel.
    land=(x,y). Returns (xkeys,ykeys) scene-local."""
    d=1 if face>=0 else -1;x0=char_x+d*hand[0]*s;y0=y_feet+hand[1]*s
    xs=[[0,round(x0,1)],[t_rel,round(x0,1)],[t_rel+dur,land[0]]];ys=[[0,round(y0,1)],[t_rel,round(y0,1)],[t_rel+dur*.4,round(min(y0,land[1])-peak,1)],[t_rel+dur,land[1]]]
    return xs,ys
