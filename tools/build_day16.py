import json,math,random,sys
sys.path.insert(0,'/home/claude/proto')
from beats import *
from camera import narr_cut
D='/root/faceless-shorts/day16/data/'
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
PAL={'sky':'gold','sx':1500,'oakx':-3000,'tentx':-3000}
DAWN={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000}
HARSH={'sky':'harsh','sx':1500,'oakx':-3000,'tentx':-3000}
NGT={'sky':'night','sx':1500,'oakx':-3000,'tentx':-3000}
def K(x,**k):
    d=dict(chain=1,s=1.0,y=Y,x=x);d.update(k);return A('josephK',**d)
def JB(x,**k):
    d=dict(s=1.0,y=Y,x=x);d.update(k);return A('jacobM',**d)
def bro(c,x,face=-.9,s=.95,**k):return A(c,s=s,y=Y,x=x,face=face,**k)
def pp(t,x,y,s,tt='silver',**k):d={'t':tt,'x':x,'y':y,'s':pop(t,s)};d.update(k);return d
def beam(x,t0,w=420,a=.6):return {'x':x,'y0':-50,'y1':900,'w':w,'a':[[0,0],[max(t0-.3,.01),0],[t0+.8,a]]}
def walk(x0,x1,t0,t1):return [[0,x0],[t0,x0],[t1,x1]]
# L0 hook
a=B[0];ar=wk(0,'arms',0,a)
S(B[0],B[1],nocut=1,bg='camp',opt=DAWN,actors=[JB(640,face=.9,mood=[[0,'sad'],[ar-.5,'awe'],[ar,'joy']],**merge(cry(ar),{})),K(1300,face=-.9,mood=[[0,'neutral'],[ar-.4,'joy']],**merge(open_palms(ar-.4,hold=2.2),{}))])
# L1 God planning
a=B[1];pl=wk(1,'planning',0,a);hu=wk(1,'hurt',0,a);gd=wk(1,'god',0,a)
S(B[1],B[2],bg='throne',opt=PAL,beams=[beam(960,gd)],actors=[K(960,face=.3,mood=[[0,'neutral'],[gd,'awe'],[hu-.2,'sad'],[hu+1.0,'joy']],**merge(praise(pl-.2,hold=1.8),{}))])
card(B[2],B[3],{'kind':'title','day':'DAY 16','sub':'GENESIS 46–50  ·  GOD MEANT IT FOR GOOD'})
# L3 recap
a=B[3];jo=wk(3,'joseph',0,a);br=wk(3,'bring',0,a)
S(B[3],B[4],nocut=1,bg='throne',opt=PAL,props=[{'t':'throne','x':1380,'y':Y,'s':1.0,'dy':-300}],actors=[K(560,face=.9,talk=spk(3,'told','joseph'),mood=[[0,'neutral'],[jo,'joy']],**merge(praise(jo-.1,hold=1.2),{})),
 A('pharaoh',s=1.0,y=Y-60,x=1380,face=-.9,sit=[[0,1]],mood=[[0,'neutral'],[br,'joy']],talk=spk(3,'pharaoh','egypt'),**merge(point(br-.3,hold=1.4,tgt=[200,-90]),{}))])
# L4 pack, Beersheba
a=B[4];pk=wk(4,'packed',0,a);bs=wk(4,'beersheba',0,a);of=wk(4,'offered',0,a)
sp=bs-.4
S(B[4],B[4]+sp,nocut=1,bg='camp',opt=PAL,props=[pp(pk,1480,915,1.0,'wagon',face=-1,mv=0),pp(pk+.3,1750,905,1.2,'donkey',face=-1,load=1,mv=0)],
 actors=[JB(760,face=.9,mood=[[0,'neutral'],[pk,'joy']],talk=spk(4,'so','whole'),**merge(point(pk-.4,hold=1.6,tgt=[235,-90]),{}))])
S(B[4]+sp,B[5],nocut=1,bg='camp',opt=DAWN,props=[pp(of-sp-1.0,1350,960,1.0,'altar',fire=[[0,0],[of-sp,0],[of-sp+1.0,1]]),lab(960,170,1.1,'BEERSHEBA',la(.1,of-sp-.2))],
 actors=[JB(760,face=.9,mood=[[0,'neutral'],[of-sp,'awe']],**merge(kneel_pray(of-sp-.8),{}))])
# L5 God speaks at night
a=B[5];ni=wk(5,'night',0,a);gd=wk(5,'god',0,a);af=wk(5,'afraid',0,a);na=wk(5,'nation',0,a);wi=wk(5,'with',0,a)
S(B[5],B[6],nocut=1,bg='night',opt=NGT,props=[lab(960,170,1.1,'FEAR NOT',la(af-.1,na-.5)),lab(960,170,1.1,'I WILL GO WITH YOU',la(wi-.2,wi+2.4))],beams=[beam(760,gd,w=460,a=.55)],
 actors=[JB(760,face=.5,talk=[],mood=[[0,'neutral'],[gd,'awe'],[af,'fear'],[wi,'joy']],**merge(kneel_pray(gd-.3),{}))])
# L6 seventy go down
a=B[6];se=wk(6,'seventy',0,a);wn=wk(6,'went',0,a);ju=wk(6,'judah',0,a);ah=wk(6,'ahead',0,a);gs=wk(6,'goshen',0,a);T6=B[7]-B[6]
S(B[6],B[7],nocut=1,bg='camp',opt=PAL,props=[lab(960,170,1.1,'70 PEOPLE',la(se-.1,wn+1.2)),lab(960,170,1.1,'GOSHEN',la(gs-.1,T6)),{'t':'wagon','x':[[0,-300],[T6,1500]],'y':[[0,915]],'s':1.0,'face':1,'mv':[[0,1]]},{'t':'wagon','x':[[0,-700],[T6,1100]],'y':[[0,915]],'s':1.0,'face':1,'mv':[[0,1]]}],
 actors=[JB(max(0,1)+300 if False else [[0,300],[T6,1700]],face=.9,s=.95,lin=['x'],amp=0,aw=[[0,1]],armN=[[0,[60,-40]]],armF=[[0,[20,-40]]]),
  A('judah',s=.95,y=Y,x=[[0,500],[ju,500],[ah+1.2,1850]],face=.9,mood=[[0,'neutral']],lin=['x'],talk=[])])
# L7 chariot and hug
a=B[7];ch=wk(7,'chariot',0,a);sw=wk(7,'saw',0,a);th=wk(7,'threw',0,a);wp=wk(7,'wept',0,a);sp=sw-.2
S(B[7],B[7]+sp,nocut=1,bg='gate',opt=PAL,props=[{'t':'chariot','x':[[0,-350],[sp,900]],'y':[[0,975]],'s':1.5,'mv':[[0,0],[sp,60]]}],
 actors=[A('josephK',chain=1,s=.95,y=[[0,805]],x=[[0,-350],[sp,900]],face=1,mood=[[0,'joy']],lin=['x'],aw=[[0,1]],armN=[[0,[190,-210]]],armF=[[0,[60,-30]]])])
t0=th-sp
S(B[7]+sp,B[8],bg='gate',opt=PAL,actors=[K(880,face=.95,mood=[[0,'joy']],aw=[[0,0],[t0-.2,0],[t0+.4,1]],armN=[[t0+.4,[200,-125]]],armF=[[t0+.4,[180,-95]]],cry=[[0,0],[wp-sp,0],[wp-sp+.5,1]],smile=[[0,0],[t0,1]]),
 JB(1060,face=-.95,mood=[[0,'awe'],[t0,'joy']],aw=[[0,0],[t0-.2,0],[t0+.4,1]],armN=[[t0+.4,[200,-125]]],armF=[[t0+.4,[180,-95]]],cry=[[0,0],[wp-sp,0],[wp-sp+.5,1]])])
# L8 now I can die in peace
a=B[8];di=wk(8,'die',0,a);se8=wk(8,'seen',0,a)
S(B[8],B[9],bg='gate',opt=PAL,actors=[JB(900,face=.5,talk=spk(8),mood=[[0,'joy'],[di,'awe']],cry=1,**merge(praise(di-.3,hold=1.6),{})),K(1350,face=-.9,mood=[[0,'joy']],cry=1,**merge(listen(.3),{}))])
# L9 before Pharaoh
a=B[9];fi=wk(9,'five',0,a);ol=wk(9,'old',0,a);hu=wk(9,'hundred',0,a)
S(B[9],B[10],nocut=1,bg='throne',opt=PAL,props=[{'t':'throne','x':1560,'y':Y,'s':1.0,'dy':-300},lab(960,170,1.1,'130 YEARS',la(hu-.1,hu+2.4))],
 actors=[K(380,face=.9,mood=[[0,'neutral']]),JB(800,face=.9,mood=[[0,'neutral'],[hu,'neutral']],talk=spk(9,'and','years'),**merge(nod(hu,1),{})),
  A('pharaoh',s=1.0,y=Y-60,x=1560,face=-.9,sit=[[0,1]],mood=[[0,'neutral']],talk=spk(9,'pharaoh','old'),**merge(point(ol-.5,hold=1.0,tgt=[200,-90]),{})),
  bro('reuben',1050,s=.5,y=760) if False else A('reuben',s=.5,y=760,x=960,face=-.9),A('judah',s=.5,y=765,x=1040,face=-.9),A('b3',s=.5,y=760,x=1120,face=-.9),A('b4',s=.5,y=765,x=1200,face=-.9)])
# L10 Jacob blesses Pharaoh
a=B[10];bl=wk(10,'blessed',0,a);bt=wk(10,'best',0,a);gs=wk(10,'goshen',0,a)
S(B[10],B[11],nocut=1,bg='throne',opt=PAL,props=[{'t':'throne','x':1400,'y':Y,'s':1.0,'dy':-300},lab(960,170,1.1,'LAND OF GOSHEN',la(gs-.2,gs+2.2))],beams=[beam(700,bl,w=400,a=.5)],
 actors=[JB(700,face=.9,mood=[[0,'neutral'],[bl,'awe']],**merge(praise(bl-.3,hold=1.6),{})),A('pharaoh',s=1.0,y=Y-60,x=1400,face=-.9,sit=[[0,1]],mood=[[0,'neutral'],[bt,'joy']],talk=spk(10,'and','egypt'),**merge(point(bt-.3,hold=1.6,tgt=[200,-90]),{}))])
# L11 famine: money, animals, land
a=B[11];fm=wk(11,'famine',0,a);mo=wk(11,'money',0,a);an=wk(11,'animals',0,a);la_=wk(11,'land',0,a);gr=wk(11,'grain',0,a);sv=wk(11,'starving',0,a)
S(B[11],B[12],nocut=1,bg='camp',opt=HARSH,props=[{'t':'wheat','thin':1,'x':300,'y':925,'s':1.3,'g':1},{'t':'wheat','thin':1,'x':1700,'y':925,'s':1.3,'g':1},
  lab(960,170,1.1,'NO MONEY',la(mo-.1,an-.2)),lab(960,170,1.1,'NO ANIMALS',la(an-.1,la_-.2)),lab(960,170,1.1,'NO LAND',la(la_-.1,gr-.2)),
  pp(gr,1250,925,1.4,'jar'),pp(gr+.2,1380,925,1.4,'bowl')],
 actors=[K(760,face=.9,mood=[[0,'worry'],[gr,'neutral']],**merge(point(gr-.3,hold=1.8,tgt=[230,-90]),{})),A('servant',s=.95,y=Y,x=1050,face=-.9,mood=[[0,'worry'],[sv,'sad']],**merge(open_palms(mo-.2,hold=1.4),{})),A('servant2',s=.95,y=Y,x=1600,face=-.9,mood=[[0,'worry'],[sv,'sad']],**merge(shrug(an),{}))])
# L12 saved our lives, grew
a=B[12];sa=wk(12,'saved',0,a);gw=wk(12,'grew',0,a);sn=wk(12,'seventeen',0,a)
S(B[12],B[13],nocut=1,bg='camp',opt=PAL,props=[lab(960,170,1.1,'17 MORE YEARS',la(sn-.1,B[13]-B[12])),pp(gw,1250,905,1.5,'sheep',seed=1),pp(gw+.3,1450,905,1.5,'sheep',seed=2),pp(gw+.6,1650,905,1.5,'sheep',seed=3)],
 actors=[K(560,face=.9,mood=[[0,'neutral'],[sa,'joy']],**merge(praise(sa+.4,hold=1.4),{})),A('servant',s=.95,y=Y,x=950,face=-.9,mood=[[0,'joy']],**merge(bow_down(sa-.2,hold=1.2,depth=.7),{}))])
# ---- bedchamber scenes (Jacob old and sick, in his bed in the palace of Goshen) ----
BEDX=440;JX=600;JY=775;LX=680;LY=700
def BED():return [{'t':'bed','x':BEDX,'y':925,'s':1.5,'dy':-300},{'t':'blanket','x':BEDX,'y':925,'s':1.5,'dy':300}]
def JBed(**k):
    d=dict(s=1.0,y=JY,x=JX,face=.9,sit=[[0,1]]);d.update(k);return A('jacobM',**d)
RA_={'aw':[[0,1]],'armN':[[0,[110,-60]]],'armF':[[0,[60,-30]]]}
# L13 promise, bury me in Canaan
a=B[13];kn=wk(13,'knew',0,a);pr=wk(13,'promise',0,a);cn=wk(13,'canaan',0,a);ho=wk(13,'home',0,a)
S(B[13],B[14],nocut=1,bg='chamber',props=BED()+[lab(1200,170,1.1,'TAKE ME HOME',la(ho-.1,ho+2.0))],
 actors=[K(1150,face=-.9,mood=[[0,'neutral'],[kn,'sad']],**merge(nod(pr+.6,2),{})),JBed(talk=spk(13,'promise','fathers'),mood=[[0,'neutral'],[pr,'sad']],**merge(point(cn-.5,hold=1.8,tgt=[235,-70]),{}))])
# L14 Manasseh and Ephraim visit
a=B[14];sk=wk(14,'sick',0,a);ma=wk(14,'manasseh',0,a);ep=wk(14,'ephraim',0,a)
S(B[14],B[15],nocut=1,bg='chamber',props=BED()+[lab(1300,170,1.1,'MANASSEH',la(ma-.1,ep-.15)),lab(1300,170,1.1,'EPHRAIM',la(ep-.1,ep+2.0))],
 actors=[K([[0,2300],[sk,2300],[sk+1.4,1350]],face=-.9,lin=['x'],mood=[[0,'worry']]),A('kidA',s=.65,y=Y,x=[[0,2400],[sk+.3,2400],[sk+1.7,1070]],face=-.9,lin=['x']),A('kidB',s=.55,y=Y,x=[[0,2500],[sk+.5,2500],[sk+1.9,920]],face=-.9,lin=['x']),
  JBed(mood=[[0,'sad']],**RA_)])
# L15 blind Jacob kisses the boys
a=B[15];bl=wk(15,'blind',0,a);ks=wk(15,'kissed',0,a);ch=wk(15,'children',0,a)
S(B[15],B[16],nocut=1,bg='chamber',props=BED(),actors=[JBed(sq=.7,talk=spk(15),mood=[[0,'sad'],[ks,'joy'],[ch,'awe']],cry=[[0,0],[ch-.5,0],[ch,1]],**merge(embrace(ks-.2),{})),
 A('kidA',s=.65,y=Y,x=[[0,1070],[ks-.6,1070],[ks,880]],face=-.9,lin=['x'],mood=[[0,'neutral'],[ks,'joy']]),A('kidB',s=.55,y=Y,x=[[0,920],[ks-.4,920],[ks+.2,810]],face=-.9,lin=['x'],mood=[[0,'neutral'],[ks,'joy']]),K(1350,face=-.9,mood=[[0,'worry'],[ch,'joy']],**merge(listen(.3),{}))])
# L16 crossed hands
a=B[16];pl=wk(16,'placed',0,a);cr=wk(16,'crossed',0,a);yg=wk(16,'younger',0,a)
S(B[16],B[17],nocut=1,bg='chamber',props=BED()+[lab(1300,170,1.1,'CROSSED HANDS',la(cr-.1,cr+2.6))],
 actors=[K(1350,face=-.9,mood=[[0,'neutral'],[cr,'worry']],**merge(point(pl-.3,hold=1.5,tgt=[220,-80]),{})),A('kidA',s=.65,y=Y,x=1000,face=-.9,mood=[[0,'neutral']]),A('kidB',s=.55,y=Y,x=850,face=-.9,mood=[[0,'neutral'],[yg,'joy']]),
  JBed(sq=.5,mood=[[0,'neutral'],[cr,'awe']],aw=[[0,1]],armN=[[0,[110,-60]],[cr-.4,[110,-60]],[cr+.4,[195,-95]]],armF=[[0,[60,-30]],[cr-.4,[60,-30]],[cr+.4,[170,-125]]])])
# L17 I know, my son
a=B[17];no=wk(17,'no',0,a);ol=wk(17,'oldest',0,a);kw=wk(17,'know',0,a);pn=wk(17,'plan',0,a)
S(B[17],B[18],nocut=1,bg='chamber',props=BED(),actors=[K(1350,face=-.9,talk=spk(17,'joseph','oldest'),mood=[[0,'worry'],[ol,'anger'],[kw,'worry']],**merge(point_finger(ol-.4,hold=1.4,tgt=[200,-90]),{})),
 A('kidA',s=.65,y=Y,x=1000,face=-.9),A('kidB',s=.55,y=Y,x=850,face=-.9),JBed(talk=spk(17,'but','both'),mood=[[0,'neutral'],[kw,'joy'],[pn,'awe']],**merge(nod(kw,2),RA_))])
# L18 twelve sons gather
a=B[18];tw=wk(18,'twelve',0,a)
front=[('reuben',950),('judah',1100),('b3',1250),('b4',1400),('b5',1550)]
back=[('benjamin',1020),('servant',1170),('servant2',1320),('laban',1470),('elder2',1620),('elder',1770)]
S(B[18],B[19],nocut=1,bg='chamber',props=BED()+[lab(1300,170,1.1,'12 SONS',la(tw-.1,tw+2.6))],
 actors=[JBed(talk=spk(18,'come','you'),mood=[[0,'neutral'],[tw,'joy']],**merge(praise(tw+.2,hold=1.8),{}))]+[bro(c,x,s=.8,face=-.9,mood=[[0,'neutral'],[tw+.6,'joy']]) for c,x in front]+[A(c,s=.55,y=770+(i%2)*10,x=x,face=-.9) for i,(c,x) in enumerate(back)]+[K(810,face=-.9,s=.8)])
# L19 Judah blessing
a=B[19];jd=wk(19,'judah',0,a);pr_=wk(19,'praise',0,a);sf=wk(19,'staff',0,a);kg=wk(19,'king',0,a)
S(B[19],B[20],nocut=1,bg='chamber',props=BED()+[pp(sf-.4,1750,945,1.3,'rod'),lab(1300,170,1.1,'A KING FROM JUDAH',la(kg-.3,B[20]-B[19]))],beams=[beam(1100,jd,w=400,a=.5)],
 actors=[JBed(talk=spk(19),mood=[[0,'neutral'],[jd,'joy']],**merge(point_finger(jd-.3,hold=1.6,tgt=[235,-90]),{})),A('judah',s=1.0,y=Y,x=1100,face=-.9,mood=[[0,'neutral'],[jd,'joy'],[kg,'awe']],**merge(listen(jd),{})),
  A('b3',s=.7,y=770,x=1500,face=-.9,mood=[[0,'joy']]),A('b4',s=.7,y=775,x=1650,face=-.9,mood=[[0,'joy']])])
# L20 bury me, Jacob dies in his bed
a=B[20];bu=wk(20,'bury',0,a);ma_=wk(20,'machpelah',0,a);la2=wk(20,'lay',0,a);gn=wk(20,'gone',0,a)
S(B[20],B[21],nocut=1,bg='chamber',props=BED()+[lab(1300,170,1.1,'MACHPELAH',la(ma_-.1,la2-.3))],
 actors=[A('jacobM',s=1.0,face=.9,x=[[0,JX],[la2,JX],[la2+.9,LX]],y=[[0,JY],[la2,JY],[la2+.9,LY]],talk=spk(20,'bury','machpelah'),mood=[[0,'sad'],[la2,'neutral']],sit=[[0,1],[la2-.1,1],[la2+.4,0]],rot=[[0,0],[la2,0],[la2+.9,-1.5]],sq=[[0,0],[la2+.6,1]],aw=[[0,1]],armN=[[0,[110,-60]],[la2,[110,-60]],[la2+.9,[20,100]]],armF=[[0,[60,-30]],[la2,[60,-30]],[la2+.9,[-20,100]]]),
  K(1100,face=-.9,mood=[[0,'sad'],[gn,'sad']],cry=[[0,0],[gn-.2,0],[gn+.4,1]],**merge(listen(.2),{}))])
# L21 Joseph mourns at the bedside
a=B[21];wp=wk(21,'wept',0,a);ks=wk(21,'kissed',0,a);sv=wk(21,'seventy',0,a)
S(B[21],B[22],nocut=1,bg='chamber',props=BED()+[lab(1300,170,1.1,'70 DAYS',la(sv-.1,B[22]-B[21]))],
 actors=[A('jacobM',s=1.0,y=LY,x=LX,face=.9,rot=-1.5,sq=1,aw=[[0,1]],armN=[[0,[20,100]]],armF=[[0,[-20,100]]]),K(900,face=-.9,mood=[[0,'sad']],cry=[[0,0],[wp-.2,0],[wp+.4,1]],**merge(bow_down(wp-.6,hold=2.0,depth=.55),{})),
  A('servant',s=.9,y=Y,x=1350,face=-.9,mood=[[0,'sad']],cry=1,**merge(bow_down(sv-.4,hold=1.6,depth=.6),{})),A('servant2',s=.9,y=Y,x=1600,face=-.9,mood=[[0,'sad']],cry=1,**merge(bow_down(sv-.2,hold=1.6,depth=.6),{}))])
# L22 procession and burial
a=B[22];gt=wk(22,'great',0,a);cv=wk(22,'cave',0,a);bu2=wk(22,'buried',0,a);T22=B[23]-B[22];sp=bu2-.5
S(B[22],B[22]+sp,nocut=1,bg='camp',opt=PAL,props=[lab(960,170,1.1,'GREAT PROCESSION',la(gt-.1,gt+2.6)),{'t':'chariot','x':[[0,-400],[sp,2000]],'y':[[0,975]],'s':1.5,'mv':[[0,0],[sp,60]]},{'t':'chariot','x':[[0,-900],[sp,1500]],'y':[[0,975]],'s':1.5,'mv':[[0,0],[sp,60]]}],
 actors=[K([[0,100],[sp,1900]],face=.9,lin=['x'],amp=0,aw=[[0,1]],armN=[[0,[60,-40]]],armF=[[0,[20,-40]]]),A('judah',s=.95,y=Y,x=[[0,-100],[sp,1700]],face=.9,lin=['x'],amp=0,aw=[[0,1]],armN=[[0,[60,-40]]],armF=[[0,[20,-40]]]),A('reuben',s=.95,y=Y,x=[[0,-300],[sp,1500]],face=.9,lin=['x'],amp=0,aw=[[0,1]],armN=[[0,[60,-40]]],armF=[[0,[20,-40]]])])
S(B[22]+sp,B[23],nocut=1,bg='camp',opt=DAWN,props=[{'t':'mound','x':1350,'y':925,'s':1.2},lab(960,170,1.1,'WITH ABRAHAM AND SARAH',la(.3,T22-sp-.3))],
 actors=[K(760,face=.9,mood=[[0,'sad']],**merge(bow_down(.3,hold=2.0,depth=.4),{})),A('judah',s=.95,y=Y,x=520,face=.9,mood=[[0,'sad']],**merge(bow_down(.5,hold=2.0,depth=.4),{}))])
# L23 brothers worry
a=B[23];wo=wk(23,'worry',0,a);hs=wk(23,'hates',0,a);pb=wk(23,'pays',0,a)
S(B[23],B[24],nocut=1,bg='camp',opt=PAL,props=[lab(960,170,1.1,'WILL JOSEPH HATE US?',la(hs-.2,hs+2.6))],
 actors=[bro('judah',640,face=.9,mood=[[0,'neutral'],[wo,'worry'],[hs,'fear']],**merge(doubt(wo,hold=2.0),{})),bro('reuben',960,face=.9,mood=[[0,'neutral'],[wo,'worry'],[hs,'fear']],**merge(cower(hs,hold=1.6),{})),bro('b3',1280,face=.9,mood=[[0,'neutral'],[wo,'worry'],[pb,'fear']],**merge(shrug(wo+.6),{}))])
# L24 message, bow
a=B[24];me=wk(24,'message',0,a);bd=wk(24,'bowed',0,a);sr=wk(24,'servants',0,a)
S(B[24],B[25],nocut=1,bg='throne',opt=PAL,actors=[K(1450,face=-.9,mood=[[0,'neutral'],[bd,'worry']],**merge(listen(bd),{})),
 A('servant',s=.9,y=Y,x=[[0,300],[me,300],[me+1.6,1000]],face=.9,lin=['x'],mood=[[0,'neutral']]),
 bro('judah',760,face=.9,mood=[[0,'fear']],**merge(bow_down(bd-.3,hold=2.0,depth=1.0),{})),bro('reuben',580,face=.9,mood=[[0,'fear']],**merge(bow_down(bd-.1,hold=2.0,depth=1.0),{}))])
# L25 God meant it for good
a=B[25];we=wk(25,'wept',0,a);gp=wk(25,'god',0,a);gd2=wk(25,'god',1,a);ev=wk(25,'evil',0,a);go=wk(25,'good',0,a)
S(B[25],B[26],nocut=1,bg='throne',opt=PAL,props=[lab(960,170,1.1,'GOD MEANT IT FOR GOOD',la(go-.2,go+3.0))],beams=[beam(620,gp,w=400,a=.55)],
 actors=[K(620,face=.9,talk=spk(25,'do','alive'),mood=[[0,'sad'],[gp,'awe'],[go,'joy']],cry=[[0,0],[we-.2,0],[we+.4,1]],**merge(point_finger(gp-.3,hold=1.4,tgt=[130,-215]),{})),
  bro('judah',1250,face=-.9,mood=[[0,'fear'],[go,'joy']],**merge(bow_down(.2,hold=2.5,depth=.6),{})),bro('reuben',1500,face=-.9,mood=[[0,'fear'],[go,'joy']],**merge(bow_down(.4,hold=2.5,depth=.6),{}))])
# L26 comforted
a=B[26];kd=wk(26,'kindly',0,a);li=wk(26,'little',0,a)
S(B[26],B[27],nocut=1,bg='throne',opt=PAL,actors=[K(780,face=.95,mood=[[0,'joy']],aw=[[0,0],[kd-.4,0],[kd+.2,1]],armN=[[kd+.2,[200,-125]]],armF=[[kd+.2,[180,-95]]],talk=spk(26)),
 bro('judah',960+260,face=-.95,mood=[[0,'sad'],[kd,'joy']],aw=[[0,0],[kd-.4,0],[kd+.2,1]],armN=[[kd+.2,[200,-125]]],armF=[[kd+.2,[180,-95]]],cry=[[0,0],[kd,0],[kd+.5,1]]),
 bro('reuben',1650,face=-.9,mood=[[0,'sad'],[li,'joy']]),bro('b3',1800,face=-.9,mood=[[0,'sad'],[li,'joy']])])
# L27 Joseph lives 110
a=B[27];hn=wk(27,'hundred',0,a);gg=wk(27,'great',0,a)
S(B[27],B[28],nocut=1,bg='throne',opt=PAL,props=[lab(960,170,1.1,'110 YEARS',la(hn-.1,hn+2.4))],
 actors=[K(960,face=.3,talk=spk(27),mood=[[0,'joy']],**merge(praise(gg,hold=1.6),{})),A('kidC',s=.5,y=Y,x=640,face=.5),A('kidD',s=.45,y=Y,x=1260,face=-.5),A('kidE',s=.42,y=Y,x=1480,face=-.6),A('kidF',s=.45,y=Y,x=470,face=.6)])
# L28 carry my bones; coffin
a=B[28];su=wk(28,'promise',0,a);bn=wk(28,'bones',0,a);dd=wk(28,'died',0,a);cf=wk(28,'coffin',0,a);T28=B[29]-B[28];sp=dd-.5
S(B[28],B[28]+sp,nocut=1,bg='chamber',props=BED()+[lab(1300,170,1.1,'CARRY MY BONES',la(bn-.3,sp-.1))],
 actors=[K(JX,y=JY,face=.9,sit=[[0,1]],talk=spk(28),mood=[[0,'awe'],[bn,'sad']],**merge(point(su-.3,hold=1.4,tgt=[235,-70]),{})),bro('judah',1150,face=-.9,mood=[[0,'sad']],**merge(nod(bn+.2,2),{})),bro('reuben',1370,face=-.9,mood=[[0,'sad']],**merge(nod(bn+.5,2),{}))])
S(B[28]+sp,B[29],nocut=1,bg='chamber',props=BED()+[pp(cf-sp,1000,930,1.2,'coffin')],
 actors=[A('josephK',chain=1,s=[[0,1],[cf-sp-.2,1],[cf-sp,.001]],face=.9,x=[[0,JX],[.5,JX],[1.4,LX]],y=[[0,JY],[.5,JY],[1.4,LY]],sit=[[0,1],[.4,1],[.9,0]],rot=[[0,0],[.5,0],[1.4,-1.5]],sq=[[0,0],[1.2,1]],aw=[[0,1]],armN=[[0,[110,-60]],[.5,[110,-60]],[1.4,[20,100]]],armF=[[0,[60,-30]],[.5,[60,-30]],[1.4,[-20,100]]]),bro('judah',1250,face=-.9,mood=[[0,'sad']],cry=1,**merge(bow_down(.4,hold=2.0,depth=.45),{})),bro('reuben',1500,face=-.9,mood=[[0,'sad']],cry=1,**merge(bow_down(.6,hold=2.0,depth=.45),{}))])
# cards
J1={'bg':'camp','opt':NGT,'actors':[{'char':'jacobM','seed':.2,'s':1.0,'y':915,'x':960,'face':.3,'smile':.6}]}
J2={'bg':'interior','opt':PAL,'actors':[{'char':'jacobM','seed':.3,'s':1.0,'y':925,'x':760,'face':.9,'smile':1},{'char':'kidA','seed':.4,'s':.65,'y':925,'x':1100,'face':-.9,'smile':1},{'char':'kidB','seed':.5,'s':.55,'y':925,'x':1260,'face':-.9,'smile':1}]}
J3={'bg':'gate','opt':PAL,'actors':[{'char':'josephK','chain':1,'seed':.3,'s':1.0,'y':925,'x':960,'face':.3,'smile':1}]}
J4={'bg':'camp','opt':DAWN,'actors':[{'char':'jacobM','seed':.4,'s':.95,'y':925,'x':960,'face':.3,'smile':.4}]}
u_a={'bg':'camp','opt':DAWN,'props':[{'t':'altar','x':1300,'y':960,'s':1.0,'fire':1}],'actors':[{'char':'jacobM','seed':.2,'s':1.1,'y':905,'x':860,'face':.8,'bow':.2,'smile':.6}]}
card(B[29],B[30],{'kind':'verse','ref':'GENESIS 50:20','text':'But as for you, ye thought evil against me; but God meant it unto good, to bring to pass, as it is this day, to save much people alive.'})
card(B[30],B[31],{'kind':'point','tag':'APPLICATION 1','head':'Do not be afraid','sub':'God told Jacob, "I will go with you."','under':J1})
card(B[31],B[32],{'kind':'point','tag':'APPLICATION 2','head':'Pass on your faith','sub':'Jacob blessed his children and grandchildren.','under':J2})
card(B[32],B[33],{'kind':'point','tag':'APPLICATION 3','head':'God can turn evil into good','sub':'You meant it for evil, but God meant it for good.','under':J3})
card(B[33],B[34],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What is God asking you to trust Him with today?','under':J4})
card(B[34],B[35],{'kind':'point','head':'God goes with you.\nSo you do not have to be afraid.','under':u_a})
card(B[35],B[36],{'kind':'prayer'})
card(B[36],B[37],{'kind':'preview','day':'DAY 17','gen':'EXODUS 1–4','sub':'A new king rises in Egypt, and a baby is saved in a basket.'})
card(B[37],DUR+.5,{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
json.dump({'scenes':SC},open('/root/proto/day16.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open('/root/proto/words_day16.json','w'))
print(len(SC),'scenes; dur',DUR)
