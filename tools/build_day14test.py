import json,re,sys
sys.path.insert(0,'/home/claude/proto')
from beats import *
D='/root/faceless-shorts/day14test/data/'
L=json.load(open(D+'lines.json'));WJ=json.load(open(D+'words.json'))
ls=L['lines'];n=len(ls);DUR=L['duration']
def at(line,word,nth=0):
    c=0
    for w in WJ:
        if w['line']==line and re.sub(r"[^a-z']","",w['w'].lower())==word:
            if c==nth:return w['s']
            c+=1
    raise Exception(f'{line} {word}')
SC=[]
def spk(line):
    ws=[w for w in WJ if w['line']==line];return [[ws[0]['s'],ws[-1]['e']]]
def scene(t0,t1,**kw):
    d={'t0':round(t0,3),'dur':round(t1-t0,3),'n0':round(t0,3),'hard':True};d.update(kw);SC.append(d);return d
def A(char,**kw):
    d={'char':char,'seed':kw.pop('seed',len(SC)*.13+len(char)*.07)};d.update(kw);return d
INT={'sky':'day'}
Y=930
# ---- S1 (1.0-5.0): wife grabs cloak, Joseph runs
a=1.0;b=5.0;g=at(0,'grabbed')-a;r=at(0,'ran')-a
scene(a,b,bg='interior',props=[{'t':'coat','x':[[0,-3000],[r-.05,-3000],[r,1010]],'y':780,'s':1.2,'a':0}],cam={'z':[[0,1.0],[b-a,1.15]]},actors=[
 A('joseph',s=1.0,y=Y,x=[[0,900],[r,900],[r+.3,860],[b-a,300]],face=[[0,1],[r,1],[r+.1,-1]],**merge(point(g-.1,hold=.6,tgt=[200,-70]) if False else {},{'aw':[[0,1]],'armN':[[0,[110,-60]],[g+.3,[60,-100]],[r,[-60,-20]]],'armF':[[0,[60,-30]]],'tilt':[[0,0],[r,.15]]})),
 A('potiphW',s=1.0,y=Y,x=1160,face=-1,**merge(handoff_take(g-.2,'none',reach=[190,-70],then=[170,-60]) if False else {},{'aw':[[0,1]],'armN':[[0,[110,-60]],[g-.2,[110,-60]],[g+.3,[200,-75]],[r,[200,-75]],[r+.5,[150,-40]]],'armF':[[0,[60,-30]]],'smile':[[0,0],[r,.8]]}))])
# ---- S2 (5.0-8.6): wife holds cloak; Joseph flees
a=5.0;b=8.6;lf=at(0,'left')-a;fl=at(0,'fled')-a
scene(a,b,bg='interior',props=[{'t':'coat','x':1045,'y':790,'s':1.25,'a':0}],actors=[
 A('potiphW',s=1.0,y=Y,x=1260,face=-1,aw=[[0,1]],armN=[[0,[200,-75]]],armF=[[0,[60,-30]]],smile=[[0,.8]]),
 A('joseph',exit=True,s=.8,y=Y-20,x=[[0,900],[b-a,-250]],face=-1,aw=[[0,1]],armN=[[0,[190,-40]]],armF=[[0,[150,-20]]])])
# ---- S3 (9.073-12.6): lie, thrown into prison
a=9.073;b=12.6;li=at(1,'lied')-a;th=at(1,'thrown')-a
scene(a,b,bg='interior',props=[{'t':'bag','x':1500,'y':900,'s':1}],actors=[
 A('potiphW',s=1.0,y=Y,x=300,face=1,talk=spk(1),mood=[[0,'smirk']],**merge(point(li,hold=1.8,tgt=[230,-130]),{'smile':[[0,0],[li,0],[li+.2,1]]})),
 A('potiphar',s=1.0,y=Y,x=620,face=-1,**merge({'tilt':[[0,0],[li,0],[li+.5,.1]]},{})),
 A('servant',s=1.0,y=Y,x=880,face=1,**merge({'aw':[[0,1]],'armN':[[0,[110,-60]],[th-.4,[210,-60]],[th+.2,[110,-60]]],'armF':[[0,[60,-30]]]},{})),
 A('joseph',s=1.0,y=Y,x=[[0,1100],[th,1100],[th+.5,1130]],face=1,mood=[[0,'worry'],[th-.1,'shock'],[th+1.5,'sad']],**merge(fall(th),{}))])
# ---- S4 (13.0-19.3): Pharaoh sleeps, dreams of cows
a=13.0;b=19.3;ph=at(2,'pharaoh')-a;fat=at(2,'fat')-a;eat=at(2,'eaten')-a;thin=at(2,'thin')-a
fx=[200,560,920];tx=[1750,2000,2250]
fatp=[{'t':'cow','fat':1,'x':fx[i],'y':920,'s':[[0,.001],[fat+i*.2,.001],[fat+i*.2+.4,1.9],[eat+.7,1.9],[eat+1.2,.001]],'face':1,'seed':i} for i in range(3)]
thinp=[{'t':'cow','thin':1,'x':[[0,tx[i]],[thin-.1,tx[i]],[eat+1.2,fx[i]+150]],'y':920,'s':[[0,.001],[thin-.1+i*.1,.001],[thin+.4+i*.1,2.1]],'face':-1,'seed':i+5} for i in range(3)]
scene(a,b,bg='night',props=fatp+thinp,actors=[
 A('pharaoh',mood=[[0,'neutral'],[eat,'fear']],s=.9,y=[[0,Y-10],[ph+.9,Y-40]],x=1250,face=-1,**merge(lie_down(ph-.3),{}))])
# ---- S5 (19.39-25.1): Joseph explains; Pharaoh hands ring
a=19.39;b=25.15;ex=at(3,'explained')-a;tk=at(3,'took')-a;hd=at(3,'handed')-a
ph_=merge(handoff_give(hd,'ring'),{})
ph_['hold']=[[0,None],[tk,'ring'],[hd+.6,None]]
jo_=merge(handoff_take(hd,'ring'),point(ex,hold=1.4,tgt=[215,-110]))
jo_['hold']=[[0,None],[hd+.6,'ring']]
scene(a,b,bg='interior',actors=[
 A('joseph',s=1.0,y=Y,x=700,face=1,mood=[[0,'neutral'],[hd,'awe']],talk=spk(3),**jo_),
 A('pharaoh',s=1.0,y=Y,x=1250,face=-1,**ph_)])
# ---- S6 (25.648-30.1): Joseph bows, Pharaoh reveals
a=25.648;b=30.5;bw=at(4,'bowed')-a;ru=at(4,'ruler')-a
scene(a,b,bg='interior',actors=[
 A('joseph',s=1.0,y=Y,x=700,face=1,mood=[[0,'neutral'],[bw+1.4,'joy']],**bow_down(bw,hold=1.2)),
 A('pharaoh',s=1.0,y=Y,x=1250,face=-1,**reveal(ru,hold=1.8))])
from camera import narr_cut
def kfp(k,t):
    if not isinstance(k,list):return k
    if not k or not isinstance(k[0],list):return k
    if t<=k[0][0]:return k[0][1]
    for (a,u),(b2,v) in zip(k,k[1:]):
        if t<=b2:return u+(v-u)*(t-a)/(b2-a if b2>a else 1)
    return k[-1][1]
narr_cut(SC,[dict(s=w['s'],e=w['e'],w=w['w'],line=w['line']) for w in WJ],kfp)
json.dump({'scenes':SC},open('/root/proto/day14test.json','w'))
json.dump([[w['s'],w['e'],'L%d'%w['line'],w['w']] for w in WJ],open('/root/proto/words_day14test.json','w'))
print(len(SC),'scenes',DUR)
