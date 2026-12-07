# Narration-timed auto camera: cut on clause/sentence ends, punch in on emphasis words.
import re
from lexicon import PROPS,CHARS
EMPH={'sold','dead','blood','killed','died','pit','dream','dreams','dreamed','prison','silver','king','pharaoh','god','lord','famine','ring','ruler','lied','thrown','torn','hate','hated','betrayed','forgave','forgive','mercy','miracle','light','fire','flood','save','saved','promise','covenant','blessed','cursed','wept','cried','fled','ran'}
PAT=[(1.0,1.10,0),(1.32,1.42,1),(1.15,1.25,2),(1.5,1.38,1),(1.08,1.18,2),(1.4,1.52,1)]
def cut_times(WJ,t0,t1,minseg=1.5,maxseg=3.4):
    ws=[w for w in WJ if t0<=w['s']<t1]
    cand=[]
    for w in ws:
        if re.search(r'[,.;:?!]$',w['w']):cand.append(round(w['e'],3))
        if re.sub(r'[^a-z]','',w['w'].lower()) in EMPH and w['s']-.1>t0+minseg*.6:cand.append(round(w['s']-.1,3))
    cuts=[];last=t0
    for c in sorted(set(cand)):
        if c-last>=minseg and t1-c>=minseg*.8:cuts.append(c);last=c
    # split overlong segments evenly
    pts=[t0]+cuts+[t1];out=[t0]
    for a,b in zip(pts,pts[1:]):
        n=int((b-a)//maxseg)
        for k in range(1,n+1):out.append(round(a+(b-a)*k/(n+1),3))
        out.append(b)
    return sorted(set(out))[1:-1]
def narr_cut(SC,WJ,kfp,mindur=3.4):
    out=[];idx=0
    for s in SC:
        if s.get('card') or 'cam' in s or s['dur']<mindur or s.get('nocut'):out.append(s);continue
        t0=s['t0'];t1=t0+s['dur']
        moodt=[]  # (absolute time, actor) of every mood change inside this scene
        for a in s.get('actors',[]):
            for u,nm in (a.get('mood') or [])[1:]:
                T=t0+u-s.get('toff',0)
                if t0+.3<T<t1-.5:moodt.append((round(T,3),a))
        base=cut_times(WJ,t0,t1)
        cuts=sorted(set(base+[round(T-.15,3) for T,_ in moodt]+[round(T+1.5,3) for T,_ in moodt if T+1.5<t1-.8]))
        # drop cuts closer than 1.2 s, keeping mood cuts first
        keep=[]
        for c in cuts:
            if all(abs(c-k)>=1.2 for k in keep) or any(abs(c-(T-.15))<.01 or abs(c-(T+1.5))<.01 for T,_ in moodt):keep.append(c)
        pts=[t0]+sorted(keep)+[t1]
        acts=[a for a in s.get('actors',[]) if a['char'] not in('angel',)]
        for i,(a_,b_) in enumerate(zip(pts,pts[1:])):
            L=b_-a_;z0,z1,m=PAT[(idx+i)%len(PAT)]
            emph=any(re.sub(r'[^a-z]','',w['w'].lower()) in EMPH and a_-.15<=w['s']<b_ for w in WJ)
            if emph:z0,z1,m=1.25,1.5,1
            react=next((a for T,a in moodt if a_-.2<=T<b_ and abs(kfp(a.get('rot',0),(a_-t0)+s.get('toff',0)+L/2))<.4),None)
            narr={k for w in WJ if a_-.2<=w['s']<b_ for k in [re.sub(r"[^a-z']","",w['w'].lower()).replace("'s",'')] if k in CHARS and not CHARS[k].startswith('chars')}
            nchars={x for k in narr for x in CHARS[k].split('|')}
            if react is not None and nchars and react['char'] not in nchars and any(a['char'] in nchars for a in acts):react=None
            if react is None:
                for a in acts:
                    tk=a.get('talk')
                    if tk and idx+i>=0 and (idx+i)%2==0:
                        ov=sum(max(0,min(b_,y)-max(a_,x)) for x,y in tk)
                        if ov>.6*L and abs(kfp(a.get('rot',0),(a_-t0)+s.get('toff',0)+L/2))<.4:react=a;break
            ns=dict(s);ns['t0']=round(a_,3);ns['dur']=round(L,3);ns['n0']=ns['t0'];ns['toff']=round(s.get('toff',0)+(a_-t0),3)
            ns['hard']=True if i>0 else s.get('hard',False)
            tm=(a_-t0)+L/2+s.get('toff',0);dr=1 if (idx+i)%2==0 else -1
            if react is not None and not any(p['t'] in {x.split(':')[1] for w in WJ if a_-.2<=w['s']<b_ for sp in [PROPS.get(re.sub(r"[^a-z']","",w['w'].lower()).replace("'s",''))] if sp for x in sp.split('|') if x.startswith('prop:')} for p in s.get('props',[])):
                zc0,zc1=1.9,2.25
                fx=kfp(react['x'],tm);fy=kfp(react['y'],tm)-440*kfp(react['s'],tm)
                # two-shot: keep a neighbour who stands close to the focus character in frame instead of cropping him
                nb=[a for a in acts if a is not react and abs(kfp(a['x'],tm)-fx)<560 and abs(kfp(a.get('rot',0),tm))<.4]
                if nb:
                    xs2=[fx]+[kfp(a['x'],tm) for a in nb];span=max(xs2)-min(xs2)+420
                    zc1=max(1.3,min(zc1,1920/span));zc0=min(zc0,zc1*.95);fx=(max(xs2)+min(xs2))/2
                lim_x=960*(1-1/zc1);lim_y=540*(1-1/zc1)
                cx=max(-lim_x,min(lim_x,fx-960));cy=max(-lim_y,min(lim_y,fy-520))
                ns['cam']={'z':[[0,zc0],[round(L,3),zc1]],'x':[[0,cx],[round(L,3),cx+20*dr]],'y':[[0,cy],[round(L,3),cy]]}
                ns['react']=react['char'];out.append(ns);continue
            if acts and m:
                if m==1:
                    cand=[a for a in acts if abs(kfp(a.get('rot',0),tm))>.4] or [a for a in acts if a['char'] in nchars] or acts
                    a=max(cand,key=lambda a:kfp(a['s'],tm));rt=kfp(a.get('rot',0),tm);ext=(170*kfp(a['s'],tm)*(1 if kfp(a.get('face',1),tm)>=0 else -1)*(1 if rt>0 else -1)) if abs(rt)>.8 else 0
                    xs=[kfp(a['x'],tm)+ext];ys=[kfp(a['y'],tm)-300*kfp(a['s'],tm)]
                else:
                    xs=[kfp(a['x'],tm) for a in acts];ys=[kfp(a['y'],tm)-260*kfp(a['s'],tm) for a in acts]
                # keep narrated props in frame: add them to the focus and cap the zoom so everything fits
                nar=set()
                for w in WJ:
                    if a_-.2<=w['s']<b_:
                        sp=PROPS.get(re.sub(r"[^a-z']","",w['w'].lower()).replace("'s",''))
                        if sp:nar.update(x.split(':')[1] for x in sp.split('|') if x.startswith('prop:'))
                pp=[p for p in s.get('props',[]) if p['t'] in nar and any(kfp(p['s'],tt)>.2 for tt in (tm-L/2,tm,tm+L/2))]
                if pp:
                    # prop positions at the segment's start/mid/end; frame the union of actor(s) and props
                    px=[kfp(p['x'],tt) for p in pp for tt in (tm-L/2,tm,tm+L/2) if kfp(p['s'],tt)>.2]
                    py=[kfp(p['y'],tt)-120 for p in pp for tt in (tm,)]
                    axs=[kfp(a['x'],tm) for a in acts];allx=px+[x-330 for x in axs]+[x+330 for x in axs];ally=ys+py
                    span=max(allx)-min(allx)+420
                    zfit=max(1.0,min(z1,1920/span))
                    z0=min(z0,zfit);z1=zfit
                    if abs(z1-z0)<.02:z1=z0*1.03
                    xs=[(max(allx)+min(allx))/2];ys=[(max(ally)+min(ally))/2+80]
                fx=sum(xs)/len(xs);fy=sum(ys)/len(ys)
                lim_x=960*(1-1/z1);lim_y=540*(1-1/z1)
                cx=max(-lim_x,min(lim_x,fx-960));cy=max(-lim_y,min(lim_y,fy-540+60));p=60*dr
                ns['cam']={'z':[[0,z0],[round(L,3),z1]],'x':[[0,cx-p],[round(L,3),cx+p]],'y':[[0,cy*.9],[round(L,3),cy]]}
            else:ns['cam']={'z':[[0,z0],[round(L,3),z1]],'x':[[0,-70*dr],[round(L,3),70*dr]]}
            out.append(ns)
        idx+=len(pts)-1
    SC[:]=out
