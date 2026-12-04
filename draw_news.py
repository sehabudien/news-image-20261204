#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024, code-drawn with PIL).

Layout: masthead, one lead story, two rows of two stories, one full-width story,
an ALSO strip and a footer. Every picture on the page is drawn here, in code.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (24, 24, 24)
MUTED = (96, 89, 74)
RED = (163, 24, 24)
BLUE = (31, 74, 110)
GOLD = (186, 134, 33)
TEAL = (28, 102, 94)
GREEN = (46, 110, 60)
SKY = (176, 214, 235)
DARK = (52, 58, 64)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, width, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(d, text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(d, x0, y, x1, w=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


def kicker_head_body(d, x, y, w, kick, head, body, head_size=27, body_size=18):
    """Kicker + headline + body in a column starting at (x, y); returns bottom y."""
    d.text((x, y), kick, font=SANS_B(15), fill=RED)
    y += 22
    y = para(d, x, y, head, SANS_B(head_size), w, fill=INK, leading=head_size + 4)
    y += 4
    y = para(d, x, y, body, SANS(body_size), w, fill=(58, 54, 46))
    return y


# ---------------------------------------------------------------- illustrations

def ill_venezuela(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    d.ellipse([x1 - 62, y0 + 10, x1 - 18, y0 + 54], fill=(247, 203, 76))
    # runway
    d.polygon([(x0, y1 - 34), (x1, y1 - 34), (x1, y1), (x0, y1)], fill=(120, 118, 112))
    for i in range(5):
        cx = x0 + 14 + i * 34
        d.line([(cx, y1 - 17), (cx + 18, y1 - 17)], fill=(255, 255, 255), width=3)
    # plane (side view)
    px, py = x0 + 22, y0 + 62
    d.polygon([(px, py + 16), (px + 30, py + 6), (px + 150, py + 6), (px + 176, py + 14),
               (px + 150, py + 22), (px + 30, py + 22)], fill=(245, 245, 245), outline=INK)
    d.polygon([(px + 96, py + 8), (px + 128, py - 16), (px + 142, py - 16), (px + 122, py + 8)], fill=(245, 245, 245), outline=INK)
    d.polygon([(px + 150, py + 8), (px + 168, py - 12), (px + 178, py - 12), (px + 168, py + 10)], fill=(245, 245, 245), outline=INK)
    for i in range(7):
        d.ellipse([px + 40 + i * 14, py + 11, px + 46 + i * 14, py + 17], fill=BLUE)
    # flag: yellow-blue-red
    fx, fy = x0 + 18, y1 - 96
    d.line([(fx, fy), (fx, fy + 56)], fill=INK, width=3)
    d.polygon([(fx, fy), (fx + 52, fy), (fx + 52, fy + 12), (fx, fy + 12)], fill=(247, 203, 76))
    d.polygon([(fx, fy + 12), (fx + 52, fy + 12), (fx + 52, fy + 24), (fx, fy + 24)], fill=BLUE)
    d.polygon([(fx, fy + 24), (fx + 52, fy + 24), (fx + 52, fy + 36), (fx, fy + 36)], fill=RED)
    # crowd
    for i in range(6):
        cx = x0 + 92 + i * 26
        d.ellipse([cx, y1 - 62, cx + 14, y1 - 48], fill=INK)
        d.polygon([(cx - 1, y1 - 48), (cx + 15, y1 - 48), (cx + 12, y1 - 34), (cx + 2, y1 - 34)], fill=RED if i % 2 else BLUE)


def ill_sarov(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(226, 222, 210))
    # cooling tower (left)
    tx = x0 + 8
    d.polygon([(tx, y1 - 8), (tx + 12, y0 + 40), (tx + 52, y0 + 40), (tx + 64, y1 - 8)], fill=(168, 164, 152), outline=INK)
    d.ellipse([tx + 9, y0 + 30, tx + 55, y0 + 46], fill=(196, 192, 180), outline=INK)
    # smoke
    for cx, cy, r in [(tx + 32, y0 + 18, 8), (tx + 42, y0 + 8, 6), (tx + 22, y0 + 6, 5)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 140, 140))
    # atom (right, small)
    ax, ay = x0 + 88, y0 + 82
    d.ellipse([ax - 26, ay - 18, ax + 26, ay + 18], outline=BLUE, width=3)
    d.ellipse([ax - 9, ay - 28, ax + 9, ay + 28], outline=BLUE, width=3)
    d.ellipse([ax - 5, ay - 5, ax + 5, ay + 5], fill=RED)
    for px, py in [(ax - 19, ay - 12), (ax + 5, ay - 25), (ax + 21, ay + 11)]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=BLUE)
    # warning triangle
    wx, wy = x1 - 38, y1 - 36
    d.polygon([(wx, wy), (wx + 30, wy), (wx + 15, wy - 25)], fill=(247, 203, 76), outline=INK)
    d.text((wx + 11, wy - 20), "!", font=SANS_B(17), fill=INK)


def ill_fake(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(232, 228, 216))
    # two phones
    for px in (x0 + 6, x0 + 60):
        d.rounded_rectangle([px, y0 + 26, px + 46, y1 - 12], radius=8, fill=(40, 44, 52), outline=INK)
        d.rectangle([px + 5, y0 + 34, px + 41, y1 - 22], fill=(240, 244, 248))
    # speech bubbles
    d.rounded_rectangle([x0 + 11, y0 + 40, x0 + 47, y0 + 74], radius=8, fill=(255, 255, 255), outline=INK)
    d.text((x0 + 17, y0 + 48), "...", font=SANS_B(18), fill=INK)
    d.rounded_rectangle([x0 + 65, y0 + 40, x0 + 101, y0 + 74], radius=8, fill=(255, 255, 255), outline=INK)
    d.text((x0 + 71, y0 + 48), "...", font=SANS_B(18), fill=INK)
    # red cross over the right bubble
    d.line([(x0 + 65, y0 + 40), (x0 + 101, y0 + 74)], fill=RED, width=4)
    d.line([(x0 + 101, y0 + 40), (x0 + 65, y0 + 74)], fill=RED, width=4)
    # FAKE stamp, rotated
    stamp = Image.new("RGBA", (100, 36), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rectangle([2, 2, 97, 33], outline=RED, width=3)
    sd.text((12, 6), "FAKE", font=SANS_B(21), fill=RED)
    stamp = stamp.rotate(-14, expand=True, resample=Image.BICUBIC)
    img.paste(stamp, (x0 + 6, y1 - 50), stamp)


def ill_kyiv(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(219, 228, 238))
    # mall building
    d.rectangle([x0 + 12, y0 + 62, x1 - 12, y1 - 8], fill=(196, 188, 172), outline=INK)
    # broken roofline
    d.polygon([(x0 + 12, y0 + 62), (x0 + 44, y0 + 44), (x0 + 70, y0 + 62), (x0 + 96, y0 + 48),
               (x1 - 12, y0 + 62)], fill=(150, 142, 126), outline=INK)
    d.text((x0 + 34, y0 + 78), "OASIS", font=SANS_B(19), fill=INK)
    for i in range(3):
        d.rectangle([x0 + 20 + i * 28, y0 + 108, x0 + 38 + i * 28, y1 - 22], outline=INK, width=2)
    # smoke plumes
    for cx, cy, r in [(x0 + 44, y0 + 26, 12), (x0 + 62, y0 + 10, 9), (x0 + 88, y0 + 22, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 120))
    # flame
    d.polygon([(x0 + 40, y0 + 52), (x0 + 52, y0 + 30), (x0 + 64, y0 + 52)], fill=(226, 110, 26))


def ill_nvidia(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(226, 222, 210))
    # microchip, centred
    chx, chy = x0 + 33, y0 + 58
    for i in range(4):
        d.line([(chx + 8 + i * 12, chy - 10), (chx + 8 + i * 12, chy)], fill=GOLD, width=3)
        d.line([(chx + 8 + i * 12, chy + 48), (chx + 8 + i * 12, chy + 58)], fill=GOLD, width=3)
        d.line([(chx - 10, chy + 8 + i * 12), (chx, chy + 8 + i * 12)], fill=GOLD, width=3)
        d.line([(chx + 48, chy + 8 + i * 12), (chx + 58, chy + 8 + i * 12)], fill=GOLD, width=3)
    d.rectangle([chx, chy, chx + 48, chy + 48], fill=(40, 44, 52), outline=GOLD, width=2)
    d.rectangle([chx + 10, chy + 10, chx + 38, chy + 38], outline=(120, 200, 140), width=2)
    d.text((chx + 15, chy + 18), "AI", font=SANS_B(16), fill=(120, 200, 140))
    # small capitol dome above the chip
    cx = x0 + 57
    d.rectangle([cx - 22, y0 + 26, cx + 22, y0 + 44], fill=(240, 236, 226), outline=INK)
    d.pieslice([cx - 22, y0 + 8, cx + 22, y0 + 44], 180, 360, fill=(240, 236, 226), outline=INK)
    d.rectangle([cx - 2, y0 + 2, cx + 2, y0 + 12], fill=INK)


def ill_gaza(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(233, 224, 200))
    d.ellipse([x1 - 48, y0 + 8, x1 - 12, y0 + 44], fill=(247, 203, 76))
    d.line([(x0, y1 - 22), (x1, y1 - 22)], fill=(150, 132, 96), width=3)
    # tents
    for i, tx in enumerate((x0 + 10, x0 + 72)):
        col = (240, 236, 224) if i % 2 == 0 else (214, 205, 184)
        d.polygon([(tx, y1 - 22), (tx + 28, y0 + 50), (tx + 56, y1 - 22)], fill=col, outline=INK)
        d.polygon([(tx + 22, y1 - 22), (tx + 28, y1 - 42), (tx + 34, y1 - 22)], fill=(90, 84, 70))
    # blue helmets
    for hx in (x0 + 152, x0 + 182):
        d.pieslice([hx, y1 - 52, hx + 26, y1 - 26], 180, 360, fill=BLUE)
        d.rectangle([hx, y1 - 40, hx + 26, y1 - 34], fill=BLUE)
        d.rectangle([hx - 3, y1 - 34, hx + 29, y1 - 30], fill=BLUE)


# ---------------------------------------------------------------- page

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# outer double border
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)

MX = 30  # margin
RX = W - MX

# masthead
title = "THE WORLD IN ONE DAY"
tf = SERIF_B(56)
tw = d.textlength(title, font=tf)
d.text(((W - tw) / 2, 22), title, font=tf, fill=INK)
rule(d, MX, 92, RX, 3)
d.text((MX, 100), "FRIDAY, 4 DECEMBER 2026", font=SANS_B(24), fill=RED)
tag = "SIX STORIES FROM AROUND THE WORLD"
d.text((RX - d.textlength(tag, font=SANS(19)), 104), tag, font=SANS(19), fill=MUTED)
rule(d, MX, 132, RX, 1)

# ---- lead: Venezuela (full width) ----
y = 142
d.text((MX, y), "VENEZUELA", font=SANS_B(15), fill=RED)
y += 22
y = para(d, MX, y, "GONZÁLEZ COMES HOME", SANS_B(38), 600, leading=42)
y += 2
para(d, MX, y, "Exiled opposition leader Edmundo González, 77, lands in Venezuela "
     "after two years in Spain, following Maduro's removal from power. "
     "Crowds chant “elections now” as Nobel laureate María Corina Machado greets him.",
     SANS(20), 600)
ill_venezuela(d, 660, 142, RX, 312)
rule(d, MX, 322, RX, 2)

# ---- row 2: Sarov | fake transcript ----
y = 334
d.line([(512, 334), (512, 512)], fill=INK, width=1)
kicker_head_body(d, MX, y, 340,
                 "RUSSIA",
                 "FIVE DEAD AT NUCLEAR SITE",
                 "A fire during an unspecified incident at the Federal Nuclear "
                 "Center in Sarov kills five staff. Radiation is normal, "
                 "officials say; no threat to the public.",
                 head_size=26, body_size=16)
ill_sarov(d, 382, 334, 500, 512)
kicker_head_body(d, 528, y, 340,
                 "EUROPE",
                 "KREMLIN'S FAKE TRANSCRIPT",
                 "Moscow reads out a bogus transcript of a purported "
                 "Macron–Burnham call. Lavrov calls it authentic; Paris and "
                 "London say fake; France summons the envoy.",
                 head_size=26, body_size=16)
ill_fake(d, 880, 334, 994, 512)
rule(d, MX, 522, RX, 2)

# ---- row 3: Kyiv mall | Nvidia ----
y = 534
d.line([(512, 534), (512, 712)], fill=INK, width=1)
kicker_head_body(d, MX, y, 340,
                 "UKRAINE",
                 "KYIV MALL HIT, THIRD DAY",
                 "A Russian drone hits the roof of the Oasis mall in Obolon: "
                 "4 killed at the mall, 26 wounded. Three days of daytime "
                 "strikes have left 33 civilians dead.",
                 head_size=26, body_size=16)
ill_kyiv(d, 382, 534, 500, 712)
kicker_head_body(d, 528, y, 340,
                 "UNITED STATES",
                 "NVIDIA CHIEF GRILLED",
                 "Jensen Huang tells the US Senate Banking Committee that "
                 "Nvidia chips were improperly smuggled into China. President "
                 "Trump defends him the next day.",
                 head_size=26, body_size=16)
ill_nvidia(d, 880, 534, 994, 712)
rule(d, MX, 722, RX, 2)

# ---- row 4: Gaza (full width) ----
y = 734
d.text((MX, y), "GAZA", font=SANS_B(15), fill=RED)
y += 22
y = para(d, MX, y, "500 TROOPS FOR GAZA IN 60 DAYS", SANS_B(28), 700, leading=32)
y += 2
para(d, MX, y, "US Maj. Gen. Jasper Jeffers says up to 500 international "
     "stabilization troops could enter Gaza within 60 days, starting in Rafah. "
     "Morocco, Kosovo and Albania will contribute; the force could grow to 20,000.",
     SANS(18), 700)
ill_gaza(d, 760, 734, RX, 862)
rule(d, MX, 872, RX, 2)

# ---- ALSO strip ----
y = 884
d.text((MX, y), "ALSO:", font=SANS_B(15), fill=RED)
y += 22
also = [
    ("HOUTHI STRIKE — ", "Houthis hit a Saudi base, killing Syria's navy chief and three officers."),
    ("PAPUA UNREST — ", "Death toll rises to 62 after a dormitory attack."),
    ("BITCOIN SLIDES — ", "Falls to about $50,000, its sharpest daily sell-off in four years."),
    ("STRAIT OF HORMUZ — ", "Iran claims three tankers hit mines; oil nears $95 (unverified)."),
]
cy = y
for i, (lead, rest) in enumerate(also):
    cx = MX + (i % 2) * 482
    row = i // 2
    yy = cy + row * 38
    d.text((cx, yy), lead, font=SANS_B(15), fill=INK)
    lw = d.textlength(lead, font=SANS_B(15))
    para(d, cx + lw, yy, rest, SANS(15), 482 - lw - 8, leading=18)
rule(d, MX, 988, RX, 1)
d.text((MX, 992), "THE WORLD IN ONE DAY · FRIDAY 4 DECEMBER 2026 · DRAWN BY CODE FOR MAKE.FUN",
       font=SANS(11), fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
