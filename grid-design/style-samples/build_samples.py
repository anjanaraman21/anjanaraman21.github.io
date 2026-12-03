"""Grid style samples – six 6-post grid styles to choose the next block from.

Each sample is a 3 x 2 profile-grid mock-up (3:4 tiles, 600 x 800 units each)
using the brand palette and the same six post titles, so only the *style* changes.

Run:  python3 build_samples.py && node render_samples.js
"""
import html
from pathlib import Path

HERE = Path(__file__).parent
TW, TH = 600, 800                 # one grid tile (3:4)
GW, GH = 3 * TW, 2 * TH           # 1800 x 1600

TANGERINE, PINK, TEAL, SUN = "#FF6B1A", "#FF4F8B", "#0B5D5B", "#FFC52E"
CREAM, PLUM, GREEN = "#FFF1DC", "#2A1230", "#2F9E6B"
TANG_DARK, TANG_LIGHT = "#D9500B", "#FFB27F"

COPY = [  # (bold lines, italic lines)
    (["Thailand,"], ["in colour."]),
    (["Meet", "PULSE."], ["100% AI."]),
    (["Your café"], ["doesn't need", "a photoshoot."]),
    (["86%"], ["swiped away", "in 3 seconds."]),
    (["Not all", "angels"], ["walk the runway."]),
    (["3 free", "AI tools"], ["for your brand."]),
]


def o(i):
    r, c = divmod(i, 3)
    return c * TW, r * TH


def t(x, y, s, size, fill, cls="h", anchor="start", extra=""):
    return (f'<text x="{x:.0f}" y="{y:.0f}" class="{cls}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{html.escape(s)}</text>')


def lines(x, y, bold, ital, bsize, isize, bfill, ifill, anchor="start", gap=6):
    out, cy = [], y
    for s in bold:
        cy += bsize * .95
        out.append(t(x, cy, s, bsize, bfill, "h", anchor))
    cy += gap
    for s in ital:
        cy += isize * 1.02
        out.append(t(x, cy, s, isize, ifill, "i", anchor))
    return "".join(out), cy


def pill(x, y, label, fill, color, size=22, anchor="start"):
    w = 36 + len(label) * size * .68
    x0 = x - w / 2 if anchor == "middle" else x
    return (f'<rect x="{x0:.0f}" y="{y}" width="{w:.0f}" height="{size * 1.9:.0f}" '
            f'rx="{size * .95:.0f}" fill="{fill}"/>'
            + t(x0 + w / 2, y + size * 1.3, label, size, color, "tag", "middle"))


def sparkle(x, y, s, color):
    k = s * .16
    d = (f"M0,{-s} C{k},{-k} {k},{-k} {s},0 C{k},{k} {k},{k} 0,{s} "
         f"C{-k},{k} {-k},{k} {-s},0 C{-k},{-k} {-k},{-k} 0,{-s}Z")
    return f'<path d="{d}" fill="{color}" transform="translate({x} {y})"/>'


def grid_lines():
    return "".join([
        f'<rect x="{TW - 3}" y="0" width="6" height="{GH}" fill="#000"/>',
        f'<rect x="{2 * TW - 3}" y="0" width="6" height="{GH}" fill="#000"/>',
        f'<rect x="0" y="{TH - 3}" width="{GW}" height="6" fill="#000"/>',
    ])


# ---------------------------------------------------------------- A: checkerboard cards
def style_checker():
    out = []
    for i, (b, it) in enumerate(COPY):
        x, y = o(i)
        dark = (i % 2 == 0)
        bg, card = (PLUM, SUN) if dark else (CREAM, TEAL)
        bf, itf = (PLUM, PLUM) if dark else (CREAM, SUN)
        out.append(f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" fill="{bg}"/>')
        out.append(f'<rect x="{x + 44}" y="{y + 150}" width="{TW - 88}" height="470" rx="52" fill="{card}"/>')
        out.append(pill(x + 44, y + 62, ["TRAVEL", "AI VIDEO", "AI TOOL", "REEL TIP", "AI CHARACTER", "SAVE THIS"][i],
                        TANGERINE, PLUM))
        txt, _ = lines(x + 88, y + 190, b, it, 78, 60, bf, itf)
        out.append(txt)
        # footer strip, same on every tile
        fc = CREAM if dark else PLUM
        out.append(f'<rect x="{x + 44}" y="{y + 660}" width="{TW - 88}" height="2" fill="{fc}" opacity=".35"/>')
        out.append(t(x + 44, y + 720, "@studiobyanjana", 24, fc, "s", extra='opacity=".8"'))
        out.append(f'<circle cx="{x + TW - 80}" cy="{y + 712}" r="30" fill="{TANGERINE}"/>'
                   + t(x + TW - 80, y + 724, "→", 34, PLUM, "pl", "middle"))
    return "".join(out)


# ---------------------------------------------------------------- B: broken typography
def style_letters():
    word = "STUDIO"
    bgs = [TANGERINE, PINK, TEAL, SUN, PLUM, PINK]
    out = []
    for i, (b, it) in enumerate(COPY):
        x, y = o(i)
        bg = bgs[i]
        ink = PLUM if bg in (SUN, PINK, TANGERINE) else CREAM
        letter = CREAM if bg != SUN else PLUM
        out.append(f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" fill="{bg}"/>')
        out.append(t(x + TW / 2, y + 770, word[i], 560, letter, "big", "middle"))
        txt, _ = lines(x + 44, y + 40, [" ".join(b)], [" ".join(it)], 56, 46, ink, ink)
        out.append(txt)
    return "".join(out)


# ---------------------------------------------------------------- C: diagonal bands
def style_diagonal():
    bands = [(-1, 1150, CREAM), (1150, 1900, SUN), (1900, 2560, TANGERINE), (2560, 4000, PINK)]
    out = []
    for a, b2, col in bands:            # band = a <= x + y < b2
        out.append(f'<polygon fill="{col}" points="{a},0 {b2},0 {b2 - GH},{GH} {a - GH},{GH}"/>')
    for k in (1150, 1900, 2560):        # teal accent stripe on every band edge
        out.append(f'<polygon fill="{TEAL}" points="{k - 14},0 {k + 14},0 {k + 14 - GH},{GH} {k - 14 - GH},{GH}"/>')
    spots = [(44, 40), (644, 560), (1244, 40), (44, 1200), (644, 1268), (1244, 1370)]  # each inside one band
    for (b, it), (x, y) in zip(COPY, spots):
        out.append(lines(x, y, b, it, 72, 54, PLUM, PLUM)[0])
    out.append(sparkle(300, 640, 40, TANGERINE))
    out.append(sparkle(1690, 1190, 40, SUN))
    return "".join(out)


# ---------------------------------------------------------------- D: monochrome
def style_mono():
    out = [f'<rect width="{GW}" height="{GH}" fill="{TANGERINE}"/>']
    x, y = o(0)   # 1
    out.append(f'<circle cx="{x + 470}" cy="{y + 640}" r="210" fill="{TANG_LIGHT}"/>')
    out.append(lines(x + 44, y + 60, COPY[0][0], COPY[0][1], 88, 72, PLUM, CREAM)[0])
    x, y = o(1)   # 2
    out.append(t(x + TW / 2, y + 300, "Meet", 90, CREAM, "i", "middle"))
    out.append(t(x + TW / 2, y + 470, "PULSE.", 170, PLUM, "h", "middle"))
    out.append(t(x + TW / 2, y + 560, "100% AI · no camera", 30, PLUM, "s", "middle"))
    x, y = o(2)   # 3
    out.append(f'<rect x="{x + 40}" y="{y + 40}" width="{TW - 80}" height="{TH - 80}" rx="40" fill="{TANG_DARK}"/>')
    out.append(lines(x + 90, y + 120, COPY[2][0], COPY[2][1], 80, 64, CREAM, PLUM)[0])
    x, y = o(3)   # 4
    out.append(t(x + TW / 2, y + 420, "86%", 250, CREAM, "h", "middle"))
    out.append(lines(x + TW / 2, y + 450, [], COPY[3][1], 0, 58, PLUM, PLUM, "middle")[0])
    x, y = o(4)   # 5
    out.append(f'<circle cx="{x + TW / 2}" cy="{y + 180}" r="120" fill="none" stroke="{CREAM}" stroke-width="14"/>')
    out.append(lines(x + TW / 2, y + 340, COPY[4][0], COPY[4][1], 86, 60, PLUM, CREAM, "middle")[0])
    x, y = o(5)   # 6
    out.append(lines(x + 44, y + 60, COPY[5][0], COPY[5][1], 96, 62, CREAM, PLUM)[0])
    for k, name in enumerate(("Namelix", "Khroma", "Huemint")):
        out.append(pill(x + 44, y + 470 + k * 80, name, PLUM, CREAM, 26))
    return "".join(out)


# ---------------------------------------------------------------- E: colour rotation
def style_rotation():
    bgs = [TANGERINE, SUN, TEAL, PINK, PLUM, GREEN]
    heads = [("THAILAND", "IN COLOUR"), ("MEET", "PULSE"), ("CAFÉ", "PHOTOSHOOT"),
             ("86%", "SWIPED AWAY"), ("AI", "ANGEL"), ("3 FREE", "AI TOOLS")]
    emoji = ["🌴", "🎧", "☕", "📉", "😇", "🛠️"]
    out = []
    for i in range(6):
        x, y = o(i)
        bg = bgs[i]
        ink = PLUM if bg in (SUN,) else CREAM
        out.append(f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" fill="{bg}"/>')
        for r in (300, 240, 180):
            out.append(f'<circle cx="{x + TW / 2}" cy="{y + 520}" r="{r}" fill="none" '
                       f'stroke="{ink}" stroke-width="10" opacity=".14"/>')
        out.append(t(x + TW / 2, y + 140, heads[i][0], 104, ink, "big2", "middle"))
        out.append(t(x + TW / 2, y + 245, heads[i][1], 104, ink, "big2", "middle"))
        out.append(t(x + TW / 2, y + 640, emoji[i], 250, ink, "emo", "middle"))
        out.append(pill(x + TW / 2, y + 700, "@studiobyanjana", PLUM if ink == CREAM else CREAM,
                        CREAM if ink == CREAM else PLUM, 20, "middle"))
    return "".join(out)


# ---------------------------------------------------------------- F: arch frames
def style_arch():
    out = []
    for i, (b, it) in enumerate(COPY):
        x, y = o(i)
        teal_tile = (i % 2 == 0)
        bg, arch = (TEAL, CREAM) if teal_tile else (CREAM, TEAL)
        bf, itf = (PLUM, TEAL) if teal_tile else (CREAM, SUN)
        out.append(f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" fill="{bg}"/>')
        l, r, top, bot = x + 70, x + TW - 70, y + 120, y + 730
        rad = (r - l) / 2
        out.append(f'<path d="M{l} {bot} V{top + rad} A{rad} {rad} 0 0 1 {r} {top + rad} V{bot} Z" fill="{arch}"/>')
        out.append(sparkle(x + TW / 2, y + 70, 26, SUN))
        txt, _ = lines(x + TW / 2, y + 330, b, it, 76, 58, bf, itf, "middle")
        out.append(txt)
    return "".join(out)


STYLES = [
    ("A", "Checkerboard cards", "dark/light tiles alternate, a rounded card holds each headline, same footer on every post", "Agro / Furniture refs", style_checker),
    ("B", "Broken typography", "one big word spread over the 6 tiles, one letter per post: S-T-U-D-I-O", "OVO ref", style_letters),
    ("C", "Diagonal bands", "colour stripes with teal edges run corner to corner across the whole grid", "Mango ref", style_diagonal),
    ("D", "Monochrome", "every post the same colour; variety comes from layout and scale", "K-Crunch ref", style_mono),
    ("E", "Colour rotation", "same layout on every post, background colour changes; hero icon in the centre", "Jimbo ref", style_rotation),
    ("F", "Arch frames", "teal and cream alternate, each headline sits inside an arch shape", "Furniture ref", style_arch),
]

panels = []
for key, name, desc, ref, fn in STYLES:
    panels.append(f'''
<section id="style-{key}">
  <h2><span>{key}</span>{html.escape(name)}</h2>
  <p>{html.escape(desc)} · <em>{html.escape(ref)}</em></p>
  <svg viewBox="0 0 {GW} {GH}" xmlns="http://www.w3.org/2000/svg">
    <rect width="{GW}" height="{GH}" fill="{CREAM}"/>{fn()}{grid_lines()}
  </svg>
</section>''')

page = f'''<!doctype html>
<html><head><meta charset="utf-8"><title>Grid style samples</title>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@600;700;800&family=DM+Serif+Display:ital@1&display=block" rel="stylesheet">
<style>
  body{{margin:0;background:#141014;color:#fff;font-family:Poppins;padding:40px}}
  main{{display:grid;grid-template-columns:repeat(2,900px);gap:48px 40px}}
  section h2{{margin:0 0 6px;font-size:34px;font-weight:800;display:flex;align-items:center;gap:14px}}
  section h2 span{{background:{SUN};color:{PLUM};width:48px;height:48px;border-radius:50%;
    display:inline-grid;place-items:center;font-size:28px}}
  section p{{margin:0 0 14px;font-size:18px;opacity:.75}}
  svg{{width:900px;height:800px;display:block}}
  .h{{font-family:Poppins;font-weight:800;letter-spacing:-.03em}}
  .i{{font-family:'DM Serif Display';font-style:italic}}
  .s{{font-family:Poppins;font-weight:600}}
  .tag{{font-family:Poppins;font-weight:700;letter-spacing:.1em}}
  .pl{{font-family:Poppins;font-weight:700}}
  .big{{font-family:Anton}}
  .big2{{font-family:Anton;letter-spacing:.01em}}
  .emo{{font-family:'Noto Color Emoji'}}
</style></head>
<body><main>{"".join(panels)}</main></body></html>'''

(HERE / "samples.html").write_text(page)
print("wrote samples.html")
