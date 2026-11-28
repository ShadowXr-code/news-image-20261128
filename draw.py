#!/usr/bin/env python3
"""Draw the front page of THE WORLD IN ONE DAY for Saturday 28 November 2026.

A newspaper front page drawn with PIL: masthead, a lead story on the Strait
of Hormuz, four secondary stories (Ukraine, Gaza, oil markets, Taiwan) and an
also-today ticker. All facts are as reported on 28 November 2026.
Run: python3 draw.py  -> writes entry.png (1024x1024) in this directory.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 36                      # side margin
CW = W - 2 * M              # content width = 952

PAPER = (245, 239, 224)     # cream paper
INK = (26, 26, 26)
RED = (178, 34, 34)
GREY = (90, 90, 90)
SEA = (46, 74, 98)
SKY = (200, 214, 223)
ORANGE = (230, 110, 30)
YELLOW = (232, 178, 58)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text(d, x, y, lines, fnt, fill=INK, lh=None):
    if lh is None:
        lh = int(fnt.size * 1.22)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(d, x0, x1, y, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- icons
def icon_bolt(d, x, y, s=26):
    pts = [(x + s * 0.55, y), (x + s * 0.15, y + s * 0.62),
           (x + s * 0.45, y + s * 0.62), (x + s * 0.30, y + s),
           (x + s * 0.80, y + s * 0.38), (x + s * 0.48, y + s * 0.38)]
    d.polygon(pts, fill=YELLOW, outline=INK)


def icon_rain(d, x, y, s=26):
    d.polygon([(x + s * 0.5, y), (x + s, y + s * 0.55), (x, y + s * 0.55)],
              fill=(70, 110, 140))
    for dx in (0.15, 0.5, 0.85):
        d.line([(x + s * dx, y + s * 0.68), (x + s * dx - 3, y + s * 0.95)],
               fill=(70, 110, 140), width=3)


def icon_chart(d, x, y, s=26):
    d.line([(x, y + s), (x, y)], fill=INK, width=2)
    d.line([(x, y + s), (x + s, y + s)], fill=INK, width=2)
    d.line([(x + 2, y + s - 4), (x + s * 0.4, y + s * 0.55),
            (x + s * 0.62, y + s * 0.68), (x + s - 2, y + 3)],
           fill=(46, 139, 87), width=3)


def icon_ballot(d, x, y, s=26):
    d.rectangle([x + 2, y + s * 0.35, x + s - 2, y + s - 2],
                outline=INK, width=2)
    d.line([(x + s * 0.2, y + s * 0.15), (x + s * 0.45, y + s * 0.32),
            (x + s * 0.85, y)], fill=RED, width=3)


# ------------------------------------------------------- lead illustration
def draw_strait(d, x, y, w, h):
    """Two tankers in a strait, one burning, mines in the water."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # distant coast
    d.polygon([(x, y + h * 0.30), (x + w * 0.25, y + h * 0.18),
               (x + w * 0.55, y + h * 0.30), (x + w, y + h * 0.22),
               (x + w, y + h * 0.34), (x, y + h * 0.34)], fill=(140, 150, 140))
    # sea
    d.rectangle([x, y + h * 0.34, x + w, y + h], fill=SEA)
    for i in range(6):
        yy = y + h * (0.45 + 0.09 * i)
        d.line([(x + 10, yy), (x + w - 10, yy)], fill=(70, 105, 135), width=2)

    def tanker(cx, cy, s, burning):
        # hull
        d.polygon([(cx - s, cy), (cx + s, cy), (cx + s * 0.85, cy + s * 0.28),
                   (cx - s * 0.85, cy + s * 0.28)], fill=INK)
        # deck + funnel
        d.rectangle([cx - s * 0.55, cy - s * 0.28, cx + s * 0.55, cy],
                    fill=(60, 60, 60))
        d.rectangle([cx + s * 0.3, cy - s * 0.55, cx + s * 0.5, cy - s * 0.28],
                    fill=RED)
        if burning:
            d.polygon([(cx - s * 0.35, cy - s * 0.28),
                       (cx - s * 0.10, cy - s * 1.05),
                       (cx + s * 0.15, cy - s * 0.28)], fill=ORANGE)
            d.polygon([(cx - s * 0.12, cy - s * 0.28),
                       (cx + s * 0.05, cy - s * 0.80),
                       (cx + s * 0.28, cy - s * 0.28)], fill=YELLOW)
            for ox, oy, r in ((-s * 0.15, -s * 1.25, 9), (s * 0.12, -s * 1.45, 7),
                              (s * 0.35, -s * 1.2, 6)):
                d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r],
                          fill=(120, 120, 120))

    tanker(x + w * 0.30, y + h * 0.62, 62, burning=True)
    tanker(x + w * 0.72, y + h * 0.70, 52, burning=False)

    def mine(cx, cy, r):
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.line([(cx, cy), (cx + (r + 7) * math.cos(a),
                               cy + (r + 7) * math.sin(a))],
                   fill=INK, width=3)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)

    mine(x + w * 0.52, y + h * 0.86, 9)
    mine(x + w * 0.88, y + h * 0.82, 8)
    mine(x + w * 0.08, y + h * 0.88, 8)


# ------------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    title = font(SERIF_B, 58)
    d.text(((W - title.getlength("THE WORLD IN ONE DAY")) / 2, 26),
           "THE WORLD IN ONE DAY", font=title, fill=INK)
    rule(d, M, W - M, 104, 3)
    date_f = font(SANS_B, 23)
    dateline = "SATURDAY 28 NOVEMBER 2026"
    d.text(((W - date_f.getlength(dateline)) / 2, 112), dateline,
           font=date_f, fill=RED)
    rule(d, M, W - M, 146, 2)

    # ---- lead story
    y = 158
    kick = font(SANS_B, 19)
    d.text((M, y), "THE STRAIT OF HORMUZ", font=kick, fill=RED)
    y += 30
    head = font(SERIF_B, 40)
    y = draw_text(d, M, y,
                  wrap("TWO MORE TANKERS HIT MINES AS THE STRAIT CLOSES",
                       head, CW), head, lh=48)
    y += 6
    stand = font(SERIF, 20)
    y = draw_text(d, M, y,
                  wrap("Iran's Guards say two tankers exploded and burned on "
                       "Friday night. Washington calls the account a "
                       "fabrication. Three hundred ships are stuck, and oil "
                       "terminals shut for 90 days.",
                       stand, CW), stand, lh=26)
    draw_strait(d, M, 414, CW, 92)
    rule(d, M, W - M, 520, 2)

    # ---- middle row: two stories
    col_w = (CW - 24) // 2
    mid_y = 534

    def story(x, kicker, icon, headline, body, head_size=26):
        kx = x + 34
        icon(d, x, mid_y + 1)
        kf = font(SANS_B, 18)
        d.text((kx, mid_y), kicker, font=kf, fill=RED)
        hf = font(SERIF_B, head_size)
        yy = draw_text(d, x, mid_y + 28,
                       wrap(headline, hf, col_w), hf, lh=32)
        bf = font(SERIF, 18)
        draw_text(d, x, yy + 4, wrap(body, bf, col_w), bf, lh=24)

    story(M, "UKRAINE", icon_bolt,
          "KYIV BRACES FOR A NEW BLOW TO THE GRID",
          "President Zelensky warns of a massive Russian strike on the "
          "power network. One hundred and fifty-five drones flew on Friday, "
          "power is cut in six regions, and Kyiv now restricts reporting on "
          "the damage.")
    story(M + col_w + 24, "GAZA", icon_rain,
          "AID WORKERS KILLED AS RAINS FLOOD SHELTERS",
          "An Israeli strike kills two aid workers outside a Gaza City "
          "clinic, taking the toll to 17. Winter rain floods tents holding "
          "more than a million displaced people.")
    rule(d, M, W - M, 792, 2)

    # ---- bottom row: two stories
    bot_y = 806

    def story2(x, kicker, icon, headline, body):
        kx = x + 34
        icon(d, x, bot_y + 1)
        kf = font(SANS_B, 18)
        d.text((kx, bot_y), kicker, font=kf, fill=RED)
        hf = font(SERIF_B, 26)
        yy = draw_text(d, x, bot_y + 28,
                       wrap(headline, hf, col_w), hf, lh=31)
        bf = font(SERIF, 16)
        draw_text(d, x, yy + 4, wrap(body, bf, col_w), bf, lh=20)

    story2(M, "MARKETS", icon_chart,
           "OIL'S FIRST WINNING WEEK IN NOVEMBER",
           "Brent crude holds near $95 a barrel, up about 3% on the week, "
           "its first gain after three losing weeks. Goldman lifts its "
           "forecast to $105.")
    story2(M + col_w + 24, "TAIWAN", icon_ballot,
           "TAIWAN VOTES AS CHINA'S JETS CIRCLE",
           "Taiwan votes in local elections, a test before the 2028 "
           "presidential race. Thirty-three Chinese aircraft and eight "
           "warships are reported around the island.")
    rule(d, M, W - M, 966, 2)

    # ---- ticker (two lines)
    d.rectangle([M, 974, W - M, 1020], fill=RED)
    tick = font(SANS_B, 15)
    d.text((M + 12, 981),
           "ALSO TODAY:  Spain votes tomorrow  •  OPEC+ meets Sunday  •  "
           "Pentagon silent on Cloud One hack",
           font=tick, fill=(255, 255, 255))
    d.text((M + 12, 1000),
           "Houthi missile at Riyadh shot down  •  Cargo ship seized off "
           "Yemen  •  G7 backs a longer Gaza pause",
           font=tick, fill=(255, 255, 255))
    return img


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    build().save(os.path.join(here, "entry.png"), optimize=True)
    print("wrote entry.png")
