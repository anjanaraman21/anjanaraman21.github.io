"""Block 01 – Seamless colour-blob puzzle (cover-only, no photo frames).

Builds master.html: one 3104 x 2700 artboard sliced into six 1080 x 1350
posts. Instagram's profile grid shows each post as 3:4 (1012 px wide),
hiding 34 px on each side, so neighbouring posts overlap by 68 px. That keeps
the shapes continuous on the grid while every post still looks complete in the feed.

Run:  python3 build.py && node render.js && python3 slice.py ../current-grid/2026-11-27-top.jpg
"""
import html
from pathlib import Path

HERE = Path(__file__).parent
VIS, BLEED = 1012, 34
W, H = 3 * VIS + 2 * BLEED, 2 * 1350          # 3104 x 2700

# ------------------------------------------------------------------ palette
TANGERINE = "#FF6B1A"
PINK = "#FF4F8B"
TEAL = "#0B5D5B"
SUN = "#FFC52E"
CREAM = "#FFF1DC"
PLUM = "#2A1230"
LEAF = "#2F9E6B"


def origin(i):
    """Top-left of the visible grid area of tile i (1..6) in master coords."""
    r, c = divmod(i - 1, 3)
    return BLEED + c * VIS, r * 1350


def sparkle(x, y, s, color):
    k = s * .16
    d = (f"M0,{-s} C{k},{-k} {k},{-k} {s},0 C{k},{k} {k},{k} 0,{s} "
         f"C{-k},{k} {-k},{k} {-s},0 C{-k},{-k} {-k},{-k} 0,{-s}Z")
    return f'<path d="{d}" fill="{color}" transform="translate({x} {y})"/>'


def leaf_branch(x, y, rot, scale, color):
    """Line-art branch (boho reference) – stroke only."""
    leaves = "".join(
        f'<ellipse cx="0" cy="-48" rx="22" ry="52" transform="translate(0 {-t}) rotate({a})" />'
        for t, a in ((40, -48), (40, 48), (130, -42), (130, 42), (220, -36), (220, 36)))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({scale})" fill="none" '
            f'stroke="{color}" stroke-width="{5 / scale}" stroke-linecap="round">'
            f'<path d="M0 60 C 6 -60, -6 -180, 0 -300"/>{leaves}'
            f'<ellipse cx="0" cy="-330" rx="20" ry="44"/></g>')


def squiggle(d, color, w=10):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def dots(cx, cy, color, n=26, spread=150, seed=7):
    import random
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        out.append(f'<circle cx="{cx + rnd.uniform(-spread, spread):.0f}" '
                   f'cy="{cy + rnd.uniform(-spread * .6, spread * .6):.0f}" '
                   f'r="{rnd.uniform(3, 10):.1f}" fill="{color}"/>')
    return "".join(out)


def text_block(i, bold, italic, bold_fill, ital_fill, dx=86, dy=0,
               size=132, isize=104, anchor="start"):
    x, y = origin(i)
    tx = x + (VIS / 2 if anchor == "middle" else dx)
    out, cy = [], y + dy
    for line in bold:
        cy += size * .98
        out.append(f'<text x="{tx}" y="{cy}" text-anchor="{anchor}" class="h" '
                   f'font-size="{size}" fill="{bold_fill}">{html.escape(line)}</text>')
    cy += 10
    for line in italic:
        cy += isize * 1.02
        out.append(f'<text x="{tx}" y="{cy}" text-anchor="{anchor}" class="i" '
                   f'font-size="{isize}" fill="{ital_fill}">{html.escape(line)}</text>')
    return "".join(out)


def tag(i, label, fill, color, dx=86, dy=150, anchor="start"):
    x, y = origin(i)
    w = 34 + len(label) * 21
    tx = x + (VIS / 2 - w / 2 if anchor == "middle" else dx)
    return (f'<g transform="translate({tx} {y + dy})"><rect width="{w}" height="64" rx="32" '
            f'fill="{fill}"/><text x="{w / 2}" y="43" text-anchor="middle" class="tag" '
            f'fill="{color}">{html.escape(label)}</text></g>')


def handle(i, color, anchor="end"):
    x, y = origin(i)
    tx = x + VIS - 70 if anchor == "end" else x + VIS / 2
    return (f'<text x="{tx}" y="{y + 1350 - 64}" text-anchor="{anchor}" class="hd" '
            f'fill="{color}">@studiobyanjana</text>')


# ------------------------------------------------------------------- shapes
shapes = [
    # tangerine – owns tile 1, bulges over the seam into tile 2
    f'<path fill="{TANGERINE}" d="M0 0 H1230 C1300 140 1180 300 1060 330 '
    f'C930 360 960 560 1080 700 C1190 830 1080 1040 860 1060 '
    f'C640 1080 520 980 330 1040 C180 1090 80 1060 0 1030 Z"/>',
    # pink – owns tile 4, rises into tile 1 and leans into tile 5
    f'<path fill="{PINK}" d="M0 960 C160 1010 300 990 420 1080 '
    f'C560 1190 560 1300 720 1330 C900 1365 1060 1340 1110 1480 '
    f'C1160 1630 1060 1800 1100 1960 C1140 2120 1260 2200 1270 2360 '
    f'C1280 2520 1220 2620 1240 2700 H0 Z"/>',
    # teal – owns tile 3, spills into tile 2 and pours down into tile 6
    f'<path fill="{TEAL}" d="M1800 0 H3104 V1900 C2950 1840 2800 1960 2600 1900 '
    f'C2400 1850 2320 1990 2160 1980 C2010 1970 2040 1660 1960 1480 '
    f'C1880 1340 1990 1120 2010 980 C2030 820 1880 760 1880 600 '
    f'C1880 430 2000 330 1950 200 C1920 120 1840 70 1800 0 Z"/>',
    # tangerine wave – bottom of tiles 5 and 6
    f'<path fill="{TANGERINE}" d="M1240 2700 C1380 2560 1560 2480 1760 2470 '
    f'C1980 2460 2080 2330 2300 2290 C2560 2240 2700 2360 2900 2300 '
    f'C3000 2270 3060 2230 3104 2200 V2700 Z"/>',
    # sun – centred on the seam between tile 2 and tile 5
    f'<circle cx="1552" cy="1350" r="300" fill="{SUN}"/>',
    f'<circle cx="1552" cy="1350" r="372" fill="none" stroke="{SUN}" stroke-width="14" '
    f'stroke-dasharray="4 30" stroke-linecap="round"/>',
]

decor = [
    # line-art branches crossing seams
    leaf_branch(1990, 1250, 28, 1.0, CREAM),          # tile 3 → tile 6
    leaf_branch(150, 1420, -150, .9, PLUM),            # tile 1 ↔ tile 4 seam
    leaf_branch(2960, 2080, -15, .75, PLUM),            # tile 6 bottom
    # squiggles
    squiggle("M860 1180 C920 1120 980 1240 1040 1180 S1160 1120 1220 1180 S1340 1240 1400 1180",
             PLUM, 9),                                  # tile 1 → 2 (lower)
    squiggle("M1720 760 C1780 700 1840 820 1900 760 S2020 700 2080 760 S2200 820 2260 760",
             CREAM, 9),                                 # tile 2 → 3
    squiggle("M560 2470 c40 -50 80 50 120 0 s80 -50 120 0 s80 50 120 0", PLUM, 9),
    # sparkles
    sparkle(1110, 860, 44, SUN), sparkle(1180, 950, 20, PLUM),        # seam 1|2
    sparkle(2040, 2150, 40, SUN), sparkle(2110, 2230, 18, PLUM),     # seam 5|6
    sparkle(900, 2050, 34, SUN),                                      # tile 4
    sparkle(2900, 820, 30, SUN), sparkle(2830, 900, 16, CREAM),       # tile 3
    sparkle(560, 1520, 26, CREAM),
    # dot sprays (boho reference)
    dots(1040, 1560, PLUM, seed=3), dots(2700, 1080, CREAM, n=20, spread=120, seed=11),
    dots(2560, 2080, PLUM, n=18, spread=110, seed=5),
]

# --------------------------------------------------------------------- copy
copy = [
    # 1 – tangerine
    tag(1, "AI VISUALS", PLUM, CREAM),
    text_block(1, ["Your brand,"], ["in full colour."], CREAM, PLUM, dy=250),
    # 2 – cream, sun rising at the bottom
    tag(2, "CONTENT TIP", TANGERINE, CREAM),
    text_block(2, ["One photo."], ["Six ways", "to use it."], PLUM, PINK, dy=250),
    # 3 – teal
    tag(3, "MADE WITH AI", SUN, PLUM),
    text_block(3, ["AI visuals"], ["that still", "feel human."], CREAM, SUN, dy=250),
    # 4 – pink
    tag(4, "STRATEGY", PLUM, CREAM, dy=400),
    text_block(4, ["Feed first."], ["Then the", "photoshoot."], PLUM, CREAM, dy=490),
    # 5 – cream, sun setting at the top
    text_block(5, ["Before →", "After."], ["phone shot", "to studio."], PLUM, TANGERINE,
               dy=430, anchor="middle", size=124, isize=96),
    # 6 – teal over tangerine
    tag(6, "LET'S WORK", SUN, PLUM, dy=130),
    text_block(6, ["Let's build"], ["your grid."], CREAM, SUN, dy=225),
    f'<g transform="translate({origin(6)[0] + 86} {1350 + 1080})">'
    f'<rect width="470" height="104" rx="52" fill="{PLUM}"/>'
    f'<text x="235" y="68" text-anchor="middle" class="cta" fill="{CREAM}">DM me “GRID”</text></g>',
    handle(3, CREAM), handle(5, PLUM),
]

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect width="{W}" height="{H}" fill="{CREAM}"/>
  {"".join(shapes)}
  {"".join(decor)}
  {"".join(copy)}
</svg>'''

page = f'''<!doctype html>
<html><head><meta charset="utf-8"><title>Block 01 master</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&family=Playfair+Display:ital,wght@1,500;1,600&display=block" rel="stylesheet">
<style>
  html,body{{margin:0;background:{CREAM}}}
  .h{{font-family:Poppins;font-weight:800;letter-spacing:-3px}}
  .i{{font-family:'Playfair Display';font-style:italic;font-weight:500}}
  .tag{{font-family:Poppins;font-weight:700;font-size:28px;letter-spacing:3px}}
  .hd{{font-family:Poppins;font-weight:600;font-size:28px;opacity:.8}}
  .cta{{font-family:Poppins;font-weight:700;font-size:42px}}
</style></head>
<body>{svg}</body></html>'''

(HERE / "master.html").write_text(page)
print("wrote master.html", W, "x", H)
