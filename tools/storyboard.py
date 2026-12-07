#!/usr/bin/env python3
"""storyboard.py - shot-variety planner. Run AFTER director.py/dirfix.py, BEFORE castqa/render.
Usage: python3 storyboard.py dayNNf.json [out.json] [--apply]
Reports (always) and with --apply adds (never removes):
  * sc.roll   : +-1.6..2.4 deg dutch tilt on tense scenes (fear/shock/anger/grief), never two in a row, max 1 in 4
  * dir shot  : a close-up (z 1.7 on the most emotional actor) in the second half of emotional scenes that have no close-up
  * life      : 'crowd' on scenes with >=4 actors outdoors
Reports (no auto-change - creative calls for the writer):
  * runs of >=3 scenes with no wide (<1.1) or no close-up (>=1.5)
  * night/fire scenes that would suit sil=1 (silhouette) and scenes that would suit a sym image (dove/cross/lamp/crown)
"""
import json,sys
TENSE={'fear','shock','anger','grief','shame','plead','worry'}
def emos(sc):
    best=None;bk=0
    for a in sc.get('actors',[]):
        for e in a.get('emo') or []:
            if e[1] in TENSE and (e[2] if len(e)>2 and isinstance(e[2],(int,float)) else 1)>=bk:
                best,bk=a.get('char'),(e[2] if len(e)>2 and isinstance(e[2],(int,float)) else 1)
    return best
def zs(sc):return [d.get('z',1) for d in sc.get('dir',[])]
def main():
    f=sys.argv[1];apply='--apply' in sys.argv;rest=[a for a in sys.argv[2:] if not a.startswith('--')]
    out=rest[0] if rest else f.replace('.json','_sb.json')
    D=json.load(open(f));S=D['scenes'];last_roll=-9;rep=[];wide_run=close_run=0;added=dict(roll=0,close=0,crowd=0)
    for i,sc in enumerate(S):
        if sc.get('card'):wide_run=close_run=0;continue
        z=zs(sc) or [sc.get('cam',{}).get('z',1) if isinstance(sc.get('cam'),dict) and not isinstance(sc['cam'].get('z',1),list) else 1]
        has_close=max(z)>=1.5;has_wide=min(z)<1.1
        who=emos(sc);o=sc.get('opt') or {}
        if who:
            if apply and 'roll' not in sc and i-last_roll>=4 and not sc.get('sil'):
                sc['roll']=round((1.6+(i%3)*.4)*(1 if added['roll']%2==0 else -1),1);added['roll']+=1;last_roll=i
            if apply and not has_close and sc['dur']>=3.2:
                d=sc.setdefault('dir',[]);
                if not d:d.append({'t':0,'z':1.0})
                d.append({'t':round(sc['dur']*.55,2),'z':1.7,'who':who,'dy':300,'g':.9});has_close=True;added['close']+=1
        if apply and len([a for a in sc.get('actors',[]) if not a.get('exit')])>=4 and 'life' not in o and not sc.get('weather') and sc.get('bg') in('camp','desert','field','wild','mountain','gate'):
            o['life']=['crowd'];sc['opt']=o;added['crowd']+=1
        wide_run=0 if has_wide else wide_run+1;close_run=0 if has_close else close_run+1
        if close_run==3 or (close_run>3 and close_run%4==0):rep.append(f"scene {i} (t0={sc['t0']}): {close_run} scenes in a row with no close-up -> add a close-up / reaction shot")
        if wide_run==3 or (wide_run>3 and wide_run%4==0):rep.append(f"scene {i} (t0={sc['t0']}): {wide_run} scenes in a row with no wide shot -> add an establishing wide")
        if o.get('sky')=='night' and any(p.get('t')=='flame' for p in sc.get('props',[])) and not sc.get('sil'):rep.append(f"scene {i} (t0={sc['t0']}): night fire scene - consider sil=1 for a silhouette against the flames")
        if who and sc['dur']>=5 and not sc.get('sym') and i%4==0:rep.append(f"scene {i} (t0={sc['t0']}): emotional beat - a symbolic image (sym) could land here")
    print('\n'.join(rep) if rep else 'no shot-variety problems found')
    print('added:',added if apply else '(dry run, nothing changed)')
    if apply:json.dump(D,open(out,'w'));print('wrote',out)
main()
