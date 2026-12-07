# Beat library: hand-animated key moments as keyframe dicts. Times are scene-local seconds.
# Use: A('joseph', x=..., **merge(fall(2.0), cry(2.2)))   -- merge() concatenates keyframes per key.
def merge(*ds):
    out={}
    for d in ds:
        for k,v in d.items():
            if k=='hold' or not isinstance(v,list):out[k]=v if k not in out else out[k]
            else:out.setdefault(k,[]);out[k]=out[k]+v
    for k,v in out.items():
        if isinstance(v,list) and v and isinstance(v[0],list):
            v=sorted(v,key=lambda p:p[0]);r=[]
            for p in v:
                if r and abs(r[-1][0]-p[0])<1e-3:r[-1]=p
                else:r.append(p)
            out[k]=r
    return out
def _dist(a,b):return ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
def _polish_vec(keys,antic=.14,over=.09):
    """Add anticipation (small pull-back before a big move) and overshoot+settle after it."""
    out=[keys[0]]
    for i in range(1,len(keys)):
        (tp,P),(tq,Q)=keys[i-1],keys[i]
        d=_dist(P,Q);gap=tq-tp
        if d>90 and gap>.3:
            ta=tp+min(.14,gap*.25)
            out.append([round(ta,3),[P[0]-antic*(Q[0]-P[0]),P[1]-antic*(Q[1]-P[1])]])
        out.append([tq,Q])
        nxt=keys[i+1][0] if i+1<len(keys) else tq+1
        if d>90 and nxt-tq>.45:
            out.append([round(tq+.1,3),[Q[0]+over*(Q[0]-P[0]),Q[1]+over*(Q[1]-P[1])]]);out.append([round(tq+.24,3),Q])
    return out
def _os(keys,over=.08):
    """Overshoot-and-settle for scalar keys (bow, rot, tilt)."""
    out=[keys[0]]
    for i in range(1,len(keys)):
        (tp,u),(tq,v)=keys[i-1],keys[i];out.append([tq,v])
        nxt=keys[i+1][0] if i+1<len(keys) else tq+1
        if abs(v-u)>.3 and nxt-tq>.45:
            out.append([round(tq+.1,3),v+over*(v-u)]);out.append([round(tq+.24,3),v])
    return out
def _arms(t0,seq):  # seq: [(dt,[nx,ny],[fx,fy])]
    N=[[round(t0+dt,3),n] for dt,n,f in seq];F=[[round(t0+dt,3),f] for dt,n,f in seq]
    return {'aw':[[0,1]],'armN':_polish_vec(N),'armF':_polish_vec(F)}
REST=([110,-60],[60,-30])
def idle_arms(t0): return _arms(t0,[(0,*REST)])
def bow_down(t0,hold=1.6,depth=1.15):
    """Bow/prostrate to the ground and stay, arms forward."""
    return merge({'bow':_os([[0,0],[t0,0],[t0+.8,depth],[t0+.8+hold,depth],[t0+1.6+hold,0]])},
        _arms(t0,[(0,*REST),(.8,[170,40],[150,50]),(.8+hold,[170,40],[150,50]),(1.6+hold,*REST)]))
def fall(t0,back=False,stay=True):
    """Knocked off feet: arms flail, body rotates to the ground, squash on impact."""
    r=-1.5 if back else 1.5
    d={'rot':[[0,0],[t0,0],[t0+.18,r*.35],[t0+.42,r],[t0+.5,r*.93],[t0+.6,r]],
       'sy':[[0,1],[t0+.38,1],[t0+.44,.86],[t0+.6,1]],
       'sq':[[0,0],[t0,0],[t0+.2,1]]}
    if not stay:d['rot']+=[[t0+1.6,r],[t0+2.2,0]]
    return merge(d,_arms(t0,[(0,*REST),(.12,[-40,-210],[30,-220]),(.3,[220,-150],[190,-200]),(.5,[140,-20],[120,0])]))
def lie_down(t0):
    return merge({'rot':_os([[0,0],[t0,0],[t0+1.0,-1.5],[t0+2.0,-1.5]])},idle_arms(0))
def handoff_give(t0,item,reach=[200,-70]):
    """Giver: arm extends with item, releases it at t0+.6, then pulls back."""
    return merge({'hold':[[0,item],[t0+.6,None]]},
        _arms(t0,[(0,[110,-60],[60,-30]),(.5,reach,[60,-30]),(.7,reach,[60,-30]),(1.2,[110,-60],[60,-30])]))
def handoff_take(t0,item,reach=[190,-70],then=[110,-60]):
    """Receiver: reaches out, takes item at t0+.6 and draws it back."""
    return merge({'hold':[[0,None],[t0+.6,item]]},
        _arms(t0,[(0,[110,-60],[60,-30]),(.4,reach,[60,-30]),(.7,reach,[60,-30]),(1.3,then,[60,-30])]))
def reveal(t0,hold=1.6):
    """Ta-da: arms flung wide and up, lean back, big smile."""
    return merge({'tilt':[[0,0],[t0,0],[t0+.35,-.12],[t0+hold,-.12],[t0+hold+.6,0]],'smile':[[0,0],[t0,0],[t0+.3,1],[t0+hold+.8,.4]],
        'bow':[[0,0],[t0,0],[t0+.35,-.15],[t0+hold,-.15],[t0+hold+.6,0]]},
        _arms(t0,[(0,*REST),(.35,[170,-200],[-20,-210]),(hold,[170,-200],[-20,-210]),(hold+.6,*REST)]))
def point(t0,hold=1.5,tgt=[235,-130]):
    return _arms(t0,[(0,*REST),(.35,tgt,[60,-30]),(hold,tgt,[60,-30]),(hold+.5,*REST)])
def embrace(t0):
    return merge({'tilt':[[0,0],[t0,0],[t0+.6,.1]],'smile':[[0,0],[t0+.3,1]]},
        _arms(t0,[(0,*REST),(.6,[150,-120],[130,-110])]))
def kneel_pray(t0):
    return merge({'sit':[[0,0],[t0,0],[t0+.7,.8]],'bow':[[0,0],[t0,0],[t0+.7,.25]]},_arms(t0,[(0,*REST),(.7,[90,-150],[80,-140])]))
def cower(t0,hold=2.0):
    return merge({'sq':[[0,0],[t0,0],[t0+.2,1],[t0+hold,1],[t0+hold+.5,0]],'bow':[[0,0],[t0,0],[t0+.3,.5],[t0+hold,.5],[t0+hold+.5,0]]},
        _arms(t0,[(0,*REST),(.3,[70,-185],[40,-190]),(hold,[70,-185],[40,-190]),(hold+.5,*REST)]))
def jump_joy(t0,y0,n=2):
    ys=[[0,y0]]
    for i in range(n):
        a=t0+i*.55;ys+=[[a,y0],[a+.22,y0-60],[a+.5,y0]]
    return merge({'y':ys},_arms(t0,[(0,*REST),(.2,[190,-210],[160,-215]),(n*.55,[190,-210],[160,-215]),(n*.55+.4,*REST)]),{'smile':[[0,0],[t0,1]]})
def shake_head_no(t0): return {'look':[[0,0],[t0,0],[t0+.2,-.4],[t0+.4,.4],[t0+.6,-.4],[t0+.8,.4],[t0+1.0,0]]}
def cry(t0): return {'cry':[[0,0],[t0,0],[t0+.4,1]]}

# ---- more beats ----
def shrug(t0): return merge({'tilt':[[0,0],[t0,0],[t0+.25,.08],[t0+.9,.08],[t0+1.2,0]],'sq':[[0,0],[t0,0],[t0+.25,.6],[t0+.9,.6],[t0+1.2,0]]},_arms(t0,[(0,*REST),(.3,[120,-110],[100,-110]),(.9,[120,-110],[100,-110]),(1.3,*REST)]))
def nod(t0,n=2):
    k=[[0,0],[t0,0]]
    for i in range(n):k+=[[t0+i*.5+.2,.18],[t0+i*.5+.45,0]]
    return {'bow':k}
def wave(t0,n=3):
    seq=[(0,*REST),(.4,[170,-215],[60,-30])]
    for i in range(n):seq+=[(.4+i*.5+.25,[210,-200],[60,-30]),(.4+i*.5+.5,[150,-220],[60,-30])]
    seq.append((.4+n*.5+.5,*REST));return _arms(t0,seq)
def praise(t0,hold=2.0):
    return merge({'tilt':[[0,0],[t0,0],[t0+.5,-.12],[t0+hold,-.12],[t0+hold+.6,0]],'smile':[[0,0],[t0,0],[t0+.4,1]]},_arms(t0,[(0,*REST),(.5,[130,-230],[110,-235]),(hold,[130,-230],[110,-235]),(hold+.6,*REST)]))
def think(t0,hold=2.0):
    return merge({'look':[[0,0],[t0,0],[t0+.4,-.5],[t0+hold,-.5],[t0+hold+.4,0]],'tilt':[[0,0],[t0,0],[t0+.4,.08],[t0+hold,.08],[t0+hold+.4,0]]},_arms(t0,[(0,*REST),(.5,[75,-215],[60,-30]),(hold,[75,-215],[60,-30]),(hold+.5,*REST)]))
def shout(t0,hold=1.2):
    return merge({'bow':[[0,0],[t0,0],[t0+.2,-.1],[t0+hold,-.1],[t0+hold+.4,0]],'sq':[[0,0],[t0,0],[t0+.15,.7],[t0+hold,.7],[t0+hold+.4,0]]},_arms(t0,[(0,*REST),(.25,[200,-130],[190,-120]),(hold,[200,-130],[190,-120]),(hold+.5,*REST)]))
def push(t0,hold=.5):
    return merge({'bow':[[0,0],[t0,0],[t0+.25,.18],[t0+.25+hold,.18],[t0+hold+.7,0]]},_arms(t0,[(0,*REST),(.1,[40,-110],[30,-100]),(.3,[225,-95],[210,-85]),(.3+hold,[225,-95],[210,-85]),(hold+.8,*REST)]))
def carry(t0,item='bowl'):
    d=_arms(t0,[(0,*REST),(.5,[130,-85],[120,-75])]);d['hold']=[[0,None],[t0+.4,item]];return d
def recoil(t0,dx=-90):
    return merge({'tilt':[[0,0],[t0,0],[t0+.2,-.18],[t0+1.2,-.18],[t0+1.6,0]],'sq':[[0,0],[t0,0],[t0+.15,1],[t0+1.0,1],[t0+1.4,0]]},_arms(t0,[(0,*REST),(.2,[140,-190],[120,-195]),(1.1,[140,-190],[120,-195]),(1.5,*REST)]))
def clap(t0,n=3):
    seq=[(0,*REST)]
    for i in range(n):seq+=[(.3+i*.4,[130,-130],[120,-130]),(.3+i*.4+.2,[95,-125],[100,-125])]
    seq.append((.3+n*.4+.3,*REST));return _arms(t0,seq)
def pour(t0,hold=1.5):
    return {'jt':[[0,0],[t0,0],[t0+.7,1.1],[t0+.7+hold,1.1],[t0+1.5+hold,0]]}
def listen(t0): return {'tilt':[[0,0],[t0,0],[t0+.5,.09]],'look':[[0,0],[t0,0],[t0+.5,.3]]}

# ---- hand-pose + acting beats (2026-11-26) ----  gripN/gripF: -2 open wide, -1 flat, .3 relaxed, 1.5 fist, 2 pointing finger
def _g(t0,v,hold):return [[0,.3],[round(t0,3),.3],[round(t0+.3,3),v],[round(t0+hold,3),v],[round(t0+hold+.5,3),.3]]
def fist_raise(t0,hold=1.6):
    return merge(_arms(t0,[(0,*REST),(.4,[130,-250],[60,-40]),(hold,[130,-250],[60,-40]),(hold+.5,*REST)]),{'gripN':_g(t0,1.5,hold),'smile':[[0,0],[t0,0],[t0+.3,-.4],[t0+hold,-.4],[t0+hold+.6,0]]})
def open_palms(t0,hold=1.8):
    return merge(_arms(t0,[(0,*REST),(.45,[150,-110],[-130,-110]),(hold,[150,-110],[-130,-110]),(hold+.5,*REST)]),{'gripN':_g(t0,-2,hold),'gripF':_g(t0,-2,hold)})
def point_finger(t0,hold=1.5,tgt=[235,-130]):
    return merge(point(t0,hold,tgt),{'gripN':_g(t0,2,hold)})
def pray_hands(t0,hold=3.0):
    return merge(_arms(t0,[(0,*REST),(.6,[78,-78],[46,-78]),(hold,[78,-78],[46,-78]),(hold+.6,*REST)]),{'gripN':_g(t0,-1,hold),'gripF':_g(t0,-1,hold),'tilt':[[0,0],[t0,0],[t0+.6,.08],[t0+hold,.08],[t0+hold+.6,0]],'bow':[[0,0],[t0,0],[t0+.6,.1],[t0+hold,.1],[t0+hold+.6,0]]})
def lean_in(t0,hold=1.8):
    return {'bow':[[0,0],[t0,0],[t0+.5,.14],[t0+hold,.14],[t0+hold+.6,0]],'look':[[0,0],[t0,0],[t0+.4,.5]]}
def relief(t0):
    return {'bow':[[0,0],[t0,0],[t0+.25,-.05],[t0+.9,.04],[t0+1.5,0]],'smile':[[0,0],[t0,0],[t0+.5,1],[t0+3,1],[t0+3.6,0]],'tilt':[[0,0],[t0,0],[t0+.6,-.07],[t0+2.5,-.07],[t0+3.2,0]]}
def doubt(t0,hold=1.8):
    return merge({'tilt':[[0,0],[t0,0],[t0+.4,.12],[t0+hold,.12],[t0+hold+.5,0]]},_arms(t0,[(0,*REST),(.4,[100,-120],[60,-40]),(hold,[100,-120],[60,-40]),(hold+.5,*REST)]),{'gripN':_g(t0,-1.8,hold)})

def crowd(A,chars,x0,x1,rows=2,y0=770,dy=48,s0=.55,ds=.18,face=-.9,seed=1,mood=None,hands_up=None,**kw):
    """Crowd of varied people in staggered rows (back row first, smaller and higher; front row bigger and lower).
    A = the builder's actor factory.  chars = list of character names (cycled).  Returns a list of actors.
    rows=2..4, x0..x1 = span, hands_up = scene-local time (e.g. praise/cheer) when everybody raises hands (optional).
    Every person gets slightly different height, seed (idle sway/blink/glances) and tilt so the crowd does not move in lockstep."""
    import random
    r=random.Random(seed);out=[];per=max(1,len(chars)//rows+ (1 if len(chars)%rows else 0));idx=0
    for row in range(rows):
        n=min(per,len(chars)-idx)
        if n<=0:break
        step=(x1-x0)/max(1,n)
        for j in range(n):
            ch=chars[idx%len(chars)];idx+=1
            xx=x0+step*(j+.5)+(step*.5 if row%2 else 0)*(1 if j<n-1 or not row%2 else 0)+r.uniform(-.12,.12)*step
            sc=s0+ds*row/max(1,rows-1)+r.uniform(-.03,.03)
            d=dict(s=round(sc,3),y=y0+dy*row+r.randint(-6,6),x=round(min(max(xx,x0),x1),1),face=face,seed=round(r.uniform(0,9),2),sy=round(r.uniform(.96,1.05),3))
            if mood:d['mood']=mood
            if hands_up is not None:
                t=hands_up+r.uniform(0,.5);d['aw']=[[0,0],[t,0],[t+.5,1]];d['armN']=[[t+.5,[105+r.randint(-10,14),-250+r.randint(-14,8)]]];d['armF']=[[t+.5,[-100+r.randint(-14,10),-250+r.randint(-14,8)]]]
            d.update(kw);out.append(A(ch,**d))
    return out

# ---- acting layer v2 helpers (2026-11-29): engine keys emo / gest / gaze ----
def emo(t0,name,k=1.0,until=None):
    """Emotion with build-up/settle. until=None leaves it on; until=t adds a release. -> merge() friendly"""
    d={'emo':[[round(t0,3),name,k]]}
    if until is not None:d['emo'].append([round(until,3),'none'])
    return d
def gest(t0,name,dur=1.6):
    """Named gesture: beckon plead shield mourn facehands bowlow chest gasp wring handsup reach fist embrace point shrug recoil"""
    return {'gest':[[round(t0,3),name,dur]]}
def gaze(t0,target):
    """Eyes lead, head follows. target = world x | other actor's char name | 'down' 'up' 'away' 'cam'"""
    return {'gaze':[[round(t0,3),target]]}
