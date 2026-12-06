source ~/.claude/skills/editor-v1/scripts/env.sh
D=/mnt/c/Users/EMPEROR/Downloads
M=~/editor-v1/mt; mkdir -p $M/clips $M/photos $M/audio $M/sheets
O=/mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out
# voice tracks
i=0; for F in "MTVideo.mp4" "MTVideo (1).mp4" "MTVideo (2).mp4"; do
  ffmpeg -nostdin -loglevel error -y -i "$D/$F" -vn -ac 1 -ar 48000 $M/audio/vo$i.wav
  ffmpeg -nostdin -i $M/audio/vo$i.wav -af "volumedetect,astats=metadata=0" -f null - 2>&1 | grep -E "mean_volume|max_volume|RMS level dB|Flat" | head -4 | tr '\n' ' '; echo
  i=$((i+1))
done
# clips -> 1080x1920 30fps, cover, no audio
n=0
ls "$D/Bro No 1 videos/"*.mp4 | while read -r f; do
  n=$((n+1)); id=$(printf "c%02d" $n)
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  ffmpeg -nostdin -loglevel error -y -i "$f" -an -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -c:v libx264 -crf 20 -preset veryfast -g 30 -pix_fmt yuv420p $M/clips/$id.mp4
  echo "$id $dur $(basename "$f")" >> $M/clips_index.txt
done
cat $M/clips_index.txt
