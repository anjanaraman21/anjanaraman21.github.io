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

**Type:** Poppins ExtraBold headline + Playfair Display Italic accent line.

| | Col 1 | Col 2 | Col 3 |
|---|---|---|---|
| Row 1 | AI VISUALS · Your brand, *in full colour.* | CONTENT TIP · One photo. *Six ways to use it.* | MADE WITH AI · AI visuals *that still feel human.* |
| Row 2 | STRATEGY · Feed first. *Then the photoshoot.* | Before → After. *phone shot to studio.* | LET'S WORK · Let's build *your grid.* + DM "GRID" |

## Files
- `posts/`: the 6 final posts (1080 × 1350), named in **upload order**
  (`upload-1_tile-6…` goes up first, `upload-6_tile-1…` goes up last).
- `preview-profile-grid.png`: the block shown under the 3 pinned posts.
- `master.png`: the full artboard (3104 × 2700).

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
