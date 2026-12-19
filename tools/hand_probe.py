import sys,json
from playwright.sync_api import sync_playwright
spec=sys.argv[1];times=[float(x) for x in sys.argv[2].split(',')]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'http://localhost:8766/{spec}');pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=15000)
    for t in times:
        pg.evaluate('window.__HW=[]');pg.evaluate(f'window.ENG.render({t})');print(t,pg.evaluate('window.__HW'))
    print(errs[:3]);b.close()
