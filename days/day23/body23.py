# ===================== DAY 23 body (Exodus 25-27) =====================
def la(t0,t1,f=.4):
    f=min(f,max(.08,(t1-t0)/3.2));return [[0,0],[round(t0,3),0],[round(t0+f,3),1],[round(t1-f,3),1],[round(t1,3),0]]
def LB(c,k,text,s=1.3,y=170):
    d=c[k+1]-c[k];return lab(960,y,s,text,la(.3,d-.2))
SD={'sky':'day','sx':420}
SDW={'sky':'dawn','sx':1700,'sy':520}
SF={'sky':'harsh','fire':1}
SN={'sky':'night','fire':1,'sx':1500}
SNO={'sky':'night','sx':1500}
TAB=lambda x=1250,a=1,s=1.4:{'t':'tablets','x':x,'y':930,'s':s,'a':a}
def MO(x=700,face=.6,**k):return P('mosesOld',x,face=face,**hold_rod(merge(*[k]) if k else {}))
def MOe(x,face,t,e,**k):return P('mosesOld',x,face=face,**hold_rod(merge(emo(t,e,1),**k) if False else merge(emo(t,e,1))))
UP=lambda x=940:A('mosesOld',s=1.0,y=Y,x=x,face=.6,hold='rod')
def mose(x,face,*ds):return P('mosesOld',x,face=face,**hold_rod(merge(*ds)))
PEO=['hebWorker','hebMother','childA','thinMan','girlA','heavyMan','hebSlave1','elderBent']
def cr(x0,x1,mood,face=.6,seed=3,rows=2,y0=860,hands=None,n=8,s0=.7):
    return crowd(A,PEO[:n],x0,x1,rows=rows,y0=y0,s0=s0,ds=.08,face=face,seed=seed,mood=[[0,mood]],hands_up=hands)

TP={'sky':'day'};TPD={'sky':'dawn','sx':1700,'sy':520}
def ar(x=960,s=1.5,g=1,y=960):return {'t':'ark','x':x,'y':y,'s':s,'g':g}

SONS=['servant','servant2','thinMan','heavyMan']
def AA(x=700,face=.7,*ds,s=1.0):return P('aaron',x,s=s,face=face,**merge(*ds)) if ds else P('aaron',x,s=s,face=face)
def sons(x0,dx=150,n=4,face=.7,s=.95):return [P(SONS[i],x0+i*dx,s=s,face=face,**merge(emo(.3+.1*i,'awe',1))) for i in range(n)]
TPS={'sky':'sunset','sx':1000,'sy':520}
GP=lambda x=960,s=2.2,g=1:{'t':'goldplate','x':x,'y':960,'s':s,'g':g}
EP=lambda x=960,s=1.35,g=1:{'t':'ephod','x':x,'y':960,'s':s,'g':g}
BP=lambda x=960,s=1.7,g=1:{'t':'breastplate','x':x,'y':960,'s':s,'g':g}
PB=lambda x=960,s=1.55,g=1:{'t':'pbell','x':x,'y':960,'s':s,'g':g}
INC=lambda x=960,s=2.0,g=1:{'t':'incense','x':x,'y':960,'s':s,'g':g}
SHK=lambda x=960,s=2.8,g=1:{'t':'shekel','x':x,'y':960,'s':s,'g':g}
BAS={'t':'basin','x':1100,'y':950,'s':2.8,'g':1}
# ---- L0 hook: what would you wear to stand before God
c=cu(0,'himself')
SS(c,0,bg='tabernacle',opt=TP,grade='glory',props=[LB(c,0,'WHAT WOULD YOU WEAR?',1.5)],actors=[AA(760,.5,emo(.2,'hope',1),gaze(.3,'down'))])
SS(c,1,bg='temple',opt={},grade='glory',props=[EP(1250,1.1),LB(c,1,'GOD PICKED EVERY THREAD',1.3)],actors=[mose(560,.7,emo(.2,'awe',1),gaze(.3,1250),gest(.6,'point',1.6))])
# ---- L1
c=cu(1,'written')
SS(c,0,bg='temple',opt={},props=[LB(c,0,'WHY SUCH SPECIAL CLOTHES?',1.3)],actors=[AA(620,.6,emo(.2,'awe',1)),P('servant',1000,face=.6,**merge(emo(.4,'awe',1)))])
SS(c,1,bg='temple',opt={},grade='glory',props=[GP(960,2.2,[[0,0],[1.5,1]]),LB(c,1,'WHAT WAS WRITTEN?',1.5)],actors=[])
card(B[2],B[3],{'kind':'title','day':'DAY 23','sub':'EXODUS 28–31  ·  THE PRIESTS AND THEIR CLOTHES'})
# ---- L3 recap
c=cu(3,'now')
SS(c,0,bg='tabernacle',opt=TP,grade='joy',props=[LB(c,0,'GOD\'S HOUSE: THE TABERNACLE',1.2)],actors=cr(300,1000,'joy',face=.3,seed=6,n=6,s0=.7))
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[LB(c,1,'WHO WILL SERVE IN IT?',1.4)],actors=[mose(620,.8,emo(.2,'awe',1),gaze(.3,'up'),gest(.6,'beckon',1.8))])
# ---- L4 priests chosen
c=cu(4,'bring','garments')
SS(c,0,bg='sinai',opt=SN,grade='glory',actors=[mose(560,.8,emo(.2,'hope',1),gaze(.3,'up'),gest(.9,'beckon',1.8))])
SS(c,1,bg='temple',opt={},props=[LB(c,1,'AARON AND HIS FOUR SONS',1.2)],actors=[AA(520,.7,emo(.2,'awe',1),s=1.05)]+sons(780,170))
SS(c,2,bg='temple',opt={},grade='glory',props=[EP(1000,1.4),LB(c,2,'HOLY GARMENTS',1.5)],actors=[mose(520,.7,emo(.2,'joy',1),gaze(.3,1000),gest(.6,'point',1.6))])
# ---- L5 ephod
c=cu(5,'gold','shoulders','names')
SS(c,0,bg='temple',opt={},props=[EP(960,1.5,.5),LB(c,0,'THE EPHOD',1.6)],actors=[])
SS(c,1,bg='temple',opt={},props=[{'t':'yarns','x':960,'y':960,'s':2.0},LB(c,1,'GOLD · BLUE · PURPLE · SCARLET',1.15)],actors=[])
SS(c,2,bg='temple',opt={},grade='glory',props=[EP(960,1.6),LB(c,2,'TWO ONYX STONES',1.4)],actors=[])
SS(c,3,bg='temple',opt={},grade='glory',props=[EP(960,1.7),LB(c,3,'SIX TRIBES ON EACH STONE',1.2)],actors=[])
# ---- L6 breastplate
c=cu(6,'twelve','aaron')
SS(c,0,bg='temple',opt={},props=[BP(960,1.5,[[0,0],[1.8,.3]]),LB(c,0,'THE BREASTPLATE',1.5)],actors=[])
SS(c,1,bg='temple',opt={},grade='glory',props=[BP(960,1.6,[[0,.1],[at(6,'one')-c[1],1]]),LB(c,1,'12 STONES · 12 TRIBES',1.3)],actors=[])
SS(c,2,bg='temple',opt={},grade='glory',props=[{'t':'ark','x':1250,'y':960,'s':1.3,'g':.8},LB(c,2,'OVER HIS HEART',1.5)],actors=[AA(620,.7,emo(.3,'awe',1),gaze(.3,1250),gest(.8,'chest',1.8))])
# ---- L7 robe and bells
c=cu(7,'along','so')
SS(c,0,bg='temple',opt={},props=[PB(960,1.55,0),LB(c,0,'A BLUE ROBE',1.6)],actors=[])
SS(c,1,bg='temple',opt={},grade='joy',props=[PB(960,1.65,1),LB(c,1,'BELLS AND POMEGRANATES',1.25)],actors=[])
SS(c,2,bg='tabernacle',opt=TP,props=[LB(c,2,'THE BELLS RING',1.5)],actors=crowdx(A,120,900,n=7,rows=2,y0=850,s0=.7,face=.5,seed=4,focus=1500)+[AA(1450,-.7,emo(.3,'awe',1),gest(.8,'chest',1.4))])
# ---- L8 turban and plate
c=cu(8,'and','with')
SS(c,0,bg='temple',opt={},props=[GP(960,2.2,0),LB(c,0,'A TURBAN OF FINE LINEN',1.3)],actors=[])
SS(c,1,bg='temple',opt={},grade='glory',props=[GP(960,2.4,[[0,0],[1.4,1]]),LB(c,1,'A PLATE OF PURE GOLD',1.3)],actors=[])
SS(c,2,bg='temple',opt={},grade='glory',beams=[beam(960,.2,w=520,a=.55)],props=[GP(960,2.6,1),LB(c,2,'HOLY TO THE LORD',1.5)],actors=[])
# ---- L9 ordination
c=cu(9,'moses','dressed','he')
SS(c,0,bg='tabernacle',opt=dict(TP,glow=1),grade='glory',props=[LB(c,0,'THE DAY OF ORDINATION',1.3)],actors=cr(120,700,'hope',face=.5,seed=9,n=5,s0=.7)+[AA(1180,-.6,emo(.3,'awe',1),s=1.05),mose(1500,-.6)])
SS(c,1,bg='tabernacle',opt=TP,props=[BAS,LB(c,1,'WASHED WITH WATER',1.4)],actors=[mose(520,.7,emo(.2,'hope',1),gaze(.3,'Aaron')),AA(1380,-.6,emo(.4,'awe',1),gaze(.3,960))])
SS(c,2,bg='temple',opt={},grade='joy',props=[LB(c,2,'DRESSED IN NEW CLOTHES',1.3)],actors=[AA(620,.6,emo(.2,'joy',1),gest(.5,'chest',1.4),s=1.05)]+sons(930,150,3,.6))
SS(c,3,bg='temple',opt={},grade='glory',props=[{'t':'jar','x':1250,'y':950,'s':2.2},LB(c,3,'ANOINTED WITH OIL',1.4)],actors=[mose(700,.7,emo(.2,'awe',1),gest(.4,'reach',1.6)),AA(960,-.6,emo(.3,'awe',1),gaze(.3,'down'))])
# ---- L10 offerings
c=cu(10,'rams','bread','each','twilight','flour')
SS(c,0,bg='tabernacle',opt=TP,props=[{'t':'cow','x':960,'y':940,'s':1.6},LB(c,0,'A YOUNG BULL',1.5)],actors=[])
SS(c,1,bg='tabernacle',opt=TP,props=[{'t':'ram','x':960,'y':940,'s':1.7},LB(c,1,'RAMS',1.7)],actors=[])
SS(c,2,bg='tabernacle',opt=TP,props=[{'t':'bread','x':960,'y':950,'s':2.4},LB(c,2,'BREAD WITHOUT YEAST',1.3)],actors=[])
SS(c,3,bg='tabernacle',opt=TPD,props=[{'t':'baltar','x':1100,'y':960,'s':1.7,'fire':1},{'t':'lamb','x':560,'y':950,'s':1.7},LB(c,3,'A LAMB EACH MORNING',1.3)],actors=[])
SS(c,4,bg='tabernacle',opt=TPS,props=[{'t':'baltar','x':1100,'y':960,'s':1.7,'fire':1},{'t':'lamb','x':560,'y':950,'s':1.7},LB(c,4,'A LAMB AT TWILIGHT',1.3)],actors=[])
SS(c,5,bg='tabernacle',opt=TP,props=[{'t':'bowl','x':560,'y':950,'s':2.4},{'t':'jar','x':960,'y':950,'s':2.4},{'t':'jar','x':1360,'y':950,'s':2.2},LB(c,5,'FLOUR · OIL · WINE',1.4)],actors=[])
# ---- L11 promise
c=cu(11,'i','who')
SS(c,0,bg='sinai',opt=SN,grade='glory',actors=[mose(620,.8,emo(.2,'awe',1),gaze(.3,'up'))])
SS(c,1,bg='tabernacle',opt=dict(TP,glow=1),grade='glory',props=[LB(c,1,'I WILL DWELL AMONG THEM',1.3)],actors=crowdx(A,200,1100,n=9,rows=2,y0=850,s0=.7,face=.5,seed=11,mood=None,react=(.3,'joy'),focus=900))
SS(c,2,bg='camp',opt=DAWN,grade='joy',props=[LB(c,2,'WHO BROUGHT THEM OUT OF EGYPT',1.15)],actors=crowdx(A,260,1700,n=10,rows=3,y0=830,s0=.6,face=.3,seed=12,react=(.3,'joy'),hands_up=1.2))
# ---- L12 incense
c=cu(12,'standing','every','like')
SS(c,0,bg='temple',opt={},props=[INC(960,2.0,0),LB(c,0,'THE ALTAR OF INCENSE',1.3)],actors=[])
SS(c,1,bg='temple',opt={},props=[INC(1100,2.0,.4),LB(c,1,'RIGHT IN FRONT OF THE VEIL',1.2)],actors=[AA(560,.7,emo(.2,'awe',1),gaze(.3,1100))])
SS(c,2,bg='temple',opt={},grade='glory',props=[INC(960,2.2,1),LB(c,2,'EVERY MORNING AND EVENING',1.2)],actors=[AA(560,.7,emo(.3,'awe',1),gaze(.3,960),gest(.6,'bowlow',1.6))])
SS(c,3,bg='temple',opt={},grade='glory',props=[INC(960,2.2,1),LB(c,3,'LIKE A PRAYER RISING',1.4)],actors=[AA(560,.7,emo(.3,'joy',1),gaze(.3,'up'),gest(.6,'handsup',1.8))])
# ---- L13 census
c=cu(13,'every','rich','poor','everyone')
SS(c,0,bg='camp',opt=DAY,props=[LB(c,0,'A CENSUS',1.7)],actors=crowdx(A,200,1700,n=12,rows=3,y0=830,s0=.6,face=.3,seed=13,focus=960))
SS(c,1,bg='tabernacle',opt=TP,props=[SHK(960,2.8,[[0,.2],[2.5,1]]),LB(c,1,'HALF A SHEKEL OF SILVER',1.2)],actors=[P('hebWorker',500,face=.7,**merge(emo(.2,'joy',1),gest(.5,'reach',1.4)))])
SS(c,2,bg='tabernacle',opt=TP,props=[SHK(1250,2.4),LB(c,2,'THE RICH: NOT MORE',1.3)],actors=[P('heavyMan',620,face=.7,**merge(emo(.2,'joy',1),gest(.5,'reach',1.4)))])
SS(c,3,bg='tabernacle',opt=TP,props=[SHK(1250,2.4),LB(c,3,'THE POOR: NOT LESS',1.3)],actors=[P('elderBent',620,face=.7,**merge(emo(.2,'joy',1),gest(.5,'reach',1.4)))])
SS(c,4,bg='tabernacle',opt=dict(TP,glow=1),grade='joy',props=[LB(c,4,'ALL EQUAL BEFORE THE LORD',1.2)],actors=crowdx(A,200,1700,n=12,rows=3,y0=830,s0=.6,face=.3,seed=14,react=(.2,'joy')))
# ---- L14 basin
c=cu(14,'for','before','wash')
SS(c,0,bg='tabernacle',opt=TP,props=[BAS,LB(c,0,'A BRONZE BASIN',1.5)],actors=[mose(520,.7,emo(.2,'hope',1),gaze(.3,960),gest(.6,'point',1.6))])
SS(c,1,bg='tabernacle',opt=TP,props=[BAS,LB(c,1,'FOR WASHING',1.5)],actors=[])
SS(c,2,bg='tabernacle',opt=TP,props=[LB(c,2,'BEFORE ENTERING THE TENT',1.25)],actors=[AA(760,.7,emo(.3,'awe',1))]+sons(1000,170,2,.7))
SS(c,3,bg='tabernacle',opt=TP,props=[BAS,LB(c,3,'WASH HANDS AND FEET',1.3)],actors=[AA(640,.7,emo(.3,'awe',1),gaze(.3,960),gest(.6,'wring',1.8))])
# ---- L15 oil
c=cu(15,'cinnamon','it')
SS(c,0,bg='temple',opt={},grade='glory',props=[{'t':'jar','x':960,'y':960,'s':2.4},LB(c,0,'THE HOLY ANOINTING OIL',1.25)],actors=[])
SS(c,1,bg='temple',opt={},props=[{'t':'jar','x':640,'y':960,'s':2.0},{'t':'bowl','x':1050,'y':960,'s':2.0},{'t':'gems','x':1420,'y':960,'s':1.6},LB(c,1,'MYRRH · CINNAMON · CANE · CASSIA',1.05)],actors=[])
SS(c,2,bg='temple',opt={},grade='glory',props=[LB(c,2,'FOR THE TABERNACLE ONLY',1.3)],actors=[AA(620,.7,emo(.3,'awe',1),gest(.7,'shield',1.6))])
# ---- L16 Bezalel
c=cu(16,'see','filled','to')
SS(c,0,bg='tabernacle',opt=TP,props=[{'t':'planks','x':1300,'y':960,'s':1.5},LB(c,0,'WHO WOULD BUILD IT ALL?',1.35)],actors=[mose(560,.7,emo(.2,'hope',1),gaze(.3,1300),gest(.6,'shrug',1.8))])
SS(c,1,bg='sinai',opt=SD,props=[LB(c,1,'BEZALEL OF JUDAH',1.5)],actors=[mose(560,.7,emo(.2,'joy',1),gaze(.3,1180),gest(.5,'point',1.6)),P('heavyMan',1180,face=-.7,**merge(emo(.4,'awe',1)))])
SS(c,2,bg='sinai',opt=SN,grade='glory',beams=[beam(1180,.2,w=480,a=.55)],props=[LB(c,2,'FILLED WITH THE SPIRIT OF GOD',1.15)],actors=[P('heavyMan',1180,face=-.4,**merge(emo(.3,'awe',1),gaze(.3,'up'),gest(.6,'handsup',1.8)))])
SS(c,3,bg='tabernacle',opt=TP,props=[{'t':'gold','x':560,'y':950,'s':2.2},{'t':'silver','x':960,'y':950,'s':2.2},{'t':'planks','x':1380,'y':950,'s':1.2},LB(c,3,'GOLD · SILVER · BRONZE · WOOD',1.15)],actors=[])
# ---- L17 Oholiab and craftsmen
c=cu(17,'and','craftsman','weaver','carpenter','gifted')
SS(c,0,bg='tabernacle',opt=TP,props=[LB(c,0,'AND OHOLIAB',1.5)],actors=[P('heavyMan',700,face=.6,**merge(emo(.3,'joy',1))),P('thinMan',1100,face=-.6,**merge(emo(.5,'joy',1)))])
SS(c,1,bg='tabernacle',opt=dict(TP,glow=1),grade='glory',props=[LB(c,1,'WISDOM FOR ALL THE WORKERS',1.2)],actors=[P('thinMan',560,face=.5,**merge(emo(.3,'joy',1))),P('hebMother',960,face=0,**merge(emo(.4,'joy',1))),P('servant',1360,face=-.5,**merge(emo(.5,'joy',1)))])
SS(c,2,bg='tabernacle',opt=TP,props=[{'t':'gold','x':1300,'y':950,'s':2.0},LB(c,2,'EVERY CRAFTSMAN',1.4)],actors=[P('thinMan',640,face=.7,**merge(emo(.3,'joy',1),gest(.5,'point',1.4)))])
SS(c,3,bg='tabernacle',opt=TP,props=[{'t':'yarns','x':1300,'y':950,'s':2.2},LB(c,3,'EVERY WEAVER',1.5)],actors=[P('hebMother',640,face=.7,**merge(emo(.3,'joy',1),gest(.5,'reach',1.4)))])
SS(c,4,bg='tabernacle',opt=TP,props=[{'t':'planks','x':1300,'y':950,'s':1.4},LB(c,4,'EVERY CARPENTER',1.4)],actors=[P('servant',640,face=.7,**merge(emo(.3,'joy',1),gest(.5,'point',1.4)))])
SS(c,5,bg='tabernacle',opt=dict(TP,glow=1),grade='glory',beams=[beam(960,.2,w=900,a=.4)],props=[LB(c,5,'GIFTED BY GOD',1.5)],actors=[P('thinMan',560,face=.5,**merge(emo(.3,'joy',1))),P('hebMother',960,face=0,**merge(emo(.4,'joy',1))),P('servant',1360,face=-.5,**merge(emo(.5,'joy',1)))])
# ---- L18 sabbath
c=cu(18,'six','seventh','sign')
SS(c,0,bg='camp',opt=DAY,grade='glory',props=[LB(c,0,'THE SABBATH',1.7)],actors=[mose(620,.7,emo(.2,'hope',1),gaze(.3,'cam'),gest(.6,'reach',1.6))])
SS(c,1,bg='tabernacle',opt=TP,props=[{'t':'planks','x':1300,'y':950,'s':1.3},LB(c,1,'SIX DAYS YOU SHALL WORK',1.25)],actors=[P('hebWorker',640,face=.7,**merge(emo(.2,'joy',1),gest(.4,'chest',1.2)))])
SS(c,2,bg='camp',opt=DAWN,grade='joy',props=[LB(c,2,'THE SEVENTH: A DAY OF REST',1.2)],actors=[P('hebMother',560,face=.6,sit=[[0,1]],**merge(emo(.3,'relief',1))),P('hebWorker',900,face=.4,sit=[[0,1]],**merge(emo(.5,'relief',1))),P('childA',1250,s=.6,face=-.4,**merge(emo(.4,'joy',1)))])
SS(c,3,bg='sinai',opt=SD,grade='glory',props=[LB(c,3,'A SIGN BETWEEN GOD AND ISRAEL',1.1)],actors=[mose(620,.7,emo(.2,'awe',1),gaze(.3,'up'),gest(.6,'handsup',1.8))])
# ---- L19 tablets
c=cu(19,'he','written')
SS(c,0,bg='sinai',opt=SN,grade='glory',actors=[mose(620,.8,emo(.2,'awe',1),gaze(.3,'up'))])
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[TAB(1180,1,1.5),LB(c,1,'TWO TABLETS OF STONE',1.3)],actors=[mose(560,.7,emo(.2,'awe',1),gaze(.3,1180),gest(.7,'reach',1.8))])
SS(c,2,bg='sinai',opt=SN,grade='glory',beams=[beam(1180,.2,w=480,a=.6)],props=[TAB(1180,1,1.7),LB(c,2,'WRITTEN BY THE FINGER OF GOD',1.1)],actors=[])
# ---- L20 callback
c=cu(20,'why')
SS(c,0,bg='temple',opt={},grade='glory',actors=[AA(700,.5,emo(.2,'awe',1),gest(.5,'bowlow',1.6))])
SS(c,1,bg='temple',opt={},grade='glory',props=[GP(1180,1.8),LB(c,1,'WHY SUCH SPECIAL CLOTHES?',1.2)],actors=[AA(560,.7,emo(.3,'awe',1),gaze(.3,1180))])
# ---- cards (lines 21..29)
JD={'bg':'temple','opt':{},'props':[{'t':'breastplate','x':1300,'y':960,'s':1.1}],'actors':[{'char':'aaron','seed':.2,'s':1.0,'y':925,'x':620,'face':.6,'smile':.4}]}
JM={'bg':'tabernacle','opt':TP,'props':[{'t':'ephod','x':1400,'y':960,'s':1.0}],'actors':[{'char':'aaron','seed':.3,'s':1.0,'y':925,'x':720,'face':.6,'smile':.6}]}
JH={'bg':'tabernacle','opt':TP,'props':[{'t':'yarns','x':1400,'y':960,'s':1.4}],'actors':[{'char':'heavyMan','seed':.2,'s':1.0,'y':925,'x':720,'face':.6,'smile':.6}]}
JQ={'bg':'tabernacle','opt':TPD,'props':[{'t':'gold','x':1300,'y':930,'s':1.4}],'actors':[{'char':'hebWorker','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'tabernacle','opt':dict(TP,glow=1),'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[21],B[22],{'kind':'verse','ref':'EXODUS 28:36','text':'And thou shalt make a plate of pure gold, and grave upon it, like the engravings of a signet, HOLINESS TO THE LORD.'})
card(B[22],B[23],{'kind':'point','tag':'APPLICATION 1','head':'God cares how we come to Him','sub':'The holy clothes reminded Israel that God is holy. We come with respect and with love.','under':JD})
card(B[23],B[24],{'kind':'point','tag':'APPLICATION 2','head':'We are carried on God\'s heart','sub':'Aaron wore the twelve names over his heart. Jesus carries each one of us the same way.','under':JM})
card(B[24],B[25],{'kind':'point','tag':'APPLICATION 3','head':'God gives every person a gift','sub':'Bezalel was filled with God\'s Spirit for his work. God can use what you are good at.','under':JH})
card(B[25],B[26],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What gift has God given you?','under':JQ})
card(B[26],B[27],{'kind':'point','head':'You are loved,\nand you are carried.\nGod holds you close\nto His heart.','under':JN})
card(B[27],B[28],{'kind':'prayer'})
card(B[28],B[29],{'kind':'preview','day':'DAY 24','gen':'EXODUS 32–34','sub':'Israel builds a golden calf, and Moses pleads with God.'})
card(B[29],B[30],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day23.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day23.json','w'))
print(len(SC),'scenes; dur',DUR)
