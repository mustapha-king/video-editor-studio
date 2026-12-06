set -e
source ~/.claude/skills/editor-v1/scripts/env.sh
TW=/mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_w
M=~/editor-v1/mt
ls /tmp/tx_mt*/transcript.json 2>&1 | head -3
for n in 0 1 2; do
  [ -f /tmp/tx_mt$n/transcript.json ] && cp /tmp/tx_mt$n/transcript.json $M/audio/tx_mt$n.json
  V=~/editor-v1/videos/mt$n; mkdir -p $V/assets/media $V/assets/img $V/work
  cp -r ~/editor-v1/videos/take7221/assets/ev1 $V/assets/ 2>/dev/null || true
  cp ~/editor-v1/shared/c916/tokens916.css $V/assets/ev1/tokens.css
  rm -rf $V/assets/clips; cp -al $M/clips $V/assets/clips
  ffmpeg -nostdin -loglevel error -y -i $M/audio/vo$n.wav -af loudnorm=I=-16:TP=-1.5:LRA=9 -ar 48000 $V/work/premix.wav
  cp $V/work/premix.wav $V/assets/media/vo.wav
  "$EV1_PY" $TW/mt_words.py $n
done
# photos: long side 1500 jpg  pNNN.jpg into each project
"$EV1_PY" - <<'PY'
import cv2, glob, os
src=sorted(glob.glob('/mnt/c/Users/EMPEROR/Downloads/Bro No 1 photos/*.jpg'))
for n in range(3):
    d=os.path.expanduser(f'~/editor-v1/videos/mt{n}/assets/img')
    for f in src:
        k=os.path.basename(f)[-7:-4]
        im=cv2.imread(f)
        if im is None: continue
        h,w=im.shape[:2]; s=1500/max(h,w)
        if s<1: im=cv2.resize(im,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'{d}/p{k}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,92])
print('photos ok')
PY
ls ~/editor-v1/videos/mt0/assets/img | wc -l
