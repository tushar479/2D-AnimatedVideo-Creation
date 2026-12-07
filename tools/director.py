"""Camera director. python3 director.py <in dayNNf.json> <words.json> <needsNN.py module name> [out.json]
Adds sc['dir'] (glide shots: wide -> close-up on the acting character, reveals, two-shots, tracking pushes).
Close-ups never cover a time when a needs-word (prop/char/pose) or a label must be visible."""
import json,sys,re,importlib,math
inp,wf,needs=sys.argv[1:4];out=sys.argv[4] if len(sys.argv)>4 else inp
d=json.load(open(inp));W=json.load(open(wf));N=importlib.import_module(needs).N
STRONG={'fear','grief','shock','anger','awe','pride','plead','shame','relief','joy','resolve','hope','suspicion','worry'}
GST={'point','plead','facehands','recoil','fist','gasp','shield','handsup','bowlow','mourn','chest','shrug'}
def wtime(line,word,nth):
    c=0
    for w in W:
        if w[2]==f'L{line}' and re.sub(r"[^a-z']","",w[3].lower())==word:
            if c==nth:return w[0]
            c+=1
prot=[wtime(l,w,n) for l,w,n,r in N if r.split(':')[0] in('prop','char','chars>=4','pose') or r.startswith('chars')]
prot=[p for p in prot if p is not None] if len(sys.argv)>5 else []
def kf0(v):
    if isinstance(v,list) and v and isinstance(v[0],list):return v[0][1]
    return v
def labwin(s):
    ws=[]
    for p in s.get('props',[]):
        if p['t']=='label' and isinstance(p.get('a'),list):
            on=[k[0] for k in p['a'] if k[1]>.3]
            if on:ws.append((min(on)-.2,max(on)+.2))
    return ws
k=0;cnt={'push':0,'reveal':0,'two':0,'track':0,'none':0}
for si,s in enumerate(d['scenes']):
    if s.get('card') or s['dur']<3.0 or not s.get('actors'):continue
    t0=s['t0'];T=s['dur'];toff=s.get('toff',0)
    P=[p-t0 for p in prot if t0-.5<=p<=t0+T+.5]+[x for w in labwin(s) for x in (w[0],w[1])]
    lw=labwin(s)
    ev=[]
    for a in s['actors']:
        if a['char'] in('angel',):continue
        for e in a.get('emo') or []:
            if e[1] in STRONG and (e[2] if len(e)>2 else 1)>=.75:ev.append((e[0]-toff,1.0,a))
        for g in a.get('gest') or []:
            if g[1] in GST:ev.append((g[0]-toff,.9,a))
        for x,y in (a.get('talk') or []):
            if t0-1<=x<t0+T:ev.append((x-t0+.3,.8,a))
    ev=[e for e in ev if .4<=e[0]<=T-1.4]
    if not ev:cnt['none']+=1;continue
    ev.sort(key=lambda e:(-e[1],e[0]))
    te,wgt,a=ev[0];pat=['push','reveal','two','track'][k%4];k+=1
    ax=-.12 if (kf0(a.get('face',1)) or 1)>0 else .12
    def clip(a0,b0):
        for p in sorted(P):
            if a0-.1<=p<=b0+.3:  # protected moment inside window
                if p-.4-a0>=1.2:return a0,p-.4
                return None
        for w in lw:
            if a0<w[1] and b0>w[0]:return None
        return a0,b0
    shots=[];
    # shot / reverse-shot: two different actors react >=2.2 s apart in a long scene
    if T>=6.0:
        alt=[e for e in ev if e[2] is not a and abs(e[0]-te)>=2.2]
        if alt:
            e2=min(alt,key=lambda e:abs(e[0]-te));first,second=sorted([(te,a),(e2[0],e2[2])],key=lambda x:x[0])
            ok=second[0]-first[0]>=2.2 and second[0]+1.9<=T
            if ok:
                f2=lambda q:-.12 if (kf0(q.get('face',1)) or 1)>0 else .12
                shots=[{'t':max(.3,first[0]-.4),'z':1.85,'who':first[1]['char'],'dy':320,'ax':f2(first[1]),'g':.9,'creep':.04},{'t':second[0]-.4,'z':1.85,'who':second[1]['char'],'dy':320,'ax':f2(second[1]),'g':.7,'creep':.04}]
                if T-second[0]>3.0:shots.append({'t':second[0]+1.9,'z':1.0,'g':.9,'creep':0})
                pat='dialogue';cnt.setdefault('dialogue',0)
    if shots:pass
    elif pat=='push':
        c=clip(max(.3,te-.5),min(T-.1,te+2.6))
        if c:shots=[{'t':c[0],'z':1.85,'who':a['char'],'dy':320,'ax':ax,'g':1.0,'creep':.05}]+([{'t':c[1],'z':1.0,'g':.9,'creep':0}] if T-c[1]>1.2 else [])
    elif pat=='reveal':
        c=clip(0,min(T-1.6,max(1.6,te)))
        if c and c[1]>1.4:shots=[{'t':0,'z':1.9,'who':a['char'],'dy':320,'ax':ax,'g':.1,'creep':.06},{'t':c[1],'z':1.0,'g':1.1,'creep':0}]
    elif pat=='two':
        others=[b for b in s['actors'] if b is not a and b['char']!='angel']
        if others:
            b=min(others,key=lambda q:abs((kf0(q['x']) if not isinstance(q['x'],list) else q['x'][0][1])-(kf0(a['x']) if not isinstance(a['x'],list) else a['x'][0][1])))
            xa=a['x'][0][1] if isinstance(a['x'],list) else a['x'];xb=b['x'][0][1] if isinstance(b['x'],list) else b['x']
            if abs(xa-xb)<620:
                c=clip(max(.3,te-.6),min(T-.1,te+2.8))
                if c:shots=[{'t':c[0],'z':1.5,'x':(xa+xb)/2,'y':a['y'][0][1]-250 if isinstance(a['y'],list) else a['y']-250,'g':1.0,'creep':.05}]+([{'t':c[1],'z':1.0,'g':.9,'creep':0}] if T-c[1]>1.2 else [])
    else:
        c=clip(.2,T-.1)
        if c:shots=[{'t':c[0],'z':1.5,'who':a['char'],'dy':300,'ax':ax*.6,'g':min(2.5,T*.5),'creep':.08}]
    if not shots:  # insert shot on a narrated prop
        for l,w,n,r in N:
            if not r.startswith('prop:') or r=='prop:label' or r=='prop:throne':continue
            tw=wtime(l,w,n)
            if tw is None or not (t0+.5<tw<t0+T-.8):continue
            pt_=r.split(':')[1].split('|')[0]
            pr=next((p for p in s.get('props',[]) if p['t']==pt_),None)
            if not pr:continue
            gv=lambda v:(v[0][1] if isinstance(v,list) else v)
            px=gv(pr['x']);py=gv(pr.get('y',900));ps=gv(pr.get('s',1)) or 1
            if not (200<px<1720):continue
            shots=[{'t':max(.1,tw-t0-.5),'z':1.55,'x':px,'y':py-120*max(ps,.6),'g':.7,'creep':.04},{'t':tw-t0+1.7,'z':1.0,'g':.8,'creep':0}];pat='insert';cnt.setdefault('insert',0);break
    if not shots:
        pe=[e for e in ev if e[1]>=1.0 and e[0]>=.3]
        if pe:
            tp=pe[0][0];shots=[{'t':max(.1,tp-.15),'z':1.28,'who':pe[0][2]['char'],'dy':300,'ax':0,'g':.3,'creep':.03},{'t':tp+.9,'z':1.0,'g':.6,'creep':0}];pat='punch';cnt.setdefault('punch',0)
    if shots:s['dir']=shots;cnt[pat]+=1
    else:cnt['none']+=1
json.dump(d,open(out,'w'));print(cnt,'-> ',out)
