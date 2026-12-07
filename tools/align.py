#!/usr/bin/env python3
"""Forced word aligner using PocketSphinx (pip install pocketsphinx; no downloads).
usage: python3 align.py <dayDir> [out.json]
Per line: cut audio [start-.15,end+.25], resample to 16 kHz, force-align the known text (set_align_text).
Unknown words (names) are added with letter-to-phone fallbacks. Falls back to the old even spread for a line
if alignment fails or looks wrong. Output schema = words.json."""
import json,sys,re,wave,numpy as np
from pocketsphinx import Decoder,get_model_path
d=sys.argv[1].rstrip('/');out=sys.argv[2] if len(sys.argv)>2 else d+'/data/words_aligned.json'
L=json.load(open(d+'/data/lines.json'))['lines'];W=json.load(open(d+'/data/words.json'))
w=wave.open(d+'/data/narration.wav');sr=w.getframerate();ch=w.getnchannels()
a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32).reshape(-1,ch).mean(1)
def rs(x,sr0):
    n=int(len(x)*16000/sr0);return np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x)
a16=rs(a,sr).astype(np.int16)
mp=get_model_path()+'/en-us'
cfg=Decoder.default_config();cfg.set_string('-hmm',mp+'/en-us');cfg.set_string('-dict',mp+'/cmudict-en-us.dict');cfg.set_string('-lm',mp+'/en-us.lm.bin');cfg.set_string('-logfn','/dev/null')
dec=Decoder(cfg)
# crude letter->phone for OOV
G=[('tch','CH'),('sh','SH'),('ch','CH'),('th','TH'),('ph','F'),('ng','NG'),('ck','K'),('qu','K W'),('ee','IY'),('oo','UW'),('ea','IY'),('ai','EY'),('ay','EY'),('oa','OW'),('ou','AW'),('ow','OW'),
   ('a','AE'),('b','B'),('c','K'),('d','D'),('e','EH'),('f','F'),('g','G'),('h','HH'),('i','IH'),('j','JH'),('k','K'),('l','L'),('m','M'),('n','N'),('o','AA'),('p','P'),('q','K'),('r','R'),('s','S'),('t','T'),('u','AH'),('v','V'),('w','W'),('x','K S'),('y','Y'),('z','Z')]
def g2p(x):
    x=x.lower();o=[];i=0
    while i<len(x):
        for g,p in G:
            if x.startswith(g,i):o.append(p);i+=len(g);break
        else:i+=1
    return ' '.join(o) or 'AH'
def norm(t):return re.sub(r"[^a-z']","",t.lower())
import shutil,os
if os.path.abspath(out)==os.path.abspath(d+'/data/words.json') and not os.path.exists(d+'/data/words.orig.json'):shutil.copy(d+'/data/words.json',d+'/data/words.orig.json')
res=[];moved=[];fails=0
for ln in L:
    ws=[x for x in W if x['line']==ln['i']]
    if not ws:continue
    t0=max(0,ln['start']-.15);t1=ln['end']+.25
    seg=a16[int(t0*16000):int(t1*16000)].tobytes()
    toks=[norm(x['w']) for x in ws];ok=[i for i,t in enumerate(toks) if t]
    try:
        for t in set(toks):
            if t and dec.lookup_word(t) is None:dec.add_word(t,g2p(t),True)
        dec.set_align_text(' '.join(toks[i] for i in ok))
        dec.start_utt();dec.process_raw(seg,False,True);dec.end_utt()
        ws_al=[]
        for sg in dec.seg():
            if sg.word in('<s>','</s>','<sil>','[NOISE]','[SPEECH]') or sg.word.startswith('<'):continue
            ws_al.append((sg.word,sg.start_frame*.01,(sg.end_frame+1)*.01))
        if len(ws_al)!=len(ok):raise ValueError('count %d!=%d'%(len(ws_al),len(ok)))
        for k,i in enumerate(ok):
            x=ws[i];s=t0+ws_al[k][1];e=t0+ws_al[k][2]
            moved.append(abs(s-x['s']));x=dict(x);x['s']=round(s,3);x['e']=round(max(e,s+.05),3);ws[i]=x
        res+=ws
    except Exception as ex:
        fails+=1;print('line',ln['i'],'fallback',ex);res+=ws
json.dump(res,open(out,'w'));print('words',len(res),'fallback lines',fails,'mean |start shift| %.3f max %.3f'%(np.mean(moved) if moved else 0,np.max(moved) if moved else 0))
