set -e
cd /home/claude/proto
cat pre29.py pre20b.py beats2.py body29.py > build_day29.py && python3 build_day29.py
python3 stagger.py day29.json day29a.json | tail -1
python3 director.py day29a.json words_day29.json needs29 day29d.json | tail -3
cp day29d.json day29f.json; WORDSF=words_day29.json python3 dirfix.py day29f.json needs29 words_day29.json 2>&1 | tail -3
python3 storyboard.py day29f.json day29g.json --apply 2>&1 | tail -2
python3 timecheck_sky.py day29g.json words_day29.json | tail -3
python3 castqa.py day29g.json | tail -4
