#!/usr/bin/env python3
"""Draw the front page for 3 December 2026 as a 1024x1024 PNG.

Stories verified from the day's reporting (3 Dec 2026):
  - Warren Buffett dies at 96 (widely reported, 29 outlets)
  - Kim Jong Un arrives in Beijing by armoured train, first state visit to China
  - Michael Caine dies at 93
  - Washington Post: Iran used Starlink satellites in attacks on US forces
  - UN report: Israel committed war crimes in Lebanon
  - Magnitude 7.5 quake near Alaska's Aleutian Islands, tsunami warning
  - Magnitude 6.8 quake shakes southern Mexico
  - China tested an in-orbit space weapon in October, Pentagon confirms
  - Hackers breach the US Air Force's Cloud One platform
  - OpenAI files countersuit against Apple
  - Jannik Sinner to undergo knee surgery; Pantone names 'Aqua Splash' 2027 colour
Deterministic: no network, no time, no randomness. Output is entry.png.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
NAVY = (15, 42, 74)
RED = (178, 34, 34)
GOLD = (198, 156, 66)
GREY = (90, 90, 90)

DJ_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
DJ_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
DJ_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DJ_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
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


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


def fit_size(draw, text, path, max_size, max_w):
    """Largest font size (<= max_size) whose text fits max_w."""
    size = max_size
    while size > 20 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 2
    return size


def draw_chart(draw, x, y, w, h):
    """Small rising-market chart inside a framed box, label below it."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    for gy in (y + h // 3, y + 2 * h // 3):
        draw.line([(x + 8, gy), (x + w - 8, gy)], fill=(200, 192, 178), width=1)
    pts = [(x + 12, y + h - 18), (x + 45, y + h - 42), (x + 78, y + h - 30),
           (x + 112, y + h - 62), (x + 146, y + h - 48), (x + 180, y + h - 78),
           (x + w - 12, y + 16)]
    draw.line(pts, fill=RED, width=4, joint="curve")
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
    draw.text((x, y + h + 8), "BERKSHIRE HATHAWAY", font=font(DJ_SANS_B, 15), fill=GREY)


def draw_train(draw, x, y, w):
    """Simple armoured-train silhouette, about 34 px tall."""
    draw.rectangle([x, y, x + w, y + 20], fill=NAVY)
    for i in range(5):
        wx = x + 12 + i * 32
        draw.rectangle([wx, y + 4, wx + 18, y + 13], fill=PAPER)
    draw.rectangle([x + w - 52, y - 10, x + w - 28, y], fill=NAVY)
    for cx in (x + 20, x + 56, x + 92, x + 128, x + w - 16):
        draw.ellipse([cx - 7, y + 20, cx + 7, y + 34], fill=INK)
    draw.line([(x, y + 36), (x + w, y + 36)], fill=INK, width=3)


def draw_globe(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=4)
    for k in (-0.55, 0.0, 0.55):
        x0 = int(cx + k * r)
        draw.arc([x0 - int(r * 0.45), cy - r, x0 + int(r * 0.45), cy + r],
                 270, 90, fill=(255, 255, 255), width=2)
        draw.arc([x0 - int(r * 0.45), cy - r, x0 + int(r * 0.45), cy + r],
                 90, 270, fill=(255, 255, 255), width=2)
    for k in (-0.5, 0.0, 0.5):
        y0 = int(cy + k * r)
        draw.arc([cx - r, y0 - int(r * 0.5), cx + r, y0 + int(r * 0.5)],
                 180, 360, fill=(255, 255, 255), width=2)
        draw.arc([cx - r, y0 - int(r * 0.5), cx + r, y0 + int(r * 0.5)],
                 0, 180, fill=(255, 255, 255), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36  # margin
    cw = W - 2 * m
    col_w = (cw - 30) // 2

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    draw_globe(d, 78, 59, 40)
    d.text((140, 18), "THE WORLD IN ONE DAY", font=font(DJ_SERIF_B, 54), fill=(255, 255, 255))
    d.text((140, 78), "THURSDAY  ·  3 DECEMBER 2026", font=font(DJ_SANS_B, 26), fill=GOLD)
    d.rectangle([0, 118, W, 124], fill=RED)

    # ---- Lead story (dynamic vertical flow) ----
    y = 140
    d.text((m, y), "THE DAY'S LEAD STORY", font=font(DJ_SANS_B, 22), fill=RED)
    y += 32
    head_size = fit_size(d, "WARREN BUFFETT", DJ_SERIF_B, 80, 660)
    head_f = font(DJ_SERIF_B, head_size)
    lead = int(head_size * 1.08)
    d.text((m, y), "WARREN BUFFETT", font=head_f, fill=INK)
    y += lead
    d.text((m, y), "DIES AT 96", font=head_f, fill=INK)
    y += lead + 12
    deck = ("Legendary investor and philanthropist, the \u201cOracle of Omaha\u201d, "
            "dies aged 96. Tributes pour in from around the world for the "
            "man who built Berkshire Hathaway into an empire.")
    deck_f = font(DJ_SERIF, 25)
    y = text_block(d, m, y, wrap(d, deck, deck_f, 660), deck_f, leading=32)
    draw_chart(d, 716, 176, 272, 168)
    y += 12
    rule(d, m, y, cw, width=3)
    y += 16

    # ---- Second row: two stories ----
    row_top = y
    d.text((m, row_top), "KIM IN BEIJING", font=font(DJ_SERIF_B, 38), fill=INK)
    left_end = text_block(d, m, row_top + 48,
                          wrap(d, "Kim Jong Un arrives by armoured train for his first state visit to China, at Xi Jinping's invitation.",
                               font(DJ_SANS, 21), col_w),
                          font(DJ_SANS, 21), leading=27)
    draw_train(d, m, left_end + 12, col_w - 20)
    left_end += 12 + 40
    x2 = m + col_w + 30
    d.text((x2, row_top), "MICHAEL CAINE", font=font(DJ_SERIF_B, 38), fill=INK)
    d.text((x2, row_top + 46), "DIES AT 93", font=font(DJ_SERIF_B, 38), fill=INK)
    right_end = text_block(d, x2, row_top + 94,
                           wrap(d, "Legendary British actor, star of Alfie and The Italian Job, dies aged 93.",
                                font(DJ_SANS, 21), col_w),
                           font(DJ_SANS, 21), leading=27)
    d.line([(m + col_w + 15, row_top), (m + col_w + 15, max(left_end, right_end) - 6)],
           fill=(200, 192, 178), width=2)
    y = max(left_end, right_end) + 10
    rule(d, m, y, cw, width=3)
    y += 16

    # ---- Grid: six stories ----
    stories = [
        ("IRAN USED STARLINK IN ATTACKS ON U.S. FORCES",
         "Washington Post reports Tehran used SpaceX satellites in strikes."),
        ("UN: ISRAEL COMMITTED WAR CRIMES IN LEBANON",
         "UN investigators say Israeli forces may have broken international law."),
        ("7.5 QUAKE OFF ALASKA, TSUNAMI WARNING",
         "Major earthquake strikes near the Aleutian Islands."),
        ("6.8 QUAKE SHAKES SOUTHERN MEXICO",
         "Tremor felt in the capital; no major damage reported."),
        ("CHINA TESTED SPACE WEAPON IN ORBIT",
         "Pentagon confirms October test, first reported by Reuters."),
        ("HACKERS BREACH U.S. AIR FORCE CLOUD",
         "Intruders hit the Cloud One computing platform."),
    ]
    gy = y
    row_h = 88
    for i, (head, deck) in enumerate(stories):
        r, c = divmod(i, 2)
        x = m + c * (col_w + 30)
        yy = gy + r * row_h
        d.rectangle([x, yy + 4, x + 10, yy + 16], fill=RED)
        text_block(d, x + 20, yy, wrap(d, head, font(DJ_SANS_B, 20), col_w - 20),
                   font(DJ_SANS_B, 20), leading=24)
        text_block(d, x + 20, yy + 46, wrap(d, deck, font(DJ_SANS, 17), col_w - 20),
                   font(DJ_SANS, 17), fill=GREY, leading=21)
    y = gy + 3 * row_h + 4
    rule(d, m, y, cw, width=3)
    y += 12

    # ---- Bottom strip ----
    also = ("ALSO:  OpenAI countersues Apple  ·  Sinner faces knee surgery  ·  "
            "Pantone names \u201cAqua Splash\u201d its 2027 Colour of the Year")
    also_size = 16
    while also_size > 10 and d.textlength(also, font=font(DJ_SANS, also_size)) > cw:
        also_size -= 1
    d.text((m, y), also, font=font(DJ_SANS, also_size), fill=GREY)
    y += 26
    d.text((m, y), "THE WORLD IN ONE DAY  —  3 DECEMBER 2026", font=font(DJ_SANS_B, 16), fill=NAVY)

    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
