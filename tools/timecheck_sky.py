#!/usr/bin/env python3
"""Time-of-day QA (2026-12-04). Narration says night/day but scene sky disagrees? (Day 19 bug: 'pillar of fire by night' drew in daylight.)
usage: python3 timecheck_sky.py dayNNf.json words_dayNN.json   (words = [[start,end,line,text],...])
exit 1 if any ERR."""
import json,re,sys
NIGHT=r"night|midnight|moon|stars?|darkness|dark|evening|dusk"
DAY=r"morning|dawn|sunrise|noon|daylight|by day|sunshine|afternoon"
HONOR={'camp','desert','wild','sea','gate','field','mountain','night','sinai','tabernacle','nile','seacross','citynight','palace'}   # backgrounds that draw opt.sky (needs engine3_night.js)
IGNORE={'interior','chamber','throne','prison','temple','cave'}          # fixed indoor look; sky irrelevant
def main(plan,words):
    P=json.load(open(plan));P=P['scenes'] if isinstance(P,dict) else P
    Wd=json.load(open(words));err=0
    for i,s in enumerate(P):
        if s.get('card') and not s['card'].get('under'):continue
        c=s['card']['under'] if s.get('card') else s
        bg=c.get('bg');sky=(c.get('opt') or {}).get('sky','day')
        txt=' '.join(w[3] for w in Wd if s['t0']<=w[0]<s['t0']+s['dur']).lower()
        n=re.search(r'\b(%s)\b'%NIGHT,txt);d=re.search(r'\b(%s)\b'%DAY,txt)
        if bg in IGNORE:continue
        if n and not d and sky!='night':print(f"ERR scene {i} t={s['t0']:.1f} bg={bg} sky={sky}: narration says '{n.group(1)}' -> use opt.sky='night'");err+=1
        if d and not n and sky=='night':print(f"ERR scene {i} t={s['t0']:.1f} bg={bg} sky=night: narration says '{d.group(1)}'");err+=1
        if sky=='night' and bg not in HONOR:print(f"WARN scene {i} bg={bg} does not draw a night sky")
    print('timecheck_sky:',err,'error(s)');return err
if __name__=='__main__':sys.exit(1 if main(sys.argv[1],sys.argv[2]) else 0)
