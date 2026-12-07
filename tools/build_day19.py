import json,math,random,sys
sys.path.insert(0,'/home/claude/proto')
from beats import *
from camera import narr_cut
D='/root/faceless-shorts/day19/data/'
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
# ---- L0 hook
c=cu(0,'morning');a=c[0]
SS(c,0,bg='desert',opt=NGT,actors=[P('hebSlave1',700,s=.95,**merge(emo(0,'weary',1))),P('hebSlave2',1000,s=.9,**merge(emo(0,'weary',1))),P('hebWorker',1300,s=.9,**merge(emo(0,'weary',1)))],props=[{'t':'bricks','x':1700,'y':935,'s':1.3}])
SS(c,1,bg='desert',opt=DAWN,grade='joy',actors=crowd(A,CH[:6],300,1700,rows=2,y0=860,s0=.7,ds=.12,face=-.15,seed=3,mood=[[0,'joy']],hands_up=.4))
# L1
a=B[1];sea=wk(1,'sea',0,a)
S(B[1],B[2],nocut=1,bg='sea',opt=DAY,props=[lab(960,170,1.3,'THE SEA',la(sea-.1,sea+2.4)),CHR(260,0,0,.5,a=1)],actors=[P('mosesOld',1300,face=-.2,**hold_rod(merge(emo(.2,'worry',.9),gaze(.3,200),gest(sea,'point',1.6))))])
card(B[2],B[3],{'kind':'title','day':'DAY 19','sub':'EXODUS 10–14  ·  THE NIGHT OF PASSOVER'})
# L3 recap
a=B[3];wd=wk(3,'would',0,a)
S(B[3],B[4],nocut=1,bg='throne',opt=PAL,props=[TH(),{'t':'frog','x':900,'y':925,'s':.9,'seed':1},{'t':'frog','x':1000,'y':940,'s':.8,'seed':2}],
 actors=[KING(**merge(emo(.2,'anger',.9),gest(wd,'fist',1.4))),P('mosesOld',560,**hold_rod(merge(emo(.3,'resolve',.9)))),P('aaron',300,**merge(emo(.3,'worry',.8)))])
# L4
c=cu(4,'but','warned');a=c[0]
SS(c,0,bg='throne',opt=PAL,props=[TH()],actors=[KING(**merge(emo(.2,'anger',.8))),A('egOfficial',s=.95,y=Y,x=620,face=.9,**merge(emo(.2,'plead',1),gest(.5,'plead',2.4))),A('egOfficial',s=.9,y=Y,x=400,face=.9,**merge(emo(.3,'fear',1),gest(.9,'facehands',1.8)))])
SS(c,1,bg='throne',opt=PAL,props=[TH()],actors=[KING(**merge(emo(0,'pride',1),gest(.3,'point',1.6))),A('egOfficial',s=.95,y=Y,x=620,face=.9,**merge(emo(0,'worry',1)))])
a=c[2];lo=WW(4,'locusts',a)
SS(c,2,bg='desert',opt=HARSH,props=[{'t':'swarm','x':1400,'y':380,'s':[[0,.01],[lo-.1,.01],[lo+.5,1.0]],'n':70,'col':'#6a4a1c','rad':300,'a':1},lab(960,170,1.4,'LOCUSTS',la(lo-.1,B[5]-a-.2))],
 actors=[P('mosesOld',700,**hold_rod(merge(emo(.2,'resolve',1),gest(.6,'point',1.8),emo(lo,'fear',.8)))),P('aaron',420,**merge(emo(.3,'worry',.8)))])
# L5
c=cu(5,'morning','they');a=c[0]
SS(c,0,bg='wild',opt=NGT,actors=[P('mosesOld',960,face=.4,**hold_rod(merge(emo(.2,'resolve',1),gaze(.3,'up'),gest(.8,'handsup',2.6))))])
a=c[1];th2=WW(5,'thick',a)
SS(c,1,bg='field',opt=HARSH,tint='rgba(14,10,0,.42)',props=[{'t':'swarm','x':960,'y':330,'s':[[0,.01],[.3,1.4]],'n':130,'col':'#5a3c14','rad':700,'a':1}],
 actors=[P('hebMother',700,s=.9,face=.5,**merge(emo(.4,'fear',1),gest(.8,'shield',2.4))),P('childA',900,s=.6,face=.5,**merge(emo(.5,'fear',1))),P('hebWorker',1250,s=.9,face=-.5,**merge(emo(.4,'shock',1),gest(.7,'shield',2.4)))])
a=c[2];dk=WW(5,'every',a)
SS(c,2,bg='field',opt=HARSH,tint='rgba(14,10,0,.3)',props=[{'t':'wheat','x':300+i*260,'y':960+(i%2)*14,'s':1.2,'g':[[0,1],[.8+i*.2,1],[1.8+i*.2,0]],'a':1} for i in range(6)]+[{'t':'sapling','x':560+i*500,'y':925,'s':1.1,'g':[[0,1],[1.5+i*.5,1],[2.5+i*.5,0]]} for i in range(3)]+[{'t':'swarm','x':960,'y':420,'s':1.3,'n':110,'col':'#5a3c14','rad':650,'a':1}],
 actors=[A('egOfficial',s=.95,y=Y,x=960,face=-.9,**merge(emo(.5,'grief',1),gest(1.0,'facehands',2.5)))])
# L6
c=cu(6,'moses','but');a=c[0]
SS(c,0,bg='throne',opt=PAL,props=[TH()],actors=[KING(**merge(emo(.1,'plead',1),gest(.6,'chest',1.8),gest(2.6,'plead',2.4))),P('mosesOld',620,**hold_rod(merge(emo(0,'suspicion',.8),gaze(.3,'pharaohN')))),P('aaron',380,**merge(emo(0,'worry',.7)))])
a=c[1];pr=WW(6,'prayed',a);ws_=WW(6,'west',a)
SS(c,1,bg='sea',opt=DAY,props=[{'t':'swarm','x':[[0,900],[ws_-.2,900],[ws_+4.6,2150]],'y':420,'s':1.1,'n':90,'col':'#5a3c14','rad':330,'a':1}],actors=[P('mosesOld',600,face=.2,**hold_rod(merge(emo(.1,'worry',.8),gest(.3,'plead',2.4),gaze(.3,'up'),emo(ws_,'relief',.9))))])
SS(c,2,bg='throne',opt=PAL,props=[TH()],actors=[KING(**merge(emo(0,'relief',.6),emo(.8,'anger',1),gest(1.0,'fist',1.6))),P('mosesOld',620,**hold_rod(merge(emo(.5,'sad',.9))))])
# L7 darkness
c=cu(7,'no','but');a=c[0]
SS(c,0,bg='desert',opt=NGT,tint=DARK,props=[lab(960,170,1.2,'THREE DAYS OF DARKNESS',la(.3,c[1]-a-.2))],actors=[A('egOfficial',s=.95,y=Y,x=700,face=.9,**merge(emo(.2,'fear',1),gest(.5,'reach',2.5))),A('egSoldier',s=.95,y=Y,x=1200,face=-.9,**merge(emo(.2,'shock',1),gest(.9,'reach',2.5)))])
SS(c,1,bg='interior',opt=NGT,tint=DARK,actors=[A('egMaid',s=.95,y=Y,x=700,face=.5,sit=[[0,1]],**merge(emo(0,'fear',1))),A('egOfficial',s=.95,y=Y,x=1200,face=-.5,sit=[[0,1]],**merge(emo(0,'worry',1),gaze(0,'down')))])
a=c[2];lt=WW(7,'light',a)
SS(c,2,bg='camp',opt=DAWN,grade='glory',beams=[beam(960,.2,w=700,a=.5)],props=[lab(960,170,1.3,'LIGHT IN GOSHEN',la(.3,B[8]-a-.2))],actors=[P('hebMother',700,face=.4,**merge(emo(.3,'awe',1),gaze(.3,'up'))),P('childA',900,s=.6,face=-.3,**merge(emo(.4,'joy',1))),P('hebWorker',1250,face=-.4,**merge(emo(lt,'joy',1)))])
# L8
c=cu(8,'and');a=c[0];gt=WW(8,'get',a);sg=WW(8,'sight',a)
SS(c,0,bg='throne',opt=HARSH,props=[TH()],actors=[KING(talk=[[at(8,'pharaoh')-a,c[1]-a-.2]],**merge(emo(.1,'anger',1),gest(sg-.4,'point',1.6))),P('mosesOld',620,**hold_rod(merge(emo(.2,'resolve',.9)))),P('aaron',380,**merge(emo(.3,'worry',.8)))])
SS(c,1,bg='throne',opt=HARSH,props=[TH()],actors=[KING(**merge(emo(0,'anger',1))),P('mosesOld',620,talk=[[.2,B[9]-c[1]-.3]],**hold_rod(merge(emo(.2,'resolve',1),gest(.6,'open_palms',1.6) if False else gest(.6,'plead',1.4))))])
# L9
c=cu(9,'midnight','but');a=c[0]
SS(c,0,bg='mountain',opt=DAY,beams=[beam(960,.3,w=520,a=.5)],actors=[P('mosesOld',960,face=.3,**hold_rod(merge(emo(.2,'awe',1),gaze(.3,'up'),emo(WW(9,'last',a),'worry',1))))])
a=c[1];cr=WW(9,'cry',a)
SS(c,1,bg='gate',opt=NGT,grade='dread',props=[lab(960,170,1.2,'EVERY FIRSTBORN SON',la(.3,cr-.2)),lab(960,170,1.3,'A LOUD CRY',la(cr-.1,c[2]-a-.2))],actors=[A('egOfficial',s=.95,y=Y,x=800,face=.3,**merge(emo(.3,'fear',1),gaze(.4,'up'))),A('egMaid',s=.95,y=Y,x=1150,face=-.3,**merge(emo(.5,'grief',1),gest(cr,'mourn',2.5)))])
a=c[2]
SS(c,2,bg='camp',opt=NGT,props=[lab(960,170,1.0,'NOT EVEN A DOG WILL BARK',la(.5,B[10]-a-.2)),{'t':'sheep','x':1500,'y':965,'s':1.1,'seed':2}],actors=[P('hebMother',760,face=.3,**merge(emo(.3,'relief',1))),P('hebWorker',1060,face=-.3,**merge(emo(.4,'hope',1)))])
# L10
c=cu(10,'every','sunset');a=c[0]
SS(c,0,bg='camp',opt=DAWN,props=[lab(960,170,1.2,'A WAY TO BE SAFE',la(.3,c[1]-a-.2))],actors=[P('hebMother',700,face=.4,**merge(emo(.2,'hope',1),gest(.6,'beckon',1.6))),P('childA',1000,s=.6,face=-.3,**merge(emo(.3,'joy',1))),P('hebWorker',1300,face=-.4,**merge(emo(.2,'hope',1)))])
a=c[1];lm=WW(10,'lamb',a)
SS(c,1,bg='camp',opt=DAY,props=[pp(lm-.2,1150,965,1.5,'lamb',seed=1),lab(960,170,1.3,'A LAMB WITH NO FLAW',la(lm-.1,c[2]-a-.2))],actors=[P('hebWorker',760,face=.8,**merge(emo(.2,'hope',1),gest(lm,'point',1.8))),P('hebMother',480,s=.9,face=.6,**merge(emo(.3,'neutral',1)))])
a=c[2];sd=WW(10,'sides',a);tp=WW(10,'top',a)
SS(c,2,bg='camp',opt=SUN,props=[{'t':'door','x':1200,'y':925,'s':1.5,'g':[[0,0],[sd,0],[sd+1.3,.7],[tp-.1,.7],[tp+.8,1]]}],actors=[P('hebWorker',700,face=.9,**merge(emo(.2,'resolve',1),gest(sd,'point',2.4))),P('hebMother',480,s=.9,face=.9,**merge(emo(.3,'hope',.8)))])
# L11
c=cu(11,('hurry',1.4));a=c[0];ye=WW(11,'yeast',a)
SS(c,0,bg='interior',opt=NGT,props=[{'t':'flame','x':960,'y':985,'s':.9,'fire':1},pp(ye-.5,760,965,1.4,'bread'),lab(960,170,1.3,'BREAD WITHOUT YEAST',la(ye-.2,c[1]-a-.2))],actors=[P('hebWorker',640,face=.7,sit=[[0,1]],**merge(emo(.2,'hope',.8))),P('hebMother',1280,face=-.7,sit=[[0,1]],**merge(emo(.3,'hope',.8))),P('childA',1450,s=.6,face=-.7,sit=[[0,1]])])
a=c[1];rd=WW(11,'ready',a)
SS(c,1,bg='interior',opt=NGT,props=[lab(960,170,1.3,'READY TO GO',la(rd-.2,B[12]-a-.2))],actors=[P('hebWorker',700,face=.9,hold='crook',**merge(emo(.2,'worry',.8),gaze(.3,2200))),P('hebMother',1000,s=.9,face=.9,**merge(emo(.3,'worry',.8),gaze(.3,2200))),P('childA',1250,s=.6,face=.9,**merge(gaze(.3,2200))),P('hebSlave1',1500,face=.9,hold='crook',**merge(emo(.3,'resolve',.8)))])
# L12
c=cu(12,'so');a=c[0];ps=WW(12,'pass',a)
SS(c,0,bg='camp',opt=NGT,beams=[beam(1200,.3,w=600,a=.5)],props=[{'t':'door','x':1200,'y':925,'s':1.5,'g':1},lab(960,170,1.3,'I WILL PASS OVER YOU',la(ps-.2,c[1]-a-.2))],actors=[P('hebWorker',700,face=.8,**merge(emo(.2,'awe',1),gaze(.3,'up')))])
a=c[1]
SS(c,1,bg='camp',opt=NGT,grade='glory',props=[{'t':'door','x':1450,'y':925,'s':1.3,'g':1}],actors=[P('hebMother',760,s=.95,face=.8,link=[[.6,B[13]-a-.3,'hug','childA']],**merge(emo(.3,'relief',1))),P('childA',880,s=.6,face=-.8,link=[[.6,B[13]-a-.3,'hug','hebMother']]),P('hebWorker',1100,face=.8,**merge(emo(.4,'resolve',1),gest(.8,'chest',1.6)))])
# L13
c=cu(13,'from',('prisoner',.6),'great','but');a=c[0]
SS(c,0,bg='night',opt=NGT,grade='dread',shake=[[0,0],[.3,0],[.38,9],[1.0,0]],beams=[beam(960,.2,w=600,a=.45)],props=[lab(960,170,1.3,'MIDNIGHT',la(.2,c[1]-a-.2))],actors=[A('egMaid',s=.95,y=Y,x=800,face=.4,**merge(emo(.6,'shock',1),gaze(.6,'up'))),A('egOfficial',s=.95,y=Y,x=1150,face=-.4,**merge(emo(.8,'shock',1)))])
a=c[1]
SS(c,1,bg='throne',opt=NGT,grade='dread',props=[TH()],actors=[KING(**merge(emo(.3,'grief',1),gest(.8,'facehands',2.4))),A('childB',s=.6,y=Y,x=800,face=.5,slain=1,**merge(lie_down(.3))),A('egQueen',s=.95,y=Y,x=560,face=.7,**merge(emo(.5,'grief',1),gest(1.0,'mourn',2.5)))])
SS(c,2,bg='prison',opt=NGT,grade='dread',props=[lab(960,170,1.2,'IN THE DUNGEON',la(.3,c[3]-c[2]-.2))],actors=[A('elderBent',s=.95,y=Y,x=900,face=.4,**merge(emo(.3,'grief',1),gest(.8,'facehands',2.4)))])
SS(c,3,bg='gate',opt=NGT,grade='dread',props=[lab(960,170,1.3,'A GREAT CRY',la(.2,c[4]-c[3]-.2))],actors=[A('egMaid',s=.95,y=Y,x=700,face=.4,**merge(emo(.2,'grief',1),gest(.5,'mourn',2.4))),A('egOfficial',s=.95,y=Y,x=980,face=-.4,**merge(emo(.3,'grief',1),gest(.9,'facehands',2.4))),A('egSoldier',s=.95,y=Y,x=1280,face=-.4,**merge(emo(.4,'grief',1)))])
SS(c,4,bg='camp',opt=NGT,grade='glory',props=[{'t':'door','x':1250,'y':925,'s':1.5,'g':1}],actors=[P('hebMother',700,face=.5,**merge(emo(.2,'relief',1))),P('hebWorker',950,face=.4,**merge(emo(.4,'joy',.9),gest(1.0,'chest',1.6))),P('childA',540,s=.6,face=.5,**merge(emo(.3,'joy',1)))])
# L14
c=cu(14,'get','even');a=c[0]
SS(c,0,bg='throne',opt=NGT,props=[TH()],actors=[KING(**merge(emo(.2,'grief',1),gest(.8,'beckon',1.6))),walkA('mosesOld',-100,640,.1,2.4,**hold_rod()),walkA('aaron',-300,380,.2,2.5)])
SS(c,1,bg='throne',opt=NGT,props=[TH()],actors=[KING(**merge(emo(0,'grief',1),emo(.5,'anger',.7),gest(.4,'point',1.6))),P('mosesOld',640,**hold_rod(merge(emo(0,'resolve',.9)))),P('aaron',380,**merge(emo(0,'worry',.7)))])
SS(c,2,bg='gate',opt=NGT,actors=[A('egOfficial',s=.95,y=Y,x=700,face=.9,**merge(emo(.2,'plead',1),gest(.5,'beckon',2.0))),A('egMaid',s=.95,y=Y,x=980,face=.9,**merge(emo(.3,'plead',1),gest(.8,'plead',2.0))),P('hebWorker',1350,face=-.9,hold='crook',**merge(emo(.4,'hope',.9)))])
# L15
c=cu(15,'about','they');a=c[0];fr=WW(15,'four',a)
SS(c,0,bg='desert',opt=DAWN,grade='joy',props=[lab(960,170,1.3,'430 YEARS',la(fr-.1,c[1]-a-.2))],actors=walkers(CH[:7],-100,1500,.2,6.5,s=.85))
a=c[1];sx=WW(15,'six',a)
SS(c,1,bg='desert',opt=DAWN,grade='joy',props=[lab(960,170,1.3,'600,000 MEN',la(sx-.1,c[2]-a-.2)),{'t':'sheep','x':400,'y':965,'s':1.0,'seed':1},{'t':'donkey','x':1500,'y':925,'s':1.2,'face':1,'load':1,'mv':1,'ph':[[0,0],[6,6]]}],actors=walkers(CH,-200,1700,.1,5.5,s=.75,dx=70,rows=3))
a=c[2]
SS(c,2,bg='desert',opt=DAWN,props=[{'t':'coffin','x':[[0,500],[B[16]-a,1500]],'y':925,'s':1.0},lab(960,170,1.2,'THE BONES OF JOSEPH',la(.8,B[16]-a-.2))],actors=[walkA('hebWorker',400,1400,0,B[16]-a,s=.95,hold='crook'),walkA('hebSlave1',620,1620,0,B[16]-a,s=.95),walkA('mosesOld',300,1300,0,B[16]-a,**hold_rod())])
# L16
c=cu(16,'day',('night',.5));a=c[0]
SS(c,0,bg='desert',opt=DAY,actors=walkers(CH[:5],0,1200,.1,4.0,s=.85)+[P('mosesOld',1500,face=-.4,**hold_rod(merge(emo(.3,'awe',.9),gaze(.4,'up'))))])
a=c[1]
SS(c,1,bg='desert',opt=DAY,props=[{'t':'cpillar','x':1300,'y':960,'s':.85,'g':0},lab(960,170,1.2,'PILLAR OF CLOUD',la(.8,c[2]-a-.2))],actors=walkers(CH[:5],-100,1000,.1,6.0,s=.85))
a=c[2];nv=WW(16,'never',a)
SS(c,2,bg='desert',opt=NGT,props=[{'t':'cpillar','x':1250,'y':960,'s':.85,'g':1},lab(960,170,1.2,'PILLAR OF FIRE',la(.5,nv-.3)),lab(960,170,1.2,'IT NEVER LEFT THEM',la(nv-.1,B[17]-a-.2))],actors=[P('hebWorker',800,face=.6,sit=[[0,1]],**merge(emo(.3,'awe',.9))),P('hebMother',1000,s=.9,face=.6,sit=[[0,1]]),P('childA',1150,s=.6,face=.6,sit=[[0,1]])])
# L17
c=cu(17,'so');a=c[0];sl=WW(17,'slaves',a)
SS(c,0,bg='throne',opt=HARSH,props=[TH()],actors=[KING(**merge(emo(.2,'anger',1),gest(sl,'point',1.6))),A('egOfficial',s=.95,y=Y,x=640,face=.9,**merge(emo(.3,'worry',.8)))])
a=c[1];sx=WW(17,'six',a)
SS(c,1,bg='desert',opt=HARSH,props=[CHR(-300+ -i*330 if False else 200+i*400,0,1,.8,**{}) for i in range(0)]+[dict(CHR(0,0,1,.9),x=[[0,-500],[B[18]-a,1900]]),dict(CHR(0,0,1,.8),x=[[0,-900],[B[18]-a,1600]],y=900),dict(CHR(0,0,1,.7),x=[[0,-1300],[B[18]-a,1400]],y=880),lab(960,170,1.3,'600 CHARIOTS',la(sx-.1,B[18]-a-.2))],actors=[])
# L18
c=cu(18,'they');a=c[0];sa=WW(18,'sea',a);ar=WW(18,'army',a)
SS(c,0,bg='sea',opt=DAY,props=[lab(960,170,1.3,'THE SEA',la(sa-.1,ar-.2)),dict(CHR(200,0,0,.45),a=[[0,0],[ar,0],[ar+.4,1]]),dict(CHR(380,0,0,.4),a=[[0,0],[ar+.1,0],[ar+.5,1]])],actors=[P('mosesOld',1250,face=.2,**hold_rod(merge(emo(.2,'worry',.9),gaze(.3,1900)))),P('hebMother',1500,s=.9,face=.3,**merge(emo(.5,'fear',1))),P('hebWorker',1700,face=.3,**merge(emo(.4,'fear',1)))])
a=c[1]
SS(c,1,bg='sea',opt=DAY,actors=[P('mosesOld',1000,face=-.8,**hold_rod(merge(emo(.2,'worry',.9)))),P('hebWorker',1300,face=-.8,**merge(emo(0,'anger',1),gest(.3,'point',1.8))),P('hebMother',1550,s=.9,face=-.8,**merge(emo(0,'fear',1),gest(.5,'plead',1.8))),P('hebSlave1',1780,s=.9,face=-.8,**merge(emo(.1,'fear',1),gest(.7,'fist',1.6)))])
# L19
c=cu(19,'stand','lord');a=c[0]
SS(c,0,bg='sea',opt=DAY,props=[lab(960,170,1.3,'DO NOT BE AFRAID',la(.5,c[1]-a-.2))],actors=[P('mosesOld',900,face=-.2,**hold_rod(merge(emo(.2,'resolve',1),gest(.6,'bless',1.8) if False else gest(.6,'plead',1.8)))),P('hebWorker',1300,face=-.8,**merge(emo(0,'fear',.8))),P('hebMother',1550,s=.9,face=-.8,**merge(emo(0,'fear',.8)))])
a=c[1]
SS(c,1,bg='sea',opt=DAY,props=[lab(960,170,1.3,'STAND STILL',la(.2,c[2]-a-.2))],actors=[P('mosesOld',900,face=-.2,**hold_rod(merge(emo(.2,'resolve',1),gest(.4,'point',1.8)))),P('hebWorker',1300,face=-.8,**merge(emo(.6,'hope',.8))),P('hebMother',1550,s=.9,face=-.8,**merge(emo(.8,'hope',.8)))])
a=c[2]
SS(c,2,bg='sea',opt=DAY,beams=[beam(900,.3,w=520,a=.5)],props=[lab(960,170,1.0,'THE LORD WILL FIGHT FOR YOU',la(.2,B[20]-a-.2))],actors=[P('mosesOld',900,face=.2,**hold_rod(merge(emo(.2,'awe',1),gaze(.3,'up'),gest(.5,'handsup',2.4)))),P('hebWorker',1300,face=-.5,**merge(emo(.6,'awe',.8)))])
# L20
c=cu(20,'pillar','it');a=c[0];lf=WW(20,'lift',a);st=WW(20,'stretch',a)
SS(c,0,bg='sea',opt=DAY,beams=[beam(900,.3,w=520,a=.5)],actors=[A('mosesOld',s=1.0,y=Y,x=900,face=.9,hold='rod',aw=[[0,1]],armN=[[0,[150,-20]],[lf-.4,[150,-20]],[lf+.2,[200,-200]],[st+.4,[230,-90]]],armF=[[0,[60,-30]],[st,[200,-80]]],**merge(emo(.2,'awe',1),gaze(.3,'up'))),P('hebWorker',1400,face=-.5,**merge(emo(.5,'awe',.8)))])
a=c[1]
SS(c,1,bg='sea',opt=DAY,props=[{'t':'cpillar','x':[[0,1500],[2.5,820]],'y':960,'s':.9,'g':0},dict(CHR(200,0,0,.45)),dict(CHR(400,0,0,.4)),lab(960,170,1.2,'BETWEEN THEM AND THE ARMY',la(1.5,c[2]-a-.2))],actors=[P('hebWorker',1300,face=-.5,**merge(emo(.5,'awe',.9))),P('hebMother',1550,s=.9,face=-.5,**merge(emo(.6,'awe',.9))),P('hebSlave1',1750,s=.9,face=-.5)])
a=c[2];lg=WW(20,'light',a)
SS(c,2,bg='sea',opt=NGT,props=[{'t':'cpillar','x':820,'y':960,'s':.9,'g':1},lab(960,170,1.3,'LIGHT FOR ISRAEL',la(lg-.1,B[21]-a-.2))],actors=[A('egSoldier',s=.95,y=Y,x=300,face=.9,hold='spear',**merge(emo(.2,'fear',1),gest(.6,'reach',2.4))),A('egSoldier',s=.9,y=Y,x=520,face=.9,**merge(emo(.3,'worry',1))),P('hebWorker',1300,face=-.5,**merge(emo(.4,'hope',.9))),P('hebMother',1550,s=.9,face=-.5,**merge(emo(.5,'joy',.8)))])
# L21
c=cu(21,'all',('split',.4));a=c[0]
SS(c,0,bg='sea',opt=NGT,actors=[A('mosesOld',s=1.0,y=Y,x=960,face=.9,hold='rod',aw=[[0,1]],armN=[[0,[150,-20]],[.2,[250,-110]]],armF=[[0,[60,-30]],[.2,[200,-90]]],**merge(emo(.2,'resolve',1)))])
SS(c,1,bg='sea',opt=NGT,actors=[A('mosesOld',s=1.0,y=Y,x=960,face=.9,hold='rod',aw=[[0,1]],armN=[[0,[250,-110]]],armF=[[0,[200,-90]]],tilt=tremble(0,6,.02,.3),**merge(emo(0,'awe',1),gaze(.3,'up')))])
a=c[2];sp=WW(21,'split',a)
SS(c,2,bg='sea',opt=dict(DAWN,parted=1),grade='glory',props=[lab(960,170,1.3,'A WALL OF WATER',la(sp+.3,B[22]-a-.2))],actors=[A('mosesOld',s=.8,y=Y-20,x=960,face=.9,hold='rod',aw=[[0,1]],armN=[[0,[250,-110]]],armF=[[0,[200,-90]]],**merge(emo(sp,'awe',1)))])
# L22
a=B[22]
S(B[22],B[23],nocut=1,bg='sea',opt=dict(DAWN,parted=1),grade='joy',props=[lab(960,170,1.3,'ON DRY GROUND',la(.4,B[23]-a-.3))],actors=walkers(['mosesOld','hebWorker','hebMother','childA','hebSlave1'],660,1260,.1,4.5,s=.6,dx=60,y0=900))
# L23
c=cu(23,'but','soldiers');a=c[0]
SS(c,0,bg='sea',opt=dict(NGT,parted=1),props=[dict(CHR(0,0,1,.5),x=[[0,-200],[c[1]-a,850]],y=900),dict(CHR(0,0,1,.45),x=[[0,-100],[c[1]-a,1100]],y=890)],actors=[])
a=c[1];wh=WW(23,'wheels',a)
SS(c,1,bg='sea',opt=dict(DAWN,parted=1),shake=[[0,0],[wh,0],[wh+.05,8],[wh+.6,0]],props=[dict(CHR(850,0,0,.85),y=905),dict(CHR(1100,0,0,.8),y=900),lab(960,170,1.3,'WHEELS STUCK',la(wh-.1,c[2]-a-.2))],actors=[])
SS(c,2,bg='sea',opt=dict(DAWN,parted=1),grade='dread',props=[dict(CHR(1000,0,0,.5),y=895)],actors=[A('egSoldier',s=.7,y=900,x=700,face=-.9,**merge(emo(.2,'fear',1),gest(.4,'recoil',1.4))),A('egSoldier',s=.65,y=890,x=860,face=-.9,**merge(emo(.3,'fear',1),gest(.7,'point',2.0))),A('egOfficial',s=.65,y=890,x=1060,face=-.9,**merge(emo(.5,'fear',1),gest(.9,'facehands',1.8)))])
# L24
c=cu(24,'water',('not',.3));a=c[0]
SS(c,0,bg='sea',opt=dict(DAWN,parted=1),props=[dict(CHR(850,0,0,.7),y=905),dict(CHR(1100,0,0,.65),y=900)],actors=[A('egSoldier',s=.6,y=895,x=960,face=-.9,**merge(emo(.2,'fear',1))),A('mosesOld',s=.7,y=880,x=1250,face=-.9,hold='rod',aw=[[0,1]],armN=[[0,[150,-20]],[.4,[250,-110]]],armF=[[0,[60,-30]],[.4,[200,-90]]],**merge(emo(.3,'resolve',1)))])
a=c[1];rs=WW(24,'rushed',a);cv=WW(24,'covered',a)
SS(c,1,bg='sea',opt=dict(DAWN,parted=1),shake=[[0,0],[rs,0],[rs+.05,10],[rs+1.2,2],[cv+1.5,0]],props=[dict(CHR(850,0,0,.85),y=905),dict(CHR(1100,0,0,.8),y=900),{'t':'surge','x':960,'y':900,'dy':400,'s':1,'g':[[0,0],[rs-.1,0],[rs+.4,.25],[cv+.4,.8],[cv+1.6,1]]},lab(960,170,1.3,'THE WATER RUSHED BACK',la(rs-.2,c[2]-a-.2))],actors=[])
SS(c,2,bg='sea',opt=DAY,props=[lab(960,170,1.3,'NOT ONE WAS LEFT',la(.3,B[25]-c[2]-.2))],actors=[])
# L25
c=cu(25,'they');a=c[0]
SS(c,0,bg='sea',opt=DAWN,actors=[A('egSoldier',s=.9,y=Y,x=300,face=.5,slain=1,**merge(lie_down(.2))),A('egOfficial',s=.85,y=Y+10,x=560,face=.5,slain=1,**merge(lie_down(.4))),P('mosesOld',1200,face=-.6,**hold_rod(merge(emo(.3,'awe',1)))),P('hebWorker',1450,face=-.6,**merge(emo(.4,'awe',1))),P('hebMother',1680,s=.9,face=-.6,**merge(emo(.5,'awe',1)))])
a=c[1]
SS(c,1,bg='sea',opt=DAWN,grade='glory',props=[lab(960,170,1.3,'THEY BELIEVED',la(.8,B[26]-a-.2))],actors=crowd(A,CH[:6],500,1700,rows=2,y0=860,s0=.7,ds=.12,face=-.1,seed=9,mood=[[0,'joy']],hands_up=.4))
# L26-34 cards
JD={'bg':'camp','opt':NGT,'props':[{'t':'door','x':1250,'y':925,'s':1.4,'g':1}],'actors':[{'char':'hebMother','seed':.3,'s':1.0,'y':925,'x':720,'face':.6,'smile':.6}]}
JS={'bg':'sea','opt':dict(DAWN,parted=1),'actors':[{'char':'mosesOld','seed':.2,'s':.8,'y':900,'x':960,'face':.9,'smile':.3,'hold':'rod'}]}
JP={'bg':'desert','opt':NGT,'props':[{'t':'cpillar','x':1400,'y':960,'s':.9,'g':1}],'actors':[{'char':'hebWorker','seed':.4,'s':1.0,'y':925,'x':760,'face':.6,'smile':.4}]}
JQ={'bg':'sea','opt':DAY,'actors':[{'char':'mosesOld','seed':.4,'s':1.0,'y':925,'x':960,'face':.2,'smile':.2,'hold':'rod'}]}
JN={'bg':'mountain','opt':PAL,'beams':[beam(960,.1,w=560,a=.5)],'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[26],B[27],{'kind':'verse','ref':'EXODUS 14:14','text':'The Lord shall fight for you, and ye shall hold your peace.'})
card(B[27],B[28],{'kind':'point','tag':'APPLICATION 1','head':'The blood of the lamb saves','sub':'It points to Jesus, the Lamb of God. When we trust Him, we are safe.','under':JD})
card(B[28],B[29],{'kind':'point','tag':'APPLICATION 2','head':'Stand still. God will make a way','sub':'Between the sea and the army, He can open a path where there is none.','under':JS})
card(B[29],B[30],{'kind':'point','tag':'APPLICATION 3','head':'God leads step by step','sub':'A cloud by day, a fire by night. He has promised never to leave us.','under':JP})
card(B[30],B[31],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What sea is in front of you right now?','under':JQ})
card(B[31],B[32],{'kind':'point','head':'You are never alone.\nGod is making a way for you,\neven when you cannot see it.','under':JN})
card(B[32],B[33],{'kind':'prayer'})
card(B[33],B[34],{'kind':'preview','day':'DAY 20','gen':'EXODUS 15–19','sub':'Bitter water, bread from heaven, and the mountain that shook.'})
card(B[34],B[35],{'kind':'subscribe'})

autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
json.dump({'scenes':SC},open('/root/proto/day19.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open('/root/proto/words_day19.json','w'))
print(len(SC),'scenes; dur',DUR)
