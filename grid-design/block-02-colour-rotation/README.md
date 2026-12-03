# Block 02 – Colour Rotation (Style E)

Every post uses the same layout: a label pill, a 2-line Anton headline, rings
with a centre icon, a sub-line and the handle. Only the background colour and
the content change. Based on the Jimbo reference.

Updated 3 Dec 2026 for the current grid. The editable tiles are the 2 pinned posts plus
6 reels. The green Nüve Skin pinned post (top-left) stays as it is.

| | Left | Middle | Right |
|---|---|---|---|
| Row 1 (pinned) | Nüve Skin photo (fixed) | HI, I'M ANJANA · tangerine 👋 | CAFÉ MASCOT · sunshine 🐶 |
| Row 2 | STOP MAKING 10 VERSIONS · pink 🛑 | MEET PULSE · teal 🎧 | 86% SWIPED AWAY · plum 📉 |
| Row 3 | NOT ALL ANGELS · sunshine 😇 | 3 FREE AI TOOLS · tangerine 🛠 | NÜVE SKIN · green 🧴 |

No two neighbouring tiles share a colour. Text is plum on tangerine, sunshine and pink,
and cream on teal, plum and green.

## Files
- `posts/<row>-<column>_<post>-9x16.png`: reel cover for each tile. Open the reel, then Edit → Edit cover → add from camera roll.
- `posts/4x5/`: 4:5 versions of the same 8 covers.
- `preview-profile-grid.png`: how the profile looks with all 8 covers swapped.
- `icons/`: centre icons from Google Noto Emoji (Apache 2.0); swap in product cut-outs later.

## Layout
The design lives in a 1012 × 1350 box, which is exactly what the 3:4 profile grid shows.
- 4:5 posts: the box sits 34 px in from each side.
- 9:16 reel covers: the box is scaled to the centre 1080 × 1440.

Rebuild: `python3 build.py && node render.js && python3 preview.py`
