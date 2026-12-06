cd /mnt/c/Users/EMPEROR/Videos/editor-v1-resin-mastery
mkdir -p /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/chk
for i in 1 2 3; do
f=MTVideo_${i}_edit.mp4
echo $f; ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 $f
ffmpeg -hide_banner -nostats -i $f -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f | cut -d. -f1)
for p in 12 35 60 88; do t=$((d*p/100)); ffmpeg -v error -y -ss $t -i $f -frames:v 1 -vf scale=270:-1 /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/chk/v${i}_$p.png; done
ffmpeg -v error -y -i /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/chk/v${i}_12.png -i /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/chk/v${i}_35.png -i /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/chk/v${i}_60.png -i /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/chk/v${i}_88.png -filter_complex hstack=4 /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/chk/row$i.png
done
