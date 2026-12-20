#!/usr/bin/env python3
"""Step 0 for every day, BEFORE the script is written.
  python3 tools/research_day.py init NN "Book 1-7" "Topic words"   -> days/dayNN/researchNN.json skeleton + the searches to run
  python3 tools/research_day.py check NN                           -> validates the filled file (exit 1 if incomplete)
Searches use WebSearch (free) and, only with the user's yes (costs credits), vidIQ youtube_search / outliers."""
import sys,json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
cmd,n=sys.argv[1],int(sys.argv[2]);p=os.path.join(R,'days',f'day{n:02d}',f'research{n}.json')
if cmd=='init':
    rng,topic=sys.argv[3],sys.argv[4]
    q=[f'{rng} explained',f'{rng} summary',f'{topic} bible story',f'{topic} bible animated',f'{topic} kids bible story',f'{topic} what does it mean',f'{rng} bible study questions',f'"{topic}" sermon youtube']
    sk={'day':n,'range':rng,'topic':topic,'date_checked':'','queries_run':q,
     'top_videos':[{'title':'','channel':'','views':0,'age_days':0,'length_min':0,'why_it_works':''}],
     'search_phrases':[],'questions_people_ask':[],'gaps_competitors_miss':[],
     'chosen_angle':'','chosen_title_hook':'','chosen_script_hook':'','must_cover_from_chapters':[],'sources':[]}
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if os.path.exists(p):print('exists, not overwritten:',p)
    else:json.dump(sk,open(p,'w'),indent=1,ensure_ascii=False);print('wrote',p)
    print('Run these searches, fill the file, then write the script:');[print(' -',x) for x in q]
else:
    if not os.path.exists(p):print('FAIL no research file:',p);sys.exit(1)
    r=json.load(open(p));bad=[]
    tv=[v for v in r['top_videos'] if v['title'] and v['views']>0]
    if len(tv)<5:bad.append(f'top_videos needs >=5 real entries (has {len(tv)})')
    if any(not v['why_it_works'] for v in tv):bad.append('every top video needs why_it_works')
    if len(r['search_phrases'])<3:bad.append('search_phrases >= 3')
    if len(r['questions_people_ask'])<2:bad.append('questions_people_ask >= 2')
    if len(r['gaps_competitors_miss'])<1:bad.append('gaps_competitors_miss >= 1')
    for k in('chosen_angle','chosen_title_hook','chosen_script_hook','date_checked'):
        if not r[k]:bad.append(k+' empty')
    if len(r['must_cover_from_chapters'])<3:bad.append('must_cover_from_chapters >= 3 (the chapter events the video must not skip)')
    if len(r['sources'])<3:bad.append('sources >= 3 URLs')
    print('research check:','FAIL' if bad else 'PASS');[print(' -',b) for b in bad];sys.exit(1 if bad else 0)
