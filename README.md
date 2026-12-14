# 🎬 البنية التحتية لصناعة المحتوى

مستودع واحد فيه كل الأدوات **المجانية ومفتوحة المصدر** اللي بنستخدمها في صناعة المحتوى، مقسّمة حسب الشغل اللي بتعمله، ومعاها **قوالب تشغيل جاهزة** تنفّذ بيها على طول من غير بحث ولا تأسيس من الصفر.

الفكرة بسيطة: أي طلب جديد (فيديو، صوت، صورة، سكريبت) يبدأ من هنا، ونستخدم اللي موجود بدل ما ندوّر تاني كل مرة.


## تجربة تلقائية على GitHub Actions

[قالب الرندر والنشر التجريبي](https://github.com/aliahmedborike123q-eng/Content-Creation-Infrastructure/actions/workflows/render-and-publish.yml) بيعمل فيديو رأسي تجريبي كل اتنين الساعة ١٠:٢٣ صباحًا بتوقيت القاهرة، وبيدّيك ملف `preview-mp4` من صفحة التشغيل لمدة ٧ أيام. تقدر تشغّله يدويًا وتسيب خيار `publish` من غير تحديد. [أول تشغيل ناجح](https://github.com/aliahmedborike123q-eng/Content-Creation-Infrastructure/actions/runs/49358850049) أنتج الفيديو من غير ما ينشر على أي قناة.

لاختبار تليجرام لاحقًا: استخدم بيئة منفصلة اسمها `telegram-test` وقناة خاصة للاختبار. القالب محتاج أسرار البيئة `TELEGRAM_TEST_BOT_TOKEN` و`TELEGRAM_TEST_CHAT_ID`، ومتغير المستودع `ALLOW_TELEGRAM_TEST_PUBLISH=true`. خطوة النشر لا تعمل بالجدول: لازم تشغيل يدوي من الفرع الرئيسي مع تحديد `publish`. ماتحطّش بيانات الدخول في الملفات، وماتستخدمش قناة الإنتاج للاختبار. راجع نتيجة القناة قبل إعادة أي محاولة رفع غير مؤكدة.


---

## 🗂️ خريطة المستودع

| المجلد | بيعمل إيه |
|---|---|
| `Scripts/` | توليد الأفكار، البحث، وكتابة السكريبت |
| `Audio/` | التعليق الصوتي (TTS)، تحسين الصوت، تحويل الصوت لنص |
| `Visuals/` | توليد الصور، إزالة الخلفية، معالجة الصور |
| `Video_Automation/` | المونتاج البرمجي، الترجمة (Subtitles)، إنتاج الفيديو |
| `Workflows/` | قوالب تشغيل جاهزة للاستدعاء الفوري |

كل مجلد فيه `README.md` صغير يشرح أدواته وطريقة استخدامها.

---

## 🧰 الأدوات (كلها مجانية ومفتوحة المصدر)

### 1) الأفكار والسكريبت — `Scripts/`

| الأداة | الترخيص | بتعمل إيه |
|---|---|---|
| [ollama](https://github.com/ollama/ollama) | MIT | تشغيل موديلات لغوية على جهازك (Qwen / Llama / Gemma) بدون إنترنت وبدون فلوس |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT | نفس الفكرة على أجهزة ضعيفة أو معالج عادي |
| [jinja](https://github.com/pallets/jinja) | BSD-3-Clause | قوالب نصوص، عشان نولّد سكريبتات متكررة بشكل منظم |

### 2) الصوت — `Audio/`

| الأداة | الترخيص | بتعمل إيه |
|---|---|---|
| [Piper](https://github.com/rhasspy/piper) | MIT | تعليق صوتي سريع وخفيف، يشتغل أوفلاين، وفيه أصوات عربي وألماني وإنجليزي |
| [Coqui TTS](https://github.com/coqui-ai/TTS) | MPL-2.0 | تعليق صوتي بأصوات كتير + إمكانية تدريب صوت خاص |
| [espeak-ng](https://github.com/espeak-ng/espeak-ng) | GPL-3.0 | صوت احتياطي خفيف جدًا لما تكون محتاج حاجة فورية |
| [edge-tts](https://github.com/rany2/edge-tts) | GPL-3.0 | أصوات مايكروسوفت النيورالية (مجاني، بس محتاج إنترنت) |
| [Whisper](https://github.com/openai/whisper) | MIT | تحويل الصوت إلى نص (تفريغ) |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | نفس Whisper بس أسرع وأخف على الجهاز |
| [WhisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | تفريغ بدقة كلمة بكلمة مع توقيتات، ممتاز للترجمة |
| [pydub](https://github.com/jiaaro/pydub) | MIT | قص ودمج وتعديل الصوت بكود قصير |
| [librosa](https://github.com/librosa/librosa) | ISC | تحليل الصوت (مستويات، إيقاع، طول) |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL | تنقية الصوت من الضوضاء وتوحيد مستوى الصوت (loudnorm) |

### 3) الصورة — `Visuals/`

| الأداة | الترخيص | بتعمل إيه |
|---|---|---|
| [diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | توليد صور من نص (Stable Diffusion وغيرها) بكود بايثون |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | GPL-3.0 | واجهة تشغيل لتوليد الصور بخطوات مركّبة |
| [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | AGPL-3.0 | واجهة ويب كاملة لتوليد الصور |
| [rembg](https://github.com/danielgatis/rembg) | MIT | إزالة الخلفية من الصور |
| [Pillow](https://github.com/python-pillow/Pillow) | MIT-CMU | تعديل الصور: مقاسات، نصوص، دمج، تحويل صيغة |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick License | معالجة صور بسطر أوامر واحد |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | تكبير الصور بجودة عالية |

### 4) المونتاج والفيديو — `Video_Automation/`

| الأداة | الترخيص | بتعمل إيه |
|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL | العمود الفقري: قص، دمج، ترجمة، ضغط، تسريع، تحويل |
| [MoviePy](https://github.com/Zulko/moviepy) | MIT | مونتاج بكود بايثون (صور + صوت + نصوص) |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | Unlicense | قطع الأجزاء الساكنة أوتوماتيك |
| [Playwright](https://github.com/microsoft/playwright) | Apache-2.0 | تصوير صفحات HTML كصورة أو فيديو (مفيد لكروت النصوص والإنفوجرافيك) |
| [Remotion](https://github.com/remotion-dev/remotion) | Remotion License (مجاني للأفراد) | فيديو بالـ React — **مش مفتوح المصدر بالكامل، شوف قسم ملاحظات الترخيص** |

---

## ⚙️ التثبيت لأول مرة (مرة واحدة بس)

```bash
# 1) بيئة بايثون ومكتباتها
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2) FFmpeg (لو مش مثبّت)
sudo apt install ffmpeg        # أوبونتو / دبيان
brew install ffmpeg            # ماك

# 3) أدوات مساعدة (اختياري بس مفيد)
pip install piper-tts faster-whisper rembg
```

> `requirements.txt` فيه مكتبات بايثون بس. الأدوات اللي بتتسطّب من برّه (FFmpeg، ollama، ComfyUI) مش محتاجة pip، وكل واحدة ليها سطر في الـ README بتاع مجلدها.

---

## 🚀 قوالب التشغيل الجاهزة — `Workflows/`

| القالب | بيعمل إيه | طريقة الاستخدام |
|---|---|---|
| `01_voiceover.sh` | نص → تعليق صوتي WAV منظّف ومستواه موحّد | `./01_voiceover.sh script.txt out/voice.wav` |
| `02_subtitles.sh` | صوت أو فيديو → ترجمة SRT، وحرق الترجمة لو طلبت | `./02_subtitles.sh in.mp4 out/subs --burn` |
| `03_montage.py` | صور + صوت (+ ترجمة) → شورت 1080×1920 | `python 03_montage.py --audio v.wav --images imgs/` |
| `04_image.py` | نص → صورة | `python 04_image.py "وصف الصورة" out.png` |
| `05_remove_bg.py` | إزالة خلفية صور بالجملة | `python 05_remove_bg.py imgs/ out/` |
| `06_pipeline.sh` | المشوار الكامل: نص → صوت → ترجمة → فيديو | `./06_pipeline.sh script.txt imgs/` |

كل قالب بيشتغل لوحده، ومكتوب فيه في الأول إيه اللي محتاجه بالظبط.

---

## 📜 القواعد الإلزامية في أي مشروع

1. **مجاني ومفتوح المصدر فقط** (MIT / Apache-2.0 / GPL / BSD / ISC / MPL / Unlicense). مفيش أي أداة مدفوعة ولا اشتراك.
2. **ترشيد الاستهلاك**: نجمع العمليات في أمر واحد، منعيدش التوليد من غير داعي، ونستخدم أصغر موديل يكفي.
3. **صفر إنذارات أمنية**: مفيش أوامر عشوائية، مفيش تخمين، ومفيش أي حاجة تخالف شروط الخدمة.
4. **مفيش أسرار في المستودع**: المفاتيح وكلمات السر في ملف `.env` محليًا، و`.gitignore` بيمنع رفعها.

---

## ⚠️ ملاحظات ترخيص مهمة

- **Remotion**: مجاني للأفراد والشركات الصغيرة، بس ترخيصه مش مفتوح المصدر بالكامل. لو المشروع هيبقى منتج تجاري مغلق، نستبدله بـ FFmpeg + MoviePy.
- **edge-tts** و **espeak-ng** و **ComfyUI** و **Stable Diffusion WebUI**: تراخيص GPL/AGPL. الاستخدام الشخصي أو الداخلي سليم، لكن لو هتوزّع منتج مغلق المصدر، استخدم بديل MIT/Apache (Piper للصوت، diffusers للصور).
- **Coqui TTS**: MPL-2.0، آمن للاستخدام التجاري مع الالتزام ببنود الملف.
- أسماء الأدوات وتراخيصها متأكدة من GitHub API بتاريخ 14 ديسمبر 2026. الترخيص ممكن يتغيّر، فراجعه قبل أي توزيع أو نشر تجاري.

---

## 🔁 بروتوكول التشغيل في المهام الجاية

في أي طلب محتوى جديد:

1. نبدأ من القوالب اللي في `Workflows/`، ونستخدم الأدوات اللي في المجلدات دي.
2. لو محتاجين أداة مش موجودة، نضيفها هنا بترخيص مفتوح ونسجّلها في الجدول.
3. أي تحسين أو تعديل في قالب يتحدّث في المستودع نفسه، عشان يبقى التعديل متاح للمشاريع الجاية.

---

_آخر تحديث: 14 ديسمبر 2026._
