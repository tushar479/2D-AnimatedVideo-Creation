#!/bin/bash
# Standard final audio (approved 2026-12-13): voice loudest and clear, music+ambience very quiet, no harsh noise.
# usage: final_mix.sh <dayDir e.g. d24> <video_without_audio_or_any.mp4> <out.mp4>
# needs <dayDir>/data/mix.wav (from mixbuild_dNN.py) and <dayDir>/data/amb.wav (from ambience.py)
set -e; D=$1; V=$2; O=$3
ffmpeg -v error -y -i $D/data/amb.wav -af "highpass=f=90,lowpass=f=1800,volume=.3" $D/data/amb_soft.wav
ffmpeg -v error -y -i $D/data/mix.wav -i $D/data/amb_soft.wav -filter_complex "[0:a][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.7:level=false,loudnorm=I=-13.5:TP=-3.5:LRA=11" -ar 48000 -ac 2 $D/data/final.wav
ffmpeg -v error -y -i $V -i $D/data/final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart -shortest $O
python3 "$(dirname "$0")/mixcheck.py" $O $D/data/narration.wav
