"""Slices master.png into six 1080x1350 posts + builds grid previews.
Usage: python3 slice.py [path/to/grid-screenshot-top.jpg]"""
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
VIS, BLEED, TH = 1012, 34, 1350
m = Image.open(HERE / "master.png").convert("RGB")
out = HERE / "posts"; out.mkdir(exist_ok=True)
for f in out.glob("*.png"): f.unlink()

posts, grid_tiles = {}, {}
for i in range(1, 7):
    r, c = divmod(i - 1, 3)
    x, y = c * VIS, r * TH
    post = m.crop((x, y, x + 1080, y + TH))
    posts[i] = post
    grid_tiles[i] = post.crop((BLEED, 0, BLEED + VIS, TH))   # what the profile grid shows
    upload = 7 - i   # newest post lands top-left, so tile 6 goes up first
    pos = ["top-left", "top-middle", "top-right", "bottom-left", "bottom-middle", "bottom-right"][i - 1]
    post.save(out / f"upload-{upload}_tile-{i}-{pos}.png")

# ---- profile-grid preview (3:4 tiles, 4 px gaps), optional real header/next row
tw, th, gap = 338, 450, 4
rows = []
shot = Path(sys.argv[1]) if len(sys.argv) > 1 else None
def from_shot(box):
    # boxes are measured on a 923 px-wide phone screenshot; scale to the real file
    img = Image.open(shot).convert("RGB")
    k = img.width / 923
    return img.crop(tuple(round(v * k) for v in box)).resize((tw, th))
if shot and shot.exists():
    rows.append([from_shot((0, 107, 304, 512)), from_shot((310, 107, 613, 512)),
                 from_shot((0, 1340, 304, 1745))])                          # pinned header
block = [[grid_tiles[i].resize((tw, th)) for i in (1, 2, 3)],
         [grid_tiles[i].resize((tw, th)) for i in (4, 5, 6)]]
rows += block
if shot and shot.exists():
    rows.append([from_shot((619, 107, 923, 512)), from_shot((0, 518, 304, 923)),
                 from_shot((310, 518, 613, 923))])                          # older posts
W = 3 * tw + 2 * gap; Hh = len(rows) * th + (len(rows) - 1) * gap
prev = Image.new("RGB", (W, Hh), (0, 0, 0))
for ri, row in enumerate(rows):
    for ci, t in enumerate(row):
        prev.paste(t, (ci * (tw + gap), ri * (th + gap)))
prev.save(HERE / "preview-profile-grid.png")
print("posts + preview written")
