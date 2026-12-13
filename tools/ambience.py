#!/usr/bin/env python3
"""ambience.py - ambient bed (wind, fire, crickets, birds, sea, rain, crowd) synthesized from the scene plan.
Usage: python3 ambience.py dayNNf.json out_ambience.wav [--sr 44100]
Then mix under the voice, e.g.:
  ffmpeg -i voice_mix.wav -i ambience.wav -filter_complex "[1:a]volume=1.0[a];[0:a][a]amix=inputs=2:duration=first:normalize=0" out.wav
Levels are already low (~ -28 dBFS bed); the voice stays on top."""
import json,sys,numpy as np
sr=44100
for i,a in enumerate(sys.argv):
    if a=='--sr':sr=int(sys.argv[i+1])
rng=np.random.default_rng(7)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/sr);y=np.zeros_like(x);s=0.0
    # fast one-pole via scipy if available
    try:
        from scipy.signal import lfilter
        return lfilter([1-a],[1,-a],x)
    except Exception:
        for i in range(len(x)):s=a*s+(1-a)*x[i];y[i]=s
        return y
def hp(x,fc):return x-lp(x,fc)
def noise(n):return rng.standard_normal(n)
def wind(n,amt=1.0):
    x=lp(noise(n),500);m=lp(noise(n),.25);m=(m-m.min())/(np.ptp(m)+1e-9);return x*(.25+.75*m)*amt*2.2
def fire(n,amt=1.0):
    x=lp(noise(n),220)*.25;k=(rng.random(n)<18/sr)*rng.random(n)
    pops=np.convolve(k,np.hanning(int(sr*.004)+1),'same')*noise(n);return (x+hp(pops,1500)*14)*amt
def crickets(n,amt=1.0):
    t=np.arange(n)/sr;out=np.zeros(n)
    for f,r in ((4300,5.2),(4650,6.1),(5000,4.4)):
        g=(np.sin(2*np.pi*r*t+rng.random()*6)>0.55).astype(float);g=lp(g,60);out+=np.sin(2*np.pi*f*t)*g
    return out*.05*amt
def birds(n,amt=1.0):
    out=np.zeros(n);k=0
    while k<n-sr:
        k+=int(sr*rng.uniform(1.2,4.5));d=int(sr*rng.uniform(.12,.3));f0=rng.uniform(2200,4200)
        if k+d>=n:break
        tt=np.arange(d)/sr;f=f0*(1+.5*np.sin(2*np.pi*rng.uniform(8,16)*tt)*np.exp(-tt*6));ph=2*np.pi*np.cumsum(f)/sr
        out[k:k+d]+=np.sin(ph)*np.hanning(d)*.5
    return out*.35*amt
def waves(n,amt=1.0):
    m=lp(noise(n),.12);m=(m-m.min())/(np.ptp(m)+1e-9);return lp(noise(n),1800)*(.15+.85*m**2)*amt*1.6
def rain(n,amt=1.0):return hp(noise(n),1500)*.35*amt+lp(noise(n),300)*.1*amt
def crowd(n,amt=1.0):
    x=lp(noise(n),900)-lp(noise(n),300);m=lp(noise(n),3);m=(m-m.min())/(np.ptp(m)+1e-9);return x*(.4+.6*m)*amt*1.6
def thunder(n,amt=1.0):
    x=lp(noise(n),90)*np.exp(-np.arange(n)/sr/1.8);return x*amt*6
BEDS={'wind':wind,'fire':fire,'crickets':crickets,'birds':birds,'waves':waves,'rain':rain,'crowd':crowd}
def plan(sc):
    o=sc.get('opt') or {};bg=sc.get('bg');night=o.get('sky')=='night';L={}
    if sc.get('card'):return L
    outdoor=bg in('camp','desert','field','wild','mountain','gate','sea','night','sinai','tabernacle','nile','seacross','citynight')
    if outdoor:L['wind']=.5 if bg!='sea' else .35
    if night and outdoor:L['crickets']=.9
    elif outdoor and bg in('field','camp','desert','gate') :L['birds']=.6
    if bg=='sea':L['waves']=1.0
    if bg in('nile','seacross'):L['waves']=.5 if bg=='nile' else .9
    if bg=='nile' and not night:L['birds']=.5
    if bg=='citynight':L['crowd']=.15;L['fire']=.3
    if bg=='palace':L['crowd']=.2;L['fire']=.25;L['wind']=.1
    if sc.get('weather')=='rain':L['rain']=1.0;L.pop('birds',None)
    if sc.get('weather') in('dust','wind'):L['wind']=1.4
    for p in sc.get('props',[]):
        if p.get('t') in('flame','torch','altar','pot','bush','pillar','cpillar'):L['fire']=max(L.get('fire',0),.7 if p['t']!='torch' else .4)
    if bg=='throne' or 'crowd' in (o.get('life') or []):L['crowd']=.5
    if bg in('interior','chamber','prison','temple','cave'):L['wind']=.15
    if bg in('cave','sinai') and o.get('fire'):L['fire']=.8 if bg=='cave' else .35
    return L
def main():
    day=json.load(open(sys.argv[1]));out=sys.argv[2];S=day['scenes'];T=max(s['t0']+s['dur'] for s in S);n=int(T*sr)+sr
    mix=np.zeros(n);fade=int(sr*.6)
    for sc in S:
        a=int(sc['t0']*sr);b=min(n,int((sc['t0']+sc['dur'])*sr)+fade);seg=np.zeros(b-a)
        for k,amt in plan(sc).items():seg+=BEDS[k](b-a,amt)
        w=np.ones(b-a);w[:fade]=np.linspace(0,1,fade);w[-fade:]=np.linspace(1,0,fade)
        mix[a:b]+=seg*w
    # thunder under bolt props
    for sc in S:
        for p in sc.get('props',[]):
            if p.get('t')=='bolt':
                a=int(sc['t0']*sr);m=min(n-a,int(sr*3));mix[a:a+m]+=thunder(m,1.0)
    mix=hp(mix,35);rms=np.sqrt((mix**2).mean())+1e-9;mix=np.tanh(mix/rms*0.032*3)/3   # bed RMS about -30 dBFS, soft-limited pops
    import wave
    y=np.clip(mix,-1,1);y=(y*32767).astype('<i2')
    with wave.open(out,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
    print('wrote',out,round(T,1),'s  peak',round(float(np.abs(mix).max()),4),' rms dBFS',round(20*np.log10(np.sqrt((mix**2).mean())+1e-9),1))
    for sc in S[:12]:print(round(sc['t0'],1),sc.get('bg'),plan(sc))
main()
