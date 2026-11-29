#!/usr/bin/env python3
"""Draw THE WORLD TODAY No. 334: a one-page newspaper front page that sums
up the world news of Sunday 29 November 2026 in a single 1024x1024 image.

Runs on this machine only (needs Pillow). The entry itself is entry.png plus
main.py, which copies it with the standard library alone.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (20, 20, 20)
RED = (163, 22, 33)
NAVY = (27, 58, 92)
GREY = (90, 86, 76)
SEA = (38, 92, 128)
SAND = (232, 214, 176)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, width, text, fnt, fill=INK, leading=1.35):
    step = int(fnt.size * leading)
    for line in wrap(d, text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def rule(d, x0, x1, y, weight=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=weight)


def kicker(d, x, y, text):
    d.text((x, y), text, font=font(SANS_B, 19), fill=RED)


def headline(d, x, y, width, text, size=34):
    fnt = font(SERIF, size)
    return para(d, x, y, width, text, fnt, leading=1.12)


def ballot_box(d, x, y, w, h):
    """A ballot box with a paper slip going in and a red tick."""
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=NAVY, outline=INK, width=3)
    d.rectangle([x + w * 0.08, y + h * 0.38, x + w * 0.92, y + h * 0.52],
                fill=NAVY, outline=INK, width=3)
    d.rectangle([x + w * 0.36, y + h * 0.10, x + w * 0.62, y + h * 0.44],
                fill=(255, 255, 255), outline=INK, width=3)
    d.line([(x + w * 0.40, y + h * 0.30), (x + w * 0.47, y + h * 0.38),
            (x + w * 0.58, y + h * 0.18)], fill=RED, width=5)
    d.text((x + w * 0.16, y + h * 0.62), "VOTE", font=font(SANS_B, 30),
           fill=(255, 255, 255))


def tanker(d, x, y, w, h):
    """A tanker on waves with a spiked mine beside it."""
    d.rectangle([x, y + h * 0.55, x + w, y + h * 0.72], fill=SEA)
    for i in range(4):
        d.arc([x + i * w / 4, y + h * 0.66, x + (i + 1) * w / 4, y + h * 0.86],
              0, 180, fill=(255, 255, 255), width=3)
    d.polygon([(x + w * 0.05, y + h * 0.55), (x + w * 0.95, y + h * 0.55),
               (x + w * 0.88, y + h * 0.30), (x + w * 0.12, y + h * 0.30)],
              fill=(60, 60, 60))
    for cx in (0.25, 0.55, 0.8):
        d.rectangle([x + w * cx, y + h * 0.10, x + w * (cx + 0.12), y + h * 0.32],
                    fill=(150, 60, 40), outline=INK, width=2)
    d.rectangle([x + w * 0.42, y + h * 0.02, x + w * 0.50, y + h * 0.12],
                fill=(255, 255, 255), outline=INK, width=2)
    mx, my, r = x + w * 0.86, y + h * 0.42, 12
    for ang in range(0, 360, 45):
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([(mx + dx * r, my + dy * r), (mx + dx * (r + 8), my + dy * (r + 8))],
               fill=INK, width=3)
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=INK)


def spain_flag(d, x, y, w, h):
    """Red-yellow-red bands with a ballot slip."""
    d.rectangle([x, y, x + w, y + h * 0.25], fill=(170, 20, 20))
    d.rectangle([x, y + h * 0.25, x + w, y + h * 0.75], fill=(255, 200, 40))
    d.rectangle([x, y + h * 0.75, x + w, y + h], fill=(170, 20, 20))
    d.text((x + w * 0.30, y + h * 0.30), "VOTA", font=font(SANS_B, 26), fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36  # margin
    right = W - m

    # Masthead.
    title = "THE WORLD TODAY"
    tf = font(SERIF, 86)
    d.text(((W - d.textlength(title, font=tf)) / 2, 26), title,
           font=tf, fill=INK)
    rule(d, m, right, 132, 5)
    rule(d, m, right, 140, 2)

    # Dateline.
    df = font(SANS_B, 21)
    d.text((m, 152), "No. 334", font=df, fill=INK)
    date = "SUNDAY, 29 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=df)) / 2, 152), date, font=df, fill=INK)
    tag = "ONE DAY'S NEWS"
    d.text((right - d.textlength(tag, font=df), 152), tag, font=df, fill=INK)
    rule(d, m, right, 188, 2)

    # Lead story: Taiwan decides. Headline left, art panel right.
    kicker(d, m, 204, "TAIWAN DECIDES  —  LOCAL ELECTIONS")
    y = headline(d, m, 232, 600, "KMT wins 11 of 22; nuclear vote passes", size=48)
    para(d, m, y + 10, 590,
         "The opposition Kuomintang wins most mayor and county posts; "
         "the referendum to restart nuclear power passes, 62% yes.",
         font(SANS, 22), leading=1.4)
    d.rectangle([668, 204, right, 430], outline=INK, width=3, fill=SAND)
    ballot_box(d, 716, 222, 216, 150)
    d.text((686, 384), "TAIPEI — ballots counted",
           font=font(SANS, 16), fill=GREY)
    d.text((686, 404), "overnight. Turnout high.",
           font=font(SANS, 16), fill=GREY)
    rule(d, m, right, 448, 2)

    # Row two: Hormuz (left) and Spain votes (right). Art sits beside each
    # headline; the body runs full column width underneath.
    col_w = (right - m - 28) // 2
    x2 = m + col_w + 28
    kicker(d, m, 466, "STRAIT OF HORMUZ")
    headline(d, m, 492, 300, "Two tankers hit mines and burn off Oman", size=28)
    tanker(d, m + 312, 492, 148, 104)
    para(d, m, 600, col_w,
         "Iran's navy says two more tankers exploded after striking mines "
         "near Khasab port. Two Italian technicians are killed by falling "
         "drone debris in Kuwait.",
         font(SANS, 20), leading=1.3)
    d.line([(col_w + m + 14, 466), (col_w + m + 14, 692)], fill=INK, width=2)

    kicker(d, x2, 466, "SPAIN VOTES TODAY")
    headline(d, x2, 492, 300, "Snap election: 38.7m choose 350 seats", size=28)
    spain_flag(d, x2 + 312, 492, 148, 104)
    para(d, x2, 600, col_w,
         "Polls open 09:00 to 20:00 in a snap general election, with 176 "
         "seats needed for a majority in Congress.",
         font(SANS, 20), leading=1.3)
    rule(d, m, right, 706, 2)

    # Row three: three short text stories.
    third = (right - m - 56) // 3
    xs = [m, m + third + 28, m + 2 * (third + 28)]
    stories = [
        ("KUNAR, AFGHANISTAN", "School blast toll rises to 10 dead, 110 hurt",
         "A blast beside a school in Asadabad kills 10 and wounds 110, "
         "most of them children."),
        ("DAVIS CUP", "Spain beats Britain 2–0, reaches the final",
         "Jodar beats Norrie and Alcaraz beats Fery in Bologna."),
        ("NEW YORK", "100th Macy's parade steps off a day late",
         "Postponed by the storm, the parade marches 2.5 miles with "
         "100 balloons."),
    ]
    for i, (kick, head, body) in enumerate(stories):
        x = xs[i]
        kicker(d, x, 724, kick)
        y = headline(d, x, 750, third, head, size=24)
        para(d, x, y + 6, third, body, font(SANS, 18), leading=1.3)
        if i < 2:
            d.line([(x + third + 14, 724), (x + third + 14, 872)],
                   fill=INK, width=2)
    rule(d, m, right, 888, 2)

    # Footer briefs band.
    d.rectangle([m, 904, right, 988], fill=NAVY)
    bf = font(SANS_B, 19)
    d.text((m + 16, 914), "ALSO TODAY", font=bf, fill=(255, 210, 90))
    briefs = ("Gaza: funerals for two MSF staff killed Friday  •  "
              "Kyiv: Zelensky confirms the sea-drone sinking of the corvette "
              "Merkury  •  Karachi: collapse toll reaches 11  •  US Air "
              "Force cloud platform hacked")
    para(d, m + 16, 940, right - m - 32, briefs, font(SANS, 17),
         fill=(255, 255, 255), leading=1.3)

    # Colophon.
    d.text((m, 998),
           "THE WORLD TODAY — the news of Sunday 29 November 2026, "
           "as first reported on that day.",
           font=font(SANS, 16), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
