#!/usr/bin/env bash
# قالب 6: المشوار الكامل — نص -> صوت -> ترجمة -> فيديو
# المتطلبات: piper-tts + openai-whisper + moviepy + ffmpeg
# الاستخدام: ./06_pipeline.sh script.txt images_dir/
set -euo pipefail

TEXT_FILE="${1:?الاستخدام: ./06_pipeline.sh script.txt images_dir/}"
IMAGES="${2:?محتاج مجلد الصور}"
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$HERE")"
cd "$ROOT"

mkdir -p output work

echo "=== 1/3 صوت ==="
"$HERE/01_voiceover.sh" "$TEXT_FILE" output/voice.wav

echo "=== 2/3 ترجمة ==="
"$HERE/02_subtitles.sh" output/voice.wav output/subs || echo "!! الترجمة فشلت — هنكمّل من غيرها"

SRT_ARG=""
[[ -f output/subs.srt ]] && SRT_ARG="--srt output/subs.srt"

echo "=== 3/3 مونتاج ==="
python "$HERE/03_montage.py" --audio output/voice.wav --images "$IMAGES" --out output/short.mp4 $SRT_ARG

echo "=== تم: output/short.mp4 ==="
