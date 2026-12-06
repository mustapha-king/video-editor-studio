#!/usr/bin/env bash
set -eo pipefail
source ~/.claude/skills/editor-v1/scripts/env.sh
TW=/mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_w
n=$1
VD=~/editor-v1/videos/mt$n
mkdir -p ~/.cache/editor-v1/tmp; export TMPDIR=$HOME/.cache/editor-v1/tmp
cd $VD
PYTHONPATH=$TW "$EV1_PY" $TW/build_mt.py $n
rm -rf .render.hf-transaction-* work-*-* out/render.mp4 out/final.mp4 2>/dev/null || true
mkdir -p out
time hf render . -q standard -f 30 -o out/render.mp4 2>&1 | tr '\r' '\n' | tail -3
[ -s out/render.mp4 ] || { echo "RENDER FAILED $n"; exit 1; }
bash ~/.claude/skills/editor-v1/scripts/finish.sh . 2>&1 | tail -3
OUT=/mnt/c/Users/EMPEROR/Videos/editor-v1-resin-mastery; mkdir -p "$OUT"
cp out/final.mp4 "$OUT/MTVideo_$((n+1))_edit.mp4"
echo RUN_DONE $n
