import json,sys,asyncio
from playwright.async_api import async_playwright
sc={"scenes":[{"t0":0,"dur":6,"n0":0,"bg":"camp","opt":{"sky":"gold","sx":420,"sy":300,"oakx":-3000,"tentx":-3000},"grade":"glory","nocut":1,"frame":False,"cam":{"z":1.0},
 "props":[{"t":"goat","x":1250,"y":935,"s":1.5,"g":1},{"t":"tabframe","x":1650,"y":900,"s":.8,"g":1}],
 "actors":[{"char":"aaron","seed":.3,"s":1.25,"y":935,"x":760,"face":.6,"emo":[[0,"reverence",1]],"gaze":[[0,"cam"]],"aw":[[0,1]],"armN":[[0,[120,-250]]],"armF":[[0,[60,-30]]]}]}]}
json.dump(sc,open('looktest.json','w'))
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch()
        for look in (0,1):
            pg=await br.new_page(viewport={'width':1920,'height':1080});errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(f'http://localhost:8766/engine_full.html?day=looktest.json&words=words_day29.json&look={look}')
            await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=30000)
            await pg.evaluate('ENG.render(1)');await pg.locator('#c').screenshot(path=f'/tmp/look{look}.png');print(look,errs)
        await br.close()
asyncio.run(main())
