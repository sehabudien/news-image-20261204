#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — 4 December 2026 (v2).

A dramatic broadsheet front page drawn entirely with PIL vector shapes:
one big lead illustration, bold colour blocks, giant numerals as visual
elements, and a drawn icon for every story. Drawn at 2x and downscaled
to 1024x1024 for clean edges.
"""

import math
import random
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W = H = 1024

PAPER = (247, 241, 227)    # warm cream
INK = (20, 16, 12)         # near-black
RED = (200, 16, 46)        # headline red
DARKRED = (122, 14, 30)
NAVY = (18, 36, 63)
GOLD = (232, 168, 18)
TEAL = (10, 92, 96)
SAND = (238, 222, 190)
GREY = (92, 84, 72)
WHITE = (255, 253, 248)

NOTO = "/usr/share/fonts/truetype/noto/"
SERIF_BLACK = NOTO + "NotoSerifDisplay-Black.ttf"
SERIF_BOLD = NOTO + "NotoSerif-Bold.ttf"
SERIF = NOTO + "NotoSerif-Regular.ttf"
SANS_BLACK = NOTO + "NotoSansDisplay-Black.ttf"
SANS_XB = NOTO + "NotoSans-ExtraBold.ttf"
SANS_B = NOTO + "NotoSans-Bold.ttf"
SANS = NOTO + "NotoSans-Regular.ttf"

img = Image.new("RGB", (W * S, H * S), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def F(path, size):
    return ImageFont.truetype(path, int(size * S))


def rect(x0, y0, x1, y1, fill=None, outline=None, width=1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill,
                outline=outline, width=max(1, int(width * S)))


def line(pts, fill=INK, width=2):
    d.line([(x * S, y * S) for x, y in pts], fill=fill,
           width=max(1, int(width * S)), joint="curve")


def poly(pts, fill, outline=None, width=1):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill,
              outline=outline, width=max(1, int(width * S)))


def ellipse(x0, y0, x1, y1, fill=None, outline=None, width=1):
    d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill,
              outline=outline, width=max(1, int(width * S)))


def text_w(txt, font, tracking=0):
    return (d.textlength(txt, font=font) + tracking * S * max(0, len(txt) - 1)) / S


def text(x, y, txt, font, fill=INK, anchor="la", tracking=0):
    """Draw text; tracking adds letterspacing (px at 1x)."""
    if not tracking:
        d.text((x * S, y * S), txt, font=font, fill=fill, anchor=anchor)
        return text_w(txt, font)
    total = text_w(txt, font, tracking)
    if anchor[0] == "m":
        x -= total / 2
    elif anchor[0] == "r":
        x -= total
    cx = x
    for ch in txt:
        d.text((cx * S, y * S), ch, font=font, fill=fill, anchor="l" + anchor[1])
        cx += d.textlength(ch, font=font) / S + tracking
    return total


def fit_font(path, txt, max_w, start, tracking=0):
    """Largest font size (from start down) whose text fits max_w."""
    size = start
    while size > 8 and text_w(txt, F(path, size), tracking) > max_w:
        size -= 2
    return F(path, size), size


def wrap(txt, font, max_w):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(trial, font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def body(x, y, txt, font, max_w, fill=INK, leading=1.28):
    size = font.size / S
    for ln in wrap(txt, font, max_w):
        text(x, y, ln, font, fill)
        y += size * leading
    return y


def kicker(x, y, txt, fill=RED, size=17):
    rect(x, y + 1, x + 26, y + size - 2, fill=fill)
    text(x + 34, y - 2, txt, F(SANS_BLACK, size), fill, tracking=2.2)


def star(cx, cy, r, fill, rot=-90):
    pts = []
    for i in range(10):
        ang = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    poly(pts, fill)


def burst(cx, cy, r, fill, spikes=12, inner=0.55, rot=0):
    pts = []
    for i in range(spikes * 2):
        ang = math.radians(rot + i * 180 / spikes)
        rr = r if i % 2 == 0 else r * inner
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    poly(pts, fill)


# ---------------------------------------------------------------- illustrations

def gradient_panel(x0, y0, x1, y1, top, bottom):
    """Vertical colour gradient clipped to a rectangle."""
    h = int((y1 - y0) * S)
    grad = Image.new("RGB", (1, h))
    for i in range(h):
        t = i / max(1, h - 1)
        grad.putpixel((0, i), tuple(int(top[c] + (bottom[c] - top[c]) * t)
                                     for c in range(3)))
    img.paste(grad.resize((int((x1 - x0) * S), h)),
              (int(x0 * S), int(y0 * S)))


def flag_ve(x, y, w, h, wave=3.0):
    """Venezuelan tricolour on a pole, gently waving."""
    line([(x, y), (x, y + h * 2.6)], fill=(60, 48, 36), width=3)
    bands = [(252, 209, 22), (0, 56, 147), (206, 17, 38)]
    for i, col in enumerate(bands):
        pts_top, pts_bot = [], []
        for t in range(13):
            fx = x + w * t / 12
            off = wave * math.sin(t / 12 * math.pi * 1.6)
            pts_top.append((fx, y + i * h / 3 + off))
            pts_bot.append((fx, y + (i + 1) * h / 3 + off))
        poly(pts_top + pts_bot[::-1], col)
    for i in range(8):  # arc of stars on the blue band
        ang = math.radians(200 - i * 20)
        star(x + w * 0.5 + w * 0.30 * math.cos(ang),
             y + h * 0.62 + h * 0.30 * math.sin(ang), 3.4, WHITE)


def plane(cx, cy, scale, fill, angle=-8):
    """Airliner silhouette, nose to the right, banking down."""
    a = math.radians(angle)
    ca, sa = math.cos(a), math.sin(a)

    def rot(px, py):
        return (cx + (px * ca - py * sa) * scale,
                cy + (px * sa + py * ca) * scale)

    fus = [(-52, 0), (-38, -7), (28, -8), (52, -2), (56, 2), (40, 7),
           (-30, 7), (-46, 4)]
    poly([rot(*p) for p in fus], fill)
    poly([rot(-52, 0), rot(-62, -20), rot(-48, -18), rot(-40, -4)], fill)   # tail fin
    poly([rot(-2, 4), rot(16, 30), rot(26, 30), rot(14, 2)], fill)          # near wing
    poly([rot(0, -5), rot(12, -24), rot(20, -24), rot(12, -4)], fill)       # far wing
    for i in range(9):                                                        # windows
        wx, wy = rot(-30 + i * 8, -2.5)
        ellipse(wx - 1.6, wy - 1.6, wx + 1.6, wy + 1.6, fill=(255, 240, 200))


def crowd(x0, x1, base_y, rows=3, seed=7):
    """Silhouetted crowd: heads, shoulders, raised arms."""
    rng = random.Random(seed)
    for r in range(rows):
        y = base_y - r * 17
        tone = (34, 26, 46) if r == 0 else (72, 54, 78) if r == 1 else (112, 86, 106)
        x = x0 + rng.uniform(0, 8)
        while x < x1:
            hr = rng.uniform(7.5, 10.5)
            hy = y - rng.uniform(0, 7)
            ellipse(x - hr, hy - hr * 2, x + hr, hy, fill=tone)               # head
            poly([(x - hr * 1.7, base_y + 26), (x - hr * 1.2, hy + 2),
                  (x + hr * 1.2, hy + 2), (x + hr * 1.7, base_y + 26)], tone)  # shoulders
            if rng.random() < 0.42:                                            # raised arm
                side = rng.choice([-1, 1])
                hx = x + side * hr * rng.uniform(1.6, 2.4)
                hy2 = hy - rng.uniform(16, 30)
                line([(x + side * hr, hy + 4), (hx, hy2)], fill=tone, width=5)
                ellipse(hx - 3.4, hy2 - 3.4, hx + 3.4, hy2 + 3.4, fill=tone)
            x += hr * rng.uniform(2.0, 2.9)


def lead_scene(x0, y0, x1, y1):
    """Dawn over Caracas: sun, Avila ridge, skyline, landing plane, crowd."""
    gradient_panel(x0, y0, x1, y1, (24, 38, 84), (247, 160, 84))
    sun_x, sun_y = x0 + (x1 - x0) * 0.70, y0 + (y1 - y0) * 0.52
    for r, alpha in [(86, 46), (64, 70), (46, 110)]:
        ellipse(sun_x - r, sun_y - r, sun_x + r, sun_y + r,
                fill=(255, 196, 92, alpha))
    ellipse(sun_x - 34, sun_y - 34, sun_x + 34, sun_y + 34, fill=(255, 224, 150))
    rng = random.Random(11)
    for _ in range(46):                                   # fading stars up top
        sx, sy = rng.uniform(x0 + 8, x1 - 8), rng.uniform(y0 + 6, y0 + 74)
        ellipse(sx - 1.4, sy - 1.4, sx + 1.4, sy + 1.4, fill=(255, 250, 235, 190))
    ridge = [(x0, y1 - 108), (x0 + 90, y1 - 168), (x0 + 190, y1 - 138),
             (x0 + 300, y1 - 196), (x0 + 420, y1 - 150), (x1, y1 - 186),
             (x1, y1), (x0, y1)]
    poly(ridge, (38, 44, 78))                             # mountain ridge
    bx = x0 + 6                                           # skyline blocks
    while bx < x1 - 14:
        bw = rng.uniform(20, 44)
        bh = rng.uniform(38, 104)
        rect(bx, y1 - 62 - bh, bx + bw, y1 - 62, fill=(22, 24, 48))
        for wy in range(int(y1 - 56 - bh), int(y1 - 70), 13):
            for wx in range(int(bx + 5), int(bx + bw - 6), 11):
                if rng.random() < 0.55:
                    rect(wx, wy, wx + 4.5, wy + 6, fill=(255, 205, 110))
        bx += bw + rng.uniform(3, 9)
    rect(x0, y1 - 62, x1, y1, fill=(16, 14, 30))          # street band
    for i in range(5):                                    # landing-light trail
        tx = x0 + 66 + i * 52
        ty = y0 + 128 - i * 13
        ellipse(tx - 3, ty - 3, tx + 3, ty + 3, fill=(255, 240, 200, 150 - i * 24))
    plane(x0 + 330, y0 + 66, 1.55, (14, 16, 38), angle=7)
    flag_ve(x0 + 40, y1 - 168, 74, 44)
    flag_ve(x1 - 128, y1 - 150, 62, 37)
    flag_ve(x0 + 196, y1 - 132, 52, 31)
    crowd(x0 + 4, x1 - 4, y1 - 34, rows=3)
    for _ in range(70):                                   # confetti
        cx, cyy = rng.uniform(x0 + 6, x1 - 6), rng.uniform(y1 - 190, y1 - 70)
        col = rng.choice([(252, 209, 22), (240, 90, 90), (120, 180, 255), WHITE])
        rect(cx, cyy, cx + 4.6, cyy + 2.6, fill=col + (220,))
    rect(x0, y0, x1, y1, outline=INK, width=2.5)


def atom(cx, cy, r, fill):
    ellipse(cx - r * 0.16, cy - r * 0.16, cx + r * 0.16, cy + r * 0.16, fill=fill)
    for rot in (0, 60, 120):
        pts = []
        for i in range(49):
            t = i / 48 * 2 * math.pi
            px, py = r * math.cos(t), r * 0.42 * math.sin(t)
            a = math.radians(rot)
            pts.append((cx + px * math.cos(a) - py * math.sin(a),
                        cy + px * math.sin(a) + py * math.cos(a)))
        line(pts + [pts[0]], fill=fill, width=3.2)


def cooling_tower(cx, base_y, w, h, fill):
    pts = [(cx - w / 2, base_y), (cx - w * 0.34, base_y - h * 0.72),
           (cx - w * 0.40, base_y - h), (cx + w * 0.40, base_y - h),
           (cx + w * 0.34, base_y - h * 0.72), (cx + w / 2, base_y)]
    poly(pts, fill)
    ellipse(cx - w * 0.40, base_y - h - 7, cx + w * 0.40, base_y - h + 7,
            fill=fill)


def drone(cx, cy, r, fill):
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        line([(cx, cy), (cx + dx * r, cy + dy * r * 0.62)], fill=fill, width=4)
        ellipse(cx + dx * r - r * 0.52, cy + dy * r * 0.62 - 3.2,
                cx + dx * r + r * 0.52, cy + dy * r * 0.62 + 3.2, fill=fill)
    ellipse(cx - r * 0.42, cy - r * 0.30, cx + r * 0.42, cy + r * 0.30, fill=fill)
    ellipse(cx - 4, cy + r * 0.22, cx + 4, cy + r * 0.22 + 8, fill=RED)


def phone(x, y, w, h, fill, screen):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S],
                        radius=9 * S, fill=fill)
    d.rounded_rectangle([(x + 5) * S, (y + 12) * S, (x + w - 5) * S,
                         (y + h - 12) * S], radius=4 * S, fill=screen)
    ellipse(x + w / 2 - 3, y + h - 9, x + w / 2 + 3, y + h - 3, fill=screen)


def chip(cx, cy, r, fill, trace):
    for i in range(-2, 3):                                # pins
        off = i * r * 0.36
        line([(cx + off, cy - r - 13), (cx + off, cy - r)], fill=trace, width=4)
        line([(cx + off, cy + r), (cx + off, cy + r + 13)], fill=trace, width=4)
        line([(cx - r - 13, cy + off), (cx - r, cy + off)], fill=trace, width=4)
        line([(cx + r, cy + off), (cx + r + 13, cy + off)], fill=trace, width=4)
    d.rounded_rectangle([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
                        radius=8 * S, fill=fill)
    d.rounded_rectangle([(cx - r * 0.52) * S, (cy - r * 0.52) * S,
                         (cx + r * 0.52) * S, (cy + r * 0.52) * S],
                        radius=5 * S, outline=trace, width=int(3 * S))
    text(cx, cy - r * 0.52, "AI", F(SANS_BLACK, r * 1.05), trace, anchor="ma")


def helmet(cx, cy, r, fill):
    d.pieslice([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
               180, 360, fill=fill)
    rect(cx - r * 1.14, cy - 3, cx + r * 1.14, cy + 6, fill=fill)   # brim
    text(cx, cy - r * 0.62, "UN", F(SANS_BLACK, r * 0.52), WHITE, anchor="ma")


# ---------------------------------------------------------------- layout

MX = 28                      # page margin
RX = W - MX                  # right edge

# masthead
rect(MX, 16, RX, 21, fill=INK)
rect(MX, 25, RX, 27, fill=INK)
mast_font, _ = fit_font(SERIF_BLACK, "THE WORLD IN ONE DAY", RX - MX, 118, tracking=1)
text(W / 2, 30, "THE WORLD IN ONE DAY", mast_font, INK, anchor="ma", tracking=1)
rect(MX, 128, RX, 170, fill=RED)
text(MX + 16, 134, "FRIDAY · 4 DECEMBER 2026", F(SANS_BLACK, 31), WHITE, tracking=1.5)
text(RX - 16, 142, "SIX STORIES · ONE PLANET", F(SANS_XB, 17),
     (255, 214, 196), anchor="ra", tracking=2)

# ---- lead story: Venezuela (left, wide)
LX, LW = MX, 620
kicker(LX, 186, "VENEZUELA")
for i, ln in enumerate(["GONZÁLEZ", "COMES HOME"]):
    hf, _ = fit_font(SERIF_BLACK, ln, LW, 108)
    text(LX - 2, 204 + i * 90, ln, hf, INK)
lead_scene(LX, 392, LX + LW, 610)
text(LX, 626, "2 YEARS", F(SANS_BLACK, 42), RED)
text(LX + 2, 672, "OF EXILE ENDS", F(SANS_XB, 15), GREY, tracking=1.6)
body(LX + 196, 628,
     "Edmundo González, 77, lands home after two years exiled in Spain. "
     "Nobel laureate María Corina Machado greets him as crowds chant "
     "“elections now”.",
     F(SERIF, 19.5), LW - 196, leading=1.28)

# ---- right rail: Sarov (navy) + Kyiv (dark red)
QX, QW = 664, RX - 664


def rail_block(y0, h, bg, kick, head_lines, txt, draw_icon):
    rect(QX, y0, QX + QW, y0 + h, fill=bg)
    kicker(QX + 18, y0 + 16, kick, fill=GOLD, size=15)
    y = y0 + 42
    for ln in head_lines:
        hf, hs = fit_font(SERIF_BLACK, ln, QW - 118, 46)
        text(QX + 18, y, ln, hf, WHITE)
        y += hs * 1.04
    draw_icon(QX + QW - 50, y0 + 72)
    body(QX + 18, y + 8, txt, F(SANS, 16.5), QW - 132,
         fill=(240, 236, 226), leading=1.3)


def sarov_icon(cx, cy):
    atom(cx, cy - 6, 34, (140, 200, 255))
    cooling_tower(cx - 6, cy + 118, 64, 74, (96, 128, 172))
    burst(cx + 26, cy + 66, 17, (255, 140, 40), spikes=9, rot=12)
    burst(cx + 26, cy + 66, 9, (255, 214, 92), spikes=9, rot=30)


def kyiv_icon(cx, cy):
    drone(cx, cy - 18, 30, (28, 18, 22))
    rect(cx - 46, cy + 58, cx + 46, cy + 118, fill=(70, 26, 32))       # mall
    for wx in range(int(cx - 38), int(cx + 34), 17):
        for wy in (cy + 70, cy + 88):
            rect(wx, wy, wx + 10, wy + 12, fill=(255, 196, 120))
    rect(cx - 46, cy + 50, cx + 46, cy + 58, fill=(28, 18, 22))        # roof
    burst(cx - 30, cy + 44, 20, (255, 150, 50), spikes=11, rot=8)
    burst(cx - 30, cy + 44, 11, (255, 222, 120), spikes=11, rot=24)
    line([(cx - 6, cy + 26), (cx - 22, cy + 40)], fill=(255, 214, 150), width=3)


rail_block(186, 258, NAVY, "RUSSIA", ["5 DEAD AT", "NUCLEAR SITE"],
           "Five staff die in a fire at the Sarov Federal Nuclear "
           "Center. Radiation is normal, officials say; no threat "
           "to the public.", sarov_icon)
rail_block(460, 258, DARKRED, "UKRAINE", ["8 KILLED IN", "KYIV STRIKES"],
           "Strikes kill eight across Ukraine, four at a Kyiv "
           "shopping centre — a third day of daytime attacks. "
           "Berlin summons Moscow's envoy.", kyiv_icon)

# ---- middle band: three columns
MY, MH = 748, 176
COLW = (RX - MX - 32) / 3
rect(MX, MY - 14, RX, MY - 11, fill=INK)

# Kremlin fake transcript (cream, bordered)
cx0 = MX
rect(cx0, MY, cx0 + COLW, MY + MH, outline=INK, width=2)
kicker(cx0 + 16, MY + 14, "EUROPE", size=14)
text(cx0 + 16, MY + 38, "THE KREMLIN'S", F(SERIF_BLACK, 26), INK)
text(cx0 + 16, MY + 68, "FAKE TRANSCRIPT", F(SERIF_BLACK, 26), RED)
phone(cx0 + COLW - 74, MY + 26, 30, 54, INK, (196, 220, 240))
phone(cx0 + COLW - 40, MY + 34, 30, 54, (70, 60, 52), (240, 220, 196))
stamp = Image.new("RGBA", (int(116 * S), int(44 * S)), (0, 0, 0, 0))
sd = ImageDraw.Draw(stamp)
sd.rounded_rectangle([3 * S, 3 * S, 113 * S, 41 * S], radius=8 * S,
                     outline=RED + (235,), width=int(4 * S))
sd.text((58 * S, 6 * S), "FAKE", font=F(SANS_BLACK, 29),
        fill=RED + (235,), anchor="ma")
rot = stamp.rotate(13, expand=True, resample=Image.BICUBIC)
img.paste(rot, (int((cx0 + 186) * S), int((MY + 88) * S)), rot)
d = ImageDraw.Draw(img, "RGBA")
body(cx0 + 16, MY + 102,
     "Moscow touts a purported Macron–Burnham call. Paris, London: fake.",
     F(SANS, 14), 172, leading=1.3)

# Nvidia (near-black green)
cx0 = MX + COLW + 16
rect(cx0, MY, cx0 + COLW, MY + MH, fill=(10, 26, 18))
kicker(cx0 + 16, MY + 14, "UNITED STATES", fill=GOLD, size=14)
hf, _ = fit_font(SERIF_BLACK, "NVIDIA CHIEF GRILLED", COLW - 32, 32)
text(cx0 + 16, MY + 38, "NVIDIA CHIEF GRILLED", hf, WHITE)
body(cx0 + 16, MY + 74,
     "Huang tells the Senate chips were smuggled into China. "
     "Trump defends him.",
     F(SANS, 15.5), COLW - 32, fill=(226, 240, 230), leading=1.3)
chip(cx0 + 46, MY + 146, 15, (22, 52, 36), (140, 230, 170))
text(cx0 + 92, MY + 118, "-4%", F(SANS_BLACK, 42), (255, 96, 84))
pts = [(cx0 + 196 + i * 17, MY + 152 - v) for i, v in
       enumerate([18, 22, 14, 18, 9, 12, 2])]
line(pts, fill=(255, 96, 84), width=3.5)
poly([(pts[-1][0] + 9, pts[-1][1] + 2), (pts[-1][0] - 7, pts[-1][1] - 3),
      (pts[-1][0] - 2, pts[-1][1] + 9)], (255, 96, 84))

# Gaza (sand)
cx0 = MX + 2 * (COLW + 16)
rect(cx0, MY, cx0 + COLW, MY + MH, fill=SAND)
kicker(cx0 + 16, MY + 14, "GAZA", fill=TEAL, size=14)
text(cx0 + 16, MY + 38, "500 TROOPS", F(SERIF_BLACK, 34), INK)
text(cx0 + 16, MY + 76, "IN 60 DAYS", F(SERIF_BLACK, 34), TEAL)
helmet(cx0 + COLW - 50, MY + 84, 30, (38, 96, 178))
body(cx0 + 16, MY + 118,
     "A US general outlines the first wave of an international "
     "stabilization force for Gaza.",
     F(SANS, 15.5), COLW - 32, leading=1.3)

# ---- ALSO strip
AY = 932
rect(MX, AY, RX, AY + 58, fill=NAVY)
text(MX + 16, AY + 8, "ALSO", F(SANS_BLACK, 19), GOLD, tracking=2)
text(MX + 16, AY + 31, "TODAY", F(SANS_BLACK, 19), GOLD, tracking=2)
also = [("62", "DEAD IN PAPUA UNREST"),
        ("~$50K", "BITCOIN'S WORST DAY IN 4 YRS"),
        ("$92.94", "BRENT SLIDES ON OVERSUPPLY"),
        ("GAIA", "MILKY WAY, MAPPED IN DETAIL")]
ax = MX + 118
for num, label in also:
    text(ax, AY + 5, num, F(SANS_BLACK, 27), WHITE)
    text(ax, AY + 38, label, F(SANS_XB, 12), (196, 210, 232))
    ax += 212

# footer
rect(MX, 1002, RX, 1004, fill=INK)
text(MX, 1008, "Drawn entirely by code — no photographs", F(SANS, 13.5), GREY)
text(RX, 1008, "make.fun · 4 DEC 2026", F(SANS_XB, 13.5), GREY, anchor="ra")

out = img.resize((W, H), Image.LANCZOS)
out.save("entry.png", optimize=True)
import os
print("entry.png", out.size, os.path.getsize("entry.png"), "bytes")
