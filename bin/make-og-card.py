#!/usr/bin/env python3
"""Generate the site-wide social preview card (assets/img/og-default.png).

This is the image shown when a link to the site is shared. It is generated rather
than hand-drawn so the text and the portrait stay in sync with the site.

Needs Pillow, which is not part of the site's own toolchain:

    python3 -m venv .venv && .venv/bin/pip install Pillow
    .venv/bin/python bin/make-og-card.py

Output is exactly 1200x630, the size every major platform crops to.
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTRAIT = os.path.join(ROOT, "assets", "img", "profile-800.jpg")
OUT = os.path.join(ROOT, "assets", "img", "og-default.png")

W, H = 1200, 630
BG = (20, 23, 26)
GRID = (32, 37, 42)
ACCENT = (95, 194, 174)
PAPER = (251, 250, 248)
MUTED = (154, 161, 169)
FAINT = (107, 114, 128)
RULE = (42, 48, 53)

PHOTO_W = 430           # the portrait occupies the right-hand column
FADE = 150              # width of the gradient that blends it into the panel
TEXT_RIGHT = W - PHOTO_W - 60

SERIF = "/System/Library/Fonts/Supplemental/Georgia.ttf"
SANS = "/System/Library/Fonts/HelveticaNeue.ttc"
MONO = "/System/Library/Fonts/Menlo.ttc"


def font(path, size, index=0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.load_default(size)


def track(draw, xy, text, fnt, fill, spacing=0):
    """Draw text with letter spacing, which Pillow has no native support for."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
    return x


def main():
    if not os.path.exists(PORTRAIT):
        sys.exit(f"portrait not found: {PORTRAIT}")

    card = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(card)

    # Faint grid, kept clear of the portrait column.
    for y in (158, 316, 474):
        draw.line([(0, y), (TEXT_RIGHT + 40, y)], fill=GRID, width=1)
    for x in (300, 600):
        draw.line([(x, 0), (x, H)], fill=GRID, width=1)

    # Portrait, cover-cropped to the column and blended in at its left edge.
    photo = Image.open(PORTRAIT).convert("RGB")
    scale = max(PHOTO_W / photo.width, H / photo.height)
    photo = photo.resize((round(photo.width * scale), round(photo.height * scale)), Image.LANCZOS)
    left = (photo.width - PHOTO_W) // 2
    top = max(0, int(photo.height * 0.04))          # favour the face over the shoulders
    photo = photo.crop((left, top, left + PHOTO_W, top + H))
    photo = ImageEnhance.Brightness(photo).enhance(0.94)   # sit it down against the dark panel

    mask = Image.new("L", (PHOTO_W, H), 255)
    mdraw = ImageDraw.Draw(mask)
    for i in range(FADE):
        mdraw.line([(i, 0), (i, H)], fill=int(255 * (i / FADE) ** 1.35))
    card.paste(photo, (W - PHOTO_W, 0), mask)

    draw.rectangle([0, 0, W, 5], fill=ACCENT)

    f_name = font(SERIF, 78)
    f_role = font(SANS, 31, index=0)
    f_body = font(SANS, 25, index=0)
    f_mono = font(MONO, 19)

    draw.text((96, 168), "Moses Timbwa", font=f_name, fill=PAPER)
    draw.text((100, 272), "Software Engineer & Founder", font=f_role, fill=ACCENT)
    draw.text((100, 342), "I build software, explore emerging", font=f_body, fill=MUTED)
    draw.text((100, 380), "technologies, and turn ideas into products.", font=f_body, fill=MUTED)

    draw.line([(100, 476), (TEXT_RIGHT, 476)], fill=RULE, width=1)
    track(draw, (100, 524), "ANTISMART", f_mono, FAINT, spacing=3.5)
    track(draw, (100, 556), "ONCHAIN CHEF", f_mono, FAINT, spacing=3.5)

    label = "NAIROBI, KENYA"
    width = sum(draw.textlength(c, font=f_mono) + 2 for c in label)
    track(draw, (TEXT_RIGHT - width, 524), label, f_mono, FAINT, spacing=2)

    card.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} ({card.size[0]}x{card.size[1]})")


if __name__ == "__main__":
    main()
