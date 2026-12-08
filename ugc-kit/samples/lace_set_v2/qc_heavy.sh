#!/bin/bash
V=$1; N=$2
uvx --from openai-whisper whisper qc/$N.wav --model small.en --word_timestamps True --output_format json --output_dir qc/ > qc/$N/whisper.log 2>&1
/workspace/ugc-tools/check_identity.py $V /workspace/ugc-kit/persona/ref.jpg > qc/$N/identity.txt 2>&1
/workspace/ugc-tools/check_lipsync.sh $V > qc/$N/syncnet.txt 2>&1
echo DONE
