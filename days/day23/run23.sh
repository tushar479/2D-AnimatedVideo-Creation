set -e
cd /home/claude/proto
cat pre23.py pre20b.py beats2.py body23.py > build_day23.py && python3 build_day23.py
python3 stagger.py day23.json day23a.json | tail -1
python3 director.py day23a.json words_day23.json needs23 day23d.json | tail -1
cp day23d.json day23f.json; WORDSF=words_day23.json python3 dirfix.py day23f.json needs23 words_day23.json 2>&1 | tail -2
python3 storyboard.py day23f.json day23g.json --apply 2>&1 | tail -2
python3 timecheck_sky.py day23g.json words_day23.json | tail -3
python3 castqa.py day23g.json | tail -2
python3 locqa.py day23g.json places23.json --lines d23/data/lines.json 2>&1 | tail -3
