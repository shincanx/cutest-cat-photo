#!/usr/bin/env python3
"""Cutest Cat Photo Contest — entry 1.

A program that draws one original illustration: Mochi, a tiny blue-grey
kitten, sitting in a sunlit garden, going slightly cross-eyed with wonder
as a yellow butterfly lands on her pink nose, both front paws reaching up
toward it. Drawn entirely with Pillow vector shapes (no photo, no copied
artwork) and written to $MAKEFUN_OUTPUT_DIR/entry.png (1024x1024, < 1 MiB).
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SS = 3                      # supersample factor; final image is 1024x1024
W = H = 1024
OUT_NAME = "entry.png"


def S(v):
    return v * SS


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        draw.line([(x0, y), (x1, y)], fill=lerp(top, bottom, t))


def soft_circle(base, cx, cy, r, color, blur=18):
    """A blurred translucent circle on its own layer, composited back."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], fill=color)
    layer = layer.filter(ImageFilter.GaussianBlur(S(blur)))
    base.alpha_composite(layer)


def ellipse(d, cx, cy, rx, ry, **kw):
    d.ellipse([S(cx - rx), S(cy - ry), S(cx + rx), S(cy + ry)], **kw)


def poly(d, points, **kw):
    d.polygon([(S(x), S(y)) for x, y in points], **kw)


def thick_line(d, p0, p1, width, fill):
    d.line([(S(p0[0]), S(p0[1])), (S(p1[0]), S(p1[1]))],
           fill=fill, width=S(width))
    ellipse(d, p0[0], p0[1], width / 2, width / 2, fill=fill)
    ellipse(d, p1[0], p1[1], width / 2, width / 2, fill=fill)


def petal_flower(d, cx, cy, r, petal, center):
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        px, py = cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.62
        ellipse(d, px, py, r * 0.45, r * 0.45, fill=petal)
    ellipse(d, cx, cy, r * 0.32, r * 0.32, fill=center)


def draw():
    rng = random.Random(20261206)
    img = Image.new("RGBA", (S(W), S(H)), (255, 243, 218, 255))
    d = ImageDraw.Draw(img)

    # ---- sky: warm morning gradient -------------------------------------
    vgrad(d, (0, 0, S(W), S(860)), (255, 227, 184), (255, 246, 226))
    vgrad(d, (0, S(700), S(W), S(H)), (233, 242, 210), (214, 232, 190))

    # ---- sun glow, top left ---------------------------------------------
    soft_circle(img, 170, 150, 190, (255, 214, 140, 110), blur=60)
    soft_circle(img, 170, 150, 90, (255, 236, 180, 130), blur=30)

    # ---- soft bokeh -------------------------------------------------------
    for _ in range(14):
        cx = rng.uniform(40, 984)
        cy = rng.uniform(60, 700)
        r = rng.uniform(14, 46)
        col = rng.choice([(255, 255, 255, 42), (255, 220, 160, 40),
                          (255, 200, 200, 36), (210, 235, 190, 40)])
        soft_circle(img, cx, cy, r, col, blur=14)

    # ---- distant bushes ---------------------------------------------------
    soft_circle(img, 120, 800, 150, (150, 195, 120, 90), blur=40)
    soft_circle(img, 920, 790, 170, (150, 195, 120, 90), blur=40)
    soft_circle(img, 512, 830, 190, (165, 205, 130, 80), blur=46)

    # ---- grass: soft horizon, no hard edge --------------------------------
    vgrad(d, (0, S(780), S(W), S(880)), (196, 218, 166), (143, 191, 111))
    vgrad(d, (0, S(880), S(W), S(H)), (143, 191, 111), (93, 148, 72))
    for _ in range(26):
        x = rng.uniform(20, 1004)
        y = rng.uniform(830, 1010)
        h = rng.uniform(16, 42)
        lean = rng.uniform(-14, 14)
        col = rng.choice([(110, 170, 85), (125, 185, 95), (95, 155, 75)])
        thick_line(d, (x, y), (x + lean, y - h), 5, col)
    # little wildflowers in the grass
    for cx, cy, r, petal in [(120, 900, 13, (255, 255, 255)),
                             (905, 880, 12, (255, 214, 224)),
                             (840, 960, 13, (255, 255, 255)),
                             (180, 970, 12, (255, 240, 160)),
                             (700, 985, 11, (255, 214, 224))]:
        petal_flower(d, cx, cy, r, petal, (255, 205, 90))

    # ---- kitten colours ---------------------------------------------------
    FUR = (167, 178, 192)
    FUR_D = (139, 153, 171)
    FUR_L = (205, 214, 223)
    CREAM = (247, 239, 226)
    STRIPE = (125, 139, 157)
    PINK = (239, 154, 164)
    PINK_D = (226, 128, 140)

    # ---- tail: curled visibly around her right side -----------------------
    tail_pts = [(695, 925), (760, 932), (815, 908), (845, 862),
                (846, 812), (822, 776)]
    for i in range(len(tail_pts) - 1):
        thick_line(d, tail_pts[i], tail_pts[i + 1], 44, FUR)
    thick_line(d, tail_pts[2], tail_pts[3], 46, STRIPE)
    thick_line(d, tail_pts[4], tail_pts[5], 46, STRIPE)
    ellipse(d, tail_pts[-1][0], tail_pts[-1][1], 23, 23, fill=FUR_L)

    # ---- body: chubby sitting loaf ----------------------------------------
    ellipse(d, 512, 790, 205, 175, fill=FUR)
    ellipse(d, 512, 800, 175, 150, fill=FUR_L)          # lighter belly
    ellipse(d, 512, 730, 105, 120, fill=CREAM)          # cream chest
    # haunches
    ellipse(d, 350, 900, 78, 62, fill=FUR)
    ellipse(d, 674, 900, 78, 62, fill=FUR)
    # back stripes
    for x, y, ln in [(430, 640, 46), (512, 622, 54), (594, 640, 46)]:
        thick_line(d, (x - ln / 2, y), (x + ln / 2, y - 8), 9, STRIPE)

    # ---- raised arms reaching for the butterfly ---------------------------
    # paws held up in wonder in front of the chest, clear of the face
    thick_line(d, (448, 730), (428, 628), 60, FUR)       # left arm
    thick_line(d, (576, 730), (596, 628), 60, FUR)       # right arm
    # paws (open, reaching up)
    ellipse(d, 424, 606, 50, 42, fill=FUR_L)
    ellipse(d, 600, 606, 50, 42, fill=FUR_L)
    for dx, dy in [(-18, -16), (0, -22), (18, -16)]:    # toe beans
        ellipse(d, 424 + dx, 606 + dy, 9, 11, fill=PINK)
        ellipse(d, 600 + dx, 606 + dy, 9, 11, fill=PINK)
    ellipse(d, 424, 612, 16, 12, fill=PINK_D)
    ellipse(d, 600, 612, 16, 12, fill=PINK_D)

    # ---- head --------------------------------------------------------------
    # ears (slightly tilted outward)
    poly(d, [(392, 330), (420, 195), (505, 305)], fill=FUR)
    poly(d, [(632, 330), (604, 195), (519, 305)], fill=FUR)
    poly(d, [(414, 312), (432, 232), (486, 300)], fill=(243, 184, 192))
    poly(d, [(610, 312), (592, 232), (538, 300)], fill=(243, 184, 192))
    ellipse(d, 512, 425, 158, 152, fill=FUR)
    # forehead stripes
    for x in (470, 512, 554):
        thick_line(d, (x - 12, 300), (x + 12, 322), 9, STRIPE)
    # blush
    soft_circle(img, 415, 495, 30, (244, 150, 160, 70), blur=10)
    soft_circle(img, 609, 495, 30, (244, 150, 160, 70), blur=10)

    # ---- eyes: huge, amber, gazing down-in at the butterfly on her nose ----
    for cx, inward in ((448, 6), (576, -6)):
        px, py = cx + inward, 424   # pupils drift down and inward: cross-eyed
        ellipse(d, cx, 418, 40, 42, fill=(250, 248, 240))       # eye white
        ellipse(d, cx, 416, 37, 39, fill=(217, 147, 46))        # iris
        ellipse(d, px, py, 19, 21, fill=(43, 33, 24))           # pupil
        ellipse(d, px - 8, py - 8, 9, 9, fill=(255, 255, 255))  # sparkle
        ellipse(d, px + 9, py + 8, 4, 4, fill=(255, 255, 255))
        # upper lash line
        d.arc([S(cx - 40), S(376), S(cx + 40), S(456)], 200, 340,
              fill=(90, 80, 75), width=S(5))

    # ---- muzzle, nose, mouth ----------------------------------------------
    ellipse(d, 480, 505, 34, 22, fill=CREAM)
    ellipse(d, 544, 505, 34, 22, fill=CREAM)
    poly(d, [(496, 488), (528, 488), (512, 512)], fill=PINK)    # nose
    ellipse(d, 512, 493, 7, 4, fill=(255, 255, 255, 160))       # nose shine
    # tiny open "o" mouth of wonder
    ellipse(d, 512, 528, 11, 13, outline=(150, 100, 95), width=S(4))
    # whiskers
    for sx in (-1, 1):
        for k, (dy, spread) in enumerate([( -6, 66), (4, 74), (14, 66)]):
            x0 = 512 + sx * 46
            y0 = 500 + dy
            thick_line(d, (x0, y0),
                       (x0 + sx * spread, y0 - 14 + k * 12), 3,
                       (120, 110, 105))

    # ---- butterfly, perched on her nose ------------------------------------
    # small, low, and clear of the eyes: it sits right on the nose tip
    bx, by = 512, 498
    # wings (upper pair big, lower pair small), soft yellow with dark edge
    for wx, wy, wrx, wry in [(bx - 24, by - 18, 23, 17),
                             (bx + 24, by - 18, 23, 17),
                             (bx - 18, by + 12, 15, 11),
                             (bx + 18, by + 12, 15, 11)]:
        ellipse(d, wx, wy, wrx, wry, fill=(255, 210, 62),
                outline=(58, 47, 29), width=S(4))
    ellipse(d, bx - 21, by - 16, 5, 5, fill=(58, 47, 29))
    ellipse(d, bx + 21, by - 16, 5, 5, fill=(58, 47, 29))
    ellipse(d, bx, by, 6, 16, fill=(74, 56, 38))               # body
    thick_line(d, (bx - 3, by - 14), (bx - 10, by - 26), 3, (74, 56, 38))
    thick_line(d, (bx + 3, by - 14), (bx + 10, by - 26), 3, (74, 56, 38))

    # ---- caption pill: her name and the moment ----------------------------
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", S(34))
    except OSError:
        font = ImageFont.load_default()
    label = "Mochi's first butterfly"
    tw = d.textlength(label, font=font) / SS   # textlength is in scaled units
    px0, px1 = 512 - tw / 2 - 26, 512 + tw / 2 + 26
    d.rounded_rectangle([S(px0), S(940), S(px1), S(986)], radius=S(23),
                        fill=(255, 250, 240, 235), outline=(214, 186, 150),
                        width=S(2))
    d.text((S(512 - tw / 2), S(946)), label, font=font, fill=(138, 109, 75))

    # ---- downscale to the gate size and save -------------------------------
    img = img.convert("RGB").resize((W, H), Image.LANCZOS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    img.save(path, format="PNG", optimize=True)
    size = os.path.getsize(path)
    print(f"wrote {path}: {W}x{H}, {size} bytes")
    assert size <= 1_048_576, "image over the 1 MiB gate"
    return path


if __name__ == "__main__":
    draw()
