# 🔊 Audio — الصوت

التعليق الصوتي، تنظيف الصوت، وتحويل الصوت لنص.

## الأدوات

| الأداة | الترخيص | بتعمل إيه |
|---|---|---|
| [Piper](https://github.com/rhasspy/piper) | MIT | TTS سريع وأوفلاين، أصوات عربية وألمانية وإنجليزية |
| [Coqui TTS](https://github.com/coqui-ai/TTS) | MPL-2.0 | TTS بأصوات كتير + تدريب صوت |
| [espeak-ng](https://github.com/espeak-ng/espeak-ng) | GPL-3.0 | صوت خفيف جدًا للاختبار السريع |
| [edge-tts](https://github.com/rany2/edge-tts) | GPL-3.0 | أصوات نيونالية مجانية (محتاجة إنترنت) |
| [Whisper](https://github.com/openai/whisper) | MIT | تحويل الصوت لنص |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | نفس الدقة بسرعة أعلى |
| [WhisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | توقيتات كلمة بكلمة (ممتاز للترجمة) |
| [pydub](https://github.com/jiaaro/pydub) | MIT | قص ودمج الصوت |
| [librosa](https://github.com/librosa/librosa) | ISC | تحليل الصوت |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL | تنقية وتوحيد مستوى الصوت |

## التثبيت

```bash
pip install piper-tts faster-whisper openai-whisper pydub librosa
# FFmpeg من مدير الحزم بتاع النظام
```

## أصوات Piper المفيدة

```bash
# قائمة الأصوات المتاحة
python3 -m piper.download_voices --help

# عربي (أردني) وألماني وإنجليزي
python3 -m piper.download_voices ar_JO-kareem-medium
python3 -m piper.download_voices de_DE-thorsten-medium
python3 -m piper.download_voices en_US-lessac-medium
```

## تنظيف الصوت (أمر واحد)

```bash
ffmpeg -y -i raw.wav -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 24000 -ac 1 clean.wav
```

- `highpass=f=80` يشيل الدوشة الواطية.
- `afftdn` يشيل ضوضاء الخلفية.
- `loudnorm` يوحّد المستوى على −16 LUFS (مناسب ليوتيوب وتيك توك).

## التفريغ

```bash
# سريع (faster-whisper)
python3 -c "from faster_whisper import WhisperModel; m=WhisperModel('small'); s,_=m.transcribe('voice.wav',language='ar'); print(''.join(x.text for x in s))"

# ترجمة بتوقيتات (whisper)
whisper voice.wav --model small --language ar --output_format srt --output_dir output
```

## قواعد الجودة

- تعليق صوتي واحد لكل فيديو، من غير موسيقى ولا مؤثرات (الموسيقى تتضاف في المونتاج).
- متوسط مستوى الصوت −18 لـ −20 dB، وأعلى قمة −1.5 dB على الأقل.
- دايمًا نسمع الملف قبل التركيب: فحص تقني مش كفاية للحكم على النبرة.
