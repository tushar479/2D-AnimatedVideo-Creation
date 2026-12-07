import subprocess;subprocess.run(['bash','/root/ensure_server.sh'])
# Per-scene frame-time check. Usage: python3 timecheck.py dayN.json words.json [limit_s=1.0]
import asyncio,sys,time
from playwright.async_api import async_playwright
day=sys.argv[1];wf=sys.argv[2];lim=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words={wf}')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        SC=await pg.evaluate('DAY.scenes.map(s=>[s.t0,s.dur])');slow=[];tot=0
        for t0,d in SC:
            w=0
            for u in (.25,.5,.75):
                T=t0+d*u;a=time.time();await pg.evaluate(f'ENG.render({T})');await pg.screenshot(path='/tmp/tc.jpg',type='jpeg',quality=80);w=max(w,time.time()-a)
            tot+=w*d*24
            if w>lim:slow.append((round(t0,1),round(d,1),round(w,2)))
        for s in slow:print('SLOW scene t0=%s dur=%s  %ss/frame'%s)
        print('slow scenes:',len(slow),'of',len(SC),'| est render cpu-seconds:',round(tot));await br.close()
asyncio.run(main())
