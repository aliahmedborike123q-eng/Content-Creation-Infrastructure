# 🖼️ Visuals — الصور

توليد الصور، إزالة الخلفية، وتجهيز الصور للمونتاج.

## الأدوات

| الأداة | الترخيص | بتعمل إيه |
|---|---|---|
| [diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | توليد صور من نص بكود بايثون |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | GPL-3.0 | واجهة تشغيل بخطوات مركّبة |
| [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | AGPL-3.0 | واجهة ويب كاملة |
| [rembg](https://github.com/danielgatis/rembg) | MIT | إزالة الخلفية |
| [Pillow](https://github.com/python-pillow/Pillow) | MIT-CMU | قص، مقاسات، نصوص، دمج |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick License | معالجة بالسطر |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | تكبير بجودة عالية |

## مقاسات جاهزة

| الاستخدام | المقاس |
|---|---|
| شورت / ريل / تيك توك | 1080×1920 |
| يوتيوب عادي | 1920×1080 |
| صورة مصغّرة (Thumbnail) | 1280×720 |
| كارت مربّع | 1080×1080 |

## أوامر سريعة

```bash
# إزالة خلفية صورة واحدة
rembg i in.png out.png

# مقاس وقصّ في مكانه
python3 -c "from PIL import Image; im=Image.open('in.png'); im=im.resize((1080,1920)); im.save('out.png')"

# معالجة بالجملة بـ ImageMagick
mogrify -path out/ -resize 1080x1920^ -gravity center -extent 1080x1920 imgs/*.png
```

## نصائح

- صور الخلفية اللي فيها نص ذهبي أو فاتح: نضيف ظل أو حد غامق عشان التباين يبان.
- نحفظ الصور النهائية PNG لو فيها شفافية، وJPG لو صور فوتوغرافية.
- نحفظ أصول الشغل (PSD/مشروع) مش لازم، بس نسيب نسخة من الصورة الأصلية قبل أي تعديل.
