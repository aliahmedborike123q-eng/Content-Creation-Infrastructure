# 🚀 Workflows — قوالب تشغيل جاهزة

كل قالب هنا بيشتغل لوحده ومن غير تعديل. الأوامر مكتوبة بحيث تتنفّذ من جذر المستودع.

## قبل أول تشغيل

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
sudo apt install ffmpeg      # لو مش مثبّت
chmod +x Workflows/*.sh
```

## القوالب

### 1) `01_voiceover.sh` — نص → تعليق صوتي

```bash
./Workflows/01_voiceover.sh script.txt output/voice.wav
```

- المخرج: `output/voice-clean.wav` (24kHz، مونو، مستوى موحّد −16 LUFS).
- الصوت الافتراضي: Piper `ar_JO-kareem-medium`. تغييره: `PIPER_MODEL=de_DE-thorsten-medium ./Workflows/01_voiceover.sh …`

### 2) `02_subtitles.sh` — صوت/فيديو → ترجمة

```bash
./Workflows/02_subtitles.sh output/voice.wav output/subs          # SRT بس
./Workflows/02_subtitles.sh video.mp4 output/subs --burn           # SRT + حرق على الفيديو
```

### 3) `03_montage.py` — صور + صوت → شورت

```bash
python Workflows/03_montage.py --audio output/voice-clean.wav --images Visuals/out --out output/short.mp4
python Workflows/03_montage.py --audio v.wav --images imgs/ --srt output/subs.srt   # مع ترجمة محروقة
```

### 4) `04_image.py` — نص → صورة

```bash
python Workflows/04_image.py "مسجد في الفجر، إضاءة دافئة، واقعي" output/img.png
```

### 5) `05_remove_bg.py` — إزالة خلفية بالجملة

```bash
python Workflows/05_remove_bg.py Visuals/raw Visuals/out
```

### 6) `06_pipeline.sh` — المشوار الكامل

```bash
./Workflows/06_pipeline.sh script.txt Visuals/out
```

بيعمل: صوت → ترجمة → مونتاج، ويطلّع `output/short.mp4`.

## قواعد استخدام القوالب

- أي قالب بيتعدّل، التعديل يترفع هنا في المستودع عشان يبقى متاح للمشاريع الجاية.
- مفيش مفاتيح ولا مسارات شخصية جوّه القوالب: كل حاجة من متغيرات البيئة أو من arguments.
- كل قالب بيطبع في الآخر مسار الملف الناتج، عشان يبقى سهل نكمّل عليه.
