#!/usr/bin/env python3
"""thumb.py <meta.json> <outdir> [--engine DIR]
Builds landscape (1280x720) + vertical (1080x1920) thumbnails per rules/youtube-rules.md and writes <outdir>/thumbNN.meta.json.
meta.thumb = {char, char_x, char_s, char_y, emo, props:[{t,x,y,s,g,..}], headline:[l1,l2], subline, sky, grade, words(optional)}
Needs engine_full.html in --engine (default /home/claude/proto) and playwright. Auto-fits every text so it never leaves the image."""
import sys,os,json,subprocess,time,urllib.request
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
import numpy as np
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
Y=(255,216,74);W=(255,255,255)
def F(s):return ImageFont.truetype(FONT,int(s))
def fit(d,text,maxw,size,minsize=40):
    while size>minsize and d.textlength(text,font=F(size))+2*max(4,size//12)>maxw:size-=4
    return size
def txt(d,xy,t,size,fill,anchor='la'):
    d.text(xy,t,font=F(size),fill=fill,anchor=anchor,stroke_width=max(4,size//12),stroke_fill=(0,0,0))

def pop(im,glow=None):
    """Make a thumbnail punchier: saturation, contrast, soft glow at `glow`=(x,y,r) fractions, vignette, sharpen. Use meta.thumb.pop=1."""
    im=ImageEnhance.Color(im).enhance(1.35);im=ImageEnhance.Contrast(im).enhance(1.18);im=ImageEnhance.Brightness(im).enhance(1.04)
    w,h=im.size;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);a=np.asarray(im).astype(np.float32)
    if glow:
        gx,gy,gr=glow[0]*w,glow[1]*h,glow[2]*w;g=np.exp(-(((xx-gx)**2+(yy-gy)**2)/(2*gr*gr)))[...,None];a=a+g*np.array([45,30,5],np.float32)
    v=1-0.55*np.clip((((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)/1.6,0,1)[...,None];a=a*v
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2,90,3))
def server_up(port):
    try:urllib.request.urlopen(f'http://localhost:{port}/engine_full.html',timeout=2);return True
    except Exception:return False
def ensure_server(engine,port=8766):
    if not server_up(port):
        subprocess.Popen(['python3','-m','http.server',str(port)],cwd=engine,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True);time.sleep(2)
    assert server_up(port),'cannot serve engine_full.html from '+engine
def scene(meta,xshift=0,vert=False):
    t=meta['thumb'];sc={"t0":0,"dur":6,"n0":0,"bg":t.get('bg','camp'),"opt":{"sky":t.get('sky','gold'),"sx":1500,"oakx":-3000,"tentx":-3000},"grade":t.get('grade','glory'),"nocut":1,"frame":False,"cam":{"z":1.0},
      "props":(t.get('v_props') if vert and t.get('v_props') else t.get('props',[])),"actors":[{"char":t['char'],"seed":.3,"s":(t['v_char_s'] if vert and 'v_char_s' in t else t.get('char_s',1.9)),"y":(t['v_char_y'] if vert and 'v_char_y' in t else t.get('char_y',1100)),"x":(t['v_char_x'] if vert and 'v_char_x' in t else t.get('char_x',430)+xshift),"face":t.get('face',.6),
      "emo":[[0,t.get('emo','awe'),1]],"gaze":[[0,"cam"]],"aw":[[0,1]],"armN":[[0,t.get('armN',[120,-250])]],"armF":[[0,[60,-30]]]}]}
    return {"scenes":[sc]}
def shot(engine,scenefile,words,out):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'http://localhost:8766/engine_full.html?day={scenefile}&words={words}');pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=20000)
        pg.evaluate('window.ENG.render(1)');pg.locator('#c').screenshot(path=out);b.close()
    assert not errs,errs
def main():
    meta=json.load(open(sys.argv[1]));out=sys.argv[2];eng=sys.argv[sys.argv.index('--engine')+1] if '--engine' in sys.argv else '/home/claude/proto'
    os.makedirs(out,exist_ok=True);n=meta['day'];t=meta['thumb'];h=t['headline'];assert 1<=len(h)<=2 and sum(len(x.split()) for x in h)<=5,'headline must be <= 5 words in <= 2 lines'
    ensure_server(eng);words=t.get('words') or next(f for f in sorted(os.listdir(eng)) if f.startswith('words_day'))
    res={}
    for kind,xs in (('L',0),('V',t.get('v_shift',0))):
        sf=f'thumb{n}{kind}.json';json.dump(scene(meta,xs,kind=='V'),open(os.path.join(eng,sf),'w'));raw=f'/tmp/thumb{n}{kind}_raw.png';shot(eng,sf,words,raw)
        im=Image.open(raw).convert('RGB')
        if t.get('pop'):im=pop(im,t.get('glow'))
        if kind=='L':
            d=ImageDraw.Draw(im);tx=t.get('text_x',740);maxw=1920-tx-40
            s1=fit(d,h[0],maxw,230);s2=fit(d,h[1],maxw,230) if len(h)>1 else 0
            y=t.get('text_y',90);txt(d,(tx,y),h[0],s1,W if len(h)>1 else Y);y+=int(s1*1.22)
            if len(h)>1:txt(d,(tx,y),h[1],s2,Y);y+=int(s2*1.22)
            sub=t.get('subline');
            if sub:ss=fit(d,sub,maxw,110);txt(d,(tx,y+20),sub,ss,W)
            d.rounded_rectangle((40,40,330,130),14,fill=(20,20,40));txt(d,(185,85),f'DAY {n}',54,Y,'mm')
            im=im.resize((1280,720),Image.LANCZOS);im.save(os.path.join(out,f'thumb{n}_landscape.png'));res['landscape']={'size':im.size,'headline_px_1280':round(min(s1,s2 or s1)*1280/1920)}
        else:
            x0=t.get('v_crop',400);w=int(1080*1080/1920);c=im.crop((x0,0,x0+w,1080)).resize((1080,1920),Image.LANCZOS);d=ImageDraw.Draw(c)
            s1=fit(d,h[0],1000,200);s2=fit(d,h[1],1000,200) if len(h)>1 else 0
            y=t.get('v_text_y',1180);txt(d,(540,y),h[0],s1,W if len(h)>1 else Y,'ma');y+=int(s1*1.22)
            if len(h)>1:txt(d,(540,y),h[1],s2,Y,'ma');y+=int(s2*1.22)
            sub=t.get('subline')
            if sub:ss=fit(d,sub,1000,90);txt(d,(540,y+20),sub,ss,W,'ma')
            d.rounded_rectangle((40,40,360,140),14,fill=(20,20,40));txt(d,(200,90),f'DAY {n}',60,Y,'mm')
            c.save(os.path.join(out,f'thumb{n}_vertical.png'));res['vertical']={'size':c.size,'headline_px':min(s1,s2 or s1)}
    res['headline']=h;res['layout']=t.get('layout');res['badge_small']=True;json.dump(res,open(os.path.join(out,f'thumb{n}.meta.json'),'w'),indent=1);print('thumbnails ok',res)
main()
