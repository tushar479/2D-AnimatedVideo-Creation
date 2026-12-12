#!/usr/bin/env python3
"""Framing check. usage: framecheck.py day.json words.json [step_s=0.5]
Renders every step seconds via ENG.vis() and flags cropped actors / occluded props. Needs server on :8766."""
import sys,json,asyncio,subprocess
from playwright.async_api import async_playwright
pass
day,words=sys.argv[1],sys.argv[2];step=float(sys.argv[3]) if len(sys.argv)>3 else .5
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words={words}')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=90000)
        D=json.load(open('/home/claude/proto/'+day));T=max(s['t0']+s['dur'] for s in D['scenes']) if 'scenes' in D else 0
        bad=[];t=0
        while t<T:
            await pg.evaluate(f'ENG.render({t})');V=await pg.evaluate('ENG.vis()')
            if not V.get('card'):
                for a in V['actors']:
                    if a['ok'] and a.get('cropped') and not a.get('back'):bad.append((round(t,1),'actor cropped',a['char']))
                for q in V['props']:
                    if q['ok'] and q.get('occl'):bad.append((round(t,1),'prop occluded',q['t']))
            t+=step
        seen=set()
        for b in bad:
            if (b[1],b[2]) in seen:continue
            seen.add((b[1],b[2]));print('FRAMING',b)
        print('FRAMECHECK',len(bad),'issues in',round(T),'s');await br.close()
asyncio.run(main())
