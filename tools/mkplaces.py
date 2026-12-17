"""Auto location check from the narration.
   python3 mkplaces.py <lines.json> <dayN.json> [out_plan.json]
For every scene, reads the narration lines spoken during it, looks for place/state words, and compares with the scene's bg.
 STRONG interior words (palace, prison, bed, temple ...) in the narration while the scene bg is wrong  -> FAIL (exit 1)
 weaker hints -> REVIEW (look at the scene)
Writes a draft plan (same format as placesNN.json) for the scenes that matched, so it can be merged into the hand-written plan.
Backgrounds: camp desert field wild gate night mountain interior chamber throne prison temple sea cave"""
import json,re,sys
OUTDOOR={'camp','desert','field','wild','gate','night','mountain','sea'}
# (place, regex, allowed bgs, strength)
RULES=[
 ('prison',r"\b(prison|prisoner|prisoners|dungeon|jail|imprison\w*|locked up|cell)\b",{'prison'},'strong'),
 ('throne hall',r"\b(throne|palace|pharaoh'?s? (court|palace|house)|before pharaoh|stood before the king|royal court|king'?s? (court|palace))\b",{'throne','palace'},'strong'),
 ('temple',r"\b(temple|tabernacle|sanctuary|holy place|inner room of the)\b",{'temple','tabernacle'},'strong'),
 ('bedroom',r"\b(his bed|deathbed|on (his|her|the) bed|lay (down )?(sick|dying)|was dying|was sick|grew sick|fell sick|is sick|sick and|bedridden)\b",{'chamber'},'strong'),
 ('cave',r"\b(cave|cavern|hid in a hole)\b",{'cave','camp','wild','field','chamber','throne'},'weak'),
 ('sea/river',r"\b(red sea|the sea|the nile|nile river|river bank|by the river|crossed the (sea|river)|shore|boat|ship|sailed)\b",{'sea','camp','wild','nile','seacross'},'strong'),
 ('palace weak',r"\b(king|kings|queen|ruler|governor|rule[sd]?|kingdom|royal|servants|steward|banquet|feast|dinner)\b",{'throne','chamber','interior','gate','temple'},'weak'),
 ('indoors weak',r"\b(old|aged|weak|ill|died|death|dying|dead)\b",{'chamber','interior','throne','temple','prison','cave'},'weak'),
]
def run(lines_f,day_f,out=None):
    import os;L=json.load(open(lines_f))['lines'];sc=json.load(open(day_f))['scenes'];fails=[];revs=[];plan=[]
    wf=os.path.join(os.path.dirname(lines_f),'words.json');WJ=json.load(open(wf)) if os.path.exists(wf) else None
    for i,s in enumerate(sc):
        if s.get('card'):continue
        t0,t1=s['t0'],s['t0']+s['dur'];bg=s.get('bg');pt={p['t'] for p in s.get('props',[])}
        # narration spoken in this scene (>.3 s overlap)
        if WJ:txt=' '.join(w['w'] for w in WJ if w['s']>=t0-.05 and w['s']<t1-.05).lower()
        else:txt=' '.join(l['text'] for l in L if l['start']<t1-.3 and l['end']>t0+.3).lower()
        if not txt:continue
        txt=re.sub(r"stink before pharaoh","stink",txt)
        hit=set()
        for place,rx,ok,st in RULES:
            m=re.search(rx,txt)
            if not m:continue
            if bg in ok or (place=='temple' and bg=='camp' and (pt&{'tabframe','courtyard','glorycloud'})):
                if st=='strong' and place in('throne hall','prison','temple','bedroom'):plan.append({'from':round(t0,2),'to':round(t1,2),'bg':sorted(ok),'why':f"auto: narration has '{m.group(0)}'"})
                continue
            msg=f"scene {i} t={t0:.1f}-{t1:.1f} bg={bg}: narration says '{m.group(0)}' -> expected {sorted(ok)} ({place})"
            (fails if st=='strong' else revs).append(msg)
        # prop/state consistency
        if bg=='throne' and not (pt&{'throne'}) and any(a['char'] in('pharaoh','abimelech') for a in s.get('actors',[])):fails.append(f"scene {i} t={t0:.1f}: throne hall but no throne prop for the king")
    for m in fails:print('FAIL',m)
    for m in revs:print('REVIEW',m)
    # dedupe plan rows
    seen=set();pl=[];[(seen.add((p['from'],p['to'])) or pl.append(p)) for p in plan if (p['from'],p['to']) not in seen]
    if out:json.dump({'indoor':[],'scenes':pl},open(out,'w'),indent=1)
    print(f'{len(fails)} FAIL, {len(revs)} REVIEW, {len(pl)} plan rows'+(f' -> {out}' if out else ''))
    return len(fails)
if __name__=='__main__':
    sys.exit(1 if run(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None) else 0)
