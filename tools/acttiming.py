#!/usr/bin/env python3
"""acttiming.py day.json words.json  -- does the acting land on the narration?
 1. TALK-OUTSIDE: an actor's a.talk interval that does not overlap its scene's narration window (a.talk is ABSOLUTE narration seconds, not scene-local - the Day 24 bug).
 2. For action words in the narration (threw, ground, scattered, gave ...), some actor in that scene must start a matching gesture/do/link within [-0.9, +0.3] s of the word.
 Exit code 1 on any TALK-OUTSIDE or MISS/OFF."""
import json,sys,re
day=json.load(open(sys.argv[1]));W=json.load(open(sys.argv[2]))
CUE={'threw':{'throw','chop','fistup'},'throw':{'throw'},'ground':{'grind','rub'},'scattered':{'scatter','sweep'},'gave':{'give','cupgive','reach','present','handshake'},'give':{'give','cupgive','reach','present'},
 'bowed':{'bowlow','bowto','bow'},'pointed':{'point','pointup','pointdown','pointat'},'embraced':{'embrace','holdhands'},'prayed':{'pray','plead','handsup'},'blessed':{'bless'},'lifted':{'lift','handsup','fistup','pointup'},
 'shouted':{'fistup','handsup','open2'},'beckon':{'beckon','welcome'},'waved':{'wave'},'wept':{'facehands','mourn','headhold'},'covered':{'covermouth','facehands'},'reached':{'reach','present','open2'},
 'poured':{'pour','anoint'},'pour':{'pour','anoint'},'pouring':{'pour','anoint'},'anointed':{'pour','anoint'},'anointing':{'pour','anoint'},'washed':{'wash','pour','rub'},'washing':{'wash','pour'},'clothed':{'dress'},'dressed':{'dress'},'dabbed':{'dab'},'sprinkled':{'dab','pour','sprinkle'},'faces':{'prostrate'},'prostrate':{'prostrate'}}
norm=lambda t:re.sub(r"[^a-z']","",str(t).lower())
# --- engine 19: stem matching + more verbs (a narrated physical verb with no matching action FAILS) ---
STEM={'pour':{'pour','anoint'},'anoint':{'pour','anoint'},'wash':{'wash','pour','rub'},'clothed':{'dress'},'clothing':{'dress'},'dress':{'dress'},'dab':{'dab'},'sprinkl':{'dab','pour','scatter','sprinkle'},'prostrat':{'prostrate'},
 'laid':{'touch','give','present','handoff','bless','carry','lift'},'lay':{'touch','give','present','bless','carry'},'place':{'touch','give','present','handoff','carry'},'plac':{'touch','give','present','handoff','carry'},
 'brought':{'carry','give','present','handoff','walk','reach'},'carri':{'carry','lift','handoff'},'carr':{'carry','lift','handoff'},'slaughter':{'touch','chop','throw','fistup'},'struck':{'chop','fistup','throw'},
 'stretch':{'reach','open2','present','touch'},'touch':{'touch','bless','pat','comfort'},'knelt':{'kneel','bowlow','prostrate'},'kneel':{'kneel','bowlow','prostrate'},'embrac':{'embrace','holdhands'},'tore':{'tear'},'torn':{'tear'},'tearing':{'tear'},'rend':{'tear'},'rent':{'tear'}}

# --- engine 22/23 verbs ---
STEM.update({'sat':{'sitdown'},'sit':{'sitdown'},'lay':{'lie','touch','give','present','bless','carry','layhands'},'lie':{'lie'},'slept':{'lie'},'fell':{'fall','stumble'},'fall':{'fall','stumble'},'collaps':{'fall'},
 'ran':{'flee','run','walk'},'fled':{'flee'},'crawl':{'crawl'},'jump':{'jump'},'climb':{'climb'},'pick':{'pickup'},'handed':{'handover','give'},'drag':{'drag'},'push':{'push','shove'},'pull':{'pull'},
 'dug':{'dig'},'dig':{'dig'},'plant':{'plant'},'sow':{'plant','scatter'},'reap':{'reap'},'harvest':{'reap'},'knock':{'knock'},'hug':{'hug','embrace','armaround'},'kiss':{'kiss'},'whisper':{'whisper'},
 'refus':{'refuse','turnaway'},'slaughter':{'slaughter','touch','chop','throw','fistup'},'lit':{'lightfire'},'kindl':{'lightfire'},'blew':{'shofar'},'trumpet':{'shofar'},'played':{'play'},'wrote':{'write'},'write':{'write'},
 'ate':{'eat'},'eat':{'eat'},'drank':{'drink'},'drink':{'drink'},'broke':{'breakbread'},'heal':{'heal','touch'},'bled':{'bleed'},'bleed':{'bleed'},'sweat':{'sweat'},'shiver':{'shiver'},'trembl':{'shiver'},
 'laugh':{'laugh'},'nodded':{'nod'},'shook':{'headshake','shake'}})
STEM.update({'clap':{'clap'},'applaud':{'clap'},'scratch':{'scratchhead'},'wiped':{'wipetears','wipebrow'},'salut':{'salute'},'hush':{'shush'},'folded':{'armsfolded'},'stretch':{'stretch','reach','open2','present','touch'},
 'beat':{'beatbreast','fist','fistup'},'shaded':{'shadeeyes'},'sighed':{'handforehead','facepalm'}})
WARN={'took','take','put','held','hold','gather','burn','offer','kill','enter','sat','stood','ran','fell','fall','tore','rend','kiss','shook'}
def stem_cues(k):
    if k=='tear':return {'tear'}      # the verb; 'tears' (weeping) is not matched
    if k in CUE:return CUE[k]
    for st,v in STEM.items():
        if k.startswith(st):return v
    return None
NEG={'not','no','never','cannot','cant','nor','without','nobody','neither','didnt','dont','couldnt','wouldnt','wasnt','werent','none','unable','nothing'}
GEN={'word','words','term','laws','law','rules','rule','people','anyone','everyone','everything','kinds','kind','many','some','all','most'}
HYP={'would','might','if','whenever','imagine','suppose'}
def skip_reason(i,Ws):
    """negated ('do not touch', 'no one could touch'), hypothetical ('what would you do'), question, or a general statement ('the word covered many kinds') -> not a narrated physical action"""
    prev=[norm(x[3]) for x in Ws[max(0,i-4):i]]
    # only look back inside the same sentence
    sent=[]
    for x in reversed(Ws[max(0,i-4):i]):
        if str(x[3]).rstrip()[-1:] in '.?!':break
        sent.append(norm(x[3]))
    if any(x in ('smoke','cloud','curtain','veil','goat','light','fire') for x in sent[:5]) :return 'inanimate or animal subject'
    if sent and sent[0]=='holy' and norm(Ws[i][3])=='place':return 'noun (the Most Holy Place)'
    if any(x in NEG for x in sent):return 'negated'
    if any(x in HYP for x in sent):return 'hypothetical'
    if any(x in GEN for x in sent[:3]) and 'word' in sent+['']*0 :return 'general statement'
    if sent and sent[0] in ('word','words','term'):return 'general statement'
    if len(sent)>=2 and sent[1] in ('word','words','term'):return 'general statement'
    # question sentence: look forward to the end of the sentence
    for x in Ws[i:i+14]:
        e=str(x[3]).rstrip()[-1:]
        if e=='?':return 'question'
        if e in '.!':break
    return None
IGN=set()
import os
if len(sys.argv)>3 and os.path.exists(sys.argv[3]):
    for ln in open(sys.argv[3]):
        p=ln.split()
        if len(p)>=2 and p[0].isdigit():IGN.add((int(p[0]),norm(p[1])))
bad=0;n=0
for si,sc in enumerate(day['scenes']):
    if sc.get('card'):continue
    n0=sc.get('n0',sc['t0']);a0,a1=n0,n0+sc['dur']
    for a in sc.get('actors',[]):
        for iv in a.get('talk',[]) if isinstance(a.get('talk'),list) else []:
            if iv[1]<=iv[0]:print(f"TALK-REVERSED scene {si} {a['char']} talk {iv} (end before start: wrong word occurrence)");bad+=1;continue
            if iv[1]<a0-.05 or iv[0]>a1+.05:print(f"TALK-OUTSIDE scene {si} {a['char']} talk {iv} not in narration window {a0:.1f}-{a1:.1f}");bad+=1
    acts=[]
    for a in sc.get('actors',[]):
        for g in a.get('gest',[]) or []:acts.append((n0+g[0],g[1]))
        for d in a.get('do',[]) or []:acts.append((n0+d[0],d[1]))
        for l in a.get('link',[]) or []:acts.append((n0+l[0],l[2]))
    for wi,w in enumerate(W):
        if not(a0<=w[0]<a1):continue
        k=norm(w[3])
        if (si,k) in IGN:continue
        cue=stem_cues(k)
        if cue is not None or any(k.startswith(x) for x in WARN):
            why=skip_reason(wi,W)
            if why:print(f"skip  scene {si} '{w[3]}' @{w[0]:.1f}s: {why} (not a narrated action)");continue
        if cue is None:
            if any(k.startswith(x) for x in WARN):print(f"WARN scene {si} '{w[3]}' @{w[0]:.1f}s: physical verb has no action mapping - check by eye that it is acted")
            continue
        n+=1;ok=[x for x in acts if x[1] in cue]
        if not ok:print(f"MISS scene {si} '{w[3]}' @{w[0]:.1f}s: no {sorted(cue)[:4]} action by any actor");bad+=1
        else:
            d=min(ok,key=lambda x:abs(x[0]-(w[0]-.3)))[0]-w[0]
            if not(-.9<=d<=.3):print(f"OFF scene {si} '{w[3]}' @{w[0]:.1f}s: action starts {d:+.2f}s from the word");bad+=1
print(f"acttiming: {n} action words checked, {bad} problem(s)");sys.exit(1 if bad else 0)
