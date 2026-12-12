#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cree les images de marque (Open Graph, favicons, icones PWA) avec Pillow.

    python3 scripts/make_assets.py

Si Pillow n'est pas disponible : pip install Pillow
Les images generees sont statiques et peuvent etre remplacees par le logo officiel.
"""

import math
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)

INK = (11, 18, 32)
INK_2 = (18, 35, 66)
ORANGE = (244, 118, 27)
ORANGE_2 = (255, 171, 94)
WHITE = (255, 255, 255)
DIM = (198, 211, 231)
FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def font(size, bold=True):
    paths = FONT_PATHS if bold else list(reversed(FONT_PATHS))
    for path in paths:
        if pathlib.Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def gradient(size, top, bottom):
    """Fond en degrade vertical legerement diagone."""
    w, h = size
    image = Image.new("RGB", size, top)
    draw = ImageDraw.Draw(image)
    for y in range(h):
        t = y / max(1, h - 1)
        draw.line(
            [(0, y), (w, y)],
            fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)),
        )
    return image


def hex_mark(draw, cx, cy, radius, outline, width):
    points = []
    for i in range(6):
        angle = math.radians(-90 + i * 60)
        points.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    draw.line(points + [points[0]], fill=outline, width=width, joint="curve")
    # Lettre stylisee "T"
    draw.line([(cx - radius * .42, cy - radius * .34), (cx + radius * .42, cy - radius * .34)], fill=WHITE, width=max(3, int(width * 1.35)))
    draw.line([(cx, cy - radius * .34), (cx, cy + radius * .48)], fill=WHITE, width=max(3, int(width * 1.35)))


def make_og():
    w, h = 1200, 630
    img = gradient((w, h), INK, INK_2)
    draw = ImageDraw.Draw(img)

    # Grille technique discrète
    for x in range(0, w, 60):
        draw.line([(x, 0), (x, h)], fill=(26, 43, 73), width=1)
    for y in range(0, h, 60):
        draw.line([(0, y), (w, y)], fill=(26, 43, 73), width=1)

    # Halo orange
    halo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([(w - 520, -330), (w + 240, 430)], fill=(244, 118, 27, 55))
    img = Image.alpha_composite(img.convert("RGBA"), halo).convert("RGB")
    draw = ImageDraw.Draw(img)

    # Marque
    hex_mark(draw, 145, 165, 62, ORANGE, 7)
    draw.text((240, 118), "TECH", font=font(76), fill=WHITE)
    tech_w = draw.textlength("TECH", font=font(76))
    draw.text((240 + tech_w, 118), "ZEN", font=font(76), fill=ORANGE)

    draw.text((95, 300), "Digitaliser toutes les", font=font(62), fill=WHITE)
    draw.text((95, 375), "entreprises du pays", font=font(62), fill=WHITE)
    draw.rectangle([(95, 470), (185, 477)], fill=ORANGE)
    draw.text((95, 505), "Agence digitale à Abidjan · Côte d'Ivoire", font=font(27, bold=False), fill=DIM)
    draw.text((95, 550), "Web · Applications · Réseaux · Sécurité · SEO · Data", font=font(22, bold=False), fill=ORANGE_2)
    img.save(OUT / "og-image.png", optimize=True)


def make_icon(size, filename, rounded=True):
    img = gradient((size, size), INK, INK_2)
    draw = ImageDraw.Draw(img)
    r = int(size * .30)
    hex_mark(draw, size / 2, size / 2, r, ORANGE, max(3, int(size * .045)))
    if rounded:
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).rounded_rectangle([(0, 0), (size - 1, size - 1)], radius=int(size * .22), fill=255)
        out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        out.paste(img, (0, 0), mask)
        out.save(OUT / filename, optimize=True)
    else:
        img.save(OUT / filename, optimize=True)


def main():
    make_og()
    for size, name in [(180, "apple-touch-icon.png"), (192, "favicon-192.png"), (512, "favicon-512.png"), (32, "favicon.png")]:
        make_icon(size, name)
    print("✓ images de marque generees dans assets/img/")


if __name__ == "__main__":
    main()
