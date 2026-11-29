#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261128.

"Sum up 28 November's world news in one image": a newspaper front page
with a masthead naming the day, one lead story and six more stories in a
2x3 grid. Every icon is drawn from scratch with PIL primitives; no photos,
no copied artwork. Facts verified against AP / Reuters / CNN / AFP /
UN News reports of 28 November 2026 (see BUILD_REPORT.md).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (15, 42, 74)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
MUTED = (90, 90, 88)
CARD = (255, 255, 255)
FOOT = (110, 110, 108)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
F_REG = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, path, size, max_w):
    """Largest font size <= size that fits text in max_w, else the text wrapped."""
    while size > 10:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, 10)


# ---------------------------------------------------------------- icons
def icon_blast(d, cx, cy, r, c1, c2):
    """Jagged explosion burst."""
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=c1)
    pts2 = []
    for i in range(16):
        ang = math.pi * i / 8
        rad = r * 0.55 if i % 2 == 0 else r * 0.28
        pts2.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts2, fill=c2)


def icon_drone(d, cx, cy, r, c, _c2=None):
    """Quadcopter drone, top view: arms, rotor discs, body."""
    w = max(3, r // 8)
    for sx in (-1, 1):
        for sy in (-1, 1):
            ax, ay = cx + sx * r * 0.58, cy + sy * r * 0.58
            d.line([cx, cy, ax, ay], fill=c, width=w)
            d.ellipse([ax - r * 0.34, ay - r * 0.13, ax + r * 0.34, ay + r * 0.13],
                      outline=c, width=max(2, r // 12))
    d.ellipse([cx - r * 0.34, cy - r * 0.26, cx + r * 0.34, cy + r * 0.26],
              fill=c)
    d.ellipse([cx - r * 0.12, cy - r * 0.12, cx + r * 0.12, cy + r * 0.12],
              fill=(255, 255, 255))


def icon_ballot(d, cx, cy, r, c, _c2=None):
    """Ballot box with a checked slip."""
    d.rounded_rectangle([cx - r * 0.55, cy - r * 0.10, cx + r * 0.55, cy + r * 0.60],
                        radius=r * 0.10, fill=c)
    d.rectangle([cx - r * 0.70, cy - r * 0.28, cx + r * 0.70, cy - r * 0.06],
                fill=c)
    d.rectangle([cx - r * 0.22, cy - r * 0.16, cx + r * 0.22, cy - r * 0.10],
                fill=(255, 255, 255))
    # slip sticking out, tilted
    d.polygon([(cx - r * 0.30, cy - r * 0.95), (cx + r * 0.30, cy - r * 0.75),
               (cx + r * 0.18, cy - r * 0.30), (cx - r * 0.42, cy - r * 0.50)],
              fill=(255, 255, 255), outline=c)
    d.line([(cx - r * 0.28, cy - r * 0.62), (cx - r * 0.10, cy - r * 0.42),
            (cx + r * 0.18, cy - r * 0.68)], fill=c, width=max(3, r // 10))


def icon_parliament(d, cx, cy, r, c, _c2=None):
    """Parliament building: pediment, columns, base."""
    d.polygon([(cx - r * 0.75, cy - r * 0.15), (cx + r * 0.75, cy - r * 0.15),
               (cx, cy - r * 0.70)], fill=c)
    d.rectangle([cx - r * 0.80, cy - r * 0.15, cx + r * 0.80, cy - r * 0.02],
                fill=c)
    for i in (-2, -1, 0, 1, 2):
        x = cx + i * r * 0.30
        d.rectangle([x - r * 0.07, cy, x + r * 0.07, cy + r * 0.55], fill=c)
    d.rectangle([cx - r * 0.80, cy + r * 0.55, cx + r * 0.80, cy + r * 0.68],
                fill=c)
    d.rectangle([cx - r * 0.88, cy + r * 0.68, cx + r * 0.88, cy + r * 0.78],
                fill=c)


def icon_rings(d, cx, cy, r, c, _c2=None):
    """Two interlocked wedding rings."""
    w = max(4, r // 6)
    rr = r * 0.52
    d.ellipse([cx - rr - r * 0.28, cy - rr, cx + rr - r * 0.28, cy + rr],
              outline=c, width=w)
    d.ellipse([cx - rr + r * 0.28, cy - rr, cx + rr + r * 0.28, cy + rr],
              outline=GOLD, width=w)


def icon_rocket(d, cx, cy, r, c, _c2=None):
    """Missile climbing, with flame."""
    d.polygon([(cx, cy - r * 0.85), (cx + r * 0.24, cy - r * 0.25),
               (cx - r * 0.24, cy - r * 0.25)], fill=c)
    d.rectangle([cx - r * 0.24, cy - r * 0.25, cx + r * 0.24, cy + r * 0.30],
                fill=c)
    d.polygon([(cx - r * 0.24, cy + r * 0.05), (cx - r * 0.48, cy + r * 0.42),
               (cx - r * 0.24, cy + r * 0.30)], fill=c)
    d.polygon([(cx + r * 0.24, cy + r * 0.05), (cx + r * 0.48, cy + r * 0.42),
               (cx + r * 0.24, cy + r * 0.30)], fill=c)
    d.ellipse([cx - r * 0.10, cy - r * 0.10, cx + r * 0.10, cy + r * 0.10],
              fill=(255, 255, 255))
    d.polygon([(cx - r * 0.15, cy + r * 0.34), (cx + r * 0.15, cy + r * 0.34),
               (cx, cy + r * 0.85)], fill=(255, 140, 40))


def icon_derrick(d, cx, cy, r, c, _c2=None):
    """Oil derrick with a droplet."""
    d.line([cx - r * 0.55, cy + r * 0.70, cx - r * 0.10, cy - r * 0.70], fill=c,
           width=max(4, r // 10))
    d.line([cx + r * 0.55, cy + r * 0.70, cx + r * 0.10, cy - r * 0.70], fill=c,
           width=max(4, r // 10))
    d.line([cx - r * 0.42, cy + r * 0.30, cx + r * 0.42, cy + r * 0.30], fill=c,
           width=max(3, r // 12))
    d.line([cx - r * 0.28, cy - r * 0.15, cx + r * 0.28, cy - r * 0.15], fill=c,
           width=max(3, r // 12))
    d.line([cx - r * 0.55, cy + r * 0.70, cx + r * 0.55, cy + r * 0.70], fill=c,
           width=max(4, r // 10))
    d.polygon([(cx + r * 0.55, cy + r * 0.15), (cx + r * 0.85, cy + r * 0.55),
               (cx + r * 0.25, cy + r * 0.55)], fill=(40, 90, 140))
    d.ellipse([cx + r * 0.38, cy + r * 0.30, cx + r * 0.72, cy + r * 0.64],
              fill=(40, 90, 140))


# ---------------------------------------------------------------- stories
# (tag, headline, summary, accent colour, badge colour, icon fn)
STORIES = [
    # lead story
    ("AFGHANISTAN  ·  DISASTER",
     "Blast beside Afghan school kills 10",
     "Mostly children among the 10 dead and 110 hurt; a mining explosives depot is blamed.",
     (178, 34, 34), (178, 34, 34), icon_blast),
    ("UKRAINE  ·  WAR",
     "Record drone night over Moscow",
     "1,246 drones downed, Russia says; 9 killed.",
     (30, 80, 160), (30, 80, 160), icon_drone),
    ("TAIWAN  ·  POLITICS",
     "Taiwan votes as China sends jets",
     "KMT holds Taipei and New Taipei; nuclear vote held.",
     (0, 120, 110), (0, 120, 110), icon_ballot),
    ("AUSTRALIA  ·  POLITICS",
     "Landslide ends Labor's 12 years",
     "Wilson first elected woman premier; Carroll loses seat.",
     (120, 60, 140), (120, 60, 140), icon_parliament),
    ("MYANMAR  ·  CONFLICT",
     "Airstrike hits wedding venue",
     "Moe Bye wedding hit; 5 children among the dead.",
     (160, 90, 20), (160, 90, 20), icon_rings),
    ("SAUDI ARABIA  ·  CONFLICT",
     "Missile at Riyadh intercepted",
     "Third weapon type in 72 hours, coalition says.",
     (140, 30, 60), (140, 30, 60), icon_rocket),
    ("FALKLANDS  ·  JUSTICE",
     "Court rejects Argentina's bid",
     "ITLOS votes 18–3; Sea Lion drilling proceeds.",
     (40, 90, 140), (40, 90, 140), icon_derrick),
]


def draw_lead(d, x, y, w, h, story):
    tag, head, summ, accent, badge, icon = story
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD)
    d.rounded_rectangle([x, y, x + 12, y + h], radius=6, fill=accent)
    cx, cy, r = x + 78, y + h // 2, 52
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 243, 234))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=accent, width=3)
    icon(d, cx, cy, 34, badge, (255, 190, 60) if icon is icon_blast else (255, 255, 255))
    tx = x + 152
    tf = font(F_BOLD, 22)
    d.text((tx, y + 16), tag, font=tf, fill=accent)
    hf = fit_font(d, head, F_BOLD, 40, w - 152 - 28)
    lines = wrap(d, head, hf, w - 152 - 28)
    ly = y + 48
    for ln in lines[:2]:
        d.text((tx, ly), ln, font=hf, fill=INK)
        ly += 46
    sf = font(F_REG, 25)
    slines = wrap(d, summ, sf, w - 152 - 28)
    sy = max(ly + 6, y + h - 34 - 25 * (len(slines[:2]) - 1))
    for ln in slines[:2]:
        d.text((tx, sy), ln, font=sf, fill=MUTED)
        sy += 29


def draw_card(d, x, y, w, h, story):
    tag, head, summ, accent, badge, icon = story
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD)
    d.rectangle([x + 10, y, x + w - 10, y + 8], fill=accent)
    cx, cy, r = x + 46, y + 52, 30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 243, 234))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=accent, width=2)
    icon(d, cx, cy, 20, badge, (255, 190, 60) if icon is icon_blast else (255, 255, 255))
    tx = x + 20
    tf = font(F_BOLD, 19)
    d.text((tx, y + 92), tag, font=tf, fill=accent)
    # headline: shrink until it wraps to at most 2 lines
    lines, hf = [], font(F_BOLD, 29)
    for size in (29, 27, 25):
        hf = font(F_BOLD, size)
        lines = wrap(d, head, hf, w - 40)
        if len(lines) <= 2:
            break
    lh = 35 if hf.size >= 29 else 33
    ly = y + 122
    for ln in lines[:2]:
        d.text((tx, ly), ln, font=hf, fill=INK)
        ly += lh
    # summary: shrink until at most 2 lines, bottom-anchored, never
    # overlapping the headline
    slines, sf = [], font(F_REG, 22)
    for size in (22, 21, 20):
        sf = font(F_REG, size)
        slines = wrap(d, summ, sf, w - 40)
        if len(slines) <= 2:
            break
    slines = slines[:2]
    sh = 26 if sf.size >= 22 else 24
    sy = y + h - 12 - sh * len(slines)
    assert sy >= ly + 4, (tag, lines, slines)
    for ln in slines:
        d.text((tx, sy), ln, font=sf, fill=MUTED)
        sy += sh
    print(tag, "| head:", lines, "| summ:", slines)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.text((28, 14), "THE WORLD IN ONE DAY", font=font(F_BOLD, 26), fill=GOLD)
    date = "SATURDAY, 28 NOVEMBER 2026"
    df = fit_font(d, date, F_BOLD, 56, W - 56)
    d.text((28, 48), date, font=df, fill=(255, 255, 255))
    d.rectangle([0, 132, W, 138], fill=GOLD)

    # lead story
    draw_lead(d, 28, 152, 968, 158, STORIES[0])

    # 2 x 3 grid
    gx, gy = 28, 326
    cw, chh, gap = 312, 276, 16
    for i, story in enumerate(STORIES[1:]):
        col, row = i % 3, i // 3
        draw_card(d, gx + col * (cw + gap), gy + row * (chh + gap),
                  cw, chh, story)

    # footer
    d.line([28, 916, 996, 916], fill=(200, 192, 175), width=2)
    ff = font(F_REG, 20)
    foot = "Sources: AP · Reuters · CNN · AFP · UN News — 28 November 2026"
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 932), foot, font=ff, fill=FOOT)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
