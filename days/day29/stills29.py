import asyncio,sys,json
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
d=json.load(open('day29f.json'))['scenes'];n=int(sys.argv[1]) if len(sys.argv)>1 else 0
# one frame per non-card scene (35% in), plus card scenes
fr=[(i,s['t0']+s['dur']*.4) for i,s in enumerate(d)]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('http://localhost:8766/engine_full.html?day=day29f.json&words=words_day29_lip.json');await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        for i,t in fr:
            await pg.evaluate(f'ENG.render({t})');await pg.screenshot(path=f'/tmp/s29/{i:03d}.jpg',type='jpeg',quality=70)
        await br.close()
asyncio.run(main())
for k in range(0,len(fr),20):
    S=Image.new('RGB',(1920,1080))
    for j,(i,t) in enumerate(fr[k:k+20]):
        im=Image.open(f'/tmp/s29/{i:03d}.jpg').resize((384,216));dr=ImageDraw.Draw(im);dr.text((4,4),f'{i} {t:.0f}s',fill=(255,255,0));S.paste(im,((j%5)*384,(j//5)*216))
    S.save(f'/tmp/s29/sheet{k//20}.jpg',quality=82)
print(len(fr))
