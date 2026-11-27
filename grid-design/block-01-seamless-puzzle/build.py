"""Block 01 – Seamless colour-blob puzzle (cover-only, no photo frames).

One artboard is sliced into six grid tiles. Instagram's profile grid shows
every post as 3:4:
  * 4:5 feed posts (1080x1350) lose 34 px on each side  -> tiles 1, 3 (carousels)
  * 9:16 reel covers (1080x1920) show their centre 1080x1440 -> tiles 2, 4, 5, 6
So the artboard is laid out in "grid units" (each tile = 1012 x 1350 visible)
with 34 px side bleed and 225 px top/bottom bleed. That way any tile can be
exported either as a 4:5 post or as a 9:16 reel cover that lines up exactly.

Run:  python3 build.py && node render.js && python3 slice.py ../current-grid/2026-11-27-top.jpg
"""
import html
import random
from pathlib import Path

HERE = Path(__file__).parent
VIS, BLEED, TH = 1012, 34, 1350
EXT = 225                                  # top/bottom bleed for 9:16 reel covers
W, H = 3 * VIS + 2 * BLEED, 2 * TH         # 3104 x 2700 (grid area)

# ------------------------------------------------------------------ palette
TANGERINE = "#FF6B1A"
PINK = "#FF4F8B"
TEAL = "#0B5D5B"
SUN = "#FFC52E"
CREAM = "#FFF1DC"
PLUM = "#2A1230"

# Text colour pairs (contrast ratio >= 4.5 except large display numbers):
#   tangerine -> plum (6.1)      pink -> plum (5.8)
#   teal      -> cream (7.0), sun (4.8)      cream -> plum (16), teal (7.0)


def origin(i):
    """Top-left of the visible grid area of tile i (1..6)."""
    r, c = divmod(i - 1, 3)
    return BLEED + c * VIS, r * TH


# ------------------------------------------------------------- decorations
def sparkle(x, y, s, color):
    k = s * .16
    d = (f"M0,{-s} C{k},{-k} {k},{-k} {s},0 C{k},{k} {k},{k} 0,{s} "
         f"C{-k},{k} {-k},{k} {-s},0 C{-k},{-k} {-k},{-k} 0,{-s}Z")
    return f'<path d="{d}" fill="{color}" transform="translate({x} {y})"/>'


def leaf_branch(x, y, rot, scale, color):
    leaves = "".join(
        f'<ellipse cx="0" cy="-48" rx="22" ry="52" transform="translate(0 {-t}) rotate({a})"/>'
        for t, a in ((40, -48), (40, 48), (130, -42), (130, 42), (220, -36), (220, 36)))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({scale})" fill="none" '
            f'stroke="{color}" stroke-width="{5 / scale}" stroke-linecap="round">'
            f'<path d="M0 60 C 6 -60, -6 -180, 0 -300"/>{leaves}'
            f'<ellipse cx="0" cy="-330" rx="20" ry="44"/></g>')


def squiggle(d, color, w=10):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def dots(cx, cy, color, n=26, spread=150, seed=7):
    rnd = random.Random(seed)
    return "".join(
        f'<circle cx="{cx + rnd.uniform(-spread, spread):.0f}" '
        f'cy="{cy + rnd.uniform(-spread * .6, spread * .6):.0f}" '
        f'r="{rnd.uniform(3, 10):.1f}" fill="{color}"/>' for _ in range(n))


# -------------------------------------------------------------------- type
STYLE = {   # kind -> (css class, line-height factor)
    "h": ("h", .96),     # Poppins ExtraBold
    "i": ("i", 1.0),     # DM Serif Display Italic
    "s": ("s", 1.3),     # Poppins SemiBold small line
}


def stack(i, items, dx=88, dy=150, anchor="start"):
    """Stack text lines. items: (kind, text, size, colour[, gap_before])."""
    x, y = origin(i)
    tx = x + (VIS / 2 if anchor == "middle" else dx)
    cy, out = y + dy, []
    for it in items:
        kind, text, size, color = it[:4]
        gap = it[4] if len(it) > 4 else 0
        cls, lh = STYLE[kind]
        cy += gap + size * lh
        extra = ' filter="url(#lift)"' if kind != "s" and color == CREAM else ""
        out.append(f'<text x="{tx}" y="{cy:.0f}" text-anchor="{anchor}" class="{cls}" '
                   f'font-size="{size}" fill="{color}"{extra}>{html.escape(text)}</text>')
    return "".join(out)


def pill(i, label, fill, color, dx=88, dy=150, size=30, anchor="start", h=68, cls="tag"):
    x, y = origin(i)
    per = .66 if cls == "tag" else .6
    w = 60 + len(label) * size * per
    tx = x + (VIS / 2 - w / 2 if anchor == "middle" else dx)
    return (f'<g transform="translate({tx:.0f} {y + dy})"><rect width="{w:.0f}" height="{h}" '
            f'rx="{h / 2}" fill="{fill}"/><text x="{w / 2:.0f}" y="{h / 2 + size * .36:.0f}" '
            f'text-anchor="middle" class="{cls}" font-size="{size}" fill="{color}">'
            f'{html.escape(label)}</text></g>')


# ------------------------------------------------------------------- shapes
# Paths extend EXT past the top and bottom so 9:16 reel covers have artwork.
shapes = [
    # tangerine – owns tile 1, bulges over the seam into tile 2
    f'<path fill="{TANGERINE}" d="M0 -260 H1100 C1190 -180 1260 -90 1230 0 C1300 140 1180 300 1060 330 '
    f'C930 360 960 560 1080 700 C1190 830 1080 1040 860 1060 '
    f'C640 1080 520 980 330 1040 C180 1090 80 1060 0 1030 Z"/>',
    # pink – owns tile 4, rises into tile 1 and leans into tile 5
    f'<path fill="{PINK}" d="M0 960 C160 1010 300 990 420 1080 '
    f'C560 1190 560 1300 720 1330 C900 1365 1060 1340 1110 1480 '
    f'C1160 1630 1060 1800 1100 1960 C1140 2120 1180 2220 1170 2380 '
    f'C1160 2540 1150 2640 1170 2700 V2960 H0 Z"/>',
    # teal – owns tile 3, spills into tile 2 and pours down into tile 6
    f'<path fill="{TEAL}" d="M1920 -260 H3104 V2030 C2950 1990 2800 2090 2600 2050 '
    f'C2400 2010 2320 2090 2160 2070 C2010 2050 2040 1660 1960 1480 '
    f'C1880 1340 1990 1120 2010 980 C2030 820 1880 760 1880 600 '
    f'C1880 430 2000 330 1950 200 C1920 120 1840 70 1800 0 C1770 -70 1830 -170 1920 -260 Z"/>',
    # tangerine wave – bottom of tiles 5 and 6
    f'<path fill="{TANGERINE}" d="M1170 2960 V2700 C1330 2560 1560 2480 1760 2470 '
    f'C1980 2460 2080 2330 2300 2290 C2560 2240 2700 2360 2900 2300 '
    f'C3000 2270 3060 2230 3104 2200 V2960 Z"/>',
    # sun – centred on the seam between tile 2 and tile 5 (a halo for the angel)
    f'<circle cx="1552" cy="1350" r="300" fill="{SUN}"/>',
    f'<circle cx="1552" cy="1350" r="372" fill="none" stroke="{SUN}" stroke-width="14" '
    f'stroke-dasharray="4 30" stroke-linecap="round"/>',
]

decor = [
    leaf_branch(1990, 1250, 28, 1.0, CREAM),            # tile 3 -> tile 6
    leaf_branch(110, 1330, -150, .8, PLUM),             # tile 1 <-> tile 4 seam
    leaf_branch(2985, 2120, -15, .7, PLUM),             # tile 6
    squiggle("M860 1180 C920 1120 980 1240 1040 1180 S1160 1120 1220 1180 S1340 1240 1400 1180",
             PLUM, 9),                                  # tile 1 -> 2
    squiggle("M1700 1000 C1760 940 1820 1060 1880 1000 S2000 940 2060 1000 S2180 1060 2240 1000",
             CREAM, 9),                                 # tile 2 -> 3
    squiggle("M600 2520 c40 -50 80 50 120 0 s80 -50 120 0 s80 50 120 0", PLUM, 9),
    sparkle(1110, 860, 44, SUN), sparkle(1180, 950, 20, PLUM),
    sparkle(2040, 2150, 40, SUN), sparkle(2110, 2230, 18, PLUM),
    sparkle(2930, 560, 30, SUN), sparkle(2860, 640, 16, CREAM),
    sparkle(900, 1880, 30, CREAM),
    dots(1040, 1560, PLUM, seed=3), dots(2720, 1130, CREAM, n=20, spread=120, seed=11),
    dots(2560, 2180, PLUM, n=18, spread=110, seed=5),
]

# --------------------------------------------------------------------- copy
copy = [
    # 1 – Thailand, in colour (carousel) – tangerine
    pill(1, "TRAVEL SERIES", PLUM, CREAM, dy=250),
    stack(1, [("h", "Thailand,", 150, PLUM, 20),
              ("i", "in colour.", 150, CREAM, -6),
              ("s", "9 shades · 1 slide each", 44, PLUM, 26)], dy=350),

    # 2 – Meet PULSE (reel) – cream, sun rising below
    pill(2, "AI PRODUCT VIDEO", TANGERINE, PLUM, dy=250),
    stack(2, [("i", "Meet", 130, TEAL, 20),
              ("h", "PULSE.", 210, PLUM, -18),
              ("s", "No camera. No studio.", 44, PLUM, 22),
              ("s", "100% AI.", 44, TEAL, 0)], dy=350),

    # 3 – Your café doesn't need a photoshoot (carousel) – teal
    pill(3, "FREE AI TOOL", SUN, PLUM, dy=250),
    stack(3, [("h", "Your café", 130, CREAM, 20),
              ("i", "doesn't need a", 112, SUN, 4),
              ("i", "photoshoot.", 112, SUN, -6),
              ("s", "Phone photo → studio shots", 42, CREAM, 30),
              ("s", "with Google Pomelli", 42, CREAM, 0)], dy=350),

    # 4 – 86% (reel) – pink
    pill(4, "REEL TIP", PLUM, CREAM, dy=190),
    stack(4, [("h", "86%", 300, PLUM, 0),
              ("i", "swiped away", 104, PLUM, 0),
              ("i", "before second 3.", 104, PLUM, -4)], dy=250),
    pill(4, "Here's the fix  →", CREAM, PLUM, dy=930, size=40, h=88, cls="pl"),

    # 5 – Not all angels walk the runway (reel) – cream, sun as halo
    pill(5, "AI CHARACTER", TEAL, CREAM, dy=470, anchor="middle"),
    stack(5, [("h", "Not all", 136, PLUM, 0),
              ("h", "angels", 136, PLUM, -10),
              ("i", "walk the runway.", 94, TEAL, 6)], dy=560, anchor="middle"),
    pill(5, "Comment ANGEL", PLUM, CREAM, dy=1010, size=36, h=80, anchor="middle", cls="pl"),

    # 6 – 3 free AI tools for your brand (reel) – teal over tangerine
    pill(6, "SAVE FOR LATER", SUN, PLUM, dy=110),
    stack(6, [("h", "3 free", 150, CREAM, 20),
              ("h", "AI tools", 150, CREAM, -14),
              ("i", "for your brand.", 104, SUN, 0)], dy=190),
    *[pill(6, name, PLUM, CREAM, dx=dx, dy=1040, size=38, h=84, cls="pl")
      for name, dx in (("Namelix", 88), ("Khroma", 378), ("Huemint", 660))],
]

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H + 2 * EXT}"
     viewBox="0 {-EXT} {W} {H + 2 * EXT}">
  <defs>
    <filter id="lift" x="-5%" y="-20%" width="110%" height="140%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="{PLUM}" flood-opacity=".35"/>
    </filter>
  </defs>
  <rect x="0" y="{-EXT}" width="{W}" height="{H + 2 * EXT}" fill="{CREAM}"/>
  {"".join(shapes)}
  {"".join(decor)}
  {"".join(copy)}
</svg>'''

page = f'''<!doctype html>
<html><head><meta charset="utf-8"><title>Block 01 master</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&family=DM+Serif+Display:ital@1&display=block" rel="stylesheet">
<style>
  html,body{{margin:0;background:{CREAM}}}
  .h{{font-family:Poppins;font-weight:800;letter-spacing:-.03em}}
  .i{{font-family:'DM Serif Display';font-style:italic;letter-spacing:-.01em}}
  .s{{font-family:Poppins;font-weight:600}}
  .tag{{font-family:Poppins;font-weight:700;letter-spacing:.12em}}
  .pl{{font-family:Poppins;font-weight:700}}
</style></head>
<body>{svg}</body></html>'''

(HERE / "master.html").write_text(page)
print("wrote master.html", W, "x", H + 2 * EXT)
