# ===================== DAY 24 body (Exodus 32-34: the golden calf) =====================
def la(t0,t1,f=.4):
    f=min(f,max(.08,(t1-t0)/3.2));return [[0,0],[round(t0,3),0],[round(t0+f,3),1],[round(t1-f,3),1],[round(t1,3),0]]
def LB(c,k,text,s=1.3,y=170):
    d=c[k+1]-c[k];return lab(960,y,s,text,la(.3,d-.2))
SD={'sky':'day','sx':420}
SDW={'sky':'dawn','sx':1700,'sy':520}
SN={'sky':'night','fire':1,'sx':1500}
SF={'sky':'harsh','fire':1}
SSU={'sky':'sunset','sx':1000,'sy':520}
NG={'sky':'night','sx':1500}
TAB=lambda x=1250,a=1,s=1.4,y=930:{'t':'tablets','x':x,'y':y,'s':s,'a':a}
CALF=lambda x=960,s=1.2,g=1,y=930:{'t':'calf','x':x,'y':y,'s':s,'g':g}
EAR=lambda x=960,s=1.4,g=1:{'t':'earrings','x':x,'y':940,'s':s,'g':g}
BRK=lambda x=960,s=1.4,g=1:{'t':'brokentab','x':x,'y':940,'s':s,'g':g}
CLEFT=lambda x=900,s=1.1,g=1:{'t':'cleft','x':x,'y':935,'s':s,'g':g}
PWD=lambda x=960,s=1.6,g=1:{'t':'powder','x':x,'y':940,'s':s,'g':g}
def MO(x=700,face=.6,*ds,s=1.0,y=Y,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('mosesOld',x,s=s,y=y,face=face,**hold_rod(d))
def MOn(x=700,face=.6,*ds,s=1.0,y=Y,**k):  # Moses without rod (hands free for gestures)
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('mosesOld',x,s=s,y=y,face=face,**d)
def AAr(x=700,face=.7,*ds,s=1.0,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('aaron',x,s=s,face=face,**d)
def JO(x,face=.6,*ds,s=.95,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);return P('servant2',x,s=s,face=face,**d)
def TK(c,k,line,w0,w1,nth=0):  # scene-local talk interval from words
    return [[round(at(line,w0)-c[k],3),round(at(line,w1,nth)+.25-c[k],3)]]
def cro(x0,x1,n=10,rows=3,y0=830,s0=.62,face=.5,seed=3,**k):return crowdx(A,x0,x1,n=n,rows=rows,y0=y0,s0=s0,face=face,seed=seed,**k)
CAMPD={'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000}
CAMPS={'sky':'sunset','sx':1000,'sy':520,'oakx':-3000,'tentx':-3000}
CAMPG={'sky':'gold','sx':1500,'oakx':-3000,'tentx':-3000}
CAMPN={'sky':'night','sx':1500,'oakx':-3000,'tentx':-3000,'fire':1}
CAMPW={'sky':'dawn','sx':1700,'sy':520,'oakx':-3000,'tentx':-3000}
TENT={'sky':'day','sx':1500,'oakx':-3000,'tentx':1300}
# ---- L0 hook
c=cu(0,'israel')
SS(c,0,bg='camp',opt=CAMPD,props=[LB(c,0,'FORTY DAYS OF SILENCE',1.4)],actors=cro(200,1700,n=9,rows=2,y0=850,s0=.62,face=.3,seed=5,mood=[[0,'worry']],focus=1500,gaze=[[.2,'up']]) if False else cro(200,1700,n=9,rows=2,y0=850,s0=.62,face=.3,seed=5,focus=1500))
SS(c,1,bg='camp',opt=CAMPG,grade='glory',props=[CALF(960,1.2,[[0,0],[1.2,1]]),LB(c,1,'A CALF OF GOLD',1.6)],actors=[])
# ---- L1
c=cu(1,'moses')
SS(c,0,bg='camp',opt=CAMPS,props=[LB(c,0,'HOW COULD THEY FORGET SO FAST?',0.95),CALF(1380,.8,1,y=900)],actors=cro(150,1000,n=8,rows=2,y0=850,s0=.64,face=.6,seed=7,react=(.4,'shame'),focus=1380))
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[LB(c,1,'HOW DID MOSES BRING THEM BACK?',1.2)],actors=[MO(640,.7,emo(.2,'resolve',1),gaze(.3,'up'))])
card(B[2],B[3],{'kind':'title','day':'DAY 24','sub':'EXODUS 32–34  ·  THE GOLDEN CALF'})
# ---- L3 recap
c=cu(3,'now','people')
SS(c,0,bg='temple',opt={},grade='glory',props=[{'t':'ephod','x':1250,'y':960,'s':1.2},LB(c,0,'THE PRIESTS AND THEIR CLOTHES',1.0)],actors=[AAr(620,.6,emo(.2,'awe',1))])
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[LB(c,1,'MOSES: STILL ON MOUNT SINAI',1.05),TAB(1180,1,1.3)],actors=[MO(600,.7,emo(.2,'awe',1),gaze(.3,1180))])
SS(c,2,bg='camp',opt=CAMPD,props=[LB(c,2,'THE PEOPLE WAIT BELOW',1.4)],actors=cro(250,1650,n=10,rows=3,y0=830,s0=.62,face=.3,seed=9,focus=1500))
# ---- L4 forty days, make us gods
c=cu(4,'moses','gathered','make','we')
SS(c,0,bg='camp',opt=CAMPD,props=[LB(c,0,'40 DAYS',2.0,y=190)],actors=cro(200,1700,n=9,rows=2,y0=850,s0=.64,face=.3,seed=12,react=(.6,'weary'),focus=1500))
SS(c,1,bg='sinai',opt=dict(SN,sx=1500),props=[LB(c,1,'MOSES DID NOT COME DOWN',1.25)],actors=[])
SS(c,2,bg='camp',opt=CAMPD,props=[LB(c,2,'THE PEOPLE GATHERED AROUND AARON',0.9)],actors=cro(150,780,n=7,rows=2,y0=860,s0=.7,face=.7,seed=13,focus=1100)+cro(1380,1760,n=3,rows=1,y0=870,s0=.72,face=-.7,seed=14,focus=1100)+[AAr(1080,.9,emo(.3,'worry',1),gaze(.3,500))])
SS(c,3,bg='camp',opt=CAMPD,props=[LB(c,3,'"MAKE US GODS!"',1.8)],actors=cro(150,800,n=8,rows=2,y0=860,s0=.7,face=.7,seed=15,react=(.2,'plead'),hands_up=.8,focus=1100)+[AAr(1100,.9,emo(.2,'fear',1),gest(.6,'recoil',1.2))])
SS(c,4,bg='camp',opt=CAMPD,props=[LB(c,4,'WE DO NOT KNOW WHAT HAPPENED TO MOSES',0.78)],actors=cro(200,1100,n=8,rows=2,y0=850,s0=.68,face=.4,seed=16,react=(.3,'worry'),focus=1500)+[AAr(1350,-.5,emo(.3,'worry',1),gest(.8,'shrug',1.2))])
# ---- L5 earrings -> calf
c=cu(5,'take','they','melted','shaped')
SS(c,0,bg='camp',opt=CAMPD,props=[LB(c,0,'AARON SAID: BRING YOUR GOLD',1.2)],actors=cro(150,850,n=6,rows=2,y0=860,s0=.7,face=.7,seed=17,focus=1200)+[AAr(1180,.9,emo(.3,'resolve',1),gest(.6,'beckon',1.6),talk=TK(c,0,5,'so','me'))])
SS(c,1,bg='camp',opt=CAMPD,props=[EAR(1250,1.5,.6),LB(c,1,'GOLD EARRINGS',1.6)],actors=[P('hebMother',640,s=1.0,face=.6,**merge(emo(.3,'worry',1),gest(.6,'give',1.4))) if False else P('hebMother',640,s=1.0,face=.6,**merge(emo(.3,'worry',1),gest(.6,'reach',1.4)))])
SS(c,2,bg='camp',opt=CAMPD,props=[EAR(1250,1.6,[[0,.2],[1.6,1]]),LB(c,2,'THEY GAVE THEIR GOLD',1.4)],actors=[P('hebWorker',600,face=.6,**merge(emo(.3,'worry',1),gest(.5,'reach',1.4))),P('thinMan',860,face=.6,y=880,s=.9,**merge(emo(.5,'worry',1),gest(.9,'reach',1.4)))])
SS(c,3,bg='camp',opt=CAMPN,grade='glory',props=[{'t':'flame','x':1150,'y':930,'s':1.9,'fire':1},{'t':'pot','x':1150,'y':880,'s':1.2},LB(c,3,'MELTED IN THE FIRE',1.5)],actors=[AAr(700,.6,emo(.3,'resolve',1),gaze(.4,1150))])
SS(c,4,bg='camp',opt=CAMPG,grade='glory',props=[CALF(1150,1.1,[[0,0],[1.4,1]]),LB(c,4,'A GOLDEN CALF',1.6)],actors=[AAr(620,.6,emo(.3,'awe',1),gaze(.4,1150),gest(.8,'present',1.6))])
# ---- L6 these are your gods
c=cu(6,'aaron','next','rose')
SS(c,0,bg='camp',opt=CAMPG,grade='joy',props=[CALF(1250,1.0,1),LB(c,0,'"THESE ARE YOUR GODS!"',1.5)],actors=cro(100,1000,n=9,rows=3,y0=830,s0=.62,face=.6,seed=21,react=(.2,'joy'),hands_up=.6,grp={'k':'cheer','t0':.8,'t1':8,'amp':.5,'period':.9},focus=1250))
SS(c,1,bg='camp',opt=CAMPG,props=[CALF(1100,1.0,1),{'t':'altar','x':700,'y':930,'s':1.4,'fire':1},LB(c,1,'AARON BUILT AN ALTAR',1.3)],actors=[AAr(480,.6,emo(.3,'worry',1))])
SS(c,2,bg='camp',opt=CAMPS,grade='joy',props=[CALF(1450,.9,1,y=900),LB(c,2,'THEY ATE AND DRANK',1.5)],actors=[P('hebWorker',420,face=.4,sit=[[0,1]],**merge(emo(.3,'joy',1))),P('thinMan',760,face=.4,sit=[[0,1]],y=900,s=.9,**merge(emo(.5,'joy',1))),P('heavyMan',1050,face=.4,sit=[[0,1]],y=915,**merge(emo(.4,'joy',1)))])
SS(c,3,bg='camp',opt=CAMPS,grade='joy',props=[CALF(960,1.0,1),LB(c,3,'AND ROSE UP TO DANCE',1.5)],actors=cro(100,860,n=7,rows=2,y0=850,s0=.7,face=.6,seed=22,react=(.2,'joy'),grp={'k':'cheer','t0':.2,'t1':9,'amp':.6,'period':.8})+cro(1060,1820,n=7,rows=2,y0=850,s0=.7,face=-.6,seed=23,react=(.2,'joy'),grp={'k':'wave','t0':.4,'t1':9,'amp':.5,'period':1.1}))
# ---- L7 God sees
c=cu(7,'he','begged','held')
SS(c,0,bg='sinai',opt=SN,grade='glory',beams=[beam(900,.2,w=700,a=.5)],props=[LB(c,0,'GOD SAW IT FROM THE MOUNTAIN',1.05)],actors=[MO(640,.7,emo(.2,'shock',1),gaze(.3,1500))])
SS(c,1,bg='sinai',opt=SN,grade='glory',beams=[beam(1250,.2,w=700,a=.55)],props=[LB(c,1,'GO DOWN. THEY HAVE TURNED AWAY.',0.9)],actors=[MO(640,.7,emo(.2,'worry',1),gaze(.3,1250),gest(.9,'handsup',1.6))])
SS(c,2,bg='sinai',opt=SN,grade='glory',props=[LB(c,2,'REMEMBER YOUR PROMISE!',1.35)],actors=[MOn(700,.6,emo(.2,'plead',1),gaze(.3,'up'),gest(.5,'plead',2.4),talk=TK(c,2,7,'begged','israel'))])
SS(c,3,bg='sinai',opt=SN,grade='glory',beams=[beam(960,.2,w=900,a=.35)],props=[LB(c,3,'GOD HELD BACK HIS ANGER',1.35)],actors=[MO(700,.6,emo(.2,'relief',1),gaze(.3,'up'))])
# ---- L8 Moses descends
c=cu(8,'carrying','as','saw')
SS(c,0,bg='sinai',opt=SD,props=[LB(c,0,'MOSES WENT DOWN THE MOUNTAIN',1.05)],actors=[walkA('mosesOld',1500,900,.2,c[1]-c[0],s=.9,y=900,face=-.9,hold='rod')])
x0=-c[0]
SS(c,1,bg='sinai',opt=SD,props=[TAB(600,1,.8,y=770),LB(c,1,'TWO STONE TABLETS',1.35)],actors=[MOn(760,-.5,emo(.3,'awe',1),y=900,s=.95),JO(1000,-.5,emo(.5,'awe',1),y=905)])
SS(c,2,bg='camp',opt=CAMPS,props=[LB(c,2,'HE HEARD THE SINGING',1.4)],actors=[MOn(1500,-.5,emo(.3,'worry',1),gaze(.3,200),y=905,s=1.0,tilt=[[0,0],[.4,.06]]),JO(1700,-.5,emo(.5,'worry',1),y=915)])
SS(c,3,bg='camp',opt=CAMPS,props=[CALF(700,.8,1,y=880),LB(c,3,'DANCING AROUND THE CALF',1.3)],actors=cro(100,1100,n=9,rows=3,y0=830,s0=.52,face=.5,seed=24,react=(.2,'joy'),grp={'k':'cheer','t0':.2,'t1':8,'amp':.5,'period':.8})+[MOn(1560,-.6,emo(.3,'shock',1),gaze(.3,700),y=915,s=1.0)])
# ---- L9 tablets broken
c=cu(9,'he','and')
SS(c,0,bg='camp',opt=CAMPS,props=[TAB(1180,1,1.0,y=700),LB(c,0,'MOSES WAS FILLED WITH ANGER',1.2)],actors=[MOn(860,.6,emo(.2,'anger',1),gaze(.3,'cam'),gest(.5,'fistup',1.6),y=915,s=1.15)])
SS(c,1,bg='camp',opt=CAMPS,props=[{'t':'tablets','x':1100,'y':[[0,520],[.3,520],[.75,935]],'s':1.0,'a':1},LB(c,1,'HE THREW THE TABLETS DOWN',1.25)],actors=[MOn(800,.6,emo(.1,'anger',1),gest(.15,'chop',1.0),y=915,s=1.15)])
SS(c,2,bg='camp',opt=CAMPS,flash=[[0,0],[.08,.6],[.45,0]],props=[BRK(1050,1.5),LB(c,2,'THEY BROKE INTO PIECES',1.4)],actors=[MOn(660,.6,emo(.1,'shock',1),y=915,s=1.15),JO(1500,-.6,emo(.2,'shock',1),y=915)])
# ---- L10 calf destroyed, Aaron's excuse
c=cu(10,'burned','ground','scattered','then','threw')
SS(c,0,bg='camp',opt=CAMPS,props=[CALF(1200,1.0,1),LB(c,0,'HE TOOK THE CALF',1.5)],actors=[MOn(700,.7,emo(.2,'anger',1),gaze(.3,1200),gest(.6,'point',1.4),y=915,s=1.1)])
SS(c,1,bg='camp',opt=CAMPN,grade='glory',props=[{'t':'flame','x':1150,'y':930,'s':2.2,'fire':1},CALF(1150,.8,[[0,1],[2,.2]]),LB(c,1,'BURNED IT',1.7)],actors=[MOn(640,.6,emo(.2,'anger',1),gaze(.3,1150),y=915,s=1.1)])
SS(c,2,bg='camp',opt=CAMPD,props=[PWD(1150,1.7),LB(c,2,'GROUND IT TO POWDER',1.4)],actors=[MOn(640,.6,emo(.2,'anger',1),gaze(.3,1150),gest(.6,'rub',1.6),y=915,s=1.1)])
SS(c,3,bg='nile',opt={'sky':'day'},props=[LB(c,3,'SCATTERED IT ON THE WATER',1.15),PWD(900,1.2,[[0,.3],[2,1]])],actors=[MOn(520,.6,emo(.2,'anger',1),gest(.5,'sweep',1.6),y=915,s=1.1)])
SS(c,4,bg='camp',opt=CAMPS,props=[LB(c,4,'"WHAT DID THESE PEOPLE DO TO YOU?"',0.9)],actors=[MOn(640,.7,emo(.2,'anger',1),gaze(.3,'Aaron'),gest(.5,'point',1.6),y=915,s=1.1,talk=TK(c,4,10,'then','you')),AAr(1100,-.7,emo(.3,'fear',1),gaze(.3,'down'))])
SS(c,5,bg='camp',opt=CAMPS,props=[LB(c,5,'"OUT CAME THIS CALF!"',1.4)],actors=[MOn(640,.7,emo(.2,'anger',1),y=915,s=1.1),AAr(1100,-.7,emo(.2,'shame',1),gest(.4,'shrug',1.4),talk=TK(c,5,10,'threw','calf'))])
# ---- L11 who is on the Lord's side
c=cu(11,'who','come','that','sin')
SS(c,0,bg='camp',opt=CAMPS,props=[LB(c,0,'AT THE GATE OF THE CAMP',1.15)],actors=cro(100,700,n=6,rows=2,y0=860,s0=.7,face=.5,seed=26,react=(.3,'worry'))+[MOn(1100,-.2,emo(.3,'resolve',1),y=915,s=1.15)])
SS(c,1,bg='camp',opt=CAMPS,props=[LB(c,1,'"WHO IS ON THE LORD\'S SIDE?"',1.05)],actors=cro(100,700,n=6,rows=2,y0=860,s0=.7,face=.5,seed=27,react=(.4,'worry'))+[MOn(1100,-.2,emo(.2,'resolve',1),gest(.4,'fistup',2.0),y=915,s=1.15,talk=TK(c,1,11,'who','side'))])
SS(c,2,bg='camp',opt=CAMPS,props=[LB(c,2,'THE SONS OF LEVI CAME',1.35)],actors=[MOn(1160,-.3,emo(.3,'resolve',1),gest(.5,'welcome',1.8),y=915,s=1.1),walkA('heavyMan',300,900,.3,3.0,s=.95,face=.9),walkA('servant',180,820,.5,3.2,s=.9,y=905,face=.9),walkA('thinMan',60,740,.7,3.4,s=.9,y=915,face=.9)])
SS(c,3,bg='camp',opt=CAMPN,grade='sad',props=[LB(c,3,'THAT DAY, ABOUT 3,000 FELL',1.3)],actors=[P('hebMother',600,face=.5,sit=[[0,1]],**merge(emo(.2,'grief',1))),P('hebWorker',960,face=.4,sit=[[0,1]],y=900,**merge(emo(.4,'grief',1))),P('elderBent',1300,face=-.4,sit=[[0,1]],y=915,**merge(emo(.3,'grief',1)))])
SS(c,4,bg='camp',opt=CAMPN,grade='sad',props=[LB(c,4,'SIN ALWAYS HAS A REAL COST',1.35)],actors=[MOn(900,.4,emo(.3,'grief',1),gaze(.4,'down'),y=915,s=1.15)])
# ---- L12 Moses intercedes
c=cu(12,'you','now','prayed')
SS(c,0,bg='camp',opt=CAMPW,props=[LB(c,0,'THE NEXT DAY',1.7)],actors=cro(150,900,n=8,rows=2,y0=850,s0=.68,face=.6,seed=28,react=(.3,'shame'),focus=1200)+[MOn(1250,-.4,emo(.3,'resolve',1),y=915,s=1.1)])
SS(c,1,bg='camp',opt=CAMPW,props=[LB(c,1,'"YOU HAVE SINNED A GREAT SIN"',1.05)],actors=cro(150,900,n=8,rows=2,y0=850,s0=.68,face=.6,seed=29,react=(.2,'shame'),focus=1200)+[MOn(1250,-.4,emo(.2,'worry',1),gest(.4,'open2',2.0),y=915,s=1.1,talk=TK(c,1,12,'you','sin'))])
SS(c,2,bg='sinai',opt=SDW,props=[LB(c,2,'"NOW I WILL GO UP TO THE LORD"',1.0)],actors=[walkA('mosesOld',400,1250,.3,c[3]-c[2]-.2,s=.9,y=905,face=.9,hold='rod')])
SS(c,3,bg='sinai',opt=SN,grade='glory',beams=[beam(900,.2,w=800,a=.4)],props=[LB(c,3,'"LORD, PLEASE FORGIVE THEIR SIN"',1.0)],actors=[MOn(800,.5,emo(.2,'plead',1),gaze(.3,'up'),gest(.5,'plead',2.4),talk=TK(c,3,12,'lord','sin',1))])
# ---- L13 tent of meeting
c=cu(13,'but','mourned','moses','when','face')
SS(c,0,bg='sinai',opt=SN,grade='glory',props=[LB(c,0,'"GO ON TO THE LAND..."',1.4)],actors=[MO(700,.6,emo(.2,'awe',1),gaze(.3,'up'))])
SS(c,1,bg='sinai',opt=SN,grade='sad',props=[LB(c,1,'"BUT I WILL NOT GO WITH YOU"',1.0)],actors=[MO(700,.6,emo(.2,'grief',1),gaze(.3,'down'))])
SS(c,2,bg='camp',opt=CAMPS,grade='sad',props=[EAR(1400,1.2,1),LB(c,2,'THE PEOPLE MOURNED',1.4)],actors=cro(150,1100,n=9,rows=2,y0=850,s0=.68,face=.5,seed=30,react=(.2,'grief'),grp={'k':'bow','t0':.4,'t1':7,'amp':.5,'period':3.5}))
SS(c,3,bg='camp',opt=TENT,props=[LB(c,3,'THE TENT OF MEETING',1.5)],actors=[MOn(800,.9,emo(.3,'resolve',1),y=915,s=1.05)])
SS(c,4,bg='camp',opt=TENT,props=[{'t':'cpillar','x':1300,'y':930,'s':1.4,'g':[[0,0],[1.5,1]]},LB(c,4,'THE PILLAR OF CLOUD CAME DOWN',0.95)],actors=[MOn(900,.9,emo(.3,'awe',1),gaze(.3,1300),y=915,s=1.05)])
SS(c,5,bg='camp',opt=TENT,grade='glory',props=[{'t':'cpillar','x':1300,'y':930,'s':1.4,'g':1},LB(c,5,'FACE TO FACE, AS WITH A FRIEND',0.95)],actors=[MOn(940,.9,emo(.3,'love',1),gaze(.3,1300),gest(.7,'open2',2.0),y=915,s=1.1)])
# ---- L14 presence
c=cu(14,'and')
SS(c,0,bg='camp',opt=TENT,props=[{'t':'cpillar','x':1300,'y':930,'s':1.3,'g':1},LB(c,0,'"DO NOT SEND US UP WITHOUT YOU"',0.9)],actors=[MOn(930,.9,emo(.2,'plead',1),gaze(.3,1300),gest(.4,'plead',2.4),y=915,s=1.1,talk=TK(c,0,14,'if','here'))])
SS(c,1,bg='camp',opt=TENT,grade='glory',beams=[beam(1300,.2,w=800,a=.4)],props=[{'t':'cpillar','x':1300,'y':930,'s':1.4,'g':1},LB(c,1,'"MY PRESENCE WILL GO WITH YOU"',0.95)],actors=[MOn(930,.9,emo(.2,'relief',1),gaze(.3,1300),y=915,s=1.1)])
# ---- L15 cleft
c=cu(15,'god','while')
SS(c,0,bg='sinai',opt=SN,grade='glory',props=[LB(c,0,'"PLEASE, SHOW ME YOUR GLORY"',1.05)],actors=[MOn(700,.6,emo(.2,'plead',1),gaze(.3,'up'),gest(.5,'open2',2.2),talk=TK(c,0,15,'please','glory'))])
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[CLEFT(1100,1.0,.5),LB(c,1,'GOD PUT MOSES IN A CLEFT OF THE ROCK',0.85)],actors=[walkA('mosesOld',400,1010,.2,2.4,s=.8,y=962,face=.9)])
SS(c,2,bg='sinai',opt=SN,grade='glory',flash=[[0,0],[.1,.4],[1.2,0]],beams=[beam(1100,.2,w=900,a=.6)],props=[CLEFT(1100,1.0,1),LB(c,2,'HIS GLORY PASSED BY',1.5)],actors=[MOn(1010,.1,emo(.2,'awe',1),gest(.6,'facehands',2.0),y=962,s=.8)])
# ---- L16 new tablets
c=cu(16,'early')
SS(c,0,bg='sinai',opt=SD,props=[{'t':'rock','x':1100,'y':930,'s':1.6},TAB(1100,.35,1.0,y=780),LB(c,0,'TWO NEW TABLETS OF STONE',1.1)],actors=[MOn(700,.6,emo(.2,'resolve',1),gaze(.3,1100),gest(.6,'pointdown',1.6),y=915,s=1.05)])
SS(c,1,bg='sinai',opt=SDW,props=[LB(c,1,'EARLY IN THE MORNING',1.5),TAB(1000,1,.9,y=900)],actors=[walkA('mosesOld',300,1000,.2,c[2]-c[1]-.2,s=.9,y=905,face=.9)])
# ---- L17 the Lord passed by
c=cu(17,'compassionate','slow','moses')
SS(c,0,bg='sinai',opt=SN,grade='glory',beams=[beam(1200,.2,w=900,a=.6),beam(700,.4,w=500,a=.4)],props=[LB(c,0,'THE LORD PASSED IN FRONT OF HIM',1.0)],actors=[MOn(620,.6,emo(.2,'awe',1),gaze(.3,1200),y=915,s=1.05)])
SS(c,1,bg='sinai',opt=SN,grade='glory',beams=[beam(1200,.2,w=900,a=.6)],props=[LB(c,1,'COMPASSIONATE · GRACIOUS',1.4)],actors=[MOn(620,.6,emo(.2,'awe',1),gaze(.3,'up'),gest(.5,'palmsdown',1.6),y=915,s=1.05)])
SS(c,2,bg='sinai',opt=SN,grade='glory',beams=[beam(1200,.2,w=900,a=.6)],props=[{'t':'heart','x':1250,'y':760,'s':1.5},LB(c,2,'SLOW TO ANGER · RICH IN LOVE',1.25)],actors=[MOn(620,.6,emo(.2,'relief',1),gaze(.3,1250),y=915,s=1.05)])
SS(c,3,bg='sinai',opt=SN,grade='glory',props=[LB(c,3,'MOSES BOWED AND WORSHIPED',1.35)],actors=[MOn(800,.5,emo(.2,'love',1),gest(.4,'bowlow',2.4),y=915,s=1.1)])
# ---- L18 shining face
c=cu(18,'moses','when',('covered',.3))
SS(c,0,bg='sinai',opt=SN,grade='glory',props=[LB(c,0,'GOD MADE HIS PROMISE AGAIN',1.1),TAB(1250,1,1.2)],actors=[MO(660,.7,emo(.2,'hope',1),gaze(.3,1250))])
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[LB(c,1,'40 DAYS WITH GOD',1.7),TAB(1000,1,1.0,y=900)],actors=[MOn(600,.7,emo(.2,'awe',1),gaze(.3,1000),gest(.6,'writehand',1.6) if False else gest(.6,'beat1',1.6),y=915,s=1.05)])
SS(c,2,bg='camp',opt=CAMPD,beams=[beam(1250,.2,w=420,a=.7)],props=[LB(c,2,'HIS FACE WAS SHINING!',1.25)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.7,face=.6,seed=31,react=(.4,'fear'),focus=1250)+[MOn(1250,-.4,emo(.3,'awe',1),y=915,s=1.15)])
SS(c,3,bg='camp',opt=CAMPD,props=[{'t':'veil','x':1500,'y':940,'s':1.0},LB(c,3,'SO MOSES COVERED HIS FACE WITH A VEIL',0.8)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.7,face=.6,seed=32,react=(.3,'relief'),focus=1250)+[MOn(1200,-.5,emo(.2,'worry',1),gaze(.4,1500),gest(.8,'reach',1.6),y=915,s=1.15)])
# ---- L19 callback
c=cu(19,'what')
SS(c,0,bg='camp',opt=CAMPG,grade='glory',props=[CALF(1250,.9,1)],actors=[P('hebWorker',640,face=.6,**merge(emo(.2,'worry',1),gaze(.3,1250)))])
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[LB(c,1,'WHEN GOD SEEMS SILENT?',1.5)],actors=[MO(700,.6,emo(.2,'hope',1),gaze(.3,'up'))])
# ---- cards (lines 20..28)
JD={'bg':'camp','opt':CAMPD,'props':[{'t':'calf','x':1300,'y':930,'s':.8,'g':1}],'actors':[{'char':'hebWorker','seed':.2,'s':1.0,'y':925,'x':720,'face':.6,'emo':[[.3,'worry',1]]}]}
JM={'bg':'sinai','opt':SN,'actors':[{'char':'mosesOld','seed':.3,'s':1.0,'y':925,'x':800,'face':.6,'hold':'rod','emo':[[.3,'plead',1]],'gaze':[[.3,'up']]}]}
JH={'bg':'sinai','opt':SN,'props':[{'t':'heart','x':1350,'y':760,'s':1.3}],'actors':[{'char':'mosesOld','seed':.2,'s':1.0,'y':925,'x':780,'face':.6,'hold':'rod','smile':.6}]}
JQ={'bg':'camp','opt':CAMPW,'actors':[{'char':'hebWorker','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'camp','opt':CAMPG,'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[20],B[21],{'kind':'verse','ref':'EXODUS 34:6','text':'And the LORD passed by before him, and proclaimed, The LORD, The LORD God, merciful and gracious, longsuffering, and abundant in goodness and truth.'})
card(B[21],B[22],{'kind':'point','tag':'APPLICATION 1','head':'Don\'t let waiting turn into worship','sub':'When God seems silent, we want to build our own gods. Wait for the Lord. He is never late.','under':JD})
card(B[22],B[23],{'kind':'point','tag':'APPLICATION 2','head':'Pray for other people','sub':'Moses stood in the gap for Israel, and God listened. Jesus always lives to pray for us.','under':JM})
card(B[23],B[24],{'kind':'point','tag':'APPLICATION 3','head':'God is slow to anger and quick to forgive','sub':'If you have failed, come back to Him. His mercy is bigger than your mistake.','under':JH})
card(B[24],B[25],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What do you trust more than God?','under':JQ})
card(B[25],B[26],{'kind':'point','head':'You are loved,\nand you are never\ntoo far gone.\nHe welcomes you back.','under':JN})
card(B[26],B[27],{'kind':'prayer'})
card(B[27],B[28],{'kind':'preview','day':'DAY 25','gen':'EXODUS 35–40','sub':'Israel builds the tabernacle, and the glory of the Lord fills it.'})
card(B[28],B[29],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day24.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day24.json','w'))
print(len(SC),'scenes; dur',DUR)
