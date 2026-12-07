import sys,json,asyncio
from playwright.async_api import async_playwright
fr=json.load(open('/tmp/fr.json'));k=int(sys.argv[1]);fr=fr[k::2]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('http://localhost:8766/engine_full.html?day=day20f.json&words=words_day20.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        for f in fr:
            await pg.evaluate(f'ENG.render({f}/24)');await pg.screenshot(path=f'/tmp/r20/frames/{f:05d}.jpg',type='jpeg',quality=92)
        await br.close()
asyncio.run(main())
