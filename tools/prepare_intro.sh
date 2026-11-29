#!/bin/sh
# Turns the vertical 4K intro film (8 s, with sound) into the files the home page uses.
# Usage:  sh tools/prepare_intro.sh path/to/intro-4k.mp4
# Output goes to media/ (kept out of git until launch).
set -e
IN="$1"
OUT="$(dirname "$0")/../media"
mkdir -p "$OUT"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
LOOP_START=$(python3 -c "print(max(0, $DUR - 3))")    # loop = the last 3 s, played back and forth
AMB_START=$(python3 -c "print(max(0, $DUR - 2.2))")
V264="-c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -movflags +faststart"

# 1) the film, with sound: 1440x2560 for phones and laptops, 2160x3840 for 4K-class screens
ffmpeg -v error -y -i "$IN" -vf "scale=1440:2560:flags=lanczos" $V264 -crf 18 -c:a aac -b:a 192k "$OUT/intro-1440.mp4"
ffmpeg -v error -y -i "$IN" -vf "scale=2160:3840:flags=lanczos" $V264 -crf 20 -c:a aac -b:a 192k "$OUT/intro-2160.mp4"

# 2) silent seamless loop of the ending (end -> back 3 s -> forward to end), no repeated frames at the joins
loop() {
  ffmpeg -v error -y -ss "$LOOP_START" -i "$IN" -an -filter_complex \
    "[0:v]$1,split[a][b];[b]reverse,trim=start_frame=1,setpts=PTS-STARTPTS[r];[a]trim=start_frame=1,setpts=PTS-STARTPTS[f];[r][f]concat=n=2:v=1[o]" \
    -map "[o]" $V264 -crf "$2" "$3"
}
loop "scale=1440:2560:flags=lanczos" 19 "$OUT/intro-loop-1440.mp4"
loop "scale=2160:3840:flags=lanczos" 21 "$OUT/intro-loop-2160.mp4"

# 3) ambient sound loop from the ending, forward only (no reversed sound): the tail cross-fades into the head, so it repeats without a seam
T=3.0; X=0.6
ffmpeg -v error -y -ss "$(python3 -c "print(max(0, $DUR - 3.1))")" -t $T -i "$IN" -vn -filter_complex \
  "[0:a]asplit=3[a][b][c];[a]atrim=start=$(python3 -c "print($T-$X)"),asetpts=PTS-STARTPTS,afade=t=out:d=$X[t];[b]atrim=end=$X,asetpts=PTS-STARTPTS,afade=t=in:d=$X[h];[t][h]amix=inputs=2:normalize=0[m];[c]atrim=start=$X:end=$(python3 -c "print($T-$X)"),asetpts=PTS-STARTPTS[mid];[m][mid]concat=n=2:v=0:a=1[o]" \
  -map "[o]" -c:a pcm_s16le -ar 44100 "$OUT/intro-ambient.wav"

# 4) still of the last frame (shown when the phone blocks video or the visitor prefers less motion)
ffmpeg -v error -y -sseof -0.1 -i "$IN" -frames:v 1 -vf "scale=1440:2560:flags=lanczos" -q:v 3 "$OUT/intro-end.jpg"

ls -la "$OUT"/intro-1440.mp4 "$OUT"/intro-2160.mp4 "$OUT"/intro-loop-1440.mp4 "$OUT"/intro-loop-2160.mp4 "$OUT"/intro-ambient.wav "$OUT"/intro-end.jpg
