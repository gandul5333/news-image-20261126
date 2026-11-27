#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news poster (1024x1024 PNG).

Fresh code written for the news-image-20261126 bounty. Pure Pillow,
system DejaVu fonts, no network, no copied artwork. Layout: masthead,
lead story with drawn art, six story cards in two rows, red ticker.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 243, 232)
INK = (28, 28, 28)
RED = (168, 24, 34)
NAVY = (24, 52, 82)
TEAL = (18, 96, 84)
GOLD = (196, 140, 32)
GREY = (92, 88, 78)
FAINT = (206, 199, 183)
CARD = (255, 253, 245)

FONTS = "/usr/share/fonts/truetype/dejavu/"


def fnt(name, size):
    return ImageFont.truetype(FONTS + name, size)


SERIF_B = lambda s: fnt("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: fnt("DejaVuSerif.ttf", s)
SANS_B = lambda s: fnt("DejaVuSans-Bold.ttf", s)
SANS = lambda s: fnt("DejaVuSans.ttf", s)


def wrap(d, text, font, max_w):
    """Greedy word wrap, returns lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, max_w, leading, fill=INK):
    for line in wrap(d, text, font, max_w):
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def masthead(d):
    d.rectangle([20, 20, W - 20, H - 20], outline=INK, width=2)
    d.rectangle([24, 24, W - 24, H - 24], outline=FAINT, width=1)
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(56)
    d.text(((W - d.textlength(title, font=tf)) / 2, 34), title, font=tf,
           fill=INK)
    date = "THURSDAY 26 NOVEMBER 2026"
    df = SANS_B(27)
    d.text(((W - d.textlength(date, font=df)) / 2, 104), date, font=df,
           fill=RED)
    d.line([60, 146, W - 60, 146], fill=INK, width=3)
    d.line([60, 151, W - 60, 151], fill=INK, width=1)


def lead_art(d, x0, y0, x1, y1):
    """Kuwait desert dusk: sand, military compound, drone, explosion."""
    d.rectangle([x0, y0, x1, y1], fill=(42, 54, 74))
    d.rectangle([x0, y0, x1, y0 + 46], fill=(96, 82, 88))
    d.rectangle([x0, y0 + 46, x1, y0 + 78], fill=(150, 96, 66))
    # low sun
    d.ellipse([x0 + 18, y0 + 16, x0 + 62, y0 + 60], fill=(236, 158, 58))
    # desert ground
    d.rectangle([x0, y0 + 78, x1, y1], fill=(176, 138, 88))
    d.line([x0, y0 + 150, x1, y0 + 138], fill=(150, 112, 66), width=4)
    d.line([x0, y0 + 190, x1, y0 + 182], fill=(150, 112, 66), width=3)
    # compound: low buildings and a watchtower
    bx, by = x0 + 16, y1 - 88
    d.rectangle([bx, by, bx + 96, by + 52], fill=(104, 92, 72))
    d.rectangle([bx + 8, by - 18, bx + 88, by], fill=(88, 78, 60))
    d.rectangle([bx + 118, by - 66, bx + 138, by + 52], fill=(88, 78, 60))
    d.rectangle([bx + 110, by - 82, bx + 146, by - 66], fill=(72, 62, 48))
    for wx in (bx + 20, bx + 48, bx + 76):
        d.rectangle([wx, by + 12, wx + 12, by + 28], fill=(60, 52, 40))
    # explosion over the compound
    ex, ey = bx + 150, by - 30
    d.polygon([(ex - 46, ey + 26), (ex - 30, ey - 18), (ex - 12, ey + 2),
               (ex, ey - 34), (ex + 14, ey - 4), (ex + 30, ey - 26),
               (ex + 46, ey + 26)], fill=(232, 118, 28))
    d.polygon([(ex - 22, ey + 26), (ex - 10, ey - 6), (ex + 4, ey + 10),
               (ex + 12, ey - 14), (ex + 24, ey + 26)], fill=(246, 198, 70))
    # smoke puffs
    for cx, cy, r in [(ex - 18, ey - 44, 12), (ex + 6, ey - 58, 15),
                      (ex + 30, ey - 46, 11)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(96, 90, 84))
    # drone silhouette in the sky
    dx, dy = x1 - 96, y0 + 30
    d.line([dx - 26, dy, dx + 26, dy], fill=(12, 12, 14), width=4)
    d.line([dx, dy - 8, dx, dy + 8], fill=(12, 12, 14), width=4)
    for px, py in [(dx - 26, dy), (dx + 26, dy)]:
        d.ellipse([px - 9, py - 3, px + 9, py + 3], fill=(12, 12, 14))
    d.rectangle([dx - 8, dy - 4, dx + 8, dy + 6], fill=(12, 12, 14))
    d.text((x0 + 10, y0 + 8), "KUWAIT CITY", font=SANS_B(13),
           fill=(255, 255, 255))


def lead(d):
    y = 168
    d.text((40, y), "LEAD STORY  •  THE GULF", font=SANS_B(17), fill=RED)
    y += 30
    y = para(d, 40, y, "Drone strike in Kuwait kills two Italian technicians",
             SERIF_B(33), 600, 40)
    y += 6
    para(d, 40, y,
         "Two Italian technicians were killed when a drone hit a Kuwaiti "
         "military site on Thursday. Italy blamed an Iranian drone; Tehran "
         "denied any role. It was the second reported Iranian attack on the "
         "US-allied Gulf state this month.",
         SANS(18), 600, 24)
    lead_art(d, 672, 168, 984, 408)


def card_top(d, x0, y0, x1, kicker, colour):
    d.rectangle([x0, y0, x1, y0 + 30], fill=colour)
    d.text((x0 + 12, y0 + 6), kicker, font=SANS_B(15), fill=(255, 255, 255))


def icon_missile(d, x, y):
    # missile streaking down at a building
    d.polygon([(x + 20, y + 2), (x + 30, y + 22), (x + 26, y + 34),
               (x + 14, y + 34), (x + 10, y + 22)], fill=NAVY)
    d.polygon([(x + 10, y + 30), (x + 4, y + 46), (x + 14, y + 40)],
              fill=RED)
    d.polygon([(x + 30, y + 30), (x + 36, y + 46), (x + 26, y + 40)],
              fill=RED)
    d.rectangle([x + 44, y + 40, x + 66, y + 60], fill=(120, 118, 110))
    d.rectangle([x + 48, y + 46, x + 54, y + 52], fill=INK)
    d.rectangle([x + 58, y + 46, x + 62, y + 52], fill=INK)


def icon_flame(d, x, y):
    # oil drop with flame
    d.polygon([(x + 34, y + 2), (x + 56, y + 34), (x + 50, y + 56),
               (x + 18, y + 56), (x + 12, y + 34)], fill=(20, 20, 22))
    d.polygon([(x + 26, y + 22), (x + 34, y + 8), (x + 40, y + 24),
               (x + 46, y + 30), (x + 34, y + 48), (x + 22, y + 30)],
              fill=(232, 120, 30))
    d.text((x + 4, y + 58), "BRENT ▲", font=SANS_B(13), fill=RED)


def icon_euro(d, x, y):
    # euro coin
    d.ellipse([x + 6, y + 4, x + 62, y + 60], fill=GOLD)
    d.ellipse([x + 12, y + 10, x + 56, y + 54], outline=(150, 104, 20),
              width=2)
    d.text((x + 20, y + 12), "€", font=SERIF_B(36), fill=NAVY)


def icon_chart(d, x, y):
    # falling bar chart
    bars = [(x + 8, 26), (x + 22, 18), (x + 36, 34), (x + 50, 44)]
    for bx, bh in bars:
        d.rectangle([bx, y + 56 - bh, bx + 10, y + 56], fill=NAVY)
    d.text((x + 2, y + 58), "77,000", font=SANS_B(13), fill=NAVY)


def icon_storm(d, x, y):
    # storm cloud with lightning
    d.ellipse([x + 6, y + 14, x + 38, y + 40], fill=(70, 76, 88))
    d.ellipse([x + 24, y + 6, x + 58, y + 36], fill=(70, 76, 88))
    d.ellipse([x + 12, y + 22, x + 52, y + 44], fill=(90, 96, 108))
    d.polygon([(x + 34, y + 40), (x + 26, y + 58), (x + 36, y + 58),
               (x + 30, y + 70), (x + 46, y + 48), (x + 36, y + 48)],
              fill=(246, 198, 70))


def icon_syringe(d, x, y):
    # syringe, diagonal
    d.line([x + 12, y + 52, x + 44, y + 20], fill=TEAL, width=6)
    d.rectangle([x + 40, y + 8, x + 56, y + 24], fill=TEAL)
    d.line([x + 52, y + 12, x + 62, y + 2], fill=INK, width=3)
    d.rectangle([x + 8, y + 48, x + 18, y + 58], fill=INK)
    d.ellipse([x + 54, y + 44, x + 64, y + 54], fill=RED)


def card(d, x0, y0, x1, y1, kicker, colour, headline, body, icon):
    d.rectangle([x0, y0, x1, y1], fill=CARD, outline=INK, width=1)
    card_top(d, x0, y0, x1, kicker, colour)
    text_w = x1 - x0 - 24 - 72
    y = y0 + 42
    y = para(d, x0 + 12, y, headline, SERIF_B(19), text_w, 23)
    y += 4
    para(d, x0 + 12, y, body, SANS(14), text_w, 19)
    icon(d, x1 - 66, y0 + 30 + ((y1 - y0 - 30) - 64) // 2)


def rows(d):
    cw, gap = 304, 16
    x0 = 40
    r1y0, r1y1 = 424, 648
    r2y0, r2y1 = 664, 888
    card(d, x0, r1y0, x0 + cw, r1y1, "WAR IN UKRAINE", NAVY,
         "Missiles hit Kyiv mall; Trump tells Putin to pull back",
         "Russian missiles struck a Kyiv shopping centre, wounding seven. "
         "Trump said he asked Putin to pull back all military aggression "
         "against Europe.",
         icon_missile)
    card(d, x0 + cw + gap, r1y0, x0 + 2 * cw + gap, r1y1, "ENERGY", RED,
         "Houthis hit Saudi refinery as oil jumps",
         "Houthi drones hit Saudi Arabia's Jazan refinery, and tanker mine "
         "claims in Hormuz pushed Brent to its highest since 6 November.",
         icon_flame)
    card(d, x0 + 2 * cw + 2 * gap, r1y0, x0 + 3 * cw + 2 * gap, r1y1,
         "EUROPE", (90, 60, 20),
         "Spain's de Cos picked to lead the ECB",
         "European leaders chose former Bank of Spain governor Pablo "
         "Hernandez de Cos as the next president of the European Central "
         "Bank.",
         icon_euro)
    card(d, x0, r2y0, x0 + cw, r2y1, "BRITAIN", TEAL,
         "UK net migration falls to 77,000",
         "Net migration to Britain fell to 77,000 in the year to June 2026, "
         "the lowest since 1997 outside the pandemic.",
         icon_chart)
    card(d, x0 + cw + gap, r2y0, x0 + 2 * cw + gap, r2y1, "USA", (120, 30, 30),
         "Thanksgiving storms cut power to 800,000",
         "Storms on both US coasts left more than 800,000 customers without "
         "power, and the Macy's parade was postponed for the first time in "
         "100 years.",
         icon_storm)
    card(d, x0 + 2 * cw + 2 * gap, r2y0, x0 + 3 * cw + 2 * gap, r2y1,
         "HEALTH", (20, 70, 110),
         "Cheaper HIV prevention jab reaches Africa",
         "Lenacapavir, a twice-yearly HIV prevention injection, has begun "
         "reaching Africa at a lower cost.",
         icon_syringe)


def ticker(d):
    y0, y1 = 900, 976
    d.rectangle([40, y0, 984, y1], fill=RED)
    d.text((56, y0 + 8), "ALSO TODAY", font=SANS_B(15), fill=(255, 220, 120))
    items = (
        "Egypt: fuel tanker crash in Cairo kills 31  •  "
        "Indonesia: mine flood in Bogor kills 13, 13 missing  •  "
        "Gaza: Israeli strikes kill nine  •  "
        "DR Congo: Ebola cases pass 12,000"
    )
    f = SANS(16)
    lines = wrap(d, items, f, 984 - 56 - 16)
    yy = y0 + 30
    for line in lines[:2]:
        d.text((56, yy), line, font=f, fill=(255, 255, 255))
        yy += 21
    d.text((40, 984), "Sources: Reuters, BBC, 26 November 2026  •  "
           "All events happened or were first reported on this day.",
           font=SANS(11), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    lead(d)
    rows(d)
    ticker(d)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
