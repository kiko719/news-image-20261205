#!/usr/bin/env python3
"""news-image-20261205 — Saturday 5 December 2026 frontpage.

Draws entry.png (1024x1024, <=1 MiB) from scratch with PIL:
39 dated stories, 10 regions, 3 hero cards + 10 grid cards +
26 one-line briefs, UTC timeline, world map with 13 numbered pins,
DATE CHECK strip, HOW SURE legend.

Hero is Bitcoin below $50,000 (#3, CONFIRMED) — NOT the Hormuz
claim (#1, IRGC claim, unverified, hero'd already in news-30).
Hormuz sits in the grid as a CLAIM card. Kyiv toll written
"13-14" (conflicting sources); Papua toll attributed to Polri;
Brent given no raw number (front-month only, no contract);
scheduled Sat 5 Dec items (Miami, Fort Hood, Coromoto) are
labelled SCHEDULED — none has happened yet at build time
(00:12 UTC 5 Dec). Markets are the 4 Dec close, labelled so.

Run: python3 draw.py  (writes entry.png next to this file)
"""
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 242, 230)      # #F7F2E6
PANEL = (255, 253, 246)      # #FFFDF6
INK = (22, 35, 63)           # #16233F navy
RED = (179, 39, 30)          # #B3271E
GREY = (91, 107, 122)        # #5B6B7A
LINE = (201, 191, 165)       # card outline
MAPLAND = (227, 213, 184)
MAPSEA = (247, 242, 230)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def serif_b(s):
    return F(SERIF_B, s)


def serif(s):
    return F(SERIF, s)


def sans(s):
    return F(SANS, s)


def sans_b(s):
    return F(SANS_B, s)


# Region colours (consistent in strip, cards, briefs, map pins)
REGIONS = {
    "EUROPE": (37, 99, 168),
    "RUSSIA-UKRAINE": (139, 26, 26),
    "MIDDLE EAST": (217, 115, 26),
    "N. AMERICA": (31, 78, 121),
    "E. ASIA": (14, 124, 123),
    "S. ASIA": (46, 125, 50),
    "SE ASIA": (0, 131, 143),
    "AFRICA": (124, 58, 237),
    "LATIN AM.": (176, 48, 96),
    "GLOBAL": (91, 107, 122),
}

CHIP_FILL = {
    "CONFIRMED": (27, 94, 32),
    "OFFICIAL": (21, 101, 192),
    "REPORTED": (180, 120, 0),
    "CLAIM": (179, 39, 30),
    "SCHEDULED": (106, 90, 205),
}


def wrap(d, text, font, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, font, fill, leading, max_lines=None):
    if max_lines is not None:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=font, fill=fill)
    return y + len(lines) * leading


def chip(d, x, y, text, h=14):
    """Status chip; returns width used."""
    f = sans_b(10)
    w = int(d.textlength(text, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + h], radius=6,
                        fill=CHIP_FILL[text])
    d.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))
    return w


def text_w(d, text, font):
    return d.textlength(text, font=font)


def burst(d, cx, cy, r, fill, points=8):
    """Starburst polygon."""
    pts = []
    for i in range(points * 2):
        ang = math.pi * i / points - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


# ---------------------------------------------------------------- illustrations
def illo_bitcoin(d, x, y, w, h):
    """Hero 1: candlesticks crashing through the dashed $50k line."""
    d.rectangle([x, y, x + w, y + h], fill=(22, 35, 63))
    for gy in range(1, 4):
        yy = y + h * gy // 4
        d.line([(x + 6, yy), (x + w - 6, yy)], fill=(52, 68, 100), width=1)
    # dashed $50,000 line
    ly = y + int(h * 0.42)
    for dx in range(x + 6, x + w - 6, 10):
        d.line([(dx, ly), (dx + 6, ly)], fill=(255, 90, 80), width=2)
    d.text((x + w - 132, ly - 14), "$50,000", font=sans_b(11),
           fill=(255, 120, 110))
    # descending candles
    candles = [(0.06, 0.16, 0.30), (0.20, 0.26, 0.42), (0.34, 0.38, 0.52),
               (0.48, 0.50, 0.62), (0.62, 0.60, 0.74), (0.76, 0.70, 0.86)]
    for fx, top, bot in candles:
        cx0 = x + int(w * fx)
        cw = 16
        d.line([(cx0 + cw // 2, y + int(h * top) - 6),
                (cx0 + cw // 2, y + int(h * bot) + 6)],
               fill=(255, 90, 80), width=2)
        d.rectangle([cx0, y + int(h * top), cx0 + cw, y + int(h * bot)],
                    fill=(220, 60, 50))
    # gold coin with B
    cx, cy, r = x + w - 34, y + 26, 20
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26),
              outline=(255, 255, 255), width=2)
    d.text((cx - 8, cy - 13), "B", font=sans_b(22), fill=(255, 255, 255))
    # down arrow
    ax, ay = x + w - 78, y + h - 30
    d.polygon([(ax, ay), (ax + 26, ay), (ax + 26, ay + 10), (ax + 36, ay + 10),
               (ax + 13, ay + 26), (ax - 10, ay + 10), (ax, ay + 10)],
              fill=(255, 90, 80))


def illo_papua(d, x, y, w, h):
    """Hero 2: Papua island outline, red pin at Wamena, tents."""
    d.rectangle([x, y, x + w, y + h], fill=(243, 226, 216))
    # rough Papua island
    isl = [(0.05, 0.55), (0.10, 0.40), (0.18, 0.38), (0.24, 0.28),
           (0.35, 0.24), (0.55, 0.26), (0.75, 0.32), (0.88, 0.45),
           (0.95, 0.55), (0.88, 0.66), (0.70, 0.72), (0.45, 0.74),
           (0.25, 0.72), (0.10, 0.66)]
    d.polygon([(x + fx * w, y + fy * h) for fx, fy in isl],
              fill=(188, 170, 120), outline=(120, 100, 60))
    # Wamena pin (centre of highlands)
    px, py = x + int(w * 0.52), y + int(h * 0.50)
    d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED,
              outline=(255, 255, 255), width=2)
    d.text((px - 4, py - 7), "!", font=sans_b(13), fill=(255, 255, 255))
    d.text((px + 14, py - 8), "WAMENA", font=sans_b(10), fill=RED)
    # tents for the displaced
    for i, tx in enumerate((0.12, 0.30, 0.72)):
        bx, by = x + int(w * tx), y + h - 22
        d.polygon([(bx, by - 12), (bx + 14, by), (bx + 28, by - 12),
                   (bx + 14, by - 20)], fill=(217, 115, 26))
        d.line([(bx, by), (bx + 28, by)], fill=(120, 60, 10), width=2)


def illo_kyiv(d, x, y, w, h):
    """Hero 3: night sky, drones, searchlights, flag at half-mast."""
    d.rectangle([x, y, x + w, y + h], fill=(27, 42, 74))
    # stars
    for sx, sy in ((0.1, 0.15), (0.25, 0.08), (0.45, 0.18), (0.7, 0.1),
                   (0.85, 0.22), (0.6, 0.28)):
        d.ellipse([x + sx * w - 2, y + sy * h - 2, x + sx * w + 2,
                   y + sy * h + 2], fill=(255, 240, 180))
    # searchlight beams
    d.polygon([(x + w * 0.15, y + h), (x + w * 0.30, y + h),
               (x + w * 0.55, y + int(h * 0.15))], fill=(240, 220, 130))
    d.polygon([(x + w * 0.80, y + h), (x + w * 0.92, y + h),
               (x + w * 0.68, y + int(h * 0.10))], fill=(240, 220, 130))
    # buildings
    for bx, bw, bh in ((0.02, 0.20, 0.42), (0.26, 0.16, 0.55),
                       (0.46, 0.22, 0.38), (0.72, 0.14, 0.48)):
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h],
                    fill=(12, 18, 38))
        for wy in range(3):
            for wx in range(2):
                d.rectangle([x + w * bx + 6 + wx * 16, y + h - h * bh + 8 + wy * 14,
                             x + w * bx + 14 + wx * 16, y + h - h * bh + 16 + wy * 14],
                            fill=(255, 200, 90))
    # drone silhouettes
    for dx, dy in ((0.55, 0.30), (0.78, 0.42)):
        cx, cy = x + w * dx, y + h * dy
        d.ellipse([cx - 16, cy - 5, cx + 16, cy + 5], fill=(10, 10, 14))
        for ox in (-18, 18):
            d.ellipse([cx + ox - 7, cy - 9, cx + ox + 7, cy - 2],
                      outline=(200, 200, 200), width=1)
    # explosion burst on a roof
    burst(d, x + w * 0.57, y + h * 0.60, 13, (255, 140, 40))
    # flag at half-mast
    fx = x + w * 0.90
    d.line([(fx, y + 8), (fx, y + h * 0.55)], fill=(200, 200, 200), width=2)
    d.rectangle([fx, y + 14, fx + 22, y + 26], fill=(37, 99, 168))
    d.rectangle([fx, y + 26, fx + 22, y + 34], fill=(255, 213, 0))


def illo_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    for wy in (0.55, 0.68, 0.82):
        for k in range(6):
            d.arc([x + k * 34 - 8, y + h * wy, x + k * 34 + 22, y + h * wy + 12],
                  180, 360, fill=(37, 99, 168), width=2)
    # tanker
    d.polygon([(x + 18, y + 14), (x + 150, y + 14), (x + 162, y + 30),
               (x + 18, y + 30)], fill=(40, 40, 44))
    d.rectangle([x + 128, y + 2, x + 148, y + 14], fill=(40, 40, 44))
    d.rectangle([x + 40, y + 6, x + 120, y + 14], fill=(179, 39, 30))
    # spiked mine
    mx, my = x + w - 22, y + 12
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(30, 30, 30))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(mx + 7 * math.cos(a), my + 7 * math.sin(a)),
                (mx + 12 * math.cos(a), my + 12 * math.sin(a))],
               fill=(30, 30, 30), width=2)
    burst(d, x + 60, y + 34, 9, (255, 140, 40))


def illo_jobs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    bars = [0.75, 0.62, 0.66, 0.45, 0.30, 0.52]
    for i, bh in enumerate(bars):
        bx = x + 8 + i * 20
        d.rectangle([bx, y + h - 6 - h * bh, bx + 14, y + h - 6],
                    fill=(179, 39, 30) if bh < 0.5 else (37, 99, 168))
    # chip fab
    d.rectangle([x + w - 52, y + 6, x + w - 8, y + h - 8], fill=(90, 100, 115))
    for k in range(3):
        d.rectangle([x + w - 46 + k * 12, y + 12, x + w - 38 + k * 12,
                     y + h - 14], fill=(200, 210, 225))
    d.text((x + w - 50, y + h - 20), "FAB", font=sans_b(8),
           fill=(255, 255, 255))


def illo_flags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 238, 230))
    # Union Jack (simplified)
    d.rectangle([x + 8, y + 6, x + 78, y + h - 6], fill=(0, 36, 125))
    d.rectangle([x + 8, y + h // 2 - 4, x + 78, y + h // 2 + 4],
                fill=(255, 255, 255))
    d.rectangle([x + 38, y + 6, x + 48, y + h - 6], fill=(255, 255, 255))
    d.rectangle([x + 8, y + h // 2 - 2, x + 78, y + h // 2 + 2],
                fill=(207, 20, 43))
    d.rectangle([x + 41, y + 6, x + 45, y + h - 6], fill=(207, 20, 43))
    # Tricolore
    d.rectangle([x + 96, y + 6, x + 119, y + h - 6], fill=(0, 85, 164))
    d.rectangle([x + 119, y + 6, x + 142, y + h - 6], fill=(255, 255, 255))
    d.rectangle([x + 142, y + 6, x + 165, y + h - 6], fill=(239, 65, 53))
    # red X over a fake transcript sheet
    d.rectangle([x + w - 34, y + 4, x + w - 4, y + h - 4], fill=(255, 255, 255),
                outline=(120, 120, 120))
    for k in range(3):
        d.line([(x + w - 30, y + 10 + k * 7), (x + w - 8, y + 10 + k * 7)],
               fill=(120, 120, 120), width=1)
    d.line([(x + w - 32, y + 2), (x + w - 6, y + h - 2)], fill=RED, width=3)
    d.line([(x + w - 6, y + 2), (x + w - 32, y + h - 2)], fill=RED, width=3)


def illo_sarov(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    d.rectangle([x + 14, y + 12, x + 110, y + h - 6], fill=(120, 125, 135))
    d.rectangle([x + 30, y + 2, x + 50, y + 12], fill=(120, 125, 135))
    for k in range(4):
        d.rectangle([x + 22 + k * 22, y + 20, x + 34 + k * 22, y + 32],
                    fill=(255, 220, 120))
    burst(d, x + 90, y + 12, 12, (255, 140, 40))
    # radiation trefoil, crossed out
    cx, cy = x + w - 28, y + h - 14
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=(60, 60, 60),
              width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(60, 60, 60))
    d.line([(cx - 13, cy + 13), (cx + 13, cy - 13)], fill=RED, width=3)


def illo_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 225, 235))
    for k in range(7):
        rx = x + 8 + k * 24
        d.line([(rx, y + 4), (rx - 5, y + 14)], fill=(37, 99, 168), width=2)
    d.polygon([(x + 30, y + 12), (x + 95, y + 12), (x + 130, y + h - 12),
               (x + 10, y + h - 12)], fill=(217, 115, 26))
    d.polygon([(x + 62, y + 12), (x + 95, y + h - 12), (x + 62, y + h - 12)],
              fill=(150, 70, 10))
    for wy in (0.72, 0.85):
        for k in range(6):
            d.arc([x + k * 32 - 6, y + h * wy, x + k * 32 + 24,
                   y + h * wy + 12], 180, 360, fill=(37, 99, 168), width=2)


def illo_bolton(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(236, 234, 226))
    d.polygon([(x + 20, y + 4), (x + 95, y + 4), (x + 115, y + 16),
               (x + 8, y + 16)], fill=(90, 100, 115))
    for k in range(3):
        cx = x + 30 + k * 32
        d.rectangle([cx, y + 18, cx + 10, y + h - 8], fill=(120, 125, 135))
    d.rectangle([x + 14, y + h - 8, x + 112, y + h - 4], fill=(90, 100, 115))
    # gavel
    d.rectangle([x + w - 52, y + 8, x + w - 12, y + 18], fill=(120, 70, 30))
    d.line([(x + w - 32, y + 18), (x + w - 26, y + h - 6)], fill=(120, 70, 30),
           width=4)


def illo_rbi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 232))
    d.text((x + 10, y + 2), "\u20b9", font=sans_b(30), fill=(46, 125, 50))
    d.polygon([(x + w - 46, y + h - 12), (x + w - 20, y + h - 12),
               (x + w - 20, y + 16), (x + w - 12, y + 16),
               (x + w - 33, y + 2), (x + w - 54, y + 16),
               (x + w - 46, y + 16)], fill=(46, 125, 50))
    d.text((x + 10, y + h - 16), "6.00%", font=sans_b(12), fill=(46, 125, 50))


def illo_yoon(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(236, 234, 226))
    for i, bh in enumerate((0.9, 0.9, 0.7)):
        bx = x + 12 + i * 14
        d.rectangle([bx, y + h - 6 - h * bh, bx + 9, y + h - 6],
                    fill=(60, 60, 60))
    d.text((x + 66, y + 4), "30 \u2192 23", font=sans_b(20), fill=(139, 26, 26))
    d.text((x + 66, y + 28), "YEARS", font=sans_b(11), fill=(91, 107, 122))


def illo_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 245))
    cx, cy = x + 30, y + h // 2
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        d.line([(cx + 10 * math.cos(a), cy + 10 * math.sin(a)),
                (cx + 17 * math.cos(a), cy + 17 * math.sin(a))],
               fill=(124, 58, 237), width=2)
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(124, 58, 237))
    d.text((x + 56, y + 6), "12,366", font=sans_b(17), fill=(124, 58, 237))
    d.text((x + 56, y + 26), "cases", font=sans(11), fill=(91, 107, 122))
    d.text((x + 128, y + 6), "6,082", font=sans_b(17), fill=(124, 58, 237))
    d.text((x + 128, y + 26), "dead", font=sans(11), fill=(91, 107, 122))


def illo_nino(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 240, 214))
    cx, cy = x + 28, y + 18
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(cx + 13 * math.cos(a), cy + 13 * math.sin(a)),
                (cx + 19 * math.cos(a), cy + 19 * math.sin(a))],
               fill=(255, 170, 0), width=3)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 190, 40))
    for wy in (0.62, 0.78, 0.92):
        for k in range(6):
            d.arc([x + k * 32 - 6, y + h * wy, x + k * 32 + 24,
                   y + h * wy + 12], 180, 360, fill=(14, 124, 123), width=2)
    # thermometer
    tx = x + w - 26
    d.rounded_rectangle([tx, y + 6, tx + 10, y + h - 12], radius=5,
                        outline=(179, 39, 30), width=2)
    d.ellipse([tx - 3, y + h - 20, tx + 13, y + h - 4], fill=(179, 39, 30))
    d.rectangle([tx + 2, y + 12, tx + 8, y + h - 12], fill=(179, 39, 30))


# ---------------------------------------------------------------- content
# (research no. -> image no. mapping in SELF-SCORE.md)
HEROES = [
    dict(num=1, region="GLOBAL", chip="CONFIRMED", illo=illo_bitcoin,
         banner="BTC \u22128.2% IN A DAY  \u2022  LOW $47,722",
         headline="BITCOIN CRASHES BELOW $50,000",
         deck="First sub-$50k since Aug 2024; $1bn liquidated in 24h; "
              "Nasdaq \u22122.37% as AI fears hit Wall St.",
         source="Reuters / CoinMarketCap  \u2022  4 Dec"),
    dict(num=2, region="SE ASIA", chip="OFFICIAL", illo=illo_papua,
         banner="62 DEAD  \u2022  11,111 DISPLACED",
         headline="PAPUA RIOTS LEAVE 62 DEAD",
         deck="Polri count: 39 of the dead in Wamena; hoax of 18 students "
              "killed sparked unrest since Tue 2 Dec.",
         source="AP / Reuters  \u2022  4 Dec  \u2022  count: Polri"),
    dict(num=3, region="RUSSIA-UKRAINE", chip="CONFIRMED", illo=illo_kyiv,
         banner="13\u201314 DEAD  \u2022  DAY OF MOURNING",
         headline="KYIV MOURNS AS STRIKES ENTER DAY 3",
         deck="Flags at half-mast Fri 4 Dec; mall hit in Obolon; fresh "
              "ballistic strike Fri evening.",
         source="BBC / Al Jazeera  \u2022  4 Dec"),
]

GRID = [
    dict(num=4, region="MIDDLE EAST", chip="CLAIM", illo=illo_hormuz,
         banner="3 TANKERS \u2022 NO NAMES GIVEN",
         headline="IRGC: 3 MORE TANKERS HIT",
         deck="Claim unverified; UKMTO silent.",
         source="Reuters  \u2022  4 Dec"),
    dict(num=5, region="N. AMERICA", chip="CONFIRMED", illo=illo_jobs,
         banner="\u22126,000 JOBS \u2022 TSMC $365BN",
         headline="US JOBS SHRINK; TSMC BETS $365BN",
         deck="Payrolls \u22126,000; jobless 4.0%.",
         source="BLS / Reuters  \u2022  4 Dec"),
    dict(num=6, region="EUROPE", chip="CONFIRMED", illo=illo_flags,
         banner="FAKE TRANSCRIPT DENIED",
         headline="LONDON & PARIS DENY FAKE CALL",
         deck="Both capitals call it fake.",
         source="Reuters / AP  \u2022  4 Dec"),
    dict(num=7, region="RUSSIA-UKRAINE", chip="CONFIRMED", illo=illo_sarov,
         banner="5 DEAD \u2022 NO RADIATION",
         headline="BLAST AT RUSSIA'S NUCLEAR ARMS LAB",
         deck="Fire at VNIIEF, Thu night.",
         source="AP / Reuters  \u2022  4 Dec"),
    dict(num=8, region="MIDDLE EAST", chip="CONFIRMED", illo=illo_gaza,
         banner="22,500 TENTS DAMAGED",
         headline="GAZA FLOODS DROWN BOY, 5",
         deck="Storm floods 67 shelters.",
         source="Al Jazeera  \u2022  3\u20134 Dec"),
    dict(num=9, region="N. AMERICA", chip="CONFIRMED", illo=illo_bolton,
         banner="6 MONTHS \u2022 $2M+ FINE",
         headline="BOLTON JAILED 6 MONTHS",
         deck="Kept 1,000+ pages; in by 8 Feb.",
         source="AP / NPR  \u2022  4 Dec"),
    dict(num=10, region="S. ASIA", chip="CONFIRMED", illo=illo_rbi,
         banner="REPO 6.00% \u2022 +50 BPS",
         headline="INDIA HIKES RATES IN SHOCK MOVE",
         deck="Inflation 6.09% tops the band.",
         source="Reuters  \u2022  4 Dec"),
    dict(num=11, region="E. ASIA", chip="CONFIRMED", illo=illo_yoon,
         banner="30 \u2192 23 YEARS",
         headline="YOON'S SENTENCE CUT ON APPEAL",
         deck="Seoul trims drone-case term.",
         source="Reuters / Yonhap  \u2022  4 Dec"),
    dict(num=12, region="AFRICA", chip="CONFIRMED", illo=illo_ebola,
         banner="12,366 CASES \u2022 6,082 DEAD",
         headline="CONGO EBOLA TOLL STILL RISING",
         deck="Vaccine trial under way in Bunia.",
         source="WHO  \u2022  3 Dec"),
    dict(num=13, region="GLOBAL", chip="CONFIRMED", illo=illo_nino,
         banner="+3.7\u00b0C \u2022 STRONGEST SINCE 1950",
         headline="RECORD EL NI\u00d1O TO PEAK DEC\u2013JAN",
         deck="Nov was the hottest month.",
         source="WMO / UN  \u2022  3 Dec"),
]

# (num, region, text) — one line each; keep <= ~58 chars incl. source
BRIEFS = [
    (14, "EUROPE", "EU tightens visa rules for Russians. \u2014 Agence Europe"),
    (15, "EUROPE", "EU charges Meta over scam ads under DSA. \u2014 SCMP"),
    (16, "EUROPE", "Spain counts overseas votes; final tally Jan. \u2014 Reports"),
    (17, "EUROPE", "Nobel chief ousted; Trump: \u201cpolitical\u201d. \u2014 Reuters"),
    (18, "EUROPE", "EU officials video-call Witkoff & Kushner. \u2014 Politico"),
    (19, "RUSSIA-UKRAINE", "Moscow claims 918 drones downed. \u2014 Moscow"),
    (20, "RUSSIA-UKRAINE", "Kyiv hits Sverdlov plant, Taneco, Temryuk. \u2014 Kyiv"),
    (21, "RUSSIA-UKRAINE", "UN: 91 states back return of deported children. \u2014 UN"),
    (22, "RUSSIA-UKRAINE", "SCHEDULED: Dmitriev\u2013Witkoff, Miami. \u2014 Reuters"),
    (23, "RUSSIA-UKRAINE", "UK\u2013France\u2013Germany advisers in Washington. \u2014 AFP"),
    (24, "MIDDLE EAST", "Beirut: grenade wounds 3 troops. \u2014 Al Jazeera"),
    (25, "MIDDLE EAST", "UNIFIL to leave south Lebanon by end Dec. \u2014 UNIFIL"),
    (26, "MIDDLE EAST", "UN: Israel may have committed war crimes. \u2014 OHCHR"),
    (27, "MIDDLE EAST", "IDF kills 6 gunmen in south Syria. \u2014 Reuters"),
    (28, "MIDDLE EAST", "Vance aligns Iran message via Qatar & UAE. \u2014 Axios"),
    (29, "N. AMERICA", "SCHEDULED Sat: Fort Hood firing squad. \u2014 Reuters"),
    (30, "N. AMERICA", "Congress passes Epstein files act. \u2014 Reports"),
    (31, "E. ASIA", "Abby Choi killers jailed for life. \u2014 Reuters"),
    (32, "E. ASIA", "Japan scrambles jets over China patrol. \u2014 Reuters"),
    (33, "S. ASIA", "Mamata apologises after TMC MPs back bill. \u2014 Reports"),
    (34, "SE ASIA", "Duterte trial: Alston testifies Fri. \u2014 Inquirer"),
    (35, "AFRICA", "Mauritania: 100+ feared dead in boat incident. \u2014 IOM"),
    (36, "AFRICA", "Sudan: 257,020 displaced in Blue Nile. \u2014 IOM"),
    (37, "LATIN AM.", "SCHEDULED Sat: Coromoto pilgrimage, Guanare. \u2014 AP"),
    (38, "GLOBAL", "Markets 4 Dec: Nikkei \u22122.7%, S&P \u22121.5%. \u2014 Data"),
    (39, "GLOBAL", "Chess: Game 9 drawn; Sindarov 5.5\u20133.5. \u2014 Chess"),
]

TIMELINE = [
    ("04:30", "RBI \u2192 6.00%"),
    ("04:50", "Papua toll 62"),
    ("10:57", "IRGC mine claim"),
    ("13:30", "US jobs \u22126,000"),
    ("18:00", "Bitcoin <$50k"),
    ("19:55", "Kyiv hit again"),
]

REGION_STRIP = [("EUROPE", 6), ("RUSSIA-UKRAINE", 7), ("MIDDLE EAST", 7),
                ("N. AMERICA", 4), ("E. ASIA", 3), ("S. ASIA", 2),
                ("SE ASIA", 2), ("AFRICA", 3), ("LATIN AM.", 1), ("GLOBAL", 4)]

# world map polygons (lon, lat), simplified continents
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-70, 62), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 21), (-97, 16), (-94, 17), (-105, 20),
     (-110, 23), (-115, 29), (-120, 34), (-125, 40), (-125, 49), (-135, 58),
     (-150, 60), (-165, 60)],
    [(-58, 64), (-45, 60), (-40, 70), (-55, 76), (-68, 76), (-60, 74)],
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -54),
     (-73, -50), (-73, -37), (-70, -20), (-77, -12), (-80, -5), (-81, 1),
     (-80, 7)],
    [(-17, 15), (-10, 31), (-5, 35), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (43, 11), (48, 11), (51, 12), (44, 0), (40, -10), (35, -18),
     (32, -26), (28, -33), (20, -35), (15, -27), (12, -18), (9, -1), (9, 4),
     (-8, 5), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50), (3, 52),
     (8, 57), (10, 59), (18, 57), (21, 55), (24, 59), (28, 62), (32, 70),
     (45, 68), (55, 68), (68, 73), (75, 73), (90, 75), (100, 77), (110, 74),
     (120, 73), (130, 72), (140, 72), (150, 70), (160, 66), (170, 66),
     (178, 65), (170, 60), (162, 56), (158, 52), (150, 60), (142, 55),
     (140, 45), (135, 43), (130, 42), (127, 40), (122, 38), (120, 32),
     (115, 23), (108, 18), (105, 10), (100, 8), (98, 12), (95, 16), (92, 20),
     (88, 22), (85, 19), (80, 15), (77, 8), (75, 12), (72, 20), (68, 23),
     (65, 25), (60, 25), (57, 26), (54, 27), (52, 29), (50, 30), (48, 29),
     (44, 29), (40, 32), (36, 36), (33, 36), (30, 36), (27, 37), (23, 36),
     (20, 40), (18, 40), (15, 44), (12, 44), (8, 44), (3, 43), (0, 40),
     (-2, 37), (-6, 36), (-9, 37)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -23), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 35), (140, 38),
     (141, 41), (142, 44), (144, 44), (141, 39), (139, 37), (136, 37),
     (133, 36), (131, 33)],
    [(95, 5), (100, 0), (104, -3), (108, -7), (112, -7), (116, -8),
     (120, -10), (125, -9), (128, -8), (131, -3), (135, -4), (138, -5),
     (141, -3), (141, -1), (138, 0), (135, 0), (131, 1), (128, 2), (126, 2),
     (122, 0), (119, 0), (116, 1), (113, 2), (110, 0), (106, -1), (103, 1),
     (100, 2), (97, 5)],
]

# pin: (story num, region, lon, lat, display x, display y) in map-box coords
# display positions spread so min centre distance >= 32 px (verified below)
MAPBOX = (14, 730, 334, 862)  # x0, y0, x1, y1
PINS = [
    (1, "GLOBAL", -74, 41, 99, 763),
    (2, "SE ASIA", 139, -4, 289, 807),
    (3, "RUSSIA-UKRAINE", 30.5, 50.4, 207, 733),
    (4, "MIDDLE EAST", 56.2, 26.2, 216, 814),
    (5, "N. AMERICA", -112, 33.4, 42, 742),
    (6, "EUROPE", -0.1, 51.5, 165, 753),
    (7, "RUSSIA-UKRAINE", 43.3, 54.9, 234, 760),
    (8, "MIDDLE EAST", 34.5, 31.5, 168, 800),
    (9, "N. AMERICA", -76.9, 39, 72, 800),
    (10, "S. ASIA", 72.8, 19.1, 252, 800),
    (11, "E. ASIA", 127, 37.5, 278, 767),
    (12, "AFRICA", 30.2, 1.6, 186, 844),
    (13, "GLOBAL", -150, 0, 32, 834),
]


def project(lon, lat):
    x0, y0, x1, y1 = MAPBOX
    x = x0 + (lon + 170) / 360.0 * (x1 - x0)
    y = y0 + (75 - lat) / 135.0 * (y1 - y0)
    return x, y


def check_pins():
    """Min pairwise distance between pin display centres; must be >= 32."""
    worst = (999, None, None)
    for i in range(len(PINS)):
        for j in range(i + 1, len(PINS)):
            dx = PINS[i][4] - PINS[j][4]
            dy = PINS[i][5] - PINS[j][5]
            dist = math.hypot(dx, dy)
            if dist < worst[0]:
                worst = (dist, PINS[i][0], PINS[j][0])
    return worst


# ---------------------------------------------------------------- layout
def draw_card(d, x, y, w, h, story, hero=False):
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=PANEL,
                        outline=LINE, width=1)
    rc = REGIONS[story["region"]]
    bar_h = 18 if hero else 17
    d.rectangle([x, y, x + w, y + bar_h], fill=rc)
    d.text((x + 6, y + 3 if hero else y + 2),
           "%d  %s" % (story["num"], story["region"]),
           font=sans_b(11 if hero else 10), fill=(255, 255, 255))
    cw = int(text_w(d, story["chip"], sans_b(10))) + 10
    chip(d, x + w - 4 - cw, y + 2, story["chip"])
    iy = y + bar_h + 3
    illo_h = 100 if hero else 40
    story["illo"](d, x + 4, iy, w - 8, illo_h)
    by = iy + illo_h + 4
    bf = sans_b(12 if hero else 10)
    bw = text_w(d, story["banner"], bf)
    d.text((x + (w - bw) / 2, by), story["banner"], font=bf, fill=RED)
    hy = by + (17 if hero else 14)
    hf = serif_b(24 if hero else 15)
    hlead = 27 if hero else 16
    lines = wrap(d, story["headline"], hf, w - 12)
    draw_lines(d, x + 6, hy, lines, hf, INK, hlead, max_lines=2)
    dy = hy + min(len(lines), 2) * hlead + 1
    df = sans(12 if hero else 11)
    dlead = 15 if hero else 13
    dlines = wrap(d, story["deck"], df, w - 12)
    draw_lines(d, x + 6, dy, dlines, df, (40, 40, 40), dlead, max_lines=2)
    sy = y + h - 13
    d.text((x + 6, sy), story["source"], font=sans(10), fill=GREY)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 8
    # ---- masthead
    d.text((M, 4), "THE WORLD IN ONE DAY", font=sans_b(13), fill=RED)
    right = "39 DATED STORIES  \u2022  10 REGIONS  \u2022  NEWS ENTERING SAT 5 DEC 2026"
    d.text((W - M - text_w(d, right, sans_b(11)), 5), right,
           font=sans_b(11), fill=INK)
    d.line([(M, 26), (W - M, 26)], fill=INK, width=2)
    # ---- title
    title = "Saturday 5 December 2026"
    tf = serif_b(56)
    d.text(((W - text_w(d, title, tf)) / 2, 30), title, font=tf, fill=INK)
    # ---- subheadline
    sub = "BITCOIN CRASHES BELOW $50,000   \u25c6   PAPUA TOLL 62   \u25c6   " \
          "KYIV MOURNS 13\u201314 DEAD"
    sf = sans_b(17)
    d.text(((W - text_w(d, sub, sf)) / 2, 98), sub, font=sf, fill=RED)
    # ---- region strip
    y = 122
    x = M
    for name, count in REGION_STRIP:
        label = "%s %d" % (name, count)
        f = sans_b(10)
        w = int(text_w(d, label, f)) + 12
        d.rounded_rectangle([x, y, x + w, y + 20], radius=9,
                            fill=REGIONS[name])
        d.text((x + 6, y + 4), label, font=f, fill=(255, 255, 255))
        x += w + 4
    # ---- timeline strip
    y = 148
    d.rectangle([M, y, W - M, y + 22], fill=INK)
    d.text((M + 6, y + 4), "SAT 5 DEC UTC", font=sans_b(11),
           fill=(255, 213, 0))
    tx = M + 108
    tf2 = sans(11)
    for t, ev in TIMELINE:
        seg = "%s %s" % (t, ev)
        d.text((tx, y + 4), t, font=sans_b(11), fill=(255, 213, 0))
        tx += text_w(d, t + " ", sans_b(11))
        d.text((tx, y + 4), ev, font=tf2, fill=(255, 255, 255))
        tx += text_w(d, ev, tf2)
        d.text((tx, y + 4), "  \u2022  ", font=tf2, fill=(150, 160, 180))
        tx += text_w(d, "  \u2022  ", tf2)
    # ---- heroes 1-3
    hy, hh = 176, 248
    hw = (W - 2 * M - 2 * 8) // 3
    for i, story in enumerate(HEROES):
        draw_card(d, M + i * (hw + 8), hy, hw, hh, story, hero=True)
    # ---- grid 4-13
    gy, gh = 432, 134
    gw = (W - 2 * M - 4 * 8) // 5
    for i, story in enumerate(GRID):
        row, col = divmod(i, 5)
        draw_card(d, M + col * (gw + 8), gy + row * (gh + 8), gw, gh, story)
    # ---- map + briefs
    my = 710
    d.text((M, my), "WHERE IT HAPPENED  \u2022  SCENES 1\u201313",
           font=sans_b(12), fill=INK)
    bx0 = 348
    d.text((bx0, my), "ALSO ON SATURDAY 5 DECEMBER \u2014 26 MORE DATED BRIEFS",
           font=sans_b(12), fill=INK)
    d.line([(M, my + 18), (W - M, my + 18)], fill=INK, width=1)
    # map land
    for poly in CONTINENTS:
        d.polygon([project(lon, lat) for lon, lat in poly], fill=MAPLAND,
                  outline=(180, 165, 130))
    # pins with leader lines
    for num, region, lon, lat, dx, dy in PINS:
        txp, typ = project(lon, lat)
        if math.hypot(dx - txp, dy - typ) > 4:
            d.line([(dx, dy), (txp, typ)], fill=(120, 120, 120), width=1)
            d.ellipse([txp - 2, typ - 2, txp + 2, typ + 2],
                      fill=REGIONS[region])
        r = 10
        d.ellipse([dx - r, dy - r, dx + r, dy + r],
                  fill=REGIONS[region], outline=(255, 255, 255), width=2)
        nf = sans_b(10)
        tw = text_w(d, str(num), nf)
        d.text((dx - tw / 2, dy - 7), str(num), font=nf,
               fill=(255, 255, 255))
    d.text((M, 866), "Pins 1\u201313 = stories 1\u201313, color-coded by region",
           font=sans(10), fill=GREY)
    # briefs, 2 columns x 13 rows
    bf = sans(11)
    col_w = 330
    for i, (num, region, text) in enumerate(BRIEFS):
        col, row = divmod(i, 13)
        bx = bx0 + col * (col_w + 8)
        by = my + 24 + row * 12
        nf = sans_b(11)
        d.text((bx, by), "%d." % num, font=nf, fill=REGIONS[region])
        nx = bx + text_w(d, "%d.  " % num, nf)
        d.text((nx, by), text, font=bf, fill=(30, 30, 30))
    # ---- DATE CHECK
    dy = 886
    d.rounded_rectangle([M, dy, W - M, dy + 64], radius=4, outline=RED,
                        width=2, fill=(255, 250, 248))
    d.text((M + 6, dy + 4), "DATE CHECK \u2014 EXCLUDED",
           font=sans_b(11), fill=RED)
    d.text((M + 6, dy + 19),
           "ICJ Rohingya verdict 19 Nov  \u2022  Spain vote 29 Nov  \u2022  "
           "Duterte plea 30 Nov  \u2022  Kim arrives China 30 Nov  \u2022  "
           "Epstein House 1 Dec, Senate 2 Dec  \u2022  Gaza ISF deal 29 Nov",
           font=sans(10), fill=(40, 40, 40))
    d.text((M + 6, dy + 33),
           "Guinea-Bissau vote postponed to 2028  \u2022  Shenzhou-23 return "
           "29 Nov  \u2022  Mexico quake 30 Nov  \u2022  Nobel prize announced "
           "9 Oct  \u2022  Spain seats are the 29 Nov vote, not 5 Dec",
           font=sans(10), fill=(40, 40, 40))
    d.text((M + 6, dy + 48),
           "NOT YET: Fort Hood execution Sat 13:00 CT (Sun 02:00 WIB)  "
           "\u2022  Miami Dmitriev talks Sat  \u2022  Coromoto pilgrimage Sat  "
           "\u2022  Markets close 5 Dec \u2014 figures here are the 4 Dec close",
           font=sans_b(10), fill=RED)
    # ---- footer
    fy = 956
    d.text((M, fy), "HOW SURE:  CONFIRMED = 2+ outlets   \u2022   OFFICIAL = "
           "on the record   \u2022   REPORTED = single wire   \u2022   "
           "CLAIM = one side, unverified   \u2022   SCHEDULED = Sat, "
           "outcome unknown",
           font=sans_b(10), fill=INK)
    d.text((M, fy + 15),
           "All 39 stories dated Fri 4 \u2013 Sat 5 Dec 2026 (UTC); 4 Dec "
           "stories are the news entering Sat 5 Dec. Scenes and map drawn "
           "in code, not photographs.",
           font=sans(10), fill=GREY)
    d.text((M, fy + 29),
           "Sources: Reuters, AP, BBC, Al Jazeera, NPR, CNN, DW, France 24, "
           "SCMP, NHK, ABC, Politico, Foreign Policy, The Guardian, Channel "
           "News Asia, Sky, go.com, BLS, WMO, WHO, IOM, UN, market data.",
           font=sans(10), fill=GREY)
    d.line([(M, 1016), (W - M, 1016)], fill=INK, width=1)
    return img


def main():
    worst = check_pins()
    print("pin check: min centre distance %.1f px (stories %s-%s)"
          % (worst[0], worst[1], worst[2]))
    if worst[0] < 32:
        print("ERROR: pins closer than 32 px", file=sys.stderr)
        sys.exit(1)
    # briefs must fit one line in their column
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    bf = sans(11)
    for num, region, text in BRIEFS:
        w = text_w(d, "%d.  " % num, sans_b(11)) + text_w(d, text, bf)
        if w > 330:
            print("ERROR: brief %d too long (%.0f px): %s" % (num, w, text),
                  file=sys.stderr)
            sys.exit(1)
    img = draw()
    img.save(OUT, optimize=True)
    data = open(OUT, "rb").read()
    print("wrote", OUT, len(data), "bytes")
    print("sha256", hashlib.sha256(data).hexdigest())
    print("size", img.size)


if __name__ == "__main__":
    main()
