import json,asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
day={"scenes":[{"t0":0,"dur":3.0,"n0":1.0,"bg":"desert","cam":{"z":3.0,"x":-60,"y":-130},"props":[],"actors":[{"char":"hebWorker","seed":3.1,"s":1.0,"y":925,"x":900,"face":.2,"aw":[[0,0]],"talk":[[1.0,4.0]],"noidle":1}]}]}
json.dump(day,open('t23.json','w'))
words=json.load(open('words_day28_lip.json'))
def wordat(n):
    for w in words:
        if w[0]<=n<w[1]:return w
async def run(wf,out):
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day=t23.json&words={wf}');await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        ts=[i*.08 for i in range(0,26)];tiles=[]
        for t in ts:
            await pg.evaluate(f'ENG.render({t})');await pg.screenshot(path='/tmp/t22/_l.png',clip={'x':700,'y':400,'width':520,'height':460})
            im=Image.open('/tmp/t22/_l.png').convert('RGB').resize((260,230));w=wordat(1.0+t);d=ImageDraw.Draw(im);d.text((4,4),(w[3] if w else '-')+' %.2f'%(1.0+t),fill=(255,255,0));tiles.append(im)
        await b.close()
    cols=7;rows=(len(tiles)+cols-1)//cols;sheet=Image.new('RGB',(260*cols,230*rows))
    for i,im in enumerate(tiles):sheet.paste(im,((i%cols)*260,(i//cols)*230))
    sheet.save(out)
asyncio.run(run(sys.argv[1],sys.argv[2]))
