set -e
cd /home/claude/proto
cat pre22.py pre20b.py body22.py > build_day22.py && python3 build_day22.py
python3 stagger.py day22.json day22a.json | tail -1
python3 director.py day22a.json words_day22.json needs22 day22d.json | tail -1
cp day22d.json day22f.json; WORDSF=words_day22.json python3 dirfix.py day22f.json needs22 words_day22.json 2>&1 | tail -2
python3 storyboard.py day22f.json day22g.json --apply 2>&1 | tail -2
python3 timecheck_sky.py day22g.json words_day22.json | tail -3
python3 castqa.py day22g.json | tail -2
python3 locqa.py day22g.json places22.json --lines d22/data/lines.json 2>&1 | tail -3
