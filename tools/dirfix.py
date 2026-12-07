"""python3 dirfix.py dayNNd.json needsNN words_dayNN.json : drops sc['dir'] from scenes where a needs check fails; repeats until clean."""
import json,re,subprocess,sys,os
day,needs,wf=sys.argv[1:4]
for it in range(4):
    r=subprocess.run(['python3','qa13.py',day,needs],capture_output=True,text=True,env=dict(os.environ,WORDSF=wf,WORDS='/root/proto/'+wf),cwd='/home/claude/proto').stdout
    bad=[float(m.group(1)) for m in re.finditer(r'FAIL L\d+ ".*?" @([\d.]+)s',r)]
    if not bad:print('clean after',it,'passes');break
    d=json.load(open('/root/proto/'+day));n=0
    for t in bad:
        for s in d['scenes']:
            if s['t0']<=t<s['t0']+s['dur'] and 'dir' in s:del s['dir'];n+=1
    json.dump(d,open('/root/proto/'+day,'w'));print('dropped',n,'for',bad)
    if not n:print(r[-600:]);break
