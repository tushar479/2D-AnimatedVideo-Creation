# ---- crowd v2 (2026-12-11): many different faces, heights, clothes; reactions start at different moments. Needs engine7_acting.js (xa0..xa59).
KIDS=[i for i in range(60) if i%6==5]
def crowdx(A,x0,x1,n=14,rows=3,y0=830,dy=44,s0=.6,ds=.2,face=.5,seed=1,mood=None,react=None,hands_up=None,focus=None,mix=None,kids=.12,prostrate=None,sitall=None,standall=None,scatter=None,ripple=None,**kw):
    """n people from 60 different extras (+ optional named chars in `mix`, ~25%).
    react=(t0,'joy'|'fear'|..): everyone reacts, each starting 0..1.2 s apart.  hands_up=t0 likewise staggered.  prostrate=t0: each person goes face-down at their own time/depth (engine19).  react mood may be a list (each person picks one).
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
                t=react[0]+r.uniform(0,1.2);d.update(merge(emo(round(t,2),(r.choice(react[1]) if isinstance(react[1],(list,tuple)) else react[1]),1)))
            if focus is not None and r.random()<.55:d['look']=round(.6*(1 if focus>xx else -1),2)
            if hands_up is not None:
                t=hands_up+r.uniform(0,1.2);d['aw']=[[0,0],[t,0],[t+.5,1]];d['armN']=[[t+.5,[105+r.randint(-10,14),-250+r.randint(-14,8)]]];d['armF']=[[t+.5,[-100+r.randint(-14,10),-250+r.randint(-14,8)]]]
            if prostrate is not None:
                tp=prostrate+r.uniform(0,1.6);d['do']=[[round(tp,2),'prostrate',0,{'depth':round(r.uniform(.55,1),2)}]]
            if sitall is not None:
                d.setdefault('do',[]).append([round(sitall+r.uniform(0,1.4),2),'sitdown',.8,{}])
            if standall is not None:
                d.setdefault('do',[]).append([round(standall+r.uniform(0,1.2),2),'standup',.8,{}])
            if scatter is not None:   # scatter=(t0,fromx): everyone flees away from that x
                d.setdefault('do',[]).append([round(scatter[0]+r.uniform(0,.6),2),'flee',1.6,{'dir':(1 if xx>scatter[1] else -1)}])
            if ripple is not None:    # ripple=(t0,mood): reaction travels left->right across the crowd
                tr=ripple[0]+1.8*(xx-x0)/max(1,(x1-x0));d.update(merge(emo(round(tr,2),ripple[1],1)))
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

# ---- engine 13 helpers (2026-12-16): company for solo scenes ----
_MIRROR={'anger':'fear','rage':'fear','shock':'shock','plead':'worry','resolve':'hope','grief':'grief','shame':'worry','fear':'fear','awe':'awe','joy':'joy','relief':'relief','love':'joy','worry':'worry','hope':'hope'}
def _mir(main_emo,delay,k,r):
    out=[]
    for e in main_emo or [[0,'worry',1]]:
        t,n=e[0],e[1];kk=(e[2] if len(e)>2 else 1)*k
        out.append([round(t+delay+r.uniform(0,.35),2),_MIRROR.get(n,n) if n!='none' else 'none',round(min(1,kk),2)])
    return out
def witness(main,n=3,side=1,gap=150,s0=.6,y0=880,kind='watch',seed=5,delay=.45,k=.75,off=300,fixed=None):
    """n background onlookers beside/behind `main` (an actor dict from A/P/MOn...). They face and look at the main actor and mirror its emotions
    with a delay (anger -> fear, plead -> worry, resolve -> hope ...), so a one-person scene has people reacting to it.
    kind: 'watch' (standing), 'sit' (seated).  main['x'] must be a number or an x-keyframe list."""
    import random
    r=random.Random(seed);mx=main['x'] if not isinstance(main['x'],list) else main['x'][0][1]
    xs=[min(max(mx+side*(off+gap*i)+r.uniform(-25,25),110),1810) for i in range(n)]
    ex=crowdx(A,min(xs)-20,max(xs)+20,n=n,rows=2 if n>3 else 1,y0=y0,s0=s0,face=.6*(-side),seed=seed,kids=0)
    for i,d in enumerate(ex):
        d['x']=round(xs[i%len(xs)],1) if not isinstance(d['x'],list) else d['x'];d['face']=round(.6*(-side),2)
        d['gaze']=[[0,main['char']]];d['emo']=_mir(main.get('emo') if isinstance(main.get('emo'),list) else None,delay,k,r)
        d['noeyes']=1
        if kind=='sit':d['sit']=[[0,1]]
    return ex
def followers(main,n=2,off=190,lag=.5,side=-1,seed=7,k=.6):
    """n people who walk behind `main` along the same x path (delayed by `lag` s each), with mirrored emotions."""
    import random
    r=random.Random(seed);ex=[]
    xl=main['x'] if isinstance(main['x'],list) else [[0,main['x']]]
    for i in range(n):
        nm='xa%d'%r.randint(0,59)
        xk=[[round(t+lag*(i+1),2),round(x+side*off*(i+1),1)] for t,x in xl]
        d=A(nm,s=round(main.get('s',1)*.92,3),y=main.get('y',925)+10*(i+1),x=xk,face=main.get('face',.9),amp=.8,lin=['x'],seed=round(r.uniform(0,9),2))
        d['emo']=_mir(main.get('emo') if isinstance(main.get('emo'),list) else None,lag*(i+1),k,r);d['gaze']=[[0,'cam']];ex.append(d)
    return ex
def companion(main,char,dx=-230,delay=.4,k=.7,face=None,**kw):
    """a named companion standing (or walking, if main's x is a keyframe list) beside `main`, looking at it and mirroring its emotions."""
    import random
    r=random.Random(len(char)*13)
    xl=main['x'] if isinstance(main['x'],list) else None
    x=[[t,round(v+dx,1)] for t,v in xl] if xl else round(main['x']+dx,1)
    d=A(char,s=round(main.get('s',1)*.95,3),y=main.get('y',925)+6,x=x,face=face if face is not None else main.get('face',.7),seed=round(r.uniform(0,9),2),**kw)
    if xl:d['amp']=.8;d['lin']=['x']
    d['emo']=_mir(main.get('emo') if isinstance(main.get('emo'),list) else None,delay,k,r);d['gaze']=[[0,main['char']]];return d


# ---- engine 27: rider on an animal (2026-12-28) ----
RIDE_Y={'horse':205,'camel':215,'donkey':125};RIDE_S={'horse':1.0,'camel':1.7,'donkey':1.5}
def ride(A,kind,x,y,char,face=1,s=1.0,**kw):
    """returns (prop, actor): `char` sits on an animal prop (horse | camel | donkey). Add the prop to scene props and the actor to actors.
    x may be a keyframe list [[t,x],..] -> animal and rider move together.  face 1 = facing right, -1 = left."""
    prop={"t":kind,"x":x,"y":y,"s":s*RIDE_S.get(kind,1.0),"face":face}
    ay=y-RIDE_Y.get(kind,120)*s
    act=A(char,x,face*.5,y=ay,s=s,**kw)
    return prop,act
