# Block 01 – Seamless Colour-Blob Puzzle

Cover-only designs (no photo frames). Large organic colour shapes flow across
all 6 posts, in the style of the Boho and OVO references:
- tangerine fills tile 1 and bulges into tile 2
- pink rises from tile 4 into tiles 1 and 5
- teal fills tile 3 and pours down into tile 6
- a sun sits on the seam between tiles 2 and 5, so each tile shows half of it

Line-art leaves, squiggles, sparkles and dot sprays cross the seams between tiles.

**Palette:** Tangerine `#FF6B1A` · Hot pink `#FF4F8B` · Deep teal `#0B5D5B` ·
Sunshine `#FFC52E` · Cream `#FFF1DC` · Plum (text) `#2A1230`

**Type:** Poppins ExtraBold headlines, DM Serif Display Italic accents, and
Poppins SemiBold for small lines. Only high-contrast colour pairs are used:
plum on tangerine/pink/cream, and cream or yellow on teal.

| | Col 1 | Col 2 | Col 3 |
|---|---|---|---|
| Row 1 | Thailand, *in colour.* (carousel) | *Meet* PULSE. (reel) | Your café *doesn't need a photoshoot.* (carousel) |
| Row 2 | 86% *swiped away before second 3.* (reel) | Not all angels *walk the runway.* (reel) | 3 free AI tools *for your brand.* (reel) |

## Files
- `posts/`: final files named in **upload order** (`upload-1…` goes up first).
  - carousels: `…_4x5-first-slide.png` (1080 × 1350), used as slide 1
  - reels: `…_9x16-reel-cover.png` (1080 × 1920); its centre 3:4 is exactly the grid tile
- `posts/4x5-all/`: 4:5 versions of all 6 tiles.
- `preview-profile-grid.png`: the block shown under the 3 pinned posts.
- `master.png`: the full artboard (3104 × 3150, with 225 px top/bottom bleed for the reel covers).

## Editing
Change text and colours in `build.py`, then run
`python3 build.py && node render.js && python3 slice.py ../current-grid/2026-11-27-top.jpg`

## Why 3104 px wide?
The profile grid shows each 4:5 post as 3:4, hiding 34 px on each side.
The artboard is 3 × 1012 px of visible grid plus 34 px of bleed on each side,
and neighbouring posts overlap by 68 px. As a result the shapes line up
exactly on the grid, and each post is still complete on its own in the feed.

## Posting checklist
- Post all 6 close together, with nothing else in between, or the block shifts by one column.
- If a tile is a reel, use the PNG as the cover and keep the grid crop at 3:4, centred.
- Keep the 3 pinned posts (Anjana Raman · Café mascot · Nüve Skin).
