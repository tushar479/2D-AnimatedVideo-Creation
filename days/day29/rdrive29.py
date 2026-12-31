import sys,asyncio
from playwright.async_api import async_playwright
a,b,step=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch()
        pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('http://localhost:8766/engine_full.html?day=day29f.json&words=words_day29_lip.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        tot=await pg.evaluate('ENG.TOT')
        n=int(tot*25)
        if b<0:
            print(n);return
        import os
        for f in range(a,min(b,n),step):
            if os.path.exists(f'/tmp/r29/frames/{f:05d}.jpg') and os.path.getsize(f'/tmp/r29/frames/{f:05d}.jpg')>5000:continue
            await pg.evaluate(f'ENG.render({f}/25)')
            await pg.screenshot(path=f'/tmp/r29/frames/{f:05d}.jpg',type='jpeg',quality=92)
            if f%500<step:print(f,flush=True)
        await br.close()
asyncio.run(main())
