# Visual check: one labelled frame per must-see need, 6 per sheet (2x3). Usage: python3 qasheet.py dayN.json [needsmod] [outprefix]
import json,asyncio,sys,re
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
day=sys.argv[1];nm=sys.argv[2] if len(sys.argv)>2 else 'needs13';pre=sys.argv[3] if len(sys.argv)>3 else '/tmp/r13/vcheck'
N=__import__(nm).N;import os;WJ=json.load(open(os.environ.get('WORDS','/root/proto/words_day13.json')))
norm=lambda w:re.sub(r"[^a-z']","",w.lower())
def when(l,w,n):
    c=[x for x in WJ if x[2]=='L%d'%l and norm(x[3])==norm(w)];return c[n][0] if len(c)>n else None
F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',22)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words='+os.environ.get('WORDSF','words_day13.json')+'')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        ims=[]
        for l,w,n,spec in N:
            T=when(l,w,n)
            if T is None:continue
            await pg.evaluate(f'ENG.render({T+.3})');await pg.screenshot(path='/tmp/r13/_v.jpg',type='jpeg',quality=80)
            im=Image.open('/tmp/r13/_v.jpg').resize((960,540));d=ImageDraw.Draw(im)
            d.rectangle((0,0,960,32),fill=(0,0,0));d.text((6,4),f'L{l} "{w}" must show: {spec}  @{T:.1f}s',font=F,fill=(255,255,0));ims.append(im)
        for s in range(0,len(ims),6):
            ch=ims[s:s+6];sh=Image.new('RGB',(1920,540*((len(ch)+1)//2)))
            for k,im in enumerate(ch):sh.paste(im,((k%2)*960,(k//2)*540))
            sh.save(f'{pre}{s//6+1}.jpg',quality=82)
        print(len(ims),'frames,',(len(ims)+5)//6,'sheets');await br.close()
asyncio.run(main())
