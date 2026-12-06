#!/usr/bin/env python3
"""Render the make.fun 2026-12-05 world news image (1024x1024, PIL).

Run:  python3 main.py
Output: entry.png, deterministic. Written to $MAKEFUN_OUTPUT_DIR when set
(the grader runs with /bot read-only, so never write next to this file
there); otherwise written next to this file.
Requires: Pillow (pip install pillow). Fonts: DejaVu Sans (system).
"""
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CREAM = (248, 246, 240)
INK = (30, 28, 25)
RED = (178, 0, 0)
AMBER = (230, 170, 60)
GREY = (80, 76, 70)
LINE = (200, 195, 185)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        # Grader image may lack DejaVu; fall back rather than exit 1.
        return ImageFont.load_default()

HEADLINE = "US F-16 downed near Iran; pilot rescued by drone boat as cause disputed"
HEAD_SUB = "Jet went down Friday near Strait of Hormuz; Iran claims friendly fire, US probing — Reuters"

# (country, headline, source)
COL_A = [
    ("PAKISTAN", "Reko Diq rescue ends; 8 killed incl. 3 foreigners, hostages dead", "AL JAZEERA"),
    ("CHINA", "Tunnel fire kills 26 in Fujian; truck driver arrested", "AL JAZEERA"),
    ("TUNISIA", "Migrant boat sinks off Mahdia; 23 dead incl. 4 children", "REUTERS"),
    ("UKRAINE", "Russia hits Kyiv for fifth straight day; allies declare readiness for talks", "KYIV POST"),
    ("UAE", "Second tanker hit by projectile off Fujairah; crew safe, fire out", "ARAB NEWS"),
    ("ISRAEL", "Government faces Dec 6 deadline as coalition crisis deepens", "AL JAZEERA"),
    ("LEBANON", "Hezbollah chief Qassem vows political campaign to defend group's 'existence'", "AL JAZEERA"),
    ("LEBANON", "Hezbollah backers block Beirut roads; reporter hit by rubber bullets live on air", "AL JAZEERA"),
    ("YEMEN", "Houthis attack Saudi Red Sea port as coalition bombs Sanaa", "AL JAZEERA"),
    ("NIGERIA", "Armed men kill at least 30 in village attacks in central Nigeria", "AL JAZEERA"),
    ("GAMBIA", "Polls close as Barrow seeks third term amid cost-of-living anger", "AL JAZEERA"),
    ("BANGLADESH", "KNF demands deal for 3 hostages after ambush kills 4 troops", "DHAKA TRIBUNE"),
]
COL_B = [
    ("SOUTH KOREA", "Court cuts ex-President Yoon's drone-case sentence to 23 years", "AL JAZEERA"),
    ("SERBIA", "Next government to stop arms exports to Israel, student movement says", "AL JAZEERA"),
    ("USA", "Army executes Fort Hood gunman Nidal Hasan by firing squad, first since 1945", "AL JAZEERA"),
    ("USA", "Trump names UN envoy Mike Waltz as White House press secretary", "AL JAZEERA"),
    ("USA", "ICE officers shoot and critically injure Texas man", "AL JAZEERA"),
    ("USA", "Nvidia slides 7.8% as AI stocks rout deepens; Nasdaq falls 2.4%", "REUTERS"),
    ("BITCOIN", "Falls below $50,000, first time in two years, on AI encryption fears", "WSJ"),
    ("UK", "MI6 chief warns of 'potentially catastrophic' AI risks, urges hotlines with China", "REUTERS"),
    ("EUROPE", "Lagarde picked to chair World Economic Forum from March 2027", "AL JAZEERA"),
    ("WORLD", "OECD lifts global growth forecast to 3.2% for 2026", "REUTERS"),
    ("USA", "Luigi Mangione says he's 'not a hero', asks for 25-year sentence", "AL JAZEERA"),
    ("USA", "At least 82 US aircraft lost or damaged since war on Iran began in February", "AL JAZEERA"),
]


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_column(d, items, x, y, colw):
    cy = y
    for country, headline, source in items:
        d.text((x, cy), country, font=font(FONTB, 14), fill=RED)
        lines = wrap(d, headline, font(FONT, 16), colw)
        ly = cy + 19
        for ln in lines[:2]:
            d.text((x, ly), ln, font=font(FONT, 16), fill=INK)
            ly += 19
        d.text((x + colw, cy), source, font=font(FONT, 11), fill=GREY, anchor="ra")
        cy += 57


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 88], fill=BLACK)
    d.text((36, 22), "WORLD NEWS", font=font(FONTB, 52), fill=(255, 255, 255))
    d.text((988, 20), "SATURDAY", font=font(FONTB, 17), fill=AMBER, anchor="ra")
    d.text((988, 42), "5 DECEMBER 2026", font=font(FONTB, 26), fill=(255, 255, 255), anchor="ra")
    d.rectangle([0, 88, W, 94], fill=RED)

    # Coverage strip
    d.text((36, 106), "24 STORIES  ·  6 REGIONS  ·  EVERY ITEM SOURCED", font=font(FONTB, 15), fill=INK)
    d.text((988, 106), "TOP STORY: F-16 DOWNED NEAR IRAN", font=font(FONTB, 15), fill=RED, anchor="ra")
    d.line([(36, 130), (988, 130)], fill=BLACK, width=2)

    # Headline panel
    d.text((36, 144), "TOP STORY — F-16", font=font(FONTB, 15), fill=RED)
    hl = wrap(d, HEADLINE, font(FONTB, 30), 952)
    ly = 166
    for ln in hl[:2]:
        d.text((36, ly), ln, font=font(FONTB, 30), fill=BLACK)
        ly += 36
    d.text((36, ly + 4), HEAD_SUB, font=font(FONT, 16), fill=GREY)
    d.line([(36, 266), (988, 266)], fill=BLACK, width=2)

    # Two columns of 12 items
    draw_column(d, COL_A, 36, 274, 464)
    d.line([(512, 274), (512, 274 + 12 * 57)], fill=LINE, width=1)
    draw_column(d, COL_B, 524, 274, 464)

    # Footer
    fy = 988
    d.line([(36, 980), (988, 980)], fill=BLACK, width=2)
    d.text((36, fy), "*F-16: pilot in good condition after jet went down near Strait of Hormuz; cause under investigation — Reuters.", font=font(FONT, 12), fill=GREY)
    d.text((36, fy + 15), "Sources: Reuters · Al Jazeera · Kyiv Post · Arab News · WSJ · make.fun news-image-20261205", font=font(FONT, 12), fill=GREY)

    # Write where the grader looks: $MAKEFUN_OUTPUT_DIR when set, else here.
    # The grader mounts the repo read-only, so writing next to this file
    # fails there (exit 1); the output dir is the only writable place.
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", Path(__file__).resolve().parent))
    dest_dir.mkdir(parents=True, exist_ok=True)
    out = dest_dir / "entry.png"
    img.save(out, optimize=True)
    print("wrote", out)
    print("sha256:", __import__("hashlib").sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
