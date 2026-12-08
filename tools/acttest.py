"""Acting test sheet. python3 acttest.py emo|gest out.jpg [char] [T]
 emo: one tile per emotion at time T (default 1.6); gest: one tile per gesture."""
import asyncio,sys,json,subprocess
subprocess.run(['bash','/root/ensure_server.sh'])
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
mode=sys.argv[1];out=sys.argv[2];ch=sys.argv[3] if len(sys.argv)>3 else 'moses';T=float(sys.argv[4]) if len(sys.argv)>4 else 1.6
EMOS='fear grief joy anger awe shame relief love worry shock pride resolve weary plead suspicion hope'.split()
GESTS='beckon plead shield mourn facehands bowlow chest gasp wring handsup reach fist embrace point shrug recoil'.split()
names=EMOS if mode=='emo' else GESTS
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('http://localhost:8766/engine_full.html?day=day16.json&words=words_empty.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        tiles=[];per=8
        for i in range(0,len(names),per):
            grp=names[i:i+per];acts=[]
            for j,nm in enumerate(grp):
                a={'char':ch,'seed':.3+j*.2,'s':.9,'y':900,'x':130+j*235,'face':.25}
                if mode=='emo':a['emo']=[[0.2,nm,1]]
                else:a['gest']=[[0.2,nm,3]]
                acts.append(a)
            sc={'t0':0,'dur':4,'n0':0,'bg':'camp','opt':{'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000},'nocut':1,'blur':0,'nofg':1,'actors':acts}
            await pg.evaluate('(d)=>{DAY={scenes:[d]};}',sc);await pg.evaluate('(t)=>ENG.render(t)',T)
            await pg.screenshot(path='/tmp/_at.jpg',type='jpeg',quality=90)
            im=Image.open('/tmp/_at.jpg').crop((0,300,1920,960));dr=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
            for j,nm in enumerate(grp):dr.text((130+j*235,628),nm,fill=(255,255,255),font=f,anchor='ms',stroke_width=4,stroke_fill=(20,10,0))
            tiles.append(im)
        sheet=Image.new('RGB',(1920,sum(t.height for t in tiles)));y=0
        for t in tiles:sheet.paste(t,(0,y));y+=t.height
        sheet.save(out,quality=88);print(out,sheet.size);await br.close()
asyncio.run(main())
