set -e
cd /home/claude/proto
cat pre21.py pre20b.py body21.py > build_day21.py && python3 build_day21.py
python3 stagger.py day21.json day21a.json | tail -1
python3 director.py day21a.json words_day21.json needs21 day21d.json | tail -1
cp day21d.json day21f.json; WORDSF=words_day21.json python3 dirfix.py day21f.json needs21 words_day21.json 2>&1 | tail -2
python3 storyboard.py day21f.json day21g.json --apply 2>&1 | tail -2
python3 timecheck_sky.py day21g.json words_day21.json | tail -3
python3 castqa.py day21g.json | tail -2
python3 locqa.py day21g.json places21.json --lines d21/data/lines.json 2>&1 | tail -3
