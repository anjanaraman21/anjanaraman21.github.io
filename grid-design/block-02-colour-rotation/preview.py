"""Profile-grid preview: pinned header row + this block (3:4 grid crops)."""
from pathlib import Path
from PIL import Image
HERE = Path(__file__).parent
SHOT = HERE.parent / "current-grid" / "2026-11-27-top.jpg"
tw, th, gap = 338, 450, 4
def from_shot(box):
    img = Image.open(SHOT).convert("RGB"); k = img.width / 923
    return img.crop(tuple(round(v * k) for v in box)).resize((tw, th))
def grid_crop(p):
    im = Image.open(p).convert("RGB")
    if im.height == 1920:                      # reel: centre 3:4
        return im.crop((0, 240, 1080, 1680)).resize((tw, th))
    return im.crop((34, 0, 1046, 1350)).resize((tw, th))  # 4:5 post
posts = HERE / "posts"
tiles = {int(p.name.split("_tile-")[1].split("-")[0]): p for p in posts.glob("upload-*.png")}
rows = [[from_shot((0, 107, 304, 512)), from_shot((310, 107, 613, 512)), from_shot((0, 1340, 304, 1745))],
        [grid_crop(tiles[i]) for i in (1, 2, 3)], [grid_crop(tiles[i]) for i in (4, 5, 6)]]
prev = Image.new("RGB", (3 * tw + 2 * gap, 3 * th + 2 * gap))
for r, row in enumerate(rows):
    for c, t in enumerate(row):
        prev.paste(t, (c * (tw + gap), r * (th + gap)))
prev.save(HERE / "preview-profile-grid.png"); print("preview written")
