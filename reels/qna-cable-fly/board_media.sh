#!/bin/bash
# Make the 편집-tab media for the feedback board from the base video (base timeline, before cuts).
# usage: ./board_media.sh assets/video/reframed-tall.mp4   (or a landscape base made from the EDL, see make_base.sh)
set -e
SRC=${1:-assets/video/reframed-tall.mp4}
mkdir -p board/sfx
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC")
N=$(python3 -c "import math;print(math.ceil($D*2))")
ffmpeg -v error -y -i "$SRC" -vf "scale='if(gt(iw,ih),960,540)':-2" -c:v libx264 -preset slow -crf 27 -g 15 -c:a aac -b:a 96k -movflags +faststart board/preview.mp4
ffmpeg -v error -y -i "$SRC" -vf "fps=2,scale=-2:96,crop=54:96,tile=${N}x1" -frames:v 1 -q:v 4 board/filmstrip.jpg
ffmpeg -v error -y -i "$SRC" -filter_complex "aformat=channel_layouts=mono,showwavespic=s=2080x80:colors=white:scale=sqrt" -frames:v 1 board/wave.png
for f in assets/sfx/*.wav; do ffmpeg -v error -y -i "$f" -c:a aac -b:a 128k -movflags +faststart "board/sfx/$(basename "$f" .wav).mp4"; done
echo "filmstrip frames: $N"
