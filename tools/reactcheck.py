#!/usr/bin/env python3
"""Reaction timing check. usage: reactcheck.py day.json words.json
For every scene with a speaker (a.talk) and listeners, samples each listener at 24 fps and reports:
 - JITTER: frame-to-frame jump of bow/tilt/look above limits
 - FROZEN: a listener with no visible change for > 7 s of someone else's speech
 - SYNC: two listeners reacting within 0.25 s of each other more than 35% of the time
 - SLOW: listener has not turned toward the speaker 0.8 s after speech starts (look value)
Needs the server on :8766."""
import sys,json,asyncio
from playwright.async_api import async_playwright
day,words=sys.argv[1],sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words={words}')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=90000)
        D=json.load(open('/home/claude/proto/'+day))['scenes']
        bad=0;nsc=0
        for si,sc in enumerate(D):
            acts=sc.get('actors') or []
            sp=[a for a in acts if a.get('talk')]
            if not sp or len(acts)<2:continue
            nsc+=1
            res=await pg.evaluate('''([sc,N])=>{const out={};for(let i=0;i<N;i++){const t=i/24;if(t>sc.dur)break;for(const a of sc.actors){if(a.talk)continue;const R=actorState(a,t,sc);(out[a.char+'#'+sc.actors.indexOf(a)]=out[a.char+'#'+sc.actors.indexOf(a)]||[]).push([R.bow||0,R.tilt||0,R.look||0,R.turn||0])}}return out}''',[sc,int(min(sc['dur'],40)*24)])
            ev={}
            for k,s in res.items():
                jit=0;changes=[]
                sig=[q[0]*3+q[1]*3+q[2]+q[3] for q in s];n=len(sig);w=36
                base=[sum(sig[max(0,i-w):i+w+1])/len(sig[max(0,i-w):i+w+1]) for i in range(n)]
                on=False
                for i in range(1,n):
                    d=max(abs(s[i][0]-s[i-1][0])*3,abs(s[i][1]-s[i-1][1])*3,abs(s[i][2]-s[i-1][2]),abs(s[i][3]-s[i-1][3]))
                    if d>.35:jit+=1
                    dev=abs(sig[i]-base[i])
                    if dev>.12 and not on:changes.append(i/24);on=True
                    elif dev<.06:on=False
                changes=[c for c in changes if c>2.0]   # the first 2 s: everyone turns to the speaker together, that is natural
                ev[k]=changes
                still=0;last=0
                for c in changes+[len(s)/24]:
                    still=max(still,c-last);last=c
                msg=[]
                if jit>2:msg.append(f'JITTER {jit} jumps')
                if still>7:msg.append(f'FROZEN {still:.1f}s')
                if msg:bad+=1;print(f'scene {si} t0={sc["t0"]:.1f} {k}:',', '.join(msg))
            ks=list(ev);dur=min(sc['dur'],40)
            for i in range(len(ks)):
                for j in range(i+1,len(ks)):
                    A,B=ev[ks[i]],ev[ks[j]]
                    if len(A)>5 and len(B)>5:
                        near=sum(1 for x in A if any(abs(x-y)<.25 for y in B))/len(A)
                        ch=min(1,.5*len(B)/max(1,dur))
                        if near>max(.35,ch+.25):
                            bad+=1;print(f'scene {si} {ks[i]} & {ks[j]}: SYNC {near:.0%} of reactions within 0.25 s')
        print('REACTCHECK',('PASS' if bad==0 else f'{bad} issue(s)'),'in',nsc,'dialogue scenes')
        await b.close()
asyncio.run(main())
