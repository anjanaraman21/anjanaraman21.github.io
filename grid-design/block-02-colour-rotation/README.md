# Block 02 – Colour Rotation (Style E)

Every post uses the same layout: a label pill, a 2-line Anton headline, rings
with a centre icon, a sub-line and the handle. Only the background colour and
the content change. Based on the Jimbo reference.

| Tile | Post | Colour | Format |
|---|---|---|---|
| 1 top-left | THAILAND IN COLOUR · 9 shades · 1 slide each | Tangerine | carousel 4:5 |
| 2 top-middle | MEET PULSE · No camera. No studio. 100% AI. | Sunshine | reel 9:16 |
| 3 top-right | CAFÉ PHOTOSHOOT · Phone photo → studio shots | Teal | carousel 4:5 |
| 4 bottom-left | 86% SWIPED AWAY · The fix: show the payoff in second 1 | Pink | reel 9:16 |
| 5 bottom-middle | NOT ALL ANGELS · Comment ANGEL for yours | Plum | reel 9:16 |
| 6 bottom-right | 3 FREE AI TOOLS · Namelix · Khroma · Huemint | Green | reel 9:16 |

Text colours: plum on tangerine/sunshine/pink, cream on teal/plum/green.

## Files
- `posts/upload-N_…`: final files in upload order (`upload-1` goes up first).
- `posts/4x5-all/`: 4:5 versions of all six posts.
- `preview-profile-grid.png`: the block under the 3 pinned posts.
- `icons/`: centre icons from Google Noto Emoji (Apache 2.0); swap in product cut-outs later.

## Layout
The design lives in a 1012 × 1350 box, which is exactly what the 3:4 profile grid shows.
- 4:5 posts: the box sits 34 px in from each side.
- 9:16 reel covers: the box is scaled to the centre 1080 × 1440.

Rebuild: `python3 build.py && node render.js && python3 preview.py`
