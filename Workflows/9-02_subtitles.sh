#!/usr/bin/env bash
# قالب 2: صوت أو فيديو -> ملف ترجمة SRT (وحرق الترجمة اختياريًا)
# المتطلبات: openai-whisper (pip) + ffmpeg
# الاستخدام: ./02_subtitles.sh input.mp4 output/subs [--burn]
set -euo pipefail

IN="${1:?الاستخدام: ./02_subtitles.sh input.mp4 output/subs [--burn]}"
PREFIX="${2:-output/subs}"
BURN="${3:-}"
LANG_CODE="${LANG_CODE:-ar}"

mkdir -p "$(dirname "$PREFIX")"

echo "==> تفريغ الصوت إلى نص مع التوقيتات"
whisper "$IN" --model small --language "$LANG_CODE" \
  --output_format srt --output_dir "$(dirname "$PREFIX")"

SRT="$(dirname "$PREFIX")/$(basename "${IN%.*}").srt"
if [[ ! -f "$SRT" ]]; then
  echo "!! مفيش ملف ترجمة اتعمل. شوف رسالة الخطأ فوق."
  exit 1
fi
echo "==> الترجمة: $SRT"

if [[ "$BURN" == "--burn" ]]; then
  echo "==> حرق الترجمة على الفيديو"
  ffmpeg -y -loglevel error -i "$IN" \
    -vf "subtitles=${SRT}:force_style='FontName=Cairo,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2'" \
    -c:a copy "${PREFIX}.mp4"
  echo "==> تم: ${PREFIX}.mp4"
fi
