"""Block 02 – Colour rotation (Jimbo reference).

Same layout on every post; only the background colour and content change.
Layout is drawn in a 1012 x 1350 "grid safe box" (exactly what the 3:4
profile grid shows) and placed onto:
  * 4:5 post   1080 x 1350 -> safe box offset 34 px from each side
  * 9:16 reel  1080 x 1920 -> safe box scaled to 1080 x 1440, centred
Background and rings run edge to edge, so nothing looks cut off either way.

Run:  python3 build.py && node render.js && python3 preview.py
"""
import base64
import html
from pathlib import Path

HERE = Path(__file__).parent
SW, SH = 1012, 1350

TANGERINE, SUN, TEAL, PINK = "#FF6B1A", "#FFC52E", "#0B5D5B", "#FF4F8B"
PLUM, GREEN, CREAM = "#2A1230", "#1E7F50", "#FFF1DC"

# (slug, kind, bg, ink, tag, headline lines, icon in icons/ (Noto emoji, Apache 2.0), sub line)
POSTS = [  # grid position, slug, bg, ink, tag, headline, icon, sub line
    # row 1 – pinned (Nüve Skin green photo stays as is, top-left)
    ("r1-middle-pinned", "intro", TANGERINE, PLUM, "STUDIO BY ANJANA",
     ["HI, I'M", "ANJANA"], "waving-hand", "Content · Social media · AI visuals"),
    ("r1-right-pinned", "cafe-mascot", SUN, PLUM, "AI MASCOT",
     ["CAFÉ", "MASCOT"], "dog-face", "Your café mascot, made with AI"),
    # row 2
    ("r2-left", "stop-10-versions", PINK, PLUM, "AD TIP",
     ["STOP MAKING", "10 VERSIONS"], "stop-sign", "of the same ad"),
    ("r2-middle", "meet-pulse", TEAL, CREAM, "AI PRODUCT VIDEO",
     ["MEET", "PULSE"], "headphone", "No camera. No studio. 100% AI."),
    ("r2-right", "86-percent", PLUM, CREAM, "REEL TIP",
     ["86%", "SWIPED AWAY"], "chart-decreasing", "The fix: show the payoff in second 1"),
    # row 3
    ("r3-left", "ai-angel", SUN, PLUM, "AI CHARACTER",
     ["NOT ALL", "ANGELS"], "smiling-face-with-halo", "Comment ANGEL for yours"),
    ("r3-middle", "3-free-ai-tools", TANGERINE, PLUM, "SAVE FOR LATER",
     ["3 FREE", "AI TOOLS"], "hammer-and-wrench", "Namelix · Khroma · Huemint"),
    ("r3-right", "nuve-skin", GREEN, CREAM, "BRAND CONCEPT",
     ["NÜVE", "SKIN"], "lotion-bottle", "Science meets glow · Vitamin C serum"),
]


def esc(s):
    return html.escape(s)


def safe_box(bg, ink, tag, head, emoji, sub):
    """Everything inside the 1012 x 1350 grid-visible area."""
    cx = SW / 2
    out = []
    # tag pill
    w = 70 + len(tag) * 21
    out.append(f'<rect x="{cx - w / 2}" y="78" width="{w}" height="70" rx="35" fill="{ink}"/>'
               f'<text x="{cx}" y="124" class="tag" fill="{bg}" text-anchor="middle">{esc(tag)}</text>')
    # headline: each line auto-fitted to 860 px wide (Anton ~0.47 em per glyph)
    y = 190
    for line in head:
        size = min(200, 860 / (max(len(line), 3) * .47))
        y += size * .98
        out.append(f'<text x="{cx}" y="{y:.0f}" class="head" font-size="{size:.0f}" '
                   f'fill="{ink}" text-anchor="middle">{esc(line)}</text>')
        y += 6
    # hero icon on concentric rings
    hy = 905
    out.append(f'<circle cx="{cx}" cy="{hy}" r="230" fill="{ink}" opacity=".1"/>')
    data = base64.b64encode((HERE / "icons" / f"{emoji}.svg").read_bytes()).decode()
    out.append(f'<image x="{cx - 190}" y="{hy - 190}" width="380" height="380" '
               f'href="data:image/svg+xml;base64,{data}"/>')
    # sub line + handle
    out.append(f'<text x="{cx}" y="1212" class="sub" fill="{ink}" text-anchor="middle">{esc(sub)}</text>')
    out.append(f'<text x="{cx}" y="1286" class="hd" fill="{ink}" text-anchor="middle">@studiobyanjana</text>')
    return "".join(out)


def rings(cx, cy, ink):
    return "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ink}" '
                   f'stroke-width="14" opacity=".13"/>' for r in (330, 440, 560, 700, 860))


def canvas(slug, fmt, bg, ink, tag, head, emoji, sub):
    if fmt == "4x5":
        W, H, tx, ty, k = 1080, 1350, 34, 0, 1
    else:
        k = 1080 / SW
        W, H, tx, ty = 1080, 1920, 0, (1920 - SH * k) / 2
    cx, cy = tx + SW / 2 * k, ty + 905 * k
    return (f'<svg id="{slug}-{fmt}" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>'
            f'{rings(cx, cy, ink)}'
            f'<g transform="translate({tx} {ty}) scale({k})">{safe_box(bg, ink, tag, head, emoji, sub)}</g>'
            f'</svg>')


svgs = []
for pos, slug, bg, ink, tag, head, icon, sub in POSTS:
    for fmt in ("9x16", "4x5"):
        svgs.append(canvas(f"{pos}_{slug}", fmt, bg, ink, tag, head, icon, sub))

page = f'''<!doctype html>
<html><head><meta charset="utf-8"><title>Block 02</title>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@600;700&display=block" rel="stylesheet">
<style>
  body{{margin:0;background:#000}} svg{{display:block}}
  .head{{font-family:Anton;letter-spacing:.005em}}
  .tag{{font-family:Poppins;font-weight:700;font-size:30px;letter-spacing:.14em}}
  .sub{{font-family:Poppins;font-weight:600;font-size:44px}}
  .hd{{font-family:Poppins;font-weight:600;font-size:30px;opacity:.75}}
  .emo{{font-family:'Noto Color Emoji'}}
</style></head><body>{"".join(svgs)}</body></html>'''

(HERE / "posts.html").write_text(page)
print("wrote posts.html with", len(svgs), "canvases")
