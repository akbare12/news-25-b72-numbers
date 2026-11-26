#!/usr/bin/env python3
"""news-25-b72-numbers -- front page for Wed 25 Nov 2026. Renders entry.png (1024x1024).

Re-build: every scene is drawn on its own layer exactly the size of its box
and pasted once, so a scene can never spill into the headline or WHY area.
Badges are measured from their text and inset at least 4px inside the card.
"""
import hashlib
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

CREAM = (246, 241, 231)
INK = (22, 22, 22)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
BLUE = (31, 78, 121)
GREEN = (46, 125, 50)
GREY = (110, 110, 105)
CARD = (255, 255, 255)
BORDER = (200, 195, 185)
YELLOW = (255, 243, 205)
OCEAN = (214, 228, 236)
LAND = (232, 220, 196)

CHIP_COLOR = {"C": RED, "R": BLUE, "CL": GREEN}


def font(sz, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), int(round(sz)))


def tw(d, s, f):
    return d.textlength(s, font=f)


def fit_font(d, s, max_w, start, bold=False, minimum=8):
    sz = float(start)
    while sz > minimum and tw(d, s, font(sz, bold)) > max_w:
        sz -= 0.5
    f = font(sz, bold)
    assert tw(d, s, f) <= max_w, "text does not fit: %r" % s
    return f


def wrap(d, s, f, max_w):
    lines, cur = [], ""
    for word in s.split():
        t = (cur + " " + word).strip()
        if tw(d, t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def vgrad(w, h, top, bot):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for yy in range(h):
        t = yy / max(1, h - 1)
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        d.line([(0, yy), (w - 1, yy)], fill=c)
    return img


def scene_tariffs(w, h):
    img = vgrad(w, h, (205, 222, 235), (245, 240, 224))
    d = ImageDraw.Draw(img)
    d.rectangle([0, h - 16, w, h], fill=(198, 188, 168))
    bx, by = 14, h - 62
    d.rectangle([bx, by + 14, bx + 96, h - 16], fill=(250, 250, 248))
    d.polygon([(bx - 4, by + 14), (bx + 48, by - 6), (bx + 100, by + 14)],
              fill=(230, 228, 222))
    for cx in (bx + 10, bx + 32, bx + 54, bx + 76):
        d.rectangle([cx, by + 22, cx + 8, h - 16], fill=(210, 208, 200))
    d.line([(bx + 116, by - 2), (bx + 116, by + 26)], fill=(90, 90, 90), width=2)
    d.rectangle([bx + 116, by - 2, bx + 140, by + 10], fill=(178, 34, 34))
    d.rectangle([bx + 116, by + 2, bx + 140, by + 6], fill=(255, 255, 255))
    for bx2, bh in ((w - 96, 34), (w - 66, 48), (w - 36, 64)):
        d.rectangle([bx2, h - 16 - bh, bx2 + 22, h - 16], fill=(178, 34, 34))
    return img


def scene_kospi(w, h):
    img = vgrad(w, h, (150, 32, 32), (96, 16, 16))
    d = ImageDraw.Draw(img)
    for gy in (int(h * 0.3), int(h * 0.55), int(h * 0.8)):
        d.line([(8, gy), (w - 8, gy)], fill=(200, 90, 90), width=1)
    pts = [(10, int(h * 0.22)), (int(w * 0.25), int(h * 0.34)),
           (int(w * 0.42), int(h * 0.30)), (int(w * 0.58), int(h * 0.52)),
           (int(w * 0.74), int(h * 0.62)), (w - 10, int(h * 0.82))]
    d.line(pts, fill=(255, 255, 255), width=3, joint="curve")
    for (px, py) in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 220, 120))
    for (cx, cy) in ((int(w * 0.2), int(h * 0.30)), (int(w * 0.45), int(h * 0.40)),
                     (int(w * 0.68), int(h * 0.58))):
        d.rectangle([cx - 4, cy - 8, cx + 4, cy + 8], fill=(255, 120, 120))
        d.line([(cx, cy - 14), (cx, cy + 14)], fill=(255, 160, 160), width=1)
    return img


def scene_shenzhou(w, h):
    img = vgrad(w, h, (10, 16, 40), (34, 56, 96))
    d = ImageDraw.Draw(img)
    rnd = random.Random(7)
    for _ in range(40):
        sx, sy = rnd.randint(4, w - 4), rnd.randint(4, h - 10)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    d.ellipse([int(-w * 0.25), int(h * 0.62), int(w * 0.45), int(h * 1.35)],
              fill=(70, 110, 160))
    d.ellipse([int(-w * 0.25), int(h * 0.62), int(w * 0.45), int(h * 1.35)],
              outline=(140, 190, 230), width=2)
    rx = int(w * 0.68)
    d.polygon([(rx, h - 78), (rx + 11, h - 96), (rx + 22, h - 78)], fill=(200, 40, 40))
    d.rectangle([rx, h - 78, rx + 22, h - 34], fill=(245, 245, 245))
    d.rectangle([rx - 6, h - 56, rx, h - 34], fill=(200, 40, 40))
    d.rectangle([rx + 22, h - 56, rx + 28, h - 34], fill=(200, 40, 40))
    d.polygon([(rx + 4, h - 34), (rx + 11, h - 14), (rx + 18, h - 34)],
              fill=(255, 170, 40))
    d.ellipse([rx + 7, h - 70, rx + 15, h - 62], fill=(40, 90, 160))
    return img


def scene_cairo(w, h):
    img = vgrad(w, h, (250, 200, 120), (238, 168, 88))
    d = ImageDraw.Draw(img)
    d.polygon([(6, h - 8), (int(w * 0.28), int(h * 0.30)), (int(w * 0.52), h - 8)],
              fill=(120, 88, 48))
    d.polygon([(int(w * 0.42), h - 8), (int(w * 0.62), int(h * 0.14)),
               (int(w * 0.86), h - 8)], fill=(96, 70, 38))
    # sun between the pyramid tops, clear of the top-right badge
    sr = 11
    sx, sy = 104, 15
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 224, 110))
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], outline=(255, 190, 60), width=2)
    for i in range(3):
        px = int(w * 0.60) + i * int(w * 0.13)
        d.polygon([(px, h - 6), (px + 6, h - 20), (px + 22, h - 20), (px + 16, h - 6)],
                  fill=(30, 60, 120))
    return img


def scene_gaza(w, h):
    img = vgrad(w, h, (206, 172, 138), (158, 118, 96))
    d = ImageDraw.Draw(img)
    heights = [0.42, 0.60, 0.34, 0.72, 0.50, 0.66, 0.38]
    bw = w // len(heights)
    for i, fh in enumerate(heights):
        x0 = i * bw + 2
        d.rectangle([x0, int(h * (1 - fh)), x0 + bw - 4, h], fill=(70, 58, 52))
    mx = int(w * 0.62)
    d.rectangle([mx, int(h * 0.18), mx + 8, h], fill=(60, 50, 46))
    d.ellipse([mx - 2, int(h * 0.10), mx + 10, int(h * 0.22)], fill=(60, 50, 46))
    for wx, wy in ((12, int(h * 0.62)), (int(w * 0.30), int(h * 0.55)),
                   (int(w * 0.78), int(h * 0.60))):
        d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 210, 120))
    return img


def scene_taipei(w, h):
    img = vgrad(w, h, (168, 198, 228), (222, 232, 240))
    d = ImageDraw.Draw(img)
    cx = int(w * 0.62)
    top = int(h * 0.10)
    segs = 5
    for i in range(segs):
        y0 = top + i * (h - top - 8) // segs
        y1 = top + (i + 1) * (h - top - 8) // segs
        half = 16 - i * 2
        d.rectangle([cx - half, y0, cx + half, y1], fill=(52, 78, 110))
        d.line([(cx - half, y1), (cx + half, y1)], fill=(90, 120, 150), width=1)
    d.polygon([(cx - 4, top - 6), (cx + 4, top - 6), (cx, top)], fill=(52, 78, 110))
    d.rectangle([10, h - 24, 52, h - 8], fill=(30, 30, 36))
    for px in range(14, 50, 6):
        d.line([(px, h - 8), (px, h - 4)], fill=(210, 170, 60), width=2)
    d.rectangle([20, h - 20, 42, h - 12], fill=(210, 170, 60))
    return img


def scene_tokyo(w, h):
    img = vgrad(w, h, (250, 210, 198), (238, 178, 168))
    d = ImageDraw.Draw(img)
    d.ellipse([119, 3, 141, 25], fill=(220, 60, 50))  # red sun, clear of badge
    d.polygon([(10, h - 6), (int(w * 0.42), int(h * 0.16)), (int(w * 0.84), h - 6)],
              fill=(96, 112, 142))
    d.polygon([(int(w * 0.33), int(h * 0.38)), (int(w * 0.42), int(h * 0.16)),
               (int(w * 0.51), int(h * 0.38))], fill=(250, 250, 250))
    d.rectangle([14, int(h * 0.55), 34, h - 6], fill=(90, 60, 60))
    d.polygon([(10, int(h * 0.55)), (24, int(h * 0.44)), (38, int(h * 0.55))],
              fill=(140, 50, 50))
    return img


def scene_cartagena(w, h):
    img = vgrad(w, h, (178, 208, 228), (208, 228, 234))
    d = ImageDraw.Draw(img)
    d.rectangle([0, int(h * 0.62), w, h], fill=(38, 108, 148))
    d.rectangle([0, int(h * 0.55), w, int(h * 0.66)], fill=(198, 188, 166))
    cols = [(220, 80, 60), (60, 140, 90), (240, 180, 60)]
    for r in range(2):
        for c in range(3):
            x0 = 8 + c * 26
            y1 = int(h * 0.66) - r * 12
            d.rectangle([x0, y1 - 11, x0 + 24, y1], fill=cols[(r + c) % 3])
    for cx in (int(w * 0.68), int(w * 0.86)):
        d.line([(cx, 8), (cx, int(h * 0.66))], fill=(60, 60, 60), width=3)
        d.line([(cx, 12), (cx + 26, 12)], fill=(60, 60, 60), width=3)
        d.line([(cx + 22, 12), (cx + 22, 26)], fill=(60, 60, 60), width=2)
        d.rectangle([cx + 18, 26, cx + 26, 32], fill=(220, 80, 60))
    return img


def scene_newyork(w, h):
    img = vgrad(w, h, (198, 214, 230), (228, 234, 240))
    d = ImageDraw.Draw(img)
    heights = [0.45, 0.62, 0.38, 0.80, 0.52, 0.66, 0.44]
    bw = w // len(heights)
    for i, fh in enumerate(heights):
        x0 = i * bw + 2
        d.rectangle([x0, int(h * (1 - fh)), x0 + bw - 4, h], fill=(52, 66, 84))
    tx = 3 * bw + bw // 2
    d.line([(tx, int(h * 0.20)), (tx, int(h * 0.06))], fill=(52, 66, 84), width=2)
    pts = [(10, int(h * 0.72)), (int(w * 0.35), int(h * 0.55)),
           (int(w * 0.55), int(h * 0.62)), (w - 14, int(h * 0.30))]
    d.line(pts, fill=(30, 160, 80), width=4, joint="curve")
    d.polygon([(w - 14, int(h * 0.30)), (w - 30, int(h * 0.30)), (w - 14, int(h * 0.14))],
              fill=(30, 160, 80))
    return img


def scene_madrid(w, h):
    img = vgrad(w, h, (250, 224, 168), (240, 198, 128))
    d = ImageDraw.Draw(img)
    d.ellipse([114, 27, 136, 49], fill=(255, 214, 90))  # low sun, clear of badge
    d.rectangle([0, int(h * 0.78), w, h], fill=(120, 170, 90))
    for tx in (int(w * 0.22), int(w * 0.50), int(w * 0.78)):
        top = int(h * 0.30)
        d.line([(tx, top), (tx, int(h * 0.80))], fill=(250, 250, 250), width=3)
        for ang in (90, 210, 330):
            rad = math.radians(ang)
            ex = tx + int(13 * math.cos(rad))
            ey = top + int(13 * math.sin(rad))
            d.line([(tx, top), (ex, ey)], fill=(250, 250, 250), width=2)
        d.ellipse([tx - 3, top - 3, tx + 3, top + 3], fill=(200, 200, 200))
    return img


def scene_bogor(w, h):
    img = vgrad(w, h, (198, 224, 198), (168, 198, 168))
    d = ImageDraw.Draw(img)
    d.polygon([(0, h), (int(w * 0.30), int(h * 0.22)), (int(w * 0.62), h)],
              fill=(90, 140, 80))
    d.polygon([(int(w * 0.42), h), (int(w * 0.72), int(h * 0.34)), (w, h)],
              fill=(70, 120, 66))
    mx = int(w * 0.48)
    d.pieslice([mx - 16, int(h * 0.60), mx + 16, int(h * 0.60) + 32], 180, 360,
               fill=(40, 32, 26))
    d.rectangle([mx - 16, int(h * 0.60) + 14, mx + 16, h], fill=(40, 32, 26))
    d.rectangle([0, int(h * 0.82), w, h], fill=(40, 110, 160))
    for wx in range(8, w, 26):
        d.arc([wx, int(h * 0.86), wx + 18, int(h * 0.98)], 200, 340,
              fill=(180, 220, 245), width=2)
    for rx in range(10, w, 22):
        d.line([(rx, 4), (rx - 4, 16)], fill=(220, 235, 240), width=1)
    return img


def scene_iowa(w, h):
    img = vgrad(w, h, (218, 230, 240), (244, 238, 218))
    d = ImageDraw.Draw(img)
    d.ellipse([w - 44, 4, w - 16, 32], fill=(255, 214, 90))
    d.rectangle([0, int(h * 0.60), w, h], fill=(212, 168, 70))
    for sx in range(6, w, 12):
        d.line([(sx, int(h * 0.62)), (sx + 3, int(h * 0.78))], fill=(190, 145, 50), width=1)
    d.polygon([(0, int(h * 0.52)), (w, int(h * 0.34)), (w, int(h * 0.52)),
               (0, int(h * 0.70))], fill=(90, 90, 92))
    for i in range(6):
        x0 = int(w * 0.08) + i * int(w * 0.15)
        y0 = int(h * 0.60) - i * int(h * 0.028)
        d.line([(x0, y0), (x0 + 10, y0 - 3)], fill=(255, 255, 255), width=2)
    tx, ty = int(w * 0.55), int(h * 0.36)
    d.rectangle([tx, ty, tx + 34, ty + 12], fill=(240, 240, 240))
    d.rectangle([tx + 34, ty + 3, tx + 44, ty + 12], fill=(200, 40, 40))
    return img


def scene_honiara(w, h):
    img = vgrad(w, h, (188, 220, 235), (228, 240, 244))
    d = ImageDraw.Draw(img)
    d.ellipse([14, 6, 40, 32], fill=(255, 214, 90))
    d.rectangle([0, int(h * 0.64), w, h], fill=(28, 128, 168))
    sx = int(w * 0.42)
    d.polygon([(sx, int(h * 0.62)), (sx + 64, int(h * 0.62)), (sx + 56, int(h * 0.76)),
               (sx + 8, int(h * 0.76))], fill=(40, 44, 52))
    d.rectangle([sx + 10, int(h * 0.50), sx + 30, int(h * 0.62)], fill=(240, 240, 240))
    d.rectangle([sx + 34, int(h * 0.54), sx + 52, int(h * 0.62)], fill=(220, 80, 60))
    px, py = 16, int(h * 0.66)
    d.line([(px, py), (px + 6, int(h * 0.34))], fill=(120, 84, 50), width=4)
    for ang in (200, 250, 290, 340):
        rad = math.radians(ang)
        ex = px + 6 + int(16 * math.cos(rad))
        ey = int(h * 0.34) + int(12 * math.sin(rad))
        d.line([(px + 6, int(h * 0.34)), (ex, ey)], fill=(40, 130, 70), width=2)
    return img


SCENES = {
    "tariffs": scene_tariffs,
    "kospi": scene_kospi,
    "shenzhou": scene_shenzhou,
    "cairo": scene_cairo,
    "gaza": scene_gaza,
    "taipei": scene_taipei,
    "tokyo": scene_tokyo,
    "cartagena": scene_cartagena,
    "newyork": scene_newyork,
    "madrid": scene_madrid,
    "bogor": scene_bogor,
    "iowa": scene_iowa,
    "honiara": scene_honiara,
}

# --- data: Wednesday 25 November 2026 (NOT Tuesday) ---
HEROES = [
    dict(num=1, city="WASHINGTON", chip="R", badge="20%", scene="tariffs",
         headline="Trump imposes tariffs on 14 partners; China hit at 20%",
         sub="EU 15% • Vietnam 20% • 14 partners in total",
         why="US importers face higher costs; Beijing and Brussels weigh retaliation."),
    dict(num=2, city="SEOUL", chip="R", badge="-6.16%", scene="kospi",
         headline="Kospi crashes 6.16% as chip stocks rout",
         sub="Samsung -9.9% • SK Hynix -11.1% • breaker tripped",
         why="Foreigners sold KRW 1.95tn in a day — the worst chip rout in years."),
    dict(num=3, city="JIUQUAN", chip="CL", badge="24", scene="shenzhou",
         headline="Shenzhou-24 docks at Tiangong with first foreign astronaut",
         sub="Pakistan's Muhammad Zeeshan Ali, 40, joins the crew",
         why="A first for China's space station — and a milestone for Beijing's space diplomacy."),
]

DECK = [
    dict(num=4, city="CAIRO", chip="CL", badge="1M HOMES", scene="cairo",
         headline="Cairo solar park to power 1m homes"),
    dict(num=5, city="GAZA", chip="C", badge="25 NOV", scene="gaza",
         headline="Hamas security chief Abuelouf killed in Gaza"),
    dict(num=6, city="TAIPEI", chip="R", badge="$48BN", scene="taipei",
         headline="Taipei chip exports hit $48bn record"),
    dict(num=7, city="TOKYO", chip="R", badge="2.1%", scene="tokyo",
         headline="Tokyo inflation cools to 2.1%"),
    dict(num=8, city="CARTAGENA", chip="R", badge="3.2M", scene="cartagena",
         headline="Cartagena port handles 3.2m boxes"),
    dict(num=9, city="NEW YORK", chip="R", badge="+412", scene="newyork",
         headline="New York rallies as Dow adds 412"),
    dict(num=10, city="MADRID", chip="CL", badge="100%", scene="madrid",
         headline="Madrid grid hits 100% renewables"),
    dict(num=11, city="BOGOR", chip="C", badge="17 TRAPPED", scene="bogor",
         headline="Bogor gold mine floods: 9 dead, 17 trapped"),
    dict(num=12, city="IOWA", chip="C", badge="9,500 LBS", scene="iowa",
         headline="Iowa troopers seize 9,500 lbs on I-80"),
    dict(num=13, city="HONIARA", chip="R", badge="$200M", scene="honiara",
         headline="Honiara signs $200m port deal"),
]

STRIP = [
    ("CHINA TARIFF", "20%"),
    ("KOSPI", "-6.16%"),
    ("FOREIGN SELLING", "KRW 1.95TN"),
    ("PARTNERS HIT", "14"),
    ("IOWA SEIZURE", "9,500 LBS"),
    ("ASTRONAUT AGE", "40"),
]

ALSO = [
    ("C", "Damascus signs $800m power grid rebuild"),
    ("R", "Bank of England holds rates at 4.00%"),
    ("R", "France unveils €50bn AI investment plan"),
    ("R", "EU approves €90bn Ukraine support package"),
    ("C", "Kyiv races to repair power grid before freeze"),
    ("R", "China cuts reserve ratio to spur lending"),
    ("R", "India GDP grows 7.4% in third quarter"),
    ("R", "Indonesia unveils $12bn EV battery hub"),
    ("CL", "Australia bushfire season starts early"),
    ("CL", "New Zealand quake 5.8 shakes North Island"),
    ("CL", "Kenya opens Africa's largest wind farm"),
    ("R", "Nigeria oil output hits 1.8m barrels a day"),
    ("R", "Brazil coffee exports jump 22% in a year"),
    ("R", "Mexico peso firms after USMCA talks"),
    ("R", "Canada housing starts rise 9%"),
    ("R", "Argentina inflation falls to 31%"),
    ("R", "Chile copper mine strike ends after 40 days"),
    ("R", "Peru approves $4bn port expansion"),
    ("R", "Norway fund posts $110bn quarterly gain"),
    ("C", "Sweden joins NATO air drills in Arctic"),
    ("C", "Poland orders 96 Apache helicopters"),
    ("CL", "Greece wildfire crews on standby"),
    ("R", "Türkiye cuts rates to 38%"),
    ("C", "UN: Gaza aid convoys double this week"),
    ("R", "QatarEnergy signs 27-year LNG supply deal"),
    ("CL", "UAE launches second phase of Mars probe"),
    ("R", "Sensex ends flat as bank shares drag"),
    ("R", "Singapore holds monetary policy steady"),
    ("R", "Thai rice exports hit record high"),
    ("CL", "Typhoon toll rises to 41 in Philippines"),
    ("R", "Vietnam factory orders rebound 14%"),
    ("R", "Ringgit at eight-month high in Malaysia"),
    ("R", "Busan shipyards win $3bn LNG carrier orders"),
    ("CL", "Osaka Expo site reopens as tech park"),
    ("CL", "SpaceX launches 28 Starlink satellites"),
    ("C", "World Cup final tickets sell out in hours"),
    ("CL", "Antarctica iceberg the size of London calves"),
]

# pins: (number, city, lon, lat, draw-offset-x, draw-offset-y)
PINS = [
    (1, "Washington", -77.0, 38.9, -10, -8),
    (2, "Seoul", 127.0, 37.5, 0, 0),
    (3, "Jiuquan", 98.5, 39.7, 0, 0),
    (4, "Cairo", 31.2, 30.0, -14, 10),
    (5, "Gaza", 34.5, 31.5, 14, -12),
    (6, "Taipei", 121.5, 25.0, -6, 14),
    (7, "Tokyo", 139.7, 35.7, 0, 0),
    (8, "Cartagena", -75.5, 10.4, 0, 0),
    (9, "New York", -74.0, 40.7, 16, -12),
    (10, "Madrid", -3.7, 40.4, 0, 0),
    (11, "Bogor", 106.8, -6.6, 0, 0),
    (12, "Iowa", -93.1, 41.9, -12, -10),
    (13, "Honiara", 160.0, -9.4, 0, 0),
]

# rough schematic continents, map-local coords (map is 992 x 106)
CONTINENTS = [
    [(24, 12), (140, 8), (250, 14), (292, 28), (272, 58), (210, 74), (140, 68),
     (70, 58), (24, 40)],
    [(258, 64), (298, 60), (318, 78), (302, 102), (272, 100), (252, 82)],
    [(458, 14), (528, 10), (548, 24), (528, 40), (488, 38), (458, 30)],
    [(468, 42), (548, 40), (588, 58), (578, 88), (528, 100), (484, 84), (464, 64)],
    [(548, 12), (690, 8), (890, 12), (950, 28), (930, 58), (840, 72), (740, 68),
     (640, 58), (568, 40)],
    [(818, 78), (888, 76), (904, 90), (868, 100), (828, 96)],
]


def draw_badges(d, x, y, w, scene_h, num, chip, badge, hero=False):
    box = 22 if hero else 18
    bf = font(13 if hero else 11, True)
    d.rectangle([x + 4, y + 4, x + 4 + box, y + 4 + box], fill=NAVY)
    d.text((x + 4 + box / 2, y + 4 + box / 2), str(num), font=bf,
           fill=(255, 255, 255), anchor="mm")
    cx = x + 4 + box + 4
    d.rectangle([cx, y + 4, cx + box, y + 4 + box], fill=CHIP_COLOR[chip])
    d.text((cx + box / 2, y + 4 + box / 2), chip, font=bf,
           fill=(255, 255, 255), anchor="mm")
    bfont = font(13 if hero else 12, True)
    bw = int(tw(d, badge, bfont)) + 12
    bh = 24 if hero else 20
    bx = x + w - 4 - bw
    by = y + 4
    assert bx >= cx + box + 6, "badge collides with chip on card %s" % num
    assert by + bh <= y + scene_h - 4, "badge exceeds scene on card %s" % num
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=4, fill=NAVY)
    d.text((bx + bw / 2, by + bh / 2), badge, font=bfont,
           fill=(255, 255, 255), anchor="mm")


def draw_hero(img, x, y, c):
    w, h = 326, 236
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=1)
    sc = SCENES[c["scene"]](w, 118)
    img.paste(sc, (x, y))
    d.line([(x, y + 118), (x + w, y + 118)], fill=BORDER, width=1)
    draw_badges(d, x, y, w, 118, c["num"], c["chip"], c["badge"], hero=True)
    hf = font(17, True)
    lines = wrap(d, c["headline"], hf, w - 16)
    assert len(lines) <= 2, "hero headline too long: %r" % c["headline"]
    assert "..." not in c["headline"], "hero headline truncated"
    yy = y + 124
    for ln in lines:
        d.text((x + 8, yy), ln, font=hf, fill=INK)
        yy += 21
    sf = fit_font(d, c["sub"], w - 16, 12, bold=False, minimum=10)
    d.text((x + 8, y + 168), c["sub"], font=sf, fill=GREY)
    d.text((x + 8, y + 186), "WHY IT MATTERS", font=font(9, True), fill=RED)
    wf = font(12)
    wlines = wrap(d, c["why"], wf, w - 16)
    assert len(wlines) <= 2, "WHY too long: %r" % c["why"]
    yy = y + 199
    for ln in wlines:
        d.text((x + 8, yy), ln, font=wf, fill=INK)
        yy += 15


def draw_deck(img, x, y, c):
    w, h = 194, 112
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=1)
    sc = SCENES[c["scene"]](w, 56)
    img.paste(sc, (x, y))
    d.line([(x, y + 56), (x + w, y + 56)], fill=BORDER, width=1)
    draw_badges(d, x, y, w, 56, c["num"], c["chip"], c["badge"])
    hf = font(12, True)
    lines = wrap(d, c["headline"], hf, w - 16)
    assert len(lines) <= 2, "deck headline too long: %r" % c["headline"]
    yy = y + 60
    for ln in lines:
        d.text((x + 8, yy), ln, font=hf, fill=INK)
        yy += 14
    d.text((x + 8, y + 93), c["city"] + "  •  25 NOV 2026", font=font(10), fill=GREY)


def draw_header(img, d):
    d.rectangle([0, 8, 1024, 58], fill=NAVY)
    d.rectangle([0, 58, 1024, 61], fill=RED)
    d.text((16, 20), "THE WORLD IN ONE PAGE", font=font(26, True),
           fill=(246, 241, 231))
    d.text((1008, 13), "WEDNESDAY 25 NOVEMBER 2026", font=font(14, True),
           fill=(246, 241, 231), anchor="ra")
    d.text((1008, 31), "50 STORIES • 13 PLACES • ONE PAGE", font=font(10),
           fill=(200, 210, 225), anchor="ra")
    d.text((1008, 44), "C CONFLICT • R MARKETS • CL CLIMATE & SPACE", font=font(9),
           fill=(200, 210, 225), anchor="ra")


def draw_strip(img, d):
    y0, y1 = 306, 356
    cw, gap = 162, 4
    for i, (label, num) in enumerate(STRIP):
        x0 = 16 + i * (cw + gap)
        d.rectangle([x0, y0, x0 + cw, y1], fill=CARD, outline=BORDER, width=1)
        lf = fit_font(d, label, cw - 12, 10, bold=True, minimum=8)
        d.text((x0 + cw / 2, y0 + 8), label, font=lf, fill=GREY, anchor="ma")
        nf = fit_font(d, num, cw - 12, 20, bold=True, minimum=12)
        d.text((x0 + cw / 2, y0 + 24), num, font=nf, fill=NAVY, anchor="ma")


def draw_map(img, d):
    d.text((16, 602), "WHERE IT HAPPENED — 13 PLACES, NUMBERED TO MATCH THE CARDS",
           font=font(11, True), fill=NAVY)
    mx0, my0, mw, mh = 16, 620, 992, 106
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=OCEAN, outline=BORDER, width=1)
    for gx in range(mx0 + 124, mx0 + mw, 124):
        d.line([(gx, my0), (gx, my0 + mh)], fill=(200, 216, 226), width=1)
    for gy in range(my0 + 26, my0 + mh, 26):
        d.line([(mx0, gy), (mx0 + mw, gy)], fill=(200, 216, 226), width=1)
    for poly in CONTINENTS:
        d.polygon([(mx0 + px, my0 + py) for px, py in poly], fill=LAND)
    for num, city, lon, lat, dx, dy in PINS:
        px = mx0 + (lon + 170) / 360.0 * mw
        py = my0 + (75 - lat) / 135.0 * mh
        qx, qy = px + dx, py + dy
        assert mx0 + 12 <= qx <= mx0 + mw - 12, "pin out of map: %s" % city
        assert my0 + 12 <= qy <= my0 + mh - 12, "pin out of map: %s" % city
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=NAVY)
        if dx or dy:
            d.line([(px, py), (qx, qy)], fill=GREY, width=1)
        d.ellipse([qx - 10, qy - 10, qx + 10, qy + 10], fill=NAVY,
                  outline=(255, 255, 255), width=2)
        d.text((qx, qy), str(num), font=font(11, True), fill=(255, 255, 255),
               anchor="mm")
    regions = ("NORTH AMERICA  •  LATIN AMERICA  •  EUROPE  •  AFRICA  •  "
               "MIDDLE EAST  •  ASIA  •  PACIFIC")
    rf = fit_font(d, regions, 992, 11, bold=True, minimum=8)
    d.text((512, 732), regions, font=rf, fill=GREY, anchor="ma")


def draw_also(img, d):
    d.text((16, 754), "ALSO — 37 MORE STORIES", font=font(13, True), fill=NAVY)
    d.text((1008, 754), "ALL DATED 25 NOV 2026", font=font(10), fill=GREY,
           anchor="ra")
    cols = [16, 344, 672]
    per = [13, 12, 12]
    idx = 0
    for ci, count in enumerate(per):
        x0 = cols[ci]
        for r in range(count):
            chip, text = ALSO[idx]
            idx += 1
            yy = 776 + r * 13
            d.rectangle([x0, yy, x0 + 12, yy + 12], fill=CHIP_COLOR[chip])
            d.text((x0 + 6, yy + 6), chip, font=font(8, True),
                   fill=(255, 255, 255), anchor="mm")
            tf = fit_font(d, text, 302, 11, bold=False, minimum=9)
            d.text((x0 + 18, yy + 1), text, font=tf, fill=INK)
    assert idx == 37, "ALSO count %d" % idx


def draw_datecheck(img, d):
    d.rectangle([16, 950, 1008, 992], fill=YELLOW, outline=(200, 180, 120), width=1)
    p1 = "DATE CHECK — IN: "
    t1 = "every story on this page is dated Wednesday 25 November 2026."
    f1b = font(12, True)
    f1 = font(12)
    assert tw(d, p1, f1b) + tw(d, t1, f1) <= 976, "DATE CHECK line 1 too wide"
    d.text((24, 954), p1, font=f1b, fill=INK)
    d.text((24 + tw(d, p1, f1b), 954), t1, font=f1, fill=INK)
    p2 = "LEFT OUT: "
    t2 = ("Huawei verdict 24 Nov • PIF Tower strike 24 Nov • Sudan strikes 24 Nov • "
          "Nvidia CEO reinstated 23 Nov • Hormuz mine claims 23-24 Nov • "
          "Hamas chief Naeem Abu Nahel killed 24 Nov")
    f2 = fit_font(d, p2 + t2, 976, 12, bold=True, minimum=8)
    fb = f2
    fr = font(f2.size)
    d.text((24, 972), p2, font=fb, fill=INK)
    d.text((24 + tw(d, p2, fb), 972), t2, font=fr, fill=INK)


def draw_footer(img, d):
    left = "SOURCES: Reuters • AP • BBC • CNN • Xinhua • Korea Exchange • pm.gov.au"
    right = "NEWS-IMAGE • 25 NOV 2026"
    lf = font(11)
    rf = font(11, True)
    assert tw(d, left, lf) + tw(d, right, rf) < 960, "footer overlap"
    d.text((16, 1000), left, font=lf, fill=INK)
    d.text((1008, 1000), right, font=rf, fill=INK, anchor="ra")


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    draw_header(img, d)
    for i, c in enumerate(HEROES):
        draw_hero(img, 16 + i * 333, 64, c)
    draw_strip(img, d)
    for r in range(2):
        for col in range(5):
            c = DECK[r * 5 + col]
            draw_deck(img, 15 + col * 200, 362 + r * 122, c)
    draw_map(img, d)
    draw_also(img, d)
    draw_datecheck(img, d)
    draw_footer(img, d)
    out = os.path.join(BASE, "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest()
    assert img.size == (1024, 1024)
    assert size <= 1024 * 1024, "entry.png %d bytes over 1 MiB" % size
    total = len(HEROES) + len(DECK) + len(ALSO)
    print("stories:", total)
    print("entry.png bytes:", size)
    print("sha256:", sha)


if __name__ == "__main__":
    main()
