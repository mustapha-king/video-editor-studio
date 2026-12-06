source ~/.claude/skills/editor-v1/scripts/env.sh
M=~/editor-v1/mt; F=/mnt/c/Users/EMPEROR/Downloads/"for tube"
for id in countingmoney_01 documentsfilesdesk_01 documentsfilesdesk_02 flowershop_01 manhattannight_01 manhattannight_02; do
  ffmpeg -nostdin -loglevel error -y -i "$F/BROLL_$id.mp4" -an -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -c:v libx264 -crf 20 -preset veryfast -g 30 -pix_fmt yuv420p $M/clips/b_$id.mp4
  echo "b_$id $(ffprobe -v error -show_entries format=duration -of csv=p=0 $M/clips/b_$id.mp4)"
done
for n in 0 1 2; do
  V=~/editor-v1/videos/mt$n
  rm -rf $V/assets/clips; cp -al $M/clips $V/assets/clips
  cp -f $M/ext/*.jpg $V/assets/img/
  for f in ~/editor-v1/shared/stock/*.jpg; do b=$(basename $f .jpg); "$EV1_PY" -c "
import cv2,sys
im=cv2.imread('$f');h,w=im.shape[:2];s=1500/max(h,w)
im=cv2.resize(im,(int(w*s),int(h*s))) if s<1 else im
cv2.imwrite('$V/assets/img/st_$b.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,90])"; done
  ls $V/assets/img | wc -l
done
