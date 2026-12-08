"""Real-day strip: python3 acttest3.py day.json words.json out.jpg sceneIdx t1,t2,.. (rel times)"""
import asyncio,sys,json,subprocess
subprocess.run(['bash','/root/ensure_server.sh'])
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
day,words,out,si=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]);ts=[float(x) for x in sys.argv[5].split(',')]
d=json.load(open('/root/proto/'+day));t0=d['scenes'][si]['t0']
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words={words}')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000);tiles=[]
        for t in ts:
            await pg.evaluate('(t)=>ENG.render(t)',t0+t);await pg.screenshot(path='/tmp/_s.jpg',type='jpeg',quality=88)
            im=Image.open('/tmp/_s.jpg');dr=ImageDraw.Draw(im);dr.text((12,10),'scene %d t=%.2f'%(si,t),fill=(255,255,255),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40),stroke_width=5,stroke_fill=(20,10,0));tiles.append(im)
        w,h=tiles[0].size;sheet=Image.new('RGB',(w*2,h*((len(tiles)+1)//2)))
        for i,t in enumerate(tiles):sheet.paste(t,((i%2)*w,(i//2)*h))
        sheet=sheet.resize((sheet.width//2,sheet.height//2));sheet.save(out,quality=86);print(out,sheet.size);await br.close()
asyncio.run(main())
