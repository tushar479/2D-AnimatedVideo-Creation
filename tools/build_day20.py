import json,math,random,sys
sys.path.insert(0,'/home/claude/proto')
from beats import *
from camera import narr_cut
D='/home/claude/proto/d20/data/'
L=json.load(open(D+'lines.json'));WJ=json.load(open(D+'words.json'))
ls=L['lines'];n=len(ls);DUR=L['duration']
B=[0]+[(ls[i-1]['end']+ls[i]['start'])/2 for i in range(1,n)]+[DUR]
def at(line,word,nth=0):
    import re;c=0
    for w in WJ:
        if w['line']==line and re.sub(r"[^a-z']","",w['w'].lower())==word:
            if c==nth:return w['s']
            c+=1
    raise Exception(f'{line} {word}')
sm=lambda a,b,x:(lambda y:y*y*(3-2*y))(max(0,min(1,(x-a)/(b-a))))
hy=lambda x:820-390*sm(200,1550,x)
def py(x):return hy(x)+70
SC=[]
def scene(t0,t1,**kw):
    d={'t0':round(t0,3),'dur':round(t1-t0,3),'n0':round(t0,3)};d.update(kw);SC.append(d);return d
def A(char,**kw):
    d={'char':char,'seed':kw.pop('seed',len(SC)*.13+len(char)*.07)};d.update(kw);return d
def card(t0,t1,card,**kw):return scene(t0,t1,card=card,**kw)


cm=lambda x,y,**k:dict({'t':'camel','x':x,'y':y,'s':2.0},**k)
def S(a,b,**kw):return scene(a,b,**kw)
def W(line,word,n=0,a=0):return at(line,word,n)-a
def bob(t0,t1,per=1.6):  # drinking head bobs
    k=[[0,0]];u=t0
    while u<t1:
        k+= [[u,0],[u+.5,1],[u+per*.6,.75],[u+per,0]];u+=per+.4
    k.append([t1,0]);k.sort(key=lambda p:p[0]);out=[];last=-1
    for p in k:
        if p[0]>last:out.append(p);last=p[0]
    return out
def angels(T,n=6,P=8,x0=760,y0=900,x1=1500,y1=120,s0=.42):
    res=[];steps=14
    for k in range(n):
        up=k%2==0;off=k/n;xs=[];ys=[];ss=[]
        j=0
        while j*P/steps<=T+P/steps:
            tt=j*P/steps;u=((tt/P)+off)%1;kk=u if up else 1-u
            if j>0 and u<(1/steps)*.5:pass
            xs.append([round(tt,3),x0+(x1-x0)*kk+(k%3-1)*26]);ys.append([round(tt,3),y0-(y0-y1)*kk]);ss.append([round(tt,3),s0*(.55+.45*kk)*min(1,u*7,(1-u)*7)+.001])
            j+=1
        res.append(A('angel',s=ss,y=ys,x=xs,face=1 if up else -1,seed=k*1.7))
    return res
def tremble(t0,t1,amp=.035,per=.18):
    k=[[0,0]];u=t0;sg=1
    while u<t1:k.append([round(u,3),round(sg*amp,3)]);sg=-sg;u+=per
    k.append([t1,0]);return k
NIGHT={'bare':1}
import math
def sw(amp,per,t0,t1,base,step=.1):
    out=[];u=t0
    while u<=t1+1e-6:out.append([round(u,2),round(base+amp*math.sin((u-t0)*per),1)]);u+=step
    return out
def swb(amp,per,t0,t1,base,sg=1):
    out=[];u=t0
    while u<=t1+1e-6:out.append([round(u,2),round(base+sg*amp*math.sin((u-t0)*per),3)]);u+=.1
    return out
CP={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000}
DAWN={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000}
def rider(cx,cy,ch,t,v,face=1,s=.78,ph0=0,mv=1):
    """camel prop + rider actor sitting on saddle; camel walks v px/s for t seconds"""
    X=[[0,cx],[t,cx+v*t]]
    cam=dict(t='camel',x=X,y=cy,s=2.0,face=face,load=1,ph=[[0,ph0],[t,ph0+abs(v)*t/80]],mv=mv,dy=-300)
    r=A(ch,s=s,y=cy-200,x=[[0,cx+face*-10],[t,cx+v*t+face*-10]],face=face,amp=0,lin=['x'],aw=[[0,1]],armN=[[0,[60,-40]]],armF=[[0,[20,-40]]])
    return cam,r
T=lambda line,word,nth=0:at(line,word,nth)
def pop(t0,s):return [[0,.001],[round(max(t0,.01),3),.001],[round(max(t0,.01)+.3,3),s]]
BABY=dict(hold='baby',aw=[[0,1]],armN=[[0,[38,-46]]],armF=[[0,[6,-52]]])
def hugA(x1=1000,x2=1180,t0=0,cry=1):
    j=A('jacob',s=1.1,y=910,x=x1,face=.95,aw=[[0,0],[t0,0],[t0+.5,1]],armN=[[t0+.5,[200,-125]]],armF=[[t0+.5,[180,-95]]],cry=[[0,0],[t0,0],[t0+.6,cry]],smile=[[0,0],[t0,0],[t0+.6,1]],bow=[[0,0],[t0,0],[t0+.5,.12]])
    e=A('esau',s=1.1,y=900,x=x2,face=-.95,aw=[[0,0],[t0,0],[t0+.5,1]],armN=[[t0+.5,[200,-125]]],armF=[[t0+.5,[180,-95]]],cry=[[0,0],[t0,0],[t0+.6,cry]],smile=[[0,0],[t0,0],[t0+.6,1]],bow=[[0,0],[t0,0],[t0+.5,.12]])
    return [j,e]
def men(x0=1560,face=-1,n=5,s=.45,go=None):
    ch=['servant','servant2','laban','servant','servant2','laban','servant','servant2'];o=[]
    for i in range(n):
        xx=x0+i*88-(i%2)*30;o.append(A(ch[i],s=s,y=735+(i%3)*16,x=xx if go is None else go(xx),face=face,seed=i*.9+.3))
    return o
def lab(x,y,s,text,a):return {'t':'label','x':x,'y':y,'s':s,'text':text,'a':a}
def la(t0,t1,f=.4):return [[0,0],[round(t0,3),0],[round(t0+f,3),1],[round(t1-f,3),1],[round(t1,3),0]]
def laf(t0,f=.4):return [[0,0],[round(t0,3),0],[round(t0+f,3),1]]
SUN={'sky':'sunset','sx':1000,'sy':520,'oakx':-3000,'tentx':-3000}
OAK={'sky':'day','sx':1500,'oakx':1000,'tentx':-3000}
GLD={'sky':'gold','sx':1500,'oakx':-3000,'tentx':-3000}
DAWN2={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000}
BR=['reuben','judah','b3','b4','b5','servant']
def stand(c,x,y=910,s=1.0,face=.9,**k):return A(c,s=s,y=y,x=x,face=face,**k)
HOLE=lambda x=960,y=905,s=3.4:{'t':'hole','x':x,'y':y,'s':s}
def pitJ(x=960,t0=0,cry=1,s=.6,up=1):
    return A('josephP',s=s,y=895,x=x,face=0,cry=cry,sq=.5,aw=[[0,1]],armN=[[0,[190,-120]]],armF=[[0,[-190,-120]]],tilt=tremble(t0,t0+30,.03,.4))
SIL={'t':'silver','x':1500,'y':760,'s':2.2}
ANG={'sky':'harsh','sx':1500,'oakx':-3000,'tentx':-3000}
NGT={'sky':'night','sx':1500,'oakx':-3000,'tentx':-3000}
def kfp(v,t):
    if isinstance(v,(int,float)):return v
    if not v:return 0
    if not isinstance(v[0],list):return 0
    if t<=v[0][0]:return v[0][1]
    for a,b in zip(v,v[1:]):
        if t<=b[0]:return a[1]+(b[1]-a[1])*(t-a[0])/max(1e-6,b[0]-a[0])
    return v[-1][1]
GEST=[([150,-20],[100,30]),([200,-90],[-60,40]),([170,-130],[140,-110]),([110,60],[80,60]),([190,10],[130,40]),([60,-170],[150,-30]),([180,-60],[170,-60])]
NOACT=('angel','lord','man')
def autoact():
    rnd=random.Random(13)
    for s in SC:
        if s.get('card'):continue
        for j,a in enumerate(s.get('actors',[])):
            if a['char'] in NOACT or 'armN' in a or 'aw' in a or 'hold' in a or 'carry' in a:continue
            if isinstance(a.get('x'),list) or a.get('amp'):continue
            ks=[];t=rnd.uniform(0,.8)+j*.35
            while t<s['dur']+s.get('toff',0)+1:ks.append(t);t+=rnd.uniform(1.0,1.7)
            ks=[0]+ks
            an=[];af=[];ti=[]
            for i,k in enumerate(ks):
                p=GEST[(i*3+j*2+int(rnd.random()*7))%len(GEST)]
                an.append([round(k,2),p[0]]);af.append([round(k,2),p[1]]);ti.append([round(k,2),round(rnd.uniform(-.05,.05),3)])
            a['aw']=[[0,1]];a['armN']=an;a['armF']=af
            if 'tilt' not in a:a['tilt']=ti
def shakes():
    for s in SC:
        fl=s.get('flash')
        if not fl or not isinstance(fl,list):continue
        sk=[[0,0]]
        for t,v in fl:
            if v>=.25 and t>0:sk+= [[round(t-.01,3),0],[round(t+.03,3),13],[round(t+.45,3),0]]
        if len(sk)>1:s['shake']=sk

def lab(x,y,s,text,a):return {'t':'label','x':x,'y':y,'s':s,'text':text,'a':a}
Y=925
def spk(line,w0=None,w1=None):
    ws=[w for w in WJ if w['line']==line]
    a=ws[0]['s'] if w0 is None else at(line,w0)
    b=ws[-1]['e'] if w1 is None else at(line,w1)+.25
    return [[a,b]]
def wk(line,word,n=0,a=0):return at(line,word,n)-a
PAL={'sky':'gold','sx':1500,'oakx':-3000,'tentx':-3000}
DAWN={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000}
DAY={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000}
HARSH={'sky':'harsh','sx':1500,'oakx':-3000,'tentx':-3000}
NGT={'sky':'night','sx':1500,'oakx':-3000,'tentx':-3000}
def pp(t,x,y,s,tt='silver',**k):d={'t':tt,'x':x,'y':y,'s':pop(t,s)};d.update(k);return d
def beam(x,t0,w=420,a=.6):return {'x':x,'y0':-50,'y1':900,'w':w,'a':[[0,0],[max(t0-.3,.01),0],[t0+.8,a]]}
def walkA(ch,x0,x1,t0,t1,s=1.0,y=Y,face=1,**k):
    return A(ch,s=s,y=y,x=[[0,x0],[t0,x0],[t1,x1]],face=face,amp=.8,lin=['x'],**k)
def P(ch,x,s=1.0,y=Y,face=.9,**k):return A(ch,s=s,y=y,x=x,face=face,**k)
RIV={'t':'river','x':960,'y':985,'s':1}
REEDS=lambda xs:[{'t':'thicket','x':x,'y':925+(i%2)*14,'s':.9+(i%3)*.15} for i,x in enumerate(xs)]
def swing(t0,dur,amp=[[200,-110],[130,-20]],per=.6):  # whip arm swings
    k=[];u=t0
    n=0
    while u<t0+dur:
        k.append([round(u,2),amp[0]]);k.append([round(u+per*.5,2),[60,-150]]);u+=per;n+=1
    return k

def hold_rod(extra=None):
    d={'hold':'rod','aw':[[0,1]],'armN':[[0,[150,-20]]],'armF':[[0,[60,-30]]]};d.update(extra or {});return d
def TH(x=1330):return {'t':'throne','x':x,'y':Y,'s':1.0,'dy':-300}
def KING(x=1330,talk=None,**k):
    return A('pharaohN',s=1.0,y=Y-60,x=x,face=-.9,sit=[[0,1]],talk=talk or [],**k)
def STRIKE(ch,x,st,dy=-120,**k):
    return A(ch,s=1.0,y=Y,x=x,face=.9,hold='rod',aw=[[0,1]],armN=[[0,[150,-20]],[st-.5,[150,-20]],[st-.1,[250,dy]],[st+.3,[150,-20]]],armF=[[0,[60,-30]]],**k)
def TASK(x,t0,t1,face=-.9):
    return A('egTaskmaster',s=1.0,y=Y,x=x,face=face,hold='whip',aw=[[0,1]],armN=[[0,[110,-60]]]+swing(t0,t1-t0,per=.8),armF=[[0,[60,-30]]])
# ---------------- L0 hook
def cu(line,*ws):
    c=[B[line]]
    for w in ws:
        if isinstance(w,tuple):c.append(at(line,w[0])-w[1])
        else:c.append(at(line,w)-.3)
    c.append(B[line+1]);return c
def SS(c,k,**kw):return S(c[k],c[k+1],nocut=1,**kw)
def WW(line,word,a,n=0):return max(.05,at(line,word,n)-a)
CH=['hebSlave1','hebMother','childA','hebWorker','thinMan','hebSlave2','girlA','elderBent','heavyMan']
def walkers(chs,x0,x1,t0,t1,s=.8,face=1,y0=925,dx=80,rows=2,**k):
    o=[]
    for i,ch in enumerate(chs):
        o.append(walkA(ch,x0+i*dx*face*-1,x1+i*dx*face*-1,t0+i*.12,t1+i*.12,s=s*(1-.08*(i%rows)),y=y0-(i%rows)*34,face=face,seed=i*.7+.2,**k))
    return o
DARK='rgba(4,6,22,.58)'
CHR=lambda x,t,mv=1,s=.9,**k:dict({'t':'chariot','x':x,'y':925,'s':s,'mv':mv},**k)
# ===================== DAY 20 body (Exodus 15-19) =====================
NGT2=NGT
MT={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000}
TH_={'nocave':1,'sky':'day','sx':420}
AM=['esau','ishmael','trader','servant','laban','hagar'][:5]
def rod(x=None):return hold_rod()
def thirsty(chs,x0,x1,t0,t1,**k):return walkers(chs,x0,x1,t0,t1,**k)
def cupP_(x,y=940,s=1.6):return {'t':'cup','x':x,'y':y,'s':s}
def lab(x,y,s,text,a):return {'t':'label','x':x,'y':y,'s':min(s,1560/(56*len(text))),'text':text,'a':a}
# ---- L0 hook
c=cu(0,'thirsty','bitter');a=c[0]
SS(c,0,bg='wild',opt=DAWN,actors=walkers(CH[:6],-200,1400,.1,5.5,s=.85))
SS(c,1,bg='wild',opt=HARSH,actors=[P('hebWorker',700,**merge(emo(.2,'weary',1),gest(.6,'facehands',1.8))),P('hebMother',1000,s=.95,**merge(emo(.3,'weary',1))),P('childA',1250,s=.6,**merge(emo(.4,'worry',1)))])
SS(c,2,bg='wild',opt=HARSH,props=[cupP_(1000,s=2.2),lab(960,170,1.3,'BITTER WATER',la(.4,B[1]-c[2]-.2))],actors=[P('hebWorker',640,face=.9,**merge(emo(.3,'shock',1),gest(.5,'plead',1.6)))])
# ---- L1
a=B[1];mt=wk(1,'mountain',0,a)
S(B[1],B[2],nocut=1,bg='mountain',opt=MT,props=[lab(960,170,1.3,'A MOUNTAIN',la(mt-.1,B[2]-a-.3))],actors=[P('mosesOld',900,face=.3,**hold_rod(merge(emo(.2,'awe',1),gaze(.3,'up'))))])
card(B[2],B[3],{'kind':'title','day':'DAY 20','sub':'EXODUS 15–19  ·  MANNA AND THE MOUNTAIN'})
# ---- L3 recap
S(B[3],B[4],nocut=1,bg='sea',opt=dict(DAWN,parted=1),grade='joy',actors=walkers(['mosesOld','hebWorker','hebMother','childA','hebSlave1'],660,1260,.1,4.5,s=.6,dx=60,y0=900))
# ---- L4 song
c=cu(4,'miriam');a=c[0]
SS(c,0,bg='sea',opt=DAWN,grade='joy',props=[lab(960,170,1.0,'THE SONG OF MOSES',la(.3,c[1]-a-.2))],actors=[P('mosesOld',900,face=.2,**hold_rod(merge(emo(.2,'joy',1),gaze(.3,'up'),gest(.8,'handsup',2.6))))]+crowd(A,CH[:5],1250,1750,rows=2,y0=860,s0=.7,ds=.1,face=-.3,seed=4,mood=[[0,'joy']],hands_up=.6))
SS(c,1,bg='sea',opt=DAWN,grade='joy',actors=[P('rachel',860,s=1.0,face=.5,**merge(emo(.2,'joy',1),gest(.4,'handsup',2.6)))]+crowd(A,['hebMother','girlA','leah','hebMother'],1100,1700,rows=2,y0=860,s0=.75,ds=.1,face=-.3,seed=5,mood=[[0,'joy']],hands_up=.5))
# ---- L5 Marah
c=cu(5,'bitter','complained');a=c[0]
SS(c,0,bg='wild',opt=HARSH,actors=walkers(CH[:6],-200,1300,.1,5.0,s=.85))
SS(c,1,bg='wild',opt=HARSH,props=[{'t':'trough','x':960,'y':960,'s':1.4,'dr':0},lab(960,170,1.3,'MARAH',la(.3,c[2]-c[1]-.2))],actors=[P('hebWorker',620,face=.9,**merge(emo(.3,'shock',1),gest(.6,'facehands',1.6))),P('hebMother',1320,s=.95,face=-.9,**merge(emo(.4,'anger',1)))])
SS(c,2,bg='wild',opt=HARSH,actors=[P('mosesOld',640,**hold_rod(merge(emo(.2,'worry',1)))),P('hebWorker',1100,face=-.9,**merge(emo(.2,'anger',1),gest(.4,'fist',1.6))),P('hebMother',1350,s=.95,face=-.9,**merge(emo(.3,'anger',1),gest(.7,'point',1.8))),P('hebSlave1',1580,s=.9,face=-.9,**merge(emo(.4,'anger',1)))])
# ---- L6 tree
c=cu(6,'tree','sweet');a=c[0]
SS(c,0,bg='wild',opt=HARSH,actors=[P('mosesOld',900,face=.2,**hold_rod(merge(emo(.2,'plead',1),gaze(.3,'up'),gest(.5,'plead',2.4))))])
a=c[1];tr=WW(6,'threw',a)
SS(c,1,bg='wild',opt=HARSH,props=[{'t':'sapling','x':1350,'y':940,'s':1.2,'g':1},{'t':'trough','x':960,'y':960,'s':1.4,'dr':0}],actors=[P('mosesOld',700,face=.9,**hold_rod(merge(emo(.2,'awe',1),gest(.4,'point',1.8))))])
a=c[2]
SS(c,2,bg='wild',opt=GLD,grade='joy',props=[{'t':'trough','x':960,'y':960,'s':1.4,'dr':1},lab(960,170,1.3,'SWEET WATER',la(.3,B[7]-a-.2))],actors=[P('hebWorker',650,face=.9,**merge(emo(.3,'joy',1))),P('hebMother',1300,s=.95,face=-.9,**merge(emo(.4,'relief',1))),P('childA',1450,s=.6,face=-.9,**merge(emo(.5,'joy',1)))])
# ---- L7 Elim
c=cu(7,'seventy');a=c[0]
SS(c,0,bg='field',opt=TH_,props=[{'t':'well','x':1300,'y':930,'s':1.0},lab(960,170,1.3,'12 SPRINGS',la(.3,c[1]-a-.2))],actors=walkers(CH[:4],-100,800,.1,4.0,s=.8))
SS(c,1,bg='field',opt=TH_,props=[{'t':'sapling','x':300,'y':930,'s':1.3,'g':1},{'t':'sapling','x':1600,'y':930,'s':1.3,'g':1},{'t':'sapling','x':960,'y':930,'s':1.1,'g':1},lab(960,170,1.3,'70 PALM TREES',la(.3,B[8]-c[1]-.2))],actors=[P('hebWorker',640,face=.8,sit=[[0,1]],**merge(emo(.3,'relief',1))),P('hebMother',1260,s=.95,face=-.8,sit=[[0,1]],**merge(emo(.4,'joy',1)))])
# ---- L8 hunger
c=cu(8,'bread','starve');a=c[0]
SS(c,0,bg='wild',opt=HARSH,actors=[P('hebWorker',700,**merge(emo(.2,'anger',1),gest(.5,'point',1.8))),P('hebMother',1000,s=.95,**merge(emo(.3,'grief',1),gest(.8,'facehands',1.8))),P('mosesOld',1450,face=-.7,**hold_rod(merge(emo(.3,'worry',.9))))])
SS(c,1,bg='wild',opt=HARSH,props=[lab(960,170,1.0,'WE HAD BREAD IN EGYPT',la(.2,c[2]-c[1]-.2))],actors=[P('hebWorker',900,face=.4,**merge(emo(.2,'anger',1),gest(.5,'fist',1.8)))])
SS(c,2,bg='wild',opt=HARSH,actors=[P('hebSlave1',800,**merge(emo(.2,'plead',1),gest(.5,'plead',2.0))),P('hebMother',1100,s=.95,**merge(emo(.3,'grief',1)))])
# ---- L9 quail and manna
c=cu(9,'bread','evening','morning','manna');a=c[0]
SS(c,0,bg='camp',opt=DAWN,beams=[beam(900,.3,w=480,a=.4)],actors=[P('mosesOld',900,face=.2,**hold_rod(merge(emo(.2,'awe',1),gaze(.3,'up'),gest(.6,'point',1.8))))])
a=c[1]
SS(c,1,bg='camp',opt=DAWN,grade='glory',props=[{'t':'swarm','x':960,'y':420,'s':1.5,'n':120,'col':'#f6f0dc','rad':700,'a':1},lab(960,170,1.3,'BREAD FROM HEAVEN',la(.3,c[2]-a-.2))],actors=[P('hebWorker',760,**merge(emo(.3,'awe',1),gaze(.3,'up'))),P('hebMother',1200,s=.95,**merge(emo(.4,'awe',1)))])
a=c[2]
SS(c,2,bg='camp',opt=NGT,grade='warm',props=[{'t':'swarm','x':[[0,-100],[4.0,1500]],'y':380,'s':1.2,'n':60,'col':'#6a4a2a','rad':260,'a':1},lab(960,170,1.3,'QUAIL',la(.3,c[3]-a-.2))],actors=[P('hebWorker',800,**merge(emo(.4,'awe',1),gaze(.4,'up'))),P('hebMother',1100,s=.95,**merge(emo(.5,'joy',1)))])
a=c[3]
SS(c,3,bg='camp',opt=DAWN,grade='glory',props=[{'t':'swarm','x':960,'y':880,'s':1.4,'n':90,'col':'#f6f0dc','rad':650,'a':1}],actors=[P('hebWorker',760,**merge(emo(.3,'shock',1),gest(.6,'point',1.8))),P('hebMother',1100,s=.95,**merge(emo(.4,'worry',1),gaze(.4,900))),P('childA',1300,s=.6,**merge(emo(.5,'awe',1)))])
a=c[4]
SS(c,4,bg='camp',opt=DAWN,grade='joy',props=[lab(960,170,1.4,'MANNA',la(.3,B[10]-a-.2))],actors=[P('hebWorker',760,kneel=[[0,0],[.8,1]],**merge(emo(.3,'awe',1))),P('hebMother',1100,s=.95,kneel=[[0,0],[1.0,1]],**merge(emo(.4,'joy',1))),P('childA',1300,s=.6,**merge(emo(.5,'joy',1)))])
# ---- L10 gather
c=cu(10,'some','sixth','forty');a=c[0]
SS(c,0,bg='camp',opt=DAWN,props=[{'t':'basket','x':980,'y':950,'s':1.0},lab(960,170,1.2,'ONLY WHAT YOU NEED',la(.3,c[1]-a-.2))],actors=[P('hebWorker',700,kneel=[[0,1]],**merge(emo(.3,'hope',1))),P('hebMother',1250,s=.95,kneel=[[0,1]])])
a=c[1]
SS(c,1,bg='camp',opt=DAWN,props=[{'t':'swarm','x':900,'y':900,'s':.5,'n':30,'col':'#4a3a22','rad':90,'a':1},lab(960,170,1.2,'FULL OF WORMS',la(.2,c[2]-a-.2))],actors=[P('hebWorker',1250,face=-.8,**merge(emo(.2,'shock',1),gest(.5,'recoil',1.4)))])
a=c[2]
SS(c,2,bg='camp',opt=DAY,props=[{'t':'basket','x':780,'y':950,'s':1.0},{'t':'basket','x':1080,'y':950,'s':1.0},lab(960,170,1.1,'DOUBLE ON THE SIXTH DAY',la(.2,c[3]-a-.2))],actors=[P('hebMother',560,s=.95,face=.9,**merge(emo(.3,'joy',1)))])
a=c[3]
SS(c,3,bg='camp',opt=DAY,grade='joy',props=[lab(960,170,1.3,'FORTY YEARS',la(.2,B[11]-a-.2))],actors=crowd(A,CH[:6],400,1600,rows=2,y0=860,s0=.7,ds=.1,face=-.1,seed=10,mood=[[0,'joy']]))
# ---- L11 Rephidim
c=cu(11,'moses');a=c[0]
SS(c,0,bg='wild',opt=HARSH,props=[{'t':'trough','x':960,'y':960,'s':1.4,'dr':0},lab(960,170,1.3,'REPHIDIM',la(.3,c[1]-a-.2))],actors=[P('hebWorker',640,**merge(emo(.2,'grief',1),gest(.5,'facehands',1.8))),P('hebMother',1300,s=.95,face=-.9,**merge(emo(.3,'anger',1)))])
SS(c,1,bg='wild',opt=HARSH,actors=[P('mosesOld',700,**hold_rod(merge(emo(.2,'fear',1),gest(.6,'plead',2.4)))),P('hebWorker',1100,face=-.9,**merge(emo(.2,'anger',1),gest(.4,'fist',1.8))),P('hebMother',1350,s=.95,face=-.9,**merge(emo(.3,'anger',1))),P('hebSlave1',1580,s=.9,face=-.9,**merge(emo(.4,'anger',1)))])
# ---- L12 rock
c=cu(12,'strike','poured');a=c[0]
SS(c,0,bg='wild',opt=HARSH,beams=[beam(900,.3,w=480,a=.4)],actors=[P('mosesOld',900,face=.2,**hold_rod(merge(emo(.2,'awe',1),gaze(.3,'up'))))])
a=c[1];st=WW(12,'strike',a)
SS(c,1,bg='wild',opt=HARSH,props=[{'t':'rock','x':1350,'y':940,'s':3.2}],actors=[STRIKE('mosesOld',900,st+.6),P('elder',560,face=.9,**merge(emo(.3,'worry',.9))),P('elder2',380,face=.9,**merge(emo(.4,'worry',.9)))])
a=c[2]
SS(c,2,bg='wild',opt=GLD,grade='joy',props=[{'t':'rock','x':1100,'y':940,'s':3.2},{'t':'stream','x':1030,'y':830,'s':2.0,'len':130,'a':1},lab(960,170,1.3,'WATER FROM THE ROCK',la(.3,B[13]-a-.2))],actors=[P('hebWorker',560,face=.9,**merge(emo(.3,'joy',1),gest(.6,'handsup',2.4))),P('hebMother',1500,s=.95,face=-.9,**merge(emo(.4,'joy',1))),P('childA',1650,s=.6,face=-.9,**merge(emo(.5,'joy',1)))])
# ---- L13 Amalek
c=cu(13,'choose','tomorrow');a=c[0]
SS(c,0,bg='wild',opt=HARSH,roll=-2.0,actors=[A('esau',s=.95,y=Y,x=[[0,-100],[3,500]],face=.9,amp=.8,lin=['x'],hold='spear',**merge(emo(.2,'anger',1),gest(.6,'fist',1.6))),A('servant',s=.9,y=Y-24,x=[[0,-300],[3,300]],face=.9,amp=.8,lin=['x'],**merge(emo(.3,'anger',1))),A('servant2',s=.85,y=Y-48,x=[[0,-500],[3,100]],face=.9,amp=.8,lin=['x']),P('hebWorker',1500,face=-.8,**merge(emo(.4,'fear',1),gest(.7,'shield',2.0)))]+[])
SS(c,1,bg='wild',opt=HARSH,actors=[P('mosesOld',700,**hold_rod(merge(emo(.2,'resolve',1),gest(.5,'point',1.8)))),P('reuben',1050,face=-.9,**merge(emo(.3,'resolve',1),gest(.9,'chest',1.6)))])
SS(c,2,bg='mountain',opt=MT,props=[lab(960,170,1.1,'TOMORROW I WILL STAND ON THE HILL',la(.3,B[14]-c[2]-.2))],actors=[P('mosesOld',900,face=.4,**hold_rod(merge(emo(.2,'resolve',1),gaze(.3,'up'))))])
# ---- L14 hands
c=cu(14,'lowered','tired');a=c[0]
UP=lambda t0:dict(hold='rod',aw=[[0,1]],armN=[[0,[150,-20]],[t0,[230,-170]]],armF=[[0,[60,-30]],[t0,[200,-160]]])
SS(c,0,bg='mountain',opt=MT,grade='glory',props=[lab(960,170,1.2,'HANDS UP: ISRAEL WINS',la(.4,c[1]-a-.2))],actors=[A('mosesOld',s=1.0,y=Y,x=900,face=.9,**UP(.3),**merge(emo(.3,'resolve',1))),A('reuben',s=.45,y=760,x=1500,face=-.9,hold='spear',**merge(emo(.4,'resolve',1))),A('esau',s=.45,y=765,x=1700,face=-.9,**merge(emo(.4,'fear',1)))])
a=c[1]
SS(c,1,bg='mountain',opt=MT,grade='dread',props=[lab(960,170,1.2,'HANDS DOWN: THE ENEMY WINS',la(.3,c[2]-a-.2))],actors=[A('mosesOld',s=1.0,y=Y,x=900,face=.9,hold='rod',aw=[[0,1]],armN=[[0,[230,-170]],[.6,[110,40]]],armF=[[0,[200,-160]],[.6,[60,30]]],**merge(emo(.5,'weary',1))),A('reuben',s=.45,y=760,x=1700,face=-.9,**merge(emo(.4,'fear',1))),A('esau',s=.45,y=765,x=1500,face=-.9,hold='spear',**merge(emo(.4,'anger',1)))])
a=c[2]
SS(c,2,bg='mountain',opt=MT,props=[],actors=[A('mosesOld',s=1.0,y=Y,x=900,face=.5,hold='rod',aw=[[0,1]],armN=[[0,[200,-130],],[1.5,[120,30]]],armF=[[0,[160,-120]],[1.5,[70,30]]],tilt=tremble(0,6,.02,.4),**merge(emo(.1,'weary',1),gest(1.0,'facehands',1.8)))])
# ---- L15 Aaron and Hur
c=cu(15,'then','sun');a=c[0]
SS(c,0,bg='mountain',opt=MT,props=[{'t':'rock','x':900,'y':945,'s':1.4}],actors=[A('mosesOld',s=1.0,y=Y-40,x=900,face=.9,sit=[[0,1]],**merge(emo(.3,'weary',1))),P('aaron',700,face=.9,**merge(emo(.3,'resolve',1))),P('b3',1110,face=-.9,**merge(emo(.3,'resolve',1)))])
a=c[1]
SS(c,1,bg='mountain',opt=MT,grade='glory',props=[{'t':'rock','x':900,'y':945,'s':1.4}],actors=[A('mosesOld',s=1.0,y=Y-40,x=900,face=.9,sit=[[0,1]],hold='rod',aw=[[0,1]],armN=[[0,[200,-130]]],armF=[[0,[170,-110]]],**merge(emo(.3,'relief',1))),A('aaron',s=1.0,y=Y,x=700,face=.9,aw=[[0,1]],armN=[[0,[200,-130]]],armF=[[0,[170,-110]]],**merge(emo(.3,'resolve',1))),A('b3',s=1.0,y=Y,x=1110,face=-.9,aw=[[0,1]],armN=[[0,[200,-130]]],armF=[[0,[170,-110]]],**merge(emo(.3,'resolve',1)))])
a=c[2]
SS(c,2,bg='mountain',opt=dict(MT,sky='sunset',sx=1000,sy=520),grade='joy',props=[lab(960,170,1.3,'JOSHUA WINS',la(.4,B[16]-a-.2))],actors=[A('reuben',s=.9,y=Y,x=760,face=.9,hold='spear',**merge(emo(.3,'joy',1),gest(.6,'fist',1.6))),P('mosesOld',1150,face=-.5,**hold_rod(merge(emo(.3,'relief',1))))]+crowd(A,CH[:4],1400,1800,rows=2,y0=860,s0=.7,ds=.1,face=-.3,seed=15,mood=[[0,'joy']],hands_up=.6))
# ---- L16 Jethro
c=cu(16,'moses','blessed');a=c[0]
SS(c,0,bg='camp',opt=DAY,actors=[walkA('jethro',-200,780,.1,3.5,s=1.0,face=.9),walkA('zipporah',-380,620,.2,3.6,s=.95,face=.9),walkA('childA',-500,500,.3,3.7,s=.55,face=.9),walkA('childB',-600,420,.4,3.8,s=.5,face=.9),P('mosesOld',1350,face=-.8,**hold_rod(merge(emo(.3,'joy',1))))])
a=c[1]
SS(c,1,bg='camp',opt=DAY,grade='joy',actors=[P('mosesOld',900,face=.9,link=[[.2,B[17]-a-.3,'hug','jethro']],**hold_rod(merge(emo(.3,'joy',1)))),P('jethro',1060,face=-.9,link=[[.2,B[17]-a-.3,'hug','mosesOld']],**merge(emo(.3,'joy',1)))])
a=c[2]
SS(c,2,bg='camp',opt=GLD,grade='glory',props=[lab(960,170,1.0,'BLESSED BE THE LORD',la(.3,B[17]-a-.2))],actors=[P('jethro',900,face=.2,**merge(emo(.2,'awe',1),gaze(.3,'up'),gest(.5,'handsup',2.4)))])
# ---- L17 Moses judging
c=cu(17,'wear');a=c[0]
SS(c,0,bg='camp',opt=DAY,props=[{'t':'rock','x':640,'y':948,'s':1.1},lab(960,170,1.2,'JUDGING ALL DAY',la(.3,c[1]-a-.2))],actors=[A('mosesOld',s=1.0,y=Y,x=640,face=.9,sit=[[0,1]],**merge(emo(.3,'weary',1)))]+crowd(A,CH[:7],1000,1800,rows=3,y0=830,s0=.75,ds=.08,face=-.9,seed=17,mood=[[0,'plead']]))
SS(c,1,bg='camp',opt=SUN,grade='cold',actors=[P('jethro',640,face=.9,**merge(emo(.2,'worry',1),gest(.5,'point',1.8))),P('mosesOld',1000,face=-.9,**hold_rod(merge(emo(.3,'weary',1),gest(1.0,'facehands',1.8))))])
# ---- L18 delegate
c=cu(18,'thousands','settle','moses');a=c[0]
SS(c,0,bg='camp',opt=DAY,actors=[P('jethro',620,face=.9,**merge(emo(.2,'resolve',1),gest(.5,'point',1.8))),P('mosesOld',1000,face=-.9,**hold_rod(merge(emo(.3,'worry',1))))])
a=c[1]
SS(c,1,bg='camp',opt=DAY,props=[lab(960,170,1.0,'THOUSANDS · HUNDREDS · FIFTIES · TENS',la(.2,c[2]-a-.2))],actors=[P('jethro',620,face=.9,**merge(emo(.2,'resolve',1)))]+crowd(A,CH[:6],1000,1750,rows=3,y0=830,s0=.75,ds=.08,face=-.9,seed=18,mood=[[0,'hope']]))
a=c[2]
SS(c,2,bg='camp',opt=DAY,actors=[P('judah',700,face=.9,**merge(emo(.3,'resolve',1),gest(.6,'plead',1.6))),P('hebWorker',1100,face=-.9,**merge(emo(.3,'hope',1)))])
SS(c,3,bg='camp',opt=GLD,grade='joy',actors=[P('mosesOld',900,**hold_rod(merge(emo(.2,'relief',1),gest(.5,'chest',1.6))))])
# ---- L19 Sinai
c=cu(19,'and');a=c[0]
SS(c,0,bg='mountain',opt=MT,props=[lab(960,170,1.3,'MOUNT SINAI',la(.4,c[1]-a-.2))],actors=walkers(CH[:6],-200,1100,.1,5.0,s=.7))
SS(c,1,bg='mountain',opt=MT,beams=[beam(900,.3,w=520,a=.5)],actors=[P('mosesOld',900,face=.3,**hold_rod(merge(emo(.2,'awe',1),gaze(.3,'up'))))])
# ---- L20 eagles' wings
c=cu(20,"eagles'",'kingdom');a=c[0]
SS(c,0,bg='mountain',opt=MT,beams=[beam(900,.2,w=560,a=.5)],actors=[P('mosesOld',900,face=.2,**hold_rod(merge(emo(.2,'awe',1),gaze(.3,'up'))))])
a=c[1]
SS(c,1,bg='mountain',opt=MT,grade='glory',sym=[{'k':'dove','t0':.3,'t1':c[2]-a-.3,'x':960,'y':350,'s':1.3}],props=[lab(960,170,1.2,'CARRIED ON EAGLES’ WINGS',la(.3,c[2]-a-.2))],actors=[P('mosesOld',900,face=.2,**hold_rod(merge(emo(.2,'awe',1))))])
a=c[2]
SS(c,2,bg='mountain',opt=MT,grade='glory',sym=[{'k':'crown','t0':.4,'t1':B[21]-a-.3,'x':960,'y':350,'s':1.2}],props=[lab(960,170,1.1,'A KINGDOM OF PRIESTS · A HOLY NATION',la(.4,B[21]-a-.2))],actors=[P('mosesOld',900,face=.2,**hold_rod(merge(emo(.2,'awe',1))))])
# ---- L21 people answer
c=cu(21,'moses');a=c[0]
SS(c,0,bg='mountain',opt=MT,grade='joy',props=[lab(960,170,1.0,'ALL THAT THE LORD HAS SAID, WE WILL DO',la(.3,c[1]-a-.2))],actors=crowd(A,CH[:8],500,1700,rows=3,y0=840,s0=.75,ds=.08,face=-.1,seed=21,mood=[[0,'joy']],hands_up=.8))
SS(c,1,bg='sea',opt=dict(DAY,river=1),props=[{'t':'river','x':960,'y':985,'s':1}],actors=[P('hebMother',700,kneel=[[0,0],[.8,1]],**merge(emo(.3,'hope',1))),P('hebWorker',1000,kneel=[[0,0],[.9,1]],**merge(emo(.3,'hope',1))),P('childA',1250,s=.6,**merge(emo(.4,'joy',1))),P('mosesOld',1550,face=-.8,**hold_rod(merge(emo(.3,'awe',.9))))])
# ---- L22 third day
c=cu(22,'thunder','trumpet');a=c[0]
SS(c,0,bg='mountain',opt=DAWN,actors=crowd(A,CH[:6],500,1500,rows=2,y0=850,s0=.8,ds=.08,face=.3,seed=22,mood=[[0,'worry']]))
a=c[1];wl=WW(22,'lightning',a)
SS(c,1,bg='mountain',opt=NGT,grade='dread',tint='rgba(10,14,40,.4)',roll=1.8,props=[{'t':'bolt','x':[[0,600],[2.5,1300]],'a':[[0,0],[wl-.05,0],[wl,1],[wl+.3,0],[wl+.9,1],[wl+1.2,0]]},{'t':'bolt','x':1400,'a':[[0,0],[.1,1],[.4,0]]},lab(960,170,1.2,'THUNDER AND LIGHTNING',la(.1,c[2]-a-.2))],actors=[P('hebMother',700,face=.5,**merge(emo(.3,'fear',1),gest(.6,'shield',2.0))),P('hebWorker',1000,face=.5,**merge(cower(.4)))])
a=c[2]
SS(c,2,bg='mountain',opt=NGT,grade='dread',tint='rgba(10,14,40,.4)',props=[lab(960,170,1.3,'A LOUD TRUMPET',la(.1,B[23]-a-.2))],actors=crowd(A,CH[:6],500,1500,rows=2,y0=850,s0=.8,ds=.08,face=.3,seed=22,mood=[[0,'fear']]))
SS(c,3,bg='mountain',opt=NGT,grade='dread',actors=[]) if False else None
# ---- L23 mountain shakes
c=cu(23,'smoke','shook');a=c[0]
SS(c,0,bg='mountain',opt=NGT,grade='dread',actors=[A('mosesOld',s=.8,y=Y,x=500,face=.9,hold='rod',**merge(emo(.3,'awe',1),gaze(.3,'up'))),P('hebWorker',250,s=.8,face=.9,**merge(cower(.4)))],props=[])
a=c[1]
SS(c,1,bg='mountain',opt=NGT,grade='dread',props=[{'t':'cpillar','x':1100,'y':930,'s':1.1,'g':1},lab(960,170,1.2,'THE LORD CAME DOWN IN FIRE',la(.3,c[2]-a-.2))],actors=[A('mosesOld',s=.8,y=Y,x=500,face=.9,hold='rod',**merge(emo(.3,'awe',1),gaze(.3,'up'))),P('hebWorker',250,s=.8,face=.9,**merge(cower(.4)))])
a=c[2]
SS(c,2,bg='mountain',opt=NGT,grade='dread',shake=[[0,3],[B[24]-a,9]],roll=-2.2,props=[{'t':'cpillar','x':1100,'y':930,'s':1.1,'g':1},lab(960,170,1.3,'THE WHOLE MOUNTAIN SHOOK',la(.1,B[24]-a-.2))],actors=[P('hebMother',560,face=.5,**merge(cower(.2))),P('hebWorker',860,face=.5,**merge(emo(.3,'fear',1),gest(.6,'facehands',2.0))),P('childA',1500,s=.6,face=-.5,**merge(emo(.3,'fear',1)))])
# ---- L24 God calls Moses
c=cu(24,'and');a=c[0]
SS(c,0,bg='mountain',opt=NGT,grade='dread',beams=[beam(1100,.2,w=560,a=.5)],props=[{'t':'cpillar','x':1100,'y':930,'s':1.1,'g':1}],actors=[P('mosesOld',640,face=.9,**hold_rod(merge(emo(.2,'awe',1),gaze(.3,'up'),gest(.6,'point',1.8))))])
SS(c,1,bg='mountain',opt=NGT,sil=1,grade='glory',beams=[beam(1100,.3,w=700,a=.6)],sym=[{'k':'lamp','t0':.3,'t1':B[25]-c[1]-.3,'x':1100,'y':300,'s':1.2}],actors=[walkA('mosesOld',300,1050,.4,B[25]-c[1]-.3,s=.8,**hold_rod())])
# ---- cards (lines 25..33)
JD={'bg':'mountain','opt':MT,'beams':[beam(960,.1,w=560,a=.5)],'actors':[{'char':'mosesOld','seed':.2,'s':1.0,'y':925,'x':900,'face':.4,'smile':.3,'hold':'rod'}]}
JM={'bg':'camp','opt':DAWN,'actors':[{'char':'hebMother','seed':.3,'s':1.0,'y':925,'x':720,'face':.6,'smile':.6},{'char':'childA','seed':.5,'s':.6,'y':925,'x':960,'face':.6,'smile':.8}]}
JH={'bg':'mountain','opt':MT,'actors':[{'char':'mosesOld','seed':.2,'s':.9,'y':925,'x':900,'face':.9,'hold':'rod'},{'char':'aaron','seed':.4,'s':.9,'y':925,'x':720,'face':.9},{'char':'b3','seed':.6,'s':.9,'y':925,'x':1080,'face':-.9}]}
JQ={'bg':'wild','opt':HARSH,'props':[{'t':'trough','x':1200,'y':960,'s':1.3,'dr':1}],'actors':[{'char':'hebWorker','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'mountain','opt':MT,'beams':[beam(960,.1,w=560,a=.5)],'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[25],B[26],{'kind':'verse','ref':'EXODUS 19:4','text':'Ye have seen what I did unto the Egyptians, and how I bare you on eagles’ wings, and brought you unto myself.'})
card(B[26],B[27],{'kind':'point','tag':'APPLICATION 1','head':'God turns bitter into sweet','sub':'When life is hard, call out to Him. He is the Lord who heals you.','under':JQ})
card(B[27],B[28],{'kind':'point','tag':'APPLICATION 2','head':'God gives what we need, one day at a time','sub':'Manna every morning. Jesus taught us to pray, Give us this day our daily bread.','under':JM})
card(B[28],B[29],{'kind':'point','tag':'APPLICATION 3','head':'We need each other','sub':'Aaron and Hur held up Moses’ hands. Who can you hold up today?','under':JH})
card(B[29],B[30],{'kind':'point','tag':'A QUESTION FOR YOU','head':'Where do you need God to make the bitter sweet?','under':JQ})
card(B[30],B[31],{'kind':'point','head':'You are never alone.\nGod is carrying you,\neven on eagles’ wings.','under':JN})
card(B[31],B[32],{'kind':'prayer'})
card(B[32],B[33],{'kind':'preview','day':'DAY 21','gen':'EXODUS 20–24','sub':'The Ten Commandments, and a promise on the mountain.'})
card(B[33],B[34],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day20.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day20.json','w'))
print(len(SC),'scenes; dur',DUR)
