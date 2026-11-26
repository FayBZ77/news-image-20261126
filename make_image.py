#!/usr/bin/env python3
"""Draw the front page of The Daily Meridian for Thursday 26 November 2026.

Renders a 1024x1024 newspaper-style image that sums up the day's world
news and saves it as entry.png beside this script. Pure Pillow drawing:
masthead, a lead story with an oil-price panel, four story cards, a wide
war story strip, an "In Brief" band and a footer.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

W = H = 1024
MARGIN = 42
RIGHT = W - MARGIN
CW = W - 2 * MARGIN

PAPER = (247, 243, 234)
INK = (25, 24, 21)
SOFT = (88, 82, 72)
RULE = (25, 24, 21)
HAIR = (168, 158, 140)
RED = (172, 38, 30)
NAVY = (28, 52, 94)
TEAL = (13, 102, 88)
PLUM = (96, 44, 92)
PANEL = (22, 40, 66)
PANEL_GRID = (66, 90, 128)
AMBER = (243, 182, 74)
PANEL_TEXT = (232, 238, 248)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap against a pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, width, leading=1.28):
    """Draw wrapped text, return the y just below it."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def kicker(draw, x, y, label, color):
    """Small coloured section tag with white bold text."""
    f = font(SANS_B, 17)
    w = int(draw.textlength(label, font=f)) + 20
    draw.rectangle([x, y, x + w, y + 27], fill=color)
    draw.text((x + 10, y + 4), label, font=f, fill=(255, 255, 255))
    return y + 27


def story_card(draw, x, y, w, tag, color, headline, body):
    """One grid story: tag, serif headline, sans body. Returns bottom y."""
    y = kicker(draw, x, y, tag, color) + 10
    y = text_block(draw, x, y, headline, font(SERIF_B, 25), INK, w, 1.18) + 6
    y = text_block(draw, x, y, body, font(SANS, 18), (52, 49, 44), w, 1.3)
    return y


def oil_panel(draw, x, y, w, h):
    """Dark panel with a rising Brent crude line ending at $91.19."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL)
    draw.text((x + 18, y + 14), "BRENT CRUDE", font=font(SANS_B, 18),
              fill=PANEL_TEXT)
    gx0, gy0, gx1, gy1 = x + 18, y + 58, x + w - 18, y + h - 52
    for i in range(4):
        gy = gy0 + (gy1 - gy0) * i // 3
        draw.line([gx0, gy, gx1, gy], fill=PANEL_GRID, width=1)
    pts = [(0.00, 0.78), (0.18, 0.70), (0.36, 0.74), (0.54, 0.55),
           (0.72, 0.42), (0.86, 0.30), (1.00, 0.16)]
    xy = [(gx0 + (gx1 - gx0) * px, gy0 + (gy1 - gy0) * py) for px, py in pts]
    draw.line(xy, fill=AMBER, width=4)
    ex, ey = xy[-1]
    draw.ellipse([ex - 6, ey - 6, ex + 6, ey + 6], fill=AMBER)
    draw.text((gx0, y + h - 40), "$91.19", font=font(SERIF_B, 34), fill=AMBER)
    draw.text((gx0 + 128, y + h - 30), "+0.61% today",
              font=font(SANS, 16), fill=PANEL_TEXT)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.line([MARGIN, 34, RIGHT, 34], fill=RULE, width=3)
    name = "THE DAILY MERIDIAN"
    nf = font(SERIF_B, 66)
    nw = d.textlength(name, font=nf)
    d.text(((W - nw) / 2, 48), name, font=nf, fill=INK)
    d.line([MARGIN, 132, RIGHT, 132], fill=RULE, width=2)
    d.text((MARGIN, 142), "Thursday, 26 November 2026", font=font(SANS_B, 19),
           fill=INK)
    mid = "THE WORLD'S NEWS IN ONE PICTURE"
    mf = font(SANS, 16)
    d.text(((W - d.textlength(mid, font=mf)) / 2, 143), mid, font=mf,
           fill=SOFT)
    vol = "Vol. I · No. 26"
    d.text((RIGHT - d.textlength(vol, font=mf), 143), vol, font=mf, fill=SOFT)
    d.line([MARGIN, 172, RIGHT, 172], fill=RULE, width=3)

    # ---- lead story ----------------------------------------------------
    y = 190
    y = kicker(d, MARGIN, y, "GLOBAL ECONOMY · WASHINGTON", RED) + 12
    lead_f = font(SERIF_B, 44)
    for line in wrap(d, "US PROPOSES NEW TARIFFS ON 14 TRADING PARTNERS",
                     lead_f, 600):
        d.text((MARGIN, y), line, font=lead_f, fill=INK)
        y += 52
    y += 8
    text_block(
        d, MARGIN, y,
        "China, the European Union, Japan and India are among the "
        "partners named in Washington's new tariff plan. A sell-off in "
        "AI-linked shares added to the unease on world markets.",
        font(SANS, 20), (52, 49, 44), 600, 1.32)
    oil_panel(d, MARGIN + 636, 202, 304, 218)
    d.text((MARGIN + 636, 428),
           "Oil climbs as attacks on Saudi\nsites stir supply fears.",
           font=font(SANS, 15), fill=SOFT)

    d.line([MARGIN, 470, RIGHT, 470], fill=HAIR, width=2)

    # ---- four story cards, 2 x 2 ---------------------------------------
    col_w = (CW - 36) // 2
    x2 = MARGIN + col_w + 36
    top = 492
    story_card(
        d, MARGIN, top, col_w, "DISASTER · CAIRO", NAVY,
        "Fuel tanker fire kills at least 31 on ring road",
        "A fuel tanker overturned and burst into flames on Cairo's busy "
        "ring road. About 21 people were injured, Egypt's health "
        "ministry said.")
    story_card(
        d, x2, top, col_w, "MIDDLE EAST · YEMEN", TEAL,
        "Houthis strike Saudi ports and Ras Tanura refinery",
        "The attacks threaten Red Sea shipping and oil supply. The "
        "Saudi-led coalition said it intercepted missiles and drones "
        "over Sanaa.")
    top2 = 690
    d.line([MARGIN, top2 - 14, RIGHT, top2 - 14], fill=HAIR, width=1)
    story_card(
        d, MARGIN, top2, col_w, "EUROPE · BRUSSELS", PLUM,
        "EU leaders clash over €45bn loan for Ukraine",
        "Leaders met in Brussels split over the huge new loan for Kyiv "
        "and the bloc's next long-term budget, due to run to 2034.")
    story_card(
        d, x2, top2, col_w, "ASIA · PYONGYANG", RED,
        "Kim vows more tactical nuclear weapons",
        "Kim Jong Un said North Korea should deploy tactical nuclear "
        "weapons across more domains, state media KCNA reported.")

    # ---- wide war story -------------------------------------------------
    wy = 880
    d.line([MARGIN, wy - 12, RIGHT, wy - 12], fill=RULE, width=2)
    y = kicker(d, MARGIN, wy, "WAR IN UKRAINE", NAVY) + 8
    y = text_block(
        d, MARGIN, y,
        "UKRAINE STRIKES AIRBASE EAST OF MOSCOW — FIVE JETS DAMAGED",
        font(SERIF_B, 22), INK, CW, 1.15)
    d.text((MARGIN, y + 2),
           "Kyiv said the Savasleyka strike damaged three MiG-31 and "
           "two Su-34 jets.",
           font=font(SANS, 17), fill=(52, 49, 44))

    # ---- in brief band ---------------------------------------------------
    by = 976
    d.rectangle([MARGIN, by, RIGHT, by + 42], fill=(238, 231, 216))
    bf = font(SANS_B, 14)
    brief1 = ("IN BRIEF:  Spain votes Sunday in a snap election  ·  US jury "
              "finds Huawei guilty of stealing trade secrets")
    brief2 = ("US urges citizens to leave Iran  ·  FCC approves SpaceX plan "
              "for one million satellites  ·  Tube strike disrupts London")
    for i, line in enumerate((brief1, brief2)):
        lw = d.textlength(line, font=bf)
        d.text(((W - lw) / 2, by + 4 + i * 19), line, font=bf, fill=INK)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
