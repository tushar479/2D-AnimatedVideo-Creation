import json,math,random,sys
sys.path.insert(0,'/home/claude/proto')
from beats import *
from camera import narr_cut
D='/root/faceless-shorts/day17/data/'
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
# ---------------- L0 hook: basket on the river
a=B[0];ba=wk(0,'basket',0,a)
S(B[0],B[1],nocut=1,bg='camp',opt=DAWN,props=[RIV]+REEDS([260,420,1500,1700])+[{'t':'basket','x':[[0,900],[B[1]-B[0],1020]],'y':[[0,960],[B[1]-B[0],958]],'s':1.5}],
 actors=[P('girlA',1650,s=.5,y=905,face=-.9,**merge(gaze(0,900),emo(.6,'worry',.7)))])
# L1 God listening to every cry
a=B[1];li=wk(1,'listening',0,a);cr=wk(1,'cry',0,a)
S(B[1],B[2],nocut=1,bg='night',opt=NGT,beams=[beam(960,li-.3,w=520,a=.5)],
 actors=[P('hebSlave1',760,face=.4,**merge(emo(.3,'grief',.9),gest(cr-.6,'facehands',1.8))),P('hebMother',1160,face=-.4,s=.95,**merge(emo(.6,'grief',.8),gaze(li,'up'))),P('hebSlave2',1480,face=-.6,s=.9,**merge(emo(.8,'weary',.8)))])
card(B[2],B[3],{'kind':'title','day':'DAY 17','sub':'EXODUS 1–4  ·  THE STORY OF MOSES'})
# L3 recap: Joseph died
a=B[3];dd=wk(3,'died',0,a);sr=wk(3,'surely',0,a);T3=B[4]-B[3];BX=440;JX=600;JY=775;LX=680;LY=700
S(B[3],B[4],nocut=1,bg='chamber',opt=PAL,props=[{'t':'bed','x':BX,'y':925,'s':1.5,'dy':-300},{'t':'blanket','x':BX,'y':925,'s':1.5,'dy':300}],
 actors=[A('josephK',chain=1,s=1.0,face=.9,x=[[0,JX],[dd-.9,JX],[dd,LX]],y=[[0,JY],[dd-.9,JY],[dd,LY]],sit=[[0,1],[dd-.9,1],[dd-.4,0]],rot=[[0,0],[dd-.9,0],[dd,-1.5]],sq=[[0,0],[dd,1]],aw=[[0,1]],armN=[[0,[110,-60]],[dd-.9,[110,-60]],[dd,[20,100]]],armF=[[0,[60,-30]],[dd-.9,[60,-30]],[dd,[-20,100]]],talk=spk(3,'last','egypt')),
  P('judah',1250,face=-.9,s=.95,**merge(emo(dd-.5,'grief',.9),gest(dd,'mourn',2.0))),P('reuben',1500,face=-.9,s=.95,**merge(emo(dd-.4,'grief',.8),emo(sr,'hope',.8)))])
# L4 Exodus begins, Egypt full of Israelites
a=B[4];ex=wk(4,'exodus',0,a);fu=wk(4,'full',0,a)
S(B[4],B[5],nocut=1,bg='camp',opt=DAY,props=[lab(960,170,1.2,'EXODUS',la(ex-.1,ex+2.6))],
 actors=crowd(A,['hebSlave1','hebMother','childA','hebWorker','thinMan','hebSlave2','girlA','elderBent'],140,1800,rows=1,y0=900,s0=.72,face=-.15,seed=4)+[])
# L5 new king
a=B[5];kg=wk(5,'king',0,a);to=wk(5,'many',0,a);wkn=wk(5,'weak',0,a)
S(B[5],B[6],nocut=1,bg='throne',opt=PAL,props=[{'t':'throne','x':1300,'y':Y,'s':1.0,'dy':-300}],
 actors=[A('pharaohN',s=1.0,y=Y-60,x=1300,face=-.9,sit=[[0,1]],talk=spk(5,'then','joseph') if False else spk(5,'he','weak'),**merge(emo(kg,'pride',.9),gest(to-.2,'point',1.4),emo(wkn-.3,'anger',.9),gest(wkn,'fist',1.4))),
  P('egOfficial',600,face=.9,s=.95,**merge(gaze(0,'pharaohN'),emo(to,'worry',.6)))])
# L6 slaves, taskmasters, bricks
a=B[6];tm=wk(6,'taskmasters',0,a);bk=wk(6,'bricks',0,a);cr6=wk(6,'crushed',0,a);gr=wk(6,'grew',0,a)
sp1=bk-.3
S(B[6],B[6]+sp1,nocut=1,bg='desert',opt=HARSH,props=[pp(.2,1650,935,1.3,'bricks')],
 actors=[P('hebSlave1',560,face=.9,s=.95,sq=.4,stoop=1,**merge(emo(.2,'weary',1))),P('hebSlave2',860,face=.9,s=.9,**merge(emo(.4,'weary',1))),
  A('egTaskmaster',s=1.0,y=Y,x=1250,face=-.9,hold='whip',aw=[[0,1]],armN=[[0,[110,-60]]]+swing(tm,2.2),armF=[[0,[60,-30]]],**merge(emo(tm,'anger',.9)))])
S(B[6]+sp1,B[7],nocut=1,bg='desert',opt=HARSH,props=[{'t':'bricks','x':1500,'y':935,'s':1.5},{'t':'bricks','x':1790,'y':930,'s':1.0}],
 actors=[P('hebSlave1',500,face=.9,s=.95,**merge(emo(0,'weary',1),gest(cr6-sp1-.2,'recoil',1.4))),P('hebSlave2',780,face=.9,s=.9,**merge(emo(0,'weary',1),gest(cr6-sp1,'recoil',1.4))),P('hebWorker',1060,face=.9,s=.85,**merge(emo(0,'weary',1))),
  A('egTaskmaster',s=1.0,y=Y,x=1330,face=-.9,hold='whip',aw=[[0,1]],armN=[[0,[110,-60]]]+swing(0,B[7]-B[6]-sp1,per=.8),armF=[[0,[60,-30]]])]
  +[P(c,x,s=.55,y=800,face=.9,**merge(emo(0,'weary',.6))) for c,x in (('childA',200),('girlA',330),('hebSlave3',1710))])
# L7 Pharaoh orders midwives
a=B[7];sh=wk(7,'shiphrah',0,a);ki=wk(7,'kill',0,a)
S(B[7],B[8],nocut=1,bg='throne',opt=PAL,props=[{'t':'throne','x':1340,'y':Y,'s':1.0,'dy':-300},lab(560,170,1.0,'SHIPHRAH',la(sh-.1,sh+1.4)),lab(1000,170,1.0,'PUAH',la(wk(7,'puah',0,a)-.1,wk(7,'puah',0,a)+1.4))],
 actors=[A('pharaohN',s=1.0,y=Y-60,x=1340,face=-.9,sit=[[0,1]],talk=spk(7,'then','kill'),**merge(emo(0,'anger',.7),gest(ki-.6,'point',1.6),emo(ki,'anger',1))),
  P('midwife1',560,face=.9,s=.98,**merge(gest(sh+.4,'bowlow',1.2),emo(ki-.2,'fear',.8))),P('midwife2',840,face=.9,s=.95,**merge(gaze(ki,'down'),emo(ki,'shock',.9),gest(ki+.1,'gasp',1.2)))])
# L8 midwives let boys live; Pharaoh orders them thrown in the Nile
a=B[8];fe=wk(8,'feared',0,a);ph=wk(8,'pharaoh',0,a);th=wk(8,'throw',0,a);ni=wk(8,'nile',0,a)
S(B[8],B[8]+ph-.3,nocut=1,bg='camp',opt=PAL,actors=[P('midwife1',720,face=.9,hold='baby',aw=[[0,1]],armN=[[0,[38,-46]]],armF=[[0,[6,-52]]],**merge(emo(fe,'resolve',.9),emo(wk(8,'live',0,a),'joy',.8))),P('midwife2',1120,face=-.9,**merge(emo(fe,'awe',.7),gest(fe+.2,'chest',1.4)))])
it=wk(8,'into',0,a)-.3
S(B[8]+ph-.3,B[8]+it,nocut=1,bg='throne',opt=HARSH,props=[{'t':'throne','x':1450,'y':Y,'s':1.0,'dy':-300}],
 actors=[A('pharaohN',s=1.0,y=Y,x=1000,face=-.9,talk=spk(8,'pharaoh','throw'),**merge(emo(0,'anger',1),gest(th-ph+.3-.5,'point',1.6))),A('egSoldier',s=.95,y=Y,x=500,face=.9,hold='spear',**merge(gaze(0,'pharaohN'))),A('egSoldier2',s=.95,y=Y,x=1700,face=-.9,hold='spear')])
S(B[8]+it,B[9],nocut=1,bg='camp',opt=HARSH,props=[RIV,lab(960,170,1.1,'THE NILE',la(.1,B[9]-B[8]-it-.2))]+REEDS([200,1750]),
 actors=[A('egSoldier',s=1.0,y=Y,x=700,face=.9,hold='spear',**merge(emo(0,'anger',.8),gest(.3,'point',1.6))),A('egSoldier2',s=1.0,y=Y,x=1100,face=.9,hold='spear',**merge(emo(0,'anger',.8)))])
# L9 mother hides the baby
a=B[9];fi=wk(9,'fine',0,a);hid=wk(9,'hid',0,a);th9=wk(9,'three',0,a)
S(B[9],B[10],nocut=1,bg='interior',opt=PAL,props=[lab(960,170,1.1,'3 MONTHS',la(th9-.1,th9+2.2))],
 actors=[A('hebMother',s=1.05,y=Y,x=900,face=.5,hold='baby',aw=[[0,1]],armN=[[0,[38,-46]]],armF=[[0,[6,-52]]],**merge(emo(fi-.3,'love',1),emo(hid,'fear',.9),gaze(hid+.2,'away'),gest(hid+1.4,'shield',1.6)))])
# L10 basket
a=B[10];mk=wk(10,'made',0,a);tar=wk(10,'tar',0,a);la_=wk(10,'laid',0,a);mi=wk(10,'miriam',0,a);fa=wk(10,'far',0,a)
s1=la_-.2
S(B[10],B[10]+s1,nocut=1,bg='camp',opt=DAWN,props=[RIV]+REEDS([220,1700]) +[pp(mk,1200,945,1.4,'basket')],
 actors=[P('hebMother',820,face=.9,s=1.0,**merge(emo(0,'worry',.8),gest(mk,'reach',1.6),gest(tar,'handsup',0.1) if False else {}))])
S(B[10]+s1,B[11],nocut=1,bg='camp',opt=DAWN,props=[RIV]+REEDS([260,420,1500,1760])+[{'t':'basket','x':[[0,1000],[B[11]-B[10]-s1,1060]],'y':[[0,955],[B[11]-B[10]-s1,958]],'s':1.5}],
 actors=[P('hebMother',640,face=.9,s=1.0,**merge(emo(0,'love',1),gest(.2,'reach',1.6),emo(2.5,'grief',.9),gaze(2.5,'down'))),P('girlA',1620,s=.55,y=905,face=-.9,**merge(gaze(mi-s1,1000),emo(mi-s1,'worry',.8)))])
# L11 Pharaoh's daughter finds basket
a=B[11];pr=wk(11,'bathe',0,a);sw_=wk(11,'saw',0,a);op=wk(11,'opened',0,a);so=wk(11,'sorry',0,a);cy=wk(11,'crying',0,a)
S(B[11],B[12],nocut=1,bg='camp',opt=PAL,props=[RIV]+REEDS([200,1650,1800])+[{'t':'basket','x':1130,'y':958,'s':1.5}],
 actors=[A('egQueen',s=1.0,y=Y,x=[[0,300],[pr+.2,300],[sw_+.2,820]],face=.9,amp=.8,lin=['x'],**merge(gaze(sw_,1130),emo(op,'awe',.8),gest(op-.3,'reach',1.4),emo(so-.2,'love',1))),
  A('egMaid',s=.9,y=Y,x=560,face=.9,**merge(gaze(sw_+.2,1130),emo(sw_,'shock',.6)))])
# L12 Miriam fetches mother
a=B[12];ru=wk(12,'ran',0,a);sh12=wk(12,'shall',0,a);ye=wk(12,'yes',0,a);br=wk(12,'brought',0,a);pa=wk(12,'paid',0,a)
sA=ye+.9;sB=br-.3
S(B[12],B[12]+sA,nocut=1,bg='camp',opt=PAL,props=[RIV]+REEDS([200,1800]),
 actors=[A('egQueen',s=1.0,y=Y,x=1050,face=-.9,**merge(gaze(0,'girlA'),emo(ye-.2,'love',.6),gest(ye-.1,'point',1.2))),
  walkA('girlA',1750,1260,ru-.3,ru+.9,s=.62,y=915,face=-1,**merge(gest(sh12,'plead',1.8)))])
S(B[12]+sA,B[12]+sB,nocut=1,bg='camp',opt=PAL,props=[RIV],actors=[A('egQueen',s=1.0,y=Y,x=760,face=.9,**merge(emo(0,'love',.8)))
 ,walkA('hebMother',1850,1100,.1,1.9,s=1.0,face=-1,**merge(emo(0,'hope',1))),P('girlA',1450,s=.62,y=915,face=-.9,**merge(emo(0,'joy',.8)))])
S(B[12]+sB,B[13],nocut=1,bg='camp',opt=PAL,props=[RIV,pp(pa-sB,820,760,2.2,'gold')],
 actors=[A('egQueen',s=1.0,y=Y,x=620,face=.9,**merge(gest(pa-sB-.5,'beckon',1.2) )),A('hebMother',s=1.0,y=Y,x=1060,face=-.9,hold='baby',aw=[[0,1]],armN=[[0,[38,-46]]],armF=[[0,[6,-52]]],**merge(emo(0,'joy',1),emo(1.0,'relief',1))),P('girlA',1400,s=.62,y=915,face=-.9,**merge(emo(0,'joy',.8)))])
# L13 named Moses
a=B[13];gw=wk(13,'older',0,a);nm=wk(13,'moses',0,a)
S(B[13],B[14],nocut=1,bg='interior',opt=PAL,props=[lab(960,170,1.3,'MOSES',la(nm-.1,nm+2.6))],
 actors=[A('egQueen',s=1.0,y=Y,x=640,face=.9,talk=spk(13,'princess','moses'),**merge(emo(nm-.3,'pride',.9),gest(nm,'chest',1.4))),A('childB',s=.62,y=Y,x=900,face=.5,**merge(emo(0,'joy',.7))),A('egMaid',s=.9,y=Y,x=1350,face=-.9)])
# L14 Moses grows up in palace, sees Egyptian beating Hebrew, kills him
a=B[14];gu=wk(14,'grew',0,a);od=wk(14,'one',0,a);be=wk(14,'beating',0,a);ki=wk(14,'killed',0,a);hi=wk(14,'hid',0,a)
S(B[14],B[14]+od-.3,nocut=1,bg='throne',opt=PAL,props=[{'t':'throne','x':1450,'y':Y,'s':1.0,'dy':-300}],
 actors=[A('mosesPrince',s=1.05,y=Y,x=860,face=.4,**merge(emo(.2,'pride',.7),gaze(.2,'cam'))),A('egOfficial',s=.95,y=Y,x=1250,face=-.9),A('egSoldier',s=.95,y=Y,x=480,face=.9,hold='spear')])
sK=ki-.2
S(B[14]+od-.3,B[14]+sK,nocut=1,bg='desert',opt=HARSH,props=[{'t':'bricks','x':1800,'y':935,'s':1.0}],
 actors=[A('mosesPrince',s=1.05,y=Y,x=300,face=.9,**merge(gaze(0,'egTaskmaster'),emo(be-od+.3-.4,'anger',.9),emo(be-od+.3,'shock',.8))),
  A('egTaskmaster',s=1.0,y=Y,x=1000,face=-.9,hold='whip',aw=[[0,1]],armN=[[0,[110,-60]]]+swing(.2,sK-od,per=.7),armF=[[0,[60,-30]]]),
  A('hebSlave1',s=.95,y=Y,x=1290,face=-.9,bow=[[0,0],[.8,.5]],**merge(emo(.8,'plead',1),gest(be-od+.3,'recoil',1.4)))])
S(B[14]+sK,B[15],nocut=1,bg='desert',opt=HARSH,flash=[[0,0],[.15,.5],[.7,0]],props=[pp(hi-sK-.2,980,945,1.2,'mound')],
 actors=[A('mosesPrince',s=1.05,y=Y,x=620,face=.9,**merge(emo(.5,'shock',1),gaze(.7,'down'),gest(hi-sK-.4,'shield',1.2))),
  A('egTaskmaster',slain=1,s=1.0,y=Y,x=[[0,1000],[.3,1000],[.9,1010]],face=-.9,rot=[[0,0],[.15,0],[.9,-1.4]],sq=[[0,0],[.9,1]]),A('hebSlave1',s=.95,y=Y,x=1500,face=-.9,**merge(emo(.3,'relief',.8)))])
# L15 next day, who made you judge
a=B[15];nd=wk(15,'next',0,a);jd=wk(15,'judge',0,a);af=wk(15,'afraid',0,a);ev=wk(15,'everyone',0,a)
S(B[15],B[16],nocut=1,bg='desert',opt=DAY,
 actors=[A('mosesPrince',s=1.05,y=Y,x=640,face=.9,**merge(gaze(0,'hebSlave2'),emo(af-.2,'fear',1),gest(af,'recoil',1.4))),A('hebSlave2',s=1.0,y=Y,x=1060,face=-.9,talk=spk(15,'a','egyptian'),**merge(emo(jd-.8,'anger',.8),gest(jd-.3,'point',1.4))),
  A('hebWorker',s=.55,y=830,x=1500,face=-.9),A('hebSlave3',s=.5,y=815,x=1680,face=-.9,**merge(gaze(ev,'mosesPrince')))])
# L16 flees: Pharaoh wants him dead; Midian; well; seven sisters; shepherds; rescue
a=B[16];wd=wk(16,'dead',0,a);mid=wk(16,'midian',0,a);wl=wk(16,'well',0,a);sv=wk(16,'seven',0,a);ro=wk(16,'rough',0,a);st=wk(16,'stood',0,a)
S(B[16],B[16]+wd+.6,nocut=1,bg='throne',opt=HARSH,props=[{'t':'throne','x':1450,'y':Y,'s':1.0,'dy':-300}],
 actors=[A('pharaohN',s=1.0,y=Y,x=1000,face=-.9,**merge(emo(0,'anger',1),gest(wd-.8,'fist',1.6))),A('egSoldier',s=.95,y=Y,x=520,face=.9,hold='spear')])
S(B[16]+wd+.6,B[16]+wl-.2,nocut=1,bg='desert',opt=DAY,props=[lab(960,170,1.2,'MIDIAN',la(mid-wd-.6-.1,mid-wd-.6+2.2))],
 actors=[walkA('moses',-100,1250,.2,wl-wd-.6-.4,face=1,**merge(emo(0,'weary',.8)))])
tw=B[16]+wl-.2;SIS=['girlA','zipporah','maid','midwife1','egMaid','hebMother','girlA']
S(tw,B[16]+ro-.2,nocut=1,bg='desert',opt=DAY,props=[{'t':'well','x':1050,'y':935,'s':1.0},lab(1450,170,1.1,'7 SISTERS',la(sv-wl-.1,sv-wl+2.0))]+[{'t':'sheep','x':1250+i*60,'y':965+(i%2)*10,'s':1.0,'seed':i} for i in range(3)],
 actors=[A('moses',s=1.0,y=Y,x=560,face=.9,**merge(emo(.2,'weary',1),gaze(sv-wl+.2,'girlA')))]+
  [walkA(SIS[i],2050+i*55,1430+i*70,max(sv-wl-1.3+i*.08,.05),sv-wl+.5+i*.08,s=.55,y=905+(i%2)*14,face=-1) for i in range(7)])
S(B[16]+ro-.2,B[16]+st-.1,nocut=1,bg='desert',opt=DAY,props=[{'t':'well','x':1250,'y':935,'s':1.0}]+[{'t':'sheep','x':1200+i*70,'y':960+(i%2)*12,'s':1.1,'seed':i} for i in range(4)],
 actors=[A('moses',s=1.0,y=Y,x=560,face=.9,**merge(emo(0,'suspicion',.8),gaze(0,'servant'))),
  A('girlA',s=.6,y=915,x=1100,face=-.9,**merge(emo(.2,'fear',.9),gest(.3,'recoil',1.2))),A('maid',s=.6,y=915,x=1290,face=-.9,**merge(emo(.2,'fear',.9),gest(.4,'recoil',1.2))),A('servant',s=1.0,y=Y,x=1560,face=-.9,**merge(emo(0,'anger',.9),gest(.5,'point',1.4))),A('servant2',s=1.0,y=Y,x=1770,face=-.9,**merge(emo(0,'anger',.9),gest(.8,'fist',1.4)))])
S(B[16]+st-.1,B[17],nocut=1,bg='desert',opt=DAY,props=[{'t':'well','x':1250,'y':935,'s':1.0}],
 actors=[A('moses',s=1.05,y=Y,x=[[0,560],[.7,1000]],face=.9,amp=.8,lin=['x'],hold='rod',**merge(emo(0,'resolve',1),gest(.6,'point',1.6))),
  A('girlA',s=.6,y=915,x=1280,face=-.9,**merge(emo(.8,'relief',.9))),A('maid',s=.6,y=915,x=1130,face=-.9,**merge(emo(.8,'relief',.9))),
  A('servant',s=1.0,y=Y,x=[[0,1560],[.9,1560],[1.7,2050]],face=-.9,amp=.8,lin=['x'],**merge(emo(0,'fear',.9))),A('servant2',s=1.0,y=Y,x=[[0,1770],[1.0,1770],[1.8,2100]],face=-.9,amp=.8,lin=['x'],**merge(emo(0,'fear',.9)))])
# L17 Jethro invites; married; forty years shepherd
a=B[17];je=wk(17,'jethro',0,a);ma=wk(17,'married',0,a);fo=wk(17,'forty',0,a);sh=wk(17,'shepherd',0,a)
S(B[17],B[17]+ma-.3,nocut=1,bg='camp',opt=PAL,actors=[A('jethro',s=1.0,y=Y,x=1150,face=-.9,talk=spk(17,'their','stay'),**merge(gest(je+.6,'beckon',1.6),emo(je,'joy',.7))),A('moses',s=1.0,y=Y,x=700,face=.9,**merge(emo(0,'relief',.7),gest(je+1.8,'bowlow',1.2)))])
S(B[17]+ma-.3,B[17]+fo-.3,nocut=1,bg='camp',opt=PAL,props=[{'t':'heart','x':960,'y':300,'s':1.2,'a':[[0,0],[.5,1]]}],actors=[A('moses',s=1.0,y=Y,x=760,face=.9,**merge(emo(0,'love',1))),A('zipporah',s=1.0,y=Y,x=1060,face=-.9,**merge(emo(.2,'love',1),emo(.2,'joy',.6))),A('jethro',s=.95,y=Y,x=1480,face=-.9,**merge(emo(0,'joy',.9)))])
S(B[17]+fo-.3,B[18],nocut=1,bg='desert',opt=DAY,props=[lab(960,170,1.2,'40 YEARS',la(.1,fo-.3+.2+3.0))]+[{'t':'sheep','x':[[0,-100-i*95],[B[18]-B[17]-fo+.3,700+i*80]],'y':915+(i%3)*14,'s':1.3,'seed':i} for i in range(5)],
 actors=[A('mosesOld',s=1.0,y=Y,x=[[0,300],[B[18]-B[17]-fo+.3,1100]],face=.9,amp=.5,lin=['x'],hold='crook',**merge(emo(0,'weary',.7)))])
# L18 Israelites groan; God heard
a=B[18];gr=wk(18,'groaned',0,a);hr=wk(18,'heard',0,a);rm=wk(18,'remembered',0,a);ab=wk(18,'abraham',0,a);sa=wk(18,'saw',0,a)
S(B[18],B[18]+hr-.2,nocut=1,bg='desert',opt=HARSH,props=[{'t':'bricks','x':1700,'y':935,'s':1.2}],
 actors=[P('hebSlave1',520,face=.6,**merge(emo(0,'grief',1),gest(gr,'facehands',2.0))),P('hebMother',840,face=.3,s=.95,**merge(emo(0,'grief',1),gest(gr+.3,'mourn',2.0))),P('hebSlave2',1150,face=-.3,**merge(emo(0,'weary',1),gaze(hr-.8,'up'))),P('hebWorker',1400,face=-.5,s=.9,**merge(emo(0,'grief',.9)))])
S(B[18]+hr-.2,B[18]+rm-.1,nocut=1,bg='desert',opt=DAWN,beams=[beam(960,.3,w=560,a=.6)],
 actors=[P('hebSlave1',620,face=.4,**merge(emo(0,'grief',.6),emo(.8,'hope',.9),gaze(.4,'up'))),P('hebMother',920,face=.2,s=.95,**merge(emo(.6,'hope',.9),gaze(.4,'up'))),P('hebSlave2',1250,face=-.2,**merge(emo(.8,'relief',.8),gaze(.4,'up')))])
S(B[18]+rm-.1,B[19],nocut=1,bg='mountain',opt=PAL,beams=[beam(960,.1,w=560,a=.5)],props=[lab(960,160,1.0,'ABRAHAM  ·  ISAAC  ·  JACOB',la(ab-rm+.1-.2,ab-rm+.1+3.0)),lab(960,260,1.0,'GOD REMEMBERED',la(.2,B[19]-B[18]-rm))],
 actors=[P('hebSlave1',760,face=.4,**merge(emo(0,'hope',1),gest(sa-rm,'chest',1.6))),P('hebMother',1160,face=-.4,s=.95,**merge(emo(0,'hope',1)))])
# L19 burning bush
a=B[19];ho=wk(19,'horeb',0,a);fi=wk(19,'fire',0,a);nb=wk(19,'burning',0,a)
S(B[19],B[19]+fi-.4,nocut=1,bg='mountain',opt=DAY,props=[lab(960,170,1.2,'MOUNT HOREB',la(ho-.1,ho+2.4)),{'t':'bush','x':1450,'y':935,'s':1.1,'g':0}]+[{'t':'sheep','x':300+i*110,'y':970+(i%2)*10,'s':1.1,'seed':i} for i in range(4)],
 actors=[A('mosesOld',s=1.0,y=Y,x=820,face=.9,hold='crook',**merge(emo(0,'neutral',.5)))])
S(B[19]+fi-.4,B[20],nocut=1,bg='mountain',opt=DAY,flash=[[0,0],[.5,.35],[1.4,0]],props=[{'t':'bush','x':1450,'y':935,'s':1.1,'g':[[0,0],[.7,1]]},lab(960,170,1.0,'THE BUSH WAS NOT BURNING UP',la(nb-fi+.4-.1,B[20]-B[19]-fi+.4-.3))]+[{'t':'sheep','x':300+i*110,'y':970+(i%2)*10,'s':1.1,'seed':i} for i in range(4)],
 actors=[A('mosesOld',s=1.0,y=Y,x=[[0,820],[1.4,980]],face=.9,amp=.5,lin=['x'],hold='crook',**merge(emo(.4,'shock',1),gest(.5,'gasp',1.4),gaze(.4,1450)))])
# L20 God calls: take off sandals; hides face
a=B[20];cl=wk(20,'called',0,a);ta=wk(20,'take',0,a);ho2=wk(20,'holy',0,a);hf=wk(20,'hid',0,a)
bushA={'t':'bush','x':1450,'y':935,'s':1.1,'g':1}
S(B[20],B[20]+ta-.2,nocut=1,bg='mountain',opt=DAY,props=[bushA],beams=[beam(1450,cl-.4,w=440,a=.55)],
 actors=[A('mosesOld',s=1.0,y=Y,x=1000,face=.9,hold='crook',**merge(emo(.2,'awe',1),gaze(.2,1450),gest(cl,'chest',1.4)))])
S(B[20]+ta-.2,B[20]+hf-.2,nocut=1,bg='mountain',opt=DAY,props=[bushA],beams=[beam(1450,.1,w=440,a=.55)],
 actors=[A('mosesOld',s=1.0,y=Y,x=1000,face=.9,costume={'barefoot':1,'sandal':0},**merge(emo(0,'awe',1),gest(.4,'bowlow',1.4)))])
S(B[20]+hf-.2,B[21],nocut=1,bg='mountain',opt=DAY,props=[bushA],beams=[beam(1450,.1,w=440,a=.55)],
 actors=[A('mosesOld',s=1.0,y=Y,x=1000,face=.9,costume={'barefoot':1,'sandal':0},**merge(emo(0,'fear',1),gest(.2,'facehands',2.4)))])
# L21 I have seen, heard, know
a=B[21];se=wk(21,'seen',0,a);he=wk(21,'heard',0,a);kn=wk(21,'sorrows',0,a);re=wk(21,'rescue',0,a)
S(B[21],B[22],nocut=1,bg='mountain',opt=DAY,props=[bushA,lab(960,170,1.0,'I HAVE SEEN  ·  I HAVE HEARD',la(se-.1,he+1.6)),lab(960,170,1.0,'I KNOW THEIR SORROWS',la(kn-.1,re-.5))],beams=[beam(1450,.1,w=440,a=.5)],
 actors=[A('mosesOld',s=1.0,y=Y,x=1000,face=.9,costume={'barefoot':1,'sandal':0},**merge(emo(0,'awe',.8),emo(he,'grief',.8),emo(kn,'worry',1),emo(re,'hope',1),gaze(.2,1450)))])
# L22 go; who am I; I will be with you
a=B[22];go=wk(22,'go',0,a);wm=wk(22,'who',0,a);wi=wk(22,'with',0,a)
S(B[22],B[23],nocut=1,bg='mountain',opt=DAY,props=[bushA,lab(960,170,1.1,'I WILL BE WITH YOU',la(wi-.2,wi+2.2))],beams=[beam(1450,.1,w=440,a=.5)],
 actors=[A('mosesOld',s=1.0,y=Y,x=1000,face=.9,costume={'barefoot':1,'sandal':0},**merge(emo(0,'awe',.6),emo(wm-.3,'worry',1),gest(wm,'shrug',1.6),emo(wi,'hope',.9),gaze(wi,1450)))])
# L23 I AM
a=B[23];nm=wk(23,'name',0,a);iam=wk(23,'am',0,a)
S(B[23],B[24],nocut=1,bg='mountain',opt=DAY,props=[bushA,lab(960,170,1.5,'I AM WHO I AM',la(iam-.3,B[24]-B[23]-.2))],beams=[beam(1450,.1,w=520,a=.6)],flash=[[0,0],[iam-.1,0],[iam+.2,.4],[iam+1.0,0]],
 actors=[A('mosesOld',s=1.0,y=Y,x=1000,face=.9,costume={'barefoot':1,'sandal':0},**merge(emo(0,'awe',1),gaze(.1,1450),gest(nm-.2,'plead',1.4)))])
# L24 staff -> snake -> staff
a=B[24];bel=wk(24,'believe',0,a);hnd=wk(24,'hand',0,a);stf=wk(24,'staff',0,a);thr=wk(24,'throw',0,a);snk=wk(24,'snake',0,a);ran=wk(24,'ran',0,a);pic=wk(24,'pick',0,a);agn=wk(24,'again',0,a)
S(B[24],B[24]+thr-.2,nocut=1,bg='mountain',opt=DAY,props=[bushA],beams=[beam(1450,.1,w=440,a=.45)],
 actors=[A('mosesOld',s=1.0,y=Y,x=900,face=.9,hold='rod',aw=[[0,1]],armN=[[0,[150,-20]]],armF=[[0,[60,-30]]],costume={'barefoot':1,'sandal':0},**merge(emo(bel-.2,'worry',.9),gaze(stf-.2,'down')))])
T=B[25]-B[24]
S(B[24]+thr-.2,B[24]+pic-.3,nocut=1,bg='mountain',opt=DAY,props=[bushA,{'t':'rod','x':760,'y':[[0,880],[.5,950]],'s':1.4,'a':[[0,0],[.1,1],[snk-thr+.2-.3,1],[snk-thr+.2,0]]},{'t':'snake','x':780,'y':950,'s':1.2,'a':[[0,0],[snk-thr+.2-.3,0],[snk-thr+.2,1]]}],
 actors=[A('mosesOld',s=1.0,y=Y,x=[[0,900],[snk-thr+.2,900],[ran-thr+.2+.8,1500]],face=[[0,.9],[snk-thr+.2,.9],[snk-thr+.4,-.9]],amp=.8,lin=['x'],costume={'barefoot':1,'sandal':0},**merge(emo(snk-thr+.2-.1,'shock',1),gest(snk-thr+.2,'recoil',1.4)))])
S(B[24]+pic-.3,B[25],nocut=1,bg='mountain',opt=DAY,props=[bushA,{'t':'snake','x':780,'y':950,'s':1.2,'a':[[0,1],[agn-pic+.3-.4,1],[agn-pic+.3,0]]},{'t':'rod','x':780,'y':930,'s':1.4,'a':[[0,0],[agn-pic+.3-.4,0],[agn-pic+.3,1]]},lab(1200,170,1.0,'ANOTHER SIGN',la(B[25]-B[24]-pic+.3-3.0,B[25]-B[24]-pic+.3-.2))],beams=[beam(1450,.1,w=440,a=.45)],
 actors=[A('mosesOld',s=1.0,y=Y,x=[[0,1500],[.8,1050]],face=[[0,-.9],[.7,-.9],[.9,.9]],amp=.8,lin=['x'],costume={'barefoot':1,'sandal':0},**merge(emo(0,'fear',.8),emo(agn-pic+.3,'relief',1),gest(.7,'reach',1.4)))])
# L25 not a good speaker
a=B[25];sp_=wk(25,'speaker',0,a);gv=wk(25,'gave',0,a);mo=wk(25,'mouth',0,a)
S(B[25],B[26],nocut=1,bg='mountain',opt=DAY,props=[bushA,lab(960,170,1.0,'I WILL BE WITH YOUR MOUTH',la(wk(25,'with',0,a)-.2,B[26]-B[25]-.2))],beams=[beam(1450,gv-.5,w=440,a=.5)],
 actors=[A('mosesOld',s=1.0,y=Y,x=1000,face=.9,hold='crook',costume={'barefoot':1,'sandal':0},**merge(emo(0,'worry',.8),gest(sp_-.6,'shrug',1.6),emo(gv,'awe',.8),gaze(gv,1450)))])
# L26 send someone else; God angry; Aaron
a=B[26];se=wk(26,'send',0,a);an=wk(26,'angry',0,a);aa=wk(26,'aaron',0,a)
S(B[26],B[26]+an-.2,nocut=1,bg='mountain',opt=DAY,props=[bushA],beams=[beam(1450,.1,w=440,a=.45)],
 actors=[A('mosesOld',s=1.0,y=Y,x=1000,face=.9,hold='crook',costume={'barefoot':1,'sandal':0},**merge(emo(0,'plead',1),gest(se-.5,'plead',1.8)))])
S(B[26]+an-.2,B[27],nocut=1,bg='mountain',opt=HARSH,props=[bushA,lab(1300,170,1.1,'AARON',la(aa-an+.2-.1,aa-an+.2+2.2))],beams=[beam(1450,.1,w=520,a=.55)],flash=[[0,0],[.2,.45],[.9,0]],
 actors=[A('mosesOld',s=1.0,y=Y,x=900,face=.9,costume={'barefoot':1,'sandal':0},**merge(emo(0,'fear',.9),gest(.2,'recoil',1.2),emo(1.8,'relief',.8))),walkA('aaron',2150,1750,aa-an+.2-1.9,aa-an+.2,face=-1,**merge(emo(0,'joy',.8)))])
# L27 sets out with family; Aaron meets him; kiss
a=B[27];ws=wk(27,'wife',0,a);se2=wk(27,'set',0,a);ae=wk(27,'aaron',0,a);ki=wk(27,'kissed',0,a)
sA=ae-.4;T2=sA
S(B[27],B[27]+sA,nocut=1,bg='desert',opt=DAY,props=[{'t':'donkey','x':[[0,-150],[sA,1200]],'y':930,'s':1.3,'face':1,'load':1,'mv':1,'ph':[[0,0],[sA,sA*1.6]]}],
 actors=[A('mosesOld',s=1.0,y=Y,x=[[0,200],[sA,1550]],face=1,amp=.8,lin=['x'],hold='rod',**merge(emo(0,'resolve',1))),A('zipporah',s=.95,y=Y,x=[[0,-420],[sA,930]],face=1,amp=.8,lin=['x']),A('childA',s=.6,y=Y,x=[[0,-600],[sA,750]],face=1,amp=.8,lin=['x']),A('childB',s=.55,y=Y,x=[[0,-700],[sA,650]],face=1,amp=.8,lin=['x'])])
S(B[27]+sA,B[28],nocut=1,bg='mountain',opt=PAL,props=[lab(960,170,1.1,'MOUNTAIN OF GOD',la(.1,2.6))],
 actors=[A('mosesOld',s=1.0,y=Y,x=800,face=.9,hold='crook',**merge(emo(0,'joy',.8),gest(ki-sA-.6,'embrace',2.0))),A('aaron',s=1.0,y=Y,x=1120,face=-.9,**merge(emo(0,'joy',1),gest(ki-sA-.6,'embrace',2.0),emo(ki-sA,'love',1)))])
# L28 elders believe, bow
a=B[28];to=wk(28,'told',0,a);sg=wk(28,'signs',0,a);bl=wk(28,'believed',0,a);bw=wk(28,'bowed',0,a)
S(B[28],B[28]+bl-.3,nocut=1,bg='camp',opt=PAL,props=[{'t':'rod','x':960,'y':880,'s':1.2,'a':[[0,0],[sg-.1,0],[sg+.3,1]]}],
 actors=[A('mosesOld',s=1.05,y=Y,x=760,face=.9,talk=spk(28,'moses','signs'),**merge(gest(sg-.2,'point',1.6))),A('aaron',s=1.0,y=Y,x=560,face=.9,**merge(emo(0,'resolve',.7)))]
 +crowd(A,['elder','elder2','elderBent','thinMan'],1150,1860,rows=1,y0=900,s0=.78,face=-.9,seed=28,mood=None))
S(B[28]+bl-.3,B[29],nocut=1,bg='camp',opt=PAL,
 actors=[A('mosesOld',s=1.0,y=Y,x=700,face=.9,**merge(emo(0,'relief',.9))),A('aaron',s=1.0,y=Y,x=480,face=.9,**merge(emo(0,'joy',.9)))]
 +[dict(c,**merge(bow_down(bw-bl+.1+.18*i,hold=3.0,depth=.9))) for i,c in enumerate(crowd(A,['elder','elder2','elderBent','thinMan','heavyMan'],1000,1860,rows=1,y0=900,s0=.75,face=-.9,seed=29,mood=None))])
# cards
J1={'bg':'camp','opt':PAL,'props':[{'t':'bush','x':1400,'y':960,'s':1.0,'g':1}],'actors':[{'char':'mosesOld','seed':.2,'s':1.0,'y':915,'x':900,'face':.9,'smile':.3}]}
J2={'bg':'camp','opt':DAWN,'props':[RIV,{'t':'basket','x':1050,'y':985,'s':1.4}],'actors':[]}
J3={'bg':'mountain','opt':DAY,'actors':[{'char':'mosesOld','seed':.3,'s':1.0,'y':925,'x':960,'face':.3,'smile':.5,'hold':'rod'}]}
J4={'bg':'mountain','opt':DAWN,'actors':[{'char':'mosesOld','seed':.4,'s':1.0,'y':925,'x':960,'face':.3,'smile':.3}]}
u_a={'bg':'mountain','opt':PAL,'props':[{'t':'bush','x':1300,'y':960,'s':1.0,'g':1}],'actors':[{'char':'mosesOld','seed':.2,'s':1.1,'y':905,'x':800,'face':.8,'bow':.2,'smile':.6}]}
card(B[29],B[30],{'kind':'verse','ref':'EXODUS 3:7','text':'And the LORD said, I have surely seen the affliction of my people which are in Egypt, and have heard their cry by reason of their taskmasters; for I know their sorrows.'})
card(B[30],B[31],{'kind':'point','tag':'APPLICATION 1','head':'God sees and God hears','sub':'He saw Israel suffer. He heard their cry.','under':J1})
card(B[31],B[32],{'kind':'point','tag':'APPLICATION 2','head':'God works in small, hidden places','sub':'A baby in a basket became the rescuer of a nation.','under':J2})
card(B[32],B[33],{'kind':'point','tag':'APPLICATION 3','head':'God does not choose perfect people','sub':'Who am I? I will be with you.','under':J3})
card(B[33],B[34],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What is God asking you to do, that you keep saying, not me?','under':J4})
card(B[34],B[35],{'kind':'point','head':'You are never alone.\nGod sees. God hears. God goes with you.','under':u_a})
card(B[35],B[36],{'kind':'prayer'})
card(B[36],B[37],{'kind':'preview','day':'DAY 18','gen':'EXODUS 5–9','sub':'Moses stands before Pharaoh, and the plagues begin.'})
card(B[37],DUR+.5,{'kind':'subscribe'})

autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
json.dump({'scenes':SC},open('/root/proto/day17.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open('/root/proto/words_day17.json','w'))
print(len(SC),'scenes; dur',DUR)
