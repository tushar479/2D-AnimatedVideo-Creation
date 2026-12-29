import sys,asyncio,os
from playwright.async_api import async_playwright
from PIL import Image,ImageChops
day=sys.argv[1];K=int(sys.argv[2]);os.makedirs('/tmp/reg',exist_ok=True)
async def shots(page_name,tag,fr):
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/{page_name}?day=day{day}f.json&words=words_day{day}.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        for f in fr:
            await pg.evaluate(f'ENG.render({f}/25)');await pg.screenshot(path=f'/tmp/reg/{tag}{day}_{f:05d}.png')
        await br.close()
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page()
        await pg.goto(f'http://localhost:8766/engine_full.html?day=day{day}f.json&words=words_day{day}.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000);tot=await pg.evaluate('ENG.TOT');await br.close()
    n=int(tot*25);fr=[int(n*(i+.5)/K) for i in range(K)]
    await shots('engine_old.html','o',fr);await shots('engine_full.html','n',fr)
    rows=[]
    for f in fr:
        a=Image.open(f'/tmp/reg/o{day}_{f:05d}.png').convert('RGB');b=Image.open(f'/tmp/reg/n{day}_{f:05d}.png').convert('RGB')
        d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>24 else 0);pct=sum(d.histogram()[255:])/(1920*1080)*100
        rows.append((f,pct,a,b,d))
    W=640;H=360;S=Image.new('RGB',(W*3,H*len(rows)))
    for i,(f,pct,a,b,d) in enumerate(rows):
        for j,im in enumerate((a,b,d.convert('RGB'))):S.paste(im.resize((W,H)),(j*W,i*H))
        print(f,'%.2f%% pixels differ'%pct)
    S.save(f'/tmp/reg/sheet{day}.jpg',quality=80)
asyncio.run(main())
