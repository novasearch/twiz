#!/usr/bin/env python3
"""Generates the favicon set and the social-sharing image (needs Pillow, macOS fonts).

Run:  python3 tools/make_assets.py
"""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
BLUE_DARK, BLUE = (11, 61, 145), (29, 95, 208)


def font(size, bold=True):
    return ImageFont.truetype(FONT, size, index=1 if bold else 0)


def gradient(w, h, c1, c2):
    base = Image.new("RGB", (w, h), c1)
    top = Image.new("RGB", (w, h), c2)
    lg = Image.linear_gradient("L")
    vert = lg.resize((w, h))
    horiz = lg.rotate(90).transpose(Image.FLIP_LEFT_RIGHT).resize((w, h))
    mask = ImageChops.add(vert, horiz, scale=2)
    return Image.composite(top, base, mask)


# ---- favicon (SVG for modern browsers + PNG fallbacks)
(ROOT / "assets" / "favicon.svg").write_text(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b3d91"/><stop offset="1" stop-color="#1d5fd0"/></linearGradient></defs>
<rect width="64" height="64" rx="14" fill="url(#g)"/>
<text x="32" y="46" font-family="Helvetica,Arial,sans-serif" font-size="40" font-weight="800" text-anchor="middle" fill="#fff">T</text></svg>""",
    encoding="utf-8")


def icon(size):
    im = gradient(size, size, BLUE_DARK, BLUE).convert("RGBA")
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=size // 4.5, fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(im, (0, 0), mask)
    d = ImageDraw.Draw(out)
    f = font(int(size * 0.66))
    d.text((size / 2, size * 0.54), "T", font=f, fill="white", anchor="mm")
    return out


icon(32).save(ROOT / "assets" / "favicon-32.png")
icon(180).save(ROOT / "assets" / "apple-touch-icon.png")

# ---- social sharing image 1200x630
W, H = 1200, 630
img = gradient(W, H, BLUE_DARK, BLUE)
d = ImageDraw.Draw(img)
d.text((80, 150), "TWIZ", font=font(170), fill="white")
d.text((84, 340), "The Task Wizard: a multimodal", font=font(46, False), fill=(224, 236, 255))
d.text((84, 400), "conversational task assistant", font=font(46, False), fill=(224, 236, 255))
d.text((84, 500), "Alexa Prize TaskBot Challenge", font=font(34), fill=(160, 195, 245))
logo = Image.open(IMG / "nova-fct-logo.png").convert("RGBA")
logo.thumbnail((300, 300))
pad = 28
panel = Image.new("RGBA", (logo.width + 2 * pad, logo.height + 2 * pad), (0, 0, 0, 0))
ImageDraw.Draw(panel).rounded_rectangle((0, 0, panel.width - 1, panel.height - 1), radius=24, fill="white")
panel.paste(logo, (pad, pad), logo)
img.paste(panel, (W - panel.width - 70, 70), panel)
img.save(IMG / "social.png", optimize=True)
print("assets generated")
