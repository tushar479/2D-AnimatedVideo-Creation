#!/usr/bin/env python3
"""ytcheck.py <meta.json> <outdir> [--script scriptNN.json] : checks title, description, thumbnails, script hook and Shorts plan against rules/youtube-rules.md. Exit 1 on any FAIL."""
import sys,json,os,re
meta=json.load(open(sys.argv[1]));out=sys.argv[2];n=meta['day'];res=[]
def chk(ok,name,detail='',warn=False):res.append(('PASS' if ok else ('WARN' if warn else 'FAIL'),name,detail))
sp=sys.argv[sys.argv.index('--script')+1] if '--script' in sys.argv else None
md=open(os.path.join(out,f'youtube{n}.md')).read();title=md.split('TITLE:')[1].split('DESCRIPTION:')[0].strip();desc=md.split('DESCRIPTION:')[1].strip()
rng=meta['range']
chk(not re.match(r'^Day\s*\d',title),'title does not start with "Day N"',title)
chk(title.rstrip().endswith(f'| Day {n}'),'title ends with "| Day N"',title)
chk(len(title)<=80,'title <= 80 chars',str(len(title)))
style=meta.get('title_style','A')  # A = book-first, B = short hook first (A/B test, rules 2026-12-29)
chk(title.find(rng)!=-1 and title.find(rng)<=(40 if style=='A' else 45),'book + chapters within first %d chars (style %s)'%(40 if style=='A' else 45,style),title)
if style=='B':chk(title.find(rng)>0 and len(title.split(rng)[0].strip(' :|'))<=28,'style B: hook before the book is <= 28 chars',title)
chk(style in ('A','B'),'meta.title_style is A or B (tracked for the A/B test)',style)
chk(bool(re.search(r'Explained|Summary|Story',title)),'title has a search word (Explained/Summary/Story)',title)
lines=[l for l in desc.split('\n')]
chk(rng in lines[0] and 'summary' in lines[0].lower(),'description line 1 = "<chapters> summary: ..." SEO line',lines[0][:90])
chk(bool(re.search(r'Jesus|Christ|Messiah',(desc.split('\n\n')[0]+desc.split('\n\n')[1]) if '\n\n' in desc else desc)),'summary (top paragraphs) says how the passage points to Jesus',warn=True)
paras=[p for p in desc.split('\n\n') if p.strip()];chk(len(paras[0])+len(paras[1])<=700,'first two paragraphs <= 700 chars (above the fold)',str(len(paras[0])+len(paras[1])),warn=True)
cs=[(int(a),int(b)) for a,b in re.findall(r'^(\d+):(\d\d) ',desc,re.M)];sec=[a*60+b for a,b in cs]
chk(len(sec)>=3 and sec[0]==0,'chapters: >= 3 and first is 0:00',str(cs[:3]))
chk(all(b-a>=10 for a,b in zip(sec,sec[1:])),'chapters ascending, >= 10 s apart',str(sec))
chk('youtube.com/playlist' in desc and 'Next: Day' in desc and 'Subscribe' in desc,'playlist link + Next + Subscribe present')
tags=re.findall(r'#\w+',desc);chk(3<=len(tags)<=8 and '#BibleIn365Days' in tags and f'#Day{n}' in tags,'3-8 hashtags incl. #BibleIn365Days and #Day%d'%n,str(len(tags)))
chk('“' in desc and 'Key verse' in desc,'key verse in curly quotes');chk('Prayer:' in desc and '3 takeaways' in desc,'prayer and 3 takeaways present')
tm=os.path.join(out,f'thumb{n}.meta.json')
for k in ('landscape','vertical'):chk(os.path.exists(os.path.join(out,f'thumb{n}_{k}.png')),f'thumbnail {k} exists')
if os.path.exists(tm):
    t=json.load(open(tm));hd=t['headline'];chk(len(hd)<=2 and sum(len(x.split()) for x in hd)<=5,'headline <= 5 words, <= 2 lines',' / '.join(hd))
    n_w=sum(len(x.split()) for x in hd);chk(n_w<=3,'headline is 2-3 words (YouTube advice; 4-5 allowed only if needed)',str(n_w),warn=True)
    ow=set(w.lower().strip('.,!?') for x in hd for w in x.split() if len(w)>3)&set(w.lower().strip('.,:|!?') for w in title.split() if len(w)>3);chk(len(ow)<=1,'headline does not repeat the title (adds tension / tease)',','.join(sorted(ow)),warn=True)
    lay=t.get('layout');chk(lay in ('closeup','split','outlier'),'thumbnail layout set (closeup|split|outlier)',str(lay),warn=True)
    prev=os.path.join(os.path.dirname(out.rstrip('/')),f'day{n-1}',f'thumb{n-1}.meta.json')
    if os.path.exists(prev) and lay:chk(json.load(open(prev)).get('layout')!=lay,'layout differs from the previous day (rotate 2-3 layouts)',str(lay),warn=True)
    chk(not any('DAY' in x.upper().split() for x in hd),'DAY is not in the headline (badge only)')
    chk(t['landscape']['headline_px_1280']>=90,'headline big enough for phones (>= 90 px at 1280)',str(t['landscape']['headline_px_1280']))
    chk(t['landscape']['size']==[1280,720] and t['vertical']['size']==[1080,1920],'thumbnail sizes 1280x720 and 1080x1920')
else:chk(False,'thumbnail meta present (run tools/thumb.py)')
chk(len(meta.get('shorts',[]))>=2,'>= 2 Shorts hooks planned',str(len(meta.get('shorts',[]))))
for s in meta.get('shorts',[]):chk(len(s['title'])<=70 and bool(re.search(r'[?!…]',s['title'])),'Short title <= 70 chars with ? ! or …',s['title'])
if sp:
    L=json.load(open(sp))['lines'];f=L[0]['text'];w=len(f.split());first=re.split(r'(?<=[.?!])\s',f)[0]
    chk('?' in f,'script line 1 is a question / story gap',f[:80]);chk(w<=35,'script line 1 <= 35 words',str(w));chk(len(first.split())<=22,'first sentence <= 22 words',str(len(first.split())))
    kw=meta.get('keyword','').lower();chk(kw and any(kw in L[i]['text'].lower() for i in range(min(4,len(L)))),f'story keyword "{kw}" said in the first 4 lines')
rp=os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),f'research{n}.json')
if n>=27 or os.path.exists(rp):
    import subprocess;ok=subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'research_day.py'),'check',str(n)],capture_output=True,text=True)
    chk(ok.returncode==0,'trend research done and complete (tools/research_day.py)',ok.stdout.strip().replace('\n',' '))
    if os.path.exists(rp):
        r=json.load(open(rp));ph=[x.lower() for x in r.get('search_phrases',[])]
        chk(any(w in title.lower() for x in ph for w in x.split() if len(w)>4),'title uses a researched search phrase',title)
        chk(r.get('chosen_script_hook','')[:25].lower() in (json.load(open(sp))['lines'][0]['text'].lower() if sp else '') or not sp,'script line 1 matches the researched hook',warn=True)
else:chk(False,'trend research (legacy day, optional)',warn=True)
for r,nm,d in res:print(f'{r:4} {nm}'+(f'  [{d}]' if d and r!='PASS' else ''))
f=sum(1 for r in res if r[0]=='FAIL');print(f'\nytcheck: {sum(1 for r in res if r[0]=="PASS")} pass, {sum(1 for r in res if r[0]=="WARN")} warn, {f} FAIL');sys.exit(1 if f else 0)
