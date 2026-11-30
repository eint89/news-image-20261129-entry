# Renderer for the news-image-20261129 entry — "THE WORLD IN ONE DAY — NIGHT EDITION".
#
# Draws entry.png (1024x1024) with PIL only: no photos, no network, fixed data
# from data.py, so every run produces byte-identical output.
# Theme: NIGHT EDITION — deep charcoal-indigo page, warm amber accents,
# off-white text, lighter panel cards with amber hairlines, status chips
# re-tuned for dark backgrounds, key numbers in bold amber.

import os
from PIL import Image, ImageDraw, ImageFont

import data

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W = H = 1024

# ---- NIGHT EDITION palette ----
BG = (16, 19, 31)          # #10131f page background
BG2 = (20, 24, 40)         # #141828 strip background
CARD = (27, 32, 54)        # panel card, lighter than the page
CARD2 = (32, 38, 63)       # hero / raised card
AMBER = (240, 180, 41)     # #f0b429 primary accent
AMBER_DIM = (176, 132, 38)
TEXT = (242, 234, 216)     # #f2ead8 body text
MUTED = (183, 186, 205)    # secondary text — light enough on dark
FAINT = (126, 132, 158)    # map land dots
HAIR = (120, 96, 32)       # amber hairline, softened
RED = (229, 83, 75)
CHIP_COLORS = {
    "OFFICIAL": (38, 166, 154),    # teal
    "CONFIRMED": (66, 135, 245),   # blue
    "REPORTED": (156, 176, 66),    # olive
    "CLAIM": (229, 83, 75),        # red
    "ELECTION DAY": (240, 180, 41),
}

FD = "/usr/share/fonts/truetype"
def font(kind, size):
    paths = {
        ("sans", False, False): f"{FD}/liberation/LiberationSans-Regular.ttf",
        ("sans", True, False): f"{FD}/liberation/LiberationSans-Bold.ttf",
        ("sans", False, True): f"{FD}/liberation/LiberationSans-Italic.ttf",
        ("serif", True, False): f"{FD}/liberation/LiberationSerif-Bold.ttf",
        ("serif", False, True): f"{FD}/liberation/LiberationSerif-Italic.ttf",
        ("serif", False, False): f"{FD}/liberation/LiberationSerif-Regular.ttf",
    }
    return ImageFont.truetype(paths[(kind[0], kind[1], kind[2])], size)

def S(size):  return font(("sans", False, False), size)
def SB(size): return font(("sans", True, False), size)
def SI(size): return font(("sans", False, True), size)
def FB(size): return font(("serif", True, False), size)
def FI(size): return font(("serif", False, True), size)

_img = Image.new("RGB", (8, 8))
_d = ImageDraw.Draw(_img)
def tw(fnt, s):
    return _d.textlength(s, font=fnt)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(fnt, t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines

def rich_tokens(text):
    parts = text.split("**")
    return [(p, i % 2 == 1) for i, p in enumerate(parts) if p != ""]

def wrap_rich(text, fnt, fntb, maxw):
    words = []
    for seg, bold in rich_tokens(text):
        for w_ in seg.split():
            words.append((w_, bold))
    lines, cur, curw = [], [], 0.0
    space = tw(fnt, " ")
    for w_, bold in words:
        ww = tw(fntb if bold else fnt, w_)
        add = ww if not cur else ww + space
        if cur and curw + add > maxw:
            lines.append(cur); cur, curw = [(w_, bold)], ww
        else:
            cur.append((w_, bold)); curw += add
    if cur:
        lines.append(cur)
    return lines

def draw_rich(d, x, y, text, fnt, fntb, maxw, lh, color=TEXT, bold_color=AMBER, max_lines=None):
    lines = wrap_rich(text, fnt, fntb, maxw)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
    space = tw(fnt, " ")
    for i, line in enumerate(lines):
        cx = x
        for w_, bold in line:
            d.text((cx, y + i * lh), w_, font=fntb if bold else fnt,
                   fill=bold_color if bold else color)
            cx += tw(fntb if bold else fnt, w_) + space
    return y + len(lines) * lh

def draw_text(d, x, y, text, fnt, maxw, lh, color=TEXT, max_lines=None, align="left"):
    lines = wrap(text, fnt, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        lx = x if align == "left" else x + (maxw - tw(fnt, ln)) / 2
        d.text((lx, y + i * lh), ln, font=fnt, fill=color)
    return y + len(lines) * lh

# ---------------- drawn scenes (all art drawn in code) ----------------

def sc_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 26, 48))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(52, 40, 20))
    bx, bw = x + w * 0.30, w * 0.40
    d.rectangle([bx, y + 14, bx + bw, y + h - 10], fill=(64, 58, 92))
    d.polygon([(bx - 8, y + 14), (bx + bw + 8, y + 14), (bx + bw / 2, y + 3)], fill=AMBER)
    for i in range(4):
        cx = bx + 8 + i * (bw - 14) / 3
        d.rectangle([cx, y + 20, cx + 4, y + h - 16], fill=(140, 132, 178))
    d.rectangle([bx, y + h - 16, bx + bw, y + h - 10], fill=(140, 132, 178))
    fx = x + w * 0.06
    d.rectangle([fx, y + 8, fx + 3, y + h - 12], fill=(200, 200, 210))
    fh = (h - 22) / 3
    d.rectangle([fx + 3, y + 8, fx + 34, y + 8 + fh], fill=(198, 52, 44))
    d.rectangle([fx + 3, y + 8 + fh, fx + 34, y + 8 + 2 * fh], fill=(250, 196, 0))
    d.rectangle([fx + 3, y + 8 + 2 * fh, fx + 34, y + 8 + 3 * fh], fill=(198, 52, 44))
    gx = x + w * 0.80
    d.rectangle([gx, y + h - 26, gx + 44, y + h - 10], fill=(230, 225, 215))
    d.polygon([(gx + 4, y + h - 26), (gx + 40, y + h - 26), (gx + 22, y + h - 34)], fill=AMBER)
    d.rectangle([gx + 18, y + h - 22, gx + 26, y + h - 18], fill=(30, 30, 40))
    for vx, col in [(0.70, (90, 160, 240)), (0.745, (235, 120, 90))]:
        px = x + w * vx
        d.ellipse([px - 4, y + h - 34, px + 4, y + h - 26], fill=(232, 200, 170))
        d.rectangle([px - 5, y + h - 26, px + 5, y + h - 10], fill=col)
        d.rectangle([px + 3, y + h - 24, px + 10, y + h - 19], fill=(240, 238, 230))

def sc_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 16, 34))
    for i, (sx, sy) in enumerate([(0.1, 0.2), (0.3, 0.1), (0.55, 0.25), (0.8, 0.12), (0.92, 0.3)]):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(220, 220, 240))
    base = y + h - 4
    for i, bh in enumerate([0.45, 0.62, 0.38, 0.55, 0.42]):
        bx = x + 6 + i * (w - 12) / 5
        d.rectangle([bx, base - h * bh, bx + (w - 12) / 5 - 5, base], fill=(58, 64, 100))
        d.rectangle([bx + 3, base - h * bh + 4, bx + 7, base - h * bh + 8], fill=AMBER)
        d.rectangle([bx + 10, base - h * bh + 12, bx + 14, base - h * bh + 16], fill=(240, 210, 120))
    ex, ey = x + w * 0.66, y + h * 0.30
    for a in range(0, 360, 45):
        import math
        d.line([ex, ey, ex + 13 * math.cos(math.radians(a)), ey + 13 * math.sin(math.radians(a))], fill=(255, 120, 60), width=2)
    d.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=(255, 170, 60))
    mx = x + w * 0.06
    d.rectangle([mx, base - 16, mx + 13, base - 3], outline=(80, 200, 120), width=2)
    d.text((mx + 3, base - 15), "M", font=SB(10), fill=(80, 200, 120))

def sc_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 34, 54))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(20, 62, 92))
    for i in range(5):
        wy = y + h * 0.68 + i * 3
        d.arc([x + 6 + i * 7, wy, x + 22 + i * 7, wy + 5], 0, 180, fill=(110, 180, 220))
    hx, hy = x + w * 0.52, y + h * 0.52
    d.polygon([(hx, hy), (hx + 52, hy), (hx + 44, hy + 9), (hx + 8, hy + 9)], fill=(200, 70, 50))
    d.rectangle([hx + 10, hy - 9, hx + 34, hy], fill=(225, 225, 230))
    d.rectangle([hx + 18, hy - 16, hx + 27, hy - 9], fill=(225, 225, 230))
    d.ellipse([hx + 12, hy - 34, hx + 38, hy - 20], outline=(120, 220, 255), width=1)
    d.ellipse([hx + 17, hy - 30, hx + 33, hy - 24], outline=(120, 220, 255), width=1)
    gx, gy = x + w * 0.10, y + h * 0.56
    d.polygon([(gx, gy), (gx + 38, gy), (gx + 31, gy + 7), (gx + 6, gy + 7)], fill=(235, 235, 240))
    d.rectangle([gx + 8, gy - 7, gx + 24, gy], fill=(60, 110, 190))

def sc_bus(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 30))
    d.polygon([(x, y + h), (x + w * 0.45, y + h * 0.35), (x + w * 0.55, y + h), ], fill=(52, 56, 48))
    d.polygon([(x + w, y + h), (x + w * 0.62, y + h * 0.30), (x + w * 0.55, y + h)], fill=(44, 48, 42))
    bx, by = x + w * 0.36, y + h * 0.52
    d.rectangle([bx, by, bx + 52, by + 17], fill=(238, 170, 40))
    for i in range(4):
        d.rectangle([bx + 5 + i * 12, by + 3, bx + 13 + i * 12, by + 9], fill=(40, 50, 70))
    d.ellipse([bx + 7, by + 15, bx + 15, by + 23], fill=(20, 20, 24))
    d.ellipse([bx + 38, by + 15, bx + 46, by + 23], fill=(20, 20, 24))
    d.line([bx - 12, by + 24, bx + 64, by + 24], fill=(150, 60, 50), width=2)
    cx, cy = x + w * 0.82, y + h * 0.30
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(235, 235, 240))
    d.rectangle([cx - 2, cy - 6, cx + 2, cy + 6], fill=(210, 50, 45))
    d.rectangle([cx - 6, cy - 2, cx + 6, cy + 2], fill=(210, 50, 45))

def sc_nz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 30, 44))
    cx, base = x + w * 0.34, y + h - 5
    for i, lw in enumerate([46, 38, 29, 20, 12]):
        ly = base - 8 - i * 7
        d.rectangle([cx - lw / 2, ly, cx + lw / 2, ly + 6], fill=(196, 164, 92))
    d.rectangle([cx - 26, base - 6, cx + 26, base], fill=(120, 100, 60))
    for px, col in [(0.68, (90, 160, 240)), (0.80, (240, 180, 41))]:
        hx = x + w * px
        d.ellipse([hx - 5, y + h * 0.34, hx + 5, y + h * 0.34 + 10], fill=(232, 200, 170))
        d.rectangle([hx - 6, y + h * 0.34 + 10, hx + 6, y + h - 8], fill=col)
    d.line([x + w * 0.68 + 6, y + h * 0.55, x + w * 0.80 - 6, y + h * 0.55], fill=TEXT, width=2)

def sc_cyber(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 40))
    d.rectangle([x + 8, y + 6, x + 40, y + h - 6], fill=(44, 52, 84))
    for r in range(3):
        for c in range(2):
            d.rectangle([x + 13 + c * 12, y + 11 + r * 11, x + 20 + c * 12, y + 17 + r * 11], fill=(90, 130, 190))
    mx, my = x + w * 0.52, y + h * 0.16
    d.rectangle([mx, my, mx + w * 0.40, my + h * 0.56], fill=(24, 30, 52), outline=(90, 200, 230), width=1)
    tx, ty = mx + w * 0.20, my + h * 0.10
    d.polygon([(tx, ty + 16), (tx + 9, ty), (tx + 18, ty + 16)], fill=AMBER)
    d.text((tx + 6, ty + 4), "!", font=SB(11), fill=(20, 20, 20))
    lx, ly = x + w * 0.66, y + h * 0.80
    d.rectangle([lx - 8, ly - 4, lx + 8, ly + 8], fill=(200, 170, 60))
    d.arc([lx - 5, ly - 11, lx + 5, ly + 1], 180, 360, fill=(200, 170, 60), width=2)

def sc_starlink(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 12, 30))
    for sx, sy in [(0.08, 0.2), (0.3, 0.65), (0.55, 0.12), (0.9, 0.5), (0.75, 0.8)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(230, 230, 250))
    sx, sy = x + w * 0.55, y + h * 0.28
    d.rectangle([sx - 16, sy - 3, sx - 4, sy + 3], fill=(70, 130, 220))
    d.rectangle([sx + 4, sy - 3, sx + 16, sy + 3], fill=(70, 130, 220))
    d.rectangle([sx - 4, sy - 5, sx + 4, sy + 5], fill=(220, 224, 235))
    dx, dy = x + w * 0.22, y + h * 0.78
    d.polygon([(dx - 10, dy), (dx + 10, dy), (dx, dy - 8)], fill=(210, 214, 228))
    d.line([dx, dy - 8, dx, dy + 3], fill=(210, 214, 228), width=2)
    for r in (6, 11, 16):
        d.arc([sx - r, sy + 2, sx + r, sy + 2 + 2 * r], 200, 320, fill=AMBER, width=1)

def sc_taiwan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 36, 50))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(22, 66, 96))
    ix, iy = x + w * 0.46, y + h * 0.14
    d.polygon([(ix, iy + 6), (ix + 9, iy), (ix + 15, iy + 10), (ix + 12, iy + 26),
               (ix + 4, iy + 30), (ix - 2, iy + 16)], fill=(86, 176, 110))
    for bx, col in [(0.10, (240, 120, 90)), (0.78, (120, 190, 240))]:
        px, py = x + w * bx, y + h * 0.22
        d.rounded_rectangle([px, py, px + 26, py + 13], 4, fill=col)
        d.polygon([(px + 6, py + 13), (px + 10, py + 13), (px + 6, py + 18)], fill=col)
    for i in range(4):
        d.arc([x + 8 + i * 12, y + h * 0.78, x + 22 + i * 12, y + h * 0.78 + 6], 0, 180, fill=(110, 180, 220))

def sc_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 24, 44))
    d.rounded_rectangle([x + w * 0.10, y + h * 0.18, x + w * 0.36, y + h * 0.62], 6, fill=(90, 170, 240))
    d.ellipse([x + w * 0.185, y + h * 0.30, x + w * 0.275, y + h * 0.50], outline=(16, 22, 40), width=3)
    d.rounded_rectangle([x + w * 0.64, y + h * 0.18, x + w * 0.90, y + h * 0.62], 6, fill=(200, 205, 220))
    d.rectangle([x + w * 0.70, y + h * 0.28, x + w * 0.84, y + h * 0.34], fill=(90, 90, 110))
    d.rectangle([x + w * 0.70, y + h * 0.40, x + w * 0.84, y + h * 0.46], fill=(90, 90, 110))
    cx = x + w * 0.50
    d.line([cx, y + h * 0.14, cx, y + h * 0.62], fill=AMBER, width=2)
    d.line([cx - 12, y + h * 0.22, cx + 12, y + h * 0.22], fill=AMBER, width=2)
    for sgn in (-1, 1):
        px = cx + sgn * 12
        d.polygon([(px - 7, y + h * 0.36), (px + 7, y + h * 0.36), (px, y + h * 0.24)], fill=(200, 170, 60))
    d.rectangle([cx - 14, y + h * 0.62, cx + 14, y + h * 0.68], fill=(120, 96, 40))
    d.text((cx - 13, y + h * 0.74), "VS", font=SB(11), fill=AMBER)

SCENES = {
    "spain": sc_spain, "kyiv": sc_kyiv, "ship": sc_ship, "bus": sc_bus,
    "nz": sc_nz, "cyber": sc_cyber, "starlink": sc_starlink, "taiwan": sc_taiwan,
    "court": sc_court,
}

def sc_car(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 24, 40))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(36, 38, 50))
    for i in range(6):
        d.line([x + 6 + i * (w / 6), y + h * 0.84, x + 18 + i * (w / 6), y + h * 0.84], fill=(200, 200, 210), width=2)
    cx, cy = x + w * 0.16, y + h * 0.40
    d.rectangle([cx, cy + 8, cx + 56, cy + 20], fill=(70, 130, 220))
    d.polygon([(cx + 10, cy + 8), (cx + 18, cy), (cx + 40, cy), (cx + 48, cy + 8)], fill=(70, 130, 220))
    d.rectangle([cx + 20, cy + 2, cx + 30, cy + 8], fill=(170, 210, 245))
    d.rectangle([cx + 32, cy + 2, cx + 40, cy + 8], fill=(170, 210, 245))
    d.ellipse([cx + 8, cy + 18, cx + 18, cy + 28], fill=(15, 15, 20))
    d.ellipse([cx + 40, cy + 18, cx + 50, cy + 28], fill=(15, 15, 20))
    for sx, sy in [(0.7, 0.15), (0.85, 0.3), (0.6, 0.35)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(235, 240, 250))
    d.polygon([(x + w * 0.86, y + h * 0.12), (x + w * 0.885, y + h * 0.22), (x + w * 0.91, y + h * 0.12),
               (x + w * 0.90, y + h * 0.26), (x + w * 0.875, y + h * 0.16)], fill=(235, 240, 250))

def sc_borehole(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.30], fill=(18, 30, 44))
    d.rectangle([x, y + h * 0.30, x + w, y + h], fill=(74, 54, 34))
    d.rectangle([x, y + h * 0.55, x + w, y + h * 0.58], fill=(96, 74, 46))
    hx = x + w * 0.46
    d.rectangle([hx, y + h * 0.30, hx + w * 0.09, y + h], fill=(12, 10, 8))
    d.line([hx - 16, y + h * 0.08, hx + w * 0.09 + 16, y + h * 0.08], fill=(200, 170, 60), width=2)
    d.line([hx - 16, y + h * 0.08, hx - 16, y + h * 0.30], fill=(200, 170, 60), width=2)
    d.line([hx + w * 0.09 + 16, y + h * 0.08, hx + w * 0.09 + 16, y + h * 0.30], fill=(200, 170, 60), width=2)
    d.line([hx + w * 0.045, y + h * 0.08, hx + w * 0.045, y + h * 0.72], fill=(240, 200, 90), width=2)
    by = y + h * 0.72
    d.ellipse([hx + w * 0.045 - 4, by - 8, hx + w * 0.045 + 4, by], fill=(250, 200, 60))
    d.rectangle([hx + w * 0.045 - 4, by, hx + w * 0.045 + 4, by + 7], fill=(80, 160, 230))
    for px in (0.14, 0.80):
        fx = x + w * px
        head_y = y + h * 0.10
        d.ellipse([fx - 4, head_y, fx + 4, head_y + 8], fill=(232, 200, 170))
        d.rectangle([fx - 5, head_y + 8, fx + 5, y + h * 0.30], fill=(238, 130, 40))

def sc_hunger(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 26, 40))
    gx, gy, r = x + w * 0.30, y + h * 0.52, h * 0.34
    d.ellipse([gx - r, gy - r, gx + r, gy + r], outline=(110, 180, 230), width=2)
    d.line([gx - r, gy, gx + r, gy], fill=(110, 180, 230))
    d.arc([gx - r * 0.45, gy - r, gx + r * 0.45, gy + r], 90, 270, fill=(110, 180, 230))
    d.arc([gx - r * 0.45, gy - r, gx + r * 0.45, gy + r], 270, 450, fill=(110, 180, 230))
    wx = x + w * 0.68
    d.line([wx, y + h * 0.85, wx, y + h * 0.25], fill=(120, 190, 90), width=2)
    for i, sgn in enumerate([-1, 1, -1, 1, 0]):
        oy = y + h * (0.30 + i * 0.10)
        if sgn == 0:
            d.ellipse([wx - 3, oy - 6, wx + 3, oy + 3], fill=AMBER)
        else:
            d.ellipse([wx + (sgn * 2 - 3), oy - 3, wx + (sgn * 2 + 4), oy + 4], fill=AMBER)
    bx, by = x + w * 0.84, y + h * 0.72
    d.arc([bx - 12, by - 6, bx + 12, by + 10], 0, 180, fill=(220, 220, 228), width=3)

def sc_hongkong(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 42))
    for i, bh in enumerate([0.78, 0.60, 0.70]):
        bx = x + 8 + i * (w - 16) / 3
        bw = (w - 16) / 3 - 6
        d.rectangle([bx, y + h - 4 - h * bh, bx + bw, y + h - 4], fill=(46, 54, 88))
        for r in range(3):
            for c in range(2):
                d.rectangle([bx + 3 + c * 8, y + h - 4 - h * bh + 5 + r * 10,
                             bx + 8 + c * 8, y + h - 4 - h * bh + 10 + r * 10], fill=(240, 200, 110))
    sx, sy = x + w * 0.74, y + h * 0.30
    d.polygon([(sx, sy - 12), (sx + 11, sy - 6), (sx + 11, sy + 6), (sx, sy + 13), (sx - 11, sy + 6), (sx - 11, sy - 6)], outline=(90, 220, 160), width=2)
    d.line([sx - 6, sy, sx - 1, sy + 6], fill=(90, 220, 160), width=2)
    d.line([sx - 1, sy + 6, sx + 7, sy - 5], fill=(90, 220, 160), width=2)
    d.ellipse([x + w * 0.10, y + h * 0.10, x + w * 0.10 + 13, y + h * 0.10 + 13], outline=AMBER, width=2)
    d.line([x + w * 0.10 + 11, y + h * 0.10 + 11, x + w * 0.10 + 18, y + h * 0.10 + 18], fill=AMBER, width=2)

def sc_greenpower(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 32, 38))
    sx, sy = x + w * 0.14, y + h * 0.26
    d.ellipse([sx - 8, sy - 8, sx + 8, sy + 8], fill=(250, 200, 70))
    for a in range(0, 360, 60):
        import math
        d.line([sx, sy, sx + 13 * math.cos(math.radians(a)), sy + 13 * math.sin(math.radians(a))], fill=(250, 200, 70), width=1)
    tx, ty = x + w * 0.48, y + h * 0.52
    d.line([tx, ty, tx, y + h - 4], fill=(220, 224, 235), width=2)
    for a in (90, 210, 330):
        import math
        d.line([tx, ty, tx + 13 * math.cos(math.radians(a)), ty + 13 * math.sin(math.radians(a))], fill=(220, 224, 235), width=3)
    d.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=AMBER)
    for i in range(3):
        px = x + w * (0.68 + i * 0.10)
        d.rectangle([px, y + h * 0.55, px + w * 0.08, y + h * 0.78], fill=(50, 110, 170))
    bx, by = x + w * 0.86, y + h * 0.16
    d.polygon([(bx + 4, by), (bx - 4, by + 11), (bx + 1, by + 11), (bx - 3, by + 20), (bx + 7, by + 8), (bx + 2, by + 8)], fill=AMBER)

def sc_customs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 28, 36))
    cols = [(198, 84, 52), (60, 120, 190), (80, 160, 100)]
    for i, col in enumerate(cols):
        bx = x + 6 + i * (w * 0.24)
        d.rectangle([bx, y + h * 0.42, bx + w * 0.21, y + h * 0.66], fill=col)
        d.rectangle([bx, y + h * 0.68, bx + w * 0.21, y + h * 0.90], fill=tuple(max(0, c - 40) for c in col))
        for k in range(3):
            d.line([bx + 3 + k * 6, y + h * 0.44, bx + 3 + k * 6, y + h * 0.64], fill=(0, 0, 0), width=1)
    mx, my = x + w * 0.82, y + h * 0.30
    d.ellipse([mx - 11, my - 11, mx + 11, my + 11], outline=AMBER, width=3)
    d.line([mx + 8, my + 8, mx + 17, my + 17], fill=AMBER, width=3)
    d.line([mx - 5, my - 5, mx + 5, my + 5], fill=RED, width=2)
    d.line([mx + 5, my - 5, mx - 5, my + 5], fill=RED, width=2)

def sc_robot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 22, 44))
    hx, hy = x + w * 0.30, y + h * 0.48
    d.rounded_rectangle([hx - 16, hy - 13, hx + 16, hy + 13], 6, fill=(150, 165, 200))
    d.ellipse([hx - 10, hy - 5, hx - 3, hy + 3], fill=(30, 220, 200))
    d.ellipse([hx + 3, hy - 5, hx + 10, hy + 3], fill=(30, 220, 200))
    d.rectangle([hx - 7, hy + 7, hx + 7, hy + 9], fill=(40, 48, 70))
    d.line([hx, hy - 13, hx, hy - 19], fill=(150, 165, 200), width=2)
    d.ellipse([hx - 2, hy - 22, hx + 2, hy - 18], fill=AMBER)
    d.rectangle([hx - 20, hy - 6, hx - 16, hy + 5], fill=(110, 122, 155))
    d.rectangle([hx + 16, hy - 6, hx + 20, hy + 5], fill=(110, 122, 155))
    bx, by = x + w * 0.58, y + h * 0.16
    d.rounded_rectangle([bx, by, bx + w * 0.34, by + h * 0.34], 5, fill=(232, 228, 218))
    d.polygon([(bx + 8, by + h * 0.34), (bx + 14, by + h * 0.34), (bx + 8, by + h * 0.46)], fill=(232, 228, 218))
    d.text((bx + 7, by + 3), "NO", font=SB(11), fill=(30, 30, 44))
    for i, cw in enumerate([0.60, 0.76, 0.90]):
        cx = x + w * cw
        d.line([cx, y + h * 0.66, cx, y + h * 0.86], fill=(70, 160, 150), width=1)
        d.ellipse([cx - 2, y + h * 0.63, cx + 2, y + h * 0.63 + 4], fill=(70, 220, 190))

SCENES.update({
    "car": sc_car, "borehole": sc_borehole, "hunger": sc_hunger,
    "hongkong": sc_hongkong, "greenpower": sc_greenpower,
    "customs": sc_customs, "robot": sc_robot,
})

def sc_vote(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 24, 44))
    bx, by = x + w * 0.30, y + h * 0.42
    d.rectangle([bx, by, bx + w * 0.40, by + h * 0.46], fill=(52, 58, 92))
    d.rectangle([bx + 6, by + 5, bx + w * 0.40 - 6, by + 9], fill=(10, 12, 22))
    px, py = x + w * 0.44, y + h * 0.08
    d.polygon([(px, py), (px + w * 0.12, py + 3), (px + w * 0.11, by + 4), (px + 2, by + 2)], fill=(238, 234, 222))
    d.line([px + 3, py + h * 0.14, px + 6, py + h * 0.19], fill=(60, 160, 90), width=2)
    d.line([px + 6, py + h * 0.19, px + w * 0.09, py + h * 0.07], fill=(60, 160, 90), width=2)
    for i, col in enumerate([(240, 120, 90), (90, 160, 240)]):
        hx = x + w * (0.10 + i * 0.68)
        d.ellipse([hx - 4, y + h * 0.30, hx + 4, y + h * 0.30 + 8], fill=(232, 200, 170))
        d.rectangle([hx - 5, y + h * 0.30 + 8, hx + 5, y + h * 0.88], fill=col)

def sc_aid(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 28, 38))
    d.rectangle([x, y + h * 0.80, x + w, y + h], fill=(52, 46, 36))
    tx, ty = x + w * 0.10, y + h * 0.30
    d.polygon([(tx, ty + h * 0.34), (tx + w * 0.20, ty), (tx + w * 0.40, ty + h * 0.34)], fill=(228, 226, 218))
    d.polygon([(tx + w * 0.15, ty + h * 0.34), (tx + w * 0.20, ty + h * 0.12), (tx + w * 0.25, ty + h * 0.34)], fill=(40, 42, 52))
    cx, cy = tx + w * 0.20, ty + h * 0.13
    d.rectangle([cx - 2, cy - 5, cx + 2, cy + 5], fill=RED)
    d.rectangle([cx - 5, cy - 2, cx + 5, cy + 2], fill=RED)
    gx, gy = x + w * 0.62, y + h * 0.52
    d.rectangle([gx, gy, gx + w * 0.26, gy + h * 0.24], fill=(210, 208, 200))
    d.rectangle([gx + w * 0.26, gy + h * 0.05, gx + w * 0.33, gy + h * 0.24], fill=(190, 188, 178))
    d.rectangle([gx + w * 0.275, gy + h * 0.09, gx + w * 0.315, gy + h * 0.16], fill=(70, 110, 150))
    d.ellipse([gx + w * 0.04, gy + h * 0.22, gx + w * 0.04 + 8, gy + h * 0.22 + 8], fill=(18, 18, 22))
    d.ellipse([gx + w * 0.20, gy + h * 0.22, gx + w * 0.20 + 8, gy + h * 0.22 + 8], fill=(18, 18, 22))
    rx, ry = gx + w * 0.13, gy + h * 0.12
    d.rectangle([rx - 2, ry - 4, rx + 2, ry + 4], fill=RED)
    d.rectangle([rx - 4, ry - 2, rx + 4, ry + 2], fill=RED)

def sc_drone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 13, 28))
    for sx, sy in [(0.06, 0.16), (0.3, 0.5), (0.55, 0.1), (0.88, 0.42), (0.72, 0.66)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(225, 228, 245))
    d.line([x, y + h * 0.86, x + w, y + h * 0.86], fill=(70, 76, 100), width=1)
    for i in range(6):
        lx = x + 8 + i * (w - 16) / 5
        d.ellipse([lx - 2, y + h * 0.82, lx + 2, y + h * 0.82 + 4], fill=AMBER)
    for cx, cy, s in [(0.30, 0.34, 1.0), (0.58, 0.22, 0.75), (0.78, 0.44, 0.6)]:
        qx, qy = x + w * cx, y + h * cy
        r = 7 * s
        d.rectangle([qx - 3 * s, qy - 2 * s, qx + 3 * s, qy + 2 * s], fill=(190, 196, 215))
        for dx, dy in [(-r, -r * 0.7), (r, -r * 0.7), (-r, r * 0.7), (r, r * 0.7)]:
            d.line([qx, qy, qx + dx, qy + dy], fill=(150, 156, 180), width=1)
            d.ellipse([qx + dx - 2.5 * s, qy + dy - 1.5 * s, qx + dx + 2.5 * s, qy + dy + 1.5 * s], outline=(190, 196, 215))
        d.ellipse([qx - 1.5, qy + 2 * s, qx + 1.5, qy + 2 * s + 3], fill=RED)

def sc_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 24, 40))
    bx, bw = x + w * 0.16, w * 0.56
    d.polygon([(bx - 6, y + h * 0.30), (bx + bw + 6, y + h * 0.30), (bx + bw / 2, y + h * 0.08)], fill=(120, 110, 84))
    d.rectangle([bx, y + h * 0.32, bx + bw, y + h * 0.38], fill=(104, 96, 74))
    for i in range(4):
        cx = bx + 6 + i * (bw - 12) / 3
        d.rectangle([cx, y + h * 0.40, cx + 5, y + h * 0.78], fill=(150, 140, 112))
    d.rectangle([bx - 3, y + h * 0.78, bx + bw + 3, y + h * 0.84], fill=(104, 96, 74))
    d.line([bx + bw * 0.30, y + h * 0.34, bx + bw * 0.38, y + h * 0.52], fill=(16, 18, 28), width=2)
    d.line([bx + bw * 0.38, y + h * 0.52, bx + bw * 0.33, y + h * 0.66], fill=(16, 18, 28), width=2)
    d.line([bx + bw * 0.33, y + h * 0.66, bx + bw * 0.42, y + h * 0.80], fill=(16, 18, 28), width=2)
    sx, sy = x + w * 0.80, y + h * 0.36
    d.line([sx, sy - 8, sx, sy], fill=(180, 180, 190), width=1)
    d.rectangle([sx - 11, sy, sx + 11, sy + 12], fill=(196, 60, 50))
    d.line([sx - 7, sy + 3, sx + 7, sy + 9], fill=(240, 235, 225), width=2)
    d.line([sx + 7, sy + 3, sx - 7, sy + 9], fill=(240, 235, 225), width=2)

SCENES.update({
    "vote": sc_vote, "aid": sc_aid, "drone": sc_drone, "bank": sc_bank,
})

# ---------------- world map (dotted, equirectangular) ----------------

LAND = [
    (-165, -125, 48, 70), (-125, -95, 38, 62), (-95, -75, 30, 58), (-78, -68, 26, 46),
    (-118, -105, 22, 32), (-105, -87, 14, 22), (-85, -77, 8, 15),
    (-80, -62, -5, 10), (-70, -50, -20, 0), (-72, -55, -38, -18), (-73, -66, -52, -36),
    (-10, 12, 43, 58), (12, 30, 46, 60), (5, 20, 58, 70), (20, 32, 55, 68), (-9, 3, 36, 44),
    (-17, 35, 15, 32), (-10, 28, -5, 15), (12, 30, -18, -4), (25, 35, -30, -18), (44, 50, -20, -12),
    (30, 60, 45, 68), (60, 110, 45, 72), (110, 160, 50, 72), (160, 180, 55, 70),
    (45, 60, 25, 42), (68, 88, 8, 28), (95, 110, 15, 32), (100, 122, 22, 42),
    (122, 142, 30, 46), (127, 142, 46, 55), (129, 137, 33, 38), (138, 142, 31, 36), (140, 146, 38, 45),
    (113, 128, -22, -12), (128, 142, -28, -18), (142, 150, -38, -28), (166, 174, -42, -34), (172, 178, -46, -40),
]

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 22, 40))
    step = 5
    gx = int(x + 3)
    while gx < x + w - 2:
        lon = (gx - x) / w * 360 - 180
        gy = int(y + 3)
        while gy < y + h - 2:
            lat = 82 - (gy - y) / h * 140
            for (a, b, c, e) in LAND:
                if a <= lon <= b and c <= lat <= e:
                    d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=FAINT)
                    break
            gy += step
        gx += step
    for (n, _place, lon, lat) in data.PINS:
        px = x + (lon + 180) / 360 * w
        py = y + (82 - lat) / 140 * h
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=AMBER, outline=(16, 19, 31))
        s = str(n)
        d.text((px - tw(SB(8), s) / 2, py - 4), s, font=SB(8), fill=(16, 19, 31))

def draw_scene(img, key, x, y, w, h):
    """Render a scene offscreen at 2x height, then downscale into its box so
    fixed-pixel details inside the scene painters can never bleed outside."""
    tmp = Image.new("RGB", (w, h * 2), BG)
    td = ImageDraw.Draw(tmp)
    SCENES[key](td, 0, 0, w, h * 2)
    img.paste(tmp.resize((w, h), Image.LANCZOS), (int(x), int(y)))

def chip(d, x, y, label):
    col = CHIP_COLORS.get(label, (120, 120, 140))
    wdt = tw(SB(7), label) + 10
    d.rounded_rectangle([x, y, x + wdt, y + 11], 3, fill=col)
    d.text((x + 5, y + 1), label, font=SB(7), fill=(14, 16, 24))
    return wdt

def num_badge(d, x, y, n, r=8):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=AMBER)
    s = str(n)
    d.text((x + r - tw(SB(9), s) / 2, y + r - 5), s, font=SB(9), fill=(16, 19, 31))

# ---------------- page assembly ----------------

PARTY = {"PP": (90, 150, 240), "PSOE": (235, 90, 90), "VOX": (90, 200, 130), "OTHERS": (150, 150, 165)}

def render():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 14
    R = W - M

    # masthead
    d.text((M, 10), "THE WORLD IN ONE DAY — NIGHT EDITION", font=SB(15), fill=AMBER)
    rt = "MON 30 NOV 2026 · UTC"
    d.text((R - tw(S(9), rt), 13), rt, font=S(9), fill=MUTED)
    d.line([M, 32, R, 32], fill=AMBER, width=2)
    d.text((M, 38), data.DATE_LINE, font=FB(40), fill=TEXT)
    d.text((M, 84), data.COUNTS_LINE, font=SB(10), fill=AMBER)
    d.text((M, 102), data.DEK, font=FI(12), fill=TEXT)

    # timeline strip
    d.rectangle([M, 120, R, 152], fill=BG2, outline=HAIR)
    for i, (tm, label) in enumerate(data.TIMELINE):
        ix = M + 6 + i * 197
        if label.startswith("Reuters: "):
            label = label[len("Reuters: "):]
        d.text((ix, 123), tm, font=SB(10), fill=AMBER)
        draw_text(d, ix, 137, label, S(8), 190, 9, color=TEXT, max_lines=1)

    # day in numbers
    for i, (num, label) in enumerate(data.DAY_NUMBERS):
        ix = M + 6 + i * 197
        d.text((ix, 158), num, font=FB(26), fill=AMBER)
        nw = tw(FB(26), num)
        for j, ln in enumerate(label.split("\n")):
            d.text((ix + nw + 7, 161 + j * 10), ln, font=SB(7), fill=MUTED)
    d.line([M, 192, R, 192], fill=HAIR)

    # hero
    hy = 196
    d.rectangle([M, hy, R, hy + 240], fill=CARD2, outline=AMBER)
    hero = data.HERO
    draw_scene(img, hero["scene"], M + 8, hy + 6, 654, 50)
    num_badge(d, M + 8, hy + 60, hero["n"])
    cw = chip(d, M + 30, hy + 62, hero["chip"])
    d.text((M + 38 + cw, hy + 63), hero["kicker"], font=SB(8), fill=MUTED)
    draw_text(d, M + 8, hy + 76, hero["headline"], SB(19), 654, 22, max_lines=2)
    fy = hy + 122
    for f in hero["facts"]:
        fy = draw_rich(d, M + 8, fy, "· " + f, S(10), SB(10), 654, 13)
    d.text((M + 8, hy + 166), hero["viz_title"], font=SB(7), fill=AMBER)
    d.text((M + 330, hy + 166), hero["foot"], font=S(7), fill=MUTED)
    by = hy + 176
    barx = M + 62
    barw = 400
    d.line([barx + barw * 176 / 350, by - 3, barx + barw * 176 / 350, by + 37], fill=AMBER, width=1)
    for name, seats, pct in hero["viz"]:
        d.text((M + 8, by), name, font=SB(9), fill=TEXT)
        d.rectangle([barx, by + 1, barx + barw, by + 8], fill=(40, 44, 70))
        d.rectangle([barx, by + 1, barx + barw * seats / 350, by + 8], fill=PARTY[name])
        d.text((barx + barw + 8, by), f"{seats} seats · {pct}", font=S(9), fill=TEXT)
        by += 10
    # map panel
    mx = M + 676
    d.text((mx, hy + 6), "WHERE IT HAPPENED", font=SB(11), fill=AMBER)
    draw_map(d, mx, hy + 22, 318, 100)
    ly = hy + 128
    for idx, (n, place, _lon, _lat) in enumerate(data.PINS):
        col = idx // 7
        row = idx % 7
        lx = mx + col * 106
        d.text((lx, ly + row * 12), f"{n}", font=SB(8), fill=AMBER)
        d.text((lx + 14, ly + row * 12), place, font=S(8), fill=TEXT)
    d.rectangle([M + 8, hy + 222, M + 662, hy + 236], fill=BG2)
    d.text((M + 14, hy + 225), hero["caption"], font=FI(9), fill=TEXT)

    # panels grid — 5 columns x 4 rows; cards shrink by layout so all 20
    # panels stay illustrated scenes (the tier below the hero)
    py0 = 442
    for idx, p in enumerate(data.PANELS):
        col, row = idx % 5, idx // 5
        px = M + col * 200
        py = py0 + row * 99
        d.rectangle([px, py, px + 194, py + 95], fill=CARD, outline=HAIR)
        draw_scene(img, p["scene"], px + 5, py + 3, 184, 18)
        num_badge(d, px + 5, py + 23, p["n"], r=7)
        chip(d, px + 24, py + 25, p["chip"])
        d.text((px + 5, py + 40), p["kicker"], font=SB(6), fill=MUTED)
        draw_text(d, px + 5, py + 49, p["headline"], SB(10), 184, 11, max_lines=2)
        facts = " ".join(p["facts"])
        draw_rich(d, px + 5, py + 72, facts, S(7), SB(7), 184, 7.5, max_lines=3)

    # also on
    ay = 842
    d.text((M, ay), "ALSO ON MONDAY 30 NOVEMBER", font=SB(11), fill=AMBER)
    d.line([M + tw(SB(11), "ALSO ON MONDAY 30 NOVEMBER") + 8, ay + 6, R, ay + 6], fill=HAIR)
    cols = [data.ALSO_ON[i::3] for i in range(3)]
    starts = [22, 23, 24]
    for ci, items in enumerate(cols):
        cx = M + ci * 337
        cy = ay + 16
        n = starts[ci]
        for it in items:
            ns = f"{n}."
            d.text((cx, cy), ns, font=SB(7), fill=AMBER)
            cy = draw_text(d, cx + 16, cy, it, S(7), 318, 9, color=TEXT, max_lines=2)
            cy += 1
            n += 3

    # date check
    dy = 972
    d.rectangle([M, dy, R, dy + 28], outline=RED, width=1)
    d.rectangle([M, dy, M + 118, dy + 28], fill=RED)
    d.text((M + 6, dy + 4), "DATE CHECK", font=SB(9), fill=(255, 240, 235))
    d.text((M + 6, dy + 16), "LEFT OUT", font=SB(7), fill=(255, 240, 235))
    items = [f"{t} — {day}" for (t, day) in data.DATE_CHECK]
    draw_text(d, M + 126, dy + 4, " · ".join(items), S(7), R - M - 134, 10, color=MUTED, max_lines=2)

    # footer
    draw_text(d, 0, 1006, data.FOOTER, S(7), W, 9, color=MUTED, align="center")

    img.save(OUT, optimize=True)
    return OUT

if __name__ == "__main__":
    p = render()
    print(p, os.path.getsize(p))
