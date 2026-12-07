import subprocess;subprocess.run(['bash','/root/ensure_server.sh'])
# Whole-video sweep: every 0.5s flag cropped characters, heavy character overlap, occluded props. Usage: python3 sweep.py dayN.json words.json
import json,asyncio,sys
from playwright.async_api import async_playwright
day=sys.argv[1];wf=sys.argv[2] if len(sys.argv)>2 else 'words_day13.json'
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words={wf}')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        tot=await pg.evaluate('ENG.TOT');bad=[];t=.25;SCs=await pg.evaluate('DAY.scenes.map(s=>[s.t0,s.t0+s.dur])')
        while t<tot:
            if not any(a<=t<b for a,b in SCs):t+=.5;continue
            await pg.evaluate(f'ENG.render({t})');V=await pg.evaluate('ENG.vis()')
            if V.get('card'):
                ci=await pg.evaluate(f'ENG.cardInfo({t})')
                if ci and (ci['bot']>900 or ci['maxw']>1760):bad.append((t,'CARD-OVERFLOW',ci['kind'],round(ci['bot']),round(ci['maxw'])))
            if not V.get('card'):
                for q in V['props']:
                    if q['t']!='label' or q.get('la',1)<.3:continue
                    for a in V['actors']:
                        if a.get('exit'):continue
                        ox=min(q['sx']+q['lw']/2,a['hx1'])-max(q['sx']-q['lw']/2,a['hx0']);oy=min(q['sy']+q['lh']/2,a['hy1'])-max(q['sy']-q['lh']/2,a['hy0'])
                        if ox>10 and oy>10:bad.append((t,'LABEL-ON-FACE',a['char'],round(ox),round(oy)))
                for a in V['actors']:
                    if a.get('exit'):continue
                    if a['cropped'] and a['vis']>.15:bad.append((t,'CROPPED',a['char'],round(a['vis'],2)))
                    if a['overlap']>.6:bad.append((t,'HIDDEN',a['char'],round(a['overlap'],2)))
                for q in V['props']:
                    if q.get('occl') and q['s']>.3:bad.append((t,'PROP-BLOCKED',q['t'],q.get('occby')))
            t+=.5
        for b in bad:print(*b)
        print('issues:',len(bad),'in',round(tot),'s');await br.close()
asyncio.run(main())
