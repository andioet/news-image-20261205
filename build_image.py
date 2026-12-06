#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024 PNG).

Stories verified from Reuters/BBC/AP-derived reporting of Saturday 5 Dec 2026:
- Fort Hood execution, Russian strikes on Ukraine, Reko Diq siege end,
  F-16 crash near Hormuz, Nvidia/Huang testimony + markets, Tianwen-2 asteroid
  sampling, plus Gambia election and Chelsea-Liverpool briefs.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (24, 48, 84)
GREY = (90, 90, 90)
RULE = (120, 110, 95)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading):
    return para(draw, x, y, text, fnt, max_w, leading)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 36  # margin

# ---------- masthead ----------
f_mast = font(SERIF_B, 58)
title = "THE WORLD IN ONE DAY"
tw = d.textlength(title, font=f_mast)
d.text(((W - tw) / 2, 26), title, font=f_mast, fill=INK)
d.line([(M, 100), (W - M, 100)], fill=INK, width=3)
d.line([(M, 106), (W - M, 106)], fill=INK, width=1)
f_date = font(SANS_B, 27)
date = "SATURDAY  •  5 DECEMBER 2026"
dw = d.textlength(date, font=f_date)
d.text(((W - dw) / 2, 116), date, font=f_date, fill=RED)
f_sub = font(SANS_I, 20)
sub = "The day's world news, in one image"
sw = d.textlength(sub, font=f_sub)
d.text(((W - sw) / 2, 150), sub, font=f_sub, fill=GREY)

# ---------- lead story: Fort Hood ----------
y = 196
d.line([(M, y), (W - M, y)], fill=RULE, width=1)
y += 12
f_kick = font(SANS_B, 19)
d.text((M, y), "UNITED STATES  —  LEAD STORY", font=f_kick, fill=RED)
y += 30
# illustration panel (right): dark navy, gold star + columns
px0, py0, pw, ph = 700, y, 288, 176
d.rectangle([px0, py0, px0 + pw, py0 + ph], fill=NAVY)
# simple star
cx, cy, r = px0 + pw // 2, py0 + 62, 34
import math
pts = []
for i in range(10):
    ang = -math.pi / 2 + i * math.pi / 5
    rr = r if i % 2 == 0 else r * 0.42
    pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
d.polygon(pts, fill=(212, 175, 55))
d.rectangle([px0 + 30, py0 + 118, px0 + pw - 30, py0 + 126], fill=(212, 175, 55))
for i in range(3):
    x0 = px0 + 48 + i * 78
    d.rectangle([x0, py0 + 132, x0 + 18, py0 + 158], fill=(212, 175, 55))
d.rectangle([px0 + 30, py0 + 158, px0 + pw - 30, py0 + 166], fill=(212, 175, 55))
f_head = font(SERIF_B, 37)
y = headline(d, M, y, "U.S. military executes Fort Hood gunman by firing squad", f_head, 648, 44)
y += 8
f_body = font(SANS, 21)
y = para(d, M, y,
         "Nidal Hasan, who killed 13 soldiers in the 2009 Fort Hood attack, "
         "was executed in Texas after the Supreme Court refused a stay — the "
         "U.S. military's first execution in more than six decades.",
         f_body, 648, 27)
y = max(y, py0 + ph) + 14
d.line([(M, y), (W - M, y)], fill=RULE, width=1)

# ---------- two-column stories ----------
def story(x, y, w, kicker, head, body, accent, icon):
    f_k = font(SANS_B, 17)
    d.text((x, y), kicker, font=f_k, fill=accent)
    y += 26
    # small icon square
    d.rectangle([x, y, x + 64, y + 64], fill=accent)
    icon(x, y, 64)
    f_h = font(SERIF_B, 25)
    y2 = headline(d, x + 76, y - 2, head, f_h, w - 76, 29)
    y = max(y + 72, y2) + 4
    f_b = font(SANS, 19)
    y = para(d, x, y, body, f_b, w, 24)
    return y


def icon_missile(x, y, s):
    d.polygon([(x + s * 0.5, y + 8), (x + s * 0.78, y + s * 0.55),
               (x + s * 0.5, y + s * 0.45), (x + s * 0.22, y + s * 0.55)],
              fill=(255, 255, 255))
    d.polygon([(x + s * 0.5, y + s * 0.45), (x + s * 0.5, y + s * 0.8),
               (x + s * 0.62, y + s * 0.62)], fill=(255, 200, 60))


def icon_mine(x, y, s):
    d.polygon([(x + 8, y + s - 10), (x + s * 0.5, y + 10), (x + s - 8, y + s - 10)],
              fill=(255, 255, 255))
    d.rectangle([x + s * 0.42, y + s * 0.45, x + s * 0.58, y + s - 10], fill=(40, 40, 40))


def icon_jet(x, y, s):
    d.polygon([(x + s * 0.5, y + 6), (x + s * 0.85, y + s * 0.55),
               (x + s * 0.5, y + s * 0.45), (x + s * 0.15, y + s * 0.55)],
              fill=(255, 255, 255))
    d.polygon([(x + s * 0.2, y + s * 0.5), (x + s * 0.8, y + s * 0.5),
               (x + s * 0.5, y + s * 0.85)], fill=(255, 200, 60))


def icon_chip(x, y, s):
    d.rectangle([x + 16, y + 16, x + s - 16, y + s - 16], fill=(255, 255, 255))
    d.rectangle([x + 26, y + 26, x + s - 26, y + s - 26], fill=(30, 30, 30))
    for i in range(3):
        d.rectangle([x + 12 + i * 16, y + 6, x + 18 + i * 16, y + 14], fill=(255, 255, 255))
        d.rectangle([x + 12 + i * 16, y + s - 14, x + 18 + i * 16, y + s - 6], fill=(255, 255, 255))


col_w = (W - 2 * M - 28) // 2
y = y + 14
y1 = story(M, y, col_w, "UKRAINE  —  WAR", "Russian strikes kill at least 12 across Ukraine",
           "123 drones and 25 cruise missiles overnight; four killed in Kyiv "
           "and Kaniv, a dam damaged near Kharkiv. The EU says attacks on "
           "civilians could be war crimes.", NAVY, icon_missile)
y2 = story(M + col_w + 28, y, col_w, "PAKISTAN  —  SIEGE ENDS", "Reko Diq mine siege ends; 8 hostages dead",
           "Gunmen seized about 30 hostages at the copper-gold mine in "
           "Balochistan. All seven gunmen were killed and 1,000 staff "
           "evacuated.", RED, icon_mine)
y = max(y1, y2) + 10
d.line([(M, y), (W - M, y)], fill=RULE, width=1)
y += 14
y1 = story(M, y, col_w, "MIDDLE EAST  —  GULF", "U.S. F-16 crashes near the Strait of Hormuz",
           "The pilot was rescued. Iran claims the jet was hit by another "
           "American jet; the U.S. is investigating and the cause is "
           "unconfirmed.", NAVY, icon_jet)
y2 = story(M + col_w + 28, y, col_w, "TECH & MARKETS", "Nvidia chief: 'I don't recall' 250 times",
           "Jensen Huang testified for 12 hours in Congress as Nvidia missed "
           "its SEC filing deadline. Dow −0.8%, S&P 500 −1.5%, Nasdaq −2.4%.",
           RED, icon_chip)
y = max(y1, y2) + 10
d.line([(M, y), (W - M, y)], fill=RULE, width=1)

# ---------- bottom strip: science + briefs ----------
y += 12
f_k = font(SANS_B, 18)
d.text((M, y), "SCIENCE", font=f_k, fill=RED)
f_b = font(SANS, 18)
y = para(d, M + 96, y - 1,
         "China's Tianwen-2 samples asteroid Kamo'oalewa — the smallest body "
         "ever sampled.", f_b, W - M - 96 - M, 23)
y += 6
d.line([(M, y), (W - M, y)], fill=RULE, width=1)
y += 10
f_br = font(SANS_B, 17)
d.text((M, y), "ALSO TODAY", font=f_br, fill=NAVY)
f_b2 = font(SANS, 18)
para(d, M + 132, y,
     "Gambia votes  •  Chelsea beat Liverpool 3–0  •  Yoon's sentence cut "
     "to 23 years  •  U.S. jobs −6,000, unemployment 4.0%.",
     f_b2, W - M - 132 - M, 23)

# ---------- footer ----------
fy = H - 34
d.line([(M, fy - 10), (W - M, fy - 10)], fill=INK, width=2)
f_f = font(SANS, 15)
foot = "All events of Saturday 5 December 2026  •  Sources: Reuters, BBC, AP, BLS"
fw = d.textlength(foot, font=f_f)
d.text(((W - fw) / 2, fy), foot, font=f_f, fill=GREY)

img.save("/home/hatch/workspace/makefun/news-image-20261205/entry.png", optimize=True)
print("saved")
