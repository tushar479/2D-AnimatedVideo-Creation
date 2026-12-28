#!/usr/bin/env python3
"""lipcheck.py words.json(with lip data) voice.wav  -> compares mouth-openness vs audio loudness for: old cycle / phoneme prop / acoustic. Higher correlation = mouth follows the voice better."""
import sys,json,math,numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0]);from lipsync import load_audio,features
OPEN={'X':0,'A':0,'B':.3,'C':.6,'D':1,'E':.6,'F':.35,'G':.3,'H':.4}
def old(w,t):
    s=w[0];e=w[1];ln=e-s;import re;L=len(re.sub('[^a-z]','',str(w[3]).lower()));syl=max(1,round(L/3));ph=((t-s)/ln)*syl;f=ph%1
    if f>.78:return 'A'
    return ['C','D','B','E','C','H'][(int(ph)+len(str(w[3])))%6]
def newv(w,t):
    seg=w[4];o='X';d=t-w[0]
    for dt,v in seg:
        if d>=dt:o=v
    return o
def main():
    words=json.load(open(sys.argv[1]));x,sr=load_audio(sys.argv[2]);rms,zr=features(x,sr)
    a=[];b=[];c=[];audio=[];ins=[];outs=[]
    for w in words:
        if len(w)<5:continue
        for i in range(int(w[0]*100),int(w[1]*100)):
            if i>=len(rms):break
            t=i/100+.005;audio.append(rms[i]);a.append(OPEN[old(w,t)]);b.append(OPEN[newv(w,t)])
    mask=np.zeros(len(rms),bool)
    for w in words:mask[int(w[0]*100):min(len(rms),int(w[1]*100))]=True
    print('loudness inside words %.2f vs outside %.2f  (should be clearly higher inside; if not, audio and word times are offset)'%(rms[mask].mean(),rms[~mask].mean()))
    au=np.array(audio);print('correlation mouth-openness vs loudness  old-cycle %.3f   this file %.3f'%(np.corrcoef(a,au)[0,1],np.corrcoef(b,au)[0,1]))
main()
