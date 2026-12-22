# ===================== DAY 27 body (Leviticus 8-10: priests set apart, the fire) =====================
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
# ---- Day 27 specifics
PC={'robe':'#f4efe2','robe2':'#d8d0b8','mitre':'#f4efe2','sash':'#2a4a9a','sash2':'#1f3a7a','belt':'#2a4a9a'}
LOOK={'reuben':dict(sash='#a8242a',sash2='#7e1a20',belt='#a8242a',h=1.05,w=1.0,skin='#d9a070',beard='long',hair='#1e140c',beardC='#1e140c'),
 'judah':dict(sash='#6a3a8a',sash2='#4e2a6a',belt='#6a3a8a',h=.99,w=.9,skin='#e8b88a',beard='',hair='#6a4224',brow='#6a4224'),
 'b3':dict(sash='#2a4a9a',sash2='#1f3a7a',belt='#2a4a9a',h=.97,w=1.14,skin='#b27c4c',beard='long',hair='#3a3a3c',beardC='#4a4a4c',brow='#3a3a3c'),
 'b4':dict(sash='#2f7a4a',sash2='#235a38',belt='#d8b050',h=.9,w=.88,skin='#d6a06e',beard='',hair='#7a3a1c',brow='#7a3a1c')}
def PRI(ch,x,face=.6,*ds,s=1.0,y=Y,**k):
    d=dict(merge(*ds)) if ds else {};d.update(k);d['costume']=dict(PC,**LOOK.get(ch,{}));return P(ch,x,s=s,y=y,face=face,**d)
NAD=lambda x,face=.6,*ds,**k:PRI('reuben',x,face,*ds,**k)
ABI=lambda x,face=.6,*ds,**k:PRI('judah',x,face,*ds,**k)
ELE=lambda x,face=.6,*ds,**k:PRI('b3',x,face,*ds,**k)
ITH=lambda x,face=.6,*ds,**k:PRI('b4',x,face,*ds,**k)
SLP=lambda x,ch='reuben',s=1.0,y=935:PR('sleeper',x,y,s,1,col=dict(dict(CASTBASE[ch]),**dict(PC,**LOOK[ch])),noz=1)
CASTBASE={'reuben':{'short':1,'brow':'#2a1c12'},'judah':{'short':1,'brow':'#2a1c12'}}
CEN=lambda x,s=1.1,y=930,fire=1:PR('pot',x,y,s,1,fire=fire)
FL=lambda x,s=1.6,y=930,fire=1:PR('flame',x,y,s,1,fire=fire)
GP=lambda x,s=1.6,y=930:PR('goldplate',x,y,s,1)
BP=lambda x,s=1.6,y=930:PR('breastplate',x,y,s,1)
CUP=lambda x,s=1.5,y=930:PR('cup',x,y,s,1)
SHP=lambda x,s=1.0,y=935:PR('sheep',x,y,s,1)
SCR=lambda x,s=1.4,y=930:PR('scroll',x,y,s,1)
# ---- L0 hook (burned / happiest)
c=cu(0,'burned','happiest')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[TF(1550,.8,1),AL(1100,1.5),LB(c,0,'THE SAME FIRE THAT BLESSED THEM',0.95)],actors=[AAr(760,.5,emo(.3,'joy',1),gaze(.3,1100),link=[[at(0,'blessed')-c[0]-.4,at(0,'blessed')-c[0]+1.6,'bless','reuben']]),NAD(580,.6,emo(.4,'joy',1),gaze(.3,'aaron'),link=[[at(0,'blessed')-c[0]-.4,at(0,'blessed')-c[0]+1.6,'bless','aaron','take']]),ABI(1000,-.5,emo(.5,'joy',1),gaze(.3,'aaron'))])
SS(c,1,bg='camp',opt=CN,flash=[[0,0],[.1,.55],[.9,0]],props=[AL(1100,1.6),TF(1650,.7,1),LB(c,1,'BURNED THEM BY EVENING',1.0,y=190)],actors=[AAr(700,.5,emo(.3,'shock',1),gest(.4,'recoil',1.4),gaze(.3,1100))])
SS(c,2,bg='camp',opt=CG,grade='glory',props=[TF(1600,.7,1),LB(c,2,'THE HAPPIEST DAY IN ISRAEL',1.1)],actors=cro(120,820,n=7,rows=2,y0=850,s0=.68,face=.6,seed=31,react=(.4,'joy'),focus=1300)+[AAr(1250,-.5,emo(.4,'grief',1),gaze(.3,'down'),s=1.05)])
# ---- L1 why so quickly
c=cu(1,'nadab','strange')
SS(c,0,bg='camp',opt=CD,props=[TF(1650,.7,1),LB(c,0,'WHY SO QUICKLY?',1.4)],actors=[MOn(1100,-.4,emo(.3,'worry',1),gaze(.3,'aaron'),y=915,s=1.15),AAr(640,.5,emo(.4,'worry',1),gaze(.3,1100),s=1.0)])
SS(c,1,bg='camp',opt=CD,props=[AL(1350,1.3),LB(c,1,'NADAB AND ABIHU',1.4)],actors=[NAD(560,.5,emo(.3,'resolve',1),gaze(.3,1350)),ABI(900,.5,emo(.4,'resolve',1),gaze(.3,1350))])
SS(c,2,bg='camp',opt=CN,grade='glory',props=[CEN(1000,1.6,930,1),LB(c,2,'THE STRANGE FIRE',1.4)],actors=[NAD(520,.6,emo(.3,'hesitation',1),gaze(.3,1000)),ABI(1500,-.6,emo(.4,'hesitation',1),gaze(.3,1000))])
card(B[2],B[3],{'kind':'title','day':'DAY 27','sub':'LEVITICUS 8–10  ·  THE FIRE OF THE LORD'})
# ---- L3 recap + who
c=cu(3,'now','aaron','four')
SS(c,0,bg='camp',opt=CD,props=[AL(1250,1.4),LAMB(850,1.0),LB(c,0,'THE RULES FOR THE OFFERINGS',1.0)],actors=[MOn(560,.6,emo(.3,'resolve',1),gest(at(3,'gave')-c[0]-.3,'present',1.8),y=915,s=1.15)])
SS(c,1,bg='camp',opt=CG,grade='glory',props=[TF(1400,.9,1),LB(c,1,'NOW: SET APART THE PRIESTS',1.1)],actors=[MOn(760,.6,emo(.3,'awe',1),gaze(.3,1400),y=915,s=1.1),AAr(420,.6,emo(.5,'awe',1),gaze(.3,1400),s=1.0)])
SS(c,2,bg='camp',opt=CD,props=[TF(1650,.7,1),LB(c,2,'AARON, THE BROTHER OF MOSES',1.0)],actors=[MOn(1050,-.5,emo(.3,'love',1),gaze(.3,'aaron'),y=915,s=1.15),AAr(700,.5,emo(.4,'love',1),gaze(.3,1050),s=1.0)])
SS(c,3,bg='camp',opt=CD,props=[TF(1700,.7,1),LB(c,3,'AND HIS FOUR SONS',1.2)],actors=[NAD(420,.5,emo(.3,'hope',1),gaze(.3,'aaron')),ABI(680,.5,emo(.4,'hope',1),gaze(.3,'aaron')),ELE(940,.5,emo(.5,'hope',1),gaze(.3,'aaron')),ITH(1200,-.5,emo(.6,'hope',1),gaze(.3,'aaron'))])
# ---- L4 gathered, washed, dressed
c=cu(4,'washed','dressed','gold')
SS(c,0,bg='camp',opt=CD,props=[TF(1650,.7,1),CY(1650,.9,1),LB(c,0,'MOSES GATHERED ALL ISRAEL',1.1)],actors=cro(100,900,n=9,rows=3,y0=830,s0=.64,face=.6,seed=32,focus=1400)+[MOn(1400,-.4,emo(.2,'resolve',1),gest(.4,'welcome',1.8),y=915,s=1.15,talk=TKs(4,'this','said'))])
SS(c,1,bg='camp',opt=CD,props=[LV(1000,1.3),LB(c,1,'WASHED WITH WATER',1.4)],actors=[MOn(1350,-.5,emo(.3,'resolve',1),gaze(.3,'aaron'),y=915,s=1.1),AAr(700,.5,emo(.3,'reverence',1),gaze(.3,'down'),s=1.0),NAD(420,.5,emo(.5,'reverence',1),gaze(.3,'down'))])
SS(c,2,bg='camp',opt=CD,props=[BP(1000,1.4),LB(c,2,'THE HOLY ROBE, BREASTPIECE, AND TURBAN',0.85)],actors=[MOn(1350,-.5,emo(.3,'resolve',1),gest(.6,'present',1.6),y=915,s=1.1),AAr(700,.5,emo(.3,'reverence',1),gaze(.3,1000),s=1.0)])
SS(c,3,bg='camp',opt=CG,grade='glory',props=[GP(1000,1.9),LB(c,3,'HOLY TO THE LORD',1.4)],actors=[AAr(620,.6,emo(.3,'awe',1),gaze(.3,'up'),s=1.15),MOn(1400,-.5,emo(.4,'love',1),gaze(.3,'aaron'),y=915,s=1.1)])
# ---- L5 oil and blood
c=cu(5,'then','many')
SS(c,0,bg='camp',opt=CD,props=[JR(1050,1.5),LB(c,0,'POURED THE ANOINTING OIL',1.1)],actors=[MOn(1300,-.5,emo(.3,'reverence',1),gest(.6,'present',1.6),y=915,s=1.1),AAr(700,.5,emo(.3,'reverence',1),gaze(.3,'down'),s=1.05,bow=[[0,0],[.5,.1]])])
SS(c,1,bg='camp',opt=CD,props=[LB(c,1,'RIGHT EAR · THUMB · BIG TOE',1.1)],actors=[MOn(1250,-.5,emo(.3,'resolve',1),gest(.7,'point',1.6),y=915,s=1.1),NAD(700,.5,emo(.3,'reverence',1),gaze(.3,'down')),ABI(480,.5,emo(.5,'reverence',1),gaze(.3,'down'))])
SS(c,2,bg='camp',opt=CG,grade='glory',props=[LB(c,2,'EARS TO LISTEN · HANDS TO SERVE · FEET TO WALK',0.78)],actors=[AAr(900,.5,emo(.3,'awe',1),gest(.5,'open2',2.2),s=1.05),NAD(520,.5,emo(.4,'hope',1),gaze(.3,'aaron')),ABI(1300,-.5,emo(.5,'hope',1),gaze(.3,'aaron'))])
# ---- L6 seven days
c=cu(6,'stayed','they')
SS(c,0,bg='camp',opt=CM,props=[TF(1500,.8,1),LB(c,0,'FOR SEVEN DAYS',1.3)],actors=[AAr(560,.5,emo(.3,'resolve',1),gaze(.3,1500),s=1.0),NAD(820,.5,emo(.4,'resolve',1),gaze(.3,1500)),ABI(1080,.5,emo(.5,'resolve',1),gaze(.3,1500))])
SS(c,1,bg='camp',opt=CN,grade='glory',props=[TF(1500,.8,1),FL(1000,1.2),LB(c,1,'DAY AND NIGHT, AT THE DOOR OF THE TENT',0.95)],actors=[P('aaron',560,face=.5,sit=[[0,1]],y=910,**merge(emo(.3,'serenity',1))),PRI('reuben',800,.5,emo(.4,'serenity',1),sit=[[0,1]],y=910),PRI('b3',1260,-.5,emo(.5,'serenity',1),sit=[[0,1]],y=910)])
SS(c,2,bg='camp',opt=CD,props=[TF(1750,.7,1),LB(c,2,'THEY DID NOT LEAVE',1.3)],actors=[AAr(560,.6,emo(.3,'resolve',1),gaze(.3,1550),s=1.0),NAD(820,.6,emo(.4,'resolve',1),gaze(.3,1550)),ELE(1080,.6,emo(.5,'resolve',1),gaze(.3,1550)),ITH(1340,-.5,emo(.6,'resolve',1),gaze(.3,1550))])
# ---- L7 eighth day
c=cu(7,'brought','lifted')
SS(c,0,bg='camp',opt=CW,props=[TF(1550,.8,1),CY(1550,1.0,1),LB(c,0,'ON THE EIGHTH DAY',1.3)],actors=[MOn(1000,-.5,emo(.3,'resolve',1),gest(.5,'beckon',1.6),y=915,s=1.15),AAr(560,.5,emo(.4,'resolve',1),gaze(.3,1000),s=1.0)])
SS(c,1,bg='camp',opt=CD,props=[AL(1250,1.5),LAMB(850,1.0),LB(c,1,'FIRST FOR HIS OWN SIN, THEN FOR THE PEOPLE',0.85)],actors=[AAr(1000,.6,emo(.3,'reverence',1),gaze(.3,1250),s=1.05),NAD(560,.6,emo(.5,'resolve',1),gaze(.3,'aaron'))])
SS(c,2,bg='camp',opt=CG,grade='glory',props=[TF(1700,.6,1),LB(c,2,'AARON BLESSED THE PEOPLE',1.1)],actors=cro(100,700,n=7,rows=2,y0=850,s0=.7,face=.6,seed=33,react=(.4,'hope'),focus=1100)+[AAr(1100,-.6,emo(.3,'love',1),gest(at(7,'lifted')-c[2]-.3,'handsup',2.0),link=[[at(7,'blessed')-c[2]-.4,at(7,'blessed')-c[2]+1.6,'bless','hebWorker']],s=1.1),W('hebWorker',900,.6,emo(.4,'hope',1),link=[[at(7,'blessed')-c[2]-.4,at(7,'blessed')-c[2]+1.6,'bless','aaron','take']],s=.9)])
# ---- L8 the glory and the fire
c=cu(8,'fire',('saw',.2))
SS(c,0,bg='camp',opt=CG,grade='glory',props=[TF(1300,.95,1),GC(1300,1.0,1),LB(c,0,'THE GLORY OF THE LORD APPEARED',1.0)],actors=cro(100,700,n=7,rows=2,y0=850,s0=.7,face=.6,seed=34,react=(.4,'awe'),focus=1300)+[AAr(950,.6,emo(.3,'awe',1),gaze(.3,'up'),s=1.05)])
SS(c,1,bg='camp',opt=CG,grade='glory',flash=[[0,0],[.15,.5],[1.0,0]],beams=[beam(1250,.1,w=520,a=.6)],props=[AL(1250,1.7),LB(c,1,'FIRE CAME OUT FROM THE LORD',1.1)],actors=[AAr(800,.6,emo(.3,'awe',1),gaze(.3,1250),s=1.05),NAD(520,.6,emo(.4,'awe',1),gaze(.3,1250))])
SS(c,2,bg='camp',opt=CG,grade='joy',props=[AL(1500,1.3),LB(c,2,'THEY SHOUTED FOR JOY AND FELL ON THEIR FACES',0.8)],actors=cro(100,1300,n=11,rows=3,y0=830,s0=.66,face=.6,seed=35,react=(.4,'joy'),focus=1500,**gest(at(8,'shouted')-c[2]-.3,'handsup',2.0)))
# ---- L9 the strange fire
c=cu(9,'each','offered','strange')
SS(c,0,bg='camp',opt=CG,grade='glory',props=[AL(1450,1.3),TF(1750,.6,1),LB(c,0,"AARON'S TWO OLDEST SONS",1.0)],actors=[NAD(620,.5,emo(.3,'resolve',1),gaze(.3,1450)),ABI(900,.5,emo(.4,'resolve',1),gaze(.3,1450)),AAr(1200,-.6,emo(.5,'joy',1),gaze(.3,'reuben'),s=.95)])
SS(c,1,bg='camp',opt=CD,props=[CEN(700,1.3,930,1),CEN(1250,1.3,930,1),LB(c,1,'EACH TOOK A CENSER, WITH FIRE',1.0,y=190)],actors=[NAD(480,.5,emo(.3,'resolve',1),gaze(.3,700),gest(.6,'present',1.4),s=.9),ABI(1500,-.5,emo(.4,'resolve',1),gaze(.3,1250),gest(.8,'present',1.4),s=.9)])
SS(c,2,bg='camp',opt=CG,grade='glory',props=[TF(1500,.9,1),GC(1500,.9,1),LB(c,2,'THEY OFFERED IT BEFORE THE LORD',0.9,y=190)],actors=[walkA('reuben',100,860,.2,c[3]-c[2]-.3,s=1.0,y=915,face=.9,costume=PC),walkA('judah',-120,640,.2,c[3]-c[2]-.3,s=1.0,y=925,face=.9,costume=PC),AAr(1300,-.6,emo(.4,'worry',1),gaze(.3,'reuben'),s=.95)])
SS(c,3,bg='camp',opt=CN,grade='glory',props=[CEN(900,1.5,930,1),LB(c,3,'STRANGE FIRE, NOT COMMANDED BY THE LORD',0.85)],actors=[NAD(600,.5,emo(.3,'hesitation',1),gaze(.3,900)),ABI(1300,-.5,emo(.4,'hesitation',1),gaze(.3,900)),MOn(1700,-.6,emo(.5,'worry',1),gaze(.3,'reuben'),y=915,s=.95)])
# ---- L10 the fire falls
c=cu(10,'burned','same')
SS(c,0,bg='camp',opt=CN,grade='glory',flash=[[0,0],[.12,.7],[1.1,0]],beams=[beam(960,.1,w=640,a=.7)],props=[CEN(960,1.5,930,1),LB(c,0,'FIRE CAME OUT FROM THE LORD',1.1)],actors=[NAD(600,.5,emo(.2,'shock',1),gest(.3,'recoil',1.4)),ABI(1320,-.5,emo(.2,'shock',1),gest(.3,'recoil',1.4))])
SS(c,1,bg='camp',opt=CS,props=[SLP(700,'reuben'),SLP(1150,'judah'),LB(c,1,'THEY DIED BEFORE THE LORD',1.1)],actors=[AAr(1650,-.6,emo(.3,'shock',1),gest(.5,'facehands',2.0),s=1.0)])
SS(c,2,bg='camp',opt=CS,props=[TF(1700,.6,1),LB(c,2,'THE SAME FIRE THAT MADE THEM SING',0.9)],actors=cro(100,800,n=7,rows=2,y0=850,s0=.7,face=.6,seed=36,react=(.4,'shock'),focus=1200)+[AAr(1150,-.6,emo(.3,'grief',1),gaze(.3,'down'),s=1.05)])
# ---- L11 Aaron was silent
c=cu(11,'this',('silent',.9))
SS(c,0,bg='camp',opt=CS,props=[TF(1700,.6,1),LB(c,0,'MOSES SPOKE TO AARON',1.2)],actors=[MOn(1000,-.5,emo(.3,'compassion',1),gaze(.3,'aaron'),y=915,s=1.15),AAr(640,.5,emo(.3,'grief',1),gaze(.3,'down'),s=1.05)])
SS(c,1,bg='camp',opt=CS,props=[LB(c,1,'"I WILL BE SHOWN TO BE HOLY"',1.0)],actors=[MOn(1050,-.5,emo(.3,'resolve',1),gest(.5,'open2',2.0),y=915,s=1.15,talk=TKs(11,'this','holy')),AAr(640,.5,emo(.3,'grief',1),gaze(.3,'down'),s=1.05)])
SS(c,2,bg='camp',opt=CS,props=[LB(c,2,'AND AARON WAS SILENT',1.1,y=190)],actors=[AAr(960,.2,emo(.4,'grief',1),gaze(.3,'down'),s=1.12,bow=[[0,0],[1.5,.14]])])
# ---- L12 carried out, stay, mourn
c=cu(12,'told','rest')
SS(c,0,bg='camp',opt=CS,props=[PR('sleeper',[[0,1700],[c[1]-c[0]-.1,350]],880,.9,1,col=dict(dict(CASTBASE['reuben']),**dict(PC,**LOOK['reuben'])),noz=1),LB(c,0,'CARRIED OUT OF THE CAMP',1.1)],actors=[walkA('heavyMan',1500,150,.3,c[1]-c[0]-.4,s=1.0,y=915,face=-.9),walkA('thinMan',1880,530,.3,c[1]-c[0]-.4,s=.95,y=925,face=-.9),MOn(1250,-.5,emo(.3,'compassion',1),gest(.6,'point',1.6),y=915,s=1.0)])
SS(c,1,bg='camp',opt=CS,props=[TF(1650,.7,1),LB(c,1,'STAY AT THE TENT',1.15)],actors=[MOn(1100,-.5,emo(.3,'compassion',1),gaze(.3,'aaron'),y=915,s=1.1),AAr(680,.5,emo(.3,'grief',1),gaze(.3,'down'),s=1.0),ELE(450,.5,emo(.5,'grief',1),gaze(.3,'down')),ITH(250,.5,emo(.6,'grief',1),gaze(.3,'down'))])
SS(c,2,bg='camp',opt=CN,props=[TF(1700,.6,1),FL(1100,1.0),LB(c,2,'ISRAEL WOULD MOURN',1.3)],actors=cro(100,900,n=9,rows=3,y0=830,s0=.66,face=.6,seed=37,react=(.4,'grief'),focus=1100))
# ---- L13 no wine, teach
c=cu(13,'wine','tell')
SS(c,0,bg='camp',opt=CG,grade='glory',beams=[beam(900,.2,w=500,a=.45)],props=[TF(1500,.8,1),LB(c,0,'THE LORD SPOKE TO AARON',1.1)],actors=[AAr(900,.5,emo(.3,'reverence',1),gaze(.3,'up'),s=1.05)])
SS(c,1,bg='camp',opt=CD,props=[CUP(1000,1.7),LB(c,1,'NO WINE OR STRONG DRINK IN THE TENT',0.95)],actors=[AAr(620,.5,emo(.3,'resolve',1),gaze(.3,1000),gest(.6,'point',1.4),s=1.0),ELE(1400,-.5,emo(.4,'resolve',1),gaze(.3,1000))])
SS(c,2,bg='camp',opt=CD,props=[SCR(950,1.2),LB(c,2,'TELL THE HOLY FROM THE COMMON, AND TEACH',0.85)],actors=cro(100,700,n=7,rows=2,y0=850,s0=.7,face=.6,seed=38,focus=1250)+[AAr(1450,-.6,emo(.3,'resolve',1),gest(.5,'open2',2.0),s=1.0)])
# ---- L14 the goat
c=cu(14,'angry','answered','when')
SS(c,0,bg='camp',opt=CD,props=[APN(1000,1.3),SHP(1300,3.2),LB(c,0,'THE SIN OFFERING GOAT WAS BURNED UP',0.9)],actors=[MOn(620,.6,emo(.3,'worry',1),gaze(.3,1000),y=915,s=1.1)])
SS(c,1,bg='camp',opt=CD,props=[LB(c,1,'MOSES WAS ANGRY',1.3)],actors=[MOn(1100,-.5,emo(.2,'anger',1),gest(.4,'point',1.6),y=915,s=1.15),ELE(560,.5,emo(.4,'worry',1),gaze(.3,1100)),ITH(300,.5,emo(.5,'worry',1),gaze(.3,1100))])
SS(c,2,bg='camp',opt=CS,props=[LB(c,2,'"WOULD THE LORD HAVE BEEN PLEASED?"',1.0)],actors=[AAr(700,.5,emo(.3,'grief',1),gest(.5,'plead',1.8),gaze(.3,'mosesOld'),s=1.1,talk=TKs(14,'today','today',1)),MOn(1150,-.5,emo(.5,'compassion',1),gaze(.3,'aaron'),y=915,s=1.1)])
SS(c,3,bg='camp',opt=CS,props=[LB(c,3,'MOSES WAS CONTENT',1.3)],actors=[MOn(1100,-.5,emo(.3,'relief',1),gest(.5,'welcome',1.6),y=915,s=1.15),AAr(680,.5,emo(.5,'serenity',1),gaze(.3,'mosesOld'),s=1.05)])
# ---- L15 why did the fire fall
c=cu(15,'why','bible')
SS(c,0,bg='camp',opt=CG,props=[AL(1450,1.3),LB(c,0,"LET'S GO BACK TO THE BEGINNING",1.0)],actors=[W('heavyMan',650,.6,emo(.3,'hope',1),gaze(.4,1450),s=1.0,y=910),W('hebMother',420,.6,emo(.5,'hope',1),gaze(.4,1450),s=.9)])
SS(c,1,bg='camp',opt=CS,props=[FL(1250,1.8),LB(c,1,'WHY DID THE FIRE FALL?',1.4)],actors=[W('heavyMan',650,.6,emo(.3,'worry',1),gaze(.4,1250),s=1.0,y=910),W('hebMother',420,.6,emo(.5,'worry',1),gaze(.4,1250),s=.9)])
SS(c,2,bg='camp',opt=CD,props=[SCR(1150,1.3),LB(c,2,'THE LORD HAD NOT COMMANDED IT',1.0)],actors=[MOn(650,.5,emo(.3,'resolve',1),gaze(.3,1150),y=915,s=1.1),AAr(1750,-.6,emo(.4,'resolve',1),gaze(.3,1250),s=1.0)])
# ---- cards (lines 16..24)
J1={'bg':'camp','opt':CG,'props':[PR('baltar',1350,930,1.2,1,fire=1)],'actors':[{'char':'aaron','seed':.2,'s':1.0,'y':925,'x':720,'face':.6}]}
J2={'bg':'camp','opt':CD,'props':[PR('tabframe',1400,900,.8,1),PR('scroll',1000,930,1.3,1)],'actors':[{'char':'mosesOld','seed':.3,'s':1.0,'y':925,'x':660,'face':.6}]}
J3={'bg':'camp','opt':CG,'props':[PR('glorycloud',1350,900,1.0,1)],'actors':[{'char':'aaron','seed':.3,'s':1.0,'y':925,'x':740,'face':.6,'smile':.6}]}
JQ={'bg':'camp','opt':CW,'actors':[{'char':'heavyMan','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'camp','opt':CG,'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[16],B[17],{'kind':'verse','ref':'LEVITICUS 10:3','text':'Among those who are near me I will be shown to be holy, and before all the people I will be glorified.','ver':'paraphrase'})
card(B[17],B[18],{'kind':'point','tag':'APPLICATION 1','head':'God is holy, and He is near','sub':'Coming close to Him is a gift, not something to take lightly. The fire that accepted the offering also showed how holy He is.','under':J1})
card(B[18],B[19],{'kind':'point','tag':'APPLICATION 2','head':'Come to God the way He has made','sub':'Nadab and Abihu did what they thought was fine, instead of what He asked. Listen to Him first, and then worship.','under':J2})
card(B[19],B[20],{'kind':'point','tag':'APPLICATION 3','head':'Jesus is our great high priest','sub':'He is the final offering. Come to the throne of grace with confidence (Hebrews 4:16). And God sees you, even when words fail.','under':J3})
card(B[20],B[21],{'kind':'point','tag':'A QUESTION FOR YOU','head':'Where have you come to God your own way?','under':JQ})
card(B[21],B[22],{'kind':'point','head':'You are loved,\nand you are welcome\nin Jesus.\nGod is holy, and God is near.','under':JN})
card(B[22],B[23],{'kind':'prayer'})
card(B[23],B[24],{'kind':'preview','day':'DAY 28','gen':'LEVITICUS 11–15','sub':'God teaches His people what is clean, and what is not.'})
card(B[24],B[25],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day27.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day27.json','w'))
print(len(SC),'scenes; dur',DUR)
