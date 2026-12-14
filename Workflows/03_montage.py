#!/usr/bin/env python3
"""قالب 3: تجميع شورت عمودي 1080x1920 من صور + تعليق صوتي (+ ترجمة اختيارية).

المتطلبات: moviepy>=2.0 و ffmpeg
الاستخدام:
    python 03_montage.py --audio output/voice-clean.wav --images imgs/ --out output/short.mp4
    python 03_montage.py --audio v.wav --images imgs/ --srt output/subs.srt
"""

import argparse
import glob
import os
import subprocess
import sys

from moviepy import AudioFileClip, ImageClip, concatenate_videoclips

W, H = 1080, 1920
EXTS = ("*.png", "*.jpg", "*.jpeg", "*.webp")


def collect_images(path: str) -> list[str]:
    if os.path.isfile(path):
        return [path]
    files: list[str] = []
    for ext in EXTS:
        files.extend(glob.glob(os.path.join(path, ext)))
    return sorted(files)


def main() -> None:
    ap = argparse.ArgumentParser(description="مونتاج شورت من صور وصوت")
    ap.add_argument("--audio", required=True, help="ملف التعليق الصوتي")
    ap.add_argument("--images", required=True, help="مجلد الصور أو صورة واحدة")
    ap.add_argument("--out", default="output/short.mp4", help="ملف المخرج")
    ap.add_argument("--srt", default=None, help="ملف ترجمة SRT لحرقه على الفيديو")
    ap.add_argument("--fps", type=int, default=30)
    args = ap.parse_args()

    images = collect_images(args.images)
    if not images:
        sys.exit("مفيش صور في المسار: " + args.images)

    audio = AudioFileClip(args.audio)
    per_image = max(audio.duration / len(images), 0.4)

    clips = []
    for path in images:
        clip = ImageClip(path).with_duration(per_image)
        # نكبّر الصورة لتغطية الإطار ثم نقصّها في النص
        clip = clip.resized(height=H)
        if clip.w < W:
            clip = clip.resized(width=W)
        clip = clip.cropped(x_center=clip.w / 2, y_center=clip.h / 2, width=W, height=H)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose").with_audio(audio)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    raw = args.out.replace(".mp4", "_raw.mp4")

    print(f"==> مونتاج {len(images)} صورة، المدة {video.duration:.1f} ثانية")
    video.write_videofile(raw, fps=args.fps, codec="libx264", audio_codec="aac", logger=None)

    if args.srt:
        print("==> حرق الترجمة")
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error", "-i", raw,
                "-vf",
                f"subtitles={args.srt}:force_style='FontName=Cairo,FontSize=18,"
                "PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2'",
                "-c:a", "copy", args.out,
            ],
            check=True,
        )
        os.remove(raw)
    else:
        os.replace(raw, args.out)

    print("==> تم:", args.out)


if __name__ == "__main__":
    main()
