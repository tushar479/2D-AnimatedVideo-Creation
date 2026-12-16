set -e
cd /home/claude/proto
cat pre24.py pre20b.py beats2.py body24.py > build_day24.py && python3 build_day24.py
python3 stagger.py day24.json day24a.json | tail -1
python3 director.py day24a.json words_day24.json needs24 day24d.json | tail -1
cp day24d.json day24f.json; WORDSF=words_day24.json python3 dirfix.py day24f.json needs24 words_day24.json 2>&1 | tail -2
python3 storyboard.py day24f.json day24g.json --apply 2>&1 | tail -2
python3 timecheck_sky.py day24g.json words_day24.json | tail -3
python3 castqa.py day24g.json | tail -2
python3 locqa.py day24g.json places24.json --lines d24/data/lines.json 2>&1 | tail -3
