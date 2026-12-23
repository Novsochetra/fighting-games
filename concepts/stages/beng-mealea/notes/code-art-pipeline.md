# Beng Mealea: from a raw Krea painting to a game PNG

For the builder of mission slot 24 (files `24-beng-mealea*.js`, art folder `beng-mealea`). Read with
`art-tiles.md` (which ground sheets are usable at all) and `art-backdrops.md` (which takes to pick).
`W` = this worktree, `GAME` = `W/apps/web/games/steel-and-dust-2`, `S` = `W/concepts/stages`.
Everything measured on the real paintings on 2026-12-22. Trial pictures (scratch, may be cleared):
`/private/tmp/claude-501/s/435537941025/scratchpad/understand/` (`blocks-sheet-1.png`,
`blocks-sheet-2.png`, `trial-a.png`, `compare-clear.png`, `doors.png`, `raiders.png`, `cli/look.png`,
`measure.txt`, `guess.txt`, `allpieces.txt`; the scripts that made them: `blocks.py`, `measure.py`,
`pinkcheck.py`, `trial_a.py`, `allpieces.py`).

## 0. The answer in twelve lines

1. Every Beng Mealea painting is on a **drifting crimson-magenta** ground, (182,79,162) to (224,67,221),
   green up to 89. Clear it **by its own border colour** (`pd_art.cleared`, copied below) **before**
   Pixelize. Measured on all 168 magenta sheets: 0 pink and 0 plum pixels left after Pixelize.
2. **Never** `phnom-kulen/scripts/clear_magenta.py`, `purekey.py` or `tools/painting_layers.py key` on
   these: their fixed magenta rule leaves crimson ground (on `bm-roofs-mid` the whole ground became
   speckled outline colour; on `bm-moat-near` Pixelize then found no pixels and gave 128 × 55).
3. Then Pixelize **onto the painting's own pixels** (no `--width`). Krea painted 3 to 8 raw px a pixel
   (most sheets 6 or 8): a 16:9 sheet snaps to 171-280 px wide, a 21:9 to 196-523.
4. If Pixelize prints `no pixels of its own, so made to the width` (it then gives 128 wide), or the
   result is skewed (w/h off the painting's by > 5 %), or far too small, give `--width`. For a 21:9
   layer `--width 504` gives exactly 504 × 216 (the plan's `0.3214`). The user's fix for a too-big
   guess on whole scenes is `--width 330`. List of failures in section 4.
5. Then size by **whole pixels only**: 1:1 if the snapped size is within ~10 % of the target; exactly
   half with lines kept (`chatgpt_props.halved`) at about 0.5; `shrunk` (lines first, never a blend)
   for other shrinks; exactly × 2 nearest if it is half the target. Never LANCZOS, BOX or a
   "smooth then nearest" (the plan's tile recipe): the user saw averaged outlines vanish.
6. Colours (user): **32** for plates and layers (and "new assets" if the tracker ticket says so),
   **16** for sprites, props, covers, breakables, doors, **one shared palette per tile kit** (24-28
   from the block sheet and its `-b`). Fold with **k-means** (`quantize(n, MEDIANCUT, kmeans=4)`),
   not octree, not Pixelize's own fold of a whole sheet of unlike pieces.
7. Tiles: use the **autotile atlas** (128 × 176, `AUTO_CELLS` in `GAME/src/render/tiles/auto-cells.js`,
   Koh Ker's), not the 128 × 128 `CELLS` layout `prompts.md` describes. No engine change.
8. Densities: backdrops, kits, `dress/`, `decks/`, `fx/`, rides, boats, breakables are **w** (1 px =
   1 w); fighters, platforms, `sprites/props/`, doors, loot are **s** (2 px = 1 w). Section 2.
9. Light on black is never keyed or Pixelized for glows: `bs_art.black_fx` (scale, gain, floor) or
   code-made `bs_fx.halo/pool/shaft`. Hard fx (flames, sparks, debris) may be snapped.
10. Interpreter: `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3` (3.13, Pillow 13, numpy, scipy,
    imports Pixelize from its `src`). `~/flux3-env/bin/python` (3.15, Pillow 13, numpy) has **no
    scipy**: fine for `pd_art`-style and `chatgpt_*` scripts, not for Koh Ker's autotile
    (`at_source`), `bs_cut`, `kulen_cut`, `side_doors`, `sp_art`.
11. Doors: `bm-door-end-b` snapped is 211 × 210 (px 4.86), doorway ~37 px tall: **exactly × 2** gives
    a 338 × 292 s door with a 74 s doorway. `bm-door-end` is painted on a green scene, not magenta.
12. Check every output: alpha 0/255 only (but mist and smoke), colour count, no pink, layers exactly
    216 tall, kits 128 wide, s-sprites even width, light from the upper left (never mirror a lit piece).

## 1. Tools

### Pixelize (`~/Documents/workspace/personal/pixel-ai-engine/pixelize`, v0.6.2)

```bash
cd ~/Documents/workspace/personal/pixel-ai-engine/pixelize
.venv/bin/pixelize in.png [more.png ...] --colours 16 [--width N] [--clear-background] [--scale 4] --out DIR
# or: uv run pixelize ...   (same CLI)
# writes DIR/<stem>-pixel.png and prints e.g.
#   hide-field-clear.png: 269x152 pixels, 16 colours, onto its own pixels of about 5.1 -> ...
#   moat-far-clear.png: 128x55 pixels, 32 colours, no pixels of its own, so made to the width -> ...
```

| Option               | What it does (source: `src/pixelize/cli.py`, `convert.py`)                                                                                                           |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| (none)               | finds the painting's own pixel size (`repeat.pixel_size`, 3-48 raw px), cuts on its real steps (`cuts.flexible_grid`), each cell takes the median of its middle half |
| `--width N`          | skips the finder: even cuts, N across, height by aspect. Use when the finder fails or guesses too big                                                                |
| `--colours N`        | 2-256, default 64; fold by merging the two nearest colours (OKLab) again and again; small odd colours survive                                                        |
| `--palette`          | only classic palettes (`pico-8`, `nes`, `game-boy`, ...): **useless for us**                                                                                         |
| `--clear-background` | flood-fills from the border, distance 48: holes (the ring B's hole, gaps between posts) stay pink. Do not rely on it                                                 |
| outline              | **there is no outline option**: outlines are ours (`chatgpt_props.outlined`, `pd_raider_cut.painted`)                                                                |
| `--scale K`          | also writes `-x<K>` to look at                                                                                                                                       |

A transparent input stays transparent (alpha ≥ 128 kept). Python, from the ComfyUI venv:

```python
import sys; sys.path.insert(0, '~/Documents/workspace/personal/pixel-ai-engine/pixelize/src')
from pixelize import Colours, Options, pixelize
result = pixelize(cleared_rgba, Options(width=None, colours=Colours('none', 64)))
result.image   # RGBA at its own pixels; result.pixel = raw px per pixel, or None (then it used width 128!)
from pixelize.repeat import pixel_size        # (across, down) or None
from pixelize.cuts import flexible_grid       # raw cut lines for a given size (sp_art.snapped uses it)
```

HTTP server (up): `GET http://127.0.0.1:8791/api/health`, `GET /api/options`,
`POST /api/pixelize?colours=32&width=auto|<8..4096>&background=clear|none&palette=none` with the PNG
as the whole body; answers `{width, height, pixel, colours, png: 'data:image/png;base64,...'}`. Good
for looking by eye; scripts should call the package.

Why we clear first (the user's rule): Pixelize folds before anything can key, so the ground eats
colours and blends into rims; `--clear-background` misses enclosed ground; it has no shared palette
across sheets.

### How the siblings call it (read-only worktrees)

| Sibling                   | Clear                                                                                                        | Pixelize                                                                                                                       | Then                                                                             |
| ------------------------- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------- |
| Phnom Da `pd_art.py`      | `cleared()` by border colour, before                                                                         | CLI subprocess, `--colours 32` scenery / 16 sprites, `--width` = the game size when given, cache in `~/.cache/phnom-da-pixels` | `pieces`, `graded`, `put`, `save` into `assets/backdrops/phnom-da/`              |
| Sambor `sp_art.py`        | after: keys the **snapped** picture by row-wise ground colour (`ground_rows`, NEAR 60 / 110 if pink)         | only `pixel_size` + `flexible_grid` (median of middle half), `PIXEL` dict of fixed sizes for 15 sheets, raises if skew > 5 %   | `pieces`, `palette_of` (k-means), `onto`, `fitted`, `shrunk`, `save` with checks |
| Preah Khan `pk_native.py` | after: HSV pink near the border median (NEAR 46), then `pk_clean.py` repaints pinkish pixels from neighbours | package, `Colours('none', 256)` (snap only), `WIDTHS` dict for 15 sheets that guessed too big                                  | picks in `build/picks.md`; no cutters written yet                                |

Phnom Da's order (clear, then Pixelize) is the user's rule and measured clean here; use it.

## 2. Densities, sizes and where outputs go

View 384 × 216 w, `GROUND_Y` 184, canvas 768 × 432 (`RENDER_SCALE` 2). Hero 60 s = 30 w tall. One tile
16 w. All under `GAME/assets/`:

| What                                              | Folder / file                                                                                                 | Density               | Size rule                                                                           | Colours     |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | --------------------- | ----------------------------------------------------------------------------------- | ----------- |
| sky / back plate                                  | `backdrops/beng-mealea/back-<zone>.png`                                                                       | w                     | **RGB**, 504 × 216 (`plate` of a 0.03 layer)                                        | 32          |
| far / mid / near / front layers, canopy           | `backdrops/beng-mealea/<zone>-far.png` etc.                                                                   | w                     | exactly **216 tall**, any width; bake long strips (a layer only lays whole copies)  | 32          |
| tile kit (autotile)                               | `backdrops/beng-mealea/kit-bm-<ground>.png`                                                                   | w                     | 128 × 176 (128 × 144 or 128 also pass `tile-road-scenes.test.js`)                   | one per kit |
| back wall textures (`backTextures`)               | `backdrops/beng-mealea/<name>.png`                                                                            | w                     | any; tiles                                                                          | 32          |
| dressing, covers, insets, life on tiles           | `backdrops/beng-mealea/dress/<name>.png`                                                                      | w                     | covers 36 w tall or more hide a hero; plan's "s" sizes for covers are half in w     | 16          |
| decks drawn from a picture                        | `backdrops/beng-mealea/decks/<name>.png`                                                                      | w                     | `walk` row, `sink`                                                                  | 16          |
| light sprites                                     | `backdrops/beng-mealea/fx/<name>.png` + **`glow-halo.png`** in the folder (`zone-scenes-load.js:56` loads it) | w                     | black → clear                                                                       | free (soft) |
| ride pictures (shaft 384 × 684, hoist deck, fall) | `backdrops/beng-mealea/`                                                                                      | w                     | Koh Ker `hoist-deck.png` 100 × 88                                                   | 32          |
| breakables                                        | `sprites/lake/bm-breakables.png` + entry in `src/data/road-prop-sprites.js`                                   | w                     | 8 frames of **48 × 30** (4 kinds whole, then broken), anchor (24, 29)               | 16          |
| boats (raft, dugout)                              | `sprites/boats/` + `src/data/boats.js`                                                                        | w                     | like `ferry.png`                                                                    | 16          |
| platforms                                         | `sprites/platforms/<name>.png`                                                                                | s                     | **160 wide** (80 w), 40-97 tall                                                     | 16          |
| props, door-like set pieces                       | `sprites/props/<name>.png`                                                                                    | s                     | even width                                                                          | 16          |
| end door + its turned twin                        | `sprites/props/doors/beng-mealea.png`, `beng-mealea-out.png` + `src/data/doors.js`                            | s                     | doorway **80 s** tall (`side_doors.DOOR_HEIGHT`), at most 360 tall (`MOST_HEIGHT`)  | 16          |
| raiders                                           | `sprites/enemies/<id>.png`, then `tools/pack_enemy_sheets.py`                                                 | s                     | frames **128 × 80**, feet (64, 76); rows `idle 4, walk 8, attack 9/k, hurt 4, ko 9` | 16          |
| boss                                              | `sprites/enemies/<id>.png`                                                                                    | s (or `density: 1.5`) | `BIG_BOSS` 256 × 160, feet (128, 156) (the plan's frame)                            | 16-48       |
| loot                                              | `sprites/loot/`                                                                                               | s                     | 16 × 16; the game has only coin/gem/apple/chest/sparkle: no slot for mission loot   | 16          |

Shipped references (measured): `kit-bs-*` 48-73 colours, plates 56-64, layers 30-48, `dress/` 24-34,
doors 40-79 (`koh-ker.png` 344 × 360, `bokor.png` 344 × 300, `koh-rong.png` 240 × 213, `banteay-srei.png`
324 × 270), platforms 8-32. The user's 32/16 rule is tighter than what shipped; follow the rule.

Engine facts the art must meet (from the sibling reports, checked in code):

- No mission card and no summary picture exist at runtime: `bm-card`, `bm-card-boss` have no slot.
- Nothing tints a door in code: a door in the blue hour is a second PNG (Bokor `bokor-out-dusk.png`,
  Koh Rong `koh-rong-out-dawn.png`) plus one line in `doors.js`.
- A kit's shade colour is named in the theme: `src/art/painted-themes/beng-mealea.js`
  `ground.kitShades: { bank: '#…', cause: '#…', ... }` (hex only allowed in `src/art/`), and the kit
  says `shade: 'cause'`.
- Every listed PNG loads before the mission starts; a missing file is silently not drawn.

## 3. One shared module: `S/beng-mealea/scripts/bm_art.py`

Write it once, import it from every cutter, run from `S/beng-mealea/scripts/` with the ComfyUI
python. Every function is copied (not imported) from a sibling, since their worktrees are
uncommitted and move. Sources:

| Function                                                                                        | Copy from                                                                                                                                        | Change                                                                                   |
| ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------- |
| `raw_path(name)`, `painting(name)`                                                              | `vigilant-bardeen-a18cf5/.../phnom-da/scripts/pd_art.py`                                                                                         | prefix `bm-`, folders `beng-mealea` and `round-2/beng-mealea` (`-r2`, `-r2b` live there) |
| `backdrop_colour(rgb)`, `cleared(picture)`                                                      | same file, verbatim                                                                                                                              | none                                                                                     |
| `snapped(name, width=None, colours=64)`                                                         | new: `cleared` then `pixelize(...)`; raise if `result.pixel is None and width is None`, or if `abs((w/h)/(W/H) - 1) > 0.05` (Sambor's skew test) | keep a `WIDTHS` dict (section 4)                                                         |
| `pieces(image, join=1, share=0.01)`                                                             | `dreamy-khayyam-9f7b41/.../sambor-prei-kuk/scripts/sp_art.py` (scipy) or `pd_art.pieces` (numpy only)                                            | `join=0` on block sheets (pieces 1-4 px apart)                                           |
| `palette_of(images, colours)`, `onto(image, palette)`                                           | `sp_art.py`                                                                                                                                      | none                                                                                     |
| `fitted(image, w, h)`, `kept_lines`                                                             | `sp_art.py` (grows too) or `S/ta-prohm/scripts/chatgpt_tiles.py` (shrinks only)                                                                  | textures only, never objects; up to ~10 %                                                |
| `shrunk(image, width=None, height=None)`                                                        | `sp_art.py`: each pixel takes the colour most of its share holds, a dark one (lightness < 60) if dark covers 45 %                                | fold first; raises on enlarging                                                          |
| `halved(piece)`, `outlined(piece, outline)`, `columns_of`, `framed`, `lightness`                | `S/ta-prohm/scripts/chatgpt_props.py` (import it as is: it only needs Pillow ≥ 12.1)                                                             | none                                                                                     |
| `even_width(image)`, `repeat_cut(image, period)`, `faded_ends`                                  | `S/koh-ker/scripts/kk_cut.py`                                                                                                                    | none                                                                                     |
| `sliced_edges(image)`, `hemmed(image, rows)`                                                    | `S/phnom-kulen/scripts/kulen_cut.py`                                                                                                             | none                                                                                     |
| `toward(image, colour, share, rows)`, `rimmed`, `shadowed`, `dithered_alpha`, `laid`, `contact` | `S/banteay-srei-20/scripts/bs_art.py`                                                                                                            | its `AIR` table is Banteay Srei's                                                        |
| `unpurpled(values)`, `olive_leaves(values)`, `defringed`, `filled_holes`                        | `S/banteay-srei-20/scripts/bs_cut.py`                                                                                                            | none                                                                                     |
| `black_fx(name, box, scale, gain, floor)`                                                       | `bs_art.py`                                                                                                                                      | its `painting` reads Banteay Srei's folder: pass our `painting`                          |
| `halo`, `pool`, `shaft`, `dithered`, `light`                                                    | `S/banteay-srei-20/scripts/bs_fx.py`                                                                                                             | colours                                                                                  |
| `save(image, relative, most)`                                                                   | `sp_art.py` (checks alpha 0/255, colour count, pink)                                                                                             | `GAME/'backdrops/beng-mealea'` or `sprites/...`                                          |
| `sheet(pictures, out)` (contact sheet)                                                          | `pd_art.py`                                                                                                                                      | none                                                                                     |

The two that matter most, verbatim from `pd_art.py`:

```python
def backdrop_colour(rgb):
    edges = [rgb[:6], rgb[-6:], rgb[:, :6], rgb[:, -6:]]
    border = np.concatenate([edge.reshape(-1, 3) for edge in edges]).astype(int)
    red, green, blue = border.T
    pink = border[(red > green + 60) & (blue > green + 30)]

    return np.median(pink if len(pink) > 400 else border, axis=0)


def cleared(picture):
    """Clear before Pixelize, or the backdrop eats colours and leaves a purple rim."""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    away = np.abs(rgb - backdrop_colour(rgb)).sum(-1)
    clear = (away < 90) | ((red > green + 60) & (blue > green + 45))

    out = np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8)
    rim = ~clear & (red > green + 14) & (blue > green + 22)
    dark = np.minimum(np.minimum(red, green), blue)
    out[rim] = np.dstack([dark, dark, np.minimum(dark + 10, 255), np.full_like(dark, 255)])[rim]
    out[clear] = 0

    return Image.fromarray(out)
```

It also works on sheets whose border is half paint (`bm-tile-hoist-frame` 11 % pink border,
`bm-pontoon`, `bm-naga-rail-b`, `bm-pass-front`, `bm-field-far`, `bm-tile-rubble-fringe-c`: 0 pinkish
pixels left). After it, run `unpurpled` and (for anything not meant to be leaf-green)
`olive_leaves` on the result, then look at the pale things (lotus, egret, her face) at × 4.

Order for every picture: `painting` → `cleared` → Pixelize (own pixels, 64 colours, or `--width`) →
`pieces` → size (1:1, `halved`, `shrunk`, × 2) → tone, haze, rim → **one** fold (`palette_of` +
`onto`) → outline if needed → `even_width` for s → `save`. Fold once, last: folding twice drifts.

## 4. The paintings measured

Folders: `~/ComfyUI-Shared/output/beng-mealea/bm-<name>_00001_.png` (157) and
`~/ComfyUI-Shared/output/round-2/beng-mealea/bm-<name>-r2[b]_00001_.png` (60). Sizes: 16:9 = 1368 × 768,
21:9 = 1568 × 672, 1:1 = 1024², 9:16 = 768 × 1368. Ground colour and px per sheet:
`.../scratchpad/understand/measure.txt`; snapped size and piece sizes of every non-tile sheet:
`allpieces.txt`.

**Pixelize fails on these** (after `cleared`), so give `--width` or pick the other take:

| Painting                     | What Pixelize gives              | Do                                                                                   |
| ---------------------------- | -------------------------------- | ------------------------------------------------------------------------------------ |
| `bm-moat-far`                | none → 128 × 55                  | `--width 504` (painterly, no grid of its own; 504 × 216 looks clean: `cli/look.png`) |
| `bm-field-far`               | none → 128 × 55                  | `--width 504`                                                                        |
| `bm-roofs-far`               | none → 128 × 55                  | `--width 504`                                                                        |
| `bm-field-near`              | none → 128 × 55                  | use `bm-field-near-r2b` (snaps 518 × 221 at px 3.0), or `--width 504`                |
| `bm-moat-mid`                | px 33.9 → 46 × 20                | `--width 504` (quarters find px 5-7: no single grid)                                 |
| `bm-sky-roofs`               | px 11.9 → 132 × 57               | `--width 504`, or LANCZOS plate (section 5.2)                                        |
| `bm-sky-heap-b`              | 194 × 57, skewed                 | use `bm-sky-heap` (523 × 225 at px 3.0: crop to 504 × 216, 1:1)                      |
| `bm-library-b`               | 51 × 254, skewed                 | use `bm-library` (275 × 245 at px 4.1)                                               |
| `bm-moat-surface`            | 216 × 137, skewed (px 7.3 × 4.9) | `--width 504` then crop the 60 w band                                                |
| `bm-dugout-r2b`              | 272 × 254, skewed                | use `bm-dugout` (236 × 130) or `-r2` (470 × 258 at px 2.9)                           |
| `bm-fx-dust`, `bm-card-boss` | none                             | fx: `black_fx` with a scale; card: no slot                                           |
| `bm-boss-b`                  | px 16 → 64 × 64                  | `--width 128` (or use `bm-boss`, 128 × 128 at px 8)                                  |
| `bm-fall-vault-r2b`          | px 29 → 48 × 25                  | use `bm-fall-vault` (361 × 195) or `-r2` (456 × 257)                                 |
| `bm-loot`                    | px 15.9 → 86 × 48                | right: loot was painted in 16 px cells; pieces 15-19 px = 16 × 16 s at 1:1           |
| `bm-door-end`                | not on magenta (green scene)     | use `bm-door-end-b`                                                                  |

Rule for later failures: the CLI's "no pixels of its own" line, a size of 128 wide, a guess ≥ 10 for
a non-loot sheet, or w/h off by > 5 % all mean "give `--width`". Keep them in `WIDTHS` in `bm_art.py`.

## 5. Recipes

### 5.1 Tile block sheet → kit atlas (`kit-bm-<ground>.png`)

**Read `art-tiles.md` first**: it judges bank, cause, roof and pass as needing new paintings (cause
and pass are an even stone grid that tiles as graph paper), deck's A as wrong, rubble and heap as
usable. The cutter below is the same whatever the input.

Snapped block sheets (Pixelize own pixels after `cleared`; `blocks-sheet-1.png`, `-2.png`):

| Sheet (first / `-b`) | px   | Snapped   | A (block) | B (ring) | C (bar) | D (small) | E / F strips (w × h) | Stone pitch in A |
| -------------------- | ---- | --------- | --------- | -------- | ------- | --------- | -------------------- | ---------------- |
| bank                 | 5.75 | 225 × 146 | 65 × 73   | 64 × 75  | 81 × 19 | 22 × 25   | 202 × 21 (E only)    | no stones (dirt) |
| bank-b               | 5.92 | 231 × 130 | 58 × 62   | 61 × 62  | 86 × 21 | 31 × 29   | 218 × 18             | no stones        |
| cause                | 6.25 | 218 × 124 | 55 × 57   | 56 × 57  | 76 × 14 | 14 × 16   | 206 × 15, 206 × 13   | **7 × 7** exact  |
| cause-b              | 6.59 | 207 × 117 | 51 × 56   | 55 × 56  | 80 × 17 | 17 × 19   | 198 × 18, 198 × 19   | 5-6              |
| deck                 | 6.26 | 216 × 125 | 58 × 61   | 69 × 74  | 70 × 26 | 18 × 18   | 212 × 12, 212 × 12   | planks 8 across  |
| deck-b               | 6.57 | 209 × 116 | 51 × 58   | 57 × 58  | 85 × 15 | 11 × 11   | 209 × 17, 209 × 15   | cut by the edge  |
| rubble               | 5.26 | 256 × 150 | 55 × 59   | 57 × 59  | 94 × 23 | 26 × 26   | 226 × 17, 226 × 23   | irregular        |
| rubble-b             | 6.89 | 199 × 111 | 45 × 50   | 51 × 50  | 74 × 21 | 23 × 22   | 186 × 16, 186 × 18   | irregular        |
| roof                 | 5.90 | 232 × 130 | 65 × 68   | 68 × 68  | 71 × 18 | 26 × 25   | 219 × 24, 219 × 18   | 6 across         |
| roof-b               | 5.12 | 266 × 151 | 76 × 80   | 78 × 80  | 83 × 22 | 29 × 31   | 252 × 26, 252 × 17   | brick            |
| pass                 | 6.10 | 224 × 126 | 61 × 63   | 60 × 63  | 70 × 20 | 22 × 23   | 211 × 11, 211 × 13   | 6 (tiny bricks)  |
| pass-b               | 6.01 | 228 × 127 | 57 × 60   | 60 × 60  | 90 × 16 | 22 × 23   | 221 × 14, 221 × 17   | 18-19            |
| heap                 | 5.62 | 247 × 133 | 63 × 65   | 66 × 65  | 83 × 21 | 28 × 27   | 218 × 24 (E only)    | big tumbled      |
| heap-b               | 5.97 | 228 × 130 | 60 × 62   | 61 × 62  | 70 × 25 | 29 × 28   | 213 × 22             | big tumbled      |

So A is 45-76 snapped px for a 48 w target: a 3 × 3 cut squeezes 1.0-1.6 painted pixels into one.

**Steps** (ComfyUI python; new script `S/beng-mealea/scripts/bm_kits.py`, one `KITS` entry a ground):

1. `snapped('bm-tile-<g>-blocks')` and `snapped('bm-tile-<g>-blocks-b')`, 64 colours (snap only).
2. Find the pieces by shape, not place: `pieces(image, join=0)`, then `kk_blocks_pieces.by_shape`
   (squares 0.7-1.4, bars 2.2-4.5, strips ≥ 4.5) and `has_hole` (copy both from
   `S/koh-ker/scripts/kk_blocks_pieces.py`). The two biggest squares are A and B (B has the hole), the
   bar C, the next square D, the strips E (upper, thinner) and F. Bank and heap have no F; on cause,
   cause-b, pass-b, deck-b the bar is wider than 4.5: take the shortest strip as C, as
   `sorted_pieces` does.
3. One palette for the kit: `palette_of([A, B, C, D, E, F, A_b, B_b, ...], 24..28)` (k-means), and
   `onto` every piece. Nothing in the kit is folded again (the user: "tiles keep the cutter's shared
   palette per kit"). Fringe paintings (`bm-tile-<g>-fringe*`) and dressing go `onto` this palette too.
4. Cut A **3 × 3 to 48 × 48 by mode**, as Koh Ker's cutter does: index A on the palette and give each
   game pixel the colour most of its span holds (`S/koh-ker/scripts/autotile/at_cells.py`
   `sampled(index, box, 0.5, (16, 16))` per third; never a blend). `trial-a.png` (columns: snapped A,
   mode 48, `fitted` 48, `fitted` 64) shows mode keeps joints regular; `fitted` (dropping or
   repeating middle lines) leaves a seam through the middle stones.
   The corners give `tl tr bl br`, the edge middles `t l r b`, the centre `c`.
5. Fills that join: a cell beside itself must close its stones. Either (Koh Ker) cut fills on the
   stone joints so each 16 w cell holds whole stones (`at_source.grid_of(values, box, columns, rows)`
   finds the joints; with cause's exact 7 px pitch, 2 stones = 14 px → mode to 16), or pick the 16 ×
   16 window whose wrapped seams cost least (`kk_blocks_cells.tiling_window(image, box, axes)`). More
   fills: B's straight runs, `-b`'s centre, `at_fills.shuffled_fills(parts, 8)` (quarters of inner
   cells). Odd stones (stains, cracks) go to row 8 `c2` only, with `oddStones: true`; row 3 stays plain.
6. B (the ring) 4 × 4 (64 w; cut 3 × 3 per side run if it came 80): extra `t l r b`, and the inner
   corners `innerTL..BR` from the cells diagonal to the hole (the engine pastes only their **8 × 8
   corner quarter**); or Koh Ker's way, plain fills with a fillet (`at_edged.inner_filleted`).
7. C (bar) → 48 × 16: `capL capM capR`; its upper 8 rows → `halfL halfM halfR halfOne` (rows 8-15
   clear). D (16 × 16) → `single`, or `at_pieces.thin_parts` makes `single colT colM colB capL/M/R`
   from halves of the block's own cells.
8. E → lips: the strip's rows above its first ≥ 85-90 % solid row are the blades (`lipL lip lipR
lipOne`, standing on the cell's last rows, drawn in the open cell above a top); its next 5-7 rows
   are laid over row 0 of every top piece (`kk_blocks_cells.lip_over`, `LIP_ROWS = 7`). **Row 0 of
   every top piece must be solid paint**: it is the walk line.
9. F → `hang` × 8 (16 tall at most; `art-tiles.md` names the good ones: `rubble-fringe-h`,
   `pass-fringe-f`, round 2's `pass-fringe-r2`); longer roots become `dress` hung with `on: 'hang'`.
10. Risers: `riserL/R` = rows 0-7 of `tl`/`tr` over rows 8-15 of `t` (`at_pieces.upper_lower`); its
    rounded corner must end by row 7.
11. Write: `at_atlas.save(parts, GAME/'assets/backdrops/beng-mealea/kit-bm-<g>.png', note, NOTES)`
    (`LAYOUT` is exactly `AUTO_CELLS`; it also writes `<stem>.json` into `NOTES`). Preview with
    `at_tiler.laid(grid, kit_path)` after `import at_tiler; at_tiler.NOTES = <our notes dir>` (it reads
    `NOTES/<stem>.json`), and `at_steps.stepped` for 8 px risers. Both imports are free of Koh Ker paths
    except `at_source.NOTES` (constant only).
12. In the game: `{ name: 'bm-cause', autotile: true, depthShade: 0.16, depthMax: 0.32, shade: 'cause' }`
    in `src/data/backdrops/beng-mealea.js`, file `kit-bm-cause.png` (default `kit-${name}`).

Size choice (the open question, see `art-tiles.md` "The scale problem"): at 48 w the stones are 5-9 w
and a repeated 16 w fill shows a grid; at 96 w they read as stones, but 96 from a 55-65 px snapped A is
an enlargement (× 1.5-1.75: the uneven pixel size the user rejects) and exactly × 2 gives 2 w pixels
beside 1 w ones (Koh Rong quality round 1 row 19 flagged "pixels about twice the size of the punt's and the
hero's"). Without new paintings, 48 w by mode is the only clean cut; the real fix is a repaint with
stones of about one block.

Boardwalk (`deck`): A is planks, not a crib (`art-tiles.md`). Cut B (the trestle bay): its deck → `t`
and caps, its posts → `l`/`r`, its sill → `b`; `c` and `c2` left clear only if you accept air in the
autotile fill (decks on posts are better as `decks` pictures over the rubble kit). Old grey boards
are only `bm-deck-break`.

Strict masonry alternative (the Passages' coursed walls): Ta Prohm's block kit
(`S/ta-prohm/scripts/chatgpt_tiles.py`: `Sheet`, `block`, `cap`, `old_kit`, `ground`; kit flags
`blocks: true, caps: true`) lays one seamless world-space `block-<name>.png` so bonds never break at
cell sides. Every course must start on an 8 px mortar row and every joint on a multiple of 8 column.
`kept_lines`/`fitted` there resize a stone face by dropping or repeating middle lines.

Lessons from `S/koh-ker/autotile-notes/handoff.md` (the user-preferred kits):

- one stone per cell, its joint on the cell's **last column and last row**, so two cells meet in
  exactly one joint; nothing may break at the 8 px midline (the engine draws upper and lower halves of
  two pieces on half steps, and inner corners as 8 × 8 quarters);
- walk line = first fully painted row; no loose blade tips in row 0;
- odd stones 1 in 6 (the engine lays row 8 `c2` one fill in six when the kit says `oddStones`; the
  first try, 1 in 3, read as repeats); no drip, stain or glint in row 3; `l`/`r`: one plain variant;
- no depth darkening baked in (the engine eases it); light from the upper left (never mirror a cell);
- a faint side outline makes a kit read soft (earth needed a solid outline at half its darkest, then
  lit ×1.5/×1.26 bands left, shade ×0.5/×0.7 right);
- separate kerb, nose and pier dressing clashed with clean joints and went; small dress gets
  `sink: 3` and is drawn after the lips;
- alpha 0 or 255 only; `hang` ≤ 16 tall.

### 5.2 Backdrop plate (sky, back wall: no key)

Measured: `bm-sky-moat` px 4.9 → 317 × 136; `bm-sky-heap` px 3.0 → 523 × 225; `bm-sky-roofs` and
`bm-sky-heap-b` fail (4); `bm-field-back` px 4.0 → 394 × 170; `bm-pass-back` px 3.0 → 528 × 225;
`bm-pass-back-b` px 2.2 → 707 × 304; `bm-shaft-heap` 152 × 267, `-b` 154 × 272 (for a 384 × 684 shaft:
too small, × 2.5); `bm-fall-vault` 361 × 195, `-r2` 456 × 257 (for 384 × 216).

```bash
P=~/Documents/workspace/personal/pixel-ai-engine/pixelize/.venv/bin/pixelize
# near 504 × 216 already: own pixels, then crop rows (sky-heap, pass-back)
$P ~/ComfyUI-Shared/output/beng-mealea/bm-sky-heap_00001_.png --colours 32 --out /tmp/x   # 523x225 -> crop 504x216
# far too small, or no grid: exact width; a 21:9 at --width 504 is exactly 504 x 216
$P ~/ComfyUI-Shared/output/beng-mealea/bm-sky-roofs_00001_.png --colours 32 --width 504 --out /tmp/x
```

Save as **RGB** (plates have no alpha), 504 × 216, 32 colours (k-means on the cropped plate if you
crop after folding: fold once, after the crop). For a sky whose own grid is clearly coarser than
1.5 w (sky-moat px 4.9 → 317 wide), `--width 504` repeats painted pixels unevenly (1 or 2 w); on a
0.03 plate that is the accepted exception, and every shipped road did skies as LANCZOS to 504 × 216
then a fold (`tools/painting_layers.py plate`, `kk_layers.plate`): if `--width` shows banding, do
that and fold to 32 with k-means. Back walls that tile (`bm-pass-back` at 0.6 over a 3-screen zone)
must be baked long (Preah Khan: ≥ 900 w at 0.6, a layer lays only whole copies): join ends with
`kk_cut.repeat_cut` / `painting_layers.py tile` (column matching only; it re-quantizes with
MEDIANCUT, so fold again yourself).

### 5.3 Layer strip from a painting (far / mid / near / front / canopy)

```python
far = snapped('bm-moat-far', width=504, colours=64)              # 504 x 216, its paint where it was painted
far = toward(far, HAZE['moat'], 0.4)                             # bs_art.toward, the plan's haze '#c8d8b8'
mid_pieces = [p for _, p in pieces(snapped('bm-roofs-mid'), join=1)]   # 523x224: trees, gallery, tower, lookout at 1:1
layer = laid(760, [(gallery, 0, 186), (stump, 190, 186), ...])  # sp_art.laid / bs_art.laid: feet on a row
palette = palette_of([layer], 32); layer = onto(layer, palette)
assert layer.height == 216; print(sliced_edges(layer))           # nothing cut by the file's edge
save(layer, 'backdrops/beng-mealea/roofs-mid.png', 32)
```

Sizes measured (snapped → plan): `bm-moat-near` 522 × 225 px 3.0 and `bm-roofs-mid` 523 × 224 and
`bm-heap-skyline` 523 × 224 are the plan's 0.3214 already (1:1). `bm-field-mid` 399 × 173 and
`bm-roofs-near` 397 × 173 (px 3.9) and `bm-pass-near` 342 × 142 come out 0.7-0.8 of the plan's sizes:
use them 1:1 (they fit their jobs, Sambor's finding) and place with gaps. Fronts are coarse:
`bm-moat-front` 221 × 96 (px 7.1), `bm-field-front` 224 × 96, `bm-pass-front` 223 × 94, `bm-roofs-front`
196 × 84 (px 8), `bm-field-canopy` 196 × 84, `bm-heap-front` 247 × 107: their pieces are half the plan's
→ exactly × 2 nearest (2 w pixels on a 1.2-1.3 foreground silhouette), or `--width 504` (uneven).
Mind: fronts stay below row 150 or above row 60; a layer that fades, sinks or shakes needs paint below
216 or `hemmed`; no straight cut ends (`faded_ends`); nearest layers darker and richer, far ones paler.

### 5.4 Prop sprite on magenta (dress, covers, breakables, platforms, decks, set pieces, life)

```bash
# what Phnom Da does, per sheet (scripted in bm_art.snapped):
~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 -c "from bm_art import *; cleared(painting('hide-field')).save('/tmp/x/hide-field-clear.png')"
.venv/bin/pixelize /tmp/x/hide-field-clear.png --colours 16 --out /tmp/x   # 269x152, onto its own pixels of 5.1
```

Better in code: snap at 64, cut `pieces`, size each, then fold **each piece (or each set that must
match) to 16** with k-means: a whole sheet of unlike things at 16 starves the small ones.

```python
from chatgpt_props import halved, outlined, framed, lightness       # S/ta-prohm/scripts on sys.path
sheet = snapped('hide-field')                                        # 269 x 152, px 5.07
planks, gable, cart, sacks = [p for _, p in pieces(sheet)]           # 65x129, 51x99, 60x85, 65x57 (sort by x!)
cover = halved(cart)                                                 # 30 x 43 w: the plan's 96 x 80 "s" = 48 x 40 w
cover = onto(cover, palette_of([cover], 16))
cover = outlined(cover, OUTLINE)                                     # a dark blue-green, never black (no black areas)
save(cover, 'backdrops/beng-mealea/dress/cover-cart.png', 16)
```

When to halve, shrink or keep (snapped piece → target):

| Sheet                                 | Snapped pieces                                    | Target                                          | Do                                                                                                         |
| ------------------------------------- | ------------------------------------------------- | ----------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `bm-hide-*` (covers, w)               | 46-99 wide, 51-129 tall (px 4-5.5)                | plan "s" ÷ 2: 40-52 × 36-40 w                   | `halved` (lines kept), outline                                                                             |
| `bm-breakables-*` (w, 48 × 30 frames) | crates 53-79 × 41-45, jars 28-35 × 39-56 (px 6-8) | fit 48 × 30, feet on row 29                     | `halved`; `framed` (`chatgpt_props.FRAME`)                                                                 |
| `bm-tile-*-dress`, `bm-dress-*` (w)   | 18-68 × 11-73 (px 5-8)                            | 8-40 w                                          | `halved` or `shrunk`; 1:1 for the small ones                                                               |
| `bm-lamps` (w)                        | 24-41 × 35-56                                     | pole lamp 8 × 48, cluster 16 × 12, gong 18 × 24 | `shrunk` per piece, then re-light flames (`chatgpt_wall_lights.relit`: an outline puts a 2-3 px flame out) |
| `bm-platforms` / `-r2` (s, 160 wide)  | 102 × 37-51 / 241-248 × 30                        | 160 × 40-60 s                                   | `-r2`: `shrunk(width=160)`; or `fitted` the deck to 80 then × 2 (1 w pixels like the world)                |
| `bm-deck-break` (3 states)            | 65 × 23, 66 × 20, stubs 9 × 17                    | 128 × 60 s = 64 × 30 w each                     | 1:1 at w (or × 2 at s); same top row in all three                                                          |
| `bm-roof-break`                       | 93-97 × 22-26                                     | 80 × 32 w                                       | `shrunk` to 80 wide, or keep 94 w                                                                          |
| `bm-roof-weak`                        | 56-57 × 17                                        | 72 × 16 w                                       | 1:1 + `fitted` width (texture)                                                                             |
| `bm-timber-prop`                      | 20 × 90, block 20 × 20                            | prop 10 × 73 w, block 28 × 24                   | `halved`, then lengthen the shaft with `fitted` (repeat middle rows)                                       |
| `bm-falling-blocks` (px 8)            | 39-79 × 31-41                                     | 14 w half width                                 | `halved`                                                                                                   |
| `bm-thorn-fence`                      | 71 × 71, 41 × 116, 77 × 21                        | 16 × 40 w whole                                 | `shrunk`                                                                                                   |
| `bm-barricade-break`                  | 56-64 × 30-44                                     | 48 × 28 w                                       | `shrunk` (~0.75)                                                                                           |
| `bm-raft` / `-b` (boat, w)            | 184 × 108 / 190 × 103                             | deck 144 w                                      | 1:1, or `shrunk` to 144-150 wide                                                                           |
| `bm-hoist` (w)                        | 118 × 108                                         | deck 100 w, beam 84 up                          | 1:1 (Koh Ker's `hoist-deck.png` is 100 × 88)                                                               |
| `bm-ferry-stages`                     | 125 × 136, 148 × 148 (px 4.0)                     | 120 × 75 w                                      | 1:1 (crop the stage to the walk line)                                                                      |
| `bm-library`                          | 275 × 245 (px 4.1)                                | 150 × 95 w                                      | `shrunk` ~0.55 or × 1 as a 0.45 layer piece                                                                |
| `bm-fig-astride`                      | 135 × 123                                         | 100 × 140 w, trunk runs off screen              | 1:1                                                                                                        |
| `bm-trunk-bridge`                     | 109 × 87, 53 × 35                                 | 80 × 20 w                                       | 1:1 crop                                                                                                   |
| `bm-life-*` (w)                       | dove 46-58 × 33-60, butterflies 22-32, bats 23-43 | dove 12-18 w, butterflies 4-8 s                 | `shrunk` ×0.25-0.3 loses detail: expect to tidy by hand                                                    |
| `bm-loot` (s)                         | 15-19 × 12-18 (px 16)                             | 16 × 16 s                                       | 1:1, tidy by hand                                                                                          |

`halved` (`chatgpt_props.py`): each 2 × 2 block takes its darkest pixel if two or more of the four are
lines (lightness < 60), else its most common colour; then `outlined(piece, darkest)` lays a 1 px
outline on every pixel touching clear. `shrunk` (`sp_art.py`) does the same for any ratio ≤ 1 with
45 % dark share. `chatgpt_props.columns_of` splits a sheet into column spans (only works when the
pieces stand in one row with clear columns between; else `pieces`). `framed` centres a piece on the
frame's bottom and raises if it does not fit.

### 5.5 FX on black

Never cleared and never keyed. Two kinds:

- **Glows, mist, shafts, dapple** (soft light, drawn `lighter`): `bs_art.black_fx(name, box, scale,
gain, floor)`: LANCZOS to `scale`, ×`gain`, every pixel brighter than `floor` opaque at its own
  colour, black clear, trimmed. Plan scales: mist 0.3214, shafts 0.28, dapple 0.25, `bm-fx-light`
  0.28. Soft alpha (smoke, mist) is allowed; shipped `fx/` hold 100-1400 colours. Halos and pools are
  better made in code: `bs_fx.halo(size, colour, peak, power)`, `pool(w, h, colour, peak)`,
  `shaft(w, h, lean, colour, peak)` (6 dithered levels, round: the Bokor and Koh Rong reviews flagged
  square and boxed halos). Each backdrop folder needs its own `glow-halo.png`.
- **Hard fx** (flames, sparks, debris, fireflies, drips, the Ap's moves): snap with Pixelize (no
  clear) and cut by brightness: `alpha = max(r, g, b) > floor`. Measured: `bm-fx-flame` px 9.9 →
  157 × 70 (8 cells: 4 × 2 grid of ~39 × 35 → lamp flames 6 × 10 s, fire 14 × 18 s: `shrunk`);
  `bm-fx-drips` 181 × 76; `bm-fx-fireflies` 192 × 108; `bm-fx-ap-glow` 171 × 96 (px 8; disc 96 s →
  × 2 of a 48 px disc or code-made); `bm-fx-ap-lure` 244 × 139; `bm-fx-dust` no grid (use `black_fx`).
- Magenta fx (`bm-fx-debris`, `bm-fx-collapse`, px 8, 171 × 96, pieces 16-43 × 11-40) are props:
  5.4 (debris 6-20 s: `halved`).

`bs_art` binds `painting` from `bs_cut` (Banteay Srei's folder). Use: `import bs_art;
bs_art.painting = bm_art.painting` before calling `black_fx` (it looks the name up at call time), or
copy `black_fx` into `bm_art.py`. `bs_art` imports `bs_paths` and scipy: ComfyUI python.

### 5.6 Enemy frame sheet (raiders, boss)

Reference pictures (all px 8, 128 × 128 snapped): `bm-vaulter` figure 64 × 124 (pole included,
body ~95), `bm-sawyer` 113 × 121, `bm-thornman` 109 × 122 (hurdle included), `bm-boss` head 75 × 97,
`bm-boss-parts` faces 32-34 × 36, locks 14-17 × 39-42, bead 10 × 10, `bm-boss-lash` 128 × 74,
`bm-boss-swoop` 57 × 25 (small: px 6.1). Contact sheet: `raiders.png`.

- Raider bodies 56-62 s tall from figures ~120 px: **halve with lines kept**. The sibling tool for a
  pose sheet is Phnom Da's `pd_raider_cut.py` (`inside_outline`, `figures_of`, `shrunk(figure, spot,
step, inks, crease=0.42, cover=0.5)` = one pixel per `step` raw pixels by ink, the crease wins,
  then `painted(grid, inks)` lays a 1 px outline round it) and `pd_raider_frames.py` (`Shot`:
  `along`, `down`, `turn`, `breath`, `stride`; poses set by their feet). Read-only in
  `vigilant-bardeen-a18cf5/concepts/stages/phnom-da/scripts/`; copy, do not import.
- Until frames exist, stand-ins re-paletted like `S/banteay-srei-20/scripts/bs_raiders.py` (HLS moves on
  the old sheet: the packed atlas stays valid): `vaulter` ← `assassin`, `sawyer` ← `scrapper`,
  `thornman` ← `shield` (plan). Boss stand-in `djinn`.
- Sheet layout: `src/data/enemies/enemy-sprites.js` `sheet(file, 'idle 4, walk 8, attack 9/5, hurt 4,
ko 9', REGULAR)`: one row a strip, frames 128 × 80, feet (64, 76). Boss: `BIG_BOSS` 256 × 160, feet
  (128, 156), `bossStrips(attackStrike, slamStrike)` plus its own moves. A boss drawn finer takes
  `density: 1.5` (Naga Raja, Kulen Tiger, Croc King).
- Write `GAME/assets/sprites/enemies/<id>.png`, then `node`-backed `python3 tools/pack_enemy_sheets.py`
  writes `packed/` and `src/data/enemies/atlas/<id>.js` (`test/unit/data/enemy-atlas.test.js` fails
  until you run it). 16 colours a raider (the user), outline a dark ink, not (4, 0, 0).
- `match.py` (Kulen's `night`, MEDIANCUT fold, NEAREST to an arbitrary height, black outline) is
  **not** in this worktree (only in the main checkout's untracked `concepts/stages/phnom-kulen/scripts/`)
  and breaks three rules here: do not use it.

### 5.7 Door

`bm-door-end-b` snapped 211 × 210 (px 4.86), building 169 × 146, doorway ~37 px tall → **exactly × 2**
= 338 × 292 s, doorway 74 s (shipped doorways 79-80; the hero is 60 s). `bm-door-end-tall` 195 × 346
(px 3.95), building 161 × 201, doorway ~33 → × 2 = 322 × 402, over `MOST_HEIGHT` 360: no.
`bm-door-end` is not on magenta. See `doors.png`.

Write `S/beng-mealea/scripts/bm_door.py` from `S/banteay-srei-20/scripts/bs_door.py`, swapping its key
and LANCZOS for ours:

```python
import side_doors                         # W/tools on sys.path (imports kulen_cut, tonle_sap_sprites: scipy)
door = snapped('door-end-b', colours=64)  # bm_art: cleared + Pixelize own pixels
door = side_doors.without_band(door)      # drops a ground band painted under it, if any
door = door.crop(door.getchannel('A').getbbox())
door = door.resize((door.width * 2, door.height * 2), Image.NEAREST)        # whole pixels, s
door = onto(door, palette_of([door], 16)); door = side_doors.even(door)
opening = [...]                           # the doorway's box in the sprite (measure it; Krea shades it unevenly)
numbers = {'width': door.width, 'feetY': door.height - 1, 'opening': opening,
           'steps': side_doors.steps(door, opening[3])}
side_doors.save(door, side_doors.OUT / 'beng-mealea.png')
side_doors.save(ImageOps.mirror(door), side_doors.OUT / 'beng-mealea-out.png')   # Banteay Srei's start
```

Then `src/data/doors.js`: `bengMealeaDoor: { file: 'beng-mealea', width, feetY, opening, steps }`. A
blue-hour copy is a second PNG (nothing tints a door in code). Check: the bottom row is one straight
line, no plants at the foot, the warm lamp in the porch is amber not pink. `tools/side_doors.py
--own` itself (add to `OWN_PAINTINGS`) keys with `kulen_cut.unmixed` (fixed magenta) and scales with
LANCZOS to 40 colours: the soft look of all 20 old doors, against the user's rules.

### 5.8 Rides and water (short)

- `bm-moat-water` px 8 → 171 × 96, `bm-pass-water` 210 × 114: plan 227 × 64 w tiles. Snap, crop so the
  surface is the first full row, `repeat_cut` to a period, × 1 (or `--width` 227).
- `bm-moat-surface` is skewed (4): `--width 504`, crop 60 rows.
- `bm-shaft-heap` 152 × 267 for 384 × 684: a 2.5× enlargement. Sambor's advice: lay a shaft from the
  kit's own fill at 1:1 with niches and roots from the snapped paintings set in, rather than blowing up
  a coarse painting (Koh Rong quality round 1 row 19, round 2 row 30: a cave in pixels two to three times the lift's).
- `bm-tile-hoist-frame` 123 × 217 snapped (two masts that tile upward): 1:1, `repeat_cut` on rows.
- `bm-hoist-gear` pieces 21-73 × 20-65: props (5.4).

## 6. Scripts: copy, change, or leave

**Copy or import as they are** (no Beng Mealea change):

- Pixelize (CLI or package).
- `S/koh-ker/scripts/autotile/at_cells.py` (`palette_of`, `indexed`, `sampled`, `mode_of`, `spans`,
  `rgba`, `despeckled`), `at_pieces.py` (`block_parts`, `thin_parts`, `upper_lower`, `left_right`,
  `back_parts`, `cycled`), `at_atlas.py` (`LAYOUT` = `AUTO_CELLS`, `atlas`, `save`), `at_fills.py`
  (`shuffled_fills`, `inner_corners`), `at_variety.py` (`special_fills` for `c2`), `at_edges.py` /
  `at_edged.py` (only `inner_filleted`, `risers`, `treads` if you want Koh Ker's drawn edges; BM's
  rims are painted, so not `edged`). None of these import a Koh Ker path.
- `S/koh-ker/scripts/kk_blocks_pieces.py` `by_shape`, `has_hole`; `kk_blocks_cells.py`
  `tiling_window`, `lip_over`, `walk_line`, `rolled`, `variants` (copy the functions: the modules import
  `kk_cut` and its Koh Ker `PAINTINGS`).
- `S/ta-prohm/scripts/chatgpt_props.py` `halved`, `outlined`, `columns_of`, `framed`, `lightness`;
  `chatgpt_tiles.py` `kept_lines`, `fitted`, `wrapped` (and `Sheet`/`block`/`cap`/`old_kit` for a block
  kit); `chatgpt_wall_lights.py` `relit`, `flames_of` (flames survive a halving).
- `S/banteay-srei-20/scripts/bs_cut.py` `unpurpled`, `olive_leaves`, `defringed`, `ring`,
  `filled_holes`, `despeckled`; `bs_art.py` `toward`, `rimmed`, `shadowed`, `dithered_alpha`, `laid`,
  `contact`, `black_fx`; `bs_fx.py` `halo`, `pool`, `shaft`, `light`, `dithered`.
- `S/koh-ker/scripts/kk_cut.py` `even_width`, `repeat_cut`, `faded_ends`, `seam`;
  `S/phnom-kulen/scripts/kulen_cut.py` `sliced_edges`, `hemmed`.
- `W/tools/pack_enemy_sheets.py`; `W/tools/side_doors.py` helpers (`without_band`, `even`, `steps`,
  `save`, `main_part`).
- From the siblings (copy, they are uncommitted): `pd_art.py` (`cleared`, `backdrop_colour`,
  `pieces`, `graded`, `put`, `sheet`), `sp_art.py` (`palette_of`, `onto`, `fitted`, `shrunk`, `save`,
  `laid`, `snapped`'s skew check), `pd_raider_cut.py` / `pd_raider_frames.py` for raider poses,
  `pk_clean.py` (repaints pinkish pixels from their neighbours: a last guard).

**Need changes for Beng Mealea:**

- `S/koh-ker/scripts/autotile/at_kits.py`: its `KITS`, `OUT` and front end (`at_block.cut_block` reads
  one 1024² grass block per material through `at_source.source` → `kk_key.keyed`, folder
  `~/ComfyUI-Shared/output/koh-ker`). Write `bm_kits.py` with a box front end (5.1) that hands
  `block_parts`-shaped tables on; keep the rest of the chain.
- `at_source.py` (only `grid_of`, `joints`, `refined`, `solid_box` are reusable: pure functions),
  `at_colour.py` (`BACKDROPS` = Koh Ker's; `ramp` reads Koh Ker layers), `at_maps.py` (`ZONES`,
  `SHADES`, `MAP` are Koh Ker's), `at_tiler.py` (set `at_tiler.NOTES`), `kk_key.py` (folder; its key
  leaves up to 1.7 % pink on crimson grounds).
- `S/koh-ker/scripts/kk_blocks.py` (Koh Ker's first block-sheet cutter, the one `art-tiles.md` names):
  writes the **old** 128 × 128 atlas and sizes with `kk_blocks_cells.scaled` = LANCZOS to twice, then
  NEAREST (averaged); `sorted_pieces` raises on bank and heap (one strip). Borrow its piece finding,
  not its sizing or layout.
- `chatgpt_props.main`, `chatgpt_timber_prop.main`, `chatgpt_wall_lights.main`: hardwired to
  `S/ta-prohm/chatgpt/*.png` and `open_picture`, whose `is_magenta` (r > 170, b > 170, g < 40) misses
  our grounds (green up to 89). Feed them `cleared` + snapped pictures instead.
- `S/banteay-srei-20/scripts/bs_door.py`: the template for `bm_door.py` (5.7).
- `tools/side_doors.py --own`: only with our key and no LANCZOS.

**Do not use** on these paintings:

- `S/phnom-kulen/scripts/clear_magenta.py` (`red > green + 60 and blue > green + 60`, rim → (22, 44,
  58)): fails on crimson grounds (`compare-clear.png`: rows 3-4 are it on `bm-roofs-mid`).
- `purekey.py` (`r > 150, b > 85, g < 70, r - g > 100, b - g > 55`; only in the main checkout): misses
  grounds with green ≥ 70: `bm-door-end-b` (189, 83, 156), `bm-dress-carved` (182, 79, 162),
  `bm-library` (182, 79, 162), `bm-library-b`, `bm-door-end-tall`.
- `tools/painting_layers.py key` (fixed `KEY` (249, 2, 249), LANCZOS, `warm_spill`): soft and
  mis-keyed; `plate` is LANCZOS + MEDIANCUT (skies only, if at all); `place`/`tile` re-quantize with
  MEDIANCUT (fold again after).
- `match.py` (5.6), `S/ta-prohm/scripts/court_tower.py`'s `resize(..., Image.BOX)` (averaging),
  every `resized(...)` in `bs_cut`, `kulen_cut`, `kk_cut`, `sp_ride_cut` (LANCZOS on premultiplied
  alpha): fine for stand-ins, the "soft look" for final art.
- The plan's tile recipe step 3 ("a smooth downscale to twice that size, then nearest-neighbour").

## 7. Pitfalls the earlier notes and reviews record

- **Mixed pixel sizes**: never × 1.3 or × 1.6; a piece in 2 w pixels beside 1 w art is flagged (Koh
  Rong quality round 1 row 19, round 2 rows 30-31; Sambor "too small: as is or exactly × 2").
- **Blurred pieces**: Bokor round 1 rows 1-2 ("a blurred, soft smear of rubble … not on the pixel
  grid", "a pale 1 px outline on its left and top"): resampled art beside crisp sprites.
- **Square halos, boxed light, straight-sided shafts**: Bokor round 2, Koh Ker round 1 row 3 ("each in a
  visible square halo"). Round, dithered, from code.
- **Flat black holes**: holes in walls must show what is behind (`render/tiles/wall-holes.js`,
  user 2026-12-21); doorways are "deep slate-blue shadow, not black"; outlines a dark blue-green.
- **Pink and plum**: the pale lotus, the egret, her face; Krea's purple shadow under things on the
  ground (`kk_key.shadow`: `min(r, b) - g > 42 and b > 0.6 r`); `unpurpled` after cutting.
- **Emerald is the hero's** (`#24be59`): `olive_leaves` on leaves.
- **Loose pixels**: a white fringe of loose pixels at a cut (Koh Rong quality round 2 row 31): `despeckled`
  (`bs_cut`, `kk_cut`), `pd_kits.hanging` drops specks that hold on to nothing.
- **Pieces touching**: `bm-hide-moat` snaps as one 340 × 123 piece, `bm-library` 275 × 245 whole,
  `bm-heap-front`, `bm-field-near-r2b`, `bm-naga-rail*` are one strip each: cut by box, or `join=0`.
- **Pieces sorted by area are not in reading order**: sort by box (`sp_art.pieces` does rows, then x).
- **Mirroring** flips the upper-left light: mirror only what has no lit side (the door's `-out` twin is
  the accepted exception; Banteay Srei re-rims it with `rimmed`).
- **Layers**: exactly 216 tall; a layer lays only whole copies (bake long: 760 mid, 900 near, 1000-2400
  front); an unanchored slow layer starts mid-screen (`anchor: 'zone'`); nothing cut by the file edge.
- **Kits**: 128 wide; autotile 128/144/176 tall; `c2` empty → never set `oddStones`; a `materials`
  joint between two kits is a visible edge (put it at a step or under a dress piece like Koh Ker's
  `bank-joint`).
- **s sprites need an even width** or they land on half a world pixel (`kk_cut.even_width`).
- **Colours**: fold once, last; k-means beats octree (Sambor measured octree 1.4-1.8× the error);
  fold a piece, not a sheet of unlike pieces, at 16.
- **Pixelize**: check `result.pixel` (None means it used width 128), and the aspect against the
  painting's; `--clear-background` leaves enclosed ground; colours count only opaque pixels.
- **Python**: scipy only in the ComfyUI venv (and `/usr/bin/python3` 3.9, which has Pillow 11.3: no
  `get_flattened_data`, cannot import Pixelize). Set `PYTHONDONTWRITEBYTECODE=1` when importing
  scripts across folders.
- **Siblings' engine work**: Phnom Da and Sambor add "strip kits" to the autotile drawer (`strip`,
  `fill-<kit>.png`, `fringe-<kit>.png`, Sambor's `mat-<kit>.png`, zone `hollows`), uncommitted and
  already differing. Their cutters (`pd_kits.py`, `sp_kits*.py`) write those files. Do not copy them
  piecemeal: build on plain autotile now, switch if one lands on the base branch first.
- **Numbering**: `prompts.md` and `plan.md` still say "Mission 23"; the game slot is 24 (the plans
  count one lower). Go by the folder name.

## 8. Appendix: snapped size and pieces of the other sheets

`name | px | snapped | biggest pieces (w × h)` after `cleared` + Pixelize own pixels (64 colours).
Full list with the black-ground sheets: `.../scratchpad/understand/allpieces.txt`.

```
barricade-break 5.7 242x131 | 64x44 60x44 56x30          heap-props 5.9 232x129 | 57x60 54x60 77x35 33x44 43x32 47x25 18x59 18x53 32x12
breakables-bamboo 8.0 171x96 | 69x30 59x30 62x28 32x47   heap-props-r2 5.6 244x138 | 68x128 105x36 40x43 41x41 43x26 22x49 22x49
breakables-crates 8.0 171x96 | 76x45 79x41 74x42 53x44   heap-props-r2b 4.7 288x166 | 79x154 132x39 42x49 46x42 59x28 24x64 23x64
breakables-crates-r2 8.0 171x96 | 48x48 48x48 54x40 52x34 hide-field 5.1 269x152 | 65x129 60x85 51x99 65x57
breakables-jars 6.0 228x129 | 95x27 35x56 33x49 44x25     hide-moat 4.0 340x191 | 340x123 (touching: cut by box)
breakables-jars-r2 8.0 171x96 | 54x23 28x44 28x39 52x20   hide-pass 5.2 263x151 | 82x53 46x71 54x55
deck-break 5.0 273x154 | 65x23 66x20 9x17 9x17           hide-roofs 5.5 245x141 | 65x116 61x55 59x32 33x51
deck-break-b 5.9 232x129 | 64x18 64x17 10x15 10x15       hide-roofs-r2 5.1 267x148 | 81x117 98x50 55x80
derrick 6.8 201x115 | 89x101 41x85 41x85                 hoist-gear 5.9 230x131 | 68x60 73x49 56x59 56x58 58x49 40x65 39x65
derrick-r2b 6.3 217x120 | 95x120 46x120 45x120           lamps 5.9 231x131 | 40x41 39x41 41x36 25x56 25x56 39x35 24x56 24x56 25x53 30x35
dress-carved 4.9 279x154 | 68x73 68x70 55x73 46x70 ...   life-buffalo 5.1 270x152 | 75x32 78x25 78x25
dress-offerings 5.9 233x130 | 46x51 45x41 28x62 47x32 ... life-egret 7.2 217x94 | 171x88 41x82
dress-raiders 6.6 207x115 | 52x52 51x50 48x52 41x50 ...  life-small 6.2 223x123 | 79x31 33x48 37x29 32x33 ...
dugout 5.8 236x130 | 100x31 119x26                       moat-lotus 6.7 205x114 | 46x30 45x28 30x27 33x22 21x34 ...
falling-blocks 8.0 171x96 | 50x34 47x35 50x31 41x34 ...  naga-heads 5.1 271x150 | 93x103
field-mid 3.9 399x173 | 93x128 71x109 72x84 75x35        naga-rail 4.5 325x169 | 325x42
fig-astride 6.2 222x123 | 135x123                        pass-doorways 4.0 343x192 | 102x152 88x152 78x152
pass-near 4.6 342x142 | 60x62 41x52 56x29 53x30 ...      platforms 6.1 223x128 | 102x51 102x44 102x42 102x37
pontoon 6.2 220x126 | 220x83                             platforms-r2 4.9 280x156 | 241x31 248x30 248x30 248x30
raft 7.0 194x110 | 184x108                               roof-break 4.0 341x192 | 94x22 93x22 29x22 29x22
roof-weak 6.0 226x128 | 57x17 56x17 19x17 19x17          roofs-mid 3.0 523x224 | 196x221 129x141 106x104 66x134
scaffold 6.1 226x122 | 115x106                           scaffold-r2b 6.0 227x128 | 202x123
thorn-fence 6.0 227x128 | 71x71 41x116 77x21             timber-prop 8.0 171x96 | 20x90 20x90 74x20 20x20
trunk-bridge 6.9 197x111 | 109x87 53x35                  vaulter/sawyer/thornman 8.0 128x128 | 64x124 / 113x121 / 109x122
```
