# Block 01 – Seamless Ribbon Puzzle

A ribbon in the four brand colours (rust, mustard, green, pink) flows through
all 6 posts: in from the left on row 1, a U-turn down the right through
tiles 3 and 6, then back out to the left on row 2. Polaroid frames sit on the
ribbon, and sparkles and dotted lines cross the seams between tiles.

| | Col 1 | Col 2 | Col 3 |
|---|---|---|---|
| Row 1 | Your brand, *in full colour.* | One photo. *Six ways to use it.* | AI visuals *that still feel human.* |
| Row 2 | Feed first. *Then the photoshoot.* | Before → After *phone shot to studio.* | Let's build *your grid.* + DM "GRID" |

## Files
- `posts/`: the 6 final posts (1080 × 1350), named in **upload order**
  (`upload-1_tile-6…` goes up first, `upload-6_tile-1…` goes up last).
- `preview-profile-grid.png`: how the block looks under the pinned header row.
- `master.png`: the full artboard (3104 × 2700).
- `build.py` → `master.html` → `render.js` → `master.png` → `slice.py` → `posts/`

## Swapping in photos / text
1. Put photos in `photos/` named `tile-1.jpg` … `tile-6.jpg`, plus `tile-5b.jpg`
   for the second ("after") polaroid on tile 5.
2. Edit the headlines in `build.py` (the `headline(...)` calls).
3. Run `python3 build.py && node render.js && python3 slice.py ../current-grid/2026-11-27-top.jpg`

## Why 3104 px wide?
The profile grid shows each 4:5 post as 3:4, hiding 34 px on each side.
The artboard is 3 × 1012 px of visible grid plus 34 px of bleed on each side,
and neighbouring posts share a 68 px overlap. As a result the ribbon lines up
exactly on the grid, and each post is still complete on its own in the feed.

## Posting checklist
- Post all 6 close together (same day or over consecutive days) and post
  nothing else in between, or the block shifts by one column.
- If any tile is a reel, use the post PNG as the cover and keep the grid crop at 3:4, centred.
- Keep the 3 pinned posts as they are (Anjana Raman · Café mascot · Nüve Skin).
