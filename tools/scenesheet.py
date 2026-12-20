# One labelled mid-scene frame per scene, 9 per sheet (3x3). usage: python3 scenesheet.py dayNf.json words.json outprefix [offset 0..1]
import json,asyncio,sys
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
day,wf,pre=sys.argv[1:4];off=float(sys.argv[4]) if len(sys.argv)>4 else .5
S=json.load(open(day))['scenes'];F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',20)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words={wf}');await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        ims=[]
        for i,s in enumerate(S):
            T=s['t0']+s['dur']*off;await pg.evaluate(f'ENG.render({T})');await pg.screenshot(path='/tmp/_ss.jpg',type='jpeg',quality=80)
            im=Image.open('/tmp/_ss.jpg').resize((640,360));d=ImageDraw.Draw(im);d.rectangle((0,0,640,24),fill=(0,0,0));d.text((4,2),f'#{i} {T:.1f}s',font=F,fill=(255,255,0));ims.append(im)
        for k in range(0,len(ims),9):
            ch=ims[k:k+9];sh=Image.new('RGB',(1920,360*((len(ch)+2)//3)))
            for j,im in enumerate(ch):sh.paste(im,((j%3)*640,(j//3)*360))
            sh.save(f'{pre}{k//9+1}.jpg',quality=84)
        print(len(ims),'scenes',(len(ims)+8)//9,'sheets');await br.close()
asyncio.run(main())
