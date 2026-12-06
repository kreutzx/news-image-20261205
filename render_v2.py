"""Render entry.png v2: one-page newspaper for Saturday 5 December 2026.

Second, expanded edition of the same day's paper: 36 stories (v1 had 30),
30 countries, 6 continents, and a small drawn scene for EVERY story so a
viewer can tell what happened from the pictures as well as the labels.
Every story carries a date chip (5 DEC) and a source tag.

Build tooling only (uses PIL). The grader never runs this file;
main.py copies the committed entry.png byte for byte.
Deterministic: fixed data, fixed system fonts, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (250, 248, 240)
INK = (18, 18, 18)
RED = (178, 24, 24)
BLUE = (20, 55, 120)
GREEN = (0, 105, 65)
BROWN = (120, 70, 0)
GREY = (80, 80, 80)
LIGHT = (233, 229, 215)
WHITE = (255, 255, 255)
SKY = (214, 230, 244)

FD = "/usr/share/fonts/truetype/dejavu/"


def f(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: f("DejaVuSans.ttf", s)
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------------------
# Drawn scenes: each painter draws inside the box (x0, y0, x1, y1).
# Simple flat silhouettes a picture editor can read at a glance.
# ---------------------------------------------------------------------------

def _box(x0, y0, x1, y1, fill=SKY):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=INK, width=1)


def sc_chart_down(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (240, 244, 230))
    bw = (x1 - x0 - 14) // 4
    hs = [0.75, 0.6, 0.42, 0.2]
    for i, hh in enumerate(hs):
        bx = x0 + 5 + i * (bw + 2)
        by = y1 - 4 - int((y1 - y0 - 12) * hh)
        d.rectangle([bx, by, bx + bw, y1 - 4], fill=RED if i == 3 else BLUE)
    d.line([x0 + 4, y0 + 6, x1 - 6, y1 - 12], fill=RED, width=2)
    d.polygon([(x1 - 6, y1 - 12), (x1 - 13, y1 - 13), (x1 - 8, y1 - 6)], fill=RED)


def sc_city_burst(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (70, 74, 96))
    for bx, bh in [(4, 14), (14, 20), (26, 11), (36, 17)]:
        d.rectangle([x0 + bx, y1 - 4 - bh, x0 + bx + 8, y1 - 4], fill=(30, 30, 40))
    cx, cy = x0 + (x1 - x0) // 2, y0 + 9
    for dx, dy in [(0, -6), (5, -4), (6, 2), (3, 6), (-3, 6), (-6, 2), (-5, -4)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=(255, 190, 40), width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 120, 30))


def sc_atom(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (232, 240, 250))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse([cx - 10, cy - 5, cx + 10, cy + 5], outline=BLUE, width=2)
    d.ellipse([cx - 10, cy - 5, cx + 10, cy + 5], outline=BLUE, width=1)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
    for a in range(0, 360, 60):
        import math
        ex = cx + int(13 * math.cos(math.radians(a)))
        ey = cy + int(13 * math.sin(math.radians(a)))
        d.ellipse([ex - 2, ey - 2, ex + 2, ey + 2], fill=BLUE)


def sc_handshake(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (238, 244, 235))
    d.polygon([(x0 + 4, y1 - 5), (x0 + 16, y0 + 8), (x0 + 20, y0 + 10), (x0 + 12, y1 - 5)], fill=BLUE)
    d.polygon([(x1 - 4, y1 - 5), (x1 - 16, y0 + 8), (x1 - 20, y0 + 10), (x1 - 12, y1 - 5)], fill=RED)
    d.ellipse([x0 + 15, y1 - 14, x1 - 15, y1 - 2], fill=(240, 200, 120), outline=INK)


def sc_jet_ship(x0, y0, x1, y1):
    _box(x0, y0, x1, y1)
    d.polygon([(x0 + 6, y0 + 8), (x0 + 20, y0 + 5), (x0 + 26, y0 + 9), (x0 + 12, y0 + 11)], fill=GREY)
    d.line([x0 + 20, y0 + 5, x0 + 24, y0 + 2], fill=GREY, width=2)
    d.rectangle([x0 + 8, y1 - 10, x1 - 8, y1 - 6], fill=INK)
    d.rectangle([x0 + 14, y1 - 14, x0 + 22, y1 - 10], fill=RED)
    d.line([x0 + 3, y1 - 4, x1 - 3, y1 - 4], fill=BLUE, width=2)


def sc_mine(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (244, 238, 224))
    d.polygon([(x0 + 2, y1 - 4), (x0 + 16, y0 + 6), (x0 + 30, y1 - 4)], fill=BROWN)
    d.polygon([(x0 + 20, y1 - 4), (x0 + 32, y0 + 10), (x1 - 2, y1 - 4)], fill=(150, 100, 40))
    d.rectangle([x0 + 12, y1 - 12, x0 + 22, y1 - 6], fill=INK)
    d.line([x0 + 12, y1 - 12, x1 - 6, y1 - 12], fill=GREY, width=1)


def sc_cannon_ship(x0, y0, x1, y1):
    _box(x0, y0, x1, y1)
    d.rectangle([x0 + 4, y1 - 12, x0 + 24, y1 - 7], fill=(90, 90, 90))
    d.rectangle([x0 + 8, y1 - 17, x0 + 15, y1 - 12], fill=RED)
    for i in range(3):
        d.arc([x0 + 22 + i * 3, y0 + 4 + i * 3, x1 - 2, y0 + 16 + i * 3], start=200, end=320, fill=BLUE, width=2)
    d.line([x0 + 3, y1 - 4, x1 - 3, y1 - 4], fill=BLUE, width=2)


def sc_car(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (240, 240, 235))
    d.rectangle([x0 + 6, y1 - 14, x1 - 6, y1 - 8], fill=BLUE)
    d.polygon([(x0 + 12, y1 - 14), (x0 + 18, y1 - 20), (x1 - 14, y1 - 20), (x1 - 8, y1 - 14)], fill=BLUE)
    for wx in (x0 + 12, x1 - 16):
        d.ellipse([wx, y1 - 10, wx + 7, y1 - 3], fill=INK)
    d.ellipse([x0 + 4, y0 + 5, x0 + 10, y0 + 11], fill=GREY)
    d.ellipse([x1 - 12, y0 + 3, x1 - 6, y0 + 9], fill=GREY)


def sc_flags(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (238, 244, 250))
    cols = [(0, 140, 60), (255, 205, 0), (60, 120, 200), (200, 40, 40)]
    for i, c in enumerate(cols):
        fx = x0 + 5 + i * 10
        d.line([fx, y1 - 4, fx, y0 + 5], fill=INK, width=1)
        d.rectangle([fx, y0 + 5, fx + 8, y0 + 11], fill=c)


def sc_doc_x(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (245, 245, 245))
    d.rectangle([x0 + 12, y0 + 3, x1 - 12, y1 - 3], fill=WHITE, outline=INK)
    d.line([x0 + 17, y0 + 8, x1 - 17, y1 - 8], fill=RED, width=3)
    d.line([x0 + 17, y1 - 8, x1 - 17, y0 + 8], fill=RED, width=3)


def sc_ballot(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (240, 235, 245))
    d.rectangle([x0 + 8, y1 - 14, x1 - 8, y1 - 4], fill=GREY)
    d.rectangle([x0 + 12, y1 - 10, x1 - 12, y1 - 8], fill=INK)
    d.rectangle([x0 + 16, y0 + 4, x0 + 26, y1 - 12], fill=WHITE, outline=INK)
    d.line([x0 + 18, y1 - 16, x0 + 24, y1 - 16], fill=RED, width=2)


def sc_coin_slash(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (250, 244, 220))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(240, 200, 60), outline=BROWN, width=2)
    d.text((cx, cy), "$", font=SANS_B(13), fill=BROWN, anchor="mm")
    d.line([x0 + 5, y1 - 5, x1 - 5, y0 + 5], fill=RED, width=3)


def sc_gavel(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (244, 238, 228))
    d.line([x0 + 10, y1 - 8, x1 - 12, y0 + 8], fill=BROWN, width=4)
    d.rectangle([x1 - 20, y0 + 3, x1 - 6, y0 + 10], fill=BROWN)
    d.rectangle([x0 + 6, y1 - 6, x0 + 24, y1 - 3], fill=INK)


def sc_letter(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (238, 244, 238))
    d.rectangle([x0 + 7, y0 + 7, x1 - 7, y1 - 7], fill=WHITE, outline=INK)
    d.line([x0 + 7, y0 + 7, (x0 + x1) // 2, y0 + 16], fill=INK)
    d.line([x1 - 7, y0 + 7, (x0 + x1) // 2, y0 + 16], fill=INK)
    d.ellipse([x1 - 15, y0 + 3, x1 - 7, y0 + 11], fill=RED)


def sc_bank_arrow(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (232, 246, 236))
    d.polygon([(x0 + 4, y0 + 9), (x1 - 4, y0 + 9), ((x0 + x1) // 2, y0 + 3)], fill=GREEN)
    d.rectangle([x0 + 6, y1 - 6, x1 - 6, y1 - 3], fill=GREEN)
    d.line([x0 + 8, y1 - 10, x0 + 16, y0 + 14], fill=RED, width=2)
    d.line([x0 + 16, y0 + 14, x1 - 10, y0 + 16], fill=RED, width=2)
    d.polygon([(x1 - 10, y0 + 16), (x1 - 16, y0 + 17), (x1 - 12, y0 + 11)], fill=RED)


def sc_chip(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (235, 238, 245))
    d.rectangle([x0 + 13, y0 + 6, x1 - 13, y1 - 6], fill=INK)
    d.rectangle([x0 + 18, y0 + 10, x1 - 18, y1 - 10], outline=(255, 220, 60), width=2)
    for i in range(3):
        px = x0 + 8 + i * 4
        d.line([x0 + 13 - 5, y0 + 8 + i * 6, x0 + 13, y0 + 8 + i * 6], fill=INK, width=2)
        d.line([x1 - 13, y0 + 8 + i * 6, x1 - 13 + 5, y0 + 8 + i * 6], fill=INK, width=2)


def sc_columns(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (240, 242, 248))
    d.polygon([(x0 + 4, y0 + 9), (x1 - 4, y0 + 9), ((x0 + x1) // 2, y0 + 3)], fill=BLUE)
    for i in range(4):
        cx = x0 + 8 + i * 9
        d.rectangle([cx, y0 + 11, cx + 4, y1 - 7], fill=BLUE)
    d.rectangle([x0 + 5, y1 - 6, x1 - 5, y1 - 3], fill=BLUE)


def sc_globe(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (230, 242, 250))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    r = min(x1 - x0, y1 - y0) // 2 - 3
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 190, 240), outline=BLUE)
    d.polygon([(cx - 7, cy - 5), (cx - 2, cy - 8), (cx - 1, cy - 3), (cx - 5, cy - 1)], fill=GREEN)
    d.polygon([(cx + 2, cy + 2), (cx + 8, cy + 1), (cx + 7, cy + 6), (cx + 3, cy + 6)], fill=GREEN)


def sc_cart(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (250, 242, 230))
    d.polygon([(x0 + 8, y0 + 7), (x1 - 8, y0 + 7), (x1 - 11, y1 - 10), (x0 + 11, y1 - 10)], outline=INK, width=2)
    d.line([x0 + 5, y0 + 7, x0 + 8, y0 + 7], fill=INK, width=2)
    for wx in (x0 + 13, x1 - 17):
        d.ellipse([wx, y1 - 8, wx + 5, y1 - 3], fill=INK)
    d.rectangle([x0 + 15, y0 + 10, x0 + 24, y1 - 13], fill=(255, 150, 30))


def sc_ship(x0, y0, x1, y1):
    _box(x0, y0, x1, y1)
    d.polygon([(x0 + 4, y1 - 9), (x1 - 4, y1 - 9), (x1 - 9, y1 - 4), (x0 + 8, y1 - 4)], fill=RED)
    for i, c in enumerate([(60, 120, 200), (240, 160, 40), (0, 140, 80)]):
        d.rectangle([x0 + 9 + i * 10, y1 - 16, x0 + 17 + i * 10, y1 - 10], fill=c)
    d.line([x0 + 3, y1 - 3, x1 - 3, y1 - 3], fill=BLUE, width=2)


def sc_robot(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (238, 236, 248))
    cx = (x0 + x1) // 2
    d.rectangle([cx - 9, y0 + 8, cx + 9, y1 - 6], fill=(120, 120, 140), outline=INK)
    d.ellipse([cx - 6, y0 + 12, cx - 2, y0 + 16], fill=(255, 220, 60))
    d.ellipse([cx + 2, y0 + 12, cx + 6, y0 + 16], fill=(255, 220, 60))
    d.line([cx, y0 + 8, cx, y0 + 4], fill=INK, width=2)
    d.ellipse([cx - 2, y0 + 2, cx + 2, y0 + 5], fill=RED)


def sc_dome(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (240, 244, 250))
    cx = (x0 + x1) // 2
    d.pieslice([cx - 11, y0 + 4, cx + 11, y0 + 24], start=180, end=0, fill=BLUE)
    d.rectangle([x0 + 6, y1 - 8, x1 - 6, y1 - 4], fill=BLUE)
    for i in range(4):
        px = x0 + 10 + i * 8
        d.rectangle([px, y1 - 13, px + 3, y1 - 8], fill=BLUE)
    d.line([cx, y0 + 3, cx, y0 + 1], fill=INK, width=2)


def sc_lock(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (248, 238, 238))
    cx = (x0 + x1) // 2
    d.arc([cx - 7, y0 + 3, cx + 7, y0 + 17], start=180, end=0, fill=INK, width=3)
    d.rectangle([cx - 10, y0 + 11, cx + 10, y1 - 4], fill=RED)
    d.ellipse([cx - 2, y0 + 15, cx + 2, y0 + 19], fill=WHITE)
    d.line([cx, y0 + 18, cx, y1 - 7], fill=WHITE, width=2)


def sc_code(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (30, 34, 44))
    d.text((x0 + 6, y0 + 5), "</>", font=SANS_B(15), fill=(120, 230, 140))
    d.line([x1 - 12, y0 + 6, x1 - 6, y1 - 6], fill=RED, width=3)


def sc_phone(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (240, 246, 240))
    cx = (x0 + x1) // 2
    d.rectangle([cx - 7, y0 + 3, cx + 7, y1 - 3], fill=INK)
    d.rectangle([cx - 5, y0 + 6, cx + 5, y1 - 7], fill=(170, 220, 250))
    d.text((cx, y1 - 12), "$", font=SANS_B(10), fill=RED, anchor="ma")


def sc_storm(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (90, 100, 120))
    d.ellipse([x0 + 6, y0 + 4, x0 + 26, y0 + 14], fill=(200, 205, 215))
    d.ellipse([x0 + 16, y0 + 2, x1 - 6, y0 + 13], fill=(215, 220, 228))
    d.polygon([(x0 + 22, y0 + 12), (x0 + 16, y1 - 4), (x0 + 23, y1 - 4), (x0 + 20, y1 - 11), (x0 + 27, y1 - 11)], fill=(255, 210, 40))


def sc_tent_rain(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (120, 140, 165))
    d.polygon([(x0 + 6, y1 - 5), ((x0 + x1) // 2, y0 + 10), (x1 - 6, y1 - 5)], fill=(230, 160, 60), outline=INK)
    for i in range(4):
        rx = x0 + 7 + i * 9
        d.line([rx, y0 + 2, rx - 2, y0 + 7], fill=(170, 210, 250), width=2)


def sc_house_water(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (235, 242, 248))
    d.rectangle([x0 + 12, y0 + 10, x1 - 12, y1 - 8], fill=(240, 200, 120), outline=INK)
    d.polygon([(x0 + 9, y0 + 11), ((x0 + x1) // 2, y0 + 3), (x1 - 9, y0 + 11)], fill=RED)
    d.rectangle([x0 + 2, y1 - 8, x1 - 2, y1 - 2], fill=(90, 160, 220))
    d.arc([x0 + 6, y1 - 12, x0 + 18, y1 - 4], start=0, end=180, fill=BLUE, width=2)
    d.arc([x0 + 22, y1 - 12, x0 + 34, y1 - 4], start=0, end=180, fill=BLUE, width=2)


def sc_rain(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (110, 130, 155))
    d.ellipse([x0 + 5, y0 + 3, x0 + 27, y0 + 13], fill=(190, 198, 210))
    d.ellipse([x0 + 17, y0 + 1, x1 - 5, y0 + 12], fill=(205, 212, 222))
    for i in range(5):
        rx = x0 + 7 + i * 8
        d.line([rx, y0 + 15, rx - 3, y1 - 3], fill=(140, 200, 250), width=2)


def sc_river(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (238, 244, 240))
    d.rectangle([x0 + 5, y0 + 6, x0 + 15, y1 - 10], fill=(240, 200, 120), outline=INK)
    d.polygon([(x0 + 3, y0 + 7), (x0 + 10, y0 + 2), (x0 + 17, y0 + 7)], fill=RED)
    d.rectangle([x0 + 2, y1 - 10, x1 - 2, y1 - 2], fill=(90, 160, 220))
    d.rectangle([x0 + 24, y0 + 9, x0 + 34, y1 - 10], fill=(200, 220, 240), outline=INK)
    d.polygon([(x0 + 22, y0 + 10), (x0 + 29, y0 + 4), (x0 + 36, y0 + 10)], fill=BROWN)


def sc_flame(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (70, 80, 70))
    cx = (x0 + x1) // 2
    d.polygon([(cx, y0 + 2), (cx + 8, y1 - 8), (cx + 4, y1 - 3), (cx - 4, y1 - 3), (cx - 8, y1 - 8)], fill=(255, 120, 30))
    d.polygon([(cx, y0 + 10), (cx + 4, y1 - 6), (cx - 4, y1 - 6)], fill=(255, 200, 60))
    d.rectangle([x0 + 3, y1 - 4, x1 - 3, y1 - 2], fill=(40, 40, 40))


def sc_f1(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (245, 240, 235))
    d.polygon([(x0 + 4, y1 - 9), (x0 + 16, y1 - 12), (x1 - 10, y1 - 12), (x1 - 4, y1 - 9)], fill=RED)
    d.rectangle([x0 + 18, y1 - 17, x0 + 28, y1 - 12], fill=INK)
    d.line([x1 - 10, y1 - 18, x1 - 10, y1 - 11], fill=INK, width=2)
    d.rectangle([x1 - 16, y1 - 19, x1 - 4, y1 - 17], fill=INK)
    for wx in (x0 + 8, x1 - 14):
        d.ellipse([wx, y1 - 10, wx + 8, y1 - 2], fill=INK)


def sc_knight(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (245, 242, 235))
    for r in range(2):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x0 + 3 + c * 10, y1 - 9 + r * 4, x0 + 13 + c * 10, y1 - 5 + r * 4], fill=(200, 190, 170))
    d.polygon([(x0 + 16, y1 - 8), (x0 + 16, y0 + 10), (x0 + 22, y0 + 6), (x0 + 28, y0 + 12),
               (x0 + 24, y0 + 14), (x0 + 28, y1 - 8)], fill=INK)
    d.ellipse([x0 + 22, y0 + 8, x0 + 25, y0 + 11], fill=WHITE)


def sc_cheetah(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (250, 240, 210))
    d.ellipse([x0 + 8, y0 + 10, x1 - 12, y0 + 20], fill=(240, 180, 80))
    d.ellipse([x1 - 16, y0 + 6, x1 - 5, y0 + 15], fill=(240, 180, 80))
    for sx, sy in [(14, 12), (22, 15), (30, 12)]:
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 3, y0 + sy + 3], fill=(90, 60, 20))
    for lx in (x0 + 12, x0 + 20, x1 - 18, x1 - 12):
        d.line([lx, y0 + 19, lx, y1 - 3], fill=(200, 140, 50), width=3)
    d.line([x0 + 8, y0 + 12, x0 + 3, y0 + 7], fill=(200, 140, 50), width=2)


def sc_rugby(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (225, 242, 225))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse([cx - 12, cy - 6, cx + 12, cy + 6], fill=(150, 90, 40), outline=INK)
    d.line([cx - 3, cy, cx + 3, cy], fill=WHITE, width=2)
    d.line([x0 + 4, y1 - 4, x1 - 4, y1 - 4], fill=GREEN, width=2)


def sc_basketball(x0, y0, x1, y1):
    _box(x0, y0, x1, y1, (240, 244, 250))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 2
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(240, 130, 40), outline=INK)
    d.line([cx - 9, cy, cx + 9, cy], fill=INK)
    d.line([cx, cy - 9, cx, cy + 9], fill=INK)
    d.rectangle([x0 + 6, y0 + 2, x0 + 16, y0 + 6], outline=RED, width=2)


SCENES = {
    "chart_down": sc_chart_down, "city_burst": sc_city_burst, "atom": sc_atom,
    "handshake": sc_handshake, "jet_ship": sc_jet_ship, "mine": sc_mine,
    "cannon_ship": sc_cannon_ship, "car": sc_car, "flags": sc_flags,
    "doc_x": sc_doc_x, "ballot": sc_ballot, "coin_slash": sc_coin_slash,
    "gavel": sc_gavel, "letter": sc_letter, "bank_arrow": sc_bank_arrow,
    "chip": sc_chip, "columns": sc_columns, "globe": sc_globe, "cart": sc_cart,
    "ship": sc_ship, "robot": sc_robot, "dome": sc_dome, "lock": sc_lock,
    "code": sc_code, "phone": sc_phone, "storm": sc_storm,
    "tent_rain": sc_tent_rain, "house_water": sc_house_water, "rain": sc_rain,
    "river": sc_river, "flame": sc_flame, "f1": sc_f1, "knight": sc_knight,
    "cheetah": sc_cheetah, "rugby": sc_rugby, "basketball": sc_basketball,
}

# ---- Masthead -------------------------------------------------------------
d.rectangle([0, 0, W, 64], fill=INK)
d.text((W // 2, 6), "THE WORLD TODAY", font=SERIF_B(38), fill=WHITE, anchor="ma")
d.text((W // 2, 50), "All the day's news on one page  -  36 stories  -  30 countries  -  6 continents  -  every story dated, sourced & pictured",
       font=SANS(11), fill=(215, 215, 215), anchor="ma")
d.rectangle([0, 64, W, 98], fill=RED)
d.text((W // 2, 69), "SATURDAY, 5 DECEMBER 2026", font=SANS_B(24), fill=WHITE, anchor="ma")

# ---- Heroes (2) ------------------------------------------------------------
HEROES = [
    ("US LOSES 6,000 JOBS IN NOVEMBER",
     "Payrolls fell vs +90,000 expected; jobless rate 4.0%.",
     "CBS / BLS", "chart_down"),
    ("KYIV STRIKES KILL 25, EMBASSY HIT",
     "Russian airstrikes kill 25; German embassy damaged.",
     "Jagran Josh", "city_burst"),
]
hx = [14, 518]
for i, (head, summ, src, scene) in enumerate(HEROES):
    x0 = hx[i]
    d.rectangle([x0, 104, x0 + 492, 190], fill=WHITE, outline=INK, width=2)
    d.rectangle([x0, 104, x0 + 492, 128], fill=BLUE if i == 0 else RED)
    d.text((x0 + 10, 109), "LEAD " + str(i + 1) + " - 5 DEC", font=SANS_B(13), fill=WHITE)
    d.text((x0 + 470, 109), src, font=SANS_B(11), fill=(255, 220, 60), anchor="ra")
    SCENES[scene](x0 + 10, 134, x0 + 104, 182)
    y = 134
    for ln in textwrap.wrap(head, width=30):
        d.text((x0 + 114, y), ln, font=SERIF_B(16), fill=INK)
        y += 20
    for ln in textwrap.wrap(summ, width=62):
        d.text((x0 + 114, y + 2), ln, font=SANS(11), fill=GREY)
        y += 14

# ---- Markets strip ---------------------------------------------------------
d.rectangle([14, 196, W - 14, 224], fill=(30, 60, 35))
d.text((22, 203), "MARKETS (Fri 4 Dec close):", font=SANS_B(12), fill=(255, 220, 60))
d.text((232, 204),
       "S&P 7,297 -1.5%  Nasdaq 24,187 -2.4%  Dow 50,761 -0.8%  Gold $3,807 +1%  WTI $83.12  BTC ~$48.4k -8.2%  VIX 21.7",
       font=SANS_B(11), fill=WHITE)

# ---- Sections ---------------------------------------------------------------
# Each story: (headline, one-line summary, source tag, scene key)
SECTIONS_LEFT = [
    ("WORLD", BLUE, [
        ("Sarov nuclear centre fire kills 5", "Blaze at Russia's largest nuclear research site; no radiation risk.", "Jagran", "atom"),
        ("US envoys to Moscow, then Dublin", "Kushner & Witkoff meet Putin, then Zelensky; Abu Dhabi talks wrap.", "Nexus/ANSA", "handshake"),
        ("US F-16 pilot rescued off Hormuz", "Jet down near the strait; pilot saved by US drone boat.", "BBC/CBS", "jet_ship"),
        ("Hostages taken at Balochistan mine", "Insurgents hit Pakistan mining project; rescue operation under way.", "NYT", "mine"),
        ("China water-cannons Philippine ship", "Coast guard blasts vessel in South China Sea; Manila protests.", "SCMP/sumi", "cannon_ship"),
        ("Stones, bottles hit Machado convoy", "Venezuela opposition leader's convoy attacked; no injuries.", "G1 Mundo", "car"),
    ]),
    ("ECONOMY", GREEN, [
        ("RBI hikes repo rate 50bp to 6.00%", "Malhotra: 'calibrated tightening'; FY27 GDP forecast up to 7.5%.", "RBI/Upstox", "bank_arrow"),
        ("TSMC adds $100bn in Arizona", "Extra spend lifts planned US chip investment to $365bn.", "SuMarket", "chip"),
        ("Lagarde elected to head the WEF", "ECB chief voted in unanimously as World Economic Forum president.", "SuMarket", "columns"),
        ("OECD sees 3.2% world growth", "2027-28 seen at 3.3%; AI crash & Mid-East war are the big risks.", "OECD", "globe"),
        ("Walmart picks Bhagat for Flipkart", "Ex-BlackRock exec becomes CEO & chairman from Feb 2027.", "Jagran", "cart"),
        ("Maersk restores full Suez runs", "Carrier returns to the canal route; boost for Egypt's revenues.", "FNA", "ship"),
    ]),
    ("SPORT & CULTURE", BROWN, [
        ("F1 finale: Abu Dhabi qualifying", "Champion Antonelli 427pts; Norris fastest in Friday practice.", "BBC Sport", "f1"),
        ("Gukesh battles draw in Game 7", "Champion vs Sindarov at the World Chess Championship.", "Jagran", "knight"),
        ("Cheetah's 4 cubs born at Kuno", "Botswana-born mother; India's cheetah count rises to 66.", "Jagran", "cheetah"),
        ("Black Ferns stun Australia 32-12", "Miller stars as NZ rout rivals in Cape Town Sevens pool play.", "RugbyPass", "rugby"),
        ("Australia win U15 Oceania Cup", "85-65 over hosts New Zealand in Auckland; 4th straight title.", "FIBA", "basketball"),
    ]),
]
SECTIONS_RIGHT = [
    ("POLITICS", RED, [
        ("Mercosur splits over solo deals", "Lula: Brazil will negotiate alone; Milei takes bloc presidency.", "AP/Reuters", "flags"),
        ("Trump rejects an Iran deal", "Blames opponents for midterm loss; GOP loses Congress majority.", "Nexus", "doc_x"),
        ("India passes women's quota bills", "Rajya Sabha votes 177 for 33% reservation & delimitation.", "Jagran", "ballot"),
        ("Syria won't repay Assad-era debts", "Damascus rules out old debts owed to Russia and Iran.", "Jagran", "coin_slash"),
        ("Joshua Wong appeals 10-yr term", "Hong Kong activist challenges sentence in closely watched case.", "Jagran", "gavel"),
        ("Nigeria, Kenya invited to G20", "Only African guests for Miami summit; South Africa left off list.", "BusInsider", "letter"),
    ]),
    ("SCIENCE & TECH", (90, 40, 130), [
        ("OpenAI miss hits AI shares", "Revenue ~20% under target in report; chip index fell 6.40%.", "WSJ", "robot"),
        ("House releases Huang transcript", "Lawmakers 'not satisfied' after questioning Nvidia's CEO.", "CBS", "dome"),
        ("AI breaches blamed on China link", "Artex framework tied to CIA, FBI, USDA hacks - report.", "Fox News", "lock"),
        ("DeepSeek curbs open-source AI", "Chinese lab sets limits as global AI risk fears grow.", "Haruda", "code"),
        ("Sri Lanka arrests 120 in scam raids", "Police swoop on Chinese-backed online scam centres.", "sumi wire", "phone"),
    ]),
    ("CLIMATE & WEATHER", (0, 110, 130), [
        ("FAA ground stop, storms batter US", "Telecom failure at 22 centres; 800,000+ homes lose power.", "Nexus", "storm"),
        ("Winter rain floods Gaza camps", "Heavy rain deepens misery for displaced families in the Strip.", "Jagran", "tent_rain"),
        ("2,700 still displaced in Nepal", "Three months after floods, cold sets in for the displaced.", "UN IOM", "house_water"),
        ("Heavy rain warning, south India", "IMD: downpours for Tamil Nadu, Puducherry & Karaikal.", "IMD", "rain"),
        ("Paraguay River floods homes", "Rising waters swamp low-lying districts of Asuncion.", "WorldLens", "river"),
        ("Wildfire smoke blankets Bogota", "Fire on the city edge sends smoke over Colombia's capital.", "Rio Times", "flame"),
    ]),
]

THUMB_W, THUMB_H = 46, 30


def draw_section(x0, y0, width, name, color, stories):
    d.rectangle([x0, y0, x0 + width, y0 + 22], fill=color)
    d.text((x0 + 9, y0 + 4), name, font=SANS_B(13), fill=WHITE)
    d.text((x0 + width - 9, y0 + 5), str(len(stories)) + " stories", font=SANS(10),
           fill=(235, 235, 235), anchor="ra")
    y = y0 + 27
    for head, summ, src, scene in stories:
        SCENES[scene](x0 + 2, y, x0 + 2 + THUMB_W, y + THUMB_H)
        tx = x0 + 2 + THUMB_W + 8
        d.text((tx, y), head, font=SANS_B(12), fill=INK)
        hw = d.textlength(head, font=SANS_B(12))
        d.text((tx + 5 + hw, y + 1), "(5 DEC - " + src + ")", font=SANS(9), fill=RED)
        ly = y + 14
        for ln in textwrap.wrap(summ, width=76):
            d.text((tx, ly), ln, font=SANS(9), fill=GREY)
            ly += 11
        y = max(y + THUMB_H, ly) + 4
        d.line([x0 + 2, y - 3, x0 + width - 2, y - 3], fill=(208, 203, 188), width=1)
    return y


y = 232
for name, color, stories in SECTIONS_LEFT:
    y = draw_section(14, y, 492, name, color, stories) + 6
y2 = 232
for name, color, stories in SECTIONS_RIGHT:
    y2 = draw_section(518, y2, 492, name, color, stories) + 6

# ---- By the numbers box ------------------------------------------------------
by = max(y, y2) + 2
assert by + 86 <= H, f"layout overflow: footer starts at {by}"
d.rectangle([14, by, W - 14, by + 46], fill=LIGHT, outline=INK, width=1)
d.text((24, by + 5), "BY THE NUMBERS:", font=SANS_B(12), fill=INK)
d.text((24, by + 23),
       "-6,000 US jobs  -  25 dead in Kyiv  -  50bp RBI hike  -  $100bn TSMC  -  $2.8bn UN Horn of Africa appeal (UN)  -  120 scam arrests  -  32-12 Black Ferns  -  66 cheetahs",
       font=SANS(10), fill=INK)
d.text((24, by + 35), "LATE WIRE: UN seeks $2.8bn for hunger in the Horn of Africa (UN)  -  Sensex & Nifty +0.3% after RBI hike (Jagran)  -  World Soil Day, 5 Dec",
       font=SANS(10), fill=GREY)

# ---- Timeline strip ----------------------------------------------------------
ty = by + 52
d.rectangle([14, ty, W - 14, ty + 30], fill=INK)
d.text((22, ty + 7), "TIMELINE (UTC):", font=SANS_B(11), fill=(255, 220, 60))
d.text((168, ty + 7),
       "Kyiv strikes - Sarov fire - Abu Dhabi talks end - US jobs -6k - RBI +50bp - Mercosur split - F1 qualifying",
       font=SANS(11), fill=WHITE)
d.text((14, ty + 36),
       "Sources: CBS, BLS, BBC, AP, Reuters, Nexus Europa, ANSA, DW, NYT, WSJ, OECD, RBI, UN IOM, IMD, G1, FIBA, RugbyPass, Jagran Josh. Compiled Sat 5 Dec 2026.",
       font=SANS(9), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size, "sections end:", y, y2, "footer:", by)
