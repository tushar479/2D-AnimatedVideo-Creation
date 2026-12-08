"""Scene strip: python3 acttest2.py scene.json out.jpg t1,t2,... [cropx0,cropx1]"""
import asyncio,sys,json,subprocess
subprocess.run(['bash','/root/ensure_server.sh'])
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
sc=json.load(open(sys.argv[1]));out=sys.argv[2];ts=[float(x) for x in sys.argv[3].split(',')]
cx0,cx1=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,1920)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('http://localhost:8766/engine_full.html?day=day16.json&words=words_empty.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        await pg.evaluate('(d)=>{DAY={scenes:[d]};}',sc);tiles=[]
        for t in ts:
            await pg.evaluate('(t)=>ENG.render(t)',t);await pg.screenshot(path='/tmp/_s.jpg',type='jpeg',quality=88)
            im=Image.open('/tmp/_s.jpg').crop((cx0,250,cx1,950));dr=ImageDraw.Draw(im);dr.text((12,10),'t=%.2f'%t,fill=(255,255,255),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34),stroke_width=4,stroke_fill=(20,10,0));tiles.append(im)
        cols=2;rows=(len(tiles)+1)//2;w,h=tiles[0].size;sheet=Image.new('RGB',(w*cols,h*rows))
        for i,t in enumerate(tiles):sheet.paste(t,((i%cols)*w,(i//cols)*h))
        sheet=sheet.resize((sheet.width//2,sheet.height//2));sheet.save(out,quality=86);print(out,sheet.size);await br.close()
asyncio.run(main())
