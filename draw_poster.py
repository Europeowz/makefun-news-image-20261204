#!/usr/bin/env python3
"""Draw the news-image-20261204 poster: a newspaper front page summing up
Friday, 4 December 2026 in six verified stories. Pillow + DejaVu fonts
already on this machine; no network. Writes entry.png (1024x1024)."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (25, 25, 25)
RED = (178, 34, 34)
GREY = (110, 105, 95)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"

f_title = ImageFont.truetype(SERIF_B, 62)
f_date = ImageFont.truetype(SANS_B, 30)
f_sub = ImageFont.truetype(SANS, 17)
f_kick = ImageFont.truetype(SANS_B, 15)
f_head = ImageFont.truetype(SANS_B, 23)
f_body = ImageFont.truetype(SANS, 16)
f_foot = ImageFont.truetype(SANS, 13)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(draw, text, font, width):
    """Greedy word wrap to the given pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def center(y, text, font, fill=INK):
    d.text((W / 2, y), text, font=font, fill=fill, anchor="ma")


# ---- masthead ----
center(18, "THE WORLD IN ONE DAY", f_title)
d.line([(16, 96), (1008, 96)], fill=INK, width=3)
center(106, "Friday, 4 December 2026", f_date, fill=RED)
center(140, "SIX STORIES  |  ONE DAY  |  AROUND THE WORLD", f_sub, fill=GREY)
d.line([(16, 168), (1008, 168)], fill=INK, width=2)

# ---- story data: (band colour, kicker, headline, summary, icon) ----
STORIES = [
    ("#1f3a5f", "PHOENIX  |  CHIPS",
     "Trump breaks ground on TSMC's $265bn Arizona chip plant",
     "The president travels to Phoenix to open work on a fifth fab and new "
     "south campus, a project put at 21,000 jobs, as the US pushes to make "
     "more advanced chips at home.",
     "chip"),
    ("#5b2333", "WASHINGTON  |  CLEMENCY",
     "Trump signs 63 pardons in biggest clemency batch of his term",
     "The grants cover drug cases and nine Clean Air Act convictions, and take "
     "his second-term pardons past 280, as scrutiny grows over a clemency "
     "process said to bypass the Justice Department.",
     "pardon"),
    ("#2e4a3a", "KYIV  |  DRONE WAR",
     "Ukraine answers with a 918-drone wave after Russian strikes kill dozens",
     "Kyiv launches hundreds of drones at Russia overnight; Moscow says it "
     "downed 918 across more than 20 regions, 66 near the capital, and hit "
     "two cargo ships off Odesa.",
     "drone"),
    ("#8a5a18", "JAKARTA  |  UNREST",
     "Papua riots leave 38 dead; rights body urges calm",
     "Amnesty cites figures of at least 38 dead and 80 hurt after an arson "
     "attack on a Papuan dormitory set off days of rioting; Indonesia's "
     "rights body urges restraint.",
     "flame"),
    ("#37474f", "LOS ANGELES  |  QUAKE",
     "4.0 quake rattles Los Angeles off Manhattan Beach",
     "The midday tremor, five miles offshore, shakes the South Bay five days "
     "after a 5.0 quake in the same zone; a 2.5 aftershock follows. No major "
     "damage is reported.",
     "quake"),
    ("#3d3a5c", "SEOUL  |  JUSTICE",
     "South Korea's top court locks in five years for ex-first lady",
     "Kim Keon Hee's sentence for taking luxury gifts in return for favours "
     "is final, taking her total prison time to nine years with an earlier "
     "four-year term.",
     "court"),
]


def icon_chip(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    d.rounded_rectangle([cx - 52, cy - 42, cx + 52, cy + 42], radius=8,
                        fill=(216, 222, 233), outline=(25, 25, 25), width=3)
    d.rectangle([cx - 26, cy - 22, cx + 26, cy + 22], fill=(31, 58, 95),
                outline=(25, 25, 25), width=2)
    for i in range(5):
        px = cx - 40 + i * 20
        d.line([(px, cy - 42), (px, cy - 56)], fill=(216, 222, 233), width=5)
        d.line([(px, cy + 42), (px, cy + 56)], fill=(216, 222, 233), width=5)
    for i in range(4):
        py = cy - 30 + i * 20
        d.line([(cx - 52, py), (cx - 66, py)], fill=(216, 222, 233), width=5)
        d.line([(cx + 52, py), (cx + 66, py)], fill=(216, 222, 233), width=5)


def icon_pardon(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 58, cy - 44, cx + 58, cy + 44], fill=(255, 255, 255),
                outline=(25, 25, 25), width=3)
    for i, yy in enumerate(range(cy - 28, cy + 6, 12)):
        d.line([(cx - 44, yy), (cx + 20, yy)], fill=(120, 120, 120), width=3)
    d.ellipse([cx + 22, cy + 8, cx + 52, cy + 38], fill=(178, 34, 34),
              outline=(25, 25, 25), width=2)
    d.polygon([(cx + 30, cy + 36), (cx + 24, cy + 58), (cx + 34, cy + 50),
               (cx + 44, cy + 58), (cx + 38, cy + 36)], fill=(178, 34, 34))


def icon_drone(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    for sx, sy in [(-48, -28), (48, -28), (-48, 28), (48, 28)]:
        d.line([(cx, cy), (cx + sx, cy + sy)], fill=(240, 240, 240), width=4)
        d.ellipse([cx + sx - 16, cy + sy - 6, cx + sx + 16, cy + sy + 6],
                  outline=(240, 240, 240), width=4)
    d.ellipse([cx - 26, cy - 16, cx + 26, cy + 16], fill=(240, 240, 240),
              outline=(25, 25, 25), width=2)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(46, 74, 58))
    # dotted flight path rising from the lower-left corner to the drone
    for i in range(6):
        px = x + 16 + i * 16
        py = y + h - 10 - i * 9
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 214, 90))


def icon_flame(x, y, w, h):
    cx, base = x + w // 2, y + h - 14
    d.polygon([(cx - 58, base), (cx - 52, base - 34), (cx - 34, base - 22),
               (cx - 30, base - 52), (cx - 12, base - 30), (cx, base - 66),
               (cx + 14, base - 28), (cx + 30, base - 50), (cx + 34, base - 20),
               (cx + 54, base - 32), (cx + 58, base)],
              fill=(232, 90, 40), outline=(25, 25, 25), width=2)
    d.polygon([(cx - 26, base), (cx - 18, base - 26), (cx - 4, base - 12),
               (cx + 2, base - 34), (cx + 16, base - 14), (cx + 26, base)],
              fill=(255, 214, 90))


def icon_quake(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    # seismograph trace across the upper half of the band
    pts = [(x + 8, cy - 22), (x + 44, cy - 22), (x + 56, cy - 40), (x + 70, cy - 4),
           (x + 86, cy - 34), (x + 102, cy - 16), (x + 134, cy - 16), (x + 146, cy - 44),
           (x + 162, cy - 2), (x + 180, cy - 30), (x + 200, cy - 18),
           (x + 244, cy - 18), (x + 260, cy - 32), (x + 300, cy - 32)]
    d.line(pts, fill=(255, 214, 90), width=4, joint="curve")
    # city blocks along the base, split by a ground crack
    for bx, bh in [(-72, 34), (-30, 48), (16, 40), (52, 28)]:
        d.rectangle([cx + bx, cy + 52 - bh, cx + bx + 34, cy + 52],
                    fill=(200, 205, 210), outline=(25, 25, 25), width=2)
    d.line([(x, cy + 52), (x + 128, cy + 52), (x + 140, cy + 57),
            (x + 156, cy + 47), (x + 176, cy + 52), (x + w, cy + 52)],
           fill=(25, 25, 25), width=3)


def icon_court(x, y, w, h):
    cx, base = x + w // 2, y + h - 12
    d.polygon([(cx - 66, base - 74), (cx, base - 104), (cx + 66, base - 74)],
              fill=(216, 222, 233), outline=(25, 25, 25), width=3)
    for i in range(4):
        px = cx - 54 + i * 36
        d.rectangle([px, base - 70, px + 12, base - 16], fill=(240, 240, 240),
                    outline=(25, 25, 25), width=2)
    d.rectangle([cx - 72, base - 16, cx + 72, base - 6], fill=(216, 222, 233),
                outline=(25, 25, 25), width=2)
    d.rectangle([cx - 80, base - 6, cx + 80, base], fill=(240, 240, 240),
                outline=(25, 25, 25), width=2)


ICONS = {"chip": icon_chip, "pardon": icon_pardon, "drone": icon_drone,
         "flame": icon_flame, "quake": icon_quake, "court": icon_court}

# ---- grid: 3 columns x 2 rows ----
GX, GY, PW, PH, GAP = 16, 180, 322, 396, 13
for i, (band, kicker, head, body, icon) in enumerate(STORIES):
    col, row = i % 3, i // 3
    px = GX + col * (PW + GAP)
    py = GY + row * (PH + GAP)
    d.rectangle([px, py, px + PW, py + PH], outline=INK, width=2)
    d.rectangle([px + 2, py + 2, px + PW - 2, py + 118], fill=band)
    ICONS[icon](px + 2, py + 2, PW - 4, 116)
    tx = px + 14
    tw = PW - 28
    d.text((tx, py + 130), kicker, font=f_kick, fill=RED)
    y = py + 152
    for line in wrap(d, head, f_head, tw)[:3]:
        d.text((tx, y), line, font=f_head, fill=INK)
        y += 28
    y += 6
    for line in wrap(d, body, f_body, tw)[:6]:
        d.text((tx, y), line, font=f_body, fill=(60, 58, 52))
        y += 21

# ---- footer ----
fy = GY + 2 * PH + GAP + 8
d.line([(16, fy), (1008, fy)], fill=GREY, width=1)
center(fy + 8, "As reported on Friday, 4 December 2026  |  Sources: Reuters, AP, AFP, Yonhap, USGS",
       f_foot, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
