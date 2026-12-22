# Art pipeline: from a raw painting to a game picture

Read the box lists and verdicts in `art-review.md`, the atlas layout in `engine-terrain.md` section 6 and
the names in `BUILD-SPEC.md` first; this file says how the pixels are made. Paths are from the worktree
root; `GAME` = `apps/web/games/steel-and-dust-2`. All numbers were measured on the real files, 2026-12-21.

## 1. The answer in ten lines

1. **Do not scale the raw painting.** Every Krea painting holds real pixels, 3 to 8 raw pixels wide (table
   in 4). Read it onto those first ("snap"), then key, cut, fold. Snapped, a sheet is only 130 to 520 wide,
   has no blur, and its key is clean (all 195 keyable sheets run; five pink pixels left in the lot).
2. **At its own size the art mostly fits the game already**, one painted pixel to one world pixel (w):
   middle layers, tile blocks, the shell, the leaning trees, hanging roots, lamps.
3. **Too big: halve it** (or any shrink) by _whole colours_, dark lines kept (`shrunk`), never LANCZOS.
4. **Too small: use it as it is or exactly x2.** Never x1.3 or x1.6: that is the mixed pixel size the user rejects.
5. Tiles: cut block A **4 x 4, 5 x 5 or 6 x 6 cells at 1:1**, not 3 x 3 at 48 w. No engine change.
6. One k-means palette a tile kit, 32 colours a layer, 16 a sprite or prop.
7. Python: `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3` only.
8. `scripts/sp_ride_cut.py` and `sp_standins.py` (already in the tree) scale with LANCZOS: fine for stand-ins,
   blurry for final art. Swap their `resized(...)` for `sp_art` (section 6).
9. The keys and helpers named in `prompts.md` (`purekey.py`, `match.py`, `painting_layers.py key`) must not be used (section 3).
10. Skies are the one exception: LANCZOS to 504 x 216 and fold, as every shipped road does.

## 2. Pixel density: what one picture pixel is on the screen

`src/config.js`: view 384 x 216 w, `GROUND_Y` 184, `RENDER_SCALE` 2, so the canvas is 768 x 432. The game draws at
two densities, and every file has one of them:

| Density    | 1 picture px =        | Who                                                                                                                                                                                 |
| ---------- | --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **w**      | 1 w = 2 x 2 canvas px | everything in `assets/backdrops/<road>/`: plates, layers, fronts, kits, `dress/`, `decks/`, ride pictures, `fx/`; breakables and road props in `assets/sprites/lake/` (`density` 1) |
| **s**      | 0.5 w = 1 canvas px   | heroes, raiders (`density` 1), `assets/sprites/platforms/`, `props/`, `props/doors/`, coins and small loot                                                                          |
| in between | `scale / density`     | bosses: `density` 1.5 with `scale` 1.5 is 1:1 on the canvas (`enemy-sprites.js`)                                                                                                    |

- 384 x 216 is the **view**, 504 x 216 the usual **plate**: 21:9 is 1568 x 672 raw, times 0.3214. A plate at
  parallax 0.03 is not wider for any other reason; it may be wider if it must tile.
- Every layer, front and plate file must be exactly **216 tall** (`test/unit/data/zone-scenes.test.js`,
  `backdrops.test.js`), any width. Shipped widths: far 490-900, mid 760, near 900, fronts 1000-2400, shafts 384 x 684 or
  832, fall debris 384 x 300, hole 96 x 64, lift 88-118 x 84-105 (all w).
- Kits: 128 wide, 128 tall, or 144 or 176 if `autotile` (`tile-road-scenes.test.js`).
- Sprites drawn at s need an **even width**, or they land on half a world pixel (`kk_cut.even_width`).
- **The plan's sizes in `s` for covers are wrong for this engine**: covers and all dressing load from
  `dress/` and draw at w. "Mound 80 x 84 s" is a 40 x 42 picture. Same for crates ("40 x 40 s" = 20 x 20 in a
  48 x 30 frame, feet (24, 29), eight frames: four kinds, whole then broken).
- Smallest change for fine (s) covers, if wanted: a `density` on a dressing piece, read in `placeDress`
  (`src/render/tiles/tile-dress.js`) and given as a destination size to `drawImage` in `tile-live.js` and
  `src/render/scene/cover-stir.js`. Only for pieces with `live: true`: still ones are baked into a canvas of 1 px a w
  (`tile-stretches.js`). Not recommended: halved covers match the ground they stand on.

## 3. What missions 15 and 17 to 20 did, and what to keep

| Step                 | Where                                                                                                                          | How                                                                                        | Keep?                                                                                                                     |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- |
| fixed key            | `tools/painting_layers.py key`, `phnom-kulen/scripts/kulen_cut.py` `pure`, `unmixed`; `purekey.py`                             | assumes about #F902F9                                                                      | **No.** On `sp-scaffold` (ground 212,8,97) it keeps 97.8 % of the sheet instead of 20 %; on `raft-b` 24 % instead of 15 % |
| own-ground key       | `koh-ker/scripts/kk_key.py` `keyed(name, box)`                                                                                 | border colour, a plane fitted for its drift, unmixed edge                                  | works; leaves up to 1.7 % pink on crimson grounds                                                                         |
| best raw key         | `banteay-srei-20/scripts/bs_cut.py` `border_keys`, `unkey`, `defringed`, `unpurpled`, `olive_leaves`, `pieces`, `filled_holes` | several border keys, then guards on purple and emerald                                     | **Yes**: `unpurpled` and `olive_leaves` are reused below                                                                  |
| plates               | `kk_layers.py`, `bs_plates.py`                                                                                                 | LANCZOS to 504 x 216, fold 48-64                                                           | skies only                                                                                                                |
| layers, dress, decks | `resized(image, scale)` in every `*_cut.py`                                                                                    | LANCZOS on premultiplied alpha, alpha cut at 128, fold                                     | No: this is the soft look                                                                                                 |
| fold                 | `kulen_cut.fold`, `bs_art.fold`                                                                                                | `FASTOCTREE`                                                                               | **No**: 1.4 to 1.8 times the error of k-means at the same count (section 5)                                               |
| light on black       | `bs_art.black_fx`, `bs_fx.py` `halo`, `pool`, `shaft`, `dithered`                                                              | black clear, else opaque; glows made in code in 6 dithered steps                           | Yes, reuse as they are                                                                                                    |
| smoke, mist          | `bs_layer_kit.veil`, `see_through`, `bs_art.dithered_alpha`                                                                    | cover = brightness, stepped and dithered                                                   | Yes                                                                                                                       |
| haze, rims           | `bs_art.toward(image, colour, share, rows)`, `rimmed`; `bs_layer_kit.faded_ends`, `front`                                      | after the cut, then fold again                                                             | Yes                                                                                                                       |
| doors                | `tools/side_doors.py --own`, table `OWN_PAINTINGS`                                                                             | doorway scaled to 80 s, prints the numbers for `src/data/doors.js`, writes the turned twin | Yes, but its key: see 6                                                                                                   |

**`koh-ker/scripts/kk_blocks.py`** (with `kk_blocks_pieces`, `_cells`, `_fringe`, `_tone`) is the cutter of block sheets
exactly like ours, and the one the plan calls "not written". It squeezes A to 48 x 48 (LANCZOS to 96, then
nearest) and writes the _old_ 128 x 128 atlas. Run on our twelve sheets: forest, ravine, fig, dig can be read (both
seeds); **moat and terrace fail** ("0 bars", "0 squares with a hole"). Its result is not what ships in Koh Ker.

**`koh-ker/scripts/autotile/at_*.py`** made what ships (`GAME/assets/backdrops/koh-ker/autotile/kit-auto-*.png`,
128 x 176). A 1024 x 1024 block painted 5 x 5 stones (earth 3 x 3) is keyed (`at_source`), its joints found (`grid_of`),
folded to 28 colours, and each game pixel takes the colour most of its raw pixels hold (`at_cells.sampled`, a mode).
Even that squeezes about 1.9 painted pixels into one. `at_edges.py` then draws outline, lit left band, shaded right
band, round corners. Reuse for us: `at_pieces.block_parts`, `thin_parts`, `upper_lower`, `at_atlas.atlas` (writes the 8 x 11
layout), `at_tiler.laid` (test maps; set `at_tiler.NOTES` to the folder with your JSON), `at_fills.shuffled_fills`.
Not `at_block` or `at_source`: they want one stone block with grass on it.
`autotile-notes/handoff.md` has the lessons: walk line = first row fully painted; odd stones 1 in 6; no drips in
row 3; nothing may break at the middle row or column of a cell.

**Ta Prohm** (`ta-prohm/scripts/`): `chatgpt_tiles.py` (`Sheet`, `block`, `cap`, `old_kit`, `ground`) rebuilds a wall stone by
stone at exact sizes from boxes of picked stones; `kept_lines`/`fitted` make a face fit by dropping or repeating lines of its
middle, never scaling: the trick to copy for bricks. `chatgpt_props.py` `halved` keeps a 2 x 2 block's darkest pixel if two of
the four are lines: `shrunk` below is the same idea for any ratio. `phnom-kulen/scripts/clear_magenta.py` clears a _true_
magenta before Pixelize, turning its rim to outline (22,44,58): not for our crimson grounds.
These import `get_flattened_data`, so they need Pillow 12.1 or newer.

### Pixelize (`~/Documents/workspace/personal/pixel-ai-engine/pixelize`, v0.6.2, Pillow only)

- CLI: `cd <pixelize>; .venv/bin/pixelize in.png [more.png] --colours 16 [--width N] [--clear-background] [--scale 4] --out DIR`
  writes `<name>-pixel.png`. Default 64 colours. `--palette` takes only classic console palettes, not ours.
- Python: `from pixelize import Colours, Options, pixelize; pixelize(image, Options(width=None, colours=Colours('none', 32))).image`.
  1.7 to 2.7 s a sheet. `.pixel` is the pixel size found, or None.
- Server at `http://127.0.0.1:8791` is up: `GET /api/health`, `/api/options`; `POST /api/pixelize?colours=32&width=auto&background=clear`
  with the picture as the whole body; answers JSON with `png` as a data URL. Good for looking by eye, not needed by scripts.
- How it finds pixels: `repeat.pixel_size(image)` gives (across, down) or None; `cuts.flexible_grid(image, sizes)` gives raw cut lines
  that follow the drift. The module below calls these two and does the rest itself, for three reasons: Pixelize folds
  _before_ you can key, so ground colours eat the palette; `--clear-background` only clears ground that touches
  the border (the ring's hole and the gaps of a scaffold stay pink); it has no way to share a palette between sheets.
- **When it is wrong**: no pixels found in `sp-fig-far`, `sp-sky-moat`, `sp-sky-noon-b` (use `soft`), and a skewed picture where the two
  axes disagree (`tower-fig-b` 128 x 176 for a square painting, `ravine-far`, `forest-fringe-b`). Always check
  width / height against the painting. The fixed sizes are in `PIXEL` below.

### Which Python

| Interpreter                                                       | Pillow | numpy, scipy | Pixelize import                              |
| ----------------------------------------------------------------- | ------ | ------------ | -------------------------------------------- |
| **`~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3`** (3.13) | 13.0   | yes          | **yes**, with its `src` on `sys.path`        |
| `/usr/bin/python3` (3.9)                                          | 11.3   | yes          | no (needs 3.11), and no `get_flattened_data` |
| `<pixelize>/.venv/bin/python` (3.12)                              | 13.0   | **no**       | yes                                          |
| `python3` (Homebrew 3.15)                                         | no     | no           | no                                           |

No pytest in ComfyUI's: script tests are `unittest` (`scripts/test/unit`, `integration`, `regression`, as Koh Ker's). Set
`PYTHONDONTWRITEBYTECODE=1`. Nothing needs installing; `magick` and `montage` are there for contact sheets.

## 4. Six paintings measured

px = raw pixels in one painted pixel. "Plan" = painted pixels squeezed into one drawn pixel by the plan's scale (1.0
is sharp; above 1 loses detail, below 1 is blown up and uneven).

| Painting                            | px   | Its own size                                                             | Asked for                        | Plan     | What to do                                                                                   |
| ----------------------------------- | ---- | ------------------------------------------------------------------------ | -------------------------------- | -------- | -------------------------------------------------------------------------------------------- |
| plate `sp-sky-forest`               | 5.06 | 310 x 133                                                                | 504 x 216 w                      | **0.61** | `soft`: far, pale, nothing to compare it with. (x2 and crop is crisp but every pixel is 2 w) |
| layer `sp-forest-mid`               | 3.88 | 402 x 176; pieces 95x176, 88x145, 92x176, 53x104, 102x174                | trees 160, tower 90, palms 130 w | 0.80     | **1:1.** Lay the five pieces with gaps on 760 w                                              |
| props `sp-hide-forest`              | 5.27 | 78x83, 89x57, 80x61                                                      | 40x42, 65x38, 42x40 w            | 1.9      | `shrunk` to half: 39x42, 44x28, 39x30. The log is too small for a cover: 0.7, 62 x 40        |
| door `sp-door-end`                  | 5.15 | 201 x 152, doorway 54 tall                                               | doorway 80 s                     | **0.67** | `side_doors.py`, soft like all 20 doors                                                      |
| block sheet `sp-tile-forest-blocks` | 5.09 | A 76x82, ring 80x82, bar 81x22, singles 36x38 and 37x22, strips 253 long | A 48 x 48 w                      | 1.6      | **1:1**, A as 5 x 5 cells                                                                    |
| tower `sp-tower-octagon`            | 3.98 | 176 x 240                                                                | 100 x 150 w                      | 1.6      | `shrunk` to 150 tall: clean. `-b` (px 4.6, 167 x 212) is sharper at that size                |

The whole folder: 196 sheets have pixels of their own: px 3 (10), 4 (19), 5 (51), 6 (66), 7 (26), 8 (22), loot 16. So a
21:9 sheet is 200 to 520 painted pixels wide, never the 504 the plan counts on, except where px is about 3.

**Already right at 1:1 w**: `forest-mid`, `forest-near`, `moat-near`, `ravine-near`, `moat-mid`, `fig-mid-r2`, `fig-hang` (33 x 41-74), `tree-fall`
(71 x 113, 114 x 31), the shell in `tower-topple-moat-r2b` box 610,457,1329,690 (**140 x 45**), `lamps` (torches 21 x 43), the forest, moat and
ravine fronts, `dig-props`. **Half**: hides, breakables (43 x 41 to 21 x 20), `pier-topple` (135 x 43; 0.6 gives 84 x 26), raider reference
sheets (120 tall to 60 s). **1:1 s**: loot (16 x 16), `boss-roar` (115 x 108). **About 0.6 to 0.7**: `hoist-r2` (151 x 116), `raft` (159 x 50), `canoe` (133 x 30).

**Too small for their job** (a blown-up, blocky picture if scaled): `shaft-dig*` is 130-149 x 228-271 for 384 x 684, one painted
pixel = 2.8 w right behind the heroes; `dig-back` 305 x 132 and `ravine-back` 297 x 124 for 504 x 216 (1.7 w); `moat-surface` 299 x 51;
`forest-canopy` boughs 41 x 47 for 60-110 w. Shipped shafts have the same fault. Better: lay the shaft and both back walls
from the kits' own fill at 1:1, darkened, with niches, roots, beams and baskets from the snapped paintings set into them
at 1:1; hang more small boughs; tile the 299 w moat strip. Or repaint at px 3 ("fine small pixels"), a pod job.

## 5. Palettes

Mean colour error (RGB distance) after folding a snapped, keyed sheet:

| Sheet         | octree 24 / 48 (missions 14, 17, 20) | Pixelize's merge 24 / 48 | **k-means 16 / 24 / 32 / 48** |
| ------------- | ------------------------------------ | ------------------------ | ----------------------------- |
| hide-forest   | 17.9 / 12.7                          | 11.1 / 8.3               | 12.7 / 10.4 / 8.7 / 7.0       |
| tower-octagon | 19.1 / 15.3                          | 12.7 / 9.6               | 14.4 / 11.7 / 10.5 / 9.0      |
| forest-mid    | 23.1 / 19.2                          | 18.7 / 14.9              | 19.4 / 16.6 / 14.0 / 12.4     |

So `BUILD-SPEC.md`'s 32 for backdrops and 16 for sprites holds up **only with k-means** (`MEDIANCUT, kmeans=4`): 16 by k-means
beats octree at 24. Fold a _piece_, not a sheet of unlike pieces, at 16. Rules:

- One palette a kit: 24 from the block sheet, then dressing, set pieces, fringe and back wall go `onto` it.
- Colour first, palette last: tone, haze, tint, then fold once. Folding twice drifts.
- Shipped files hold 24 to 48 colours, alpha 0 or 255 only; soft alpha is for smoke, fog and light.
- Emerald is the hero's alone: `olive_leaves`. Plum shade is in most brick sheets: `unpurpled`. Both are in `keyed`.

## 6. The pipeline to build

```
concepts/stages/sambor-prei-kuk/scripts/
  sp_art.py       the shared module (exists): snap, key, pieces, palette, fit, shrink, save
  sp_kits.py      six atlases kit-sp-<zone>.png, and block -> strips for `painted: true` kits
  sp_layers.py    plates, far, mid, near, fronts of every zone (or one file a zone, 150 lines each)
  sp_dress.py     dress/: small dressing, covers, lamps, life
  sp_decks.py     decks/ and the topples (shell, pier, tree), standing and baked falling frames
  sp_rides.py     rafts, canoe, hoist, shaft
  sp_fx.py        fx/ on black (bs_art.black_fx, bs_fx.halo and pool)
  sp_raiders.py   the three raiders and the lions, at s
  test/unit/test_sp_art.py ...
```

Order for every picture: `keyed(name, box)` -> `pieces` or the box -> size (1:1, `shrunk`, x2) -> tone and haze ->
`onto(palette_of(...))` -> `save`. Then look at it at x4 on a teal ground and in the game.

### `sp_art.py`, the shared module: written, run on the whole folder, now in `scripts/`

Import it, never copy it (`from sp_art import keyed, pieces, ...`, run from `scripts/` with ComfyUI's Python).

| Function                             | Does                                                                                                                     | Mind                                                                                                                                                                                 |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `painting(name)`                     | the raw RGB picture, name with its `sp-`, round 1 or `-r2`                                                               | read only                                                                                                                                                                            |
| `snapped(name)`                      | (values h x w x 3, raw column cuts, raw row cuts): one colour a painted pixel, the median of the middle half of its cell | raises if no pixels are found (use `soft`) or the shape is more than 5 % skewed (add the size to `PIXEL`, which holds the 14 known ones)                                             |
| `keyed(name, box=None, leaves=True)` | the snapped sheet as RGBA, alpha 0 or 255; `box` in **raw** px as `art-review.md` gives them, the result in painted px   | clears within 60 of the ground's own colour (row by row), within 110 if also pink; holes too. Then edge despill, `unpurpled`, `olive_leaves` (`leaves=False` for things meant green) |
| `pieces(image, join=1, share=0.01)`  | `[(box, picture)]`, rows top to bottom, left to right                                                                    | `join` in painted px; drops parts under `share` of the biggest                                                                                                                       |
| `palette_of(images, colours)`        | k-means palette of all of them together                                                                                  | pass every sheet of a kit at once                                                                                                                                                    |
| `onto(image, palette)`               | nearest colours                                                                                                          | last step but `save`                                                                                                                                                                 |
| `fitted(image, width, height)`       | a texture to an exact size by dropping or repeating middle lines                                                         | up to about 10 %; not for objects                                                                                                                                                    |
| `shrunk(image, width= or height=)`   | smaller by whole colours: a cell takes the colour most of it holds, a dark one (lightness under 60) if dark covers 45 %  | fold first; raises on enlarging; slow above 200 x 200 (seconds)                                                                                                                      |
| `soft(name, size, colours=48)`       | the old LANCZOS plate, RGB                                                                                               | skies, `fig-far`                                                                                                                                                                     |
| `laid(width, items, height=216)`     | `(picture, x, foot row)` on a clear strip                                                                                | a foot past the strip is cut                                                                                                                                                         |
| `save(image, relative, most=48)`     | checks alpha, colour count, pink, then writes under `GAME/assets/`                                                       | pass `most=16` or 24 to hold the budget                                                                                                                                              |

A cover, whole (39 x 42 w, 16 colours):

```python
mound = keyed('sp-hide-forest')
mound = pieces(mound)[0][1]
mound = shrunk(onto(mound, palette_of([mound], 16)), height=42)
save(mound, 'backdrops/sambor-prei-kuk/dress/cover-mound.png', 16)
```

A layer: haze between the cut and the fold (`bs_art.toward(image, colour, share, (from_row, to_row, extra))`):

```python
found = [toward(picture, (228, 212, 164), 0.3) for _, picture in pieces(keyed('sp-forest-mid'))]
palette = palette_of(found, 32)
trees, mound, bamboo, tower, palms = [onto(picture, palette) for picture in found]
layer = laid(760, [(trees, 0, 186), (mound, 150, 186), (bamboo, 330, 186), (tower, 470, 186), (palms, 610, 186)])
save(layer, 'backdrops/sambor-prei-kuk/forest-mid.png', 32)
```

A layer that `fade`s, sinks or shakes must have paint below row 216 or be `hemmed` (`kulen_cut.hemmed(image, rows)`), and nothing
may end on a straight side: `bs_layer_kit.faded_ends`. `kulen_cut.sliced_edges(image)` lists pieces cut by the file's edge:
run it on every layer. For a tiling band `kk_cut.repeat_cut(image, period)` finds the columns that match best.

Light and dust on black: never snapped or keyed. `bs_art.black_fx(name, box, scale, gain, floor)` for flames, embers, splashes (drawn
`lighter`, black clear, the rest opaque); halos, pools and shafts from `bs_fx.halo`, `pool`, `shaft`; drifting dust as
`bs_layer_kit.veil`. Each backdrop folder also needs its own `glow-halo.png` (`zone-scenes-load.js`): Koh Ker copies Tonle Sap's.
Both `bs_` modules read `bs_cut.painting`, which knows only Banteay Srei's folder: set `bs_cut.painting = sp_art.painting` **before**
importing them (they import the name), or pass pictures in.

### Kits at 1:1

Own sizes of A, ring, bar, single (painted px = w), and the grid to cut:

| Sheet        | A              | Cut           | Ring          | Bar            | Single        | Course            |
| ------------ | -------------- | ------------- | ------------- | -------------- | ------------- | ----------------- |
| forest / -b  | 76x82 / 70x73  | 5 x 5 / 4 x 4 | 80x82 / 69x73 | 81x22 / 62x22  | 36x38 / 30x33 | earth             |
| moat / -b    | 65x66 / 74x86  | 4 x 4         | 64x65 / 63x68 | none / 55x27   | 25x28 / 32x34 | 7-8 / 6           |
| ravine / -b  | 60x63 / 74x61  | 4 x 4         | 61x63         | 80x21 / none   | 32x33 / 25x29 | rock              |
| fig / -b     | 77x79 / 77x83  | 5 x 5         | 69x72 / 61x60 | 59x26 / 89x16  | 31x33         | **4 exactly** / 4 |
| dig / -b     | 65x70 / 70x74  | 4 x 4         | 64x66 / 72x74 | 69x17 / 69x19  | 34x34         | earth             |
| terrace / -b | 93x105 / 92x98 | 6 x 6         | 70x76 / 66x70 | 94x23 / 105x19 | 30x33         | 5 / **4 exactly** |

Which gives what no 48 w cut has: 9 to 16 different fills, 2 to 4 tops and undersides, bricks of 4 w courses, a rim
8 to 10 w thick. A course of 4 divides the 16 w cell, so courses run level across every cell with no healing; bricks are
about 9 w long, so trim or repeat a column (`fitted`) to 8 where joints must meet too.

```python
block = keyed('sp-tile-forest-blocks', (45, 30, 436, 449))
strip = keyed('sp-tile-forest-blocks', (45, 603, 1332, 739))      # grass over earth
palette = palette_of([block, strip], 24)
cells = np.asarray(fitted(onto(block, palette), 5 * 16, 5 * 16))  # never `resize`
# lip: the strip's blades above its first row that is 90 % solid go into `lip*` on the cells' last rows, and its next
# 6 rows (kerb and flags: 8) over the first rows of every top; that first solid row is the walk line
```

Then hand the cells on as `at_block` does (a table of rows: the lip row, the n rows, a hang row) to
`at_pieces.block_parts` and `thin_parts`; add `riserL/R = upper_lower(tl or tr, t)`, `halfL/M/R` = the top's first 5 rows over the
underside's last 3, `inner*` = a plain fill or the ring's hole corner; write with `at_atlas.atlas`. The trial did this for four
kits in 45 lines and `kits.png` shows them on a stepped map: rims, round corners, ledges and undersides join.
In the game: `{ name: 'sp-forest', autotile: true, depthShade: 0.16, depthMax: 0.32, shade: 'forest' }`, file `kit-sp-forest.png`,
no `oddStones` unless row 8 is filled. **The autotile atlas already has cells for the single block (`single`) and
all four inside corners (`innerTL` ... `innerBR`)**: the plan's "two cuts have no cell" is about the old atlas.

- `at_tiler`'s square dark steps are the test tool's; the game eases its depth shade.
- The autotile drawer picks a cell by a hash, so painted bricks break their bond at cell sides. The lead's
  `painted: true` strips, sampled by world position, solve that (sheet layout: `src/render/tiles/painted-sheet.js`, being
  written now, 384 wide): give them the same 1:1 art, widened with `fitted` or mirrored copies, never scaled. Without it the
  smallest change is a kit flag read in `autoAtlases` (`stretch-ground.js`) that makes `drawCell` (`auto-ground.js`) use
  `column % 4 + 4 * (course % 2)` as the seed instead of `tileHash`.
- Fringe: snap, take the rows from the band's last solid row down, `onto` the kit's palette. The `hang` cell is 16 tall and
  forest roots hang 38: cut them as `dress` hung with `on: 'hang'`, and keep short tips for row 6.

### Doors

Add to `OWN_PAINTINGS` in `tools/side_doors.py`: `'sambor-prei-kuk': ('sambor-prei-kuk', 'sp-door-end', (425, 421, 480, 696), False, 904)`
(folder, painting, doorway box in raw px, purple lamp, first ground row to clear). Doorway 275 raw = 80 s, scale 0.291,
building about 298 x 232 s with its ground band. `-b`: (400, 417, 441, 684), 275 x 231 s, no band: the cleaner foot. `-tall`: (308, 865, 338, 1059) would be 303 x 390, over `MOST_HEIGHT` 360, so its doorway comes out under 80. The tool's fixed `unmixed` key happened to
work on these three (ground 207,40,123: 0.2 % pink left); run `unpurpled` after, or give it `sp_art.keyed`. Paste the printed numbers into `src/data/doors.js`.

## 7. Traps

- Grounds run from (178..222, 0..98, 93..223): brick red (200,60,40) is only about 75 away from the crimson ones. Never widen
  `NEAR` past 70. `tower-topple-r2` and `-b` change ground colour halfway down: `ground_rows` handles it.
- `hide-forest-r2b` is a whole scene with no ground to key. `fig-far` has keyed sky only.
- Pieces sit 1 to 4 painted px apart: after snapping use `join=0` on block sheets, `join=1` elsewhere. Old code's `join=9` is for raw px.
- The lying log, tarp stack and jars lose their basket weave when halved. If a cover must be read closely, cut it from the
  sheet with the coarser pixel (px 8: `hide-moat-r2`, `hide-cart-b`, `breakables-*`): it shrinks less.
- A turned picture (the leaning shell) must be turned at its own size with nearest and its outline mended, or
  drawn once per baked angle; turning in canvas at w gives broken lines.
- Mirrored pieces flip the light (upper left here). Mirror only what has no strong light side.
- Old scripts write straight into `GAME/assets`; `bs_cut` and friends hold Banteay Srei's folders in constants. Import functions, not `save`.
- Lint does not look at Python, but a commit runs the reviewer: helpers small, tests for `shrunk`, `keyed`, `fitted`, one kit regression.
