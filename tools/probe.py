import asyncio,sys,json
from playwright.async_api import async_playwright
day=sys.argv[1];ts=[float(x) for x in sys.argv[2].split(',')];want=sys.argv[3] if len(sys.argv)>3 else None
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words=words_day13.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        for t in ts:
            await pg.evaluate(f'ENG.render({t})');V=await pg.evaluate('ENG.vis()')
            print(t,'cz=%.2f'%V.get('cz',0),[(q['t'],round(q['sx']),round(q['sy']),round(q['s'],2),q['ok']) for q in V['props'] if not want or q['t']==want])
        await br.close()
asyncio.run(main())
