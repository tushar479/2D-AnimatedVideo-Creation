set -e
cd /home/claude/proto
cat pre27.py pre20b.py beats2.py body27.py > build_day27.py && python3 build_day27.py
python3 stagger.py day27.json day27a.json | tail -1
python3 director.py day27a.json words_day27.json needs27 day27d.json | tail -1
cp day27d.json day27f.json; WORDSF=words_day27.json python3 dirfix.py day27f.json needs27 words_day27.json 2>&1 | tail -2
python3 storyboard.py day27f.json day27g.json --apply 2>&1 | tail -2
python3 fixdir27.py day27g.json
python3 timecheck_sky.py day27g.json words_day27.json | tail -3
python3 castqa.py day27g.json | tail -2
python3 locqa.py day27g.json places27.json --lines d27/data/lines.json 2>&1 | tail -3
