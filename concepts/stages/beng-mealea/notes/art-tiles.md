# Beng Mealea: review of the raw `bm-tile-*` paintings

Every `bm-tile-*` painting of both rounds was opened at full size (55 files). Round 1:
`~/ComfyUI-Shared/output/beng-mealea/bm-tile-*_00001_.png`. Round 2:
`~/ComfyUI-Shared/output/round-2/beng-mealea/bm-tile-*-r2{,b}_00001_.png` (only dress sheets and the
passage fringe were painted again). The target picture,
`concepts/stages/tile-reference/5-user-terrain.webp` (main checkout), has big irregular stones about
one block each, a lit rim on every block, moss and roots hanging under every overhang, warm light on
cool shade, and no visible cell grid.

The tests are in `/private/tmp/claude-501/s/435537941025/scratchpad/understand/` (scratch, may be
cleared): `tilelib.py` (key, pieces, scale), `find_pieces.py` → `pieces.json`, `tile_test.py` →
`tiles/<sheet>-test.png` and `colours.json`, `fringe_check.py`, `fringe_view.py` →
`tiles/fringes-1.png`, `tiles/fringes-2.png`, `scale96.py` → `tiles/scale96-test.png`,
`dress_check.py`. Run them with `/usr/bin/python3` (see "Tools").

## Verdict per ground

| Ground                           | Verdict                                                            | Pick                             | The one thing that decides it                                                                                                                              |
| -------------------------------- | ------------------------------------------------------------------ | -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| bank (`bm-tile-bank-blocks`)     | **needs new art**; stopgap = `-b` after recolour                   | `-b`                             | a flat "platformer dirt block": no laterite lumps, no stones, no kerb; hot orange-red `#a7442f` (sat 0.71–0.74) with a purple-black outline and lime grass |
| cause (`bm-tile-cause-blocks`)   | **needs new art**                                                  | none                             | both seeds are an even square grid (7×7 and 8×8 stones in A); tiled it reads as graph paper                                                                |
| deck (`bm-tile-deck-blocks`)     | **B, C, D, E usable after recolour; A (the crib) needs new art**   | first seed                       | A is a wall of vertical planks, not a crib; `-b` is cut by the picture's edges                                                                             |
| rubble (`bm-tile-rubble-blocks`) | **usable after recolour**                                          | first seed (A rim), `-b` as twin | mixed mossy stones; near-black joints (17–19 % of A) and lime moss need folding                                                                            |
| roof (`bm-tile-roof-blocks`)     | **needs new art**; stopgap = `-b` A + first seed's C and E, warmed | `-b` / first                     | first seed's A is a grid; `-b`'s A is an even brick wall; both drab khaki-olive, not gold-lit; no "ridged roof stones" anywhere                            |
| pass (`bm-tile-pass-blocks`)     | **needs new art**; stopgap = first seed darkened                   | first seed                       | first seed is tiny even bricks (~5 w), `-b` a grid identical in layout to `cause-b`; both icy near-white                                                   |
| heap (`bm-tile-heap-blocks`)     | **usable** (fold the near-black joints to deep blue-green)         | first seed for A, `-b` twin      | the look to aim for; at 48 w its 16 w fill cell still repeats as a grid, at 96 w it reads right                                                            |

## The scale problem (affects every ground)

The plan sizes A to 48 × 48 w (`prompts.md`, "Tile kits"). A is painted 305–396 px wide, so the
scale is about 0.13 and **stones come out 5–9 w**: cause and roof-a ~6 w, pass-a ~5 w, heap ~8 w,
rubble ~9 w. Ta Prohm's and Bokor's block tiles have stones 16 × 8 w; the target picture has stones
of about one block. At 48 w a 16 w fill cell holds two stones, so any repeated cell shows a 16 w grid
(see `tiles/bm-tile-heap-blocks-test.png`, "centre cell x3x3": a clear cell grid; rubble turns into a
regular brick wall).

`tiles/scale96-test.png` scales A to **96 × 96 w** (6 × 6 cells; stones ~16 w) and repeats its 4 × 4
interior as one 64 w tile: heap (first seed), rubble and rubble-b then read as real tumbled walls with
only faint seams at the 64 w repeat. heap-b shows vertical joint breaks at the 64 w seam and needs
healing.

The atlas cannot lay a 64 w repeat: `tile-cells.js` picks one of 8 `fill` variants per cell by
`tileHash(column, row)` (random), or 2-wide `pairs` (`pairedCell`). So the builder must choose:

1. Plan as written (48 w, classic atlas, `kk_blocks.py` cutter): works, but every ground shows a
   16 w grid; only heap and rubble look like stone at all.
2. 96 w cut with the classic atlas: bigger stones, but 8 random fill cells from different places do
   not join; seams instead of a grid.
3. The `blocks: true` kit (Ta Prohm 15 and Bokor 18): `render/tiles/block-sheet.js` lays one
   seamless world-space tile `block-<kit>.png` (Ta Prohm: 96–144 × 64) under every solid cell, plus
   `cap-<kit>.png` (122–218 × 8) on top, so courses run on unbroken. A healed 64 × 64 interior of a
   96 w A would fit this. Catch: `block-sheet.js` says every course and joint starts on an 8 px
   row or column (`CELL = 8`, `block-border.js` draws one mortar line where the wall meets air);
   tumbled stones do not sit on that grid, so edges will cut through stones. This is a backdrop-data
   change (`blocks: true, caps: true` in the mission's `data/backdrops/<id>.js`), not an engine change.

Whatever is chosen, judge it in `kk_blocks_preview.py`'s test ground before it goes in.

## Block sheets: pieces really on each sheet

Pieces found by keying (pure + unmixed, as `kulen_cut.py`) and labelling with a join of 3 px
(`SHEET_JOIN`), boxes in painting px (x0, y0, x1, y1). Shape classes as `kk_blocks_pieces.by_shape`:
square 0.7–1.4, bar 2.2–4.5, strip ≥ 4.5. ✓ = what the plan asks, ≈ = usable but not what was asked,
✗ = not it.

| Sheet    | A solid block                                                                            | B frame                                                                                               | C bar                                                                                | D small              | E top lip                                                                       | F under-fringe                                          | Edge contact                                 |
| -------- | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | -------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------- | -------------------------------------------- |
| bank     | ≈ (9,22,398,420) plain dirt, grass top only                                              | ≈ grass all round, also on its underside                                                              | ≈ (881,23,1366,132) 3 bricks under grass, ratio 4.45                                 | ✓ no grass           | ≈ (142,575,1368,687) grass over a course of 11 bricks: a second bar, not a kerb | none (none planned)                                     | C 2 px from right edge, E touches right edge |
| bank-b   | ≈ (45,69,392,440)                                                                        | ≈ grass all round                                                                                     | ≈ (826,70,1333,193)                                                                  | ✓ grass top          | ≈ (45,550,1333,656) grass over small bricks                                     | none                                                    | none                                         |
| cause    | ✗ (39,30,386,385) 7×7 grid                                                               | ≈ grid                                                                                                | ≈ (855,30,1336,119) 10 squares, ratio 5.4: a strip                                   | ✓ 2×2 stones         | ≈ (39,501,1335,595) slab course, moss tufts, moulding lines                     | ✗ (39,656,1336,736) a second slab course, does not hang | none                                         |
| cause-b  | ✗ (33,16,375,382) 8×8 grid                                                               | ≈ grid                                                                                                | ≈ (815,16,1340,130) 13 squares, ratio 4.6                                            | ✓ one rounded stone  | ≈ big slabs with moss                                                           | ✗ big slabs                                             | none                                         |
| deck     | ✗ (16,14,389,385) seven vertical planks, a gate, no rim                                  | ✓ (444,14,878,462) trestle: plank-end deck, cross beam with log ends, two round posts, sill with pegs | ≈ (919,14,1361,175) vertical plank ends over a dark beam, ratio 2.75 (a fence piece) | ✓ two stacked baulks | ✓ (16,569,1361,649) plank ends with yellow-green tufts                          | ✗ (16,679,1361,754) plank ends on a beam, does not hang | none                                         |
| deck-b   | ✗ (0,0,334,383) cut by left and top edge                                                 | ✗ cut by top edge                                                                                     | ✗ deck on two logs, cut by right edge                                                | ✓                    | ✗ cut left and right                                                            | ✗ cut left, right, bottom                               | **rejected**                                 |
| rubble   | ✓ (80,81,385,387) mixed stones, bigger rim stones, moss top                              | ✓ mossy                                                                                               | ✓ (793,81,1295,202)                                                                  | ✓                    | ✓ (80,438,1295,530) moss, orange leaves, fern sprigs                            | ✗ (80,571,1295,686) mossy stone course                  | none                                         |
| rubble-b | ✓ (48,41,363,385) cobbles, moss rim on left and top                                      | ✓                                                                                                     | ✓ (820,41,1327,184)                                                                  | ✓                    | ✓ moss, orange leaves, ferns                                                    | ✗ mossy cobble course                                   | none                                         |
| roof     | ✗ (42,25,429,434) grid of square tiles; best rim on any sheet (big cream capping stones) | ✗ a moulded window frame                                                                              | ✓ (915,120,1334,230) the ridge: dome caps over a moulding                            | ≈ small grid         | ✓ (42,462,1334,595) ridge of dome caps with 4 finial stumps                     | ✗ three courses of long stones                          | none                                         |
| roof-b   | ≈ (36,25,432,434) even running bond, cream bevel rim                                     | ✗ moulded frame                                                                                       | ✓ 2-course bar                                                                       | ✓                    | ≈ (40,466,1337,601) a course with 3 finial stumps                               | ✗ coursed strip                                         | none                                         |
| pass     | ≈ (43,39,413,422) tiny even running bond (~5 w)                                          | ✓                                                                                                     | ✓ (904,39,1330,159)                                                                  | ✓                    | ≈ pale paving slabs, no puddles, no leaves                                      | ✗ slabs over small bricks                               | none                                         |
| pass-b   | ✗ (23,33,371,396) grid, same layout as cause-b                                           | ≈ grid                                                                                                | ≈ (813,32,1351,130) ratio 5.5                                                        | ✓                    | ≈ rounded slabs                                                                 | ✗ two-course slabs                                      | none                                         |
| heap     | ✓ (39,135,387,506) great and small stones mixed                                          | ✓                                                                                                     | ✓ (877,182,1337,302) 2 courses                                                       | ✓                    | ✓ (77,552,1286,688) straw grass and ferns over a stone foot                     | none (none planned)                                     | none                                         |
| heap-b   | ✓ (55,82,414,452) longer coursed stones                                                  | ✓                                                                                                     | ✓ (895,82,1321,227)                                                                  | ✓                    | ✓ (50,538,1326,670) straw grass, 5 ferns                                        | none                                                    | none                                         |

No sheet has a real F: every "fringe" on a block sheet is a second strip to walk on, as Koh Ker
found (`concepts/stages/fringe_batch.py` docstring). F comes from the separate fringe paintings.

### Colour of A against the plan's palette

From `colours.json` (8-colour median cut of A, share of A; "near-black" = luminance < 28).

| Sheet    | Main colours                                                              | Darkest 2 %              | Near-black | Plan palette                                                                      | Fix                                                                                                                       |
| -------- | ------------------------------------------------------------------------- | ------------------------ | ---------- | --------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| bank     | `#a7442f` 27 %, `#591f2a` 12 %, grass mean `#63ad4b`, brightest `#a5de5b` | `#1b061d` (purple-black) | 2.3 %      | rust-red, red-brown, warm tan, grass-green; deepest umber-brown                   | desaturate the red toward rust/red-brown, turn the maroon-purple outline to umber `#3b2416`-ish, grass toward olive-green |
| bank-b   | `#ab4a2b`, `#642325`, `#1d0813` 9 %                                       | `#1f0518`                | 2.8 %      | same                                                                              | same                                                                                                                      |
| cause    | `#95b3b5`, moss `#446c42`, cream `#f0f1bf`, `#162631`                     | `#050d18`                | 3.3 %      | pale/mid blue-grey, cream, sage, moss; deepest deep blue-green                    | palette is right; the pattern is wrong                                                                                    |
| cause-b  | `#acc5c4`, `#447171`, `#0f111a` 12 %                                      | `#0b0f19`                | 11.2 %     | same                                                                              | —                                                                                                                         |
| deck     | `#bd8417`, `#9d6a0c`, `#e5b647`, `#3d2b08`                                | `#1a130c`                | 1.5 %      | honey-gold, pale straw, amber-brown, yellow-green, tan; deepest olive-brown       | sat 0.88: pull toward honey/straw, less mustard                                                                           |
| rubble   | `#5a5f4a`, `#283924`, `#08100f` 13 %, moss `#81983a`                      | `#071010`                | 16.7 %     | grey-green, moss, olive, ochre, earth-brown; deepest deep moss-green              | fold the joints to deep moss-green; moss lime `#9ebb2b`-ish → moss-green; add some ochre/earth                            |
| rubble-b | `#606953`, `#0f1c1c` 17 %, `#8fa944`                                      | `#071218`                | 19.4 %     | same                                                                              | same                                                                                                                      |
| roof     | `#142d3b` 20 %, `#575f42`, `#afad76`, `#dbd6a2`                           | `#06091c`                | 6.6 %      | pale gold-grey, warm grey, cream, olive, umber; deepest deep blue-green           | warm the khaki to gold-grey; navy joints → deep blue-green                                                                |
| roof-b   | `#a2a06c`, `#152c39` 19 %, `#e3dfac`                                      | `#020814`                | 9.7 %      | same                                                                              | same                                                                                                                      |
| pass     | `#96b8a9`, `#304c62`, `#eef9f2` 14 %                                      | `#0e101a`                | 4.7 %      | pale blue-white, blue-grey, slate-blue, grey-green, dull teal; deepest slate-blue | lower the near-white 14 %; median luminance 168 is very pale                                                              |
| pass-b   | `#a1c5d7`, `#fbfbf9` 14 %, `#141b27` 12 %                                 | `#090b1a`                | 5.3 %      | same                                                                              | —                                                                                                                         |
| heap     | `#12424e`, `#69988c`, `#558673`, `#acd5c2`, `#070e19` 12 %                | `#070c18`                | 18.6 %     | pale silver-aqua, blue-jade, grey-teal, sea-green, straw; deepest deep blue-green | joints → deep blue-green; otherwise on palette                                                                            |
| heap-b   | `#85ada2`, `#174550`, `#040d15` 15 %                                      | `#030a13`                | 18.5 %     | same                                                                              | same                                                                                                                      |

No sheet has emerald (`#24be59`); greens measured are hue 75–105°. No pink paint on any block
sheet; heap's E has a pale cream sprig at about (600–680, 570–610) with magenta pockets in it, which
will take a pink fringe after keying.

### Tile tests (`tiles/<sheet>-test.png`)

Each test: A at 48 w ×4; the centre cell tiled 3×3; the best-tiling 16 w window (kk
`tiling_window` over x, y 12–36) tiled 4×3; the painted centre third tiled 3×3; a fake terrain
strip 12 cells wide (corner, top ×10, corner; 3 fill rows; bottom row) raw and with E laid over the
top row as `kk_blocks_cells.lip_over` does (7 rows from the walk line).

- **bank / bank-b**: no grid (fine dirt speckle), tiles cleanly, rounded rim (lit left, maroon right
  and bottom), but flat and empty: nothing like the target's stones.
- **cause / cause-b**: confirmed even square grid; the stone pitch (~6.9 w) does not divide 16, so
  the repeated cell shows doubled mortar lines every 16 w. Tiled it is bathroom tile.
- **deck**: vertical planks, seamless sideways, no rim; not a crib. deck-b same plus a sill.
- **rubble**: A reads well; the repeated centre cell turns into a regular two-course brick wall.
  Rim (bigger side stones, moss top) reads. rubble-b: cobble rows repeat as a grid; moss rim reads.
- **roof**: grid of squares; rim of rounded capping stones is the best rim seen. roof-b: brick wall,
  even, bevelled rim reads.
- **pass**: tiny bricks, busy; rim bevel reads. pass-b: grid like cause-b.
- **heap**: A reads like the target; repeated 16 w cell shows a cell grid. heap-b: longer courses,
  repeat less blatant. Both good at 96 w (`scale96-test.png`).

The known worries, checked: cause-blocks is an even square grid (yes); cause-b and pass-b have the
same layout (A, B, a long C strip, D, two slab strips) and the same grid of rounded stones, told
apart only by tint (yes); heap is the look to aim for (yes, at 96 w); bank is hot orange-red with
bright grass (yes, and its outline is purple-black, not umber).

## Fringe paintings (F)

All fringe strips span the whole width (touch left and right), which is fine for a strip cut into
cells (`strip_cells(...)[1:-1]` drops the ends). "Hangs" is `kk_blocks_fringe.hangs`: the bottom
quarter of the strip < 0.6 solid. Seen at game scale in `tiles/fringes-1.png` and `fringes-2.png`.

| Asset    | Takes                                             | Pick                                                                                                | Hangs (bottom-quarter solid)                                                              | Problems                                                                                                                                                                                                                                                                                                                     | Cut                                                                                                             | New art?                                                                                                                          |
| -------- | ------------------------------------------------- | --------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| cause F  | `bm-tile-cause-fringe`, `-b`                      | `bm-tile-cause-fringe`                                                                              | 0.62 / 0.64: just fails `hangs`, use it by name or loosen to 0.65                         | stones only (no roots, creepers or moss beards); a lime grass band on top (cut away by `under_band`); `-b` is a row of identical fang-like teeth, reject                                                                                                                                                                     | strip boxes (0,74,1368,282) and (0,483,1368,690); `under_band`, `strip_cells` → 20 cells; fold to cause palette | yes, for roots: "under an old sandstone causeway: thin roots, creepers and beards of moss hanging between a few broken slab ends" |
| rubble F | `bm-tile-rubble-fringe`, `-b` … `-h`              | `bm-tile-rubble-fringe-h` (moss and ferns hanging in scallops); second `-e` (rounded stone corners) | `''` 0.71, `-b` 0.61, `-c` 0.90, `-d` 0.86, `-e` 0.70, `-f` 0.73, `-g` 0.32, `-h` 0.33    | `''`, `-b` are hedges with near-black bottoms; **`-c`, `-d` are forest scenes** (trees, sky, a stone ruin) with a black ground band: reject; `-e` stone lumps on a near-black band, mottled magenta; `-f` murky; `-g` reads as tiny brick V's at game scale                                                                  | `-h` strips (0,82,1368,297), (0,457,1368,673) → 12 cells; `-e` → 22 cells but fails `hangs` (0.70)              | optional: roots are missing                                                                                                       |
| roof F   | `bm-tile-roof-fringe`, `-b`                       | `bm-tile-roof-fringe` (irregular corbel stones)                                                     | 0.42 / 0.30                                                                               | khaki on near-black navy; no roots or moss; `-b` is a strict row of inverted pyramids                                                                                                                                                                                                                                        | (0,122,1368,300) → 19 cells; warm toward gold-grey, navy → deep blue-green                                      | optional, for roots                                                                                                               |
| pass F   | `bm-tile-pass-fringe`, `-b` … `-f`, `-r2`, `-r2b` | `bm-tile-pass-fringe-f`                                                                             | `''` 0.49, `-b` 0.83, `-c` 0.98, `-d` 0.97, `-e` 0.43, `-f` 0.43, `-r2` 0.31, `-r2b` 0.29 | `''` fades white at left to dark slate at right (cells would not match); `-b` a wall band; **`-c` a colonnade scene with sky glow and carved cross marks, `-d` standing stubs**: reject; `-e` is roof-coloured khaki (it started from `roof-fringe`); `-r2`, `-r2b` olive camouflage teeth on near-black navy, wrong palette | `-f` (0,120,1368,302) → 20 cells                                                                                | yes for roots and old rope: none of the eight shows either                                                                        |

## Walls, colonnade, hoist

| Asset                              | Take | Verdict               | Problems (specific)                                                                                                                                                                                                                                                                                                                                                                                       | Cut / key                                                                                                                                                                                                                                                                                                                          | New art?                                                                                                                                                      |
| ---------------------------------- | ---- | --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bm-tile-cause-cols` (1568 × 672)  | one  | usable after recolour | the gaps between columns are flat near-black navy (42 % of the band is luminance < 28, darkest `#07111e`): a hole showing a flat dark shape, against the rules; band rows 139–533 = 394 px, so `key 0.3214` makes it **127 w tall, not 48 w**; columns 117 px apart = **37.6 w** at 0.3214 (plan 32 w); not seamless as painted (edge-column difference 19.6 vs 1.0)                                      | key the gaps out (make them transparent so the kit's `back` cells, row 7, show behind) or fold them to deep blue-green; crop 13 periods (13 × 117 = 1521 px) at a mid-gap and heal; for 32 w spacing scale 0.2735 (band 108 w); to make it shorter cut out 1–2 of the four drums of every column (each drum ~62 px, rows ~220–470) | no                                                                                                                                                            |
| `bm-tile-roof-wall` (1568 × 672)   | one  | usable after recolour | window interiors are dark navy behind the balusters (should be solid slate-blue shadow); khaki/olive with teal blotches, dull; band rows 162–510 = 348 px → 112 w at 0.3214 (plan ~64 w); bay period 196 px = 63 w at 0.3214 (plan 48 w); edge seam 17.6 vs 4.5                                                                                                                                           | crop 8 bays (8 × 196 = 1568) at a pilaster and heal; scale 0.245 for a 48 w bay (band 85 w) or 0.184 for a 64 w band (bay 36 w); window backs → slate-blue                                                                                                                                                                         | no                                                                                                                                                            |
| `bm-tile-hoist-frame` (768 × 1368) | one  | stopgap only          | the masts are glossy gold-yellow pipes (brightest `#fbe958`, mean `#c59b22`) with no bamboo nodes: brass, not "thick yellow-green bamboo"; each sits in a 269 px wall of even blue bricks (not tumbled) that runs off every edge; masts 540 px apart (270 w at 0.5, plan 110 w); rattan lashings every 105 px are bands round the pole, not rungs, but very regular; top/bottom rows differ (29.9 vs 5.8) | crop each mast alone, left x ≈ 75–165, right x ≈ 600–690 (measure: the highlight columns are 105–123 and 632–651); drop the brick walls; crop 13 lashing periods (1365 rows) and heal; scale ~0.25 for a ~22 w mast; place 110 w apart in code; recolour to yellow-green bamboo with tan rattan                                    | yes: "two thick yellow-green bamboo poles with clear nodes, lashed with tan rattan at uneven spacing, each standing alone on flat magenta, no wall, no rungs" |

## Dressing sheets (`bm-tile-<ground>-dress`)

Round 1 failed for good reason: puddles are flat ovals seen from above, rope coils are donuts seen
from above, blocks, bases and chests show their tops (three-quarter view), and the roof and passage
sheets paint dark magenta drop shadows under every piece. Round 2 is flat side view throughout. No
sheet has emerald. Every sheet has a magenta spill on 20–60 % of its edge pixels after keying (thin
fern and grass blades, enclosed pockets): run `kulen_cut.hard()` and the palette fold, then check
the pale pieces (mushrooms, dry grass, cream sprigs) for a pink rim. No piece touches the picture's
edge.

| Asset        | Takes       | Pick                                | Why                                                                      | Problems in the pick                                                                                                                                                                                       | Cut                                   | New art?                   |
| ------------ | ----------- | ----------------------------------- | ------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- | -------------------------- |
| cause-dress  | r1, r2, r2b | **r2b** (12 pieces)                 | flat; its leaf pile reads as leaves                                      | grass tuft and fern bright yellow-green; no puddle, no broken slab; r2's leaf pile looks like a heap of gold coins (avoid)                                                                                 | bg `(197,4,140)`; `key 0.1`, `pieces` | no (puddle: see "Missing") |
| deck-dress   | r1, r2, r2b | **r2** (12)                         | flat; r2b's tool chest shows a dark end face                             | everything one olive-khaki (`#5e5c04` 21 %, `#38390f` 16 %, `#af9522` 12 %, black outline 26 %), not honey-gold/straw/tan: recolour; the lamp is unlit (fine, `bm-fx-flame` in code)                       | bg `(191,13,150)`                     | no                         |
| rubble-dress | r1, r2, r2b | **r2** (12)                         | flat; r2b's ridged roof stone has a band that reads like letters (Ω, Σ…) | ferns bright; no puddle                                                                                                                                                                                    | bg `(205,23,202)`                     | no                         |
| roof-dress   | r1, r2, r2b | **r2b** (12)                        | flat; r2's ridged stone carries a meander band                           | dry-grass tuft is pale tan (check for pink after keying); no puddle, nest or root; "leaves" came out as an earth pile                                                                                      | bg `(199,0,169)`                      | no                         |
| pass-dress   | r1, r2, r2b | **r2** (11) + r2b's broken baluster | flat, most complete                                                      | r2's cracked block has two dark spots and a crack under them that read as a face: drop it (r2b's block has a glyph-like mark: drop too; use a sheet's D instead); no puddle; bedroll teal-green            | bg `(202,0,130)`                      | no                         |
| heap-dress   | r1, r2, r2b | **r2b** (11)                        | only take with the thorn bundle                                          | the clay lamp touches the thorn bundle: split by hand at x ≈ 1130 (`pieces` will weld them); dry grass pale tan (light pixels average `#bea56f`; check for pink); no puddle; r2's "lamp" is a green trough | bg `(196,0,143)`                      | no                         |

## Missing from the whole group

1. **Causeway, passage and roof ground** that is not a grid: no take gives big worn edge stones round
   small squared blocks (cause), damp edge stones round small wall blocks (pass) or ridged roof
   stones (roof).
2. **The bank's laterite**: no lumps, no kerb under the grass; E is grass over dirt bricks.
3. **The boardwalk crib** (deck A, `kit-bm-crib.png`): a crib of stacked baulks is not painted
   anywhere. The trestle posts (deck B) can be the post strip that tiles upward.
4. **Hanging roots, creepers, moss beards and old rope** under cause, roof and pass: every fringe
   that hangs is stone only. Only `rubble-fringe-h` has hanging green (ferns, moss).
5. **Side-view puddles** for every floor: round 1's are top-down ovals, round 2 has none. A side-view
   puddle is a thin flat sliver; it can be drawn in code (with `bm-fx-water` ripples) rather than
   painted.
6. **The passage lip** "paving with puddles and dry leaves" (pass E is bare slabs).
7. **A wall behind the colonnade** (`cause-cols` gaps are flat black).
8. **Bamboo hoist masts**.
9. **B frames** are only good for deck (the trestle). `kk_blocks.py` does not cut from B at all
   ("the sheet's frame only tells the block apart"), so roof's and bank's odd frames do not matter
   there.

## Tools and cutting notes for the builder

- **Python**: `~/flux3-env/bin/python` has PIL and numpy but **no scipy**; the Koh Ker cutter
  (`concepts/stages/koh-ker/scripts/kk_cut.py`, `kit_cells.py`) imports `scipy.ndimage`.
  `/usr/bin/python3` (3.9, user site-packages) has scipy 1.13.1, PIL and numpy 2.0.2. Set
  `PYTHONDONTWRITEBYTECODE=1` when importing scripts from the worktree.
- **The cutter to reuse**: `concepts/stages/koh-ker/scripts/kk_blocks.py`
  (`block_kit(kit, source, twin_source)`, `kit_rows`, `top_row`, `side_row`, `under_row`,
  `ledge_row`, `tread_row`), `kk_blocks_pieces.py` (`sheet`, `shared_palette` with `COLOURS = 24`,
  `sorted_pieces`, `by_shape`, `has_hole`, `strip_cells`, `bar_cells`, `parts_of`),
  `kk_blocks_cells.py` (`scaled`: LANCZOS to twice, then NEAREST; `tiling_window`; `lip_over` with
  `LIP_ROWS = 7`; `half_cell`; `tucked`), `kk_blocks_fringe.py` (`hangs` with `OPEN_BOTTOM = 0.6`,
  `under_band`, `hanging_cells`), `kk_blocks_tone.py` (`matched`: tone the twin seed),
  `kk_blocks_preview.py` (`preview(atlas)`: a test ground). Its `PAINTINGS` is
  `~/ComfyUI-Shared/output/koh-ker`; Beng Mealea needs both round folders.
- **`sorted_pieces` raises on bank and heap**: it needs two strips (lip and fringe) and these sheets
  have one by design (`a block sheet needs a block, a frame, a bar and two strips`). Make the fringe
  optional for them. On cause, cause-b, pass-b and deck-b the bar is ratio > 4.5; `sorted_pieces`
  already falls back to the shortest strip as the bar, which is right for all four.
- **`block_kit` looks for fringes `''`, `-b` … `-f` only**: Beng Mealea's good ones are
  `rubble-fringe-h` and `pass-fringe-f`, and round 2's are in another folder; pass the names in.
  `cause-fringe` fails `hangs` at 0.62.
- **Keying**: every background here is inside `kulen_cut.pure()`'s rule (R ≥ 182, G ≤ 69 at the
  border, B − G ≥ 50); after `unmixed` only 0.10–0.42 % of a sheet is left semi-transparent.
  The passage sheets are crimson-magenta (`(193,35,131)`, `(195,23,120)`), still caught.
  `rubble-fringe-e` (mottled) and `-f` (diagonal streaks) have textured magenta, still caught.
  Background medians per block sheet: bank `(199,47,154)`, bank-b `(205,55,178)`, cause
  `(198,46,154)`, cause-b `(197,53,169)`, deck `(191,17,149)`, rubble `(199,45,183)`, rubble-b
  `(201,58,187)`, roof `(196,43,151)`, roof-b `(190,36,150)`, pass `(193,35,131)`, pass-b
  `(195,23,120)`, heap `(192,34,145)`, heap-b `(193,49,166)`.
- **A sizes** (painting px, for a scale factor): bank 389 / 347, cause 347 / 342, deck 373, rubble
  305 / 315, roof 387 / 396, pass 370 / 348, heap 348 / 359 (first seed / `-b`). To 48 w ≈ ×0.13;
  to 96 w ≈ ×0.27.
- **Engine ground systems** (`apps/web/games/steel-and-dust-2/src/render/tiles/`): classic atlas
  (`tile-cells.js` `CELLS`, `tile-ground.js`; Banteay Srei 20 uses it, `kit-bs-*.png` 128 × 128),
  `blocks`/`caps` world-space tiles (`block-sheet.js`, `block-ground.js`, `block-cap.js`; Ta Prohm
  15 `data/backdrops/ta-prohm.js`, Bokor 18 `data/backdrops/bokor.js`), autotile (Koh Ker 17,
  `autotile/kit-auto-<material>.png` 128 × 176, `auto-ground.js`). `lay-ground.js` picks blocks
  when a stretch has `block`.

## Prompt ideas for the new art

The block sheet that came out best is heap. Starting the weak sheets from it (img2img, as
`fringe_retry.py` did for the fringes) is the surest way to get its mixed stone sizes in another
palette. Denoise ~0.6 keeps the layout and the stone sizes; ~0.75 lets the new words in.

- **bank** (init `bm-tile-heap-blocks`, 0.65): "a rounded block of packed rust-red laterite earth
  rimmed with big rounded laterite lumps of different sizes, a few small lumps set in the earth, a
  low laterite kerb along the top under a lip of wet olive-green grass; the same as a frame, a bar
  and a small block; a long strip of the kerb and grass", bank palette, umber-brown deepest.
- **cause** (init `bm-tile-heap-blocks-b`, 0.6): "big worn edge stones of different lengths round
  a fill of small squared sandstone blocks in staggered courses of different heights, no even grid,
  moss in the joints", cause palette.
- **pass** (init `bm-tile-heap-blocks`, 0.6): same words as cause, damp, passage palette,
  "mid-bright and not white".
- **roof** (init `bm-tile-heap-blocks-b`, 0.7): "big worn capping stones round rows of ridged roof
  stones that overlap like tiles, each row offset", roof palette, warm gold light.
- **deck A crib** (no init): "a solid crib of horizontal honey-gold sawn baulks stacked in
  alternate courses, square baulk ends showing at both sides, rounded worn corners, straight side
  view, no planks standing upright".
- **hoist masts**: see the hoist row above.
- **fringes with roots**: the cause row above; for pass add "a strand of old rope hanging in a loop
  between two corbel stones".
