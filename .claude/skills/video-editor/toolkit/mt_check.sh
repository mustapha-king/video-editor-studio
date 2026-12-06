source ~/.claude/skills/editor-v1/scripts/env.sh
TW=/mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_w
n=$1; shift
cd ~/editor-v1/videos/mt$n
mkdir -p ~/.cache/editor-v1/tmp; export TMPDIR=$HOME/.cache/editor-v1/tmp
PYTHONPATH=$TW "$EV1_PY" $TW/build_mt.py $n 2>&1 | tail -15
hf lint . 2>&1 | grep -E "error\(s\)|✗" | head -8
rm -rf out/snaps; hf snapshot . --at "$1" --no-end -o out/snaps 2>&1 | tr '\r' '\n' | tail -1
cp out/snaps/contact-sheet*.jpg /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/ 2>/dev/null
ls out/snaps | grep contact
