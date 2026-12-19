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
# ---- L0 hook
c=cu(0,'israel')
SS(c,0,bg='camp',opt=CD,props=[TF(1450,.8,1),CY(1450,.9,1),LB(c,0,'HOW CAN WE COME CLOSE TO GOD AGAIN?',0.95)],actors=[W('heavyMan',560,.6,emo(.3,'shame',1),gaze(.3,1450)),W('hebMother',330,.6,emo(.4,'worry',1),gaze(.3,'heavyMan'),s=.9)])
SS(c,1,bg='camp',opt=CG,grade='glory',props=[AL(1250,1.5),TF(1600,.7,1),LB(c,1,'GOD GAVE THEM A WAY BACK',1.3)],actors=[W('heavyMan',520,.7,emo(.3,'hope',1),gaze(.3,1250)),W('hebMother',280,.7,emo(.5,'hope',1),gaze(.3,1250),s=.9)])
# ---- L1
c=cu(1,'and')
SS(c,0,bg='camp',opt=CD,props=[AL(1300,1.4),LAMB(850,1.0),LB(c,0,'WHY DID GOD ASK FOR OFFERINGS?',1.1)],actors=[W('hebWorker',560,.5,emo(.3,'worry',1),gaze(.3,1300),**{'id':'ow1'}),AAr(1650,-.6,emo(.4,'resolve',1),gaze(.3,850),s=1.0)])
SS(c,1,bg='camp',opt=CD,props=[LB(c,1,'WHAT DID THEY TEACH ABOUT HIM?',1.1)],actors=[MOn(1300,-.4,emo(.2,'resolve',1),gest(.5,'open2',2.0),y=915,s=1.15)]+witness(MOn(1300,-.4),n=4,side=-1,off=420,gap=130,s0=.66,seed=21))
card(B[2],B[3],{'kind':'title','day':'DAY 26','sub':'LEVITICUS 1–7  ·  THE OFFERINGS'})
# ---- L3 recap
c=cu(3,'moses','now')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[TF(1200,.95,1),CY(1200,1.2,1),GC(1200,1.0,1),LB(c,0,'THE TABERNACLE WAS FINISHED',1.1)],actors=cro(150,700,n=6,rows=2,y0=860,s0=.7,face=.6,seed=22,react=(.4,'awe'),focus=1200))
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1200,.95,1),CY(1200,1.2,1),GC(1200,1.0,1),LB(c,1,'MOSES COULD NOT GO IN',1.3)],actors=[MOn(640,.6,emo(.3,'awe',1),gaze(.3,1200),gest(.5,'shield',1.6),y=915,s=1.1),AAr(380,.6,emo(.4,'awe',1),gaze(.3,1200),s=.95)])
SS(c,2,bg='camp',opt=CG,grade='glory',beams=[beam(700,.2,w=500,a=.45)],props=[TF(1300,.85,1),LB(c,2,'THE LORD CALLED TO MOSES',1.3)],actors=[MOn(700,.5,emo(.3,'awe',1),gaze(.3,'up'),y=915,s=1.15),AAr(430,.6,emo(.5,'awe',1),gaze(.3,700),s=.95)])
# ---- L4 burnt offering
c=cu(4,'first','male')
SS(c,0,bg='camp',opt=CD,props=[LB(c,0,'"BRING AN OFFERING TO THE LORD"',1.0)],actors=cro(100,900,n=9,rows=3,y0=830,s0=.64,face=.6,seed=23,focus=1400)+[MOn(1400,-.4,emo(.2,'resolve',1),gest(.4,'welcome',1.8),y=915,s=1.15,talk=TKs(4,'when','flock'))])
SS(c,1,bg='camp',opt=CD,props=[AL(1250,1.5),LB(c,1,'THE BURNT OFFERING',1.5)],actors=[AAr(1000,.4,emo(.3,'resolve',1),gaze(.3,1250),s=1.0),W('hebWorker',560,.5,emo(.4,'hope',1),gaze(.3,1250))])
SS(c,2,bg='camp',opt=CD,props=[LAMB(900,1.25),LB(c,2,'A PERFECT ANIMAL, WITHOUT FAULT',1.0)],actors=[W('thinMan',560,.6,emo(.3,'resolve',1),gaze(.3,900),s=.95),AAr(1300,-.6,emo(.4,'resolve',1),gaze(.3,900),gest(.7,'point',1.4),s=1.0)])
# ---- L5 hand on head, smoke
c=cu(5,'accepted','whole','smoke')
SS(c,0,bg='camp',opt=CD,props=[LAMB(640,1.25),LB(c,0,'HE LAID HIS HAND ON ITS HEAD',1.1)],actors=[W('thinMan',840,-.6,emo(.2,'reverence',1),gaze(.3,'down'),s=.95,do=[[.9,'touch',3.9,{'px':730,'py':764}]]),AAr(1300,-.6,emo(.4,'compassion',1),gaze(.3,'thinMan'),s=1.0)])
SS(c,1,bg='camp',opt=CG,grade='joy',props=[LAMB(640,1.25),LB(c,1,'ACCEPTED, TO MAKE PEACE WITH GOD',1.0)],actors=[W('thinMan',840,-.6,emo(.2,'gratitude',1),gaze(.3,'down'),s=.95,do=[[0,'touch',1.2,{'px':730,'py':764}]]),AAr(1300,-.6,emo(.4,'quietjoy',1),gaze(.3,'thinMan'),s=1.0)])
SS(c,2,bg='camp',opt=CD,props=[AL(1200,1.6),LB(c,2,'THE WHOLE OFFERING GIVEN TO THE LORD',0.9)],actors=[AAr(880,.6,emo(.3,'awe',1),gaze(.3,1200),gest(.6,'open2',2.0),s=1.0),W('thinMan',520,.6,emo(.4,'awe',1),gaze(.3,1200))])
SS(c,3,bg='camp',opt=CG,grade='glory',props=[AL(1200,1.6),LB(c,3,'THE SMOKE ROSE, A SWEET SMELL TO THE LORD',0.85)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.68,face=.6,seed=24,react=(.4,'awe'),focus=1200)+[AAr(900,.6,emo(.3,'awe',1),gaze(.3,'up'),s=1.0)])
# ---- L6 the poor
c=cu(6,'if','two','god')
SS(c,0,bg='camp',opt=CD,props=[AL(1400,1.3),LB(c,0,'THE POOR WERE NOT LEFT OUT',1.2)],actors=[W('servant2',560,.6,emo(.3,'worry',1),gaze(.3,1400),s=.95),W('hebMother',320,.6,emo(.4,'worry',1),gaze(.3,'servant2'),s=.88)])
SS(c,1,bg='camp',opt=CD,props=[LAMB(1150,1.0),LB(c,1,'COULD NOT AFFORD A LAMB',1.2)],actors=[W('servant2',640,.6,emo(.3,'grief',1),gaze(.3,1150),gest(.6,'shrug',1.6),s=.95),W('hebMother',380,.6,emo(.4,'worry',1),gaze(.3,'servant2'),s=.88)])
SS(c,2,bg='camp',opt=CD,props=[DV(1050,1.5,1),LB(c,2,'TWO DOVES OR TWO YOUNG PIGEONS',1.0)],actors=[W('servant2',620,.6,emo(.3,'hope',1),gaze(.3,1050),gest(.6,'reach',1.6),s=.95),W('hebMother',360,.6,emo(.4,'joy',1),gaze(.3,1050),s=.88)])
SS(c,3,bg='camp',opt=CG,grade='joy',props=[DV(950,1.3,1),AL(1500,1.2),LB(c,3,'A WAY FOR EVERYONE TO COME NEAR',1.0)],actors=[W('servant2',620,.6,emo(.3,'relief',1),gaze(.3,'aaron'),s=.95),AAr(1250,-.6,emo(.4,'love',1),gaze(.3,'servant2'),gest(.7,'welcome',1.6),s=1.0)])
# ---- L7 grain
c=cu(7,'mixed','frankincense','baked','every','there')
SS(c,0,bg='camp',opt=CD,props=[WH(1150,1.5),LB(c,0,'THE GRAIN OFFERING: FINE FLOUR',1.0)],actors=[W('hebMother',620,.6,emo(.3,'joy',1),gaze(.3,1150),s=.95),W('girlA',380,.6,emo(.5,'joy',1),gaze(.3,1150),s=.8)])
SS(c,1,bg='camp',opt=CD,props=[JR(1000,1.5),LB(c,1,'MIXED WITH OIL',1.5)],actors=[W('hebMother',620,.6,emo(.3,'resolve',1),gaze(.3,1000),gest(.6,'present',1.6),s=.95),W('girlA',380,.6,emo(.5,'joy',1),gaze(.3,1000),s=.8)])
SS(c,2,bg='camp',opt=CD,props=[INC(1000,1.6),LB(c,2,'WITH FRANKINCENSE ON TOP',1.2)],actors=[W('hebMother',620,.6,emo(.3,'awe',1),gaze(.3,1000),s=.95),W('girlA',380,.6,emo(.5,'awe',1),gaze(.3,1000),s=.8)])
SS(c,3,bg='camp',opt=CD,props=[BR(1000,1.6),LB(c,3,'BAKED INTO BREAD',1.4)],actors=[W('hebMother',620,.6,emo(.3,'joy',1),gaze(.3,1000),s=.95),W('girlA',380,.6,emo(.5,'joy',1),gaze(.3,1000),s=.8)])
SS(c,4,bg='camp',opt=CD,props=[SLT(1000,1.6),LB(c,4,'SALT, THE SALT OF THE COVENANT',1.0)],actors=[W('hebMother',620,.6,emo(.3,'resolve',1),gaze(.3,1000),s=.95),AAr(1350,-.6,emo(.4,'resolve',1),gaze(.3,1000),s=1.0)])
SS(c,5,bg='camp',opt=CD,props=[BR(850,1.3),JR(1250,1.1),LB(c,5,'NO YEAST · NO HONEY ON THE ALTAR',0.9)],actors=[AAr(560,.6,emo(.3,'resolve',1),gaze(.3,850),gest(.6,'point',1.4),s=1.0),W('hebMother',1600,-.6,emo(.4,'resolve',1),gaze(.3,'aaron'),s=.95)])
# ---- L8 peace offering
c=cu(8,'part','there','loaves')
SS(c,0,bg='camp',opt=CS,grade='joy',props=[BR(1000,1.2),LB(c,0,'THE PEACE OFFERING: A SHARED MEAL',1.0)],actors=[P('heavyMan',520,face=.5,sit=[[0,1]],y=910,**merge(emo(.3,'joy',1))),P('hebMother',780,face=.5,sit=[[0,1]],y=915,s=.9,**merge(emo(.4,'joy',1))),P('childA',1300,s=.7,face=-.5,y=920,sit=[[0,1]],**merge(emo(.5,'joy',1))),P('thinMan',1500,face=-.5,sit=[[0,1]],y=912,s=.9,**merge(emo(.4,'joy',1)))])
SS(c,1,bg='camp',opt=CS,grade='joy',props=[AL(1650,1.2),BR(1000,1.2),LB(c,1,'PART TO THE LORD, THE REST FOR THE FAMILY',0.82)],actors=[AAr(1300,-.6,emo(.3,'love',1),gaze(.3,1000),s=1.0),P('heavyMan',520,face=.5,sit=[[0,1]],y=910,**merge(emo(.3,'joy',1))),P('hebMother',780,face=.5,sit=[[0,1]],y=915,s=.9,**merge(emo(.4,'joy',1)))])
SS(c,2,bg='camp',opt=CS,grade='joy',props=[LB(c,2,'AN OFFERING JUST TO SAY THANK YOU',1.0)],actors=[W('heavyMan',700,.4,emo(.3,'joy',1),gest(.6,'handsup',1.8),y=910,s=1.0),W('hebMother',1000,-.4,emo(.5,'joy',1),gest(.8,'handsup',1.6),s=.9)])
SS(c,3,bg='camp',opt=CS,grade='joy',props=[BR(1000,1.5),LB(c,3,'LOAVES OF BREAD, EATEN THE SAME DAY',1.0)],actors=[W('heavyMan',640,.5,emo(.3,'joy',1),gaze(.3,1000),gest(.7,'reach',1.4),y=910,s=1.0),W('hebMother',1400,-.5,emo(.5,'joy',1),gaze(.3,1000),s=.9)])
# ---- L9 sin offering
c=cu(9,'if','laid','atonement')
SS(c,0,bg='camp',opt=CD,props=[AL(1400,1.3),LB(c,0,'THE SIN OFFERING',1.5)],actors=[AAr(1000,.5,emo(.3,'resolve',1),gaze(.3,1400),s=1.0),W('thinMan',600,.6,emo(.4,'worry',1),gaze(.3,'aaron'),s=.95)])
SS(c,1,bg='camp',opt=CD,props=[LAMB(1000,1.0),LB(c,1,'SINNED BY MISTAKE? BRING AN OFFERING',0.9)],actors=[W('heavyMan',640,.6,emo(.3,'shame',1),gaze(.3,1000),s=1.0,y=910),W('hebWorker',380,.6,emo(.5,'worry',1),gaze(.3,1000),s=.9),AAr(1400,-.6,emo(.4,'love',1),gaze(.3,'heavyMan'),s=1.0)])
SS(c,2,bg='camp',opt=CD,props=[LAMB(950,1.25),LB(c,2,'THEY CONFESSED',1.6)],actors=[W('heavyMan',620,.6,emo(.2,'shame',1),gaze(.3,950),gest(.5,'reach',2.0),talk=[[round(at(9,'confessed'),3),round(at(9,'confessed')+.9,3)]],s=1.0,y=910),AAr(1300,-.6,emo(.4,'love',1),gaze(.3,'heavyMan'),s=1.0)])
SS(c,3,bg='camp',opt=CG,grade='joy',flash=[[0,0],[.12,.45],[.9,0]],props=[LB(c,3,'THE PRIEST MADE ATONEMENT: FORGIVEN',0.95)],actors=[AAr(1000,.5,emo(.2,'love',1),gest(.4,'open2',2.4),gaze(.3,'heavyMan'),s=1.0),W('heavyMan',640,.6,emo(.4,'relief',1,),gest(.8,'bowlow',1.6),gaze(.3,'aaron'),s=1.0,y=910),W('hebWorker',380,.6,emo(.8,'joy',1),gaze(.3,'heavyMan'),s=.9)])
# ---- L10 guilt offering
c=cu(10,'if','give','then','first')
SS(c,0,bg='camp',opt=CD,props=[AL(1400,1.3),LB(c,0,'THE GUILT OFFERING',1.5)],actors=[AAr(1000,.5,emo(.3,'resolve',1),gaze(.3,1400),s=1.0),W('thinMan',600,.6,emo(.4,'worry',1),gaze(.3,'aaron'),s=.95)])
SS(c,1,bg='camp',opt=CD,props=[LB(c,1,'IF YOU WRONGED SOMEONE, CONFESS',1.0)],actors=[W('heavyMan',560,.6,emo(.3,'shame',1),gaze(.3,'thinMan'),gest(.6,'chest',1.6),s=1.0,y=910,**{'id':'g1'}),W('thinMan',1000,-.5,emo(.4,'worry',1),gaze(.3,'heavyMan'),s=.95)])
SS(c,2,bg='camp',opt=CD,props=[EAR(800,1.3,1),LB(c,2,'GIVE IT BACK, AND ONE FIFTH MORE',1.0)],actors=[W('heavyMan',560,.6,emo(.3,'resolve',1),gaze(.3,'thinMan'),gest(.2,'present',1.8),s=1.0,y=910),W('thinMan',1100,-.5,emo(.5,'shock',1),gaze(.3,'heavyMan'),s=.95)])
SS(c,3,bg='camp',opt=CD,props=[AL(1450,1.3),LAMB(950,1.0),LB(c,3,'THEN BRING YOUR OFFERING TO THE LORD',0.95)],actors=[walkA('heavyMan',100,700,.2,2.6,s=1.0,y=910,face=.9),AAr(1150,-.6,emo(.4,'resolve',1),gaze(.3,950),s=1.0)])
SS(c,4,bg='camp',opt=CG,grade='joy',props=[AL(1600,1.1),LB(c,4,'FIRST MAKE IT RIGHT WITH YOUR NEIGHBOR',0.9)],actors=[W('heavyMan',640,.5,emo(.3,'love',1),gaze(.3,'thinMan'),gest(.7,'embrace',1.6),s=1.0,y=910),W('thinMan',900,-.5,emo(.3,'love',1),gaze(.3,'heavyMan'),s=.95)])
# ---- L11 the fire never goes out
c=cu(11,'fire','every','burned')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[TF(1500,.7,1),LB(c,0,'HOW THE PRIESTS WERE TO WORK',1.2)],actors=[MOn(900,.6,emo(.3,'awe',1),gaze(.3,'up'),y=915,s=1.1),AAr(560,.6,emo(.4,'resolve',1),gaze(.3,900),s=1.0),W('thinMan',280,.7,emo(.5,'resolve',1),gaze(.3,900),s=.9)])
SS(c,1,bg='camp',opt=CS,props=[AL(1200,1.7),LB(c,1,'THE FIRE MUST NEVER GO OUT',1.2)],actors=[AAr(800,.5,emo(.3,'resolve',1),gaze(.3,1200),gest(.6,'point',1.6),s=1.0),W('thinMan',500,.6,emo(.5,'resolve',1),gaze(.3,1200),s=.9)])
SS(c,2,bg='camp',opt=CM,grade='joy',props=[AL(1200,1.7),PR('planks',1650,930,1.0,1),LB(c,2,'EVERY MORNING, MORE WOOD',1.3)],actors=[AAr(800,.5,emo(.3,'resolve',1),gaze(.3,1200),**{'do':[[.6,'lift',1.4]]},s=1.0),W('thinMan',500,.6,emo(.5,'weary',1),gaze(.3,1200),s=.9)])
SS(c,3,bg='camp',opt=CN,grade='glory',props=[AL(1200,1.7),LB(c,3,'THE FIRE BURNED DAY AND NIGHT',1.1)],actors=[AAr(800,.5,emo(.3,'love',1),gaze(.3,1200),s=1.0),W('thinMan',500,.6,emo(.5,'resolve',1),gaze(.3,1200),s=.9)])
# ---- L12 daily priestly life
c=cu(12,'carried','priests','everything')
SS(c,0,bg='camp',opt=CM,props=[LB(c,0,'EACH MORNING: LINEN CLOTHES',1.1)],actors=[AAr(800,.5,emo(.3,'resolve',1),gest(.6,'sweep',1.6),s=1.0),W('thinMan',1150,-.5,emo(.5,'resolve',1),gaze(.3,'aaron'),s=.95)])
SS(c,1,bg='camp',opt=CM,props=[APN(1250,1.3),LB(c,1,'ASHES CARRIED OUTSIDE THE CAMP',1.0)],actors=[walkA('aaron',350,950,.2,c[2]-c[1]-.2,s=1.0,y=915,face=.9),walkA('thinMan',120,760,.4,c[2]-c[1]-.2,s=.95,y=925,face=.9)])
SS(c,2,bg='camp',opt=CD,props=[BR(1000,1.2),AL(1600,1.1),LB(c,2,'THE FAT AND THE BLOOD BELONG TO THE LORD',0.8)],actors=[P('aaron',820,face=.5,sit=[[0,1]],y=910,**merge(emo(.3,'joy',1))),P('thinMan',1400,face=-.5,sit=[[0,1]],y=915,s=.9,**merge(emo(.5,'joy',1)))])
SS(c,3,bg='camp',opt=CD,props=[LB(c,3,'JUST AS THE LORD COMMANDED MOSES',1.0)],actors=[MOn(1000,-.4,emo(.3,'joy',1),gest(.6,'pride',1.6),y=915,s=1.15),AAr(640,.6,emo(.4,'joy',1),gaze(.3,1000),s=1.0),W('thinMan',380,.6,emo(.6,'joy',1),gaze(.3,1000),s=.9)])
# ---- L13 callback
c=cu(13,'how')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[AL(1300,1.4),TF(1700,.6,1)],actors=cro(150,900,n=7,rows=2,y0=850,s0=.7,face=.6,seed=25,react=(.4,'hope'),focus=1300))
SS(c,1,bg='camp',opt=CG,grade='glory',props=[AL(1300,1.4),LB(c,1,'HOW CAN SINFUL PEOPLE COME NEAR TO A HOLY GOD?',0.8)],actors=[W('heavyMan',650,.6,emo(.3,'hope',1),gaze(.4,1300),s=1.0,y=910),W('hebMother',420,.6,emo(.5,'hope',1),gaze(.4,1300),s=.9)])
# ---- cards (lines 14..22)
JD={'bg':'camp','opt':CG,'props':[PR('baltar',1350,930,1.2,1,fire=1)],'actors':[{'char':'heavyMan','seed':.2,'s':1.0,'y':925,'x':720,'face':.6}]}
JP={'bg':'camp','opt':CD,'props':[PR('doves',1350,930,1.4,1),PR('sheep',1000,930,.9,1)],'actors':[{'char':'servant2','seed':.3,'s':1.0,'y':925,'x':620,'face':.6,'smile':.6}]}
JG={'bg':'camp','opt':CG,'props':[PR('baltar',1350,930,1.2,1,fire=1)],'actors':[{'char':'aaron','seed':.3,'s':1.0,'y':925,'x':740,'face':.6,'smile':.6}]}
JQ={'bg':'camp','opt':CW,'actors':[{'char':'heavyMan','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'camp','opt':CG,'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[14],B[15],{'kind':'verse','ref':'LEVITICUS 1:4','text':'And he shall put his hand upon the head of the burnt offering; and it shall be accepted for him to make atonement for him.'})
card(B[15],B[16],{'kind':'point','tag':'APPLICATION 1','head':'God takes sin seriously','sub':'Every offering showed that wrong has a cost. But God never wanted His people far away. He made a way back.','under':JD})
card(B[16],B[17],{'kind':'point','tag':'APPLICATION 2','head':'God made a way for everyone','sub':'A lamb or two doves, no one was left out. Jesus is the final offering, who took away our sin once for all.','under':JP})
card(B[17],B[18],{'kind':'point','tag':'APPLICATION 3','head':'Give God your best, gladly','sub':'Give Him your time, your love and your thanks, and keep the fire of prayer burning every day.','under':JG})
card(B[18],B[19],{'kind':'point','tag':'A QUESTION FOR YOU','head':'Is there something to confess to God, or someone to make things right with?','under':JQ})
card(B[19],B[20],{'kind':'point','head':'You are loved,\nand you are forgiven\nin Jesus.\nThe way back is always open.','under':JN})
card(B[20],B[21],{'kind':'prayer'})
card(B[21],B[22],{'kind':'preview','day':'DAY 27','gen':'LEVITICUS 8–10','sub':'The priests are set apart, and the fire of the Lord comes down.'})
card(B[22],B[23],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day26.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day26.json','w'))
print(len(SC),'scenes; dur',DUR)
