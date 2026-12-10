# ===================== DAY 21 body (Exodus 20-24) =====================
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
# ---- L0 hook
c=cu(0,'altar','mountain','wrote');a=c[0]
SS(c,0,bg='sinai',opt=SD,props=[{'t':'pillars12','x':960,'y':940,'s':1.3,'g':[[0,0],[2.2,1]]}],actors=[mose(380,.6,emo(.2,'awe',1))])
SS(c,1,bg='sinai',opt=SDW,props=[{'t':'altar','x':1000,'y':940,'s':1.3,'fire':1}],actors=[mose(600,.7,emo(.2,'awe',1),gest(.5,'point',1.6))])
SS(c,2,bg='sinai',opt=SN,grade='dread',actors=[mose(560,.7,emo(.2,'awe',1),gaze(.3,'up'))])
SS(c,3,bg='sinai',opt=SN,grade='glory',props=[TAB(1050,[[0,0],[1.2,1]],1.6),LB(c,3,'TEN WORDS ON STONE',1.2)],actors=[mose(560,.8,emo(.2,'awe',1))])
# ---- L1
c=cu(1,'promise');a=c[0]
SS(c,0,bg='sinai',opt=SD,props=[TAB(1250,1,1.6),LB(c,0,'THE TEN COMMANDMENTS',1.2)],actors=[mose(700,.7,emo(.2,'awe',1),gest(.5,'point',1.8))])
SS(c,1,bg='sinai',opt=SDW,grade='joy',props=[LB(c,1,'ISRAEL’S PROMISE',1.3)],actors=cr(560,1700,'hope',hands=.5,face=.1))
card(B[2],B[3],{'kind':'title','day':'DAY 21','sub':'EXODUS 20–24  ·  THE TEN COMMANDMENTS'})
# ---- L3 recap
c=cu(3,'god');a=c[0]
SS(c,0,bg='sinai',opt=SDW,actors=walkers(CH[:6],-200,900,.1,5.0,s=.6,dx=60,y0=900))
SS(c,1,bg='sinai',opt=SN,grade='dread',actors=[A('mosesOld',s=.8,y=Y,x=[[0,300],[B[4]-c[1]-.3,1100]],face=.9,hold='rod',amp=.8,lin=['x'])])
# ---- L4 first commandments
c=cu(4,'shall','idols','misuse');a=c[0]
SS(c,0,bg='sinai',opt=SF,grade='glory',props=[LB(c,0,'I AM THE LORD YOUR GOD',1.2)],actors=[mose(600,.8,emo(.2,'awe',1),gaze(.3,'up'),gest(.6,'handsup',2.0))])
SS(c,1,bg='sinai',opt=SF,grade='glory',props=[TAB(1300,1,1.6),LB(c,1,'NO OTHER GODS',1.3)],actors=[mose(700,.7,emo(.2,'awe',1))])
SS(c,2,bg='sinai',opt=SF,props=[{'t':'idol','x':1350,'y':930,'s':2.6},LB(c,2,'NO IDOLS',1.4)],actors=[mose(700,.7,emo(.2,'worry',1),gest(.4,'point',1.6))])
SS(c,3,bg='sinai',opt=SF,props=[TAB(1300,1,1.6),LB(c,3,'HONOR HIS NAME',1.3)],actors=[mose(700,.7,emo(.2,'awe',1))])
# ---- L5 sabbath
c=cu(5,'six');a=c[0]
SS(c,0,bg='sinai',opt=SD,props=[TAB(1300,1,1.6),LB(c,0,'REMEMBER THE SABBATH',1.2)],actors=[mose(700,.7,emo(.2,'joy',1))])
SS(c,1,bg='camp',opt=DAY,props=[LB(c,1,'6 DAYS WORK · 1 DAY REST',1.2),{'t':'wheat','x':1450,'y':940,'s':1.2}],actors=[P('hebWorker',700,face=.9,**merge(emo(.3,'joy',1),gest(.6,'point',1.6))),P('hebMother',1000,s=.95,face=.2,sit=[[0,1]],**merge(emo(.3,'relief',1)))])
# ---- L6 relationships
c=cu(6,'murder','steal','covet');a=c[0]
SS(c,0,bg='camp',opt=DAWN,grade='joy',props=[LB(c,0,'HONOR YOUR PARENTS',1.3)],actors=[P('elderBent',760,s=1.0,face=.6,**merge(emo(.3,'joy',1))),P('childA',1050,s=.7,face=-.6,**merge(emo(.4,'joy',1),gest(.7,'handsup',1.6)))])
SS(c,1,bg='sinai',opt=SF,props=[TAB(1300,1,1.6),LB(c,1,'NO MURDER · NO ADULTERY',1.1)],actors=[mose(700,.7,emo(.2,'worry',1))])
SS(c,2,bg='sinai',opt=SF,props=[TAB(1300,1,1.6),LB(c,2,'NO STEALING · NO LYING',1.2)],actors=[mose(700,.7,emo(.2,'worry',1),gest(.6,'point',1.6))])
SS(c,3,bg='sinai',opt=SF,props=[TAB(1300,1,1.6),LB(c,3,'DO NOT COVET',1.4)],actors=[mose(700,.7,emo(.2,'awe',1))])
# ---- L7 fear
c=cu(7,'trembled','said');a=c[0]
SS(c,0,bg='sinai',opt=SN,grade='dread',roll=1.4,actors=cr(500,1400,'worry',face=.5,seed=7,n=6,s0=.75))
a=c[1]
SS(c,1,bg='sinai',opt=SN,grade='dread',shake=[[0,2],[c[2]-a,5]],props=[LB(c,1,'THEY TREMBLED',1.3)],actors=[P('hebMother',560,face=.5,**merge(cower(.2))),P('hebWorker',860,face=.5,**merge(emo(.3,'fear',1),gest(.6,'facehands',2.0))),P('childA',1500,s=.6,face=-.5,**merge(emo(.3,'fear',1)))])
a=c[2]
SS(c,2,bg='sinai',opt=SN,grade='dread',props=[LB(c,2,'YOU SPEAK TO US',1.3)],actors=[P('hebWorker',700,face=.7,**merge(emo(.2,'plead',1),gest(.5,'plead',2.0))),P('hebMother',1000,s=.95,face=.7,**merge(emo(.3,'fear',1))),mose(1450,-.7,emo(.3,'worry',.9))])
# ---- L8 do not be afraid
c=cu(8,'but');a=c[0]
SS(c,0,bg='sinai',opt=SF,props=[LB(c,0,'DO NOT BE AFRAID',1.3)],actors=[mose(1000,-.5,emo(.2,'hope',1),gest(.5,'plead',2.0)),P('hebMother',560,face=.8,**merge(emo(.3,'worry',1))),P('hebWorker',320,face=.8,**merge(emo(.4,'worry',1)))])
SS(c,1,bg='sinai',opt=SN,sil=1,grade='dread',actors=[A('mosesOld',s=.8,y=Y,x=[[0,300],[B[9]-c[1]-.3,1250]],face=.9,hold='rod',amp=.8,lin=['x'])])
# ---- L9 servants and stranger
c=cu(9,'free','stranger');a=c[0]
SS(c,0,bg='camp',opt=DAY,props=[LB(c,0,'TREAT SERVANTS FAIRLY',1.2)],actors=[P('servant',700,face=.8,**merge(emo(.3,'relief',1))),P('elder',1050,face=-.8,**merge(emo(.3,'joy',1),gest(.6,'point',1.6)))])
SS(c,1,bg='camp',opt=DAY,grade='joy',props=[LB(c,1,'FREE IN THE 7TH YEAR',1.3)],actors=[P('servant',760,face=.6,**merge(emo(.3,'joy',1),gest(.4,'handsup',2.2))),P('elder',1050,face=-.8,**merge(emo(.3,'joy',1)))])
SS(c,2,bg='camp',opt=DAY,props=[LB(c,2,'CARE FOR THE STRANGER',1.2)],actors=[P('hebWorker',700,face=.8,**merge(emo(.3,'joy',1),gest(.5,'plead',1.6))),P('man',1050,face=-.8,**merge(emo(.3,'worry',1)))])
# ---- L10 fairness
c=cu(10,'animal','widows','charge');a=c[0]
SS(c,0,bg='camp',opt=DAY,props=[LB(c,0,'MAKE IT RIGHT',1.4)],actors=[P('thinMan',700,face=.8,sit=[[0,1]],**merge(emo(.3,'worry',1))),P('heavyMan',1050,face=-.8,**merge(emo(.3,'worry',1),gest(.6,'plead',1.6)))])
SS(c,1,bg='camp',opt=DAY,props=[{'t':'cow','x':1250,'y':930,'s':1.2},LB(c,1,'THE OWNER MUST PAY',1.2)],actors=[P('heavyMan',760,face=.8,**merge(emo(.3,'worry',1),gest(.5,'plead',1.6))),P('thinMan',1000,face=-.8,**merge(emo(.3,'worry',1)))])
SS(c,2,bg='camp',opt=DAY,grade='joy',props=[LB(c,2,'PROTECT WIDOWS AND ORPHANS',1.1)],actors=[P('hebMother',760,face=.6,**merge(emo(.3,'relief',1))),P('childA',1000,s=.7,face=.6,**merge(emo(.4,'relief',1))),P('elder',1300,face=-.8,**merge(emo(.3,'hope',1),gest(.6,'point',1.6)))])
SS(c,3,bg='camp',opt=DAY,props=[LB(c,3,'DO NOT CHARGE THE POOR',1.2),{'t':'gold','x':1250,'y':940,'s':1.0}],actors=[P('hebWorker',700,face=.8,**merge(emo(.3,'worry',1),gest(.5,'plead',1.6))),P('heavyMan',1000,face=-.8,**merge(emo(.3,'joy',1),gest(.6,'handsup',1.6)))])
# ---- L11 sabbath year and feasts
c=cu(11,'three');a=c[0]
SS(c,0,bg='camp',opt=DAWN,props=[LB(c,0,'LET THE LAND REST',1.3),{'t':'wheat','x':1400,'y':940,'s':1.3}],actors=[P('hebMother',700,s=.95,face=.8,**merge(emo(.3,'joy',1))),P('childA',950,s=.65,face=.8,**merge(emo(.4,'joy',1)))])
SS(c,1,bg='camp',opt=DAY,grade='joy',props=[LB(c,1,'THREE FEASTS A YEAR',1.3)],actors=cr(500,1500,'joy',face=.1,seed=11,hands=.7,n=8,s0=.75))
# ---- L12 angel
c=cu(12,'listen');a=c[0]
SS(c,0,bg='sinai',opt=SD,grade='glory',beams=[beam(1100,.3,w=520,a=.5)],props=[LB(c,0,'AN ANGEL TO GUARD YOU',1.3)],actors=[mose(600,.7,emo(.2,'awe',1),gaze(.3,'up')),A('angel',s=.9,y=520,x=1150,face=-.6)])
SS(c,1,bg='sinai',opt=SD,grade='glory',actors=[mose(800,.7,emo(.2,'hope',1),gaze(.3,'up'))])
# ---- L13 the people agree
c=cu(13,'they');a=c[0]
SS(c,0,bg='sinai',opt=SD,actors=[A('mosesOld',s=.9,y=Y,x=[[0,300],[3.0,760]],face=.9,hold='rod',amp=.8,lin=['x'],**merge(emo(.2,'hope',1)))]+cr(1100,1750,'hope',face=-.4,seed=13,n=5,s0=.7))
SS(c,1,bg='sinai',opt=SD,grade='joy',props=[LB(c,1,'WE WILL DO IT',1.4)],actors=cr(500,1700,'joy',face=.1,seed=14,hands=.8,n=8,s0=.75))
# ---- L14 altar and twelve stones
c=cu(14,'early','altar','twelve');a=c[0]
SS(c,0,bg='camp',opt=DAY,props=[{'t':'scroll','x':1150,'y':940,'s':.9,'g':[[0,.1],[1.4,1]]},{'t':'bowl','x':1500,'y':940,'s':1.0}],actors=[P('mosesOld',700,face=.8,sit=[[0,1]],**merge(emo(.3,'awe',1)))])
SS(c,1,bg='sinai',opt=SDW,grade='joy',actors=[mose(700,.6,emo(.2,'hope',1),gaze(.3,'up'))])
SS(c,2,bg='sinai',opt=SDW,props=[{'t':'altar','x':1000,'y':940,'s':1.4,'fire':[[0,0],[1.5,0]]},LB(c,2,'AN ALTAR',1.5)],actors=[mose(600,.8,emo(.2,'awe',1),gest(.5,'point',1.6))])
SS(c,3,bg='sinai',opt=SDW,props=[{'t':'altar','x':400,'y':940,'s':1.0},{'t':'pillars12','x':1050,'y':940,'s':1.1,'g':[[0,0],[2.5,1]]},LB(c,3,'12 STONES · 12 TRIBES',1.2)],actors=[mose(260,.7,emo(.2,'awe',1))])
# ---- L15 sacrifices, blood, book
c=cu(15,'moses','then');a=c[0]
SS(c,0,bg='sinai',opt=SDW,props=[{'t':'altar','x':1000,'y':940,'s':1.4,'fire':1},{'t':'lamb','x':1450,'y':940,'s':1.1}],actors=[P('servant',640,face=.8,**merge(emo(.3,'awe',1))),P('servant2',860,face=.8,**merge(emo(.3,'awe',1)))])
SS(c,1,bg='sinai',opt=SDW,props=[{'t':'altar','x':1000,'y':940,'s':1.4,'fire':1},{'t':'basin','x':560,'y':950,'s':1.5,'g':1},LB(c,1,'HALF THE BLOOD ON THE ALTAR',1.1)],actors=[mose(720,.8,emo(.2,'awe',1),gest(.6,'point',1.8))])
SS(c,2,bg='sinai',opt=SDW,props=[{'t':'scroll','x':1150,'y':950,'s':1.2,'g':[[0,.2],[1.2,1]]},LB(c,2,'THE BOOK OF THE COVENANT',1.2)],actors=[mose(700,.8,emo(.2,'awe',1),gest(.5,'handsup',2.0))]+cr(1350,1750,'hope',face=-.4,seed=15,n=4,s0=.6))
# ---- L16 blood of the covenant
c=cu(16,'then');a=c[0]
SS(c,0,bg='sinai',opt=SDW,grade='joy',actors=cr(500,1700,'joy',face=.1,seed=16,hands=.8,n=8,s0=.75))
SS(c,1,bg='sinai',opt=SDW,grade='glory',props=[{'t':'basin','x':1350,'y':950,'s':1.5,'g':1},LB(c,1,'THE BLOOD OF THE COVENANT',1.2)],actors=[mose(780,.8,emo(.2,'awe',1),gest(.5,'handsup',2.0)),P('hebMother',1000,s=.9,face=-.6,kneel=[[0,0],[.8,1]],**merge(emo(.3,'hope',1))),P('hebWorker',1150,s=.9,face=-.6,kneel=[[0,0],[1.0,1]],**merge(emo(.3,'hope',1)))])
# ---- L17 seeing God
c=cu(17,'seventy','saw','sapphire','ate');a=c[0]
SS(c,0,bg='sinai',opt=SD,actors=[A('mosesOld',s=.8,y=Y,x=[[0,300],[B[18]-a,900]],face=.9,hold='rod',amp=.8,lin=['x']),A('aaron',s=.8,y=Y,x=[[0,160],[B[18]-a,760]],face=.9,amp=.8,lin=['x'])])
SS(c,1,bg='sinai',opt=SD,props=[LB(c,1,'70 ELDERS',1.4)],actors=[mose(600,.8,emo(.2,'awe',1)),P('aaron',800,face=.8,**merge(emo(.3,'awe',1))),P('elder',1000,face=.8,**merge(emo(.3,'awe',1))),P('elder2',1200,face=.8,**merge(emo(.3,'awe',1))),P('jethro',1400,face=.8,**merge(emo(.3,'awe',1)))])
SS(c,2,bg='sinai',opt=SN,grade='glory',beams=[beam(1100,.2,w=720,a=.7)],sym=[{'k':'lamp','t0':.3,'t1':c[3]-c[2]-.3,'x':1100,'y':320,'s':1.2}],actors=[mose(560,.8,emo(.2,'awe',1),gaze(.3,'up')),P('aaron',760,face=.8,**merge(emo(.3,'awe',1),gaze(.3,'up'))),P('elder',960,face=.8,**merge(emo(.3,'awe',1),gaze(.3,'up')))])
SS(c,3,bg='sinai',opt=dict(SD,sky='day'),grade='glory',props=[LB(c,3,'CLEAR AS THE SKY',1.3)],actors=[mose(600,.8,emo(.2,'awe',1),gaze(.3,'up')),P('aaron',800,face=.8,**merge(emo(.3,'awe',1),gaze(.3,'up'))),P('elder',1000,face=.8,**merge(emo(.3,'awe',1),gaze(.3,'up')))])
SS(c,4,bg='sinai',opt=SDW,grade='joy',props=[{'t':'bread','x':960,'y':960,'s':1.4},{'t':'cup','x':1150,'y':960,'s':1.4}],actors=[P('mosesOld',620,face=.6,sit=[[0,1]],**merge(emo(.3,'joy',1))),P('aaron',800,face=.6,sit=[[0,1]],**merge(emo(.3,'joy',1))),P('elder',1300,face=-.6,sit=[[0,1]],**merge(emo(.3,'joy',1))),P('elder2',1480,face=-.6,sit=[[0,1]],**merge(emo(.3,'joy',1)))])
# ---- L18 come up
c=cu(18,'come','tablets');a=c[0]
SS(c,0,bg='sinai',opt=SN,grade='glory',beams=[beam(1100,.2,w=600,a=.6)],actors=[mose(600,.7,emo(.2,'awe',1),gaze(.3,'up'))])
SS(c,1,bg='sinai',opt=SN,grade='glory',actors=[mose(700,.7,emo(.2,'hope',1),gaze(.3,'up'),gest(.6,'handsup',1.8))])
SS(c,2,bg='sinai',opt=SN,grade='glory',props=[TAB(1200,[[0,0],[1.2,1]],1.6),LB(c,2,'TABLETS OF STONE',1.3)],actors=[mose(600,.8,emo(.2,'awe',1))])
# ---- L19 up with Joshua, six days
c=cu(19,'glory','six','seventh');a=c[0]
SS(c,0,bg='sinai',opt=SD,actors=[A('mosesOld',s=.8,y=Y,x=[[0,300],[c[1]-a,900]],face=.9,hold='rod',amp=.8,lin=['x']),A('reuben',s=.8,y=Y,x=[[0,160],[c[1]-a,760]],face=.9,amp=.8,lin=['x'])])
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[LB(c,1,'THE GLORY OF THE LORD',1.3)],actors=[mose(700,.8,emo(.2,'awe',1),gaze(.3,'up')),P('reuben',520,s=.9,face=.8,**merge(emo(.3,'awe',1),gaze(.3,'up')))])
SS(c,2,bg='sinai',opt=dict(SD,cloudk=1.8),props=[LB(c,2,'6 DAYS OF CLOUD',1.4)],actors=[mose(700,.8,emo(.2,'awe',1)),P('reuben',520,s=.9,face=.8,**merge(emo(.3,'awe',1)))])
SS(c,3,bg='sinai',opt=SN,sil=1,grade='dread',props=[LB(c,3,'DAY 7',1.5)],actors=[A('mosesOld',s=.8,y=Y,x=[[0,700],[B[20]-c[3]-.3,1200]],face=.9,hold='rod',amp=.8,lin=['x'])])
# ---- L20 forty days
c=cu(20,'consuming','forty');a=c[0]
SS(c,0,bg='sinai',opt=SN,grade='dread',actors=cr(500,1500,'worry',face=.4,seed=20,n=6,s0=.75))
SS(c,1,bg='sinai',opt=SN,grade='dread',props=[LB(c,1,'A CONSUMING FIRE',1.3)],actors=cr(500,1500,'awe',face=.4,seed=21,n=6,s0=.75))
SS(c,2,bg='sinai',opt=dict(SN,cloudk=1.4),grade='glory',props=[LB(c,2,'40 DAYS AND 40 NIGHTS',1.3)],actors=[mose(700,.8,emo(.2,'awe',1),gaze(.3,'up'))])
# ---- cards (lines 21..29)
JD={'bg':'sinai','opt':SD,'actors':[{'char':'mosesOld','seed':.2,'s':1.0,'y':925,'x':700,'face':.6,'smile':.3,'hold':'rod'}],'props':[{'t':'tablets','x':1250,'y':930,'s':1.4,'a':1}]}
JM={'bg':'camp','opt':DAWN,'actors':[{'char':'hebMother','seed':.3,'s':1.0,'y':925,'x':720,'face':.6,'smile':.6},{'char':'childA','seed':.5,'s':.6,'y':925,'x':960,'face':.6,'smile':.8}]}
JH={'bg':'camp','opt':DAY,'actors':[{'char':'hebMother','seed':.3,'s':1.0,'y':925,'x':760,'face':.7,'smile':.5},{'char':'childA','seed':.5,'s':.6,'y':925,'x':1000,'face':.7},{'char':'elderBent','seed':.6,'s':.9,'y':925,'x':1250,'face':-.7,'smile':.4}]}
JQ={'bg':'sinai','opt':SDW,'props':[{'t':'tablets','x':1300,'y':930,'s':1.5,'a':0}],'actors':[{'char':'hebWorker','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'sinai','opt':SD,'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[21],B[22],{'kind':'verse','ref':'EXODUS 24:7','text':'All that the Lord hath said will we do, and be obedient.'})
card(B[22],B[23],{'kind':'point','tag':'APPLICATION 1','head':'God’s rules are given in love','sub':'Love God first, then love the people around you.','under':JD})
card(B[23],B[24],{'kind':'point','tag':'APPLICATION 2','head':'God cares for the poor, the stranger and the weak','sub':'How can you care for someone in need today?','under':JM})
card(B[24],B[25],{'kind':'point','tag':'APPLICATION 3','head':'God wants to walk with us','sub':'Not just rules. A close relationship. Trust Him.','under':JH})
card(B[25],B[26],{'kind':'point','tag':'A QUESTION FOR YOU','head':'Which of the ten commandments is hardest for you?','under':JQ})
card(B[26],B[27],{'kind':'point','head':'You are never alone.\nGod is near,\nand He wants to be close to you.','under':JN})
card(B[27],B[28],{'kind':'prayer'})
card(B[28],B[29],{'kind':'preview','day':'DAY 22','gen':'EXODUS 25–27','sub':'A special tent, where God will live among His people.'})
card(B[29],B[30],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day21.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day21.json','w'))
print(len(SC),'scenes; dur',DUR)
