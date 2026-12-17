set -e
cd /home/claude/proto
cat pre25.py pre20b.py beats2.py body25.py > build_day25.py && python3 build_day25.py
python3 stagger.py day25.json day25a.json | tail -1
python3 director.py day25a.json words_day25.json needs25 day25d.json | tail -1
cp day25d.json day25f.json; WORDSF=words_day25.json python3 dirfix.py day25f.json needs25 words_day25.json 2>&1 | tail -2
python3 storyboard.py day25f.json day25g.json --apply 2>&1 | tail -2
python3 fixdir25.py day25g.json
python3 timecheck_sky.py day25g.json words_day25.json | tail -3
python3 castqa.py day25g.json | tail -2
python3 locqa.py day25g.json places25.json --lines d25/data/lines.json 2>&1 | tail -3
