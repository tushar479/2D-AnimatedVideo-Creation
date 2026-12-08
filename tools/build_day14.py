import json,math,random,sys
sys.path.insert(0,'/home/claude/proto')
from beats import *
from camera import narr_cut
D='/root/faceless-shorts/day14/data/'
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
def wk(line,word,n=0,a=0):return at(line,word,n)-a   # scene-local time of a word
PRI={'tint':'rgba(14,20,50,.38)'}                   # prison tint
NGT={'sky':'night','sx':1500,'oakx':-3000,'tentx':-3000}
PAL={'sky':'gold','sx':1500,'oakx':-3000,'tentx':-3000}
def bars(t0=None,y=925,x=960,s=1.0):
    return {'t':'bars','x':x,'y':y if t0 is None else [[0,-80],[max(t0-.6,.01),-80],[max(t0-.12,.02),y]],'s':s}
# ===== L0: hook: right thing -> prison =====
a=B[0];tp=wk(0,'prison',0,a)
S(B[0],B[1],bg='interior',nocut=1,tint=PRI['tint'],props=[bars(tp)],actors=[A('joseph',s=1.0,y=Y,x=960,face=.3,mood=[[0,'neutral'],[tp,'shock'],[tp+.9,'sad']],**merge(kneel_pray(.2) if False else {},{'aw':[[0,1]],'armN':[[0,[60,-100]],[tp,[190,-130]]],'armF':[[0,[50,-90]],[tp,[170,-110]]]}))])
# ===== L1: God using prison =====
S(B[1],B[2],bg='interior',tint=PRI['tint'],props=[bars(None)],beams=[{'x':960,'y0':-50,'y1':900,'w':460,'a':[[0,0],[wk(1,'god',0,B[1])-.2,0],[wk(1,'god',0,B[1])+.8,.7]]}],
 flash=[[0,0],[wk(1,'palace',0,B[1])-.1,0],[wk(1,'palace',0,B[1])+.1,.35],[wk(1,'palace',0,B[1])+.9,0]],
 actors=[A('joseph',s=1.0,y=Y,x=960,face=.3,mood=[[0,'sad'],[wk(1,'god',0,B[1]),'awe'],[wk(1,'palace',0,B[1]),'joy']],**merge(praise(wk(1,'god',0,B[1])+.2,hold=2.2),{}))])
# ===== L2 title =====
card(B[2],B[3],{'kind':'title','day':'DAY 14','sub':'GENESIS 39–41  ·  PRISON TO PALACE'})
# ===== L3: sold to Potiphar =====
a=B[3];tb=wk(3,'bought',0,a);tl=wk(3,'lord',0,a)
S(B[3],B[4],bg='gate',props=[{'t':'silver','x':[[0,1300],[tb-.3,1300],[tb+.6,1000]],'y':[[0,880],[tb-.3,880],[tb+.6,900]],'s':1.6}],beams=[{'x':760,'y0':-50,'y1':900,'w':360,'a':[[0,0],[tl-.2,0],[tl+.8,.6]]}],
 actors=[A('trader',s=1.0,y=Y,x=1000,face=-1,**merge(handoff_give(tb,'silver'),{})) if False else A('trader',s=1.0,y=Y,x=1050,face=-1),
  A('joseph',s=1.0,y=Y,x=760,face=.8,mood=[[0,'sad'],[tl,'awe']],**merge(listen(.3),{})),
  A('potiphar',s=1.0,y=Y,x=1620,face=-1,**merge(point(tb-.2,hold=.8,tgt=[200,-70]),{}))])
# ===== L4: in charge of the house =====
a=B[4];ch=wk(4,'charge',0,a);fa=wk(4,'faithful',0,a)
S(B[4],B[5],nocut=1,bg='interior',props=[{'t':'jar','x':1500,'y':915,'s':1.1},{'t':'bowl','x':1700,'y':915,'s':1.3},{'t':'bread','x':330,'y':915,'s':1.3}],
 actors=[A('potiphar',s=1.0,y=Y,x=620,face=1,mood=[[0,'smirk']],**merge(point(ch-.3,hold=1.6,tgt=[230,-110]),{})),
  A('joseph',s=1.0,y=Y,x=[[0,1200],[fa,1200]],face=-.9,mood=[[0,'neutral'],[ch,'joy']],**merge(nod(ch+.2,2),carry(fa-1.2,'bowl') if False else {}))])
# ===== L5: day after day, no =====
a=B[5];da=wk(5,'day',0,a);no=wk(5,'no',0,a)
S(B[5],B[6],bg='interior',props=[lab(960,170,1.1,'DAY AFTER DAY',la(da-.1,no-.4))],
 actors=[A('potiphW',s=1.0,y=Y,x=[[0,300],[da,300],[da+1.6,520]],face=.9,mood=[[0,'smirk']],**merge(wave(da,2),{})),
  A('joseph',s=1.0,y=Y,x=1250,face=-.9,mood=[[0,'worry']],**merge(shake_head_no(no-.2),{'aw':[[0,1]],'armN':[[0,[110,-60]],[no-.4,[180,-70]],[no+.6,[110,-60]]],'armF':[[0,[60,-30]]]}))])
# ===== L6: Joseph speaks, sin against God =====
a=B[6];gd=wk(6,'god',0,a)
S(B[6],B[7],nocut=1,bg='interior',actors=[A('joseph',s=1.0,y=Y,x=960,face=.2,talk=spk(6),mood=[[0,'neutral'],[gd-.6,'sad']],**merge(point(gd-.3,hold=1.4,tgt=[60,-200]),{})),
  A('potiphW',s=1.0,y=Y,x=1500,face=-.9,mood=[[0,'smirk'],[gd,'anger']],**merge(listen(.2),{}))])
# ===== L7: grabs cloak, runs =====
a=B[7];gr=wk(7,'grabbed',0,a);lf=wk(7,'left',0,a);rn=wk(7,'ran',0,a)
S(B[7],B[8],bg='interior',props=[{'t':'coat','x':[[0,-3000],[lf,-3000],[lf+.05,1010]],'y':785,'s':1.25,'a':0}],
 actors=[A('joseph',s=1.0,y=Y,x=[[0,900],[rn-.05,900],[rn+.3,830],[B[8]-a,-300]],face=[[0,1],[rn,1],[rn+.1,-1]],mood=[[0,'shock']],aw=[[0,1]],armN=[[0,[110,-60]],[gr+.3,[60,-100]],[rn,[-60,-20]]],armF=[[0,[60,-30]]]),
  A('potiphW',s=1.0,y=Y,x=1160,face=-1,mood=[[0,'smirk'],[lf,'anger']],aw=[[0,1]],armN=[[0,[110,-60]],[gr-.2,[110,-60]],[gr+.3,[200,-75]],[rn+.8,[200,-75]]],armF=[[0,[60,-30]]])])
# ===== L8: she lies =====
a=B[8];ls_=wk(8,'lied',0,a);hr=wk(8,'here',0,a)
S(B[8],B[9],bg='interior',props=[{'t':'coat','x':1060,'y':[[0,785],[hr-.3,785],[hr,500]],'s':1.25,'a':0}],
 actors=[A('potiphW',s=1.0,y=Y,x=1260,face=-1,talk=spk(8),mood=[[0,'anger'],[hr,'smirk']],**merge(shout(ls_-.2,hold=1.8),{})),
  A('servant',s=1.0,y=Y,x=540,face=.9,mood=[[0,'worry']],**merge(listen(ls_),{})),A('servant2',s=1.0,y=Y,x=800,face=.9,mood=[[0,'surprise']],**merge(recoil(ls_+.2),{}))])
# ===== L9: Potiphar furious, thrown into prison =====
a=B[9];fu=wk(9,'furious',0,a);th=wk(9,'threw',0,a);pr=wk(9,'prison',0,a)
S(B[9],B[10],bg='interior',props=[bars(pr,925)],
 actors=[A('potiphar',s=1.0,y=Y,x=700,face=1,mood=[[0,'neutral'],[fu-.2,'anger']],**merge(point(fu,hold=1.6,tgt=[230,-110]),shout(fu,hold=1.2) if False else {})),
  A('keeper',s=1.0,y=Y,x=1000,face=1,**merge(push(th-.4,.4),{})),
  A('joseph',s=1.0,y=Y,x=[[0,1400],[th,1400],[th+.4,1440]],face=1,mood=[[0,'shock'],[th,'sad']],**merge(fall(th),{}))])
# ===== L10: Lord with him in prison; keeper puts him in charge =====
a=B[10];lo=wk(10,'lord',0,a);ke=wk(10,'keeper',0,a);inch=wk(10,'charge',0,a)
S(B[10],B[11],bg='interior',tint=PRI['tint'],props=[bars(None)],beams=[{'x':760,'y0':-50,'y1':900,'w':420,'a':[[0,0],[lo-.2,0],[lo+.8,.6]]}],
 actors=[A('joseph',s=1.0,y=Y,x=760,face=.7,mood=[[0,'sad'],[lo,'awe'],[inch,'joy']],**merge(listen(.2),handoff_take(inch-.3,'ring'))),
  A('keeper',s=1.0,y=Y,x=1220,face=-.9,**merge(handoff_give(inch-.3,'ring'),{'hold':[[0,'ring'],[inch+.3,None]]})),
  A('servant2',s=.75,y=Y-20,x=1600,face=-.7,sit=[[0,1]],mood=[[0,'sad']])])
# ===== L11: cupbearer & baker arrive, dreams, sad =====
a=B[11];dm=wk(11,'dream',0,a);sd=wk(11,'sad',0,a);bkw=wk(11,'baker',0,a)
S(B[11],B[12],bg='interior',tint=PRI['tint'],props=[bars(None)],
 actors=[A('joseph',s=1.0,y=Y,x=520,face=.8,mood=[[0,'neutral'],[sd,'worry']],**merge(listen(sd),{})),
  A('cupb',s=1.0,y=Y,x=[[0,2000],[1.0,1000]],face=-.9,mood=[[0,'neutral'],[dm,'worry'],[sd,'sad']]),
  A('baker',s=1.0,y=Y,x=[[0,2300],[max(bkw-.3,.8),1280]],face=-.9,mood=[[0,'neutral'],[dm,'worry'],[sd,'sad']])])
# ===== L12: cupbearer's dream, three days =====
a=B[12];vi=wk(12,'vine',0,a);cu=wk(12,'cup',0,a);td=wk(12,'three',1,a);jb=wk(12,'job',0,a)
S(B[12],B[13],nocut=1,bg='interior',tint=PRI['tint'],props=[bars(None),{'t':'vine','x':1560,'y':[[0,1200],[vi-.3,1200],[vi+.3,940]],'s':1.1,'g':1},lab(960,170,1.1,'3 DAYS',la(td-.1,td+1.8))],
 actors=[A('joseph',s=1.0,y=Y,x=620,face=.8,talk=spk(12,'interpretations','tell'),mood=[[0,'neutral'],[jb,'joy']],**merge(reveal(td-.2,hold=1.2),{})),
  A('cupb',s=1.0,y=Y,x=1000,face=-.9,talk=spk(12,'i','dream'),mood=[[0,'worry'],[vi,'neutral'],[jb,'joy']],hold=[[0,None],[cu-.4,'cup']],**merge(jump_joy(jb,Y,2) if False else {},{'aw':[[0,1]],'armN':[[0,[110,-60]],[cu-.4,[34,-196]],[jb,[190,-210]]],'armF':[[0,[60,-30]],[jb,[160,-215]]]}))])
# ===== L13: remember me / baker warned =====
a=B[13];rm=wk(13,'remember',0,a);bk=wk(13,"baker's",0,a);wn=wk(13,'warning',0,a)
S(B[13],B[14],bg='interior',tint=PRI['tint'],props=[bars(None)],
 actors=[A('joseph',s=1.0,y=Y,x=620,face=.8,talk=spk(13,'please','wrong'),mood=[[0,'sad']],**merge(handoff_take(rm-.2,'none',reach=[190,-60],then=[150,-50]) if False else {},{'aw':[[0,1]],'armN':[[0,[110,-60]],[rm-.2,[110,-60]],[rm+.3,[190,-60]],[rm+2.0,[110,-60]]],'armF':[[0,[60,-30]]]})),
  A('cupb',s=1.0,y=Y,x=980,face=-.9,mood=[[0,'neutral']],**merge(nod(rm+.4,2),{})),
  A('baker',s=1.0,y=Y,x=1400,face=-.9,mood=[[0,'neutral'],[bk,'fear'],[wn,'sad']],**merge(cower(wn-.1,hold=1.6),{}))])
# ===== L14a: three days later, cupbearer restored; L14b: forgot, two years =====
a=B[14];hp=wk(14,'happened',0,a);fg=wk(14,'forgot',0,a);ty=wk(14,'years',0,a)
S(B[14],B[14]+fg-.0,bg='interior',opt=PAL,props=[{'t':'cup','x':900,'y':915,'s':1}] if False else [],
 actors=[A('pharaoh',s=1.0,y=Y,x=1300,face=-.9,mood=[[0,'neutral']],**merge(handoff_take(hp-.4,'cup',reach=[180,-70],then=[34,-196]),{})),
  A('cupb',s=1.0,y=Y,x=800,face=.9,mood=[[0,'joy']],**merge(handoff_give(hp-.4,'cup'),{}))])
S(B[14]+fg-.0,B[15],bg='interior',tint=PRI['tint'],props=[bars(None),lab(960,170,1.1,'2 YEARS',la(ty-fg-1.2,ty-fg+1.6))],
 actors=[A('joseph',s=1.0,y=Y,x=960,face=.3,mood=[[0,'worry'],[ty-fg,'sad']],sit=[[0,0],[1.0,0],[1.7,1]])])
# ===== L15: Pharaoh's cow dream =====
a=B[15];ph=wk(15,'pharaoh',0,a);fat=wk(15,'fat',0,a);thn=wk(15,'thin',0,a);ate=wk(15,'ate',0,a);rv=wk(15,'river',0,a)
fx=[200,560,920];tx=[1750,2000,2250]
fatp=[{'t':'cow','fat':1,'x':fx[i],'y':925,'s':[[0,.001],[fat+i*.15,.001],[fat+i*.15+.4,1.9],[ate+.7,1.9],[ate+1.2,.001]],'face':1,'seed':i} for i in range(3)]
thinp=[{'t':'cow','thin':1,'x':[[0,tx[i]],[thn-.1,tx[i]],[ate+1.2,fx[i]+150]],'y':925,'s':[[0,.001],[thn-.1+i*.1,.001],[thn+.4+i*.1,2.1]],'face':-1,'seed':i+5} for i in range(3)]
S(B[15],B[16],bg='night',opt=NGT,props=[{'t':'river','x':960,'y':960,'s':1}]+fatp+thinp,
 actors=[A('pharaoh',mood=[[0,'neutral'],[ate,'fear']],s=.9,y=[[0,Y-10],[ph+.9,Y-40]],x=1250,face=-1,**merge(lie_down(ph-.3),{}))])
# ===== L16a: grain dream; L16b: troubled, wise men can't =====
a=B[16];sw_=wk(16,'swallowed',0,a);sc_=wk(16,'second',0,a);tr=wk(16,'troubled',0,a)
wf=[{'t':'wheat','x':300+i*300,'y':925,'s':1.5,'g':[[0,1],[sw_-.2,1],[sw_+.8,0]]} for i in range(3)]
wt=[{'t':'wheat','thin':1,'x':1300+i*220,'y':925,'s':[[0,.001],[sc_,.001],[sc_+.5,1.4]],'g':1} for i in range(3)]
S(B[16],B[16]+tr-.4,bg='night',opt=NGT,props=wf+wt,actors=[A('pharaoh',s=.9,y=Y-40,x=1500,face=-1,sit=[[0,1]],mood=[[0,'worry']],**merge(lie_down(0.01),{})) if False else A('pharaoh',s=1.0,y=Y,x=1550,face=-1,mood=[[0,'worry'],[sw_,'fear']],sit=[[0,1]])])
S(B[16]+tr-.4,B[17],bg='interior',opt=PAL,actors=[A('pharaoh',s=1.0,y=Y,x=1350,face=-.9,mood=[[0,'worry']],sit=[[0,1]],**merge(cower(.2,hold=3.0),{})),
  A('servant',s=1.0,y=Y,x=520,face=.9,mood=[[0,'neutral']],**merge(shrug(1.0),{})),A('laban',s=1.0,y=Y,x=820,face=.9,mood=[[0,'neutral']],**merge(shrug(1.8),{}))])
# ===== L17: cupbearer remembers =====
a=B[17];rb=wk(17,'remembered',0,a);he=wk(17,'hebrew',0,a);ct=wk(17,'true',0,a)
S(B[17],B[18],bg='interior',opt=PAL,actors=[A('cupb',s=1.0,y=Y,x=700,face=.9,talk=spk(17,'there','true'),mood=[[0,'worry'],[rb,'awe'],[he,'neutral']],**merge(think(rb-.4,hold=1.2),point(he-.2,hold=1.4,tgt=[215,-100]),nod(ct,2))),
  A('pharaoh',s=1.0,y=Y,x=1350,face=-.9,mood=[[0,'worry'],[he,'surprise']],sit=[[0,1]],**merge(listen(he),{}))])
# ===== L18a: shaved, clean clothes; L18b: before the king =====
a=B[18];cl=wk(18,'clean',0,a);kg=wk(18,'king',0,a)
S(B[18],B[18]+kg-.6,bg='interior',tint=PRI['tint'],props=[bars(None)],flash=[[0,0],[cl-.1,0],[cl+.1,.5],[cl+.8,0]],
 actors=[A('josephP',s=[[0,1],[cl,1],[cl+.01,.001]],y=Y,x=900,face=.8,mood=[[0,'sad']]),A('josephK',chain=1,s=[[0,.001],[cl,.001],[cl+.01,1]],y=Y,x=900,face=.8,mood=[[0,'awe']],**merge(reveal(cl+.1,hold=1.0),{})),
  A('keeper',s=1.0,y=Y,x=1250,face=-.9)])
S(B[18]+kg-.6,B[19],bg='interior',opt=PAL,actors=[A('josephK',s=1.0,y=Y,x=620,face=.8,mood=[[0,'awe'],[kg+1.5,'neutral']],**merge(bow_down(.3,hold=.8,depth=.5),{})),
  A('pharaoh',s=1.0,y=Y,x=1350,face=-.9,talk=spk(18,'pharaoh','it'),mood=[[0,'neutral']],sit=[[0,1]],**merge(point(wk(18,'dream',0,B[18])-(kg-.6)-.2,hold=1.5,tgt=[200,-100]),{}))])
# ===== L19: "It is not in me. God will give the answer" =====
a=B[19];gd=wk(19,'god',0,a)
S(B[19],B[20],bg='interior',opt=PAL,beams=[{'x':620,'y0':-50,'y1':900,'w':400,'a':[[0,0],[gd-.3,0],[gd+.8,.55]]}],actors=[A('josephK',chain=1,s=1.0,y=Y,x=620,face=.8,talk=spk(19),mood=[[0,'neutral'],[gd-.4,'awe']],**merge(point(gd-.2,hold=1.6,tgt=[60,-200]),{})),
  A('pharaoh',s=1.0,y=Y,x=1350,face=-.9,mood=[[0,'worry']],sit=[[0,1]],**merge(listen(.2),{}))])
# ===== L20a: seven good years; L20b: famine =====
a=B[20];sv=wk(20,'seven',0,a);fm=wk(20,'famine',0,a)
S(B[20],B[20]+fm-.5,nocut=1,bg='camp',opt=PAL,props=[lab(960,170,1.1,'7 GOOD YEARS',la(sv,fm-.5)),{'t':'wheat','x':260,'y':925,'s':1.6,'g':1},{'t':'wheat','x':560,'y':925,'s':1.6,'g':1},{'t':'wheat','x':1360,'y':925,'s':1.6,'g':1},{'t':'wheat','x':1660,'y':925,'s':1.6,'g':1},{'t':'sun','x':1700,'y':170,'s':1.6}],
 actors=[A('josephK',chain=1,s=1.0,y=Y,x=960,face=.3,talk=spk(20),mood=[[0,'joy']],**merge(praise(sv,hold=2.0),{}))])
S(B[20]+fm-.5,B[21],nocut=1,bg='camp',opt={'sky':'harsh','sx':1500,'oakx':-3000,'tentx':-3000},props=[lab(960,170,1.1,'7 YEARS OF FAMINE',la(.2,5)),{'t':'wheat','thin':1,'x':300,'y':925,'s':1.4,'g':1},{'t':'wheat','thin':1,'x':600,'y':925,'s':1.4,'g':1},{'t':'wheat','thin':1,'x':1350,'y':925,'s':1.4,'g':1},{'t':'wheat','thin':1,'x':1650,'y':925,'s':1.4,'g':1},{'t':'bowl','x':960,'y':935,'s':1.5}],
 actors=[A('josephK',chain=1,s=1.0,y=Y,x=960,face=.3,mood=[[0,'sad'],[1.5,'worry']],**merge(shrug(.4),{}))])
# ===== L21: store grain =====
a=B[21];st=wk(21,'store',0,a)
S(B[21],B[22],nocut=1,bg='camp',opt=PAL,props=[{'t':'jar','x':1480,'y':925,'s':1.3},{'t':'jar','x':1600,'y':925,'s':1.3},{'t':'jar','x':1720,'y':925,'s':1.3},{'t':'wheat','x':1560,'y':925,'s':1.0,'g':1}],
 actors=[A('josephK',chain=1,s=1.0,y=Y,x=700,face=.8,mood=[[0,'neutral'],[st,'joy']],**merge(point(st-.4,hold=2.0,tgt=[230,-90]),{})),
  A('servant',s=.95,y=Y,x=[[0,300],[st+2.5,1350]],face=.9,carry='jar') if False else A('servant',s=.95,y=Y,x=[[0,200],[B[22]-a,1300]],face=.9,mood=[[0,'neutral']],**merge(carry(.1,'jar'),{})),
  A('servant2',s=.95,y=Y-10,x=[[0,-200],[B[22]-a,1150]],face=.9,mood=[[0,'neutral']],**merge(carry(.1,'bowl'),{}))])
# ===== L22: Pharaoh praises =====
a=B[22];sp=wk(22,'spirit',0,a)
S(B[22],B[23],bg='interior',opt=PAL,beams=[{'x':620,'y0':-50,'y1':900,'w':420,'a':[[0,0],[sp-.3,0],[sp+.6,.6]]}],actors=[A('pharaoh',s=1.0,y=Y,x=1350,face=-.9,talk=spk(22),mood=[[0,'neutral'],[sp-.4,'awe']],sit=[[0,1]],**merge(point(sp-.3,hold=1.6,tgt=[200,-100]),{})),
  A('josephK',chain=1,s=1.0,y=Y,x=620,face=.8,mood=[[0,'neutral'],[sp,'awe']],**merge(listen(.3),{})),A('servant',s=.9,y=Y-5,x=330,face=.9,**merge(nod(sp+.3,2),{}))])
# ===== L23a: ring, robes, chain; L23b: chariot, Make way =====
a=B[23];rg=wk(23,'ring',0,a);hp=wk(23,'finger',0,a);rb=wk(23,'robes',0,a);ch=wk(23,'chain',0,a);cr=wk(23,'chariot',0,a);mw=wk(23,'way',0,a)
ph_=merge(handoff_give(hp-.6,'ring'),{});ph_['hold']=[[0,None],[rg,'ring'],[hp,None]]
S(B[23],B[23]+cr-.3,nocut=1,bg='interior',opt=PAL,flash=[[0,0],[rb-.1,0],[rb+.1,.45],[rb+.8,0]],
 actors=[A('joseph',s=[[0,1],[rb,1],[rb+.01,.001]],y=Y,x=560,face=.8,mood=[[0,'awe']],**merge(handoff_take(hp-.6,'ring'),{})),
  A('josephK',s=[[0,.001],[rb,.001],[rb+.01,1]],chain=1,y=Y,x=560,face=.8,mood=[[0,'joy']],**merge(reveal(rb+.2,hold=1.2),{})),
  A('pharaoh',s=1.0,y=Y,x=1250,face=-.9,sit=[[0,1]],mood=[[0,'neutral'],[hp,'joy']],**ph_)])
cs=B[23]+cr-.3
S(cs,B[24],nocut=1,bg='gate',opt=PAL,props=[{'t':'chariot','x':[[0,500],[B[24]-cs,2300]],'y':[[0,975]],'s':1.5,'mv':[[0,0],[B[24]-cs,60]]}],
 actors=[A('josephK',chain=1,s=.95,y=[[0,805]],x=[[0,500],[B[24]-cs,2300]],face=1,mood=[[0,'joy']],lin=['x'],aw=[[0,1]],armN=[[0,[190,-210]]],armF=[[0,[60,-30]]]),
  A('servant',s=.9,y=Y,x=1250,face=-.8,mood=[[0,'joy']],**merge(shout(mw-(cs-a)-.3,hold=1.0),{})),A('servant2',s=.9,y=Y,x=1550,face=-.8,**merge(bow_down(mw-(cs-a)+.3,hold=1.2,depth=.9),{}))])
# ===== L24: 30 years, second in Egypt, married =====
a=B[24];tt=wk(24,'thirty',0,a);sc2=wk(24,'second',0,a);mr=wk(24,'married',0,a)
S(B[24],B[25],bg='gate',opt=PAL,props=[lab(960,170,1.1,'AGE 30',la(tt-.1,tt+2.0))],actors=[A('josephK',chain=1,s=1.0,y=Y,x=[[0,960],[mr-.4,960],[mr+.4,820]],face=.3,mood=[[0,'neutral'],[sc2,'joy']],**merge(praise(sc2-.2,hold=1.4),embrace(mr+.2))),
  A('rachel',s=1.0,y=Y,x=[[0,2300],[mr-.8,1250],[mr+.4,1000]],face=-.9,mood=[[0,'joy']],**merge(embrace(mr+.2),{}))])
# ===== L25: seven years of plenty, grain like sand =====
a=B[25];sd=wk(25,'sand',0,a)
S(B[25],B[26],bg='camp',opt=PAL,props=[{'t':'wheat','x':180+i*330,'y':925,'s':1.5,'g':1} for i in range(6)]+[{'t':'jar','x':[[0,3000],[sd-.8,3000],[sd+.6-.0,300+i*300]] if False else 300+i*300,'y':[[0,925]],'s':[[0,.001],[sd-.5+i*.12,.001],[sd+i*.12,1.3]]} for i in range(6)],
 actors=[A('josephK',chain=1,s=1.0,y=Y,x=960,face=.4,mood=[[0,'joy']],**merge(point(sd-1.2,hold=1.6,tgt=[220,-90]),{}))])
# ===== L26: pit -> house -> prison -> palace =====
a=B[26];p1=wk(26,'pit',0,a);p2=wk(26,'house',0,a);p3=wk(26,'prison',0,a);p4=wk(26,'palace',0,a)
S(B[26],B[26]+p2-.35,bg='camp',opt=ANG,props=[HOLE(960,935,3.2),lab(960,170,1.1,'THE PIT',la(p1-.2,p2-.5))],actors=[pitJ(960,0)])
S(B[26]+p2-.35,B[26]+p3-.35,bg='interior',props=[lab(960,170,1.1,"POTIPHAR'S HOUSE",la(.1,p3-p2-.5))],actors=[A('joseph',s=1.0,y=Y,x=960,face=.3,mood=[[0,'joy']])])
S(B[26]+p3-.35,B[26]+p4-.35,bg='interior',tint=PRI['tint'],props=[bars(None),lab(960,170,1.1,'THE PRISON',la(.1,p4-p3-.5))],actors=[A('joseph',s=1.0,y=Y,x=960,face=.3,mood=[[0,'sad']])])
S(B[26]+p4-.35,B[27],bg='interior',opt=PAL,props=[lab(960,170,1.1,'THE PALACE',la(.1,B[27]-B[26]-p4-.2))],actors=[A('josephK',chain=1,s=1.0,y=Y,x=960,face=.3,mood=[[0,'joy']],**merge(reveal(.5,hold=1.5),{}))])
# ===== L27: God getting Egypt and the family ready =====
a=B[27];fm2=wk(27,'family',0,a)
S(B[27],B[28],nocut=1,bg='camp',opt=PAL,rays=1500,beams=[{'x':800,'y0':-50,'y1':900,'w':420,'a':[[0,0],[1,.5]]}],
 actors=[A('josephK',chain=1,s=1.0,y=Y,x=700,face=.9,mood=[[0,'joy'],[fm2,'sad']],**merge(point(fm2-.4,hold=1.8,tgt=[230,-110]),{})),
  A('jacobM',s=.5,y=760,x=1500,face=-.9,mood=[[0,'sad']]),A('reuben',s=.45,y=770,x=1620,face=-.9),A('judah',s=.45,y=765,x=1720,face=-.9)])
# ===== cards =====
J1={'bg':'interior','opt':PAL,'actors':[{'char':'joseph','seed':.2,'s':1.0,'y':915,'x':760,'face':.8,'smile':1},{'char':'potiphar','seed':.4,'s':1.0,'y':915,'x':1160,'face':-.8,'smile':.6}]}
J2={'bg':'interior','tint':PRI['tint'],'props':[{'t':'bars','x':960,'y':925,'s':1.0}],'actors':[{'char':'joseph','seed':.3,'s':1.0,'y':925,'x':960,'face':.3,'smile':.6}]}
J3={'bg':'gate','opt':PAL,'actors':[{'char':'josephK','chain':1,'seed':.3,'s':1.0,'y':925,'x':960,'face':.3,'smile':1}]}
J4={'bg':'interior','tint':PRI['tint'],'props':[{'t':'bars','x':960,'y':925,'s':1.0}],'actors':[{'char':'josephP','seed':.4,'s':.95,'y':925,'x':960,'face':.3,'smile':.2}]}
u_a={'bg':'camp','opt':DAWN2,'props':[{'t':'altar','x':1300,'y':960,'s':1.0,'fire':1}],'actors':[{'char':'josephK','chain':1,'seed':.2,'s':1.1,'y':905,'x':860,'face':.8,'bow':.2,'smile':.6}]}
card(B[28],B[29],{'kind':'verse','ref':'GENESIS 39:21','text':'The LORD was with Joseph, and shewed him mercy.'})
card(B[29],B[30],{'kind':'point','tag':'APPLICATION 1','head':'Do right, even when no one is watching','sub':'God sees every choice we make.','under':J1})
card(B[30],B[31],{'kind':'point','tag':'APPLICATION 2','head':'God is with you, even in prison','sub':'In every hard place, the Lord was with Joseph.','under':J2})
card(B[31],B[32],{'kind':'point','tag':'APPLICATION 3','head':"Wait for God's timing",'sub':'God lifted Joseph up in a single day.','under':J3})
card(B[32],B[33],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What hard place are you in right now?','under':J4})
card(B[33],B[34],{'kind':'point','head':'God sees you.\nGod is with you.','under':u_a})
card(B[34],B[35],{'kind':'prayer'})
card(B[35],B[36],{'kind':'preview','day':'DAY 15','gen':'GENESIS 42–45','sub':"Joseph's brothers come to Egypt, and they bow down to him."})
card(B[36],DUR+.5,{'kind':'subscribe'})

autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
json.dump({'scenes':SC},open('/root/proto/day14.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open('/root/proto/words_day14.json','w'))
print(len(SC),'scenes; dur',DUR)
