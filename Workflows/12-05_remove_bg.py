#!/usr/bin/env python3
"""قالب 5: إزالة خلفية صور بالجملة باستخدام rembg.

المتطلبات: rembg + pillow
الاستخدام:
    python 05_remove_bg.py imgs/ out/
"""

import argparse
import os
import sys

from PIL import Image
from rembg import new_session, remove

EXTS = (".png", ".jpg", ".jpeg", ".webp")


def main() -> None:
    ap = argparse.ArgumentParser(description="إزالة خلفية صور")
    ap.add_argument("src", help="ملف صورة أو مجلد")
    ap.add_argument("dst", nargs="?", default="output/nobg", help="مجلد المخرج")
    ap.add_argument("--model", default="u2net", help="موديل rembg (u2net / isnet-general-use)")
    args = ap.parse_args()

    files = (
        [args.src]
        if os.path.isfile(args.src)
        else sorted(
            os.path.join(args.src, f)
            for f in os.listdir(args.src)
            if f.lower().endswith(EXTS)
        )
    )
    if not files:
        sys.exit("مفيش صور في: " + args.src)

    os.makedirs(args.dst, exist_ok=True)
    session = new_session(args.model)

    for path in files:
        out = os.path.join(args.dst, os.path.splitext(os.path.basename(path))[0] + ".png")
        result = remove(Image.open(path), session=session)
        result.save(out)
        print("==> ", out)

    print(f"==> تم: {len(files)} صورة")


if __name__ == "__main__":
    main()
