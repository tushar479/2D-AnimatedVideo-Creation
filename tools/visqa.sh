#!/bin/bash
# is-it-visible check. usage: visqa.sh dNN day.json   (needs data dir dNN/data, server :8766)
set -e; D=$1; DAY=$2; NN=${D#d}
python3 mkneeds.py $D/data needs${NN}_auto.py
WORDSF=words_day${NN}.json WORDS=$D/data/words.json python3 qa13.py $DAY needs${NN}_auto | tee /tmp/visqa_$NN.txt | grep -E "FAIL|NOWORD|FAILED"
