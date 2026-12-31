# ===================== DAY 29 body (Leviticus 11-15: clean and unclean) =====================
def la(t0,t1,f=.4):
    f=min(f,max(.08,(t1-t0)/3.2));return [[0,0],[round(t0,3),0],[round(t0+f,3),1],[round(t1-f,3),1],[round(t1,3),0]]
def LB(c,k,text,s=1.3,y=170):
    d=c[k+1]-c[k];return lab(960,y,s,text,la(.3,d-.2))
SD={'sky':'day','sx':420}
CD={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000}
CS={'sky':'sunset','sx':1000,'sy':520,'oakx':-3000,'tentx':-3000}
CG={'sky':'gold','sx':1500,'oakx':-3000,'tentx':-3000}
CW={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000}
CN={'sky':'night','sx':1500,'oakx':-3000,'tentx':-3000,'fire':1}
def PR(t,x,y,s,g=1,**k):return dict({'t':t,'x':x,'y':y,'s':s,'g':g},**k)
TF=lambda x=1300,s=1.0,g=1,y=900:PR('tabframe',x,y,s,g)
CY=lambda x=1300,s=1.0,g=1,y=930:PR('courtyard',x,y,s,g)
GC=lambda x=1300,s=1.0,g=1,y=900:PR('glorycloud',x,y,s,g)
LS=lambda x,s=1.2,g=1,y=930:PR('lampstand',x,y,s,g)
LV=lambda x,s=1.1,y=930:PR('laver',x,y,s,1)
LN=lambda x,s=1.2,y=935:PR('linen',x,y,s,1)
ARK=lambda x=960,s=1.5,g=1,y=960:PR('ark',x,y,s,g)
TKT=lambda x=960,s=1.8,g=1,y=960:PR('tabtable',x,y,s,g)
EAR=lambda x=960,s=1.4,g=1:PR('earrings',x,940,s,g)
def MO(x=700,face=.6,*ds,s=1.0,y=Y,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('mosesOld',x,s=s,y=y,face=face,**hold_rod(d))
def MOn(x=700,face=.6,*ds,s=1.0,y=Y,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('mosesOld',x,s=s,y=y,face=face,**d)
def BZ(x,face=.6,*ds,s=1.0,y=Y,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('heavyMan',x,s=s,y=y,face=face,**d)
def OH(x,face=.6,*ds,s=.95,y=Y,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('thinMan',x,s=s,y=y,face=face,**d)
def AAr(x=700,face=.7,*ds,s=1.0,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('aaron',x,s=s,face=face,**d)
def cro(x0,x1,n=10,rows=3,y0=830,s0=.62,face=.5,seed=3,**k):return crowdx(A,x0,x1,n=n,rows=rows,y0=y0,s0=s0,face=face,seed=seed,**k)
def TKs(line,w0,w1,nth=0):return [[round(at(line,w0),3),round(at(line,w1,nth)+.25,3)]]
def bring(chs,x0,x1,t0,t1,y=870,s=.75,face=1,gap=95,hold=None,**k):
    o=[]
    for i,ch in enumerate(chs):
        o.append(walkA(ch,x0-i*gap,x1-i*gap*.6,t0+i*.12,t1,s=s,y=y+(i%3)*14,face=face,**k))
    return o

DV=lambda x,s=1.3,g=1,y=930:PR('doves',x,y,s,g)
SLT=lambda x,s=1.3,y=930:PR('saltbowl',x,y,s,1)
APN=lambda x,s=1.3,y=930:PR('ashpan',x,y,s,1)
AL=lambda x,s=1.4,y=930,fire=1:PR('baltar',x,y,s,1,fire=fire)
LAMB=lambda x,s=1.1,y=935:PR('lamb',x,y,s*1.75,1)
BR=lambda x,s=1.3,y=930:PR('bread',x,y,s,1)
JR=lambda x,s=1.3,y=930:PR('jar',x,y,s,1)
WH=lambda x,s=1.3,y=930:PR('wheat',x,y,s,1)
INC=lambda x,s=1.4,y=930:PR('incense',x,y,s,1)
CT=dict(CD);CM={'sky':'dawn','sx':300,'sy':520,'oakx':-3000,'tentx':-3000}
def W(ch,x,face=.5,*ds,s=.95,y=915,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P(ch,x,s=s,y=y,face=face,**d)
# ---- Day 29 specifics
SCR=lambda x,s=1.4,y=930:PR('scroll',x,y,s,1)
CUP=lambda x,s=1.5,y=930:PR('cup',x,y,s,1)
CEN=lambda x,s=1.1,y=930,fire=1:PR('pot',x,y,s,1,fire=fire)
PCP={'robe':'#f4efe2','robe2':'#d8d0b8','mitre':'#f4efe2','sash':'#2a4a9a','sash2':'#1f3a7a','belt':'#2a4a9a','h':.97,'w':1.1,'skin':'#b27c4c','beard':'long','hair':'#3a3a3c','beardC':'#4a4a4c','brow':'#3a3a3c'}
def PRI(x,face=.6,*ds,s=1.0,y=Y,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);d['costume']=PCP;return P('b3',x,s=s,y=y,face=face,**d)
LC={'robe':'#7c6c58','robe2':'#5c4e3e','belt':'#4a3c2a','hair':'#4a3a2a','beardC':'#4a3a2a'}
def LEP(x,face=.6,*ds,s=.97,y=Y,spots=1,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);d['costume']=LC;d['spots']=spots;return P('thinMan',x,s=s,y=y,face=face,**d)
def JES(x,face=-.5,*ds,s=1.1,y=Y,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('man',x,s=s,y=y,face=face,**d)
def MOM(x,face=.6,*ds,s=.95,y=915,baby=1,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k)
    if baby:d['hold']='baby'
    return P('hebMother',x,s=s,y=y,face=face,**d)
FAM=lambda x,face=.6,*ds,s=.95,y=915,**k:W('hebMother',x,face,*ds,s=s,y=y,**k)
KID=lambda x,face=.6,*ds,s=.7,y=930,**k:W('kidA',x,face,*ds,s=s,y=y,**k)
COW=lambda x,s=1.4,y=935:PR('cow',x,y,s,1)
SHEEP=lambda x,s=1.0,y=935:PR('sheep',x,y,s,1)
CAM=lambda x,s=1.5,y=935:PR('camel',x,y,s,1)
PIG=lambda x,s=1.3,y=935:PR('pig',x,y,s,1)
RAB=lambda x,s=1.6,y=935:PR('rabbit',x,y,s,1)
FISH=lambda x,y=620,s=1.6:PR('fish',x,y,s,1)
EGL=lambda x,y=340,s=1.6:PR('eagle',x,y,s,1)
HW=lambda x,s=1.4,m=1,y=935:PR('housewall',x,y,s,1,m=m)
BSN=lambda x,s=1.2,y=930:PR('basin',x,y,s,1)
DOOR=lambda x,s=1.3,y=930:PR('door',x,y,s,1)
BED=lambda x,s=1.2,y=930:PR('bed',x,y,s,1)
BRK=lambda x,s=1.2,y=930:PR('bricks',x,y,s,1)
CD2={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000}
def len_(c,k):return c[k+1]-c[k]
def sit1():return [[0,1]]
SLP=lambda x,s=1.0,y=935:PR('sleeper',x,y,s,1,col=dict({'skin':'#d9a070','hair':'#2a1c12','short':1,'beard':'short','beardC':'#2a1c12','brow':'#2a1c12'},**PCP),noz=1)
SPOTFADE=lambda t0,t1:[[0,1],[round(t0,2),1],[round(t1,2),0]]
SPOTRISE=lambda t0,t1:[[0,0],[round(t0,2),0],[round(t1,2),1]]
# ---- Day 29 specifics (Leviticus 16-18: the Day of Atonement)
GT=lambda x,s=1.0,y=935:PR('goat',x,y,s,1)
def GTW(x0,x1,t0,t1,s=1.0,y=935):return PR('goat',[[0,x0],[round(t0,2),x0],[round(t1,2),x1]],y,s,1)
RAM=lambda x,s=1.3,y=935:PR('ram',x,y,s,1)
LIN={'robe':'#f4efe2','robe2':'#d8d0b8','mitre':'#f4efe2','sash':'#f4efe2','sash2':'#d8d0b8','belt':'#f4efe2','ephod':0}
def AL2(x,face=.6,*ds,s=1.0,y=915,**k):return AAr(x,face,*ds,s=s,y=y,costume=LIN,**k)
VEIL=lambda x=960,s=1.2,y=940:PR('veil',x,y,s,1)
def TORN(x,s,t0,t1,y=940):return {'t':'veil2','x':x,'y':y,'s':s,'g':[[0,0],[round(t0,2),0],[round(t1,2),1]]}
IDL=lambda x,s=1.2,y=935:PR('idol',x,y,s,1)
SUN=lambda x,y=300,s=1.4:{'t':'sun','x':x,'y':y,'s':s}
CT2={'sky':'dusk','sx':1000,'sy':520,'oakx':-3000,'tentx':-3000}
# ---- L0 hook
c=cu(0,'sins','goat','walked','wilderness')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'WHAT IF ALL YOUR SINS...',1.1)],actors=[W('heavyMan',900,.6,emo(.3,'worry',1),gaze(.3,'down'),gest(.6,'headhold',1.4),s=1.1),FAM(520,.6,emo(.4,'worry',1),gaze(.3,'heavyMan'))])
SS(c,1,bg='camp',opt=CD,props=[GT(1250,1.2),LB(c,1,'ALL YOUR SINS',1.3)],actors=[W('heavyMan',760,.6,emo(.3,'worry',1),gaze(.3,1250),gest(.5,'reach',1.6),s=1.05)])
SS(c,2,bg='camp',opt=CD,props=[GT(1200,1.3),LB(c,2,'PUT ON A GOAT',1.3)],actors=[AAr(700,.6,emo(.3,'resolve',1),gaze(.3,1200),gest(.5,'present',1.6),s=1.05)])
SS(c,3,bg='desert',opt=CS,props=[GTW(900,1750,.2,len_(c,3)-.1,1.2),LB(c,3,'THE GOAT WALKED AWAY',1.1)],actors=cro(100,600,n=5,rows=2,y0=850,s0=.7,face=.6,seed=61,react=(.3,'awe'),focus=1000))
SS(c,4,bg='desert',opt=CS,props=[GTW(1100,1750,.1,len_(c,4)-.1,.8),LB(c,4,'INTO THE WILDERNESS',1.2)],actors=[])
# ---- L1 two goats / scapegoat / Jesus
c=cu(1,'israel','why','goats','scapegoat','jesus')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[TF(1450,.95,1),LB(c,0,'THE DAY OF ATONEMENT',1.0)],actors=[AAr(800,.5,emo(.3,'reverence',1),gaze(.3,1450),s=1.05)])
SS(c,1,bg='camp',opt=CD,props=[TF(1650,.7,1),GT(1200,1.1),LB(c,1,'ISRAEL SAW EXACTLY THAT',1.0)],actors=cro(100,900,n=8,rows=2,y0=850,s0=.7,face=.6,seed=62,react=(.3,'awe'),focus=1200))
SS(c,2,bg='camp',opt=CD,props=[LB(c,2,'WHY TWO GOATS?',1.4)],actors=[W('heavyMan',700,.6,emo(.3,'worry',1),gaze(.3,1200),gest(.5,'shrug',1.6)),MOn(1250,-.5,emo(.4,'resolve',1),gest(.6,'present',1.6),y=915,s=1.1)])
SS(c,3,bg='camp',opt=CD,props=[GT(650,1.2),GT(1000,1.2),LB(c,3,'TWO GOATS',1.4)],actors=[AAr(1500,-.6,emo(.3,'resolve',1),gaze(.3,800),gest(.6,'point',1.6),s=1.0)])
SS(c,4,bg='desert',opt=CS,props=[GTW(800,1700,.4,len_(c,4)-.1,1.2),LB(c,4,'THE SCAPEGOAT',1.3)],actors=[])
SS(c,5,bg='desert',opt=CG,grade='glory',props=[LB(c,5,'AND JESUS?',1.4)],actors=[JES(960,.0,emo(.3,'compassion',1),gaze(.3,'cam'),gest(.5,'welcome',1.6))])
card(B[2],B[3],{'kind':'title','day':'DAY 29','sub':'LEVITICUS 16–18  ·  THE DAY OF ATONEMENT'})
# ---- L3 recap
c=cu(3,'man','learned','today','nation')
SS(c,0,bg='desert',opt=CN,props=[LB(c,0,'LAST TIME',1.4)],actors=[LEP(1150,-.5,emo(.3,'grief',1),gaze(.3,'down'),sit=sit1(),y=915,s=1.1)])
SS(c,1,bg='desert',opt=CN,props=[LB(c,1,'A MAN OUTSIDE THE CAMP',1.1)],actors=[LEP(1100,-.5,emo(.3,'grief',1),gaze(.3,'down'),sit=sit1(),y=915,s=1.1)])
SS(c,2,bg='desert',opt=CD,props=[LB(c,2,'GOD OPENS A ROAD BACK',1.1)],actors=[walkA('b3',120,920,.2,len_(c,2)-.3,s=1.0,y=915,face=.9,costume=PCP),LEP(1350,-.5,emo(.4,'hope',1),gaze(.3,'b3'),spots=SPOTFADE(.1,.6))])
SS(c,3,bg='camp',opt=CD,props=[TF(1650,.7,1),LB(c,3,'TODAY: A WHOLE NATION',1.1)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=63,react=(.4,'hope'),focus=1650))
SS(c,4,bg='camp',opt=CG,grade='glory',props=[TF(1450,.95,1),GC(1450,1.0,1),LB(c,4,'CLEAN IN ONE DAY',1.2)],actors=cro(100,900,n=8,rows=2,y0=850,s0=.7,face=.6,seed=64,react=(.4,['joy','awe']),focus=1450))
# ---- L4 chapter 16: a warning
c=cu(4,'warning','sons','died','told','whenever','die','cloud')
SS(c,0,bg='camp',opt=CD,props=[SCR(1050,1.3),LB(c,0,'LEVITICUS 16',1.4)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1400,-.6,emo(.4,'worry',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CS,props=[LB(c,1,'A WARNING',1.5)],actors=[AAr(960,.3,emo(.3,'grief',1),gaze(.3,'down'),s=1.2)])
SS(c,2,bg='camp',opt=CS,props=[SLP(620),SLP(980),LB(c,2,'NADAB AND ABIHU',1.2)],actors=[AAr(1500,-.6,emo(.3,'grief',1),gaze(.3,'down'),s=1.0)])
SS(c,3,bg='camp',opt=CS,props=[TF(1500,.9,1),LB(c,3,'THEY CAME NEAR THE WRONG WAY',0.95)],actors=[AAr(800,.5,emo(.3,'grief',1),gaze(.3,1500),gest(.6,'mourn',1.6),s=1.05)])
SS(c,4,bg='camp',opt=CD,props=[LB(c,4,'SO THE LORD TOLD MOSES',1.1)],actors=[MOn(640,.6,emo(.3,'awe',1),gaze(.3,'up'),gest(.5,'handsup',1.6),y=915,s=1.15),AAr(1400,-.6,emo(.4,'worry',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,5,bg='camp',opt=CD,props=[TF(1550,.9,1),LB(c,5,'NOT WHENEVER HE WANTS',0.8)],actors=[AAr(900,.6,emo(.3,'worry',1),gaze(.3,1550),gest(.5,'stop',1.6),s=1.05),MOn(500,.6,emo(.4,'resolve',1),gaze(.3,'aaron'),gest(.7,'point',1.6),y=915,s=1.1)])
SS(c,6,bg='camp',opt=CS,props=[LB(c,6,'OR HE WILL DIE',1.4)],actors=[AAr(960,.4,emo(.3,'fear',1),gest(.4,'recoil',1.4),s=1.2)])
SS(c,7,bg='temple',opt={},grade='glory',props=[ARK(960,1.5,1),GC(960,.9,1),LB(c,7,'THE GLORY CLOUD ABOVE THE ARK',0.95)],actors=[])
# ---- L5 once a year, linen
c=cu(5,'year','called','washed','robes','linen','humble','king')
SS(c,0,bg='camp',opt=CG,props=[TF(1500,.9,1),LB(c,0,'ONLY ONCE A YEAR',1.3)],actors=[AAr(800,.6,emo(.3,'reverence',1),gaze(.3,1500),s=1.05)])
SS(c,1,bg='temple',opt={},props=[ARK(1300,1.3,1),LB(c,1,'THE HIGH PRIEST COULD GO INSIDE',0.95)],actors=[AAr(700,.6,emo(.3,'reverence',1),gaze(.3,1300),s=1.1)])
SS(c,2,bg='camp',opt=CW,grade='glory',props=[TF(1500,.9,1),LB(c,2,'THE DAY OF ATONEMENT',1.1)],actors=[AAr(800,.6,emo(.3,'resolve',1),gaze(.3,1500),s=1.05)])
SS(c,3,bg='camp',opt=CD,props=[LV(1200,1.3),LB(c,3,'AARON WASHED',1.4)],actors=[AAr(800,.6,emo(.3,'reverence',1),gaze(.3,1200),gest(.6,'rub',1.6),s=1.05)])
SS(c,4,bg='camp',opt=CD,props=[LB(c,4,'OFF CAME HIS BEAUTIFUL ROBES',1.0)],actors=[AAr(960,.4,emo(.3,'serenity',1),gaze(.3,'down'),s=1.2)])
SS(c,5,bg='camp',opt=CG,grade='glory',props=[LN(1300,1.2),LB(c,5,'PLAIN WHITE LINEN',1.2)],actors=[AL2(850,.5,emo(.3,'reverence',1),gaze(.3,1300),gest(.6,'present',1.6),s=1.1)])
SS(c,6,bg='camp',opt=CD,props=[LB(c,6,'A HUMBLE SERVANT',1.3)],actors=[AL2(960,.3,emo(.3,'reverence',1),gaze(.3,'down'),gest(.5,'bowlow',1.6),s=1.2)])
SS(c,7,bg='camp',opt=CG,grade='glory',props=[TF(1550,.8,1),LB(c,7,'NOT A KING',1.4)],actors=[AL2(900,.6,emo(.3,'resolve',1),gaze(.3,1550),s=1.1)])
# ---- L6 bull, incense, blood on the mercy seat
c=cu(6,'bull','priest','forgiven','carried','curtain','smoke','sprinkled')
SS(c,0,bg='camp',opt=CD,props=[AL(1250,1.4,fire=0),LB(c,0,'FIRST, FOR HIMSELF',1.2)],actors=[AL2(780,.6,emo(.3,'reverence',1),gaze(.3,1250),gest(.5,'present',1.6),s=1.05)])
SS(c,1,bg='camp',opt=CD,props=[COW(1200,1.4),LB(c,1,'A YOUNG BULL FOR HIS OWN SIN',1.0)],actors=[AL2(740,.6,emo(.3,'reverence',1),gaze(.3,1200),s=1.05)])
SS(c,2,bg='camp',opt=CS,props=[LB(c,2,'A PRIEST NEEDS FORGIVENESS FIRST',0.95)],actors=[AL2(960,.4,emo(.3,'shame',1),gaze(.3,'down'),gest(.5,'chest',1.8),s=1.2)])
SS(c,3,bg='camp',opt=CD,props=[TF(1650,.7,1),LB(c,3,'BEFORE HE PRAYS FOR THE PEOPLE',0.95)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.7,face=.6,seed=65,react=(.4,'hope'),focus=1650)+[AL2(1250,-.5,emo(.3,'reverence',1),gaze(.3,'up'),s=1.05)])
SS(c,4,bg='camp',opt=CD,props=[CEN(1250,1.2,fire=1),INC(1450,1.3),LB(c,4,'BURNING COALS AND SWEET INCENSE',0.95)],actors=[AL2(800,.6,emo(.3,'reverence',1),gaze(.3,1250),do=[[.2,'carry',max(.8,len_(c,4)-.4),{}]],s=1.05)])
SS(c,5,bg='temple',opt={},props=[VEIL(960,1.3),LB(c,5,'BEHIND THE CURTAIN',1.2)],actors=[walkA('aaron',300,760,.2,len_(c,5)-.3,s=1.0,y=915,face=.9,costume=LIN)])
SS(c,6,bg='temple',opt={},grade='glory',props=[ARK(960,1.5,1),INC(960,1.6,y=940),LB(c,6,'SMOKE COVERED THE MERCY SEAT',1.0)],actors=[AL2(520,.6,emo(.3,'awe',1),gaze(.3,960),s=1.05)])
SS(c,7,bg='temple',opt={},grade='glory',props=[ARK(960,1.5,1),LB(c,7,'BLOOD ON THE MERCY SEAT, WITH HIS FINGER',0.85)],actors=[AL2(520,.6,emo(.3,'reverence',1),gaze(.3,960),gest(.2,'sprinkle',2.6),s=1.05)])
# ---- L7 the people wait
c=cu(7,'camp','waited','could','rest','while')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'NOW THINK OF THE PEOPLE',1.1)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=66,react=(.4,'worry'),focus=1650))
SS(c,1,bg='camp',opt=CD,props=[TF(1700,.75,1),LB(c,1,'OUT IN THE CAMP',1.3)],actors=cro(100,1100,n=10,rows=3,y0=830,s0=.64,face=.6,seed=67))
SS(c,2,bg='camp',opt=CM,props=[TF(1700,.75,1),LB(c,2,'ISRAEL WAITED AND PRAYED',1.0)],actors=cro(100,1100,n=10,rows=3,y0=830,s0=.64,face=.6,seed=68,react=(.3,'reverence'),do=[[.3,'pray',max(1.0,len_(c,2)-.5),{}]]))
SS(c,3,bg='camp',opt=CD,props=[TF(1650,.85,1),LB(c,3,'THEY COULD NOT GO IN',1.2)],actors=cro(100,1000,n=8,rows=2,y0=850,s0=.7,face=.6,seed=69,react=(.4,'worry'),focus=1650))
SS(c,4,bg='camp',opt=CS,props=[LB(c,4,'REST, AND HUMBLE THEMSELVES',1.0)],actors=cro(100,1100,n=9,rows=3,y0=830,s0=.66,face=.5,seed=70,react=(.3,'reverence'),sitall=.2))
SS(c,5,bg='temple',opt={},grade='glory',props=[ARK(960,1.4,1),LB(c,5,'THE HIGH PRIEST STOOD FOR THEM',1.0)],actors=[AL2(520,.6,emo(.3,'reverence',1),gaze(.3,960),s=1.05)])
# ---- L8 two goats, lots
c=cu(8,'goats','door','lots','lord','other','scapegoat')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'NEXT: THE PEOPLE\'S SINS',1.1)],actors=[AL2(960,.4,emo(.3,'resolve',1),gaze(.3,'cam'),s=1.15)])
SS(c,1,bg='camp',opt=CD,props=[GT(650,1.2),GT(1000,1.2),LB(c,1,'TWO GOATS',1.4)],actors=[AL2(1500,-.6,emo(.3,'resolve',1),gaze(.3,800),s=1.0)])
SS(c,2,bg='camp',opt=CD,props=[TF(1550,.9,1),GT(650,1.1),GT(950,1.1),LB(c,2,'AT THE DOOR OF THE TENT',1.1)],actors=[AL2(1250,-.5,emo(.3,'resolve',1),gaze(.3,800),s=1.0)])
SS(c,3,bg='camp',opt=CD,props=[GT(650,1.1),GT(1000,1.1),LB(c,3,'HE CAST LOTS',1.4)],actors=[AL2(1450,-.5,emo(.3,'resolve',1),gaze(.3,800),gest(.5,'present',1.6),s=1.05)])
SS(c,4,bg='camp',opt=CG,grade='glory',props=[GT(700,1.3),TF(1550,.8,1),LB(c,4,'ONE LOT FOR THE LORD',1.1)],actors=[AL2(1250,-.5,emo(.3,'reverence',1),gaze(.3,700),gest(.5,'point',1.6),s=1.0)])
SS(c,5,bg='desert',opt=CS,props=[GT(960,1.3),LB(c,5,'THE OTHER, FOR SENDING AWAY',0.95)],actors=[AL2(1450,-.5,emo(.3,'resolve',1),gaze(.3,960),gest(.5,'point',1.6),s=1.0)])
SS(c,6,bg='desert',opt=CS,props=[GT(960,1.4),LB(c,6,'THE SCAPEGOAT',1.4)],actors=[])
# ---- L9 the goat for the Lord, blood on the mercy seat
c=cu(9,'killed','blood','curtain','sprinkled','bull','meant')
SS(c,0,bg='camp',opt=CD,props=[GT(1100,1.3),LB(c,0,'THE FIRST GOAT',1.3)],actors=[AL2(700,.6,emo(.3,'reverence',1),gaze(.3,1100),s=1.05)])
SS(c,1,bg='camp',opt=CD,props=[AL(1250,1.4,fire=1),GT(900,1.2),LB(c,1,'A SIN OFFERING',1.3)],actors=[AL2(600,.6,emo(.3,'reverence',1),gaze(.3,900),s=1.05)])
SS(c,2,bg='camp',opt=CD,props=[LB(c,2,'AARON TOOK ITS BLOOD',1.2)],actors=[AL2(960,.4,emo(.3,'reverence',1),gaze(.3,'down'),hold='bowl',s=1.2)])
SS(c,3,bg='temple',opt={},props=[VEIL(960,1.3),LB(c,3,'BEHIND THE CURTAIN',1.2)],actors=[walkA('aaron',300,760,.2,len_(c,3)-.3,s=1.0,y=915,face=.9,costume=LIN,hold='bowl')])
SS(c,4,bg='temple',opt={},grade='glory',props=[ARK(960,1.5,1),LB(c,4,'ON THE MERCY SEAT',1.3)],actors=[AL2(520,.6,emo(.3,'awe',1),gaze(.3,960),gest(.2,'sprinkle',2.6),s=1.05)])
SS(c,5,bg='camp',opt=CD,props=[COW(1250,1.2),LB(c,5,'JUST AS WITH THE BULL',1.2)],actors=[AL2(800,.6,emo(.3,'reverence',1),gaze(.3,1250),s=1.05)])
SS(c,6,bg='temple',opt={},grade='glory',props=[ARK(960,1.5,1),GC(960,.9,1),LB(c,6,'BLOOD MEANT A LIFE WAS GIVEN',1.0)],actors=[])
# ---- L10 hands on the goat, confession
c=cu(10,'moment','laid','head','confessed','sins','front')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'THEN CAME THE MOMENT',1.2)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=71,react=(.4,'awe'),focus=1500))
SS(c,1,bg='camp',opt=CD,props=[GT(1250,1.3),LB(c,1,'THE MOMENT EVERYONE REMEMBERS',0.95)],actors=[AL2(750,.6,emo(.3,'resolve',1),gaze(.3,1250),s=1.05)])
SS(c,2,bg='camp',opt=CD,props=[GT(1100,1.3),LB(c,2,'BOTH HANDS ON THE GOAT',1.1)],actors=[AL2(720,.6,emo(.3,'reverence',1),gaze(.3,1100),gest(.4,'bless',2.2),s=1.05)])
SS(c,3,bg='camp',opt=CD,props=[GT(1100,1.3),LB(c,3,'THE LIVING GOAT',1.3)],actors=[AL2(720,.6,emo(.3,'reverence',1),gaze(.3,1100),gest(.3,'bless',2.6),s=1.05)])
SS(c,4,bg='camp',opt=CS,props=[GT(1100,1.2),LB(c,4,'HE CONFESSED THE WRONGS OF ISRAEL',0.9)],actors=[AL2(720,.6,emo(.3,'grief',1),gaze(.3,1100),gest(.3,'bless',2.6),talk=TKs(10,'confessed','sins'),s=1.05)])
SS(c,5,bg='camp',opt=CS,props=[GT(1100,1.2),LB(c,5,'ALL THEIR SINS',1.4)],actors=[AL2(720,.6,emo(.3,'grief',1),gaze(.3,1100),gest(.3,'bless',2.6),s=1.05)])
SS(c,6,bg='camp',opt=CS,props=[GT(1250,1.1),LB(c,6,'IN FRONT OF ALL THE PEOPLE',1.0)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.7,face=.6,seed=72,react=(.3,['worry','shame']),focus=1250)+[AL2(950,.6,emo(.3,'grief',1),gaze(.3,1250),gest(.3,'bless',2.6),s=1.0)])
# ---- L11 the goat is led away
c=cu(11,'farther','empty','carried','back')
SS(c,0,bg='desert',opt=CD,props=[GTW(900,1500,.4,len_(c,0)-.1,1.1),LB(c,0,'A MAN LED THE GOAT OUT OF THE CAMP',0.9)],actors=[walkA('hebWorker',500,1200,.3,len_(c,0)-.1,s=1.0,y=915,face=.9)])
SS(c,1,bg='desert',opt=CS,props=[GTW(600,1500,.1,len_(c,1)-.1,.8,y=700),LB(c,1,'FARTHER AND FARTHER',1.1)],actors=[])
SS(c,2,bg='desert',opt=CS,props=[GTW(1000,1650,.1,len_(c,2)-.1,.6,y=640),LB(c,2,'A DRY AND EMPTY LAND',1.1)],actors=[])
SS(c,3,bg='desert',opt=CN,props=[GTW(900,1500,.1,len_(c,3)-.1,.5,y=620),LB(c,3,'THE GOAT CARRIED THEIR SINS AWAY',0.9)],actors=[])
SS(c,4,bg='camp',opt=CS,props=[LB(c,4,'AND DID NOT COME BACK',1.2)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=-.5,seed=73,react=(.4,'relief'),focus=1700))
# ---- L12 a Sabbath of rest
c=cu(12,'again','offerings','sabbath','works','once','clean')
SS(c,0,bg='camp',opt=CD,props=[LV(1200,1.3),LB(c,0,'AARON WASHED AGAIN',1.2)],actors=[AL2(800,.6,emo(.3,'reverence',1),gaze(.3,1200),gest(.5,'rub',1.6),s=1.05)])
SS(c,1,bg='camp',opt=CS,props=[AL(1250,1.4,fire=1),LB(c,1,'THE DAY ENDED WITH MORE OFFERINGS',0.9)],actors=[AL2(780,.6,emo(.3,'reverence',1),gaze(.3,1250),s=1.05)])
SS(c,2,bg='camp',opt=CS,props=[LB(c,2,'THE LORD SAID: A SABBATH OF REST',0.95)],actors=[MOn(960,.4,emo(.3,'serenity',1),gaze(.3,'up'),gest(.5,'open2',1.8),y=915,s=1.2)])
SS(c,3,bg='camp',opt=CM,props=[LB(c,3,'NO ONE WORKS',1.4)],actors=cro(100,1100,n=9,rows=3,y0=830,s0=.66,face=.5,seed=74,react=(.3,'serenity'),sitall=.2))
SS(c,4,bg='camp',opt=CG,props=[LB(c,4,'ONCE EVERY YEAR',1.3)],actors=cro(100,1000,n=8,rows=2,y0=850,s0=.7,face=.6,seed=75,react=(.4,'hope'),focus=1500))
SS(c,5,bg='camp',opt=CG,grade='glory',props=[TF(1450,.95,1),GC(1450,1.0,1),LB(c,5,'MADE CLEAN FROM ALL YOUR SINS',0.95)],actors=cro(100,900,n=9,rows=3,y0=830,s0=.66,face=.6,seed=76,react=(.3,['joy','relief']),hands_up=.6))
SS(c,6,bg='camp',opt=CG,grade='joy',props=[TF(1450,.95,1),LB(c,6,'CLEAN BEFORE THE LORD',1.2)],actors=cro(100,900,n=9,rows=3,y0=830,s0=.66,face=.6,seed=77,react=(.3,'joy'),focus=1450))
# ---- L13 chapter 17: blood
c=cu(13,'offerings','place','blood','gave','creature','altar')
SS(c,0,bg='camp',opt=CD,props=[SCR(1050,1.3),LB(c,0,'LEVITICUS 17',1.4)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1400,-.6,emo(.4,'hope',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CD,props=[TF(1650,.8,1),LAMB(1200,1.0),LB(c,1,'OFFERINGS AT THE DOOR OF THE TENT',0.95)],actors=[W('heavyMan',700,.6,emo(.3,'reverence',1),gaze(.3,1200),s=1.0)])
SS(c,2,bg='desert',opt=CD,props=[LAMB(1000,1.0),LB(c,2,'NOT TO ANY PLACE THEY CHOOSE',1.0)],actors=[W('heavyMan',700,.6,emo(.3,'worry',1),gaze(.3,1000),gest(.5,'stop',1.6),s=1.0)])
SS(c,3,bg='camp',opt=CD,props=[BR(1000,1.3),LB(c,3,'THE LORD SAID: DO NOT EAT BLOOD',1.0)],actors=[MOn(640,.6,emo(.3,'resolve',1),gest(.5,'stop',1.6),y=915,s=1.15),W('heavyMan',1350,-.5,emo(.4,'worry',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,4,bg='camp',opt=CD,props=[LB(c,4,'THEN HE GAVE THE REASON',1.1)],actors=[MOn(960,.4,emo(.3,'resolve',1),gaze(.3,'cam'),gest(.5,'present',1.6),y=915,s=1.2)])
SS(c,5,bg='camp',opt=CG,grade='glory',props=[LAMB(1000,1.1),LB(c,5,'THE LIFE IS IN THE BLOOD',1.2)],actors=[MOn(640,.6,emo(.3,'reverence',1),gaze(.3,1000),gest(.5,'point',1.6),y=915,s=1.1)])
SS(c,6,bg='camp',opt=CG,grade='glory',props=[AL(1200,1.4,fire=1),LB(c,6,'GIVEN ON THE ALTAR TO MAKE ATONEMENT',0.9)],actors=[AAr(750,.6,emo(.3,'reverence',1),gaze(.3,1200),s=1.05)])
# ---- L14 chapter 18: be different
c=cu(14,'begins','egypt','canaan','different','gave','idols','keep')
SS(c,0,bg='camp',opt=CD,props=[SCR(1050,1.3),LB(c,0,'LEVITICUS 18',1.4)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1400,-.6,emo(.4,'hope',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1450,.95,1),GC(1450,1.0,1),LB(c,1,'I AM THE LORD YOUR GOD',1.1)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.7,face=.6,seed=78,react=(.4,'reverence'),focus=1450))
SS(c,2,bg='desert',opt=CD,props=[BRK(1000,1.3),LB(c,2,'NOT LIKE EGYPT, WHERE YOU CAME FROM',0.9)],actors=[MOn(650,.6,emo(.3,'resolve',1),gaze(.3,1000),gest(.5,'point',1.6),y=915,s=1.1)])
SS(c,3,bg='desert',opt=CD,props=[IDL(1000,1.3),LB(c,3,'OR LIKE CANAAN, WHERE YOU ARE GOING',0.9)],actors=[MOn(650,.6,emo(.3,'resolve',1),gaze(.3,1000),gest(.5,'point',1.6),y=915,s=1.1)])
SS(c,4,bg='camp',opt=CG,props=[LB(c,4,"GOD'S PEOPLE MUST BE DIFFERENT",1.0)],actors=cro(100,900,n=9,rows=3,y0=830,s0=.66,face=.6,seed=79,react=(.4,'resolve'),focus=1450)+[MOn(1350,-.5,emo(.3,'resolve',1),gest(.5,'present',1.8),y=915,s=1.1)])
SS(c,5,bg='camp',opt=CG,props=[LB(c,5,'RULES TO GUARD FAMILY AND FAITHFULNESS',0.85)],actors=[FAM(600,.6,emo(.3,'love',1),gaze(.3,1000),s=1.0),W('heavyMan',900,-.5,emo(.4,'love',1),gaze(.3,'hebMother'),s=1.0),KID(750,.6,emo(.5,'joy',1),gaze(.3,'heavyMan')),MOn(1500,-.5,emo(.3,'resolve',1),gaze(.3,800),gest(.3,'present',1.6),y=915,s=1.1)])
SS(c,6,bg='camp',opt=CD,props=[IDL(1250,1.3),LB(c,6,'NEVER GIVE CHILDREN TO IDOLS',1.0)],actors=[MOn(700,.6,emo(.3,'resolve',1),gaze(.3,1250),gest(.5,'stop',1.8),y=915,s=1.1)])
SS(c,7,bg='camp',opt=CG,grade='glory',props=[LB(c,7,'KEEP MY RULES AND LIVE BY THEM',1.0)],actors=cro(100,900,n=9,rows=3,y0=830,s0=.66,face=.6,seed=80,react=(.3,'hope'),focus=1450)+[MOn(1350,-.5,emo(.3,'love',1),gest(.5,'welcome',1.8),y=915,s=1.1)])
# ---- L15 the problem: done again every year
c=cu(15,'again','bible','goat','next')
SS(c,0,bg='camp',opt=CS,props=[TF(1550,.9,1),LB(c,0,'A PROBLEM WITH THE DAY OF ATONEMENT',0.88)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=81,react=(.4,'worry'),focus=1550))
SS(c,1,bg='camp',opt=CS,props=[LB(c,1,'DONE AGAIN, YEAR AFTER YEAR',1.0)],actors=[AL2(960,.4,emo(.3,'weary',1),gaze(.3,'down'),s=1.2)])
SS(c,2,bg='camp',opt=CD,props=[SCR(1000,1.4),COW(1300,1.2),GT(1600,1.0),LB(c,2,'BULLS AND GOATS COULD NEVER TAKE AWAY SINS',0.82)],actors=[MOn(650,.6,emo(.3,'compassion',1),gest(.5,'open2',1.8),y=915,s=1.15)])
SS(c,3,bg='desert',opt=CS,props=[GTW(800,1700,.4,len_(c,3)-.1,1.1),LB(c,3,'THE GOAT WALKED AWAY',1.2)],actors=[])
SS(c,4,bg='camp',opt=CS,props=[TF(1650,.8,1),LB(c,4,'NEXT YEAR, THEY STOOD OUTSIDE AGAIN',0.95)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=82,react=(.4,['worry','weary']),focus=1650))
# ---- L16 Jesus: the high priest, the Lamb, the torn curtain
c=cu(16,'priest','lamb','not','gave','forever','died','curtain','open')
SS(c,0,bg='desert',opt=CG,grade='glory',props=[LB(c,0,'THEN JESUS CAME',1.3)],actors=[JES(960,.0,emo(.3,'compassion',1),gaze(.3,'cam'),gest(.5,'welcome',1.8),s=1.2)])
SS(c,1,bg='temple',opt={},grade='glory',props=[ARK(1400,1.2,1),LB(c,1,'OUR HIGH PRIEST',1.3)],actors=[JES(760,.5,emo(.3,'love',1),gaze(.3,1400),s=1.15)])
SS(c,2,bg='desert',opt=CG,grade='glory',props=[LAMB(1250,1.2),LB(c,2,'THE LAMB OF GOD',1.3)],actors=[JES(760,.5,emo(.3,'love',1),gaze(.3,1250),gest(.5,'present',1.8),s=1.1)])
SS(c,3,bg='camp',opt=CD,props=[GT(1100,1.3),LB(c,3,'NOT THE BLOOD OF A GOAT',1.1)],actors=[JES(1550,-.5,emo(.3,'compassion',1),gaze(.3,1100),gest(.5,'stop',1.6),s=1.05)])
SS(c,4,bg='desert',opt=CG,grade='glory',props=[LB(c,4,'HIS OWN BLOOD, ONCE FOR ALL',1.0)],actors=[JES(960,.0,emo(.3,'love',1),gaze(.3,'cam'),gest(.5,'present',1.8),s=1.2)])
SS(c,5,bg='camp',opt=CG,grade='joy',props=[LB(c,5,'FORGIVENESS THAT LASTS FOREVER',0.95)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=83,react=(.3,'joy'),hands_up=.5)+[JES(1450,-.5,emo(.3,'love',1),gest(.5,'bless',1.8),s=1.1)])
SS(c,6,bg='desert',opt=CN,grade='dread',props=[LB(c,6,'WHEN HE DIED',1.4)],actors=cro(300,1300,n=8,rows=2,y0=850,s0=.7,face=.6,seed=84,react=(.3,['grief','shock']),focus=1700))
SS(c,7,bg='temple',opt={},props=[TORN(960,1.4,.4,max(1.0,len_(c,7)-.3)),LB(c,7,'THE CURTAIN TORE, TOP TO BOTTOM',0.95)],actors=[])
SS(c,8,bg='temple',opt={},grade='glory',props=[ARK(960,1.4,1),GC(960,.9,1),LB(c,8,'THE WAY IN WAS OPEN',1.2)],actors=[walkA('heavyMan',-100,520,.2,len_(c,8)-.2,s=1.0,y=915,face=.9),walkA('hebMother',-250,360,.5,len_(c,8)-.1,s=.95,y=915,face=.9)])
# ---- L17 as far as the east is from the west
c=cu(17,'goat','bible','east','west','sins')
SS(c,0,bg='desert',opt=CS,props=[LB(c,0,'AND THE GOAT?',1.4)],actors=[W('heavyMan',960,.4,emo(.3,'worry',1),gaze(.3,'cam'),gest(.5,'shrug',1.6),s=1.15)])
SS(c,1,bg='desert',opt=CS,props=[GTW(900,1700,.2,len_(c,1)-.1,1.0),LB(c,1,'THAT WALKED AWAY',1.2)],actors=[])
SS(c,2,bg='camp',opt=CD,props=[SCR(1000,1.4),LB(c,2,'THE BIBLE SAYS',1.4)],actors=[MOn(650,.6,emo(.3,'serenity',1),gest(.5,'open2',1.8),y=915,s=1.15)])
SS(c,3,bg='desert',opt=CW,props=[SUN(250,320,1.5),LB(c,3,'AS FAR AS THE EAST',1.2)],actors=[])
SS(c,4,bg='desert',opt=CN,props=[{'t':'moon','x':1650,'y':300,'s':1.3},LB(c,4,'IS FROM THE WEST',1.2)],actors=[])
SS(c,5,bg='desert',opt=CG,grade='glory',props=[LB(c,5,'SO FAR HAS HE TAKEN OUR SINS FROM US',0.85)],actors=[W('heavyMan',960,.4,emo(.3,'relief',1),gaze(.3,'up'),gest(.5,'open2',1.8),s=1.15)])
# ---- cards: key verse, takeaways
J1={'bg':'camp','opt':CG,'props':[TF(1450,.95,1)],'actors':[{'char':'aaron','seed':.2,'s':1.0,'y':915,'x':760,'face':.6,'costume':LIN}]}
J2={'bg':'desert','opt':CS,'props':[GT(1450,1.2)],'actors':[{'char':'heavyMan','seed':.3,'s':1.0,'y':915,'x':760,'face':.6,'smile':.6}]}
JQ={'bg':'desert','opt':CW,'actors':[{'char':'heavyMan','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'camp','opt':CG,'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[18],B[19],{'kind':'verse','ref':'LEVITICUS 16:30','text':'On this day atonement will be made for you, to make you clean. From all your sins you will be clean before the Lord.','ver':'paraphrase'})
card(B[19],B[20],{'kind':'point','tag':'APPLICATION 1','head':'Sin is serious, but God made a way','sub':'The high priest came in humbly, with blood, because a holy God does not ignore sin. And He still opens a road back to Him.','under':J1})
card(B[20],B[21],{'kind':'point','tag':'APPLICATION 2','head':'Your sin does not have to follow you','sub':'The goat carried Israel\'s sins far away. In Jesus, God takes our sins as far as the east is from the west.','under':J2})
# ---- L21 third: we can come close now (acted)
c=cu(21,'outside','because','walk','year')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[TF(1500,.95,1),GC(1500,1.0,1),LB(c,0,'THIRD: WE CAN COME CLOSE NOW',0.95)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=85,react=(.4,'hope'),focus=1500))
SS(c,1,bg='camp',opt=CD,props=[TF(1650,.8,1),LB(c,1,'NO ONE WAITS OUTSIDE ANYMORE',1.0)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=86,react=(.4,'relief'),focus=1650))
SS(c,2,bg='camp',opt=CG,grade='glory',props=[LB(c,2,'BECAUSE OF JESUS',1.3)],actors=[JES(1250,-.5,emo(.3,'love',1),gest(.4,'welcome',2.0),s=1.1),W('heavyMan',700,.6,emo(.4,'joy',1),gaze(.3,'man'),s=1.0),FAM(450,.6,emo(.4,'joy',1),gaze(.3,'man'))])
SS(c,3,bg='temple',opt={},grade='glory',props=[ARK(1300,1.3,1),GC(1300,.9,1),LB(c,3,"WALK INTO GOD'S PRESENCE",1.0)],actors=[walkA('heavyMan',-100,760,.2,len_(c,3)-.2,s=1.0,y=915,face=.9),walkA('hebMother',-250,560,.4,len_(c,3)-.1,s=.95,y=915,face=.9),walkA('kidA',-400,420,.6,len_(c,3)-.1,s=.7,y=930,face=.9)])
SS(c,4,bg='camp',opt=CG,grade='joy',props=[TF(1450,.95,1),LB(c,4,'ANY DAY, NOT JUST ONCE A YEAR',0.95)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.66,face=.6,seed=87,react=(.3,'joy'),hands_up=.5))
card(B[22],B[23],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What is one thing you wish God would carry far away from you?','under':JQ})
card(B[23],B[24],{'kind':'point','head':'You are forgiven,\nand you are loved.\nYour sins are not coming back.','under':JN})
card(B[24],B[25],{'kind':'prayer'})
card(B[25],B[26],{'kind':'preview','day':'DAY 30','gen':'LEVITICUS 19–22','sub':'Be holy, and love your neighbor as yourself.'})
card(B[26],B[27],{'kind':'subscribe'})

# ---- variety rule (rules sec. 9): the same STAGE/POSE may appear at most twice. Repeats get a mirrored / shifted / re-placed variant.
import collections as _co
def _x0(a):
    x=a.get('x',0)
    if isinstance(x,list):
        x=x[0]
        if isinstance(x,list):x=x[1]
    return x or 0
def _fs(a):
    f=a.get('face',1)
    if isinstance(f,list):f=f[0][1] if isinstance(f[0],list) else f[0]
    return 1 if (f or 0)>=0 else -1
def _key(s):
    A=s.get('actors') or []
    if s.get('card') or not A:return None
    return (s.get('bg'),tuple(sorted((a.get('char',''),round(_x0(a)/200),_fs(a)) for a in A)),tuple(sorted(p.get('t','') for p in s.get('props',[]) if p.get('t') not in('label','text','lbl'))))
def _mx(v,f):
    if isinstance(v,(int,float)):return f(v)
    if isinstance(v,list):return [([e[0],f(e[1])] if (isinstance(e,list) and len(e)==2 and isinstance(e[1],(int,float))) else (f(e) if isinstance(e,(int,float)) else e)) for e in v]
    return v
def _shift(s,dx):
    for a in s.get('actors',[]):a['x']=_mx(a['x'],lambda v:min(1780,max(140,v+dx)))
    for p in s.get('props',[]):
        if p.get('t') not in('label',) and 'x' in p:p['x']=_mx(p['x'],lambda v:min(1850,max(70,v+dx)))
def _mirror(s):
    f=lambda v:1920-v
    for a in s.get('actors',[]):
        a['x']=_mx(a['x'],f);fc=a.get('face',1)
        a['face']=-fc if isinstance(fc,(int,float)) else [[e[0],-e[1]] if isinstance(e,list) else -e for e in fc]
        if 'gaze' in a:a['gaze']=[[g[0],(f(g[1]) if isinstance(g[1],(int,float)) else g[1])] for g in a['gaze']]
        for k in ('armN','armF'):pass
    for p in s.get('props',[]):
        if p.get('t')!='label' and 'x' in p:p['x']=_mx(p['x'],f)
        if p.get('t')=='goat' and 'face' not in p:p['face']=-1
def vary(SC):
    seen=_co.Counter();alt={'camp':'desert','desert':'camp','temple':'tabernacle'}
    for i,s in enumerate(SC):
        for tries in range(8):
            k=_key(s)
            if k is None or seen[k]<2:break
            n=tries%4
            if n==0:_mirror(s)
            elif n==1:_mirror(s);_shift(s,220 if _x0(s['actors'][0])<900 else -220)
            elif n==2:_shift(s,-220 if _x0(s['actors'][0])<900 else 220);s['bg']=alt.get(s['bg'],s['bg']) if tries>=3 else s['bg']
            else:s['bg']=alt.get(s['bg'],s['bg'])
        k=_key(s)
        if k is not None:seen[k]+=1
vary(SC)
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day29.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day29.json','w'))
print(len(SC),'scenes; dur',DUR)
for s in SC:
    if s['dur']<.5:print('SHORT scene',s['t0'],s['dur'])
