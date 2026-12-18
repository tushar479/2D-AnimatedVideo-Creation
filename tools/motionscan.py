#!/usr/bin/env python3
"""motionscan.py frames_dir [fps=25] : motion check on rendered frames (no re-render needed).
Optional 3rd arg dayNNf.json excludes static text-card scenes. Reports frozen runs (mean abs diff < .25 for >= 1.2 s in non-card scenes), pops (diff > 5x rolling median) and the share of frozen time."""
import sys,glob,numpy as np
from PIL import Image
d=sys.argv[1];fps=float(sys.argv[2]) if len(sys.argv)>2 else 25
import json
CARDS=[]
if len(sys.argv)>3:CARDS=[(x["t0"],x["t0"]+x["dur"]) for x in json.load(open(sys.argv[3]))["scenes"] if x.get("card")]
incard=lambda t:any(a-.2<=t<=b+.2 for a,b in CARDS)
fs=sorted(glob.glob(d+'/*.jpg'));prev=None;D=[]
for f in fs:
    a=np.asarray(Image.open(f).convert('L').resize((240,135)),dtype=np.float32)
    D.append(0 if prev is None else float(np.abs(a-prev).mean()));prev=a
D=np.array(D);n=len(D);fr=[];i=0
while i<n:
    if D[i]<.25:
        j=i
        while j<n and D[j]<.25:j+=1
        if (j-i)/fps>=1.2:(None if incard(i/fps) else fr.append((i/fps,(j-i)/fps)))
        i=j
    else:i+=1
med=np.array([np.median(D[max(0,k-12):k+12]) for k in range(n)])
pops=[k/fps for k in range(1,n) if D[k]>max(6,5*med[k]+2)]
print(f'{n} frames, {n/fps:.1f}s; frozen runs >=1.2s (outside text cards): {len(fr)} totalling {sum(x[1] for x in fr):.1f}s ({100*sum(x[1] for x in fr)/(n/fps):.0f}%)')
for t,l in fr[:15]:print(f'  frozen @{t:.1f}s for {l:.1f}s')
print('pops (hard cuts / jumps):',len(pops),[round(p,1) for p in pops[:20]])
