#!/usr/bin/env python3
"""Draw numbered red frames on a document image. Boxes are fractions of the image size."""
import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError:
    sys.exit("This script needs Pillow: pip install pillow")

RED = (200, 20, 20)


def mark(src, boxes, dst):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    line = max(3, round(max(w, h) / 400))
    r = max(14, round(max(w, h) / 70))
    try:
        font = ImageFont.load_default(size=round(r * 1.3))
    except TypeError:  # Pillow older than 10.1
        font = ImageFont.load_default()
    for b in boxes:
        x0, y0, x1, y1 = b["box"]
        if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
            raise ValueError(f"box {b.get('n')}: use fractions 0-1 as left, top, right, bottom")
        px = [x0 * w, y0 * h, x1 * w, y1 * h]
        draw.rectangle(px, outline=RED, width=line)
        if "n" in b:
            # the badge sits outside the frame when there is room, so it hides no text
            cx = px[0] - r if px[0] >= 2 * r else min(px[2] + r, w - r)
            cy = min(max(px[1] + r, r), h - r)
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
            draw.text((cx, cy), str(b["n"]), fill="white", font=font, anchor="mm")
    im.save(dst, quality=92)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("image")
    p.add_argument("boxes", help="JSON file")
    p.add_argument("output")
    a = p.parse_args()
    if Path(a.image).resolve() == Path(a.output).resolve():
        p.error("the output must not replace the original")
    with open(a.boxes, encoding="utf-8") as f:
        data = json.load(f)
    try:
        mark(a.image, data, a.output)
    except ValueError as e:
        p.error(str(e))
    print("Saved", a.output)
