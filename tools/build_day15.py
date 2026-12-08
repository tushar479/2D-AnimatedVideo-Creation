import json,math,random,sys
sys.path.insert(0,'/home/claude/proto')
from beats import *
from camera import narr_cut
D='/root/faceless-shorts/day15/data/'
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


Y=925
def spk(line,w0=None,w1=None):
    ws=[w for w in WJ if w['line']==line]
    a=ws[0]['s'] if w0 is None else at(line,w0)
    b=ws[-1]['e'] if w1 is None else at(line,w1)+.25
    return [[a,b]]
def wk(line,word,n=0,a=0):return at(line,word,n)-a
PRI={'tint':'rgba(14,20,50,.38)'}
PAL={'sky':'gold','sx':1500,'oakx':-3000,'tentx':-3000}
def bars(t0=None,y=925,x=960,s=1.0):
    return {'t':'bars','x':x,'y':y if t0 is None else [[0,-80],[max(t0-.35,.01),-80],[t0,y]],'s':s}
def K(x,**k):return A('josephK',chain=1,s=1.0,y=Y,x=x,**k)
def bro(c,x,face=-.9,s=.95,**k):return A(c,s=s,y=Y,x=x,face=face,**k)
def pp(t,x,y,s,tt='silver',**k):d={'t':tt,'x':x,'y':y,'s':pop(t,s)};d.update(k);return d
# L0
a=B[0];br0=wk(0,'brothers',0,a);st0=wk(0,'stood',0,a)
S(B[0],B[1],bg='interior',actors=[K(620,face=.9,mood=[[0,'neutral'],[br0,'surprise']],talk=spk(0)),
 bro('reuben',1180,mood=[[0,'worry'],[st0,'shock']]),bro('judah',1380,mood=[[0,'worry'],[st0,'shock']]),bro('b3',1580,mood=[[0,'worry'],[st0,'fear']])])
# L1
a=B[1];pw=wk(1,'power',0,a)
S(B[1],B[2],bg='gate',opt=PAL,beams=[{'x':800,'y0':-50,'y1':900,'w':400,'a':[[0,0],[pw-.4,0],[pw+.5,.6]]}],actors=[K(960,face=.3,mood=[[0,'neutral'],[pw,'smirk']],**merge(praise(pw-.2,hold=1.8),{}))])
card(B[2],B[3],{'kind':'title','day':'DAY 15','sub':'GENESIS 42–45  ·  JOSEPH FORGIVES'})
# L3 famine
a=B[3];fa=wk(3,'famine',0,a);pr=wk(3,'prison',0,a)
S(B[3],B[4],bg='gate',opt=PAL,props=[{'t':'sun','x':1650,'y':220,'s':2.0},{'t':'wheat','x':[[0,500],[1,500]],'y':925,'s':1.4,'thin':1,'g':1},{'t':'wheat','x':1500,'y':925,'s':1.4,'thin':1,'g':1},lab(960,170,1.1,'FAMINE',la(fa-.1,fa+3.2))],
 actors=[K(960,face=.3,mood=[[0,'joy'],[fa,'worry']])])
# L4 jacob sends sons
a=B[4];gr=wk(4,'grain',0,a);se=wk(4,'sent',0,a);ke=wk(4,'kept',0,a);bn=wk(4,'benjamin',0,a)
S(B[4],B[5],nocut=1,bg='camp',opt={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000},props=[pp(gr,300,925,1.3,'wheat',g=1),pp(gr+.2,1700,925,1.2,'bag')],
 actors=[A('jacobM',s=1.0,y=Y,x=1050,face=-.9,mood=[[0,'worry']],talk=spk(4,None,'sons'),**merge(point(se-.3,hold=1.4,tgt=[230,-70]),{})),
  bro('reuben',420,face=.9),bro('judah',620,face=.9),bro('b3',800,face=.9),bro('benjamin',1400,face=-.9,s=.8,mood=[[0,'neutral'],[bn,'sad']])])
# L5 bowed
a=B[5];bw=wk(5,'bowed',0,a);dn=wk(5,'down',0,a);kn=wk(5,'know',0,a)
S(B[5],B[6],bg='gate',opt=PAL,actors=[K(1450,face=-.9,mood=[[0,'smirk']]),
 bro('reuben',560,face=.9,**merge(bow_down(bw-.2,hold=2.0),{})),bro('judah',780,face=.9,**merge(bow_down(bw-.1,hold=2.0),{})),bro('b3',1000,face=.9,**merge(bow_down(bw,hold=2.0),{}))])
# L6 spies
a=B[6];sp=wk(6,'spies',0,a);ro=wk(6,'roughly',0,a)
S(B[6],B[7],bg='gate',opt=PAL,actors=[K(620,face=.9,talk=spk(6),mood=[[0,'neutral'],[ro,'anger']],**merge(point(sp-.4,hold=1.4,tgt=[230,-80]),{})),
 bro('reuben',1200,mood=[[0,'shock']],**merge(recoil(sp,dx=40),{})),bro('judah',1400,mood=[[0,'fear']]),bro('b3',1600,mood=[[0,'fear']])])
# L7 honest men
a=B[7];tw=wk(7,'twelve',0,a);ho=wk(7,'honest',0,a)
S(B[7],B[8],bg='interior',props=[lab(960,240,1.0,'12 BROTHERS',la(tw-.1,tw+2.8))],actors=[bro('judah',700,face=.9,talk=spk(7),mood=[[0,'worry']],**merge(shrug(ho),{})),
 bro('reuben',1000,face=.9,mood=[[0,'worry']]),bro('b3',1250,face=.9,mood=[[0,'worry']]),K(1650,face=-.9,mood=[[0,'anger']])])
# L8 youngest / simeon
a=B[8];pz=wk(8,'prison',0,a);pv=wk(8,'prove',0,a);yg=wk(8,'youngest',0,a)
S(B[8],B[8]+pz-.35,bg='interior',actors=[K(620,face=.9,talk=spk(8,None,'me'),mood=[[0,'anger']],**merge(point(pv-.2,hold=1.2,tgt=[230,-80]),{})),bro('judah',1250,mood=[[0,'worry']]),bro('b3',1500,mood=[[0,'fear']]),bro('benjamin',1750,s=.8,mood=[[0,'neutral']])] if False else [K(620,face=.9,talk=spk(8,None,'me'),mood=[[0,'anger']],**merge(point(pv-.2,hold=1.2,tgt=[230,-80]),{})),bro('judah',1250,mood=[[0,'worry']]),bro('b3',1500,mood=[[0,'fear']])])
S(B[8]+pz-.35,B[9],bg='interior',tint=PRI['tint'],props=[bars(None),lab(960,170,1.1,'SIMEON',la(.1,B[9]-B[8]-pz-.2))],actors=[bro('b3',960,face=.3,mood=[[0,'sad']])])
# L9 guilt
a=B[9];ju=wk(9,'joseph',0,a);rb=wk(9,'reuben',0,a);wp=wk(9,'wept',0,a)
S(B[9],B[10],bg='interior',actors=[bro('judah',500,face=.9,talk=spk(9,None,'did'),mood=[[0,'sad']]),bro('b3',760,face=.9,mood=[[0,'sad']]),bro('reuben',1020,face=.9,mood=[[0,'anger'],[rb+1,'sad']],**merge(shout(rb+.1,hold=1.2),{})),
 K(1550,face=-.2,mood=[[0,'sad'],[wp-.5,'sad']],**merge(cry(wp-.5),{}))])
# L10 sacks and silver
a=B[10];sk=wk(10,'sacks',0,a);sv=wk(10,'silver',0,a)
S(B[10],B[11],bg='interior',props=[pp(sk,420,925,1.4,'wheat',g=1),pp(sk+.15,820,925,1.5,'bag'),pp(sk+.3,1020,925,1.5,'bag'),pp(sv,1240,905,2.0,'silver')],
 actors=[K(1550,face=-.9,mood=[[0,'smirk']],talk=spk(10),**merge(point(sk-.3,hold=1.4,tgt=[230,-70]),{}))])
# L11 on the way home: sack opened
a=B[11];op=wk(11,'opened',0,a);ha=wk(11,'hearts',0,a);wd=wk(11,'done',0,a)
S(B[11],B[12],nocut=1,bg='camp',opt={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000},props=[{'t':'donkey','x':1650,'y':900,'s':1.3,'face':-1,'load':1,'mv':0},pp(op-.2,960,925,1.5,'bag'),pp(op+.3,960,870,1.6,'silver')],
 actors=[bro('b3',700,face=.9,mood=[[0,'neutral'],[op,'shock'],[ha,'fear']],**merge(point(op-.2,hold=1.0,tgt=[120,40]),{})),bro('reuben',1250,face=-.9,mood=[[0,'neutral'],[ha,'fear']]),bro('judah',380,face=.9,mood=[[0,'neutral'],[ha,'worry']])])
# L12 jacob cries no
a=B[12];no=wk(12,'no',0,a);gn=wk(12,'gone',0,a)
S(B[12],B[13],bg='camp',opt={'sky':'dawn','sx':1500,'oakx':-3000,'tentx':-3000},actors=[A('jacobM',s=1.0,y=Y,x=720,face=.5,talk=spk(12),mood=[[0,'sad'],[gn+1.2,'anger']],**merge(cry(gn-.4),shake_head_no(no-.2))),
 bro('judah',1300,mood=[[0,'worry']]),bro('b3',1480,mood=[[0,'worry']]),bro('benjamin',1680,s=.8,mood=[[0,'fear']])])
# L13 judah promise, jacob agrees, gifts
a=B[13];wr=wk(13,'worse',0,a);gd=wk(13,'guard',0,a);ag=wk(13,'agreed',0,a);gf=wk(13,'gifts',0,a);ds=wk(13,'silver',0,a)
S(B[13],B[14],bg='camp',opt={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000},props=[{'t':'wheat','x':1700,'y':925,'s':1.2,'thin':1,'g':1},pp(gf,380,925,1.1,'jar'),pp(ds,260,905,1.8,'silver')],
 actors=[bro('judah',760,face=.9,talk=spk(13,'judah',None),mood=[[0,'worry'],[gd,'awe']],**merge(point(gd-.3,hold=1.4,tgt=[200,-60]),{})),A('jacobM',s=1.0,y=Y,x=1150,face=-.9,mood=[[0,'sad'],[ag,'neutral']],**merge(nod(ag-.2,2),{})),bro('benjamin',1560,s=.8,face=-.9)])
# L14 benjamin seen
a=B[14];be=wk(14,'benjamin',0,a);mv=wk(14,'moved',0,a)
S(B[14],B[15],bg='gate',opt=PAL,actors=[K(560,face=.9,mood=[[0,'neutral'],[be,'surprise'],[mv,'joy']],**merge(cry(mv),{})),bro('judah',1150,mood=[[0,'worry']]),bro('reuben',1350,mood=[[0,'worry']]),bro('benjamin',1600,s=.8,mood=[[0,'worry']])])
# L15 feast invite
a=B[15];fe=wk(15,'feast',0,a);pc=wk(15,'peace',0,a);sm=wk(15,'simeon',0,a);af=wk(15,'afraid',0,a)
S(B[15],B[16],bg='interior',props=[pp(fe,620,925,1.4,'bowl'),pp(fe+.15,820,925,1.4,'bread'),pp(fe+.3,1020,925,1.4,'bowl')],
 actors=[A('steward',s=1.0,y=Y,x=1400,face=-.9,talk=spk(15,'peace',None),mood=[[0,'neutral']],**merge(wave(pc-.2,1),{})),bro('judah',300,face=.9,mood=[[0,'neutral'],[af-.4,'fear'],[pc,'neutral']]),bro('reuben',500,face=.9,mood=[[0,'neutral'],[af-.4,'fear'],[pc,'neutral']]),
  A('b3',s=.95,y=Y,x=[[0,2300],[sm-.6,2300],[sm+1.2,1800]],face=-.9,mood=[[0,'joy']])])
# L16 five times
a=B[16];fi=wk(16,'five',0,a);am=wk(16,'amazed',0,a)
S(B[16],B[17],bg='interior',props=[lab(960,170,1.1,'5 TIMES AS MUCH',la(fi-.1,fi+2.6)),pp(fi-.4,1150,925,1.5,'bowl'),pp(fi-.3,1300,925,1.5,'bowl'),pp(fi-.2,1450,925,1.5,'bread')],
 actors=[bro('benjamin',840,face=.9,s=.85,mood=[[0,'neutral'],[fi,'joy']],hold=[[0,None],[fi-.4,'bowl']]),bro('judah',360,face=.9,mood=[[0,'neutral'],[am,'surprise']]),bro('reuben',1700,face=-.9,mood=[[0,'neutral'],[am,'surprise']]),K(1000,face=-.5,mood=[[0,'smirk']],s=.001) if False else bro('b3',200,face=.9,mood=[[0,'neutral'],[am,'surprise']])])
# L17 hide cup in sack
a=B[17];ct=wk(17,'cup',0,a);hs=wk(17,'hide',0,a);sc=wk(17,'sack',0,a)
S(B[17],B[18],nocut=1,bg='interior',props=[pp(ct-.1,1530,925,1.5,'bag'),pp(sc,1530,862,1.5,'cup')],
 actors=[K(640,face=.9,talk=spk(17,None,'steward'),mood=[[0,'smirk']],**merge(point(ct-.3,hold=1.3,tgt=[230,-70]),{})),A('steward',s=1.0,y=Y,x=1050,face=-.9,mood=[[0,'neutral']],hold=[[0,None],[ct,'cup']])])
# L18 steward chases
a=B[18];stw=wk(18,'steward',0,a);ch=wk(18,'chased',0,a);cs=wk(18,'cup',0,a);tr=wk(18,'tore',0,a);fd=wk(18,'found',0,a)
S(B[18],B[19],nocut=1,bg='camp',opt={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000},props=[],
 actors=[A('steward',s=1.0,y=Y,x=[[0,-300],[stw-1.8,-300],[stw+.2,620]],face=.9,mood=[[0,'anger']],talk=spk(18,'why',None),hold=[[0,None],[cs-.3,'cup']]),bro('judah',1100,face=-.9,mood=[[0,'neutral'],[fd,'fear'],[tr,'shock']],**merge(recoil(tr-.1,dx=0),{})),bro('benjamin',1440,face=-.9,s=.8,mood=[[0,'neutral'],[fd,'shock']],hold=[[0,None],[fd-.2,'cup']]),bro('reuben',1700,face=-.9,mood=[[0,'neutral'],[fd,'fear'],[tr,'shock']])])
# L19 judah offers himself
a=B[19];pl=wk(19,'please',0,a);sl=wk(19,'slave',0,a);gr2=wk(19,'grief',0,a)
S(B[19],B[20],bg='gate',opt=PAL,actors=[bro('judah',740,face=.9,talk=spk(19,'judah',None),mood=[[0,'worry'],[sl,'sad']],**merge(kneel_pray(pl-.3),{})),bro('benjamin',420,face=.9,s=.8,mood=[[0,'fear']]),K(1500,face=-.9,mood=[[0,'worry'],[gr2,'sad']])])
# L20 servants out, wept
a=B[20];sn=wk(20,'sent',0,a);wp2=wk(20,'wept',0,a)
S(B[20],B[21],bg='gate',opt=PAL,actors=[K(960,face=.2,mood=[[0,'worry'],[sn,'sad'],[wp2,'sad']],**merge(cry(wp2-.4),shout(wp2,hold=1.5))),
 A('servant',s=.95,y=Y,x=[[0,500],[sn,500],[sn+1.6,-300]],face=-.9,exit=True),A('servant2',s=.95,y=Y,x=[[0,1450],[sn+.2,1450],[sn+1.8,2300]],face=.9,exit=True),
 A('keeper',s=.95,y=Y,x=[[0,300],[sn+.3,300],[sn+1.8,-300]],face=-.9,exit=True)])
# L21 I am Joseph
a=B[21];ij=wk(21,'joseph',0,a);tf=wk(21,'terrified',0,a)
S(B[21],B[22],bg='gate',opt=PAL,flash=[[0,0],[ij-.1,0],[ij+.1,.3],[ij+.8,0]],actors=[K(620,face=.9,talk=spk(21,None,'joseph'),mood=[[0,'worry'],[ij,'joy']],**merge(reveal(ij-.2,hold=1.6),{})),
 bro('judah',1250,mood=[[0,'shock']],**merge(cower(tf-1.0,hold=2.0),{})),bro('reuben',1450,mood=[[0,'shock'],[tf,'fear']]),bro('b3',1650,mood=[[0,'shock'],[tf,'fear']])])
# L22 God sent me
a=B[22];cc=wk(22,'close',0,a);so=wk(22,'sold',0,a);gd2=wk(22,'god',0,a);lv=wk(22,'lives',0,a)
S(B[22],B[23],bg='gate',opt=PAL,beams=[{'x':620,'y0':-50,'y1':900,'w':380,'a':[[0,0],[gd2-.3,0],[gd2+.8,.55]]}],actors=[K(620,face=.9,talk=spk(22),mood=[[0,'joy'],[so,'sad'],[gd2,'awe']],**merge(point(gd2-.3,hold=1.4,tgt=[60,-200]),{})),
 bro('judah',[[0,1650],[cc,1650],[cc+1.4,1150]] if False else 1150,mood=[[0,'fear'],[so,'sad']]),bro('reuben',1350,mood=[[0,'fear'],[so,'sad']]),bro('b3',1550,mood=[[0,'fear'],[gd2,'neutral']])])
# L23 kissed and wept
a=B[23];ks=wk(23,'kissed',0,a);wp3=wk(23,'wept',0,a)
S(B[23],B[24],bg='gate',opt=PAL,actors=[K(880,face=.95,mood=[[0,'joy']],aw=[[0,0],[ks-.2,0],[ks+.4,1]],armN=[[ks+.4,[200,-125]]],armF=[[ks+.4,[180,-95]]],cry=[[0,0],[ks,0],[ks+.5,1]],smile=[[0,0],[ks,1]]),
 A('benjamin',s=.9,y=Y,x=1060,face=-.95,mood=[[0,'sad'],[ks,'joy']],aw=[[0,0],[ks-.2,0],[ks+.4,1]],armN=[[ks+.4,[200,-125]]],armF=[[ks+.4,[180,-95]]],cry=[[0,0],[ks,0],[ks+.5,1]]),
 bro('judah',1380,mood=[[0,'worry'],[ks+1,'joy']]),bro('reuben',1580,mood=[[0,'worry'],[ks+1,'joy']]),bro('b3',1760,mood=[[0,'worry'],[ks+1,'joy']])])
# L24 pharaoh glad, wagons
a=B[24];fa2=wk(24,'father',0,a);bs=wk(24,'best',0,a);wg=wk(24,'wagons',0,a);fo=wk(24,'food',0,a)
S(B[24],B[25],nocut=1,bg='gate',opt=PAL,props=[lab(960,170,1.1,'BEST OF EGYPT',la(bs-.1,bs+2.4)),{'t':'wagon','x':[[0,3000],[wg-.6,3000],[wg-.25,1750],[wg+2.2,1350]],'y':[[0,915]],'s':[[0,.001],[wg-.3,.001],[wg-.2,1.0]],'mv':[[0,1]]},pp(fo,1700,925,1.2,'jar')],
 actors=[A('pharaoh',s=1.0,y=Y,x=520,face=.9,mood=[[0,'joy']],talk=spk(24),**merge(point(bs-.3,hold=1.4,tgt=[230,-90]),{})),K(960,face=.9,s=.001) if False else bro('judah',860,face=.9,s=.9,mood=[[0,'joy']])])
# L25 hurry home
a=B[25];al=wk(25,'alive',0,a);hs2=wk(25,'stopped',0,a);wg2=wk(25,'wagons',0,a)
S(B[25],B[26],nocut=1,bg='camp',opt=DAWN if False else {'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000},props=[lab(960,170,1.1,'JOSEPH IS ALIVE!',la(al-.1,al+2.6)),{'t':'wagon','x':[[0,-500],[wg2-1.5,-500],[wg2-.2,150],[wg2+2.5,560]],'y':[[0,915]],'s':1.0,'face':1,'mv':[[0,1]]}],
 actors=[A('jacobM',s=1.0,y=Y,x=1500,face=-.9,mood=[[0,'neutral'],[hs2,'shock'],[wg2,'awe']]),A('judah',s=.95,y=Y,x=[[0,-200],[al-1.2,-200],[al+.6,900]],face=.9,talk=spk(25,None,'alive'),mood=[[0,'joy']]),A('reuben',s=.95,y=Y,x=[[0,-350],[al-1.0,-350],[al+.8,700]],face=.9,mood=[[0,'joy']])])
# L26 it is enough
a=B[26];en=wk(26,'enough',0,a);di=wk(26,'die',0,a)
S(B[26],B[27],bg='camp',opt={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000},rays=1500,actors=[A('jacobM',s=1.0,y=Y,x=960,face=.3,talk=spk(26),mood=[[0,'awe'],[en,'joy'],[di,'sad']],**merge(praise(en-.3,hold=1.6),cry(en)))])
# L27 pit -> table
a=B[27];p1=wk(27,'pit',0,a);p2=wk(27,'table',0,a);p3=wk(27,'worst',0,a)
S(B[27],B[27]+p2-.35,bg='camp',opt=ANG if False else {'sky':'harsh','sx':1500,'oakx':-3000,'tentx':-3000},props=[{'t':'hole','x':960,'y':935,'s':3.2},lab(960,170,1.1,'THE PIT',la(p1-.2,p2-.5))],actors=[A('josephP',s=.6,y=895,x=960,face=0,cry=1,sq=.5,aw=[[0,1]],armN=[[0,[190,-120]]],armF=[[0,[-190,-120]]])])
S(B[27]+p2-.35,B[27]+p3-.3,bg='interior',opt=PAL,props=[{'t':'bowl','x':620,'y':925,'s':1.5},{'t':'bread','x':960,'y':925,'s':1.5},{'t':'bowl','x':1300,'y':925,'s':1.5},lab(960,170,1.1,'THE TABLE',la(.1,p3-p2-.1))],actors=[K(440,face=.9,mood=[[0,'joy']]),bro('judah',1650,mood=[[0,'joy']])])
S(B[27]+p3-.3,B[28],bg='camp',opt=PAL,rays=1500,actors=[K(620,face=.9,mood=[[0,'joy']]),bro('judah',1000,face=-.9,s=.9,mood=[[0,'joy']]),bro('reuben',1200,face=-.9,s=.9,mood=[[0,'joy']]),bro('benjamin',1400,face=-.9,s=.8,mood=[[0,'joy']]),A('jacobM',s=.8,y=Y,x=1620,face=-.9,mood=[[0,'joy']])])
J1={'bg':'gate','opt':PAL,'actors':[{'char':'josephK','chain':1,'seed':.2,'s':1.0,'y':915,'x':860,'face':.9,'smile':1},{'char':'benjamin','seed':.4,'s':.9,'y':915,'x':1080,'face':-.9,'smile':1}]}
J2={'bg':'camp','opt':PAL,'actors':[{'char':'josephK','chain':1,'seed':.3,'s':1.0,'y':925,'x':960,'face':.3,'smile':1}]}
J3={'bg':'gate','opt':PAL,'actors':[{'char':'judah','seed':.3,'s':1.0,'y':925,'x':960,'face':.3,'smile':.6}]}
J4={'bg':'interior','actors':[{'char':'josephK','chain':1,'seed':.4,'s':.95,'y':925,'x':960,'face':.3,'smile':.5}]}
u_a={'bg':'camp','opt':{'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000},'props':[{'t':'altar','x':1300,'y':960,'s':1.0,'fire':1}],'actors':[{'char':'josephK','chain':1,'seed':.2,'s':1.1,'y':905,'x':860,'face':.8,'bow':.2,'smile':.6}]}
card(B[28],B[29],{'kind':'verse','ref':'GENESIS 45:5','text':'Now therefore be not grieved, nor angry with yourselves, that ye sold me hither: for God did send me before you to preserve life.'})
card(B[29],B[30],{'kind':'point','tag':'APPLICATION 1','head':'Forgiveness sets us free','sub':'Forgive, and bitterness will not rule your heart.','under':J1})
card(B[30],B[31],{'kind':'point','tag':'APPLICATION 2','head':'God can use even our hardest days','sub':'God sent Joseph ahead to save many lives.','under':J2})
card(B[31],B[32],{'kind':'point','tag':'APPLICATION 3','head':'People can change','sub':'It is never too late to turn back, and make things right.','under':J3})
card(B[32],B[33],{'kind':'point','tag':'A QUESTION FOR YOU','head':'Who do you need to forgive today?','under':J4})
card(B[33],B[34],{'kind':'point','head':'God forgives you.\nSo you can forgive others.','under':u_a})
card(B[34],B[35],{'kind':'prayer'})
card(B[35],B[36],{'kind':'preview','day':'DAY 16','gen':'GENESIS 46–50','sub':"Jacob's family moves to Egypt, and a father meets his lost son."})
card(B[36],DUR+.5,{'kind':'subscribe'})

autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
json.dump({'scenes':SC},open('/root/proto/day15.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open('/root/proto/words_day15.json','w'))
print(len(SC),'scenes; dur',DUR)
