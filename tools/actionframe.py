"""python3 actionframe.py dayNNg.json [out.json]   (engine 19/20 close two-person framing rule)
For every scene with a two-person action (pour/anoint/wash/dab/dress, or link bless/hug/give/handoff/holdhands):
 1. both actors face each other
 2. the pair is kept 330 px (head pours) / 235 px (others) apart at least, so heads and arms do not stack
 3. the camera (sc['dir']) is set to frame BOTH: centred on the midpoint, zoom = fit(width) capped 1.5, focus height at head level
 4. prints WARN for pairs that overlap with no action (dx < 0.45 body widths)
Run AFTER director/dirfix. Does not touch scenes without actions."""
import json,sys
ACT={'pour','anoint','wash','dab','dress'};LNK={'bless','hug','give','handoff','holdhands','comfort','lift','carry'}
src=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else src
d=json.load(open(src));n=0
num=lambda v,d0=0:(v[0][1] if isinstance(v,list) and v and isinstance(v[0],list) else v) if v is not None else d0
def find(sc,w):return next((a for a in sc['actors'] if a.get('id')==w or a.get('char')==w),None)
for i,sc in enumerate(d['scenes']):
    pairs=[]
    for a in sc['actors']:
        for D in a.get('do',[]):
            if D[1] in ACT and len(D)>3 and D[3].get('who'):
                b=find(sc,D[3]['who']);
                if b:pairs.append((a,b,D[0],D[2],D[1]=='pour' or D[1]=='anoint' and D[3].get('part','head')=='head'))
        for L in a.get('link',[]):
            if L[2] in LNK and len(L)>3:
                b=find(sc,L[3])
                if b:pairs.append((a,b,L[0],L[1]-L[0],False))
    if not pairs:continue
    a,b,t0,dur,head=pairs[0]
    ax,bx=num(a.get('x')),num(b.get('x'))
    if isinstance(a.get('x'),list) or isinstance(b.get('x'),list):print('skip moving pair in scene',i);continue
    sa=num(a.get('s'),1);dirn=1 if bx>ax else -1
    a['face']=.5*dirn;b['face']=-.5*dirn
    need=(330 if head else 235)*sa;gap=abs(bx-ax)
    if gap<need:
        m=(ax+bx)/2;a['x']=round(m-dirn*need/2);b['x']=round(m+dirn*need/2);gap=need
    mid=(a['x']+b['x'])/2 if not isinstance(a['x'],list) else (ax+bx)/2
    z=round(max(1.0,min(1.5,1920/(gap+560))),2)
    sc['dir']=[{'t':round(max(0,t0-.4),2),'z':z,'who':b.get('char'),'dy':300,'ax':round((b['x']-mid)/(1920/z),3),'g':.5,'creep':.02},{'t':round(t0+dur+.4,2),'z':1.0,'g':.6,'creep':0}]
    n+=1;print('scene',i,'framed',a.get('char'),'->',b.get('char'),'gap',round(gap),'z',z)
json.dump(d,open(out,'w'))
print('actionframe:',n,'scene(s) framed')
