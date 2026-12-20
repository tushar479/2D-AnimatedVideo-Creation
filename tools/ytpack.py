#!/usr/bin/env python3
"""ytpack.py <meta.json> <lines.json> <outdir> : writes youtubeNN.md (search-first title, description with chapters) and shortsNN.md per rules/youtube-rules.md."""
import sys,json,os
m=json.load(open(sys.argv[1]));L=json.load(open(sys.argv[2]))['lines'];out=sys.argv[3];n=m['day'];os.makedirs(out,exist_ok=True)
ts=lambda s:f'{int(s//60)}:{int(s%60):02d}'
ch='\n'.join(f"{'0:00' if i==0 else ts(L[li]['start'])} {lab}" for i,(li,lab) in enumerate(m['chapters']))
tk='\n'.join(f"{e} {t}" for e,t in zip(['1️⃣','2️⃣','3️⃣'],m['takeaways']))
nx=m['next'];pv=m.get('prev')
md=f"""TITLE:
{m['title']}

DESCRIPTION:
{m['seo_line']}

{m['hook_question']} {m['summary']}

📖 Scripture: {m['range']}{(' ('+m.get('version','KJV')+')') if m.get('version','KJV') else ''}
✨ Key verse: “{m['key_verse']}” ({m['key_ref']})

3 takeaways:
{tk}

💬 {m['question']}

🙏 Prayer: {m['prayer']}

⏱ Chapters:
{ch}

➡️ Next: Day {nx['day']}, {nx['range']} ({nx['teaser']})
{('▶️ Previous: Day %d, %s'%(pv['day'],pv['label'])) if pv else ''}

📺 Watch the full Bible in 365 Days series (read the Bible in a year) here: https://youtube.com/playlist?list=PLU2NFnuktvO0

🔔 Subscribe to Hallelujah Amen Productions for a new Bible story every day.

{' '.join(m['hashtags'])}
"""
open(os.path.join(out,f'youtube{n}.md'),'w').write(md.replace('\n\n\n','\n\n'))
sh=[f"# Shorts plan for Day {n} (cut 25-60 s vertical; attach the full Day {n} video as the Related video; pin the playlist comment)\n"]
for i,s in enumerate(m['shorts'],1):
    sh.append(f"## Short {i}: {s['title']}\nSource line {s['line']} of the script (start {ts(L[s['line']]['start'])}):\n> {L[s['line']]['text']}\nDescription: {s.get('desc','Full story: see the Day %d video on this channel.'%n)} #shorts #Bible\n")
open(os.path.join(out,f'shorts{n}.md'),'w').write('\n'.join(sh));print('wrote youtube%d.md and shorts%d.md'%(n,n))
