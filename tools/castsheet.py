"""Cast sheet: renders every character (or the ones used in a day) in a labelled grid.
   python3 castsheet.py --all out.jpg            all CAST presets
   python3 castsheet.py --day day16.json out.jpg characters used in a day
   python3 castsheet.py --keys egSoldier,moses out.jpg
Optional: --hold spear   (give everyone that item)"""
import asyncio,sys,json,subprocess
subprocess.run(['bash','/root/ensure_server.sh'])
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
args=sys.argv[1:];out=args[-1];mode=args[0]
hold=args[args.index('--hold')+1] if '--hold' in args else None
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('http://localhost:8766/engine_full.html?day=day16.json&words=words_empty.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        allk=await pg.evaluate('Object.keys(CAST)')
        if mode=='--all':keys=allk
        elif mode=='--keys':keys=args[1].split(',')
        else:
            d=json.load(open('/root/proto/'+args[1]));keys=[];[keys.append(a['char']) for s in d['scenes'] for a in s.get('actors',[]) if a['char'] not in keys]
            for s in d['scenes']:
                for a in s.get('card',{}).get('under',{}).get('actors',[]) if s.get('card') else []:
                    if a['char'] not in keys:keys.append(a['char'])
        keys=[k for k in keys if k in allk];per=8;tiles=[]
        for i in range(0,len(keys),per):
            ch=keys[i:i+per];acts=[{'char':k,'seed':.3,'s':.9,'y':900,'x':130+j*235,'face':.2,'chain':1 if k.startswith('josephK') else 0,**({'hold':hold} if hold else {})} for j,k in enumerate(ch)]
            sc={'t0':0,'dur':3,'n0':0,'bg':'camp','opt':{'sky':'day','sx':1500,'oakx':-3000,'tentx':-3000},'nocut':1,'noact':1,'blur':0,'nofg':1,'actors':acts}
            await pg.evaluate('(d)=>{DAY={scenes:[d]};}',sc);await pg.evaluate('ENG.render(1)')
            await pg.screenshot(path='/tmp/_cs.jpg',type='jpeg',quality=90)
            im=Image.open('/tmp/_cs.jpg').crop((0,300,1920,960));dr=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
            for j,k in enumerate(ch):dr.text((130+j*235,628),k,fill=(255,255,255),font=f,anchor='ms',stroke_width=4,stroke_fill=(20,10,0))
            tiles.append(im)
        W=1920;H=sum(t.height for t in tiles);sheet=Image.new('RGB',(W,H));y=0
        for t in tiles:sheet.paste(t,(0,y));y+=t.height
        sheet.save(out,quality=88);print(len(keys),'characters ->',out,sheet.size);await br.close()
asyncio.run(main())
