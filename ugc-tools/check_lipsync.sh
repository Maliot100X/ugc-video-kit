#!/usr/bin/env bash
# Usage: check_lipsync.sh <video> [window_s=3.0] [step_s=1.5]
set -e
[ -z "$1" ] && { echo "usage: $0 <video> [win] [step]"; exit 1; }
exec /workspace/ugc-tools/venvs/syncnet/bin/python /workspace/ugc-tools/scripts/syncnet_windows.py "$1" --win "${2:-3.0}" --step "${3:-1.5}"
