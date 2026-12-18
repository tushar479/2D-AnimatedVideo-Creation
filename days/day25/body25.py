# ===================== DAY 25 body (Exodus 35-40: the tabernacle) =====================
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
# ---- L0 hook
c=cu(0,'israel')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'GOD WANTS TO LIVE WITH US',1.1)],actors=cro(200,1700,n=9,rows=2,y0=850,s0=.64,face=.3,seed=5,focus=1300))
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1100,1.4,1),GC(1100,1.2,[[0,0],[1.6,1]]),LB(c,1,'HIS GLORY CAME DOWN',1.4)],actors=[])
# ---- L1
c=cu(1,'and')
SS(c,0,bg='camp',opt=CD,props=[TF(1300,1.0,[[0,.1],[c[1]-c[0],.8]]),LB(c,0,'ORDINARY PEOPLE, A BEAUTIFUL HOUSE',0.95)],actors=bring(['hebWorker','hebMother','thinMan','childA'],150,900,.2,c[1]-c[0]-.3,face=.9)+[OH(1000,.3,gest(.3,'point',1.6),y=930)])
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1300,1.0,1),GC(1300,.9,[[0,0],[1.4,1]]),LB(c,1,'WHAT HAPPENED WHEN IT WAS FINISHED?',0.9)],actors=cro(150,900,n=7,rows=2,y0=850,s0=.7,face=.6,seed=6,react=(.4,'awe'),focus=1300))
card(B[2],B[3],{'kind':'title','day':'DAY 25','sub':'EXODUS 35–40  ·  THE TABERNACLE'})
# ---- L3 recap
c=cu(3,'god','now')
SS(c,0,bg='camp',opt=CS,props=[PR('calf',1350,900,.8,1),LB(c,0,'THE GOLDEN CALF',1.4)],actors=[MOn(700,.5,emo(.2,'plead',1),gaze(.3,1350),y=915,s=1.05)]+witness(MOn(700,.5),n=3,side=-1,off=260,gap=120,s0=.62,seed=3))
SS(c,1,bg='sinai',opt=SD,props=[PR('tablets',1180,900,1.2,1),LB(c,1,'GOD MADE HIS PROMISE AGAIN',1.0)],actors=[MO(640,.7,emo(.2,'hope',1),gaze(.3,1180)),companion(MO(640,.7),'servant2',dx=-240)])
SS(c,2,bg='camp',opt=CD,props=[TF(1300,1.0,[[0,0],[c[3]-c[2],.5]]),LB(c,2,'NOW: BUILD THE TABERNACLE',1.1)],actors=[MOn(700,.7,emo(.2,'resolve',1),gaze(.3,1300),gest(.5,'point',1.6),y=915,s=1.05),BZ(430,.7,emo(.4,'resolve',1),gaze(.3,1300))])
# ---- L4 Moses gathers the people
c=cu(4,'he','six','but')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'MOSES GATHERED THE WHOLE PEOPLE',1.0)],actors=cro(100,1000,n=10,rows=3,y0=830,s0=.64,face=.6,seed=11,focus=1400)+[MOn(1400,-.4,emo(.2,'resolve',1),gest(.4,'welcome',1.8),y=915,s=1.15)])
SS(c,1,bg='camp',opt=CD,props=[LB(c,1,'"THIS IS WHAT THE LORD HAS COMMANDED"',0.85)],actors=cro(100,1000,n=10,rows=3,y0=830,s0=.64,face=.6,seed=12,focus=1400)+[MOn(1400,-.4,emo(.2,'resolve',1),gest(.6,'open2',2.4),y=915,s=1.15,talk=TKs(4,'this','lord'))])
SS(c,2,bg='camp',opt=CD,props=[LB(c,2,'SIX DAYS YOU SHALL WORK',1.2)],actors=[walkA('hebWorker',200,600,.2,2.6,s=.9,y=900,face=.9),walkA('thinMan',100,520,.4,2.8,s=.9,y=915,face=.9),walkA('heavyMan',900,1400,.1,2.7,s=.95,y=905,face=.9),walkA('hebMother',1300,1700,.5,2.9,s=.88,y=920,face=-.9)])
SS(c,3,bg='camp',opt=CS,grade='joy',props=[LB(c,3,'THE SEVENTH DAY IS HOLY: REST',1.0)],actors=[P('hebWorker',420,face=.4,sit=[[0,1]],y=905,**merge(emo(.3,'relief',1))),P('thinMan',760,face=.4,sit=[[0,1]],y=915,s=.9,**merge(emo(.5,'relief',1))),P('hebMother',1100,face=-.4,sit=[[0,1]],y=905,**merge(emo(.4,'joy',1))),P('childA',1360,s=.7,face=-.5,y=915,sit=[[0,1]],**merge(emo(.6,'joy',1)))])
# ---- L5 the offering list
c=cu(5,'everyone','gold','blue','wood')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'"TAKE AN OFFERING FOR THE LORD"',1.0)],actors=cro(100,900,n=9,rows=3,y0=830,s0=.64,face=.6,seed=13,focus=1400)+[MOn(1400,-.4,emo(.2,'hope',1),gest(.4,'beckon',1.8),y=915,s=1.15,talk=TKs(5,'take','lord'))])
SS(c,1,bg='camp',opt=CD,props=[LB(c,1,'EVERYONE WHOSE HEART IS WILLING',1.0)],actors=[P('hebMother',560,face=.4,**merge(emo(.2,'love',1),gest(.4,'chest',1.6))),P('hebWorker',900,face=-.4,y=910,**merge(emo(.4,'joy',1),gest(.6,'chest',1.6))),P('thinMan',1260,face=-.5,y=915,s=.92,**merge(emo(.5,'love',1)))])
SS(c,2,bg='camp',opt=CD,props=[EAR(1250,1.5,1),LB(c,2,'GOLD · SILVER · BRONZE',1.4)],actors=[P('hebWorker',640,face=.6,**merge(emo(.3,'joy',1),gaze(.4,1250),gest(.7,'reach',1.4))),P('hebMother',420,face=.6,y=910,s=.9,**merge(emo(.5,'joy',1),gaze(.4,1250)))])
SS(c,3,bg='camp',opt=CD,props=[PR('yarns',1250,930,1.6,1),LB(c,3,'BLUE · PURPLE · RED YARN · LINEN',1.0)],actors=[P('hebMother',640,face=.6,**merge(emo(.3,'joy',1),gaze(.4,1250),gest(.7,'reach',1.4)))])
SS(c,4,bg='camp',opt=CD,props=[PR('acacia',1000,930,1.4,1),PR('gems',1500,930,1.5,1),LB(c,4,'WOOD · OIL · PRECIOUS STONES',1.0)],actors=[P('thinMan',560,face=.6,y=915,s=.95,**merge(emo(.3,'joy',1),gaze(.4,1000))),P('heavyMan',300,face=.6,y=905,**merge(emo(.5,'joy',1),gaze(.4,1000)))])
# ---- L6 gifts brought
c=cu(6,'men','brought','spun')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'THEY CAME BACK WITH GIFTS',1.2)],actors=[walkA('hebWorker',1700,1200,.1,2.6,s=.88,y=900,face=-.9),walkA('hebMother',1850,1350,.4,2.9,s=.88,y=915,face=-.9),walkA('thinMan',1600,1100,.7,3.0,s=.85,y=925,face=-.9),walkA('heavyMan',1950,1500,.3,3.2,s=.9,y=905,face=-.9)])
SS(c,1,bg='camp',opt=CD,grade='joy',props=[LB(c,1,'EVERY HEART STIRRED',1.4)],actors=cro(100,900,n=7,rows=2,y0=850,s0=.7,face=.5,seed=14,react=(.2,'joy'),focus=1300)+[P('hebWorker',1100,face=-.4,**merge(emo(.2,'love',1),gest(.5,'chest',1.6))),P('hebMother',1380,face=-.5,y=910,s=.95,**merge(emo(.4,'love',1),gest(.7,'chest',1.6)))])
SS(c,2,bg='camp',opt=CD,props=[EAR(1100,1.7,1),LB(c,2,'BRACELETS · EARRINGS · RINGS',1.1)],actors=[P('hebMother',560,face=.6,**merge(emo(.3,'joy',1),gaze(.4,1100),gest(.7,'reach',1.4))),P('hebWorker',350,face=.6,y=915,s=.9,**merge(emo(.5,'joy',1),gaze(.4,1100)))])
SS(c,3,bg='camp',opt=CD,props=[PR('yarns',1150,930,1.5,1),LN(1500,1.2),LB(c,3,'WOMEN WITH SKILL SPUN YARN',1.0)],actors=[P('hebMother',640,face=.6,sit=[[0,1]],**merge(emo(.3,'joy',1),gaze(.4,1150))),P('girlA',860,s=.8,face=.6,y=915,sit=[[0,1]],**merge(emo(.5,'joy',1),gaze(.4,1150)))])
# ---- L7 Bezalel and Oholiab
c=cu(7,'bezalel','oholiab','they')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'MOSES: THE LORD HAS CHOSEN...',1.1)],actors=cro(100,900,n=8,rows=2,y0=850,s0=.68,face=.6,seed=15,focus=1400)+[MOn(1400,-.4,emo(.2,'resolve',1),gest(.5,'point',1.6),y=915,s=1.15,talk=TKs(7,'moses','craft'))])
SS(c,1,bg='camp',opt=CD,grade='glory',beams=[beam(900,.2,w=500,a=.5)],props=[LB(c,1,'BEZALEL, FILLED WITH THE SPIRIT OF GOD',0.88)],actors=[BZ(900,.5,emo(.3,'awe',1),gaze(.3,'up'),s=1.1),MOn(1250,-.4,emo(.3,'love',1),gaze(.3,900),s=1.05,y=915)])
SS(c,2,bg='camp',opt=CD,props=[LB(c,2,'AND OHOLIAB BESIDE HIM',1.25)],actors=[BZ(780,.4,emo(.3,'resolve',1),gaze(.4,'thinMan')),OH(1100,-.4,emo(.3,'resolve',1),gaze(.4,'heavyMan'),gest(.6,'beckon',1.4))])
SS(c,3,bg='camp',opt=CD,props=[LB(c,3,'THEY WOULD TEACH OTHERS',1.3)],actors=[BZ(1250,-.4,emo(.2,'resolve',1),gest(.5,'open2',2.0),s=1.05),OH(1000,.4,emo(.4,'hope',1),s=.95)]+witness(BZ(1250,-.4),n=3,side=-1,off=520,gap=130,s0=.65,seed=8))
# ---- L8 enough gifts
c=cu(8,'then','so','they')
SS(c,0,bg='camp',opt=CD,props=[EAR(1100,1.6,1),LN(1550,1.3),PR('yarns',800,930,1.2,1),LB(c,0,'DAY AFTER DAY, MORE GIFTS',1.2)],actors=[walkA('hebWorker',1900,1350,.1,2.8,s=.85,y=895,face=-.9),walkA('hebMother',1950,1450,.5,3.0,s=.85,y=912,face=-.9),walkA('thinMan',2000,1300,.9,3.2,s=.85,y=925,face=-.9)])
SS(c,1,bg='camp',opt=CD,props=[EAR(1500,1.4,1),LN(1750,1.0),LB(c,1,'"THE PEOPLE ARE BRINGING MORE THAN ENOUGH"',0.78)],actors=[BZ(520,.5,emo(.2,'worry',1),gest(.5,'present',1.6),talk=TQ(c,1,8)),OH(330,.6,emo(.3,'worry',1),gaze(.3,'mosesOld')),MOn(880,-.5,emo(.3,'shock',1),gaze(.3,620),y=915,s=1.1)])
SS(c,2,bg='camp',opt=CD,props=[LB(c,2,'"NO ONE IS TO BRING ANY MORE!"',1.0)],actors=[MOn(880,-.4,emo(.2,'resolve',1),gest(.4,'handsup',1.6),y=915,s=1.15,talk=TKs(8,'no','more',1)),BZ(520,.5,emo(.5,'relief',1),gaze(.3,1000))]+witness(MOn(880,-.4),n=3,side=-1,off=560,gap=110,s0=.62,seed=9))
SS(c,3,bg='camp',opt=CD,grade='joy',props=[EAR(900,1.8,1),LN(1350,1.4),LB(c,3,'THEY HAD GIVEN SO MUCH THEY WERE TOLD TO STOP',0.8)],actors=cro(100,700,n=6,rows=2,y0=860,s0=.7,face=.5,seed=16,react=(.3,'joy'),grp={'k':'cheer','t0':.4,'t1':6,'amp':.4,'period':.9},focus=1100)+[P('hebMother',1650,face=-.5,y=905,**merge(emo(.4,'joy',1)))])
# ---- L9 curtains, frame, covering
c=cu(9,'in','they','covering')
SS(c,0,bg='camp',opt=CD,props=[LN(1100,1.6),LB(c,0,'CURTAINS OF FINE LINEN',1.3)],actors=[P('hebMother',640,face=.6,sit=[[0,1]],**merge(emo(.3,'resolve',1),gaze(.4,1100))),P('girlA',460,s=.8,face=.6,y=915,sit=[[0,1]],**merge(emo(.5,'resolve',1),gaze(.4,1100))),P('hebWorker',1500,face=-.6,y=905,**merge(emo(.4,'resolve',1),gaze(.4,1100)))])
SS(c,1,bg='camp',opt=CD,props=[TF(1100,1.3,[[0,.4],[c[2]-c[1],.7]]),LB(c,1,'BLUE · PURPLE · RED · GOLD CREATURES',0.95)],actors=[OH(560,.5,emo(.3,'awe',1),gaze(.4,1100)),P('hebMother',1650,face=-.5,y=910,**merge(emo(.4,'awe',1),gaze(.4,1100)))])
SS(c,2,bg='camp',opt=CD,props=[TF(1100,1.3,[[0,0],[c[3]-c[2],.45]]),LB(c,2,'A FRAME OF ACACIA WOOD, SILVER BASES',0.95)],actors=[BZ(600,.5,emo(.3,'resolve',1),gaze(.4,1100),**{'do':[[.6,'slam',1.0],[2.2,'slam',1.0]]}),OH(1650,-.5,emo(.3,'resolve',1),gaze(.4,1100),**{'do':[[1.0,'slam',1.0],[2.6,'slam',1.0]]})])
SS(c,3,bg='camp',opt=CD,props=[TF(1100,1.3,[[0,.7],[c[4]-c[3],1]]),LB(c,3,'GOAT HAIR AND SKINS OVER IT',1.1)],actors=[BZ(600,.5,emo(.3,'joy',1),gaze(.4,1100)),OH(1650,-.5,emo(.3,'joy',1),gaze(.4,1100)),P('hebWorker',380,face=.5,y=910,s=.85,**merge(emo(.5,'joy',1)))])
# ---- L10 the ark
c=cu(10,'covered','two')
SS(c,0,bg='temple',opt={},props=[ARK(960,1.5,0),LB(c,0,'BEZALEL MADE THE ARK OF THE COVENANT',0.88)],actors=[BZ(520,.7,emo(.2,'resolve',1),gaze(.3,960)),OH(1420,-.7,emo(.4,'awe',1),gaze(.3,960))])
SS(c,1,bg='temple',opt={},grade='glory',props=[ARK(960,1.5,[[0,0],[2.2,.9]]),LB(c,1,'COVERED IN PURE GOLD',1.4)],actors=[BZ(520,.7,emo(.2,'joy',1),gaze(.3,960)),OH(1420,-.7,emo(.4,'awe',1),gaze(.3,960))])
SS(c,2,bg='temple',opt={},grade='glory',props=[ARK(960,1.5,1),LB(c,2,'TWO GOLDEN CHERUBIM, WINGS SPREAD',1.0)],actors=[BZ(480,.7,emo(.2,'awe',1),gaze(.3,960)),OH(1460,-.7,emo(.4,'awe',1),gaze(.3,960))])
# ---- L11 furniture
c=cu(11,'golden','altar','bronze','holy')
SS(c,0,bg='temple',opt={},props=[TKT(960,1.9,[[0,0],[2.0,1]]),LB(c,0,'THE TABLE FOR THE BREAD',1.3)],actors=[BZ(520,.7,emo(.2,'resolve',1),gaze(.3,960)),OH(1420,-.7,emo(.4,'resolve',1),gaze(.3,960))])
SS(c,1,bg='temple',opt={},grade='glory',props=[LS(960,1.35,[[0,0],[2.0,1]]),LB(c,1,'THE GOLDEN LAMPSTAND, SEVEN LAMPS',1.0)],actors=[BZ(520,.7,emo(.2,'awe',1),gaze(.3,960)),OH(1420,-.7,emo(.4,'awe',1),gaze(.3,960))])
SS(c,2,bg='temple',opt={},props=[PR('incense',960,930,1.7,1),LB(c,2,'THE ALTAR OF INCENSE',1.3)],actors=[BZ(520,.7,emo(.2,'resolve',1),gaze(.3,960)),OH(1420,-.7,emo(.4,'resolve',1),gaze(.3,960))])
SS(c,3,bg='camp',opt=CD,props=[PR('baltar',700,930,1.4,1,fire=1),LV(1350,1.3),LB(c,3,'THE BRONZE ALTAR AND A BASIN FOR WASHING',0.82)],actors=[BZ(1000,.2,emo(.2,'resolve',1),gaze(.3,700),y=915),OH(250,.7,emo(.4,'resolve',1),gaze(.3,700),y=925)])
SS(c,4,bg='temple',opt={},grade='glory',props=[PR('ephod',1250,960,1.4),LB(c,4,'HOLY CLOTHES FOR AARON AND HIS SONS',0.95)],actors=[AAr(640,.6,emo(.2,'awe',1),gaze(.3,1250)),P('servant2',350,face=.6,s=.9,**merge(emo(.4,'awe',1),gaze(.3,1250)))])
# ---- L12 finished
c=cu(12,'brought','looked','done','so')
SS(c,0,bg='camp',opt=CD,props=[LS(500,1.1,1,y=925),LV(1000,1.0),LN(1450,1.1),LB(c,0,'ALL THE WORK WAS FINISHED',1.2)],actors=[BZ(760,.5,emo(.2,'relief',1)),OH(1250,-.5,emo(.4,'relief',1))])
SS(c,1,bg='camp',opt=CD,props=[LB(c,1,'THEY BROUGHT IT TO MOSES',1.3)],actors=[walkA('heavyMan',100,700,.2,2.4,s=1.0,y=905,face=.9),walkA('thinMan',-80,520,.4,2.6,s=.95,y=915,face=.9),walkA('hebWorker',-260,340,.6,2.8,s=.9,y=925,face=.9),MOn(1150,-.5,emo(.3,'hope',1),gaze(.4,600),y=915,s=1.15)])
SS(c,2,bg='camp',opt=CD,props=[TF(1450,.9,1),LB(c,2,'MOSES LOOKED AT EVERYTHING',1.2)],actors=[MOn(800,.5,emo(.2,'awe',1),gaze(.3,1450),y=915,s=1.15),BZ(520,.6,emo(.3,'worry',1),gaze(.4,'mosesOld'),s=1.0),OH(300,.6,emo(.4,'worry',1),gaze(.4,'mosesOld'))])
SS(c,3,bg='camp',opt=CD,grade='joy',props=[LB(c,3,'JUST AS THE LORD COMMANDED',1.2)],actors=[MOn(900,.4,emo(.2,'joy',1),gest(.5,'pride',1.6),y=915,s=1.15),BZ(620,.5,emo(.3,'joy',1),gaze(.3,900)),OH(380,.6,emo(.5,'joy',1),gaze(.3,900))])
SS(c,4,bg='camp',opt=CG,grade='glory',props=[LB(c,4,'SO MOSES BLESSED THEM',1.4)],actors=[MOn(900,.4,emo(.2,'love',1),gest(.4,'open2',2.4),gaze(.3,620),y=915,s=1.15),BZ(620,.5,emo(.3,'love',1),gaze(.3,900),gest(.8,'bowlow',1.6)),OH(380,.6,emo(.5,'love',1),gaze(.3,900),gest(1.0,'bowlow',1.6))])
# ---- L13 setting up the tabernacle
c=cu(13,'first','moses','placed','raised','spread','tablets')
SS(c,0,bg='sinai',opt=SN if False else {'sky':'day','sx':420},grade='glory',beams=[beam(960,.2,w=600,a=.4)],props=[LB(c,0,'THEN THE LORD SAID...',1.5)],actors=[MO(700,.6,emo(.2,'awe',1),gaze(.3,'up'))])
SS(c,1,bg='camp',opt=CD,props=[TF(1150,1.0,0.03),PR('planks',1500,930,1.2,1),LB(c,1,'FIRST DAY OF THE FIRST MONTH: SET IT UP',0.9)],actors=[MOn(800,.8,emo(.3,'resolve',1),gaze(.3,1150),gest(.6,'point',1.6),y=915,s=1.1),BZ(450,.8,emo(.4,'resolve',1),gaze(.3,1150))])
SS(c,2,bg='camp',opt=CD,props=[TF(1150,1.0,[[0,.03],[2.0,.1]]),PR('planks',1500,930,1.2,1),LB(c,2,'ONE PIECE AT A TIME',1.4)],actors=[MOn(800,.8,emo(.3,'resolve',1),gaze(.3,1150),gest(.6,'point',1.6),y=915,s=1.1),OH(450,.8,emo(.4,'resolve',1),gaze(.3,1150))])
SS(c,3,bg='camp',opt=CD,props=[TF(1150,1.0,[[0,.1],[2.0,.3]]),LB(c,3,'HE PLACED THE BASES',1.3)],actors=[MOn(800,.8,emo(.3,'resolve',1),gaze(.3,1150),gest(.4,'pointdown',1.6),y=915,s=1.1),BZ(450,.8,emo(.4,'resolve',1),gaze(.3,1150),**{'do':[[.8,'lift',1.2]]})])
SS(c,4,bg='camp',opt=CD,props=[TF(1150,1.0,[[0,.3],[2.0,.7]]),LB(c,4,'RAISED THE FRAMES',1.4)],actors=[MOn(800,.8,emo(.3,'resolve',1),gaze(.3,1150),gest(.4,'handsup',1.6),y=915,s=1.1),OH(450,.8,emo(.4,'resolve',1),gaze(.3,1150),**{'do':[[.8,'lift',1.2]]})])
SS(c,5,bg='camp',opt=CD,props=[TF(1150,1.0,[[0,.7],[2.0,1]]),LB(c,5,'SPREAD THE TENT OVER IT',1.3)],actors=[MOn(800,.8,emo(.3,'joy',1),gaze(.3,1150),gest(.4,'sweep',1.6),y=915,s=1.1),BZ(450,.8,emo(.4,'joy',1),gaze(.3,1150))])
SS(c,6,bg='temple',opt={},grade='glory',props=[ARK(1000,1.5,1),PR('tablets',1000,700,.6,1),LB(c,6,'THE TABLETS PLACED INSIDE THE ARK',0.95)],actors=[MOn(740,.7,emo(.3,'awe',1),gaze(.3,1000),y=915,s=1.1),AAr(1280,-.7,emo(.4,'awe',1),gaze(.3,960))])
# ---- L14 inside
c=cu(14,'hung','table','lit','over')
SS(c,0,bg='temple',opt={},props=[ARK(1250,1.3,1),LB(c,0,'HE BROUGHT THE ARK INSIDE',1.2)],actors=[walkA('mosesOld',200,800,.2,2.6,s=1.0,y=915,face=.9),walkA('servant2',60,640,.4,2.8,s=.9,y=925,face=.9)])
SS(c,1,bg='temple',opt={},props=[PR('veil',960,940,1.2),LB(c,1,'AND HUNG THE VEIL',1.5)],actors=[MOn(560,.7,emo(.3,'resolve',1),gaze(.3,960),gest(.5,'point',1.6),y=915,s=1.1),AAr(1360,-.6,emo(.4,'awe',1),gaze(.3,960))])
SS(c,2,bg='temple',opt={},props=[TKT(520,1.3,1),LS(1000,1.3,.6),PR('incense',1450,930,1.3,1),LB(c,2,'THE TABLE, THE LAMPSTAND, THE GOLDEN ALTAR',0.82)],actors=[MOn(760,.4,emo(.3,'resolve',1),gaze(.3,1000),y=915,s=1.0)])
SS(c,3,bg='temple',opt={},grade='glory',props=[LS(900,1.6,[[0,0],[1.8,1]]),PR('incense',1400,930,1.5,1),LB(c,3,'HE LIT THE LAMPS · SWEET INCENSE',1.0)],actors=[MOn(560,.7,emo(.3,'awe',1),gaze(.3,900),y=915,s=1.1),AAr(1650,-.6,emo(.4,'awe',1),gaze(.3,900))])
SS(c,4,bg='temple',opt={},grade='glory',props=[LB(c,4,'"AS THE LORD COMMANDED MOSES"',1.2)],actors=[MOn(900,.4,emo(.3,'joy',1),gest(.5,'open2',2.2),y=915,s=1.15),AAr(600,.6,emo(.4,'joy',1),gaze(.3,900)),BZ(1250,-.6,emo(.5,'joy',1),gaze(.3,900))])
# ---- L15 courtyard, cloud, glory
c=cu(15,'finished','cloud','glory')
SS(c,0,bg='camp',opt=CD,props=[TF(1180,.9,1),CY(1180,1.15,[[0,0],[c[1]-c[0]-.3,1]]),LB(c,0,'THEN MOSES SET UP THE COURTYARD',1.0)],actors=[MOn(520,.8,emo(.3,'resolve',1),gaze(.3,1180),y=915,s=1.1),OH(280,.8,emo(.4,'resolve',1),gaze(.3,1180))])
SS(c,1,bg='camp',opt=CD,props=[TF(1180,.9,1),CY(1180,1.15,1),LB(c,1,'THE WORK WAS FINISHED',1.3)],actors=[MOn(640,.6,emo(.3,'relief',1),gaze(.3,1180),y=915,s=1.1),BZ(380,.7,emo(.4,'relief',1),gaze(.3,1180)),OH(160,.8,emo(.5,'relief',1),gaze(.3,1180))])
SS(c,2,bg='camp',opt=CG,grade='glory',props=[TF(1180,.9,1),CY(1180,1.15,1),GC(1180,.95,[[0,0],[2.0,1]]),LB(c,2,'THE CLOUD COVERED THE TENT OF MEETING',0.88)],actors=[MOn(640,.6,emo(.3,'awe',1),gaze(.3,1180),y=915,s=1.1),BZ(380,.7,emo(.4,'awe',1),gaze(.3,1180)),OH(160,.8,emo(.5,'awe',1),gaze(.3,1180))])
SS(c,3,bg='camp',opt=CG,grade='glory',flash=[[0,0],[.12,.7],[.9,0]],beams=[beam(1180,.1,w=900,a=.5)],props=[TF(1180,.9,1),CY(1180,1.15,1),GC(1180,.95,1),LB(c,3,'THE GLORY OF THE LORD FILLED IT',1.0)],actors=[MOn(640,.6,emo(.3,'awe',1),gaze(.3,1180),gest(.6,'bowlow',2.0),y=915,s=1.1),BZ(380,.7,emo(.4,'awe',1),gaze(.3,1180)),OH(160,.8,emo(.5,'awe',1),gaze(.3,1180))])
# ---- L16 Moses cannot enter / cloud guides
c=cu(16,'because','whenever','when','by','night')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[TF(1180,.9,1),CY(1180,1.15,1),GC(1180,.95,1),LB(c,0,'MOSES COULD NOT GO IN',1.3)],actors=[MOn(700,.6,emo(.3,'awe',1),gaze(.3,1180),gest(.5,'shield',1.6),y=915,s=1.1)]+witness(MOn(700,.6),n=3,side=-1,off=330,gap=120,s0=.65,seed=10))
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1180,.9,1),CY(1180,1.15,1),GC(1180,.95,1),LB(c,1,'THE CLOUD RESTED ON IT',1.3)],actors=cro(100,800,n=8,rows=2,y0=850,s0=.68,face=.5,seed=17,react=(.4,'awe'),focus=1180))
SS(c,2,bg='camp',opt=CD,props=[TF(1180,.9,[[0,1],[1.4,.2]]),GC(1180,.95,[[0,1],[1.6,0]]),LB(c,2,'THE CLOUD LIFTED: THE PEOPLE MOVED ON',0.9)],actors=[walkA('hebWorker',200,1000,.8,c[3]-c[2]-.2,s=.85,y=900,face=.9),walkA('hebMother',50,860,1.0,c[3]-c[2]-.2,s=.85,y=915,face=.9),walkA('thinMan',-80,720,1.2,c[3]-c[2]-.2,s=.85,y=925,face=.9),walkA('childA',-180,640,1.4,c[3]-c[2]-.2,s=.65,y=930,face=.9)])
SS(c,3,bg='camp',opt=CD,props=[TF(1180,.9,1),GC(1180,.95,1),LB(c,3,'THE CLOUD STAYED: THEY STAYED',1.0)],actors=[P('hebWorker',380,face=.4,sit=[[0,1]],y=905,**merge(emo(.3,'relief',1),gaze(.3,1180))),P('hebMother',700,face=.4,sit=[[0,1]],y=915,s=.95,**merge(emo(.5,'relief',1),gaze(.3,1180))),P('thinMan',1000,face=.4,sit=[[0,1]],y=910,s=.9,**merge(emo(.4,'relief',1)))])
SS(c,4,bg='camp',opt=CD,props=[TF(1180,.9,1),CY(1180,1.15,1),GC(1180,.9,1),LB(c,4,'BY DAY: THE CLOUD',1.5)],actors=cro(100,900,n=8,rows=2,y0=850,s0=.68,face=.5,seed=18,focus=1180))
SS(c,5,bg='camp',opt=CN,grade='glory',props=[TF(1180,.9,1),CY(1180,1.15,1),PR('cpillar',1000,930,1.6,1),LB(c,5,'BY NIGHT: FIRE, FOR ALL ISRAEL TO SEE',0.88)],actors=cro(100,900,n=8,rows=2,y0=850,s0=.68,face=.5,seed=19,react=(.4,'hope'),focus=1180))
# ---- L17 callback
c=cu(17,'what')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[TF(1180,.9,1),GC(1180,.9,1)],actors=cro(150,900,n=7,rows=2,y0=850,s0=.7,face=.6,seed=20,react=(.4,'hope'),focus=1180))
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1180,.9,1),GC(1180,.9,1),LB(c,1,'WHAT DID GOD WANT MOST OF ALL?',1.0)],actors=[MOn(700,.7,emo(.3,'hope',1),gaze(.4,1180),y=915,s=1.1),BZ(430,.7,emo(.5,'hope',1),gaze(.4,1180))])
# ---- cards (lines 18..26)
JD={'bg':'camp','opt':CG,'props':[PR('tabframe',1350,900,1.0,1),PR('glorycloud',1350,900,.9,1)],'actors':[{'char':'hebWorker','seed':.2,'s':1.0,'y':925,'x':720,'face':.6,'smile':.6}]}
JW={'bg':'camp','opt':CD,'props':[PR('earrings',1350,940,1.4,1)],'actors':[{'char':'hebMother','seed':.3,'s':1.0,'y':925,'x':740,'face':.6,'smile':.7}]}
JT={'bg':'camp','opt':CD,'props':[PR('tabframe',1350,900,1.0,[[0,.5],[3,1]])],'actors':[{'char':'heavyMan','seed':.3,'s':1.0,'y':915,'x':520,'face':.7},{'char':'thinMan','seed':.5,'s':.95,'y':925,'x':860,'face':.6}]}
JQ={'bg':'camp','opt':CW,'actors':[{'char':'hebWorker','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'camp','opt':CG,'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[18],B[19],{'kind':'verse','ref':'EXODUS 40:34','text':'Then a cloud covered the tent of the congregation, and the glory of the LORD filled the tabernacle.'})
card(B[19],B[20],{'kind':'point','tag':'APPLICATION 1','head':'God wants to live with His people','sub':'The tabernacle stood in the middle of the camp. Jesus came to live among us, and His Spirit lives in everyone who believes.','under':JD})
card(B[20],B[21],{'kind':'point','tag':'APPLICATION 2','head':'God loves a willing heart','sub':'Give Him your time, your skills, or your money, gladly, and He will use it.','under':JW})
card(B[21],B[22],{'kind':'point','tag':'APPLICATION 3','head':'God\'s people work together','sub':'Everyone had a part. You have a part in God\'s house too.','under':JT})
card(B[22],B[23],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What gift can you give to God this week?','under':JQ})
card(B[23],B[24],{'kind':'point','head':'You are loved,\nand God is near to you.\nHe wants to live\nwith you.','under':JN})
card(B[24],B[25],{'kind':'prayer'})
card(B[25],B[26],{'kind':'preview','day':'DAY 26','gen':'LEVITICUS 1–7','sub':'God teaches Israel how to come near to Him, through the offerings.'})
card(B[26],B[27],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day25.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day25.json','w'))
print(len(SC),'scenes; dur',DUR)
