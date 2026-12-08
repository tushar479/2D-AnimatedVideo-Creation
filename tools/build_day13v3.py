import json,math
D='/root/faceless-shorts/day13/data/'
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
# ===== L0: hook, Joseph in pit =====
sv=T(0,'silver')
S(0,B[1],bg='camp',opt=ANG,props=[HOLE(),{'t':'silver','x':1090,'y':[[0,1300],[sv-.3,1300],[sv+.2,945]],'s':2.4}],
 actors=[pitJ(),stand('b3',640,965,face=.4,bow=.35,sq=.8,aw=[[0,1]],armN=[[0,[120,-40]]],look=.4),stand('b4',1280,965,face=-.4,bow=.35,sq=.8,laugh=.4,look=-.4),stand('reuben',420,950,face=.5,sq=.7)])
# ===== L1: God's plan beam =====
S(B[1],B[2],bg='camp',opt={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000},rays=1500,props=[HOLE()],beams=[{'x':960,'y0':-50,'y1':820,'w':420,'a':[[0,0],[2.5,0],[3.5,.65]]}],flash=[[0,0],[2.5,0],[2.7,.3],[3.6,0]],
 actors=[A('josephP',s=.6,y=895,x=960,face=0,cry=[[0,1],[3,.2],[4,0]],smile=[[0,0],[3,0],[4,.9]],sq=[[0,.5],[3,0]],look=[[0,0],[3,-.5]],aw=[[0,1]],armN=[[0,[190,-120]],[3.5,[120,-60]]],armF=[[0,[-190,-120]],[3.5,[-120,-60]]])])
# ===== L2: title =====
card(B[2],B[3],{'kind':'title','day':'DAY 13','sub':'GENESIS 36–38  ·  JOSEPH SOLD'})
# ===== L3: Esau / Edom =====
sx=T(3,'seir');ed=T(3,'edom') if True else 0
ls_=[{'t':'lamb','x':[[0,500+i*70],[5,900+i*70]],'y':930+i*8,'s':1.6,'face':1,'seed':i+1,'mv':1} for i in range(4)]
S(B[3],ed-.5,bg='mountain',opt={'sky':'day','sx':1300},props=ls_,
 actors=[stand('esau',[[0,300],[5,720]],905,1.1,.95,amp=.55,lin=['x']),stand('kidA',[[0,200],[5,620]],935,.7,.95,amp=.55,lin=['x']),stand('kidB',[[0,120],[5,540]],940,.65,.95,amp=.55,lin=['x']),stand('servant',[[0,60],[5,480]],915,1.0,.95,amp=.55,lin=['x'])])
d=B[4]-(ed-.5)
S(ed-.5,B[4],bg='mountain',opt={'sky':'gold','sx':1300},rays=1500,props=[lab(960,170,1.3,'EDOM',laf(.8))],
 actors=[stand('esau',960,905,1.15,.1,smile=.8,aw=[[0,1]],armN=[[0,[70,-30]]]),stand('abimelech',640,915,1.0,.5,smile=.6),stand('elder',1280,910,1.0,-.5,smile=.5),stand('kidA',420,935,.75,.6,smile=1),stand('kidB',1500,940,.7,-.6,smile=1)])
# ===== L4: story turns to Jacob's family and Joseph =====
sn=T(4,'seventeen')
S(B[4],B[5],bg='camp',opt=GLD,props=[lab(960,200,1.2,'JOSEPH · 17',laf(sn-B[4]-.3,.4))],
 actors=[stand('jacobM' if False else 'jacob',660,905,1.1,.8,smile=.6),stand('josephP',1060,925,.85,-.3,smile=.9,aw=[[0,1]],armN=[[0,[100,-40]]]),stand('reuben',1330,915,1.0,-.7),stand('judah',1480,915,1.0,-.7),stand('b3',1620,920,.95,-.7),stand('kidA',1760,935,.7,-.8)])
# ===== L5: shepherd then coat =====
co=T(5,'colorful')
sh=[{'t':'sheep','x':1050+i*120,'y':925+(i%2)*14,'s':1.3,'seed':i} for i in range(4)]
S(B[5],co-.5,bg='camp',opt=OAK,props=sh,actors=[stand('josephP',[[0,500],[2.2,980]],925,.95,.95,amp=.5,lin=['x'],smile=.5)])
d=B[6]-(co-.5)
S(co-.5,B[6],bg='camp',opt=GLD,flash=[[0,0],[.8,0],[1,.45],[2,0]],props=[{'t':'coat','x':[[0,780],[.8,780],[1.1,1060]],'y':[[0,720],[.8,720],[1.1,640]],'s':[[0,1.7],[.9,1.7],[1.0,.001]]}],
 actors=[stand('jacob',700,905,1.1,.9,smile=.7,aw=[[0,1]],armN=[[0,[120,-60]]],armF=[[0,[110,-50]]]),A('josephP',s=[[0,.95],[.9,.95],[1.0,.001]],y=925,x=1060,face=-.8,smile=.7),A('joseph',s=[[0,.001],[.9,.001],[1.0,.95]],y=925,x=1060,face=-.8,smile=1,tilt=[[1,0],[1.6,.05],[2.2,-.04]],aw=[[0,0],[1.2,1]],armN=[[1.2,[100,-60]]])])
# ===== L6: brothers hate =====
S(B[6],B[7],bg='camp',opt=SUN,
 actors=[stand('reuben',300,915,1.0,.9,sq=1,aw=[[0,1]],armN=[[0,[190,40]]],armF=[[0,[160,50]]]),stand('judah',470,910,1.0,.9,sq=1,aw=[[0,1]],armN=[[0,[190,40]]],armF=[[0,[160,50]]]),stand('b3',640,925,.95,.9,sq=1,look=.4),stand('b4',810,920,.95,.9,sq=1,tilt=.06),stand('joseph',1380,915,1.0,-.9,smile=.7,aw=[[0,1]],armN=[[0,[100,-40]]]),stand('jacob',1700,905,1.05,-.9,smile=.5)])
# ===== L7: dream 1 (wheat) =====
ty=T(7,'tying');dr_=T(7,'dream')
S(B[7],ty-.3,bg='camp',opt=GLD,actors=[stand('joseph',640,915,1.0,.9,smile=.8,aw=[[0,0],[.5,1]],armN=[[.5,[190,-70]]],armF=[[.5,[100,-60]]]),stand('reuben',1000,915,1.0,-.9,look=.2),stand('judah',1160,910,1.0,-.9,sq=.3),stand('b3',1320,925,.95,-.9),stand('b4',1480,920,.95,-.9)])
d=B[8]-(ty-.3)
wh=[{'t':'wheat','x':960+(i-5)*160,'y':935,'s':3.0,'g':[[0,1],[2.6,1],[3.8,.35]]} for i in range(11) if i!=5]
wh.append({'t':'wheat','x':960,'y':940,'s':4.2,'g':1})
S(ty-.3,B[8],bg='camp',opt=GLD,tint='rgba(120,90,200,.12)',cam={'z':1.0},rays=1500,props=wh+[lab(960,150,1.2,"JOSEPH'S DREAM",laf(.5))],actors=[])
# ===== L8: brothers react =====
S(B[8],B[9],bg='camp',opt=SUN,
 actors=[stand('reuben',380,915,1.0,.9,sq=.6,laugh=.8),stand('judah',560,910,1.0,.9,sq=1,aw=[[0,1]],armN=[[0,[200,-20]]]),stand('b3',740,925,.95,.9,laugh=1),stand('b4',900,920,.95,.9,sq=.8),stand('joseph',1420,915,1.0,-.9,sq=.2,look=-.3,tilt=.05,aw=[[0,1]],armN=[[0,[60,40]]])])
# ===== L9: dream 2 (sun moon stars) =====
nm=T(9,'moon') if False else B[9]+2
ss=[{'t':'star','x':520+i*88,'y':[[0,400+30*math.sin(i)],[3,400+30*math.sin(i)],[5,500+30*math.sin(i)]],'s':[[0,.8],[3,.8],[5,.6]]} for i in range(11)]
S(B[9],T(9,'jacob')-.3,bg='night',opt=NGT,cam={'z':1.0},props=[{'t':'sun','x':[[0,600],[3,600],[5,700]],'y':[[0,230],[3,230],[5,330]],'s':1.3},{'t':'moon','x':[[0,1320],[3,1320],[5,1220]],'y':[[0,230],[3,230],[5,330]],'s':1.4}]+ss+[{'t':'sleeper','x':960,'y':900,'s':1.6,'col':'joseph','noz':1}],actors=[])
S(T(9,'jacob')-.3,B[10],bg='camp',opt=SUN,
 actors=[stand('jacob',700,905,1.1,.8,sq=.8,aw=[[0,1]],armN=[[0,[200,-30]]],tilt=.03),stand('joseph',1180,915,1.0,-.9,sq=.3),stand('rachel',1500,925,.95,-.9,smile=.5)])
# ===== L10: sent to Shechem =====
S(B[10],B[11],bg='camp',opt=OAK,
 props=[{'t':'lamb','x':1500+i*90,'y':985,'s':1.5,'face':-1,'seed':i} for i in range(2)],
 actors=[stand('jacob',640,905,1.1,.9,aw=[[0,1]],armN=[[0,[200,-70]]],smile=.4),A('joseph',s=1.0,y=925,x=[[0,900],[1.5,900],[10,1650]],face=.95,amp=[[0,0],[1.5,0],[1.7,.6]],lin=['x'],smile=.4)])
# ===== L11: man tells him Dothan =====
S(B[11],B[12],bg='camp',opt=SUN,
 actors=[stand('joseph',640,925,1.0,.9,sq=.2,look=.3),stand('man',1060,910,1.05,-.9,aw=[[0,1]],armN=[[0,[200,-90]]]),stand('reuben',1800,740,.3,-.9),stand('judah',1830,745,.3,-.9),stand('b3',1860,742,.3,-.9)])
# ===== L12: scheming =====
S(B[12],B[13],bg='camp',opt=SUN,
 props=[],actors=[A('joseph',s=.55,y=790,x=[[0,260],[6,640]],face=.95,amp=.5,lin=['x']),stand('reuben',1000,915,1.0,.4,sq=1,tilt=.05),stand('judah',1160,910,1.0,-.4,sq=1,aw=[[0,1]],armN=[[0,[200,-20]]]),stand('b3',1320,925,.95,-.4,sq=1,look=-.5),stand('b4',1480,920,.95,-.6,sq=1)])
# ===== L13: Reuben objects =====
S(B[13],B[14],bg='camp',opt=ANG,props=[HOLE(1450,950,2.6)],
 actors=[stand('reuben',940,915,1.1,.95,aw=[[0,1]],armN=[[0,[200,-130]]],armF=[[0,[170,-100]]],sq=.5),stand('judah',560,910,1.0,.4,sq=.8),stand('b3',380,925,.95,.4,sq=.8),stand('b4',220,920,.95,.4,sq=.8)])
# ===== L14: coat torn, thrown in =====
tr=T(14,'tore') if False else B[14]+2.0
S(B[14],B[15],bg='camp',opt=ANG,props=[HOLE(1150,940,3.0),{'t':'coat','x':[[0,740],[2.0,740],[2.3,640]],'y':[[0,800],[2.0,800],[2.3,820]],'s':[[0,.001],[2.0,.001],[2.3,1.6]]}],flash=[[0,0],[2.0,0],[2.1,.3],[2.6,0]],
 actors=[A('joseph',s=[[0,1.0],[2.0,1.0],[2.05,.001]],y=915,x=720,face=-.9,sq=.6,cry=.6),A('josephP',s=[[0,.001],[2.0,.001],[2.05,1.0],[3.6,1.0],[4.0,.001]],y=[[0,915],[3.6,915],[4.0,1010]],x=[[0,720],[3.4,720],[4.0,1150]],face=.9,cry=1,sq=.8,aw=[[0,1]],armN=[[0,[190,-120]]],armF=[[0,[-190,-120]]]),stand('b3',560,925,.95,.9,sq=1,aw=[[0,1]],armN=[[0,[190,10]]]),stand('b4',900,920,.95,-.9,sq=1,aw=[[0,1]],armN=[[0,[190,10]]]),stand('reuben',1500,915,1.0,-.9,sq=.6)])
# ===== L15: they sit and eat; Joseph cries from the pit =====
sa=T(15,'sat');ea=T(15,'eat');cr=T(15,'cried')
def eatK(t0,end,per=1.5):
    ks=[];t=t0
    while t<end:ks+=[[round(t,2),[110,-60]],[round(t+per*.45,2),[34,-196]],[round(t+per*.7,2),[34,-196]],[round(t+per,2),[110,-60]]];t+=per+.1
    return ks
MATX=1250
def sitter(c,x,face,s_,y,off,item):
    return A(c,s=s_,y=y,x=x,face=face,hold=item,sit=[[0,0],[sa-B[15]-.1+off,0],[sa-B[15]+.35+off,1]],aw=[[0,1]],armN=[[0,[100,-40]]]+[ [k,v] for k,v in eatK(ea-B[15]+off,12)],armF=[[0,[60,-30]]],smile=[[0,0],[ea-B[15],.5]])
sit1=[sitter('judah',1010,.9,1.0,925,0,'bread'),sitter('b3',1170,.9,.95,935,.15,'fig'),sitter('b4',1330,-.9,.95,930,.3,'cup'),sitter('reuben',1490,-.9,1.0,925,.45,'bread')]
meal_props=[HOLE(520,935,3.0),{'t':'bowl','x':1250,'y':925,'s':1.5},{'t':'bread','x':1330,'y':922,'s':1.5},{'t':'bread','x':1180,'y':925,'s':1.3}]
S(B[15],B[16],bg='camp',opt=ANG,props=meal_props,cam={'z':[[0,1.0],[sa-B[15],1.0],[ea-B[15]+.5,1.35],[cr-B[15]-.3,1.35],[cr-B[15]+.3,1.0]],'x':[[0,0],[sa-B[15],0],[ea-B[15]+.5,230],[cr-B[15]-.3,230],[cr-B[15]+.3,-120]],'y':[[0,0],[ea-B[15]+.5,40]]},nocut=True,
 actors=[pitJ(520,0)]+sit1)
# ===== L16: caravan; Judah suggests selling =====
cam1,r1=rider(2050,920,'trader',3.2,-330,face=-1,s=.78)
cam2,r2=rider(2350,920,'trader',3.2,-330,face=-1,s=.78,ph0=.7)
c1=T(16,'judah')
S(B[16],c1-.4,bg='camp',opt=SUN,props=[HOLE(520,940,2.6),cam2,cam1],actors=[r2,r1,stand('b3',760,925,.95,-.9,look=.3),stand('b4',900,920,.95,-.9,look=.3)])
d=B[17]-(c1-.4)
S(c1-.4,B[17],bg='camp',opt=SUN,props=[HOLE(1300,950,2.6)],actors=[stand('judah',700,910,1.05,.95,aw=[[0,0],[.6,1]],armN=[[.6,[200,-100]]],sq=.3),stand('reuben',900,915,1.0,.95,sq=.5),stand('b3',1100,925,.95,-.5),stand('trader',1500,915,1.0,-.9,smile=.5,aw=[[0,1]],armN=[[0,[190,-30]]])])
# ===== L17: sold for silver =====
sl=T(17,'twenty');cl=B[17]+9.0;tcv=T(17,'caravan')-B[17]
cam3,r3=rider(1500+330*tcv,920,'trader',tcv+9,-330,face=-1,s=.78)
jx=lambda: [[0,1500+330*tcv-100],[tcv+9,1500+330*tcv-100-330*(tcv+9)]]
S(B[17],B[18],bg='camp',opt=SUN,
 props=[HOLE(520,940,2.6),{'t':'silver','x':960,'y':935,'s':[[0,.001],[sl-B[17]-.2,.001],[sl-B[17],2.4]]},cam3],
 actors=[A('josephP',s=[[0,.001],[1.2,.001],[1.6,.9]],y=915,x=520,face=.8,cry=1,aw=[[0,1]],armN=[[0,[190,-120]]],armF=[[0,[-190,-120]]]),stand('trader',1100,915,1.0,.95,aw=[[0,1]],armN=[[0,[190,-30]]],smile=.4),stand('judah',720,910,1.0,-.5,aw=[[0,1]],armN=[[0,[170,-30]]],sq=.4),stand('b3',860,925,.95,-.5),stand('b4',960,920,.95,-.7),r3,A('josephP',s=.85,y=930,x=jx(),face=-.95,amp=.6,lin=['x'],cry=1,sq=.6)])
# ===== L18: Reuben at empty pit =====
S(B[18],B[19],bg='camp',opt=SUN,props=[HOLE(960,940,3.0)],flash=[[0,0],[2.0,0],[2.2,.25],[3.0,0]],
 actors=[A('reuben',s=1.1,y=985,x=960,face=0,bow=[[0,.4],[2,.3]],cry=1,sq=1,look=0,tilt=tremble(1,5,.03,.2),aw=[[0,1]],armN=[[0,[190,-110]]],armF=[[0,[-190,-110]]])])
# ===== L19: blood on the coat =====
db=T(19,'dipped');bl=T(19,'asked')
gt=[{'t':'lamb','x':1500,'y':935,'s':1.5,'face':-1,'seed':3,'goat':1}]
S(B[19],bl-1.0,bg='camp',opt=SUN,props=gt+[{'t':'coat','x':960,'y':[[0,700],[db-B[19]-.5,700],[db-B[19],800]],'s':1.5,'a':[[0,0],[db-B[19]-.2,0],[db-B[19]+1.4,1]]}],
 actors=[stand('judah',700,910,1.0,.9,sq=.9,aw=[[0,1]],armN=[[0,[170,-50]]]),stand('b3',1200,925,.95,-.9,sq=.9)])
S(bl-1.0,B[20],bg='camp',opt=SUN,props=[{'t':'coat','x':1060,'y':735,'s':1.4,'a':1}],
 actors=[stand('judah',700,910,1.0,.9,sq=.7,aw=[[0,1]],armN=[[0,[190,-30]]],look=.3),stand('jacob',1300,905,1.1,-.9,smile=0,sq=.5,tilt=.04)])
# ===== L20: Jacob mourns =====
tn=T(20,'tore')
S(B[20],tn-.3,bg='camp',opt=SUN,props=[{'t':'coat','x':960,'y':735,'s':1.4,'a':1}],actors=[stand('jacob',1120,905,1.1,-.9,sq=.6,aw=[[0,1]],armN=[[0,[190,-60]]],cry=[[0,0],[2,1]]),stand('judah',700,910,1.0,.9,sq=.6,bow=.2)])
d=B[21]-(tn-.3)
S(tn-.3,B[21],bg='camp',opt={'sky':'harsh','sx':1500,'oakx':-3000,'tentx':-3000},tint='rgba(30,30,60,.18)',flash=[[0,0],[.3,.25],[.9,0]],
 actors=[A('jacob',s=[[0,1.1],[.3,1.1],[.31,.001]],y=905,x=960,face=.2,bow=.2,cry=1),A('jacobM',s=[[0,.001],[.3,.001],[.31,1.1]],y=905,x=960,face=.2,bow=[[0,.2],[2,.45]],cry=1,sq=1,tilt=[[0,0],[2,.04]]),stand('kidA',620,935,.7,.6,sq=.6,cry=.5),stand('kidB',1300,940,.65,-.6,sq=.6)])
# ===== L21: Egypt, Potiphar =====
po=T(21,'potiphar')
S(B[21],po+.5,bg='gate',opt={'sky':'day','sx':1500},actors=[stand('trader',620,915,1.0,.9),A('josephP',s=.95,y=925,x=860,face=.9,cry=.5,sq=.5),stand('potiphar',1260,910,1.05,-.9,smile=.2,aw=[[0,1]],armN=[[0,[170,-40]]])],props=[{'t':'silver','x':[[0,900],[1.5,900],[2.5,1260]],'y':760,'s':2.0}])
S(po+.5,B[22],bg='gate',opt={'sky':'gold','sx':1500},rays=1500,beams=[{'x':960,'y0':-50,'y1':900,'w':480,'a':[[0,0],[.8,.6]]}],flash=[[0,0],[.5,0],[.7,.3],[1.5,0]],
 actors=[A('josephP',s=1.0,y=925,x=960,face=.1,smile=[[0,0],[1,.9]],cry=[[0,.5],[1,0]],look=[[0,0],[1,-.5]],aw=[[0,0],[1,1]],armN=[[1,[60,-190]]],armF=[[1,[-60,-190]]])])
# ===== L22: Judah's family, Tamar =====
mv=T(22,'moved') if False else B[22]
wm=T(22,'married',1);dd=T(22,'died')
S(B[22],wm-.3,bg='camp',opt=GLD,props=[{'t':'donkey','x':[[0,300],[9,1100]],'y':975,'s':1.8,'face':1,'mv':1,'load':1}],actors=[stand('judah',[[0,500],[9,1300]],910,1.05,.95,amp=.5,lin=['x']),stand('kidC',[[0,640],[9,1440]],935,.7,.95,amp=.5,lin=['x'])])
S(wm-.3,dd-.9,bg='camp',opt=GLD,actors=[stand('tamar',900,925,1.0,.3,smile=.9),stand('b5',1060,915,1.0,-.3,smile=.9),stand('judah',1400,910,1.05,-.8,smile=.6)])
S(dd-.9,B[23],bg='camp',opt={'sky':'harsh','sx':1500,'oakx':-3000,'tentx':-3000},flash=[[0,0],[.3,.3],[.9,0]],props=[{'t':'sleeper','x':1100,'y':940,'s':[[0,.001],[.3,.001],[.35,1.8]],'col':'b5','noz':1}],
 actors=[A('b5',s=[[0,1.0],[.3,1.0],[.31,.001]],y=915,x=1100,face=-.3),stand('tamar',860,925,1.0,.3,cry=[[0,0],[1,1]],sq=1,bow=.2,aw=[[0,1]],armN=[[0,[170,-90]]]),stand('judah',1400,910,1.05,-.8,sq=.6)])
# ===== L23: Judah never gives Shelah =====
S(B[23],B[24],bg='camp',opt=SUN,
 actors=[stand('tamar',520,925,1.0,.8,sq=.6,cry=.4,bow=.12,tilt=.05),A('judah',s=1.05,y=910,x=1000,face=.9,sq=.6,tilt=.04),stand('kidB',1250,940,.7,-.9,sq=.4)])
# ===== L24: Tamar veiled by the road =====
vl=T(24,'covered');ro=T(24,'judah',0)
S(B[24],vl+.3,bg='camp',opt=SUN,props=[{'t':'rock','x':1300,'y':950,'s':1.7,'col':'#8a8478'}],actors=[stand('tamar',1000,925,1.0,-.3,sq=.3,look=.3)])
d=B[25]-(vl+.3)
S(vl+.3,B[25],bg='camp',opt=SUN,flash=[[0,0],[.3,.3],[.9,0]],props=[{'t':'rock','x':1400,'y':950,'s':1.7,'col':'#8a8478'},{'t':'rod','x':[[0,820],[5,820],[5.5,1010]],'y':[[0,780],[5,780],[5.5,925]],'s':[[0,.001],[5,.001],[5.1,1.4]],'a':0},{'t':'hoop','x':[[0,860],[5,860],[5.5,1060]],'y':[[0,720],[5,720],[5.5,930]],'s':[[0,.001],[5,.001],[5.1,2.4]]}],
 actors=[A('tamar',s=[[0,1.0],[.3,1.0],[.31,.001]],y=925,x=1150,face=-.9),A('tamarV',s=[[0,.001],[.3,.001],[.31,1.0]],y=925,x=1150,face=-.9,sq=.2),A('judah',s=1.05,y=910,x=[[0,120],[4.5,800]],face=.95,amp=[[0,.6],[4.4,.6],[4.8,0]],lin=['x'],aw=[[0,1],[5,1]],armN=[[0,[100,-40]],[5,[170,-40]]])])
# ===== L25: shows proof =====
S(B[25],B[26],bg='camp',opt=SUN,props=[{'t':'rod','x':1010,'y':720,'s':1.4,'a':0},{'t':'hoop','x':1090,'y':740,'s':2.6}],
 actors=[A('judah',s=1.05,y=910,x=640,face=.9,sq=1,aw=[[0,0],[1,1]],armN=[[1,[200,-20]]],tilt=.03),A('tamar',s=1.0,y=925,x=1200,face=-.9,aw=[[0,1]],armN=[[0,[160,-130]]],armF=[[0,[170,-110]]],smile=.3)])
# ===== L26: Judah admits =====
S(B[26],B[27],bg='camp',opt={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000},rays=1500,beams=[{'x':800,'y0':-50,'y1':900,'w':400,'a':[[0,0],[2.5,0],[3.5,.5]]}],
 actors=[A('judah',s=1.1,y=910,x=800,face=.5,bow=[[0,.4],[2,.4],[3.5,.05]],sq=[[0,.8],[2.5,.4],[3.5,0]],smile=[[0,0],[3,0],[4,.5]],cry=[[0,.5],[3,0]]),stand('tamar',1250,925,1.0,-.9,smile=.3)])
# ===== L27: twins, Perez, David, Jesus =====
pz=T(27,'perez')
S(B[27],pz+.6,bg='camp',opt=GLD,actors=[stand('tamar',900,925,1.05,.1,smile=1,hold='baby',aw=[[0,1]],armN=[[0,[38,-46]]],armF=[[0,[6,-52]]]),stand('kidD',1180,950,.35,-.3,smile=1),stand('judah',640,910,1.0,.5,smile=.8)])
S(pz+.6,B[28],bg='camp',opt=GLD,rays=1500,props=[lab(960,150,1.1,'PEREZ  →  DAVID  →  JESUS',laf(.6))],beams=[{'x':1380,'y0':-50,'y1':900,'w':420,'a':[[0,0],[1,.55]]}],
 actors=[stand('kidD',560,935,.8,.7,smile=1),stand('abimelech',960,915,1.05,.2,smile=.6),A('man',s=1.1,y=905,x=1380,face=-.1,smile=.8,aw=[[0,1]],armN=[[0,[100,-40]]],armF=[[0,[80,-30]]])])
# ===== cards =====
J1={'bg':'camp','opt':OAK,'actors':[{'char':'jacob','seed':.2,'s':1.05,'y':905,'x':760,'face':.8,'smile':.5},{'char':'joseph','seed':.4,'s':1.0,'y':915,'x':1060,'face':-.8,'smile':1},{'char':'reuben','seed':.6,'s':.95,'y':915,'x':1380,'face':-.8,'sq':1}]}
J2={'bg':'camp','opt':ANG,'props':[{'t':'hole','x':960,'y':940,'s':3.2}],'actors':[{'char':'josephP','seed':.3,'s':.6,'y':930,'x':960,'face':0,'smile':.6,'aw':1,'armN':[190,-120],'armF':[-190,-120]}]}
J3={'bg':'camp','opt':{'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000},'actors':[{'char':'judah','seed':.3,'s':1.1,'y':910,'x':800,'face':.5,'bow':.3,'sq':.4},{'char':'tamar','seed':.5,'s':1.0,'y':925,'x':1150,'face':-.5,'smile':.6}]}
J4={'bg':'camp','opt':GLD,'actors':[{'char':'judah','seed':.2,'s':1.05,'y':910,'x':800,'face':.5,'smile':.8},{'char':'josephP','seed':.4,'s':.9,'y':925,'x':1150,'face':-.5,'smile':1}]}
u_a={'bg':'camp','opt':DAWN2,'props':[{'t':'altar','x':1300,'y':960,'s':1.0,'fire':1}],'actors':[{'char':'jacob','seed':.2,'s':1.1,'y':905,'x':860,'face':.8,'bow':.2,'smile':.6}]}
card(B[28],B[29],{'kind':'verse','ref':'GENESIS 38:26','text':'She hath been more righteous than I.'})
card(B[29],B[30],{'kind':'point','tag':'APPLICATION 1','head':'Jealousy and favoritism hurt families','sub':'Love fairly, and be kind to everyone.','under':J1})
card(B[30],B[31],{'kind':'point','tag':'APPLICATION 2','head':"God's plan is bigger than your worst day",'sub':'Even in a pit, God had not forgotten Joseph.','under':J2})
card(B[31],B[32],{'kind':'point','tag':'APPLICATION 3','head':'Be honest and humble when you are wrong','sub':'God brings good out of messy stories.','under':J3})
card(B[32],B[33],{'kind':'point','tag':'A QUESTION FOR YOU','head':'Who have you been jealous of, or unfair to?','under':J4})
card(B[33],B[34],{'kind':'point','head':'God sees you.\nGod will help you.','under':u_a})
card(B[34],B[35],{'kind':'prayer'})
card(B[35],B[36],{'kind':'preview','day':'DAY 14','gen':'GENESIS 39–41','sub':'Joseph is thrown into prison, and then Pharaoh has two strange dreams.'})
card(B[36],DUR+.5,{'kind':'subscribe'})
# ===== v3: acting, shake, hops, pacing =====
import random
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
def hopK(t0,n=3,h=46,per=.5):
    y=[];q=[];
    for i in range(n):
        a=t0+i*per
        y+= [[a,0],[a+per*.45,-h],[a+per,0]];q+=[[a,1],[a+per*.45,1.06],[a+per*.95,1.0],[a+per,.86],[a+per+.12,1.0]]
    return y,q
def hops():
    for s in SC:
        if s.get('card'):continue
        names=[a['char'] for a in s.get('actors',[])]
        if 'joseph' in names and any(p.get('t')=='coat' for p in s.get('props',[])) and 'josephP' in names and 'jacob' in names and s['dur']>2:
            for a in s['actors']:
                if a['char']=='joseph':
                    ys,sq=hopK(1.2+s.get('toff',0),3,50,.5);base=a['y']
                    a['y']=[[0,base]]+[[t,base+d] for t,d in ys];a['sy']=sq
PAT=[(1.0,1.10,0),(1.32,1.42,1),(1.15,1.25,2),(1.5,1.38,1),(1.08,1.18,2),(1.4,1.52,1)]
def autocut():
    out=[];idx=0
    for s in SC:
        if s.get('card') or 'cam' in s or s['dur']<3.4 or s.get('nocut'):out.append(s);continue
        n=max(2,round(s['dur']/2.3));L=s['dur']/n
        acts=[a for a in s.get('actors',[]) if a['char'] not in('angel',)]
        for i in range(n):
            z0,z1,m=PAT[(idx+i)%len(PAT)];ns=dict(s);ns['t0']=round(s['t0']+i*L,3);ns['dur']=round(L,3);ns['n0']=ns['t0'];ns['toff']=round(s.get('toff',0)+i*L,3)
            if i>0:ns['hard']=True
            tm=i*L+L/2+s.get('toff',0);dr=1 if (idx+i)%2==0 else -1
            if acts and m:
                if m==1:
                    a=max(acts,key=lambda a:kfp(a['s'],tm));xs=[kfp(a['x'],tm)];ys=[kfp(a['y'],tm)-300*kfp(a['s'],tm)]
                else:
                    xs=[kfp(a['x'],tm) for a in acts];ys=[kfp(a['y'],tm)-260*kfp(a['s'],tm) for a in acts]
                fx=sum(xs)/len(xs);fy=sum(ys)/len(ys)
                lim_x=960*(1-1/z1);lim_y=540*(1-1/z1)
                cx=max(-lim_x,min(lim_x,fx-960));cy=max(-lim_y,min(lim_y,fy-540+60))
                p=60*dr
                ns['cam']={'z':[[0,z0],[round(L,3),z1]],'x':[[0,cx-p],[round(L,3),cx+p]],'y':[[0,cy*.9],[round(L,3),cy]]}
            else:ns['cam']={'z':[[0,z0],[round(L,3),z1]],'x':[[0,-70*dr],[round(L,3),70*dr]]}
            out.append(ns)
        idx+=n
    SC[:]=out
autoact();shakes();hops();autocut()
json.dump({'scenes':SC},open('/root/proto/day13v3.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open('/root/proto/words_day13.json','w'))
print(len(SC),'scenes; dur',DUR)
