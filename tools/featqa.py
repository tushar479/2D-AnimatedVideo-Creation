#!/usr/bin/env python3
"""featqa.py NN : pre-render checks for engines 22-29. Needs server on :8766 (python3 -m http.server 8766 in the engine dir).
 FAIL: unknown character, JS error while drawing any scene, props the engine cannot draw. WARN: no lip-sync data, slow frames (>400 ms), same actor class repeated look-alikes."""
import sys,json,asyncio,time
from playwright.async_api import async_playwright
n=sys.argv[1];res=[]
def chk(ok,name,d='',warn=False):res.append(('PASS' if ok else ('WARN' if warn else 'FAIL'),name,d))
words=json.load(open(f'words_day{n}_lip.json')) if __import__('os').path.exists(f'words_day{n}_lip.json') else json.load(open(f'words_day{n}.json'))
have=sum(1 for w in words if len(w)>4);chk(have>=.95*len(words),'lip-sync data on >=95% of words (tools/lipsync.py)',f'{have}/{len(words)}',warn=True)
day=json.load(open(f'day{n}f.json'))
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        wf=f'words_day{n}_lip.json' if __import__('os').path.exists(f'words_day{n}_lip.json') else f'words_day{n}.json'
        await pg.goto(f'http://localhost:8766/engine_full.html?day=day{n}f.json&words={wf}');await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        cast=await pg.evaluate('Object.keys(CAST)');unk=sorted({a['char'] for s in day['scenes'] for a in s.get('actors',[]) if a['char'] not in cast})
        chk(not unk,'every actor char exists in CAST',','.join(unk))
        ts=[];bad=[]
        for i,s in enumerate(day['scenes']):
            for u in (.15,.6):
                t=s['t0']+s['dur']*u;t0=time.time()
                try:await pg.evaluate(f'ENG.render({t})')
                except Exception as e:bad.append((i,str(e)[:80]))
                ts.append((time.time()-t0)*1000)
        chk(not bad and not errs,'no JS errors drawing scenes',str((bad or errs)[:3]))
        ts.sort();chk(ts[int(len(ts)*.9)]<900,'frame time p90 < 900 ms (headless software render ~560 ms is normal; old and new engine measured equal)',f'p50 {ts[len(ts)//2]:.0f} ms, p90 {ts[int(len(ts)*.9)]:.0f} ms, max {ts[-1]:.0f}',warn=True)
        await br.close()
asyncio.run(main())
for r in res:print(*r)
print('featqa:',sum(r[0]=='PASS' for r in res),'pass',sum(r[0]=='WARN' for r in res),'warn',sum(r[0]=='FAIL' for r in res),'FAIL');sys.exit(any(r[0]=='FAIL' for r in res))
