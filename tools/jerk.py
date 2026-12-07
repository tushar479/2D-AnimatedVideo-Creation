import asyncio,sys,json
from playwright.async_api import async_playwright
day=sys.argv[1]
JS="""()=>{const out=[];const keys=['bow','tilt','look','turn','smile','br','bry','ew','ly','aw','hpW','shake','cl'];
for(let si=0;si<DAY.scenes.length;si++){const sc=DAY.scenes[si];if(sc.card)continue;const N=Math.floor(sc.dur*24);const prev={};
 for(let f=0;f<N;f++){const t=f/24;for(let ai=0;ai<(sc.actors||[]).length;ai++){const a=sc.actors[ai];if(a.exit)continue;const R=actorState(a,t,sc);const k=ai;const p=prev[k];
  const cur={};for(const q of keys)cur[q]=typeof R[q]==='number'?R[q]:0;
  const an=Array.isArray(R.armN)?R.armN:null,af=Array.isArray(R.armF)?R.armF:null;cur.an=an;cur.af=af;cur.x=R.x;cur.y=R.y;cur.s=R.s;
  if(p){for(const q of keys){const d=Math.abs(cur[q]-p[q]);const th={bow:.08,tilt:.08,look:.9,turn:.5,smile:.6,br:.9,bry:.9,ew:.3,ly:.6,aw:.35,hpW:.45,shake:14,cl:.5}[q];if(d>th)out.push([si,a.char,+(t+sc.t0).toFixed(2),q,+d.toFixed(3)])}
   if(cur.an&&p.an){const d=Math.hypot(cur.an[0]-p.an[0],cur.an[1]-p.an[1]);if(d>45)out.push([si,a.char,+(t+sc.t0).toFixed(2),'armN',+d.toFixed(0)])}
   if(cur.af&&p.af){const d=Math.hypot(cur.af[0]-p.af[0],cur.af[1]-p.af[1]);if(d>45)out.push([si,a.char,+(t+sc.t0).toFixed(2),'armF',+d.toFixed(0)])}
   const dx=Math.hypot(cur.x-p.x,cur.y-p.y);if(dx>70*cur.s)out.push([si,a.char,+(t+sc.t0).toFixed(2),'pos',+dx.toFixed(0)])}
  prev[k]=cur}}}
return out}"""
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words=words_day18.json')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        r=await pg.evaluate(JS);await br.close()
    json.dump(r,open('/tmp/r18/jerk_'+day.replace('.json','')+'.json','w'))
    from collections import Counter
    print(len(r),Counter(x[3] for x in r))
    for x in r[:40]:print(x)
asyncio.run(main())
