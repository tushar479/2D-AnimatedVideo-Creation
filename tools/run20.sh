set -e
cd /home/claude/proto
cat pre20.py pre20b.py body20.py > build_day20.py && python3 build_day20.py
python3 stagger.py day20.json day20a.json | tail -1
python3 director.py day20a.json words_day20.json needs20 day20d.json | tail -1
cp day20d.json day20f.json; WORDSF=words_day20.json python3 dirfix.py day20f.json needs20 words_day20.json 2>&1 | tail -2
python3 storyboard.py day20f.json day20g.json --apply 2>&1 | tail -2
python3 timecheck_sky.py day20g.json words_day20.json | tail -3
python3 castqa.py day20g.json | tail -2
python3 locqa.py day20g.json places20.json --lines d20/data/lines.json 2>&1 | tail -3
