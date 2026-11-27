"""Slices master.png (3104 x 3150, 225 px top/bottom bleed) into posts.

posts/   upload-N_tile-T-<name>.png
  * carousel tiles -> 1080 x 1350 (4:5) first slide
  * reel tiles     -> 1080 x 1920 (9:16) cover; its centre 3:4 = the grid tile
  * every tile also gets a 4:5 version in posts/4x5-all/ for flexibility
Usage: python3 slice.py [path/to/grid-screenshot.jpg]
"""
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
VIS, BLEED, TH, EXT = 1012, 34, 1350, 225
TILES = {  # tile: (name, kind)
    1: ("thailand-in-colour", "carousel"),
    2: ("meet-pulse", "reel"),
    3: ("cafe-pomelli", "carousel"),
    4: ("86-percent", "reel"),
    5: ("not-all-angels", "reel"),
    6: ("3-free-ai-tools", "reel"),
}

m = Image.open(HERE / "master.png").convert("RGB")
out = HERE / "posts"; out.mkdir(exist_ok=True)
alt = out / "4x5-all"; alt.mkdir(exist_ok=True)
for f in list(out.glob("*.png")) + list(alt.glob("*.png")):
    f.unlink()

grid = {}
for i, (name, kind) in TILES.items():
    r, c = divmod(i - 1, 3)
    vx, vy = BLEED + c * VIS, EXT + r * TH            # visible tile in master px
    post45 = m.crop((vx - BLEED, vy, vx - BLEED + 1080, vy + TH))
    grid[i] = m.crop((vx, vy, vx + VIS, vy + TH))
    post45.save(alt / f"tile-{i}-{name}-4x5.png")
    if kind == "reel":
        final = m.crop((vx, vy - EXT, vx + VIS, vy + TH + EXT)).resize((1080, 1920), Image.LANCZOS)
        size = "9x16-reel-cover"
    else:
        final, size = post45, "4x5-first-slide"
    final.save(out / f"upload-{7 - i}_tile-{i}-{name}_{size}.png")

# ---- profile-grid preview under the pinned header row
tw, th, gap = 338, 450, 4
shot = Path(sys.argv[1]) if len(sys.argv) > 1 else None
def from_shot(box):
    img = Image.open(shot).convert("RGB"); k = img.width / 923
    return img.crop(tuple(round(v * k) for v in box)).resize((tw, th))
rows = []
if shot and shot.exists():
    rows.append([from_shot((0, 107, 304, 512)), from_shot((310, 107, 613, 512)),
                 from_shot((0, 1340, 304, 1745))])
rows += [[grid[i].resize((tw, th)) for i in (1, 2, 3)],
         [grid[i].resize((tw, th)) for i in (4, 5, 6)]]
prev = Image.new("RGB", (3 * tw + 2 * gap, len(rows) * th + (len(rows) - 1) * gap))
for ri, row in enumerate(rows):
    for ci, t in enumerate(row):
        prev.paste(t, (ci * (tw + gap), ri * (th + gap)))
prev.save(HERE / "preview-profile-grid.png")
print("posts + preview written")
