"""Profile-grid preview: Nüve Skin pinned photo (fixed) + the 8 new covers."""
from pathlib import Path
from PIL import Image
HERE = Path(__file__).parent
SHOT = HERE.parent / "current-grid" / "2026-12-03.jpg"
tw, th, gap = 338, 450, 4
img = Image.open(SHOT).convert("RGB"); k = img.width / 923
fixed = img.crop(tuple(round(v * k) for v in (0, 516, 304, 921))).resize((tw, th))
def cover(pos):
    p = next((HERE / "posts").glob(f"{pos}_*-9x16.png"))
    return Image.open(p).convert("RGB").crop((0, 240, 1080, 1680)).resize((tw, th))
rows = [[fixed, cover("r1-middle-pinned"), cover("r1-right-pinned")],
        [cover("r2-left"), cover("r2-middle"), cover("r2-right")],
        [cover("r3-left"), cover("r3-middle"), cover("r3-right")]]
prev = Image.new("RGB", (3 * tw + 2 * gap, 3 * th + 2 * gap))
for r, row in enumerate(rows):
    for c, t in enumerate(row):
        prev.paste(t, (c * (tw + gap), r * (th + gap)))
prev.save(HERE / "preview-profile-grid.png"); print("preview written")
