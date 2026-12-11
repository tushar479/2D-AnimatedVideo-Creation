# ===================== DAY 22 body (Exodus 25-27) =====================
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
# ---- L0 hook: God wants to live with His people
c=cu(0,'house','needed','wanted')
SS(c,0,bg='sinai',opt=SN,grade='glory',actors=[mose(560,.8,emo(.2,'awe',1),gaze(.3,'up'),gest(.7,'handsup',1.8))])
SS(c,1,bg='tabernacle',opt=TP,props=[LB(c,1,'A HOUSE FOR GOD',1.4)],actors=[mose(520,.7,emo(.2,'awe',1),gaze(.2,1180),gest(.6,'point',1.6))])
SS(c,2,bg='sinai',opt=SD,actors=[mose(700,.6,emo(.2,'hope',1),gest(.5,'shrug',1.8),gaze(.3,'cam'))])
SS(c,3,bg='tabernacle',opt=dict(TP,glow=1),grade='joy',props=[LB(c,3,'TO LIVE WITH HIS PEOPLE',1.2)],actors=cr(300,1000,'joy',face=.5,seed=3,n=6,s0=.7)+cr(1450,1800,'joy',face=-.5,seed=4,n=3,s0=.65))
# ---- L1
c=cu(1,'inside')
SS(c,0,bg='tabernacle',opt=TP,props=[LB(c,0,'WHAT DID ISRAEL BUILD?',1.3)],actors=cr(420,1050,'hope',face=.5,seed=5,n=6,s0=.7))
SS(c,1,bg='temple',opt={},grade='glory',props=[ar(960,1.5,.8),LB(c,1,'WHAT WAS INSIDE?',1.5)],actors=[])
card(B[2],B[3],{'kind':'title','day':'DAY 22','sub':'EXODUS 25–27  ·  A HOUSE FOR GOD'})
# ---- L3 recap
c=cu(3,'now')
SS(c,0,bg='sinai',opt=SD,grade='joy',props=[TAB(1250,1,1.4),LB(c,0,'WE WILL OBEY',1.4)],actors=cr(300,1000,'joy',face=.3,seed=6,hands=.5,n=6,s0=.7))
SS(c,1,bg='sinai',opt=SN,grade='dread',actors=[mose(620,.8,emo(.2,'awe',1),gaze(.3,'up'))])
# ---- L4 offerings
c=cu(4,'gold','blue','fine','acacia','oil')
SS(c,0,bg='sinai',opt=SN,grade='glory',props=[LB(c,0,'AN OFFERING',1.5)],actors=[mose(560,.8,emo(.2,'hope',1),gaze(.3,'up'),gest(.9,'beckon',1.8))])
SS(c,1,bg='sinai',opt=SD,props=[{'t':'gold','x':620,'y':960,'s':3.2},{'t':'silver','x':1080,'y':960,'s':3.2},LB(c,1,'GOLD · SILVER · BRONZE',1.3)],actors=[P('hebWorker',1500,face=-.6,**merge(emo(.2,'joy',1),gest(.4,'chest',1.4)))])
SS(c,2,bg='sinai',opt=SD,props=[{'t':'yarns','x':960,'y':950,'s':2.4},LB(c,2,'BLUE · PURPLE · SCARLET',1.3)],actors=[P('hebMother',420,face=.7,**merge(emo(.2,'joy',1),gest(.4,'reach',1.4)))])
SS(c,3,bg='sinai',opt=SD,props=[{'t':'lamb','x':1200,'y':950,'s':2.0,'goat':1},LB(c,3,'FINE LINEN · GOAT HAIR',1.3)],actors=[P('thinMan',640,face=.7,**merge(emo(.2,'joy',1),gest(.4,'point',1.4)))])
SS(c,4,bg='sinai',opt=SD,props=[{'t':'acacia','x':1100,'y':940,'s':1.6},{'t':'planks','x':1580,'y':940,'s':1.1},LB(c,4,'ACACIA WOOD',1.5)],actors=[P('heavyMan',560,face=.7,**merge(emo(.2,'joy',1),gest(.4,'chest',1.4)))])
SS(c,5,bg='sinai',opt=SD,props=[{'t':'jar','x':560,'y':950,'s':2.4},{'t':'bowl','x':960,'y':950,'s':2.6},{'t':'gems','x':1400,'y':950,'s':2.2},LB(c,5,'OIL · SPICES · PRECIOUS STONES',1.2)],actors=[])
# ---- L5 willing heart
c=cu(5,'then','sanctuary')
SS(c,0,bg='camp',opt=DAY,grade='joy',props=[LB(c,0,'EVERYONE WHOSE HEART IS WILLING',1.15),{'t':'heart','x':960,'y':420,'s':1.3,'a':1}],actors=[P('hebMother',640,face=.7,**merge(emo(.2,'joy',1),gest(.5,'chest',1.6))),P('hebWorker',900,face=.7,**merge(emo(.3,'joy',1),gest(.8,'reach',1.4))),P('childA',1180,s=.65,face=-.7,**merge(emo(.4,'joy',1),gest(1.0,'reach',1.4)))])
SS(c,1,bg='sinai',opt=SN,grade='glory',actors=[mose(620,.8,emo(.2,'awe',1),gaze(.3,'up'))])
SS(c,2,bg='temple',opt={},grade='glory',props=[ar(1150,1.3,.6),LB(c,2,'A SANCTUARY',1.5)],actors=[mose(520,.7,emo(.2,'awe',1),gaze(.3,1150),gest(.7,'handsup',1.8))])
# ---- L6 pattern
c=cu(6,'pattern')
SS(c,0,bg='sinai',opt=SN,grade='glory',actors=[mose(620,.8,emo(.2,'awe',1),gaze(.3,'up'))])
SS(c,1,bg='sinai',opt=SN,grade='glory',props=[LB(c,1,'THE PATTERN FROM THE MOUNTAIN',1.2),ar(1250,.9,1,950)],actors=[mose(620,.8,emo(.2,'awe',1),gaze(.3,1250),gest(.7,'point',1.8))])
# ---- L7 ark
c=cu(7,'covered','rings','poles')
SS(c,0,bg='temple',opt={},props=[{'t':'planks','x':1000,'y':960,'s':1.5},LB(c,0,'THE ARK · ACACIA WOOD',1.3)],actors=[P('thinMan',560,face=.7,**merge(emo(.2,'awe',1),gaze(.3,1000)))])
SS(c,1,bg='temple',opt={},grade='glory',props=[ar(960,1.6,.6),LB(c,1,'COVERED WITH PURE GOLD',1.3)],actors=[])
SS(c,2,bg='temple',opt={},props=[ar(960,1.7,.3),LB(c,2,'GOLD RINGS',1.5)],actors=[P('hebWorker',420,face=.7,**merge(emo(.2,'awe',1),gest(.5,'point',1.6)))])
SS(c,3,bg='temple',opt={},props=[ar(960,1.4,.3,930),LB(c,3,'POLES TO CARRY IT',1.4)],actors=[P('servant',480,s=1.0,face=.7,**merge(emo(.2,'joy',1))),P('servant2',1450,s=1.0,face=-.7,**merge(emo(.2,'joy',1)))])
# ---- L8 testimony
c=cu(8,'tablets')
SS(c,0,bg='temple',opt={},grade='glory',props=[ar(1100,1.5,.5),LB(c,0,'THE TESTIMONY',1.5)],actors=[mose(520,.7,emo(.2,'awe',1),gaze(.3,1100),gest(.6,'bowlow',1.8))])
SS(c,1,bg='temple',opt={},grade='glory',props=[TAB(960,1,1.8),LB(c,1,'THE TWO STONE TABLETS',1.3)],actors=[])
# ---- L9 mercy seat
c=cu(9,'mercy','cherub','facing')
SS(c,0,bg='temple',opt={},props=[ar(960,1.9,.4),LB(c,0,'A COVER OF PURE GOLD',1.3)],actors=[])
SS(c,1,bg='temple',opt={},grade='glory',props=[ar(960,1.9,.8),LB(c,1,'THE MERCY SEAT',1.5)],actors=[])
SS(c,2,bg='temple',opt={},grade='glory',props=[ar(960,2.1,.8),LB(c,2,'TWO GOLDEN CHERUBIM',1.3)],actors=[])
SS(c,3,bg='temple',opt={},grade='glory',props=[ar(960,2.1,1),LB(c,3,'FACING EACH OTHER',1.4)],actors=[])
# ---- L10 meet
c=cu(10,'between','speak')
SS(c,0,bg='temple',opt={},grade='glory',props=[ar(1100,1.7,[[0,.3],[2.0,1]]),LB(c,0,'ABOVE THE MERCY SEAT',1.3)],actors=[mose(520,.7,emo(.2,'awe',1),gaze(.3,1100))])
SS(c,1,bg='temple',opt={},grade='glory',beams=[beam(1100,.2,w=520,a=.6)],props=[ar(1100,1.7,1),LB(c,1,'BETWEEN THE CHERUBIM',1.3)],actors=[mose(520,.7,emo(.2,'awe',1),gaze(.3,1100),gest(.6,'bowlow',1.8))])
SS(c,2,bg='temple',opt={},grade='glory',beams=[beam(1100,.2,w=520,a=.6)],props=[ar(1100,1.7,1),LB(c,2,'I WILL SPEAK TO YOU',1.4)],actors=[mose(520,.7,emo(.2,'hope',1),gaze(.3,1100),gest(.5,'reach',1.6))])
# ---- L11 table
c=cu(11,'bread')
SS(c,0,bg='temple',opt={},props=[{'t':'tabtable','x':960,'y':960,'s':1.9,'g':0},LB(c,0,'A TABLE OF GOLD',1.5)],actors=[P('thinMan',520,face=.7,**merge(emo(.2,'awe',1),gaze(.3,960)))])
SS(c,1,bg='temple',opt={},grade='joy',props=[{'t':'tabtable','x':960,'y':960,'s':1.9,'g':[[0,0],[2.2,1]]},LB(c,1,'BREAD OF THE PRESENCE',1.3)],actors=[P('aaron',520,face=.7,**merge(emo(.2,'joy',1),gaze(.3,960),gest(.6,'bowlow',1.6)))])
# ---- L12 lampstand
c=cu(12,'six','seven','flowers')
SS(c,0,bg='temple',opt={},props=[{'t':'menorah','x':960,'y':960,'s':2.1},LB(c,0,'A LAMPSTAND OF PURE GOLD',1.2)],actors=[P('hebWorker',520,face=.7,**merge(emo(.2,'awe',1),gaze(.3,960)))])
SS(c,1,bg='temple',opt={},props=[{'t':'menorah','x':960,'y':960,'s':2.3},LB(c,1,'SIX BRANCHES · THREE EACH SIDE',1.1)],actors=[])
SS(c,2,bg='temple',opt={},grade='glory',props=[{'t':'menorah','x':960,'y':960,'s':2.3},LB(c,2,'SEVEN LAMPS',1.5)],actors=[P('hebWorker',520,face=.7,**merge(emo(.2,'joy',1),gest(.4,'point',1.4)))])
SS(c,3,bg='temple',opt={},grade='joy',props=[{'t':'menorah','x':960,'y':960,'s':2.5},LB(c,3,'ALMOND BLOSSOMS',1.4)],actors=[])
# ---- L13 curtains
c=cu(13,'cherubim','goat','ram')
SS(c,0,bg='tabernacle',opt=TP,props=[{'t':'yarns','x':700,'y':960,'s':1.5},LB(c,0,'TEN CURTAINS OF FINE LINEN',1.2)],actors=[P('hebMother',1400,face=-.7,**merge(emo(.2,'joy',1),gest(.4,'reach',1.4)))])
SS(c,1,bg='temple',opt={},props=[{'t':'ark','x':960,'y':960,'s':1.5,'g':.6},LB(c,1,'GOLDEN CHERUBIM STITCHED IN',1.15)],actors=[])
SS(c,2,bg='tabernacle',opt=TP,props=[{'t':'lamb','x':1000,'y':940,'s':1.6,'goat':1},LB(c,2,'A COVERING OF GOAT HAIR',1.2)],actors=[P('thinMan',560,face=.7,**merge(emo(.2,'joy',1),gest(.4,'point',1.4)))])
SS(c,3,bg='tabernacle',opt=TP,props=[{'t':'ram','x':1000,'y':940,'s':1.6},LB(c,3,'AND RAM SKINS',1.4)],actors=[P('thinMan',560,face=.7,**merge(emo(.2,'joy',1),gest(.4,'point',1.4)))])
# ---- L14 walls, veil, most holy
c=cu(14,'inside','where')
SS(c,0,bg='tabernacle',opt=TP,props=[{'t':'planks','x':1000,'y':960,'s':1.6},LB(c,0,'FRAMES COVERED WITH GOLD',1.2)],actors=[P('heavyMan',560,face=.7,**merge(emo(.2,'joy',1),gest(.4,'point',1.4)))])
SS(c,1,bg='temple',opt={},props=[LB(c,1,'THE VEIL',1.6)],actors=[P('aaron',700,face=.7,**merge(emo(.2,'awe',1),gaze(.3,'up')))])
SS(c,2,bg='temple',opt={},grade='glory',props=[ar(960,1.4,1),LB(c,2,'THE MOST HOLY PLACE',1.3)],actors=[P('aaron',520,face=.7,**merge(emo(.2,'awe',1),gest(.5,'bowlow',1.8)))])
# ---- L15 altar
c=cu(15,'covered','horn','poles')
SS(c,0,bg='tabernacle',opt=TP,props=[{'t':'planks','x':1300,'y':960,'s':1.4},LB(c,0,'THE ALTAR OF ACACIA WOOD',1.2)],actors=[P('servant',600,face=.7,**merge(emo(.2,'awe',1),gest(.4,'point',1.4)))])
SS(c,1,bg='tabernacle',opt=TP,props=[{'t':'baltar','x':960,'y':960,'s':2.0,'fire':0},LB(c,1,'COVERED WITH BRONZE',1.3)],actors=[])
SS(c,2,bg='tabernacle',opt=TP,props=[{'t':'baltar','x':960,'y':960,'s':2.2,'fire':1},LB(c,2,'A HORN AT EACH CORNER',1.2)],actors=[P('servant',500,face=.7,**merge(emo(.2,'awe',1),gest(.4,'point',1.4)))])
SS(c,3,bg='tabernacle',opt=TP,props=[{'t':'baltar','x':960,'y':960,'s':1.8,'fire':1},LB(c,3,'POLES TO CARRY IT',1.3)],actors=[P('servant',420,face=.7,**merge(emo(.2,'joy',1))),P('servant2',1500,face=-.7,**merge(emo(.2,'joy',1)))])
# ---- L16 courtyard
c=cu(16,'hung','gate')
SS(c,0,bg='tabernacle',opt=TP,props=[LB(c,0,'CURTAINS OF FINE LINEN',1.3)],actors=[P('hebWorker',500,face=.7,**merge(emo(.2,'joy',1),gest(.5,'point',1.6)))])
SS(c,1,bg='tabernacle',opt=TP,props=[LB(c,1,'BRONZE POSTS · SILVER HOOKS',1.2)],actors=[P('hebWorker',500,face=.7,**merge(emo(.2,'joy',1),gest(.5,'reach',1.6)))])
SS(c,2,bg='tabernacle',opt=dict(TP,glow=1),grade='joy',props=[LB(c,2,'ONE GATE',1.5)],actors=walkers(['hebWorker','hebMother','childA'],100,1130,.1,(c[3]-c[2]-.3),s=.8,dx=110,y0=930))
# ---- L17 oil
c=cu(17,'pure','kept')
SS(c,0,bg='sinai',opt=SN,grade='glory',actors=[mose(620,.8,emo(.2,'hope',1),gaze(.3,'up'),gest(.7,'beckon',1.8))])
SS(c,1,bg='temple',opt={},props=[{'t':'jar','x':960,'y':960,'s':2.2},LB(c,1,'PURE OLIVE OIL',1.4)],actors=[P('aaron',520,face=.7,**merge(emo(.2,'joy',1),gaze(.3,960)))])
SS(c,2,bg='temple',opt={},grade='glory',props=[{'t':'menorah','x':960,'y':960,'s':2.3},LB(c,2,'KEPT BURNING ALWAYS',1.3)],actors=[P('aaron',520,face=.7,**merge(emo(.2,'awe',1),gest(.5,'bowlow',1.6)))])
# ---- L18 God in a tent
c=cu(18,'wanted')
SS(c,0,bg='sinai',opt=SNO,grade='glory',props=[{'t':'star','x':420,'y':180,'s':1.2},{'t':'star','x':900,'y':120,'s':1.0},{'t':'star','x':1500,'y':220,'s':1.3}],actors=[mose(700,.8,emo(.2,'awe',1),gaze(.3,'up'),gest(.6,'handsup',1.8))])
SS(c,1,bg='tabernacle',opt=dict(TP,glow=1),grade='glory',props=[LB(c,1,'GOD LIVES IN A TENT',1.3)],actors=[P('hebMother',420,face=.7,**merge(emo(.2,'joy',1))),P('hebWorker',640,face=.7,**merge(emo(.3,'joy',1))),P('childA',840,s=.65,face=.7,**merge(emo(.4,'joy',1)))])
# ---- cards (lines 19..27)
JD={'bg':'temple','opt':{},'props':[{'t':'ark','x':960,'y':960,'s':1.4,'g':1}],'actors':[{'char':'aaron','seed':.2,'s':1.0,'y':925,'x':560,'face':.6,'smile':.4}]}
JM={'bg':'camp','opt':DAWN,'props':[{'t':'heart','x':960,'y':520,'s':1.2,'a':1}],'actors':[{'char':'hebMother','seed':.3,'s':1.0,'y':925,'x':720,'face':.6,'smile':.7},{'char':'childA','seed':.5,'s':.6,'y':925,'x':1000,'face':-.6,'smile':.8}]}
JH={'bg':'tabernacle','opt':TP,'actors':[{'char':'mosesOld','seed':.2,'s':1.0,'y':925,'x':620,'face':.6,'smile':.3,'hold':'rod'}]}
JQ={'bg':'tabernacle','opt':TPD,'props':[{'t':'gold','x':1300,'y':930,'s':1.4}],'actors':[{'char':'hebWorker','seed':.4,'s':1.0,'y':925,'x':760,'face':.6}]}
JN={'bg':'tabernacle','opt':dict(TP,glow=1),'actors':[{'char':'hebMother','seed':.2,'s':1.1,'y':905,'x':900,'face':.6,'smile':.7}]}
card(B[19],B[20],{'kind':'verse','ref':'EXODUS 25:8','text':'And let them make me a sanctuary; that I may dwell among them.'})
card(B[20],B[21],{'kind':'point','tag':'APPLICATION 1','head':'God wants to be close to us','sub':'He asked for a place in the middle of the camp, so no one would feel alone.','under':JD})
card(B[21],B[22],{'kind':'point','tag':'APPLICATION 2','head':'Give from the heart','sub':'Everyone whose heart is willing. What can you give today?','under':JM})
card(B[22],B[23],{'kind':'point','tag':'APPLICATION 3','head':'God cares about the details','sub':'He has a plan for you too. Follow His way and you will find Him near.','under':JH})
card(B[23],B[24],{'kind':'point','tag':'A QUESTION FOR YOU','head':'What is one thing you can give to God this week?','under':JQ})
card(B[24],B[25],{'kind':'point','head':'You are never alone.\nGod lives among His people,\nand He is near to you.','under':JN})
card(B[25],B[26],{'kind':'prayer'})
card(B[26],B[27],{'kind':'preview','day':'DAY 23','gen':'EXODUS 28–31','sub':'God chooses the priests, and gives them special clothes.'})
card(B[27],B[28],{'kind':'subscribe'})
autoact();shakes()
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
OUT='/home/claude/proto/'
json.dump({'scenes':SC},open(OUT+'day22.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open(OUT+'words_day22.json','w'))
print(len(SC),'scenes; dur',DUR)
