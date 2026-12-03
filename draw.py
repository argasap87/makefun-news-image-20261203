#!/usr/bin/env python3
"""Compose entry.png for make.fun news-image-20261203.

Layout: "One day, one circle" - six story panels ring a central clock-face
disc, joined by one thin gold circle: the whole world as one day.
All text is rendered here with PIL (DejaVu); the AI vignettes carry no text.
The two disaster panels (Mauritania boat, Gaza clinic) are drawn pictograms,
so nothing in the image depends on AI text rendering.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

W, H = 1024, 1024
NAVY = (14, 27, 46)
NAVY2 = (20, 38, 62)
GOLD = (201, 162, 39)
CREAM = (247, 242, 231)
INK = (18, 24, 34)
GREY = (74, 82, 94)
WHITE = (255, 255, 255)
RED = (178, 34, 34)
SAFFRON = (214, 122, 20)
TEAL = (18, 110, 130)
DARKBLUE = (24, 62, 110)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_image(path, w, h):
    """Centre-crop an image to exactly w x h."""
    im = Image.open(path).convert("RGB")
    iw, ih = im.size
    scale = max(w / iw, h / ih)
    im = im.resize((round(iw * scale), round(ih * scale)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def draw_boat(draw, x, y, w, h):
    """Capsized migrant boat on dark Atlantic waves (pictogram panel)."""
    draw.rectangle([x, y, x + w, y + h], fill=(16, 42, 84))
    for i in range(5):  # moonlit wave bands, kept inside the panel
        yy = y + 16 + i * 18
        draw.arc([x + 6, yy, x + w - 6, yy + 26], 180, 360,
                 fill=(120, 170, 220), width=4)
    # capsized hull: big white overturned hull, dark keel line on top
    cx, cy = x + w // 2, y + h // 2 - 8
    hull = [(cx - 88, cy - 2), (cx + 88, cy - 24), (cx + 70, cy + 14),
            (cx - 70, cy + 18)]
    draw.polygon(hull, fill=(238, 238, 232))
    draw.line([(cx - 88, cy - 2), (cx + 88, cy - 24)], fill=(40, 48, 60),
              width=7)
    draw.line([(cx + 34, cy - 22), (cx + 58, cy - 62)], fill=(220, 220, 210),
              width=5)  # mast poking out of the water
    draw.ellipse([cx - 108, cy + 22, cx - 76, cy + 54],
                 outline=(201, 162, 39), width=7)  # lifebuoy
    draw.ellipse([cx - 100, cy + 30, cx - 84, cy + 46], outline=(201, 162, 39),
                 width=3)
    draw.arc([x + 10, y + h - 28, x + w - 10, y + h + 4], 180, 360,
             fill=(200, 220, 245), width=5)


def draw_clinic(draw, x, y, w, h):
    """Field-clinic tent with a red cross (pictogram panel)."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(196, 164, 120))
    # rubble zigzag at the base
    for i in range(7):
        xx = x + 6 + i * 42
        draw.polygon([(xx, y + h - 22), (xx + 20, y + h - 40),
                      (xx + 42, y + h - 22)], fill=(120, 110, 100))
    cx, cy = x + w // 2, y + h // 2 + 4
    # tent: two roof slopes + walls
    draw.polygon([(cx - 96, cy + 34), (cx, cy - 52), (cx + 96, cy + 34)],
                 fill=(250, 248, 242))
    draw.rectangle([cx - 96, cy + 34, cx + 96, cy + 52], fill=(228, 222, 208))
    draw.rectangle([cx - 18, cy + 8, cx + 18, cy + 52], fill=(60, 58, 54))
    # red cross emblem on the tent
    draw.rectangle([cx - 8, cy - 38, cx + 8, cy - 6], fill=RED)
    draw.rectangle([cx - 24, cy - 30, cx + 24, cy - 14], fill=RED)
    # flag pole with a small red-cross flag
    draw.line([(x + w - 34, y + 8), (x + w - 34, y + h - 30)],
              fill=(90, 84, 74), width=4)
    draw.rectangle([x + w - 34, y + 8, x + w - 6, y + 30], fill=WHITE)
    draw.rectangle([x + w - 29, y + 13, x + w - 25, y + 25], fill=RED)
    draw.rectangle([x + w - 25, y + 17, x + w - 11, y + 21], fill=RED)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # faint stars over the navy field
    for (sx, sy, r) in [(60, 200, 2), (980, 180, 2), (940, 640, 2),
                        (80, 700, 2), (512, 60, 2), (300, 940, 2),
                        (720, 950, 2), (180, 420, 2), (850, 420, 2)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 140, 170))

    # ---- masthead ----
    f_date = font(BOLD, 58)
    f_sub = font(BOLD, 25)
    d.text((W // 2, 52), "THURSDAY 3 DECEMBER 2026", font=f_date,
           fill=WHITE, anchor="mm")
    d.line([(90, 96), (934, 96)], fill=GOLD, width=3)
    d.text((W // 2, 116), "T H E   W O R L D   I N   O N E   D A Y",
           font=f_sub, fill=GOLD, anchor="mm")

    # ---- the one gold circle joining all six stories ----
    d.ellipse([512 - 318, 505 - 318, 512 + 318, 505 + 318],
              outline=GOLD, width=5)

    # ---- central clock-face disc: one day ----
    d.ellipse([512 - 132, 505 - 132, 512 + 132, 505 + 132], fill=GOLD)
    # clock: ticks + hands at 3 o'clock (the 3rd of December)
    cx, cy, r = 512, 458, 58
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=4)
    for k in range(12):
        import math
        a = math.radians(k * 30)
        x1 = cx + (r - 10) * math.sin(a)
        y1 = cy - (r - 10) * math.cos(a)
        x2 = cx + (r - 2) * math.sin(a)
        y2 = cy - (r - 2) * math.cos(a)
        d.line([(x1, y1), (x2, y2)], fill=NAVY, width=4 if k % 3 == 0 else 2)
    d.line([(cx, cy), (cx, cy - 38)], fill=NAVY, width=6)   # to 12
    d.line([(cx, cy), (cx + 38, cy)], fill=NAVY, width=6)   # to 3
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=NAVY)
    d.text((512, 552), "ONE DAY", font=font(BOLD, 30), fill=NAVY,
           anchor="mm")
    d.text((512, 586), "SIX STORIES", font=font(BOLD, 20), fill=NAVY,
           anchor="mm")

    # ---- six story panels around the circle ----
    panels = [
        # (x, y, art, kicker, kicker colour, headline, fact)
        (36, 134, "kim", "BEIJING", RED,
         "KIM IN BEIJING",
         "First state visit in 15 years."),
        (688, 134, "buffett", "WALL STREET", (150, 110, 10),
         "BUFFETT DIES AT 96",
         "Tributes pour in worldwide."),
        (36, 386, "india", "NEW DELHI", SAFFRON,
         "850 SEATS, 33% WOMEN",
         "Lok Sabha passes the bills."),
        (688, 386, "boat", "THE ATLANTIC", DARKBLUE,
         "224 DEAD AT SEA",
         "Boat capsizes off Mauritania."),
        (36, 638, "mexico", "MEXICO CITY", (150, 70, 40),
         "QUAKE SHAKES MEXICO",
         "6.8 quake; felt in capital."),
        (688, 638, "clinic", "GAZA", RED,
         "MSF STAFF KILLED",
         "Strike hits clinic; 2 dead."),
    ]
    art_files = {
        "kim": "media-generation-kim-xi-beijing-0-bde07b08-8e0a-4dbb-bcd0-8fe4aeecc37d.webp",
        "buffett": "media-generation-buffett-tribute-0-1842a866-0ef1-4700-8aef-347636793fb9.webp",
        "india": "media-generation-india-parliament-0-d50a0b5f-d160-4c0c-9a1f-ff5125e94506.webp",
        "mexico": "media-generation-mexico-quake-0-15e07bdc-2d69-457c-98c6-b909f81f7eb7.webp",
    }
    PW, PH, IMG_H = 300, 240, 112
    f_kick = font(BOLD, 19)
    f_head = font(BOLD, 26)
    f_fact = font(REG, 19)
    for (x, y, art, kicker, kcol, headline, fact) in panels:
        d.rectangle([x, y, x + PW, y + PH], fill=CREAM)
        d.rectangle([x, y, x + PW, y + PH], outline=GOLD, width=3)
        if art in art_files:
            img.paste(fit_image(os.path.join(ASSETS, art_files[art]), PW, IMG_H),
                      (x, y))
        elif art == "boat":
            draw_boat(d, x, y, PW, IMG_H)
        else:
            draw_clinic(d, x, y, PW, IMG_H)
        d.rectangle([x, y + IMG_H, x + PW, y + IMG_H + 26], fill=kcol)
        d.text((x + 10, y + IMG_H + 13), kicker, font=f_kick, fill=WHITE,
               anchor="lm")
        ty = y + IMG_H + 26
        head_lines = wrap(d, headline, f_head, PW - 20)[:2]
        for line in head_lines:
            ty += 30
            d.text((x + 10, ty), line, font=f_head, fill=INK, anchor="lm")
        ty += 6
        fact_lines = wrap(d, fact, f_fact, PW - 20)
        fact_line = fact_lines[0]
        while len(fact_lines) > 1:  # keep the fact to one line, never spill
            fact_line = fact_line[:-4].rstrip() + "..." \
                if len(fact_line) > 4 else fact_line
            fact_lines = wrap(d, fact_line, f_fact, PW - 20)
        ty += 24
        d.text((x + 10, ty), fact_line, font=f_fact, fill=GREY, anchor="lm")

    # ---- bottom ticker: also today, two short lines that always fit ----
    d.rectangle([24, 890, 1000, 948], fill=NAVY2, outline=GOLD, width=2)
    d.text((512, 908),
           "ALSO TODAY:  \u2018slopaganda\u2019 is Oxford\u2019s Word of the Year",
           font=font(BOLD, 19), fill=WHITE, anchor="mm")
    d.text((512, 932),
           "Gukesh draws Game 7, trails Sindarov 2.5\u20134.5"
           "   \u2022   Brent crude tops $96",
           font=font(BOLD, 19), fill=WHITE, anchor="mm")

    # ---- sources line ----
    d.text((512, 972),
           "As reported on 3 December 2026  \u2014  BBC  \u2022  Reuters  \u2022  AP"
           "  \u2022  The Hindu  \u2022  Oxford University Press",
           font=font(REG, 17), fill=(150, 165, 185), anchor="mm")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
