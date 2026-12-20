import json,sys
f=sys.argv[1];d=json.load(open(f));n=0
for s in d['scenes']:
    for k in s.get('dir',[]):
        if k.get('z',1)>1.25:k['z']=1.25;n+=1
        if str(k.get('who','')).startswith('xa') and 'who' in k:
            del k['who'];k.pop('dy',None);n+=1
        elif k.get('who') and s.get('props') and any(p.get('t') in('ark','lampstand','tabframe','tabtable') for p in s['props']):
            del k['who'];k.pop('dy',None);n+=1
for i in (28,38):
    for k in d['scenes'][i].get('dir',[]):
        if k.get('z',1)>1.08:k['z']=1.08;n+=1
json.dump(d,open(f,'w'));print('fixdir25 changed',n)
