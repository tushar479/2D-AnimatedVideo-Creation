import subprocess;subprocess.run(['bash','/root/ensure_server.sh'])
import json,asyncio,sys,re
from playwright.async_api import async_playwright
day=sys.argv[1];needsmod=sys.argv[2] if len(sys.argv)>2 else 'needs13'
N=__import__(needsmod).N
import os;WJ=json.load(open(os.environ.get('WORDS','/root/proto/words_day13.json')))
norm=lambda w:re.sub(r"[^a-z']","",w.lower())
def when(line,word,nth):
    c=[w for w in WJ if w[2]=='L%d'%line and norm(w[3])==norm(word)]
    return c[nth][0] if len(c)>nth else None
def check(spec,V):
    if '|' in spec:return any(check(s,V) for s in spec.split('|'))
    if V.get('card'):return False
    P=[p for p in V['props'] if p['ok'] and not p.get('occl')];A=[a for a in V['actors'] if a['ok'] and (not a.get('cropped') and a.get('overlap',0)<.5)]
    k,_,v=spec.partition(':')
    if k=='prop':return any(p['t']==v for p in P)
    if k=='char':return any(a['char']==v for a in A)
    if k=='chars>=2':return len(A)>=2
    if k=='sit':return sum(1 for a in A if a['sit']>.6)>=int(v)
    if k=='hold':return any(a['hold']==v for a in A)
    if k=='pose':
        f={'bow':lambda a:(a.get('bow') or 0)>.5,'fall':lambda a:abs(a.get('rot') or 0)>.4,'lying':lambda a:abs(a.get('rot') or 0)>1.2,'sit':lambda a:a['sit']>.5}.get(v)
        return bool(f) and any(f(a) for a in A)
    if k=='arm':
        f={'reach':lambda a:a.get('armX') is not None and a['armX']>150,'up':lambda a:a['armY'] is not None and a['armY']<-150,'out':lambda a:a.get('armX') is not None and a['armX']>150}.get(v)
        return bool(f) and any(f(a) for a in A)
    if k=='mood':return any(abs(a.get('br',0))>.3 or (a.get('ew',1)>1.15) for a in A)
    if k=='eating':return any(a['hold'] and a['armY'] is not None and a['armY']<-120 for a in A)
    return False
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1920,'height':1080})
        await pg.goto(f'http://localhost:8766/engine_full.html?day={day}&words='+os.environ.get('WORDSF','words_day13.json')+'')
        await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        bad=0;res=[]
        for line,word,nth,spec in N:
            T=when(line,word,nth)
            if T is None:print('NOWORD',line,word);bad+=1;continue
            hits=[]
            for d in [x*.15 for x in range(-2,7)]:
                await pg.evaluate(f'ENG.render({T+d})');V=await pg.evaluate('ENG.vis()')
                if check(spec,V):hits.append(round(d,2))
            ok=bool(hits)
            if not ok:bad+=1
            print(('PASS' if ok else 'FAIL'),f'L{line} "{word}" @{T:.1f}s {spec}',('first_visible_offset=%s'%hits[0]) if ok else '')
            res.append((line,word,T,spec,ok))
        print('FAILED',bad,'of',len(N));json.dump(res,open('/tmp/r13/qa_res.json','w'));await br.close()
asyncio.run(main())
