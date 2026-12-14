#!/usr/bin/env python3
"""قالب 4: توليد صورة من وصف نصي باستخدام diffusers (مجاني وأوفلاين بعد تنزيل الموديل).

المتطلبات: diffusers + torch + pillow
الاستخدام:
    python 04_image.py "مسجد في الفجر، إضاءة دافئة، واقعي" output/img.png
"""

import argparse
import os
import sys

import torch
from diffusers import StableDiffusionPipeline

MODEL_ID = os.environ.get("SD_MODEL", "stable-diffusion-v1-5/stable-diffusion-v1-5")


def main() -> None:
    ap = argparse.ArgumentParser(description="توليد صورة من نص")
    ap.add_argument("prompt", help="وصف الصورة")
    ap.add_argument("out", nargs="?", default="output/img.png")
    ap.add_argument("--steps", type=int, default=30)
    ap.add_argument("--size", type=int, default=512)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()

    use_cuda = torch.cuda.is_available()
    dtype = torch.float16 if use_cuda else torch.float32

    print(f"==> تحميل الموديل: {MODEL_ID} ({'GPU' if use_cuda else 'CPU — هيكون أبطأ'})")
    pipe = StableDiffusionPipeline.from_pretrained(MODEL_ID, torch_dtype=dtype, safety_checker=None)
    pipe = pipe.to("cuda" if use_cuda else "cpu")

    generator = torch.Generator(device="cuda" if use_cuda else "cpu").manual_seed(args.seed)
    image = pipe(
        args.prompt,
        num_inference_steps=args.steps,
        guidance_scale=7.5,
        width=args.size,
        height=args.size,
        generator=generator,
    ).images[0]

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    image.save(args.out)
    print("==> تم:", args.out)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
