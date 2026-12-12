import sys,subprocess,time,os
from playwright.sync_api import sync_playwright
spec=sys.argv[1]; out=sys.argv[2]; times=[float(x) for x in sys.argv[3].split(',')]
os.makedirs(out,exist_ok=True)
class _S:
  def terminate(self):pass
srv=_S()
try:
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    pg.goto(f'http://localhost:8766/{spec}');pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=15000)
    for t in times:
      pg.evaluate(f'window.ENG.render({t})');pg.locator('#c').screenshot(path=f'{out}/t{t:06.2f}.png')
    print('errors:',errs[:5])
    b.close()
finally: srv.terminate()
