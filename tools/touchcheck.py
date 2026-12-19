"""touchcheck.py dayNNf.json words.json : for every a.do 'touch', render mid-touch and report if the hand could not reach (engine18 sets window.__TCH)."""
import sys,json
from playwright.sync_api import sync_playwright
day,words=sys.argv[1],sys.argv[2];D=json.load(open(day));jobs=[]
for i,sc in enumerate(D['scenes']):
    for a in sc.get('actors',[]):
        for d in a.get('do',[]):
            if d[1]=='touch':jobs.append((i,sc['n0'] if 'n0' in sc else 0,sc['t0'],a['char'],d[0]+d[2]*.5))
bad=0
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080});pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words={words}');pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=15000)
    for i,n0,t0,ch,tl in jobs:
        pg.evaluate('window.__TCH=null');pg.evaluate(f'window.ENG.render({t0+tl})');r=pg.evaluate('window.__TCH')
        if r:bad+=1;print('TOUCH-UNREACHABLE scene',i,ch,r)
    b.close()
print(f'touchcheck: {len(jobs)} touches, {bad} unreachable')
