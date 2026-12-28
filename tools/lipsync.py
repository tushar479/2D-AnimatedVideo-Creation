#!/usr/bin/env python3
"""lipsync.py words_dayNN.json voice.wav out.json [--mode acoustic|prop] [--model kokoro-v1.0.onnx --voices voices-v1.0.bin]
Adds a 5th element to every word of the words file:  [[dt_sec, 'D'], ...]  (viseme segments relative to word start; last runs to word end).
Visemes (Rhubarb letters the engine already draws): A closed lips (m b p) / B teeth, slightly open (t d k s n, ee) / C open (eh) / D wide (ah) /
E rounded (oh, er) / F puckered (oo w) / G teeth on lip (f v) / H tongue up (l).
prop     = phoneme sequence spread over the word by vowel/consonant weights (no audio needed)
acoustic = same sequence, but boundaries found by a Viterbi alignment against the real audio (loudness + zero-crossing rate)."""
import sys,json,wave,re,numpy as np
LONG=['tʃ','dʒ','ʧ','ʤ','aɪ','aʊ','eɪ','oʊ','ɔɪ','əʊ','ɪə','eə','ʊə']
VOW=set('aɑæʌɛeəɐɪiɔoʊuɜɚᵻɒɨʉ')
def parse(ipa):
    ipa=re.sub('[ˈˌ.\u0361\u035c]','',ipa);out=[];i=0
    while i<len(ipa):
        m=None
        for L in LONG:
            if ipa.startswith(L,i):m=L;break
        if not m:m=ipa[i]
        i+=len(m)
        if m in 'ːˑ':
            if out:out[-1]=out[-1]+'ː'
            continue
        out.append(m)
    return out
def klass(p):
    b=p.rstrip('ː')
    if b in('tʃ','dʒ','ʧ','ʤ'):return 'aff'
    if len(b)>1 and b[0] in VOW:return 'dip'
    if b[0] in VOW:return 'vow'
    if b in 'mnŋɲ':return 'nas'
    if b in 'lɫɹrɾ':return 'liq'
    if b in 'wjɥ':return 'gli'
    if b in 'zvðʒ':return 'vfr'
    if b in 'sfθʃh':return 'ufr'
    if b in 'bdgɡ':return 'vst'
    if b in 'ptkʔ':return 'ust'
    return 'vow'
def viseme(p):
    b=p.rstrip('ː');k=klass(p)
    if b in 'pbm':return 'A'
    if b in 'fv':return 'G'
    if b in 'wɥ' or b in('u','ʊ','ʉ'):return 'F'
    if b=='uː':return 'F'
    if b in 'oɔɒ' or b in('oʊ','əʊ','ɔɪ'):return 'E'
    if b in 'ɜɚɹr' :return 'E' if k=='vow' else 'H'
    if b in 'lɫ':return 'H'
    if b in ('aɪ','aʊ'):return 'D'
    if b in 'aɑæʌɐ':return 'D'
    if b in 'ɛeəᵻ' or b in('eɪ','eə'):return 'C'
    if b in 'iɪɨj' or b in('ɪə',):return 'B'
    if k in('ufr','vfr','ust','vst','aff','nas','gli'):return 'B'
    return 'C'
W={'vow':2.2,'dip':2.8,'nas':1.0,'liq':1.1,'gli':.8,'vfr':1.0,'ufr':1.1,'vst':.7,'ust':.7,'aff':1.0}
TPL={'vow':(1,.2),'dip':(1,.2),'gli':(.6,.3),'nas':(.55,.1),'liq':(.7,.2),'vfr':(.45,.6),'ufr':(.3,.9),'vst':(.25,.1),'ust':(.15,.3),'aff':(.3,.8)}
def load_audio(path):
    w=wave.open(path);sr=w.getframerate();n=w.getnframes();ch=w.getnchannels();raw=np.frombuffer(w.readframes(n),dtype=np.int16).astype(np.float32)/32768
    if ch>1:raw=raw.reshape(-1,ch).mean(1)
    return raw,sr
def features(x,sr,hop=.01,win=.025):
    H=int(sr*hop);Wn=int(sr*win);n=max(1,(len(x)-Wn)//H);rms=np.zeros(n);z=np.zeros(n)
    for i in range(n):
        s=x[i*H:i*H+Wn];rms[i]=np.sqrt(np.mean(s*s)+1e-12);z[i]=np.mean(np.abs(np.diff(np.sign(s))))/2
    ref=np.percentile(rms,95);rms=np.clip(rms/ref,0,1.3);zr=np.clip(z/max(np.percentile(z,95),1e-6),0,1.3);return rms,zr
def split_prop(ph,dur):
    ws=[W[klass(p)]*(1.25 if p.endswith('ː') else 1) for p in ph];tot=sum(ws);out=[];t=0
    for p,w in zip(ph,ws):out.append((t,viseme(p)));t+=dur*w/tot
    return out
def viterbi(ph,rms,zr,t0,t1,hop=.01,mind=2):
    a=int(round(t0/hop));b=int(round(t1/hop))
    if b<=a+len(ph)*mind or b>len(rms):return None
    r=rms[a:b];z=zr[a:b];T=len(r);N=len(ph);exp=[W[klass(p)] for p in ph];tot=sum(exp);expf=[max(mind,T*e/tot) for e in exp]
    tpl=[TPL[klass(p)] for p in ph];INF=1e18
    # states: phoneme i, dwell counter capped at mind (collapsed: cost/time array D[i][t] = best cost ending phoneme i at frame t, with explicit run length handled by cumulative cost)
    cost=np.zeros((N,T));
    for i in range(N):cost[i]=(r-tpl[i][0])**2+.5*(z-tpl[i][1])**2
    cs=np.concatenate([np.zeros((N,1)),np.cumsum(cost,1)],1)
    D=np.full((N+1,T+1),INF);B=np.zeros((N+1,T+1),dtype=int);D[0,0]=0
    for i in range(1,N+1):
        for t in range(i*mind,T+1):
            best=INF;bj=0
            lo=max((i-1)*mind,0);hi=t-mind
            for j in range(lo,hi+1):
                if D[i-1,j]>=INF:continue
                d=t-j;c=D[i-1,j]+cs[i-1,t]-cs[i-1,j]+.004*((d-expf[i-1])**2)/max(expf[i-1],1)
                if c<best:best=c;bj=j
            D[i,t]=best;B[i,t]=bj
    if D[N,T]>=INF:return None
    cuts=[T];t=T
    for i in range(N,0,-1):t=B[i,t];cuts.append(t)
    cuts=cuts[::-1];return [(cuts[i]*hop,viseme(ph[i])) for i in range(N)]
def merge(seq,end):
    # drop segments shorter than 1 video frame (0.04 s), except lip closures/rounding which are kept if >= 0.03 s; same-shape neighbours are joined
    seq=list(seq);keep=[]
    for i,(t,v) in enumerate(seq):
        nxt=seq[i+1][0] if i+1<len(seq) else end;d=nxt-t
        if d<.04 and not(v in 'AFG' and d>=.03) and keep:continue
        keep.append((t,v))
    out=[]
    for t,v in keep:
        if out and out[-1][1]==v:continue
        out.append((round(t,3),v))
    return out
def main():
    a=sys.argv[1:];mode='acoustic';model='kokoro-v1.0.onnx';voices='voices-v1.0.bin'
    pos=[x for x in a if not x.startswith('--')]
    if '--mode' in a:mode=a[a.index('--mode')+1];pos=[x for x in pos if x!=mode]
    wf,wav,out=pos[:3]
    from kokoro_onnx import Kokoro
    tk=Kokoro(model,voices).tokenizer
    words=json.load(open(wf));x,sr=load_audio(wav);rms,zr=features(x,sr) if mode=='acoustic' else (None,None)
    nfail=0
    for w in words:
        txt=re.sub(r"[^A-Za-z']","",str(w[3]))
        if not txt:continue
        ph=parse(tk.phonemize(txt,'en-us'))
        ph=[p for p in ph if p.strip()]
        if not ph:continue
        dur=w[1]-w[0];seq=None
        if mode=='acoustic':
            seq=viterbi(ph,rms,zr,w[0],w[1])
            if seq is None:nfail+=1
        if seq is None:seq=split_prop(ph,dur)
        w[:]=w[:4]+[merge(seq,dur)]
    json.dump(words,open(out,'w'));print('words',len(words),'viterbi fallbacks',nfail,'->',out)
if __name__=='__main__':main()
