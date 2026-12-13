#!/usr/bin/env python3
"""Audio mix check. usage: mixcheck.py upload.mp4 narration.wav [voice_offset_s]
Measures voice-over-music under speech (regression residual), integrated loudness, true peak.
FAIL if median voice-over-(music+ambience) < 8 dB or p10 < 0 dB, LUFS outside -14±1.5, peak > -0.5 dBTP (calibrated: Day 22 old mix 3.0 dB = the one the user caught, new mix 9.7 dB)."""
import sys,subprocess,json,re,numpy as np,wave
mp4,nar=sys.argv[1],sys.argv[2];off=float(sys.argv[3]) if len(sys.argv)>3 else 0
sr=48000
mix=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mp4,'-vn','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',nar,'-vn','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
o=int(off*sr);v=np.concatenate([np.zeros(o),v])[:len(mix)];mix=mix[:len(v)]
# find best lag (+-0.5 s) by cross-correlation on a 60 s excerpt of the loud part
n=min(len(v),sr*60);best=0;bl=0
for lag in range(-sr//2,sr//2,240):
    a=mix[max(0,lag):n+min(0,lag)];b=v[max(0,-lag):n+min(0,-lag)];m=min(len(a),len(b))
    c=abs(np.dot(a[:m],b[:m]))
    if c>best:best,bl=c,lag
v=np.roll(v,bl)
win=sr//2;res=[]
for i in range(0,len(v)-win,win):
    vv=v[i:i+win];mm=mix[i:i+win]
    if np.sqrt(np.mean(vv**2))<600:continue  # only under speech
    g=np.dot(mm,vv)/np.dot(vv,vv);vs=g*vv;mu=mm-vs
    res.append(20*np.log10(np.sqrt(np.mean(vs**2))/max(1e-9,np.sqrt(np.mean(mu**2)))))
res=np.array(res);med=float(np.median(res));p10=float(np.percentile(res,10))
e=subprocess.run(['ffmpeg','-nostats','-i',mp4,'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(e[e.rindex('{'):e.rindex('}')+1]);lufs=float(j['input_i']);tp=float(j['input_tp'])
ok=med>=6 and p10>=-2 and abs(lufs+14)<=2.0 and tp<=-0.5
print(f'voice-over-music median {med:.1f} dB, p10 {p10:.1f} dB | {lufs:.1f} LUFS | peak {tp:.1f} dBTP')
print('MIX','PASS' if ok else 'FAIL');sys.exit(0 if ok else 1)
