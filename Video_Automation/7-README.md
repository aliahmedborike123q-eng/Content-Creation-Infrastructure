# 🎞️ Video_Automation — المونتاج وإنتاج الفيديو

## الأدوات

| الأداة | الترخيص | بتعمل إيه |
|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL | كل عمليات الفيديو والصوت |
| [MoviePy](https://github.com/Zulko/moviepy) | MIT | مونتاج بكود بايثون |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | Unlicense | قطع الساكن أوتوماتيك |
| [Playwright](https://github.com/microsoft/playwright) | Apache-2.0 | تصوير HTML كصورة/فيديو |
| [Remotion](https://github.com/remotion-dev/remotion) | Remotion License | فيديو بالـ React (مش مفتوح المصدر بالكامل) |

## أوامر FFmpeg اللي بنستخدمها كتير

```bash
# شورت 1080×1920 من فيديو أفقي (قصّ في النص)
ffmpeg -y -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:a copy out.mp4

# حرق ترجمة عربية
ffmpeg -y -i in.mp4 -vf "subtitles=subs.srt:force_style='FontName=Cairo,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2'" out.mp4

# دمج صوت مع صورة ثابتة
ffmpeg -y -loop 1 -i cover.png -i voice.wav -c:v libx264 -tune stillimage -c:a aac -shortest out.mp4

# ضغط بحجم معقول مع الحفاظ على الجودة
ffmpeg -y -i in.mp4 -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 128k out.mp4

# تسريع بسيط (١.٠٥×) مع الحفاظ على حدة الصوت
ffmpeg -y -i in.mp4 -filter_complex "[0:v]setpts=PTS/1.05[v];[0:a]atempo=1.05[a]" -map "[v]" -map "[a]" out.mp4
```

## الترجمة العربية: ملاحظة مهمة

- MoviePy/Pillow بيرسموا الحروف العربية منفصلة أو مقلوبة، لأنهم مش بيعملوا تشكيل (shaping).
- الحل: نكتب الترجمة في ملف `.srt` ونحرقها بـ FFmpeg (`subtitles` filter) لأنه بيعمل التشكيل صح.
- الخط: Cairo أو Amiri (رخصة OFL) — نحطّهم في مجلد الخطوط ونمرّر المسار في `force_style`.

## Remotion

- مجاني للأفراد، بس ترخيصه مش مفتوح المصدر بالكامل.
- يتستخدم لما نحتاج حركة معقّدة بالكود (موشن جرافيك، أرقام، انتقالات).
- للمشاريع التجارية المغلقة: FFmpeg + MoviePy يكفوا.
