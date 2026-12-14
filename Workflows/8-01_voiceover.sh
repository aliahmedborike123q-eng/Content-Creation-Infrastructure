#!/usr/bin/env bash
# قالب 1: نص -> تعليق صوتي WAV منظّف ومستواه موحّد
# المتطلبات: piper-tts (pip) + ffmpeg
# الاستخدام: ./01_voiceover.sh script.txt [output/voice.wav]
set -euo pipefail

TEXT_FILE="${1:?الاستخدام: ./01_voiceover.sh script.txt [out.wav]}"
OUT="${2:-output/voice.wav}"
MODEL="${PIPER_MODEL:-ar_JO-kareem-medium}"

mkdir -p "$(dirname "$OUT")"
RAW="${OUT%.wav}-raw.wav"

echo "==> توليد الصوت بموديل: $MODEL"
piper --model "$MODEL" --output_file "$RAW" < "$TEXT_FILE"

echo "==> تنقية الصوت وتوحيد المستوى"
ffmpeg -y -loglevel error -i "$RAW" \
  -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 24000 -ac 1 "$OUT"

echo "==> تم: $OUT"
