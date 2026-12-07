"""autoact.py - place emotion / gesture / gaze beats from the NARRATION (words timing), so acting matches the story.
  python3 autoact.py day.json words.json out.json [--force] [--report]
Scans words per scene; a keyword adds emo/gest to the SUBJECT actor (name found just before the keyword) or to all
actors for group words. Authored beats are never overwritten (actors that already have emo/gest are skipped unless --force).
Prints coverage: emotion words found vs acted."""
import json,sys,re
RULES=[ # regex, emo, gest(or None), gest_dur, scope  (scope: subj = named actor else first; all = every actor)
 (r'^(mourned|mourning|grieved|lament\w*|wailed)$','grief','mourn',2.2,'subj'),
 (r'^(wept|weep|weeping|cried|cry|crying|sobbed|sorrow|sorrowful)$','grief',None,0,'subj'),
 (r'^(died|death|dead|dying|buried|burial|coffin|funeral)$','grief',None,0,'all'),
 (r'^(feared|fear|afraid|terrified|terror|trembled|dread|frightened|panic\w*)$','fear','recoil',1.4,'all'),
 (r'^(rejoiced|rejoice|joy|joyful|glad|celebrated|celebrate|laughed|happy|danced|praised|sang)$','joy','handsup',1.6,'all'),
 (r'^(angry|anger|furious|wrath|rage|enraged|hated|hate|jealous|envied|envy)$','anger','fist',1.4,'subj'),
 (r'^(amazed|wonder|marvel\w*|astonished|stunned|speechless|shocked)$','shock','gasp',1.2,'all'),
 (r'^(awe|awesome|glory|glorious|majesty|majestic|holy|presence)$','awe',None,0,'all'),
 (r'^(ashamed|shame|guilt|guilty|confessed|confess|sinned|repented|regret\w*)$','shame',None,0,'subj!'),
 (r'^(relieved|relief|spared|delivered|rescued|saved|safe|safely)$','relief',None,0,'all'),
 (r'^(loved|love|kissed|tenderly|reunited|reunion|embraced|hugged|wept\s+on)$','love','embrace',1.8,'subj'),
 (r'^(worried|anxious|troubled|distressed|famine|starving|starve|hungry|hunger|desperate)$','worry','wring',1.8,'all'),
 (r'^(pleaded|begged|beg|please|mercy|implored|entreated|pleading)$','plead','plead',1.8,'subj'),
 (r'^(bowed|bowing|knelt|kneeled|worshipped|prostrate|bow)$',None,'bowlow',1.8,'subj'),
 (r'^(beckoned|summoned|called)$',None,'beckon',1.4,'subj!'),
 (r'^(swore|oath|promise|promised|vow|vowed|blessed|blessing)$',None,'chest',1.6,'subj!'),
 (r'^(suspected|accused|spies|spy|doubted|doubt|distrust\w*)$','suspicion',None,0,'subj!'),
 (r'^(hoped|hope|trusted|believed|faith|prayed|prayer)$','hope',None,0,'all'),
 (r'^(proud|honored|honoured|exalted|ruler|governor|crowned|triumph\w*)$','pride',None,0,'subj!'),
 (r'^(determined|resolved|vowed|refused|insisted|courage|brave)$','resolve',None,0,'subj!'),
 (r'^(tired|weary|old|aged|sick|ill|frail|weak|slave|slaves|slavery|bitter|labor|labour|burdens?)$','weary',None,0,'subj!'),
]
NAMES={'jacob':['jacob','israel'],'israel':['jacob'],'joseph':['joseph'],'pharaoh':['pharaoh'],'judah':['judah'],'reuben':['reuben'],'benjamin':['benjamin'],'laban':['laban'],'moses':['moses'],'aaron':['aaron'],'zipporah':['zipporah'],'jethro':['jethro'],'miriam':['miriam'],'rachel':['rachel'],'leah':['leah'],'esau':['esau'],'isaac':['isaac'],'rebekah':['rebekah'],'sarah':['sarah'],'abraham':['abraham'],'brothers':['*'],'brother':['*'],'sons':['*'],'people':['*'],'they':['*'],'everyone':['*'],'all':['*'],'he':[],'she':[]}
norm=lambda w:re.sub(r"[^a-z']","",w.lower())
def actors_for(sc,subj):
    acts=[a for a in sc.get('actors',[]) if not a.get('exit')]
    if subj=='*':return acts
    return [a for a in acts if any(a['char'].lower().startswith(n) for n in subj)]
def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')];force='--force' in sys.argv
    day=json.load(open(args[0]));W=json.load(open(args[1]));outp=args[2]
    words=[(w[0],w[1],w[2],norm(w[3])) for w in W]
    hits=0;acted=0;rep=[]
    for si,sc in enumerate(day['scenes']):
        if sc.get('card') or not sc.get('actors'):continue
        n0=sc.get('n0',0);dur=sc.get('dur',0)
        ws=[w for w in words if n0-.05<=w[0]<n0+dur]
        evs=[]
        for i,w in enumerate(ws):
            for rx,emo,gst,gd,scope in RULES:
                if re.match(rx,w[3]):
                    subj=None
                    if any(ws[j][3] in ('not','no','never','dont','don\'t','nor','without') for j in range(max(0,i-4),i)):break
                    for j in range(i-1,max(-1,i-13),-1):
                        if ws[j][3] in NAMES and NAMES[ws[j][3]]:subj=NAMES[ws[j][3]];break
                    evs.append((w[0]-n0,w[3],emo,gst,gd,scope,subj));break
        # de-dup events closer than 1.6s of the same emotion
        last={};E2=[]
        for e in evs:
            k=(e[2],e[3])
            if k in last and e[0]-last[k]<1.6:continue
            last[k]=e[0];E2.append(e)
        for t,w,emo,gst,gd,scope,subj in E2:
            hits+=1;tt=max(0.0,round(t-.3,2));targets=[]
            if subj:targets=actors_for(sc,subj)
            if not targets and scope.endswith('!'):continue
            if not targets:
                acts=[a for a in sc['actors'] if not a.get('exit')]
                targets=acts if scope=='all' else acts[:1]
            done=False
            for a in targets:
                if (a.get('emo') or a.get('gest')) and not force and not a.get('_auto'):continue
                a['_auto']=1
                if emo:
                    a.setdefault('emo',[]).append([tt,emo,1.0 if (a is targets[0] or scope=='all') else .7]);a['emo'].append([round(tt+2.4,2),'none']);done=True
                if gst and (a is targets[0]) and not a.get('rot') and not a.get('sit') and not a.get('armN') and not a.get('aw'):
                    a.setdefault('gest',[]).append([tt,gst,gd]);done=True
                rep.append(f"scene {si} t+{tt}: {w} -> {a['char']}: {emo or ''} {gst or ''}")
            acted+=1 if done else 0
    for sc in day['scenes']:
        for a in sc.get('actors',[]):
            a.pop('_auto',None)
            for k in ('emo','gest'):
                if k in a:a[k]=sorted(a[k],key=lambda p:p[0])
    json.dump(day,open(outp,'w'));print(f'emotion/gesture words: {hits}, acted: {acted}, beats added: {len(rep)}')
    if '--report' in sys.argv:print('\n'.join(rep[:80]))
main()
