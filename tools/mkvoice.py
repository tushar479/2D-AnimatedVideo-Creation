#!/usr/bin/env python3
"""mkvoice.py script.json out_dir  -- Kokoro (kokoro-onnx, model files from GitHub release model-files-v1.0) -> voice.wav + lines_timing.json
pip install kokoro-onnx soundfile; models: github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{kokoro-v1.0.onnx,voices-v1.0.bin}"""
import json,sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
S=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
K=Kokoro(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kokoro-v1.0.onnx'),os.path.join(os.path.dirname(os.path.abspath(__file__)),'voices-v1.0.bin'))
sr=24000;buf=[np.zeros(int(S['lead']*sr),dtype=np.float32)];t=S['lead'];tim=[]
for i,l in enumerate(S['lines']):
    a,r=K.create(l['text'],voice=S['voice'],speed=S['speed'],lang='en-us')
    assert r==sr,r
    a=a.astype(np.float32);d=len(a)/sr;tim.append({'i':i,'t0':round(t,3),'t1':round(t+d,3),'text':l['text']})
    buf.append(a);t+=d
    g=S['gap'] if i<len(S['lines'])-1 else 0
    buf.append(np.zeros(int(g*sr),dtype=np.float32));t+=g
buf.append(np.zeros(int(S['outro']*sr),dtype=np.float32));t+=S['outro']
sf.write(os.path.join(out,'voice.wav'),np.concatenate(buf),sr)
json.dump({'total':round(t,3),'lines':tim},open(os.path.join(out,'lines_timing.json'),'w'),indent=1)
print('total',round(t,1),'s')
