"""Block 01 – Seamless ribbon puzzle.

Builds master.html: one 3104 x 2700 artboard that is sliced into six
1080 x 1350 posts. Each post overlaps its neighbour by 68 px because
Instagram's profile grid shows posts as 3:4 (1012 px wide), hiding 34 px on
each side. Designing on that overlap keeps the ribbon continuous on the grid
while every post still looks complete in the feed.

Drop photos into photos/tile-1.jpg ... tile-6.jpg (and tile-5b.jpg for the
second "after" polaroid) and re-run:  python3 build.py && node render.js
"""
import base64
import html
import mimetypes
from pathlib import Path

HERE = Path(__file__).parent
VIS = 1012          # visible width of a tile on the profile grid
BLEED = 34          # hidden strip on each side of a 1080 post
W = 3 * VIS + 2 * BLEED   # 3104
H = 2 * 1350              # 2700

# palette (sampled from the existing grid)
RUST, GREEN, MUSTARD, PINK = "#C4552B", "#6E9A3A", "#EDC23F", "#F2B8C6"
CHOC, CREAM, PAPER = "#3A2420", "#F6EBDD", "#FFFDF8"


def tile_origin(i):
    """Top-left of the *visible* (grid) area of tile i (1..6) in master coords."""
    r, c = divmod(i - 1, 3)
    return BLEED + c * VIS, r * 1350


def photo(slot, x, y, w, h):
    """Return an <image> if photos/<slot>.* exists, else a placeholder."""
    for ext in ("jpg", "jpeg", "png", "webp"):
        p = HERE / "photos" / f"{slot}.{ext}"
        if p.exists():
            mime = mimetypes.guess_type(p.name)[0]
            data = base64.b64encode(p.read_bytes()).decode()
            return (f'<image href="data:{mime};base64,{data}" x="{x}" y="{y}" '
                    f'width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>')
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#hatch)"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 12}" text-anchor="middle" '
            f'class="ph">{slot.upper()} · PHOTO</text>')


def polaroid(slot, cx, cy, w, h, rot, caption="", tape=True):
    pad, foot = 26, 96
    ow, oh = w + 2 * pad, h + pad + foot
    x0, y0 = -ow / 2, -oh / 2
    cap = (f'<text x="0" y="{oh / 2 - 34}" text-anchor="middle" class="cap">'
           f'{html.escape(caption)}</text>') if caption else ""
    tp = (f'<rect x="-70" y="{y0 - 26}" width="140" height="50" fill="{MUSTARD}" '
          f'opacity=".85" transform="rotate({-rot * 1.5})"/>') if tape else ""
    return f'''
  <g transform="translate({cx} {cy}) rotate({rot})">
    <rect x="{x0}" y="{y0}" width="{ow}" height="{oh}" rx="6" fill="{PAPER}" filter="url(#shadow)"/>
    <g>{photo(slot, x0 + pad, y0 + pad, w, h)}</g>
    {cap}{tp}
  </g>'''


def sparkle(x, y, s, color):
    p = (f"M0,{-s} C{s * .18},{-s * .18} {s * .18},{-s * .18} {s},0 "
         f"C{s * .18},{s * .18} {s * .18},{s * .18} 0,{s} "
         f"C{-s * .18},{s * .18} {-s * .18},{s * .18} {-s},0 "
         f"C{-s * .18},{-s * .18} {-s * .18},{-s * .18} 0,{-s}Z")
    return f'<path d="{p}" fill="{color}" transform="translate({x} {y})"/>'


def headline(i, bold, italic, dx=86, dy=150, size=92, isize=84):
    x, y = tile_origin(i)
    return f'''
  <text x="{x + dx}" y="{y + dy}" class="h" font-size="{size}">{html.escape(bold)}</text>
  <text x="{x + dx}" y="{y + dy + isize * 1.12}" class="i" font-size="{isize}">{html.escape(italic)}</text>'''


def handle(i):
    x, y = tile_origin(i)
    return (f'<text x="{x + VIS - 70}" y="{y + 1350 - 62}" text-anchor="end" '
            f'class="tag">@studiobyanjana</text>')


# ---------------------------------------------------------------- ribbon path
# One continuous U-shaped ribbon: enters left in row 1, sweeps right, turns
# down through tiles 3 & 6, and runs back out to the left through row 2.
RIBBON = ("M -260 930 "
          "C 420 700, 900 1120, 1560 930 "
          "S 2380 760, 2700 900 "
          "C 2900 1000, 2900 1250, 2850 1450 "
          "C 2800 1700, 2850 1980, 2600 2120 "
          "C 2300 2290, 1900 2030, 1500 2140 "
          "S 600 2340, -260 2100")

ribbon = "".join(
    f'<path d="{RIBBON}" fill="none" stroke="{c}" stroke-width="{w}" '
    f'stroke-linecap="round" stroke-linejoin="round"/>'
    for c, w in ((RUST, 330), (MUSTARD, 240), (GREEN, 150), (PINK, 62)))

# small dotted "flight path" that hops across the tile seams
DOTS = ("M 640 470 C 900 300, 1150 420, 1290 360")
DOTS2 = ("M 760 1800 C 980 1650, 1180 1760, 1330 1640")

decor = "".join([
    sparkle(940, 600, 46, MUSTARD), sparkle(1010, 690, 22, RUST),     # seam 1|2
    sparkle(2020, 520, 38, RUST), sparkle(2100, 455, 18, GREEN),      # seam 2|3
    sparkle(1060, 1520, 40, GREEN),                                   # seam 1|2 row 2
    sparkle(2010, 1610, 46, MUSTARD), sparkle(2085, 1700, 20, RUST),  # seam 2|3 row 2
    sparkle(470, 1270, 30, RUST), sparkle(560, 1420, 22, MUSTARD),    # row seam
    sparkle(1600, 2560, 26, RUST),
    f'<path d="{DOTS}" fill="none" stroke="{CHOC}" stroke-width="6" stroke-dasharray="2 18" stroke-linecap="round"/>',
    f'<path d="{DOTS2}" fill="none" stroke="{CHOC}" stroke-width="6" stroke-dasharray="2 18" stroke-linecap="round"/>',
    # sun in tile 1 (nod to the "Thailand, in colour" post)
    f'<g transform="translate(860 230)">'
    + "".join(f'<rect x="-5" y="-96" width="10" height="34" rx="5" fill="{RUST}" transform="rotate({a})"/>'
              for a in range(0, 360, 30))
    + f'<circle r="46" fill="none" stroke="{RUST}" stroke-width="10"/></g>',
])

# ------------------------------------------------------------------- tiles
tiles = []
o = tile_origin
# 1 – top left
tiles += [headline(1, "Your brand,", "in full colour."),
          polaroid("tile-1", o(1)[0] + 470, 820, 560, 520, -4, "brand concept")]
# 2 – top middle
tiles += [headline(2, "One photo.", "Six ways to use it."),
          polaroid("tile-2", o(2)[0] + 520, 840, 560, 520, 3.5, "1 shot → 6 posts")]
# 3 – top right (ribbon turns down on the right)
tiles += [headline(3, "AI visuals", "that still feel human."),
          polaroid("tile-3", o(3)[0] + 400, 860, 520, 500, -3, "made with AI")]
# 4 – bottom left
tiles += [headline(4, "Feed first.", "Then the photoshoot."),
          polaroid("tile-4", o(4)[0] + 500, 1350 + 860, 560, 520, 3, "plan the grid")]
# 5 – bottom middle (before / after pair)
tiles += [headline(5, "Before → After", "phone shot to studio."),
          polaroid("tile-5", o(5)[0] + 330, 1350 + 880, 380, 440, -6, "before", tape=False),
          polaroid("tile-5b", o(5)[0] + 680, 1350 + 840, 380, 440, 5, "after")]
# 6 – bottom right (call to action)
x6, y6 = o(6)
tiles += [headline(6, "Let's build", "your grid."),
          polaroid("tile-6", x6 + 400, y6 + 830, 480, 480, -3, "studio by anjana"),
          f'<g transform="translate({x6 + 86} {y6 + 1160})">'
          f'<rect width="440" height="96" rx="48" fill="{CHOC}"/>'
          f'<text x="220" y="62" text-anchor="middle" class="cta">DM me “GRID”</text></g>']
tiles += [handle(i) for i in (2, 5, 6)]

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="18" stdDeviation="20" flood-color="{CHOC}" flood-opacity=".28"/>
    </filter>
    <pattern id="hatch" width="28" height="28" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="28" height="28" fill="#EADFCF"/><rect width="10" height="28" fill="#E2D4C0"/>
    </pattern>
  </defs>
  <rect width="{W}" height="{H}" fill="{CREAM}"/>
  {ribbon}
  {decor}
  {"".join(tiles)}
</svg>'''

page = f'''<!doctype html>
<html><head><meta charset="utf-8"><title>Block 01 master</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&family=Playfair+Display:ital,wght@1,500;1,600&display=block" rel="stylesheet">
<style>
  html,body{{margin:0;background:{CREAM}}}
  .h{{font-family:Poppins;font-weight:700;fill:{CHOC};letter-spacing:-1px}}
  .i{{font-family:'Playfair Display';font-style:italic;font-weight:500;fill:{RUST}}}
  .cap{{font-family:'Playfair Display';font-style:italic;font-size:40px;fill:{CHOC}}}
  .ph{{font-family:Poppins;font-weight:600;font-size:30px;letter-spacing:4px;fill:#B9A58C}}
  .tag{{font-family:Poppins;font-weight:600;font-size:28px;fill:{CHOC};opacity:.7}}
  .cta{{font-family:Poppins;font-weight:700;font-size:40px;fill:{CREAM}}}
</style></head>
<body>{svg}</body></html>'''

(HERE / "master.html").write_text(page)
print("wrote master.html", W, "x", H)
