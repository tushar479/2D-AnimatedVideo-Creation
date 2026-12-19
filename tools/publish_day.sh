#!/bin/bash
# usage: tools/publish_day.sh NN [engineDir]   (needs days/dayNN/metaNN.json, d NN lines.json at $PROTO/dNN/data/lines.json)
# builds thumbnails, youtubeNN.md, shortsNN.md and runs ytcheck. Fix every FAIL before delivering (rules/youtube-rules.md).
set -e; N=$1; ENG=${2:-/home/claude/proto}; R=$(cd "$(dirname "$0")/.." && pwd); D=$R/days/day$N
python3 $R/tools/thumb.py $D/meta$N.json $D --engine $ENG
python3 $R/tools/ytpack.py $D/meta$N.json $ENG/d$N/data/lines.json $D
python3 $R/tools/ytcheck.py $D/meta$N.json $D --script $D/script$N.json
