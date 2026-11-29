#!/usr/bin/env bash
# Pull the 4:20–4:45 reference window (and optional whole-video contact sheets)
# from a local copy of the ABP News Kedarnath video, for frame-by-frame review.
#
# Usage:  ./extract_frames.sh path/to/kedarnath.mp4 [out_dir]
#
# Output:
#   out_dir/ref/ref_mmss_ff.png   every frame-step (4 fps) from 04:20 to 04:45, timestamp in name
#   out_dir/ref_contact.png       contact sheet of that window with burned-in timestamps
#   out_dir/full_contact_*.png    1 frame / 2 s across the whole video, for the frame log
set -euo pipefail

VIDEO="${1:?give the path to the video file}"
OUT="${2:-frames}"
mkdir -p "$OUT/ref"

# 4 fps across the reference window; filenames carry the source timestamp.
ffmpeg -loglevel error -y -ss 260 -to 285 -i "$VIDEO" -copyts \
  -vf "fps=4" -frame_pts 1 "$OUT/ref/tmp_%06d.png"
for f in "$OUT"/ref/tmp_*.png; do
  n=$(basename "$f" .png | sed 's/tmp_0*//'); n=${n:-0}
  # frame_pts is in units of 1/4 s after the fps filter
  t=$(awk -v n="$n" 'BEGIN{printf "%d", n/4}')
  q=$(awk -v n="$n" 'BEGIN{printf "%02d", (n%4)*25}')
  mv "$f" "$OUT/ref/ref_$(printf '%02d%02d' $((t/60)) $((t%60)))_${q}.png"
done

# Contact sheet of the reference window with timestamps burned in.
ffmpeg -loglevel error -y -ss 260 -to 285 -i "$VIDEO" -copyts \
  -vf "fps=2,drawtext=text='%{pts\:hms}':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,scale=480:-1,tile=5x10" \
  -frames:v 1 "$OUT/ref_contact.png"

# Whole-video sheets: one frame every 2 s, 30 frames per sheet.
ffmpeg -loglevel error -y -i "$VIDEO" \
  -vf "fps=0.5,drawtext=text='%{pts\:hms}':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,scale=480:-1,tile=5x6" \
  "$OUT/full_contact_%02d.png"

echo "Done. Reference frames in $OUT/ref, sheets in $OUT."
