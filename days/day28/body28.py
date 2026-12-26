# ===================== DAY 28 body (Leviticus 11-15: clean and unclean) =====================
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
# ---- Day 28 specifics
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
# ---- L0 hook
c=cu(0,'spot','leave')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'ONE SMALL SPOT ON YOUR SKIN',1.0)],actors=[LEP(720,.6,emo(.3,'worry',1),gaze(.3,'down'),gest(.6,'headhold',1.4)),FAM(420,.6,emo(.4,'worry',1),gaze(.3,'thinMan')),KID(250,.6,emo(.5,'worry',1),gaze(.3,'thinMan'))])
SS(c,1,bg='desert',opt=CS,props=[LB(c,1,'LEAVE YOUR HOME',1.3)],actors=[walkA('thinMan',700,1650,.3,len_(c,1)-.2,s=.97,y=Y,face=.9,costume=LC,spots=1),FAM(330,.7,emo(.3,'grief',1),gaze(.3,'thinMan')),KID(180,.7,emo(.4,'grief',1),gaze(.3,'thinMan'))])
SS(c,2,bg='desert',opt=CS,props=[LB(c,2,'AND YOUR FAMILY',1.3)],actors=[LEP(1500,-.6,emo(.3,'grief',1),gaze(.3,'hebMother')),FAM(500,.6,emo(.3,'grief',1),gest(.4,'reach',1.6),gaze(.3,'thinMan')),KID(330,.6,emo(.4,'grief',1),gaze(.3,'thinMan'))])
# ---- L1 why so many rules / Jesus touching
c=cu(1,'clean','touching')
SS(c,0,bg='camp',opt=CD,props=[SCR(1050,1.4),LB(c,0,'WHY SO MANY RULES?',1.3)],actors=[MOn(640,.6,emo(.3,'resolve',1),gest(.5,'present',1.8),y=915,s=1.15),AAr(1500,-.6,emo(.4,'worry',1),gaze(.3,1050),s=1.0)])
SS(c,1,bg='camp',opt=CD,props=[COW(560,1.3),PIG(1000,1.2),LB(c,1,'CLEAN AND UNCLEAN. WHAT HAS IT TO DO WITH JESUS?',0.8)],actors=[MOn(1400,-.5,emo(.3,'resolve',1),gest(.5,'present',1.6),y=915,s=1.1)])
SS(c,2,bg='desert',opt=CG,grade='glory',props=[LB(c,2,'JESUS TOUCHING A MAN WITH LEPROSY',0.95)],actors=[LEP(560,.6,emo(.3,'hope',1),gest(.4,'plead',1.8),gaze(.3,'man'),kneel=[[0,1]]),JES(980,-.4,emo(.4,'compassion',1),gaze(.3,'thinMan'),do=[[.6,'touch',1.4,{'who':'thinMan','part':'shoulder'}]])])
card(B[2],B[3],{'kind':'title','day':'DAY 28','sub':'LEVITICUS 11–15  ·  CLEAN AND UNCLEAN'})
# ---- L3 recap
c=cu(3,'israel','now')
SS(c,0,bg='camp',opt=CS,props=[SLP(620),SLP(980),LB(c,0,'LAST TIME: NADAB AND ABIHU',1.0)],actors=[AAr(1500,-.6,emo(.3,'grief',1),gaze(.3,'down'),s=1.0)])
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1450,.95,1),GC(1450,1.0,1),LB(c,1,'ISRAEL LEARNED: GOD IS HOLY',1.0)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.7,face=.6,seed=41,react=(.4,['awe','reverence']),focus=1450))
SS(c,2,bg='camp',opt=CD,props=[TF(1650,.8,1),LB(c,2,'HOW TO LIVE WITH A HOLY GOD',1.1)],actors=[MOn(780,.6,emo(.3,'resolve',1),gest(.5,'present',1.6),y=915,s=1.15),AAr(1150,-.6,emo(.4,'resolve',1),gaze(.3,'mosesOld'),s=1.0)])
# ---- L4 animals
c=cu(4,'cows','camels','sea','eagles')
SS(c,0,bg='camp',opt=CD,props=[SCR(1000,1.3),LB(c,0,'WHICH ANIMALS COULD THEY EAT?',1.0)],actors=[MOn(640,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1400,-.6,emo(.4,'worry',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CG,props=[COW(520,1.4),SHEEP(900,1.1),LAMB(1200,1.0),LB(c,1,'CLEAN: CHEW THE CUD AND SPLIT HOOVES',0.9)],actors=[MOn(1600,-.5,emo(.3,'resolve',1),gest(.5,'present',1.6),y=915,s=1.05)])
SS(c,2,bg='camp',opt=CD,props=[CAM(520,1.5),RAB(950,1.7),PIG(1250,1.3),LB(c,2,'NOT CLEAN: CAMELS, RABBITS, PIGS',0.95)],actors=[MOn(1650,-.5,emo(.3,'resolve',1),gest(.5,'point',1.6),y=915,s=1.0)])
SS(c,3,bg='sea',opt=CG,props=[FISH(600,620,1.7),FISH(1000,520,1.4),LB(c,3,'FROM THE SEA: FINS AND SCALES',1.0)],actors=[MOn(1550,-.5,emo(.3,'resolve',1),gest(.5,'present',1.6),y=915,s=1.05)])
SS(c,4,bg='desert',opt=CD,props=[EGL(700,330,1.7),EGL(1150,220,1.2),LB(c,4,'NOT CLEAN: EAGLES, VULTURES, RAVENS',0.95)],actors=[MOn(1550,-.5,emo(.3,'resolve',1),gest(.5,'point',1.6),y=915,s=1.05)])
# ---- L5 why these rules
c=cu(5,'holy','every','later','but')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'WHY THESE RULES?',1.4)],actors=[MOn(700,.6,emo(.3,'worry',1),gaze(.3,'aaron'),y=915,s=1.15),AAr(1150,-.6,emo(.4,'worry',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CG,grade='glory',beams=[beam(900,.2,w=600,a=.5)],props=[TF(1500,.8,1),LB(c,1,'"BE HOLY, BECAUSE I AM HOLY"',1.0)],actors=[AAr(900,.5,emo(.3,'reverence',1),gaze(.3,'up'),s=1.05)])
SS(c,2,bg='camp',opt=CS,props=[BR(1000,1.4),LB(c,2,'EVERY MEAL: WE BELONG TO GOD',1.0)],actors=[W('heavyMan',650,.6,emo(.3,'love',1),gaze(.3,1000),sit=sit1(),y=915),FAM(1350,-.6,emo(.4,'love',1),gaze(.3,1000),sit=sit1()),KID(1150,-.6,emo(.5,'joy',1),gaze(.3,1000),sit=sit1())])
SS(c,3,bg='desert',opt=CG,grade='glory',props=[BR(1000,1.4),FISH(740,560,1.4),LB(c,3,'JESUS DECLARED ALL FOODS CLEAN',1.0)],actors=[JES(1350,-.5,emo(.3,'love',1),gest(.4,'open2',2.0)),W('thinMan',560,.6,emo(.4,'awe',1),gaze(.3,'man'),s=.95)])
SS(c,4,bg='camp',opt=CG,props=[TF(1650,.7,1),LB(c,4,'THE CALL TO BE HOLY HAS NEVER CHANGED',0.85)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.7,face=.6,seed=42,react=(.4,'hope'),focus=1250)+[MOn(1250,-.5,emo(.3,'resolve',1),gest(.5,'open2',2.0),y=915,s=1.1)])
# ---- L6 new mother (Leviticus 12)
c=cu(6,'mother','baby','lamb','afford','years')
SS(c,0,bg='camp',opt=CD,props=[SCR(1050,1.3),LB(c,0,'LEVITICUS 12',1.4)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1400,-.6,emo(.4,'hope',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CG,grade='glory',props=[LB(c,1,'A NEW MOTHER',1.4)],actors=[MOM(800,.5,emo(.3,'love',1),gaze(.3,'down'),s=1.05),W('heavyMan',1150,-.5,emo(.5,'joy',1),gaze(.3,'hebMother'),s=1.0)])
SS(c,2,bg='camp',opt=CM,props=[LB(c,2,'SHE SET TIME APART',1.3)],actors=[MOM(900,.5,emo(.3,'serenity',1),gaze(.3,'down'),gest(2.4,'present',1.1),sit=sit1(),y=905)])
SS(c,3,bg='camp',opt=CD,props=[TF(1650,.7,1),LAMB(1000,1.0),DV(1250,1.2),LB(c,3,'A LAMB AND A YOUNG DOVE TO THE PRIEST',0.88)],actors=[walkA('hebMother',100,700,.2,len_(c,3)-.3,s=.95,y=915,face=.9,hold='baby',gest=[[len_(c,3)-1.4,'present',1.2]]),PRI(1500,-.5,emo(.4,'compassion',1),gaze(.3,'hebMother'),gest(.8,'welcome',1.4))])
SS(c,4,bg='camp',opt=CD,props=[DV(1000,1.5),LB(c,4,'TOO POOR FOR A LAMB? TWO BIRDS WERE ENOUGH',0.85)],actors=[MOM(700,.6,emo(.3,'hope',1),gaze(.3,1000),s=.95),PRI(1350,-.5,emo(.4,'love',1),gaze(.3,'hebMother'),gest(.7,'welcome',1.4))])
SS(c,5,bg='camp',opt=CG,grade='glory',props=[DV(1050,1.5),TF(1650,.7,1),LB(c,5,'YEARS LATER, MARY BROUGHT TWO BIRDS FOR JESUS',0.8)],actors=[MOM(700,.6,emo(.3,'love',1),gest(1.3,'present',1.6),gaze(.3,'down'),s=.95)])
# ---- L7 chapter 13: the man with a spot
c=cu(7,'picture','spot','goes')
SS(c,0,bg='camp',opt=CD,props=[SCR(1050,1.3),LB(c,0,'LEVITICUS 13',1.4)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1400,-.6,emo(.4,'worry',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CW,props=[BED(900,1.3),LB(c,1,'A MAN WAKES UP IN ISRAEL',1.1)],actors=[LEP(900,.6,emo(.3,'serenity',1),sit=sit1(),y=905,spots=SPOTRISE(1.0,2.0))])
SS(c,2,bg='camp',opt=CW,props=[LB(c,2,'A WHITE SPOT ON HIS SKIN',1.1)],actors=[LEP(960,.3,emo(.3,'shock',1),gaze(.3,'down'),gest(.5,'recoil',1.4),s=1.25,spots=1)])
SS(c,3,bg='camp',opt=CD,props=[TF(1650,.7,1),LB(c,3,'AFRAID, HE GOES TO THE PRIEST',1.0)],actors=[walkA('thinMan',100,920,.2,len_(c,3)-.3,s=.97,y=Y,face=.9,costume=LC,spots=1),PRI(1250,-.5,emo(.4,'compassion',1),gaze(.3,'thinMan'),gest(.8,'welcome',1.4))])
# ---- L8 the priest examines
c=cu(8,'hair','shut','checked','calls')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'THE PRIEST LOOKED AT THE SPOT',1.0)],actors=[PRI(1200,-.5,emo(.3,'resolve',1),gaze(.3,'thinMan'),bow=[[0,0],[.6,.1]]),LEP(780,.5,emo(.3,'worry',1),gaze(.3,'b3'),gest(.5,'present',1.8))])
SS(c,1,bg='camp',opt=CD,props=[LB(c,1,'AT THE HAIR, AND AT THE SKIN',1.1)],actors=[PRI(1150,-.4,emo(.3,'resolve',1),gaze(.3,'thinMan'),bow=[[0,0],[.5,.12]],s=1.1),LEP(800,.4,emo(.3,'worry',1),gaze(.3,'b3'),gest(.4,'present',1.6),s=1.05)])
SS(c,2,bg='camp',opt=CS,props=[DOOR(1000,1.4),LB(c,2,'SHUT AWAY FOR SEVEN DAYS',1.0)],actors=[LEP(660,.5,emo(.3,'grief',1),gaze(.3,'down'),sit=sit1(),y=910)])
SS(c,3,bg='camp',opt=CD,props=[LB(c,3,'THEN CHECKED AGAIN',1.3)],actors=[PRI(1200,-.5,emo(.3,'resolve',1),gaze(.3,'thinMan'),bow=[[0,0],[.6,.1]]),LEP(780,.5,emo(.3,'worry',1),gaze(.3,'b3'),gest(.5,'present',1.8))])
SS(c,4,bg='camp',opt=CD,props=[SCR(1050,1.4),LB(c,4,'THE WORD COVERED MANY SKIN DISEASES',0.9)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.1),AAr(1450,-.6,emo(.4,'resolve',1),gaze(.3,1050),s=1.0)])
# ---- L9 unclean: torn clothes, call out, alone, no touch
c=cu(9,'tear','cover','call','alone','touch')
SS(c,0,bg='camp',opt=CS,props=[LB(c,0,'THE PRIEST SAID: "UNCLEAN"',1.1)],actors=[PRI(1150,-.5,emo(.3,'resolve',1),gaze(.3,'thinMan'),gest(.5,'point',1.6)),LEP(750,.5,emo(.3,'shock',1),gaze(.3,'b3'),gest(.6,'recoil',1.4))])
SS(c,1,bg='camp',opt=CS,props=[LB(c,1,'HE HAD TO TEAR HIS CLOTHES',1.1)],actors=[LEP(960,.3,emo(.3,'grief',1),gest(.4,'mourn',1.8),s=1.2)])
SS(c,2,bg='camp',opt=CS,props=[LB(c,2,'HAIR LOOSE, MOUTH COVERED',1.1)],actors=[LEP(960,.3,emo(.3,'shame',1),gest(.4,'facehands',2.0),s=1.2)])
SS(c,3,bg='desert',opt=CS,props=[LB(c,3,'"UNCLEAN, UNCLEAN!"',1.4)],actors=[walkA('thinMan',560,1500,.2,len_(c,3)-.2,s=.97,y=Y,face=.9,costume=LC,spots=1)]+cro(100,420,n=5,rows=2,y0=850,s0=.7,face=-.5,seed=43,react=(.3,['worry','shock']),focus=700))
SS(c,4,bg='desert',opt=CN,props=[LB(c,4,'ALONE, OUTSIDE THE CAMP',1.1)],actors=[LEP(1300,-.5,emo(.3,'grief',1),gaze(.3,'down'),sit=sit1(),y=915,s=1.0)])
SS(c,5,bg='desert',opt=CS,props=[LB(c,5,'NO ONE COULD TOUCH HIM',1.2)],actors=[LEP(1250,-.5,emo(.3,'grief',1),gest(.6,'reach',1.8),gaze(.3,'kidA')),KID(700,.6,emo(.3,'worry',1),gaze(.3,'thinMan'),gest(.8,'beckon',1.2)),FAM(450,.6,emo(.3,'worry',1),gaze(.3,'thinMan'),gest(.4,'shield',1.8))])
# ---- L10 why so strict
c=cu(10,'lived','protected','imagine')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'WHY SO STRICT?',1.4)],actors=[W('heavyMan',650,.6,emo(.3,'worry',1),gaze(.3,1200),s=1.0,y=910),MOn(1200,-.5,emo(.4,'resolve',1),gest(.6,'open2',1.8),y=915,s=1.1)])
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1100,.9,1),GC(1100,.9,1),LB(c,1,'THE LORD LIVED IN THE MIDDLE OF THE CAMP',0.9)],actors=cro(100,700,n=6,rows=2,y0=850,s0=.7,face=.6,seed=44,react=(.4,'reverence'),focus=1100))
SS(c,2,bg='camp',opt=CD,props=[TF(1650,.7,1),LB(c,2,'THE LAWS PROTECTED THE PEOPLE',1.0)],actors=cro(100,900,n=8,rows=2,y0=850,s0=.7,face=.6,seed=45,react=(.4,'relief'),focus=1500)+[AAr(1350,-.6,emo(.4,'resolve',1),gaze(.3,'down'),s=1.0)])
SS(c,3,bg='desert',opt=CN,props=[LB(c,3,'HOW LONELY HE MUST HAVE FELT',1.0)],actors=[LEP(1100,-.5,emo(.3,'grief',1),gaze(.3,'down'),sit=sit1(),y=915,s=1.1)])
# ---- L11 chapter 14: hope
c=cu(11,'hope','left','wait','went')
SS(c,0,bg='desert',opt=CW,grade='glory',props=[LB(c,0,'LEVITICUS 14: HOPE',1.3)],actors=[LEP(1000,.2,emo(.3,'hope',1),gaze(.3,'up'),sit=sit1(),y=915)])
SS(c,1,bg='desert',opt=CD,props=[LB(c,1,'THE SICKNESS LEFT HIS SKIN',1.1)],actors=[LEP(960,.3,emo(.3,'relief',1),gaze(.3,'down'),gest(.5,'open2',1.8),s=1.2,spots=SPOTFADE(.6,2.0))])
SS(c,2,bg='camp',opt=CG,props=[TF(1650,.7,1),LB(c,2,'THE MAN COULD COME BACK',1.2)],actors=[PRI(1300,-.5,emo(.3,'love',1),gaze(.3,'thinMan')),W('thinMan',760,.5,emo(.3,'hope',1),gaze(.3,'b3'),s=.97,y=Y)])
SS(c,3,bg='desert',opt=CG,grade='glory',props=[LB(c,3,'THE PRIEST WENT OUT TO MEET HIM',1.0)],actors=[walkA('b3',120,980,.2,len_(c,3)-.3,s=1.0,y=915,face=.9,costume=PCP),LEP(1350,-.5,emo(.4,'hope',1),gaze(.3,'b3'),spots=SPOTFADE(.1,.6))])
# ---- L12 two clean birds
c=cu(12,'killed','other','set')
SS(c,0,bg='desert',opt=CD,props=[DV(1050,1.5),LB(c,0,'THE PRIEST TOOK TWO CLEAN BIRDS',1.0)],actors=[PRI(700,.6,emo(.3,'resolve',1),gaze(.3,1050),gest(.5,'present',1.8),s=1.1),LEP(1500,-.5,emo(.4,'hope',1),gaze(.3,'b3'))])
SS(c,1,bg='desert',opt=CD,props=[BSN(1000,1.4),DV(1300,1.2),LB(c,1,'ONE OVER FRESH WATER',1.2)],actors=[PRI(650,.6,emo(.3,'reverence',1),gaze(.3,1000),gest(.5,'present',1.6),s=1.1)])
SS(c,2,bg='desert',opt=CD,props=[BSN(1000,1.4),LB(c,2,'THE LIVING BIRD DIPPED IN THE BLOOD',1.0)],actors=[PRI(700,.6,emo(.3,'reverence',1),gaze(.3,1000),gest(.5,'point',1.6),s=1.1,hold='dove'),LEP(1450,-.5,emo(.4,'hope',1),gaze(.3,1000))])
SS(c,3,bg='desert',opt=CG,grade='glory',sym=[{'k':'dove','t0':.5,'t1':len_(c,3)-.1,'x':760,'y':500,'s':1.5}],props=[LB(c,3,'A BIRD SET FREE, AND A MAN SET FREE',0.95)],actors=[PRI(600,.6,emo(.3,'joy',1),gest(.4,'handsup',1.8),s=1.1),LEP(1300,-.5,emo(.5,'joy',1),gest(.8,'handsup',1.6),spots=0)])
# ---- L13 washed, shaved, bathed, oil and blood
c=cu(13,'shaved','bathed','again','ear','thumb','toe','just')
SS(c,0,bg='desert',opt=CD,props=[BSN(1000,1.3),LB(c,0,'HE WASHED HIS CLOTHES',1.2)],actors=[LEP(700,.6,emo(.3,'relief',1),gaze(.3,1000),gest(.5,'rub',1.6),spots=0)])
SS(c,1,bg='desert',opt=CD,props=[LB(c,1,'SHAVED OFF ALL HIS HAIR',1.1)],actors=[LEP(960,.3,emo(.3,'serenity',1),gest(.4,'headhold',1.6),s=1.2,spots=0)])
SS(c,2,bg='desert',opt=CD,props=[JR(1000,1.4),LB(c,2,'AND BATHED IN WATER',1.2)],actors=[PRI(1300,-.5,emo(.3,'compassion',1),hold='jar',do=[[max(.2,len_(c,2)-1.8),'pour',1.6,{'who':'thinMan','part':'head','kind':'water'}]]),LEP(820,.5,emo(.3,'relief',1),spots=0)])
SS(c,3,bg='desert',opt=CD,props=[BSN(1000,1.3),LB(c,3,'AFTER SEVEN DAYS, HE WASHED AGAIN',1.0)],actors=[LEP(700,.6,emo(.3,'relief',1),gaze(.3,1000),gest(.5,'rub',1.6),spots=0)])
SS(c,4,bg='camp',opt=CG,props=[TF(1700,.7,1),LB(c,4,'BLOOD AND OIL ON HIS RIGHT EAR',1.0)],actors=[PRI(1150,-.5,emo(.3,'reverence',1),do=[[.2,'dab',max(.6,len_(c,4)-.5),{'who':'thinMan','part':'ear'}]]),LEP(780,.5,emo(.3,'reverence',1),spots=0)])
SS(c,5,bg='camp',opt=CG,props=[TF(1700,.7,1),LB(c,5,'HIS RIGHT THUMB',1.3)],actors=[PRI(1150,-.5,emo(.3,'reverence',1),do=[[.2,'dab',max(.6,len_(c,5)-.5),{'who':'thinMan','part':'thumb'}]]),LEP(780,.5,emo(.3,'reverence',1),marks=['ear'],spots=0)])
SS(c,6,bg='camp',opt=CG,props=[TF(1700,.7,1),LB(c,6,'AND HIS RIGHT BIG TOE',1.2)],actors=[PRI(1100,-.5,emo(.3,'reverence',1),kneel=[[0,1]],do=[[.2,'dab',max(.6,len_(c,6)-.5),{'who':'thinMan','part':'toe'}]]),LEP(780,.5,emo(.3,'reverence',1),marks=['ear','thumb'],spots=0)])
SS(c,7,bg='camp',opt=CG,grade='glory',props=[TF(1650,.7,1),LB(c,7,'JUST AS MOSES HAD DONE FOR AARON',1.0)],actors=[MOn(1100,-.5,emo(.3,'love',1),gaze(.3,'aaron'),y=915,s=1.1),AAr(700,.5,emo(.4,'reverence',1),gaze(.3,'mosesOld'),s=1.05,marks=['ear','thumb','toe'],oiled=1)])
# ---- L14 house with mold
c=cu(14,'house','looked','waited','stones','even')
SS(c,0,bg='camp',opt=CD,props=[SCR(1050,1.3),LB(c,0,'LEVITICUS 14, TOO',1.3)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1400,-.6,emo(.4,'hope',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CD,props=[HW(1250,1.5),LB(c,1,'A HOUSE WITH GREEN OR RED SPOTS',1.0)],actors=[FAM(700,.6,emo(.3,'worry',1),gaze(.3,1250)),W('heavyMan',450,.6,emo(.4,'worry',1),gaze(.3,1250),s=1.0)])
SS(c,2,bg='camp',opt=CD,props=[HW(1300,1.5),LB(c,2,'THE PRIEST LOOKED AT THE HOUSE',1.0)],actors=[PRI(850,.6,emo(.3,'resolve',1),gaze(.3,1300),gest(.4,'point',1.6),bow=[[0,0],[.6,.1]]),FAM(450,.6,emo(.3,'worry',1),gaze(.3,'b3'))])
SS(c,3,bg='camp',opt=CS,props=[HW(1300,1.5),DOOR(1300,.9,935),LB(c,3,'THE FAMILY WAITED SEVEN DAYS',1.0)],actors=[FAM(700,.6,emo(.3,'worry',1),gaze(.3,1300),sit=sit1(),y=905),W('heavyMan',450,.6,emo(.4,'worry',1),gaze(.3,1300),s=1.0,sit=sit1(),y=905)])
SS(c,4,bg='camp',opt=CD,props=[HW(1450,1.5,.4),BRK(1000,1.3),LB(c,4,'THE STONES WITH SPOTS WERE TAKEN OUT AND REPLACED',0.8)],actors=[W('heavyMan',700,.6,emo(.3,'resolve',1),gaze(.3,1000),s=1.0,hold='bowl'),W('thinMan',420,.6,emo(.4,'resolve',1),gaze(.3,1000),s=.95)])
SS(c,5,bg='camp',opt=CG,grade='glory',props=[HW(1450,1.5,0),LB(c,5,'EVEN THEIR HOMES WERE CARED FOR',1.0)],actors=[FAM(700,.6,emo(.3,'joy',1),gaze(.3,1450)),W('heavyMan',450,.6,emo(.4,'joy',1),gaze(.3,1450),s=1.0),KID(950,.6,emo(.5,'joy',1),gaze(.3,1450))])
# ---- L15 chapter 15
c=cu(15,'sicknesses','washing','end','clean')
SS(c,0,bg='camp',opt=CD,props=[SCR(1050,1.3),LB(c,0,'LEVITICUS 15',1.4)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1400,-.6,emo(.4,'hope',1),gaze(.3,'mosesOld'),s=1.0)])
SS(c,1,bg='camp',opt=CM,props=[BED(900,1.3),LB(c,1,'OTHER SICKNESSES OF THE BODY',1.0)],actors=[W('thinMan',900,.5,emo(.3,'weary',1),sit=sit1(),y=905,s=.95),FAM(1300,-.6,emo(.4,'compassion',1),gaze(.3,'thinMan'))])
SS(c,2,bg='camp',opt=CD,props=[JR(1000,1.3),LB(c,2,'WASHING AND WAITING',1.2)],actors=[FAM(1300,-.5,emo(.3,'compassion',1),hold='jar',do=[[.2,'wash',max(.6,len_(c,2)-.5),{'who':'thinMan'}]]),W('thinMan',850,.5,emo(.3,'relief',1),s=.95)])
SS(c,3,bg='camp',opt=CG,props=[SCR(1050,1.4),LB(c,3,'AT THE END, THE LORD SAYS WHY',1.1)],actors=[MOn(650,.6,emo(.3,'resolve',1),gest(.5,'open2',1.8),y=915,s=1.15),AAr(1450,-.6,emo(.4,'resolve',1),gaze(.3,1050),s=1.0)])
SS(c,4,bg='camp',opt=CG,grade='glory',props=[TF(1450,.95,1),GC(1450,1.0,1),LB(c,4,'SO THEY WOULD NOT MAKE HIS TENT UNCLEAN',0.9)],actors=cro(100,900,n=8,rows=2,y0=850,s0=.7,face=.6,seed=46,react=(.4,['reverence','awe']),focus=1450))
# ---- L16 back to the man outside the camp, many years later
c=cu(16,'law','later','knelt')
SS(c,0,bg='desert',opt=CN,props=[LB(c,0,"BACK TO THE MAN OUTSIDE THE CAMP",1.0)],actors=[LEP(1100,-.5,emo(.3,'grief',1),gaze(.3,'down'),sit=sit1(),y=915,s=1.1)])
SS(c,1,bg='desert',opt=CD,props=[SCR(1000,1.4),LB(c,1,'THE LAW COULD NOT MAKE HIM CLEAN',1.0)],actors=[LEP(1350,-.5,emo(.3,'grief',1),gaze(.3,1000)),MOn(640,.6,emo(.4,'compassion',1),gaze(.3,'thinMan'),y=915,s=1.1)])
SS(c,2,bg='desert',opt=CW,props=[LB(c,2,'MANY YEARS LATER',1.3)],actors=[walkA('thinMan',100,820,.2,len_(c,2)-.3,s=.97,y=Y,face=.9,costume=LC,spots=1),JES(1350,-.5,emo(.4,'compassion',1),gaze(.3,'thinMan'))])
SS(c,3,bg='desert',opt=CG,grade='glory',props=[LB(c,3,'"IF YOU ARE WILLING, YOU CAN MAKE ME CLEAN"',0.8)],actors=[LEP(750,.5,emo(.3,'hope',1),gest(.3,'plead',1.8),gaze(.3,'man'),do=[[.3,'prostrate',0,{'depth':.18}]]),JES(1250,-.5,emo(.4,'compassion',1),gaze(.3,'thinMan'),do=[[2.2,'touch',1.6,{'who':'thinMan','part':'shoulder'}]])])
# ---- cards: key verse, applications
J1={'bg':'desert','opt':CG,'sym':[{'k':'dove','t0':0,'t1':30,'x':1450,'y':420,'s':1.4}],'actors':[{'char':'b3','seed':.2,'s':1.0,'y':925,'x':760,'face':.6,'costume':PCP}]}
J2={'bg':'camp','opt':CD,'props':[PR('housewall',1400,935,1.3,1,m=0)],'actors':[{'char':'hebMother','seed':.3,'s':1.0,'y':915,'x':760,'face':.6,'smile':.6}]}
JQ={'bg':'desert','opt':CW,'actors':[{'char':'heavyMan','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'camp','opt':CG,'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[17],B[18],{'kind':'verse','ref':'LEVITICUS 11:44','text':'I am the Lord your God. Make yourselves holy, and be holy, because I am holy.','ver':'paraphrase'})
card(B[18],B[19],{'kind':'point','tag':'APPLICATION 1','head':'God is holy, and wants you close','sub':'Unclean never meant unloved. The priest who walked out of the camp, and the bird set free, show that God opens a road back.','under':J1})
card(B[19],B[20],{'kind':'point','tag':'APPLICATION 2','head':'God cares about your whole life','sub':'Your body, your home, your family. Nothing in your life is too small or too ordinary to bring to Him.','under':J2})
# ---- L20 Jesus touched the untouchable (acted, not a card)
c=cu(20,'law','stretched','touched','willing','left')
c[3]=at(20,'touched',1)-.3
SS(c,0,bg='desert',opt=CG,grade='glory',props=[LB(c,0,'THIRD: JESUS TOUCHED THE UNTOUCHABLE',0.95)],actors=[LEP(700,.5,emo(.3,'hope',1),gaze(.3,'man'),gest(.4,'plead',1.6),kneel=[[0,1]]),JES(1250,-.5,emo(.4,'compassion',1),gaze(.3,'thinMan'))])
SS(c,1,bg='desert',opt=CD,props=[LB(c,1,'THE LAW SAID: DO NOT TOUCH THE UNCLEAN',0.9)],actors=[LEP(1150,-.5,emo(.3,'grief',1),gaze(.3,'down'),kneel=[[0,1]])]+cro(100,620,n=5,rows=2,y0=850,s0=.7,face=.6,seed=47,react=(.3,['worry','shock']),focus=1100))
SS(c,2,bg='desert',opt=CG,grade='glory',props=[LB(c,2,'BUT JESUS STRETCHED OUT HIS HAND',1.0)],actors=[LEP(700,.5,emo(.3,'hope',1),gaze(.3,'man'),kneel=[[0,1]]),JES(1150,-.5,emo(.3,'compassion',1),gest(.4,'reach',1.6),gaze(.3,'thinMan'),do=[[.4,'touch',max(.8,len_(c,2)-.6),{'who':'thinMan','part':'shoulder'}]])])
SS(c,3,bg='desert',opt=CG,grade='glory',props=[LB(c,3,'AND TOUCHED THE MAN',1.3)],actors=[LEP(760,.5,emo(.3,'awe',1),gaze(.3,'man'),kneel=[[0,1]]),JES(1100,-.5,emo(.3,'compassion',1),gaze(.3,'thinMan'),do=[[0,'touch',max(.8,len_(c,3)-.2),{'who':'thinMan','part':'shoulder'}]])])
SS(c,4,bg='desert',opt=CG,grade='glory',props=[LB(c,4,'"I AM WILLING. BE CLEAN."',1.2)],actors=[LEP(760,.5,emo(.3,'awe',1),gaze(.3,'man'),kneel=[[0,1]],spots=SPOTFADE(1.0,max(1.5,len_(c,4)-.1))),JES(1100,-.5,emo(.3,'love',1),gaze(.3,'thinMan'),gest(.4,'bless',1.6),do=[[0,'touch',max(.8,len_(c,4)-.2),{'who':'thinMan','part':'shoulder'}]])])
SS(c,5,bg='desert',opt=CG,grade='joy',flash=[[0,0],[.15,.45],[1.0,0]],props=[LB(c,5,'THE LEPROSY LEFT HIM AT ONCE',1.1)],actors=[LEP(760,.5,emo(.3,'joy',1),gest(.4,'handsup',2.0),spots=0),JES(1150,-.5,emo(.3,'love',1),gaze(.3,'thinMan'))]+cro(1450,1800,n=4,rows=2,y0=850,s0=.7,face=-.5,seed=48,react=(.4,'awe'),focus=800))
card(B[21],B[22],{'kind':'point','tag':'A QUESTION FOR YOU','head':'Is there something that makes you feel unclean, or far from God?','under':JQ})
card(B[22],B[23],{'kind':'point','head':'You are loved,\nand you are welcome\nin Jesus.\nYou are not left outside the camp.','under':JN})
card(B[23],B[24],{'kind':'prayer'})
card(B[24],B[25],{'kind':'preview','day':'DAY 29','gen':'LEVITICUS 16–18','sub':'The Day of Atonement: the day God forgave a whole nation.'})
card(B[25],B[26],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day28.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day28.json','w'))
print(len(SC),'scenes; dur',DUR)
