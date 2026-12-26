#!/bin/bash
# acting QA for a built day: usage  tools/actqa.sh dayNNf.json words_dayNN.json
set -u; D=$(dirname "$0")
python3 $D/acttiming.py "$1" "$2"; A=$?
python3 $D/stagevar.py "$1"; B=$?
[ $A -eq 0 ] && [ $B -eq 0 ] && echo "ACTQA PASS" || { echo "ACTQA FAIL - fix before rendering"; exit 1; }
