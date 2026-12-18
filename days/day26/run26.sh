set -e
cd /home/claude/proto
cat pre26.py pre20b.py beats2.py body26.py > build_day26.py && python3 build_day26.py
python3 stagger.py day26.json day26a.json | tail -1
python3 director.py day26a.json words_day26.json needs26 day26d.json | tail -1
cp day26d.json day26f.json; WORDSF=words_day26.json python3 dirfix.py day26f.json needs26 words_day26.json 2>&1 | tail -2
python3 storyboard.py day26f.json day26g.json --apply 2>&1 | tail -2
python3 fixdir26.py day26g.json
python3 timecheck_sky.py day26g.json words_day26.json | tail -3
python3 castqa.py day26g.json | tail -2
python3 locqa.py day26g.json places26.json --lines d26/data/lines.json 2>&1 | tail -3
