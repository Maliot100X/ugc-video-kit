#!/bin/bash
# usage: qc_seg.sh segments/X.mp4 name
set -u; V=$1; N=$2; Q=qc/$N; mkdir -p $Q
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact $V > $Q/probe.txt
ffmpeg -v error -y -i $V -vf "fps=2,scale=270:-1,tile=6x5" -frames:v 1 qc/${N}_sheet.jpg
ffmpeg -v error -y -i $V -vf fps=2 $Q/f_%03d.jpg
ffmpeg -v error -y -i $V -ac 1 -ar 16000 qc/${N}.wav
ffmpeg -v error -y -i $V -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*" > $Q/scenecuts.txt
ffmpeg -v info -i $V -af ebur128 -f null - 2>&1 | grep -A3 "Integrated" | head -2 > $Q/lufs.txt
