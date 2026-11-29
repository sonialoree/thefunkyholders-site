#!/bin/sh
# Turns the vertical 4K intro film (8 s, with sound) into the files the home page uses.
# Usage:  sh tools/prepare_intro.sh path/to/intro-4k.mp4
# Output goes to media/ (kept out of git until launch).
set -e
IN="$1"
OUT="$(dirname "$0")/../media"
mkdir -p "$OUT"
V264="-c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -movflags +faststart"

# 1) the film, with sound: 1440x2560 for phones and laptops, 2160x3840 for 4K-class screens
ffmpeg -v error -y -i "$IN" -vf "scale=1440:2560:flags=lanczos" $V264 -crf 18 -c:a aac -b:a 192k "$OUT/intro-1440.mp4"
ffmpeg -v error -y -i "$IN" -vf "scale=2160:3840:flags=lanczos" $V264 -crf 20 -c:a aac -b:a 192k "$OUT/intro-2160.mp4"

# 2) silent seamless loop of the calm ending (end -> back to 6.2 s -> forward to end), no repeated frames at the joins
loop() {
  ffmpeg -v error -y -ss 6.2 -i "$IN" -an -filter_complex \
    "[0:v]$1,split[a][b];[b]reverse,trim=start_frame=1,setpts=PTS-STARTPTS[r];[a]trim=start_frame=1,setpts=PTS-STARTPTS[f];[r][f]concat=n=2:v=1[o]" \
    -map "[o]" $V264 -crf "$2" "$3"
}
loop "scale=1440:2560:flags=lanczos" 19 "$OUT/intro-loop-1440.mp4"
loop "scale=2160:3840:flags=lanczos" 21 "$OUT/intro-loop-2160.mp4"

# 3) ambient sound loop from the calm ending (forward + reversed, soft cross-fade so it never clicks)
ffmpeg -v error -y -ss 6.6 -t 1.44 -i "$IN" -vn -filter_complex \
  "[0:a]asplit[a][b];[b]areverse[r];[a][r]acrossfade=d=0.12:c1=tri:c2=tri[o]" -map "[o]" -c:a libmp3lame -b:a 192k "$OUT/intro-ambient.mp3"

# 4) still of the last frame (shown when the phone blocks video or the visitor prefers less motion)
ffmpeg -v error -y -sseof -0.1 -i "$IN" -frames:v 1 -vf "scale=1440:2560:flags=lanczos" -q:v 3 "$OUT/intro-end.jpg"

ls -la "$OUT"/intro-1440.mp4 "$OUT"/intro-2160.mp4 "$OUT"/intro-loop-1440.mp4 "$OUT"/intro-loop-2160.mp4 "$OUT"/intro-ambient.mp3 "$OUT"/intro-end.jpg
