"""Depth stagger: python3 stagger.py in.json out.json
Characters standing side by side in one row are alternated into two depth rows: every second neighbour (closer than 450 px) steps back
(y -26, scale x0.93), so they overlap like a real group instead of a lineup. Skips seated actors, walkers (keyframed x/y), actors on the throne,
exits, and scenes with a camera path (sc.cam). Run BEFORE director.py."""
import json,sys
d=json.load(open(sys.argv[1]));n=0
def num(v):
    if isinstance(v,(int,float)):return float(v)
    return None
for s in d['scenes']:
    if s.get('card') or s.get('cam'):continue
    st=[a for a in s.get('actors',[]) if num(a.get('x')) is not None and num(a.get('y')) is not None and not a.get('sit') and not a.get('exit') and num(a.get('s')) is not None and not a.get('stag')]
    st.sort(key=lambda a:a['x'])
    if len(st)<3:continue
    rank=[0]
    for i in range(1,len(st)):rank.append(1-rank[-1] if st[i]['x']-st[i-1]['x']<450 else 0)
    if sum(rank)==0:continue
    for a,r in zip(st,rank):
        if r:a['y']=a['y']-26;a['s']=round(a['s']*.93,3);a['stag']=1;n+=1
# crowd timing: movers in a group of 3+ leave a few hundredths of a second apart (arrival times stay the same)
m=0
def isk(v):return isinstance(v,list) and v and isinstance(v[0],list) and len(v[0])==2 and isinstance(v[0][0],(int,float))
for s in d['scenes']:
    if s.get('card'):continue
    mv=[a for a in s.get('actors',[]) if isk(a.get('x')) and len(a['x'])>=2 and abs(a['x'][-1][1]-a['x'][0][1])>120 and not a.get('exit') and not a.get('delayed') and not a.get('talk')]
    if len(mv)<3:continue
    for i,a in enumerate(mv):
        if i==0:continue
        x=a['x'];dl=round(((i*37)%7)*.06,2)
        if dl and x[0][0]<=0.01 and x[1][0]-x[0][0]>1.4 and not isinstance(a['x'][0][1],list):
            x.insert(1,[round(x[0][0]+dl,2),x[0][1]]);a['delayed']=1;m+=1
json.dump(d,open(sys.argv[2],'w'));print('staggered',n,'actors; delayed starts',m)
