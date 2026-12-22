# Engine reference: terrain and tiles (for Sambor Prei Kuk)

Read from the code at 745beed1. Paths are under `apps/web/games/steel-and-dust-2/` (then `steel-and-dust/`) unless they start
with `concepts/`. "Rise" = pixels above the road line, row = `184 - rise`. **Tested** = I ran the
game's own modules headless; the rest is read from code.

## 0. Decisions this leads to

1. Use the **autotile kit** (`autotile: true`, Koh Ker), not the older 128 x 128 atlas the plan and
   `prompts.md` name. It alone lays ground, blocks and ledges as ONE grid, with inside corners, 8 px
   risers, half-tall ledges and pillars, which is the reference's look. No engine change. The plan's
   lines "128 x 128 atlas of `tile-cells.js`" and "inside corners have no cell today" are out of date.
2. Write every offset on the zone's 16 px grid (section 2), or pictures sit up to 8 px off collision
   and ledges draw one column too wide.
3. Heights that work: ground -16..+80, decks to +112. Three walk levels a screen at most. There is
   **no vertical camera** (`followGround` was taken out, section 8).
4. A stacked path = ground (lower) + `tile` decks (upper) + `blocks` (looks) + `backs` (cave wall).
   Blocks have no sides and no top in collision (section 5).

## 1. View and camera

| Thing      | Value                                                                                                                                | Where                                     |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------- |
| view       | 384 x 216 world px, drawn at 2x (768 x 432)                                                                                          | `src/config.js`                           |
| road line  | `GROUND_Y = 184`, 32 rows of ground under it                                                                                         | `src/config.js`                           |
| camera     | horizontal only: `player.x - 384 * 0.42`, eases 0.12 a tick, clamped to the arena                                                    | `src/sim/stage/camera.js`                 |
| co-op      | the middle of the two heroes at the screen's middle                                                                                  | same                                      |
| lock wave  | arena becomes the 384 px screen the camera is on                                                                                     | `src/sim/stage/zones.js` `lockScreen`     |
| HUD        | top bar rows 0-28, small boxes under it to row 46                                                                                    | `src/render/hud/top-bar.js`               |
| hero       | 31-32 px tall; hurt box 12 x 32; head for ceilings 30 px over the feet                                                               | `combat/boxes.js`, `fighters/ceilings.js` |
| draw order | sky, back layers, air, water, **tiles**, props, picture decks/platforms, cover tells, pools, exits, lights, hazards, fighters, front | `render/draw-scene.js`, `draw-world.js`   |

Rows by rise: -32 = row 216 (off the screen), -16 = 200 (16 rows of soil show), 0 = 184, 48 = 136,
64 = 120, 80 = 104, 96 = 88 (hero's head row 56), 112 = 72 (head 40), 128 = 56 (head 24, under the HUD).

Zone places (`src/data/missions/layout.js`): first zone's left = 300; `right = left + screens * 384`
(`screens` may be a half); 300 px of road between zones; a boss zone is 1 screen. `ground` offsets
-300..0 are the road before the zone. A zone's kit is drawn from the middle of the road before
to the middle of the road after (`sceneSpan`), or from the previous zone's right if that zone has an
`exit` (`tileSpan`, `tile-stretches.js`). Default hero start of a zone: `left + 110`.

## 2. The grid trap: zone lefts are not on the 16 px grid

Tiles are laid on **world** columns (`x = 16 * n`), but a zone's left is 300, then +300 + screens*384.
So for zone index n (0 = first): `left % 16 = 12, 8, 4, 0, 12, 8, 4...`, whatever the `screens`.
To put an edge on a column, **offset % 16 must be 4, 8, 12, 0, 4, 8, 12...** for n = 0, 1, 2, 3, 4, 5, 6.

| Edge at world x % 16 | ground step is drawn | block/deck left end | block/deck right end |
| -------------------- | -------------------- | ------------------- | -------------------- |
| 0                    | exact                | exact               | exact                |
| 4                    | 4 px left            | 4 px left           | 12 px right          |
| 8                    | 8 px left            | 8 px left           | 8 px right           |
| 12                   | 4 px right           | 12 px left          | 4 px right           |

Reason: ground takes the height under each column's **middle** (`surfaceOf`, `tile-ground.js`); a mass
covers `floor(from/16)..ceil(to/16)-1`, so an off-grid 48 px deck is drawn 64 px wide. Missions 15-20
ship most zones off the grid (Koh Ker's steps sit at 12, 8, 4). A block kit (`blocks: true`) uses 8 px
cells and is off by at most 4 px. Do this in each spec file:

```js
// zone index 0 -> 4, 1 -> 8, 2 -> 12, 3 -> 0, 4 -> 4, 5 -> 8, 6 -> 12
const col = (column) => column * 16 + 4;
```

If the raft is a zone of its own: Forest 4, Raft 8, Moat 12, Ravine 0, Fig 4, Dig 8, Terrace 12. If
it is dropped, every zone after it moves by one place in that list. Recheck when the order changes.
The plan's "block 0-71" maps are columns: `col(n)`.

## 3. Spec fields that make terrain

All in a zone of `specs/<file>.js`; x offsets from the zone's left; heights are rises from the road.

| Field                                                                                              | Form                                                                                      | Collision                                         | Picture                                                                     |
| -------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------- | --------------------------------------------------------------------------- |
| `ground`                                                                                           | `[[offset, rise], ...]`, same offset twice = sheer step, new height starts on that column | solid height table, one height per x              | the kit                                                                     |
| `moats`                                                                                            | `[from, to]`, `[from, to, 'air', artName?]`, `[from, to, 'pool']`                         | gap; bed at row 344; feet stop at its edge        | open; `air` shows the far scenery or a `dress` picture; `pool` = water band |
| `gullies`                                                                                          | as moats                                                                                  | hero can walk off the edge                        | open                                                                        |
| `shallows`                                                                                         | `[from, to]`                                                                              | none (ground stays)                               | water band over the ground's foot                                           |
| `platforms`                                                                                        | `{ at, width, top or rise, kind, depth, solid, bare, roof, hung, legsUp }`                | one-way deck                                      | kit, picture or sprite by `kind`                                            |
| `blocks`                                                                                           | `[from, to, topRise, bottomRise, { solid }]`                                              | none; `solid` = underside stops a rising head     | the kit                                                                     |
| `backs`                                                                                            | `[from, to, topRise, bottomRise, texture or null, { cap, broken }]`                       | none                                              | shaded wall behind the ground                                               |
| `materials`                                                                                        | `[from, to, kitName]`                                                                     | none                                              | another autotile kit on that stretch (autotile only)                        |
| `tiles`                                                                                            | kit name                                                                                  |                                                   | the zone's kit                                                              |
| `crumble`                                                                                          | `{ platform, block, below, warn }` (list indexes)                                         | deck leaves when the **boss** is under `below`    | cracks, then stones                                                         |
| `covers`, `dress`, `breakables`, `fences`, `fallingBlocks`, `timberProps`, `rootStrikes`, `lights` | see their notes                                                                           | stand on `groundAt`, or `'top'` = highest surface |                                                                             |

- `ground` limits (`terrain.js`): integer rises; the first 300 px of the mission must be level at 0
  (offsets -300..0 of zone 0, `terrain-rules.test.js`). The table beyond the last point is 0, so end
  each list at the zone's right edge (+150 if the next kit's road needs it).
- `ground-shapes.js` (`mound`, `bank`, `ramp`, `stairs`, `terrace`, `ledge`, `contour`, `dais`) return
  the same point lists and chain with `...`, but all start and end at rise 0. Tile zones write
  points by hand; Koh Ker's `groundOf('0 16  144 16 ...')` (`specs/17-koh-ker-ground.js`) reads text.
- `top` is from the road line; `rise` from the ground under the deck's **left end** (a pit there
  sinks it). Use `top`.
- A wall higher than the screen: `[-300, 216], [0, 216], [0, 24]` (Cellars, Tunnels).
- `moats` in a zone go over `ground`: whatever rise you gave under them is lost.

## 4. Movement numbers

**Tested** with `applyPhysics`: gravity 0.3, jump `vy -5.8`, peak **53.2 px**, 38 ticks in the air.

| Move                               | Limit                                                      |
| ---------------------------------- | ---------------------------------------------------------- |
| walk up/down without a jump        | 8 px (`STEP_UP`)                                           |
| hero onto a deck                   | 52 px worked, **56 fails**; on the 8 px grid use <= 48     |
| hero up a ground wall              | 56 works (feet need to come within 8), 64 fails            |
| raider hop (`brains/enemy/hop.js`) | 48 up; hero within 40 px sideways; never off a taller face |
| raider drop through a deck         | hero within 70 px sideways                                 |
| `roof: true` deck                  | raiders under it leap up from any depth                    |
| ranged raider perch                | deck 9-48 up, centre within 120 px, not `solid`            |
| jump across                        | 48 px tested limit for moats                               |

`tile-road-rules.test.js` allows a deck 56 over the ground beside it. That passes the test and cannot
be reached by a plain jump from level ground. Keep 48.

Collision truths that surprise:

- Decks catch only what comes down from above; every body passes up through them.
- **A stair made of decks cannot be walked up** (tested: the hero walks under it). `floorBelow` only
  takes decks at or below the feet. Walking _down_ 8 px deck steps works. Walked stairs = `ground`.
- `solid: true` on a deck only means "down + jump does not drop through" (it sets `afloat`). It is
  still jumped through from below, and raiders neither perch on it nor drop off it.
- Shots break on `groundAt` only (`hitsGround`, `projectiles.js`); they fly through blocks and decks.
- Raiders who walk in always come in on the **ground** at the screen edge (`spawnEnemy`), never on an
  upper deck, and from the other side if a gap is there. To man an upper path: `dropIn`, a `vineman`
  (lands on the highest surface), a `cover` with `where: 'top'`, or `roof: true`.

## 5. Stacked paths and caves: every means there is

| Means                       | How                                                                                       | Limits                                                                   |
| --------------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| **A. Deck over low ground** | ground low, `{ kind: 'tile', top, depth }` over it, any length                            | jump-through; width a multiple of 16                                     |
| **B. Block + bare deck**    | `blocks: [[a, b, 48, 32]]` + `{ at: a, width: b - a, top: 48, kind: 'tile', bare: true }` | the block is only paint (Bokor, Koh Rong arch, Gate Wall hollow)         |
| **C. Overhang in steps**    | shrinking blocks under a deck                                                             | the ragged underside of the reference                                    |
| **D. Cave wall**            | `backs` under B or C, own texture if named in `backTextures`                              | first row of a back is a grass/coping strip in autotile: hide it (below) |
| **E. Ceiling**              | `[a, b, 216, 120]`, `{ solid: true }` to stop heads                                       | tested: solid at +32 over ground 0 leaves a jump of 2 px                 |
| **F. Pillar, arch**         | a block from the slab to the floor, joined to the ground                                  | walked in front of; no wall                                              |
| **G. Picture deck**         | `kind` from the backdrop's `decks` or `PLATFORM_SPRITES`                                  | section 7                                                                |
| **H. Two zones by a ride**  | `exit: { kind: 'lift' or 'fall' }`                                                        | the only true change of height past one screen                           |
| **I. Gap**                  | `moats 'air'` + ledges below its rim                                                      | falling in: hero -10 health, put on the near bank; raiders are out       |

What it cannot do today, and the smallest change:

| Wanted                                                    | Today                                                                    | Smallest change                                                                                                                                                                                                                        |
| --------------------------------------------------------- | ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| a tunnel wall or pillar that stops bodies on a lower path | block sides are open (tested: hero walks through a `solid` block's side) | keep `top` in `layoutCeilings` (`tile-layout.js`); in `isWall` (`sim/stage/terrain.js`) also return true when a block marked `wall: true` spans `toX` and overlaps feet-30..feet-8. About 15 lines and a test; opt in, so replays stay |
| walk up deck steps                                        | no                                                                       | opt-in deck flag `step: true` read in `floorBelow`/`followFloor`: take a deck up to 8 px over grounded feet                                                                                                                            |
| two solid floors at one x                                 | the table has one height per x                                           | not needed: `solid` deck + `solid` block acts as one, but for its sides                                                                                                                                                                |
| waves walking in on the upper path                        | ground only                                                              | a wave field (say `level: 'top'`) passed through `releaseWave` to `spawnEnemy`; `y = highestSurfaceAt`, and `followFloor`'s `entering` branch must keep that floor                                                                     |
| shots stopped by a slab                                   | no                                                                       | test `terrain.ceilings` in `hitsGround`                                                                                                                                                                                                |
| slabs shaded with depth                                   | the shade counts from the ground table only; a block is fully lit        | `lights: [{ kind: 'wash', ... }]` over it, or feed masses to `drawDepthShade` (`auto-depth.js`)                                                                                                                                        |
| fringe longer than 16 px in the kit                       | one `hang` cell                                                          | hanging `dress` pieces (section 7); no engine change                                                                                                                                                                                   |

**Height arithmetic.** A lower path needs 40+ px clear (hero 32), so floor -> next walk line is
clearance + slab: 40 + 8 = 48 (one jump, thin slab), or 48-56 + 16-24 = 64-80 (thick ragged slab, with
a ledge or steps of ground between). From -16 to +112 there are 128 px = 8 blocks. Good stacks:

- `-16 / +64 / +104`: cave with a thick slab, a small ledge at +24..+40, a third path thin,
- `0 / +48 / +96`: slabs 8 thick, every level one jump,
- `+16 / +64 / +112`: slabs 8 thick; nothing over +112.

What limits height: the fixed view, the HUD's top 28-46 rows, the 53 px jump, the raiders' 48 px hop,
and the stretch picture, whose first row is world row 0 (nothing over rise 184 is ever painted).

### Copy-ready: a terrace, a cave under the path, a hanging terrace (tested, drawn with `kk-earth`)

```js
const col = (column) => column * 16 + 4; // zone index 0 or 4

ground: [
  [-300, 0], [col(0), 0], [col(0), 16], [col(5), 16], [col(5), -16], [col(20), -16],
  [col(20), 0], [col(21), 0], [col(21), 16], [col(36), 16],
],
platforms: [
  // a half-tall ledge, the step up to the cave's roof
  { at: col(1), width: 48, top: 40, kind: 'tile', depth: 8 },
  // the upper path over the cave: not dropped through, raiders leap up to it
  { at: col(5), width: 192, top: 64, kind: 'tile', depth: 16, solid: true, roof: true },
  { at: col(18), width: 96, top: 104, kind: 'tile', depth: 16 },
],
blocks: [
  // the slab's ragged underside, then a pillar down to the floor
  [col(5), col(16), 48, 40], [col(6), col(10), 40, 32], [col(11), col(14), 40, 24],
  [col(15), col(16), 40, -16],
  // the hanging terrace's roots of rock, each course shorter
  [col(19), col(23), 88, 72], [col(20), col(22), 72, 64],
],
// its top 8 rows lie hidden in the slab
backs: [[col(5), col(15), 56, -16]],
```

Rules the picture showed: blocks that touch the ground, a deck or each other **merge** with no seam;
all rises on 8; a back's top must start 8 or more px **inside** the slab, or a stripe of grass runs along
the cave's ceiling; a mass one half-row tall (8 px) uses the `half*` pieces; a pillar is one column.

### Toward `5-user-terrain.webp`

The picture is not in this worktree; it is in the main checkout,
`concepts/stages/tile-reference/`. It
shows about twelve hero-heights at once; our screen has under seven, so **one screen can hold about half
of it**: two or three walk lines, never five. To read the same way:

1. Lower path at -16 with a cave (`backs` + `lights` wash and glow), upper path at +64 over 1-1.5
   screens, a third short terrace at +104..112 at one end.
2. Every slab gets 1-3 shrinking blocks under it, never the same twice; ends step by one column.
3. Fringe: `hang` cells (16 px), plus hanging `dress` 24-48 px long at the slab's corners.
4. Openings: end the slab where the ground steps down, so the lower path is seen before it is reached.
5. Far cliffs in the near layer carry the rest of the height; rides carry the real height.
6. The way between levels is ground steps at one end and a drop through or off at the other, as no
   ladders exist (no climb state in the sim) and the plan bans them.

## 6. Tile kits

A road lists them in `src/data/backdrops/<road>.js` `tileKits`; set `crossSection: false, layers: [],
groundTop: 0`. File = `assets/backdrops/<folder>/kit-<name>.png` (autotile may set `file`). Three drawers:

|                    | Older cells                                         | Block tile                                     | Autotile                            |
| ------------------ | --------------------------------------------------- | ---------------------------------------------- | ----------------------------------- |
| used by            | Preah Vihear, Koh Rong, Banteay Srei                | Ta Prohm, Bokor                                | **Koh Ker**                         |
| flag               | none                                                | `blocks: true`, `caps: true`                   | `autotile: true`                    |
| code               | `tile-ground.js`, `tile-masses.js`, `tile-cells.js` | `block-*.js`, `solid-grid.js`, `end-stones.js` | `auto-*.js`, `stretch-ground.js`    |
| atlas              | 128 x 128                                           | + `block-<name>.png`, `cap-<name>.png`         | 128 x 176 (144 or 128 allowed)      |
| ground and blocks  | drawn apart: seam where they meet                   | one 8 px solid grid                            | one grid, 8 px rows                 |
| inside corners     | tops only                                           | mortar line                                    | yes, all four                       |
| fringe under slabs | `hang` cells, blocks only                           | **none**                                       | `hang` cells, blocks and cave roofs |
| below the screen   | to row 216                                          | to row 216                                     | to row 648                          |
| best for           | nothing new                                         | strict masonry (one brick wall)                | earth, rock, terraces, caves        |

Kit fields, and which drawer reads them (others ignore them silently; Bokor's `rim` and `fillCourses`
do nothing on its block kits):

| Field                    | Values                                                                     | Older | Block | Auto   |
| ------------------------ | -------------------------------------------------------------------------- | ----- | ----- | ------ |
| `depthShade`             | 0.08-0.16 a course; in autotile only on/off                                | x     | x     | on/off |
| `depthMax`               | 0.32-0.48, the darkest alpha                                               | x     | x     | x      |
| `shade`                  | key of the theme's `ground.kitShades` (`src/art/painted-themes/<road>.js`) | x     | x     | x      |
| `backShade`              | alpha on `backs`; autotile default 0.5                                     | x     | x     | x      |
| `rim`                    | 0.2-0.35, a 1 px sun line; needs theme `ground.rim`                        | x     |       |        |
| `fillCourses`            | first and second fill rows differ (`fill1`, `fill2`)                       | x     |       |        |
| `pairs`                  | fills painted 32 px wide                                                   | x     |       |        |
| `deepFrom: 'neighbours'` | depth counted from the lowest ground 2 columns either side                 | x     |       |        |
| `capRows`                | top cell = fill + its first N rows                                         | x     |       |        |
| `blocks`, `caps`         | block tile, its top strip                                                  |       | x     |        |
| `wholeEnds`              | `{ width, course, shifts }`: courses end in whole stones                   |       | x     |        |
| `bricks`                 | same shape: falling ceiling bricks and the holes they leave                |       | x     |        |
| `oddStones`              | one fill in six from row 8; never set it if row 8 is empty                 |       |       | x      |

Without `shade` a kit darkens toward the theme's `ground.rock`.

### Autotile atlas, exact (`AUTO_CELLS`, `src/render/tiles/auto-cells.js`), 16 px cells, 8 a row

| Row (y)  | Cells by column                                                                |
| -------- | ------------------------------------------------------------------------------ |
| 0 (0)    | 0 `lipL`, 1-4 `lip`, 5 `lipR`, 6 `lipOne`, 7 empty                             |
| 1 (16)   | 0 `tl`, 1-4 `t`, 5 `tr`, 6 `colT`, 7 `single`                                  |
| 2 (32)   | 0-1 `l`, 2 `innerTL`, 3 `innerTR`, 4 `innerBL`, 5 `innerBR`, 6-7 `r`           |
| 3 (48)   | 0-7 `c`, plain fills                                                           |
| 4 (64)   | 0 `bl`, 1-4 `b`, 5 `br`, 6 `colB`, 7 `colM`                                    |
| 5 (80)   | 0 `capL`, 1-4 `capM`, 5 `capR`                                                 |
| 6 (96)   | 0-7 `hang` (leave clear for no fringe)                                         |
| 7 (112)  | 0-7 `back`: **not read by the game**; a back is laid from `c` and shaded       |
| 8 (128)  | 0-7 `c2`, odd stones (with `oddStones`)                                        |
| 9 (144)  | 0 `halfL`, 1-4 `halfM`, 5 `halfR`, 6 `halfOne`, painted in the top 8 rows only |
| 10 (160) | 0-1 `riserL`, 2-3 `riserR`                                                     |

- Rows 9 and 10 count only if the atlas is 176 tall (`EDGE_ROWS = 11`); else full pieces stand in.
- Walk line = first pixel row of `t`, `tl`, `tr`, `cap*`, `half*`, `riser*`: solid paint, no loose blades.
- `lip*` is drawn in the open cell **above** a top (blades on its lowest rows), after everything; so it hangs
  over the face of the next step. It draws over all tops, also thin ledges. Dressing comes after lips.
- `hang` is drawn in the open cell under two undersides in three, 16 px long at most.
- Alpha 0 or 255. No depth darkening baked in (the drawer does it).
- Every cell is cut in 8 px halves and 8 x 8 quarters: nothing may break at the middle row or column.

How a cell is picked (`auto-grid.js` -> `auto-courses.js` -> `auto-pieces.js`): the grid has 16 px columns
and **8 px rows**; courses are 16 px on the world's phase, so joints run level across half steps, and a
top off the phase is a half course; the mask of same-material neighbours (up 1, right 2, down 4,
left 8) picks one of 16 pieces; a quarter whose diagonal is open takes an `inner*`; on a top course a
side drop of exactly 8 takes `riserL/R`, 16 or more `tl/tr`. Variants by `tileHash(column, course)`,
fixed for ever. Cells of another material count as open: each kit draws its own edge there, so a
`materials` joint is a visible edge; set it at a step or a gap, or under a dress piece (`bank-joint`).
Depth shade (`auto-depth.js`): lit for 24 px under the ground's smoothed surface, full by 72.

### Older atlas (`CELLS`, `tile-cells.js`), for reference

Row 0 `top` x8; 1 `fill` x8 (or `fill1` x4, `fill2` x4); 2 `deep` x8; 3 `capL capR faceL x2 faceR x2 innerL
innerR`; 4 `under` x6 `underL underR`; 5 `hang` x8; 6 `half` x4 `ledgeL ledgeM x2 ledgeR`; 7 `back` x8.
An autotile kit is laid out once as this (`olderLayout`) for rides, falling blocks and backs.

### Block tile and cap

`block-<name>.png`: seamless, sides a multiple of 8 (Bokor 32 or 64 x 32, Ta Prohm 96-144 x 64); every
course starts on a mortar row at a multiple of 8, every joint on a cell's first column, pixel (0,0) =
mortar. `cap-<name>.png`: a middle of any length + 26 px of ends (left 8, right 9, lone 9), 8 tall, or 16
tall with a 9 px grass block on its second row. Painters: `concepts/stages/bokor/scripts/bk_block_kit.py`,
`bk_cap_kit.py`, `concepts/stages/ta-prohm/scripts/chatgpt_<zone>.py`.

## 7. Decks, dressing and holes

**Kit deck**: `kind: 'tile'`, `width` a multiple of 16, `depth` 8 (autotile: half pieces), 16 (default),
24, 32. `bare: true` = no picture (a block, a prop or a painting shows it).

**Picture deck** (`decks` in the backdrop; `tile-decks.js`): `{ file, walk, sink, ride }`.
`left = deck.x + (deck.width - image.width) / 2`, `top = deck.y - walk`; so `walk` = the picture's row where
feet stand, and the picture may be wider than the deck. `sink` = px it dips while someone stands on it
(1-2). `hung: n` on the platform shows only n px over the walk row (rope cut at a jib). `ride: true` =
drawn by the ride. 1 px of the file = 1 world px. Example: `kkHang2: { file: 'decks/kkHang2', walk: 121,
sink: 2 }` with `{ at: 664, width: 32, top: 88, kind: 'kkHang2' }`. Drawn each frame from
`game.terrain.platforms`, over the tiles and behind the fighters.

**Sprite deck** (`src/data/platform-sprites.js`): always 80 wide, 2x art, legs grown to the ground.

**A toppled thing that becomes ground**: no engine piece does it, but the last step exists. A block
that `stays` ends with `game.terrain.platforms.push({ x, y, width, kind })` (`land`, `falling-blocks.js`), and a
pushed deck whose `kind` is in `decks` is drawn at once. So: a timber prop with a `topple` record
(new state in `src/sim/hazards/timber-props.js`, a drawer beside `render/scene`), pushing `{ ...,
kind: 'spTowerBridge', afloat: true }` as it lands. `terrainFor` (`src/sim/reset-run.js`) must give such a road
its own platform list, as it does for blocks that stay, or the push changes the mission for the next
run. Never push a `tile` deck: tiles are laid once per platform list, so it would not show (make a new
list, as `crumbles.js` does).

**Dress** `[offset, name, where, lift]` (`tile-layout.js`, `tile-dress.js`): `where` a number = raise over the
ground (negative = sunk into the wall; over an `air` gap it counts from the bed at rise -160), `'top'` =
highest surface, `'hang'` = lowest underside at that x, `'sky'` = row 0, `'behind'`. A hanger sways, must end
24 px clear of what is under it, and swaps to a shorter `<name>-<height>` of its kind or is left out.
Keep 24-48 px teeth and roots as `sp-fringe-24`, `-32`, `-48`. Anything on a wall is `[offset, name, -depth]`.

**Wall holes** (`wall-holes.js`): only for `fallingBlocks` out of a ceiling laid from a **block** kit with
`bricks`; the hole shows the `backs`. With autotile a falling block is the zone's own picture or the kit's
`under` cell and leaves no hole.

**Ramps**: a slope in `ground` works for feet, but tiles draw it as 8 px steps and
`tile-road-rules.test.js` fails any height that is not a multiple of 8 on the walked road. Walked stair =
8 up per 16 across (the slope of the kits); 8 per 8 also walks but draws as one 16 px riser. A ramp's art
goes over the treads as dress (Koh Rong's `dune-slope`).

**Water**: `pool` level row 196 (rise -12), drawn with the theme's `pool: { body, line, glint }`; no `pool` colours, no
water. Falling in is a ring-out for raiders, 10 damage for the hero: nobody wades in a `pool`. For
the plan's "wades back": ground at -16 or -24 under a `shallows` span (water line 4 or 12 px over the floor).
Pools and shallows are drawn **before** the fighters, so feet show dry on top of the water; the ambient
`water-strip.js` (Bokor) or `sea-strip.js` (Koh Rong) lays water in front of them.

**Crumble** needs a boss and one platform + one block; it is not a trap for normal zones. Cracked paving is
`slabs`, planks `fallingPlanks`, the zone's last floor `exit: { kind: 'fall' }`.

## 8. Changing height for real

- **followGround**: tried on Koh Rong's hill (`concepts/stages/koh-rong/handoff.md`, coder notes 10 and 11), then
  removed for lower ground; not in git history. What a vertical camera would need, drawn only, so the sim
  and the recorded runs stay: a new `src/render/camera-lift.js` (eased offset from the lead hero's floor);
  `render-frame.js` passes it to `createCameraTransform(context, game, offsetY)`, which already takes one (rides
  use it); `draw-scene.js` must keep `drawSky` on a second, unlifted `setLayer`; `clipOutside`
  (`zone-grounds.js`) clips at row 216; a ride must start at offset 0.
- **Going down is the cheap way**: autotile pictures are already 648 rows tall, so ground at -64..-300 is
  painted, and the sim stands on it (tested at -64). Only the camera is missing.
- **Going up** past rise 184 also needs a top margin in `stretchCanvas`, `drawTileStretches` and
  `auto-grid.js` (`emptyLayer` starts at row 0).
- Without it: two zones joined by a `lift` or `fall`. A lift between two zones reads as one tall place.

## 9. Koh Ker's 3 x 3 look, from painting to screen

1. **Painting**: one block per material, 1024 x 1024 on magenta (`kk-auto-<material>-block`), stones painted on a
   3 x 3 (earth) or 5 x 5 (stone) grid with the grass mat on top.
2. **Cut** (`concepts/stages/koh-ker/scripts/autotile/`, run with ComfyUI's python: `at_kits.py [material]`):
   `at_source.py` keys it and finds the joint grid; `at_block.py` folds to 28 colours (earth 16) and takes the
   colour most painting pixels hold per game pixel (never a blend); `at_pieces.py` makes ledges and pillars from
   halves of the same cells.
3. **Edges drawn by code** (`at_edges.py`, `at_edged.py`): 1 px dark outline on every open side, a lit band left,
   a shade band right, top corners rounded 4 px with the mat wrapped 4-6 px down the side, bottoms rounded
   3 px, 3 px fillets in inside corners, risers and half treads. **This is what gives the look.**
4. **Fills**: `at_fills.py`, `at_variety.py`: row 3 plain, stains and chips in row 8; `at_colour.py`, `at_match.py`
   pull colours to the painted backdrop.
5. `at_atlas.py` writes `assets/backdrops/koh-ker/autotile/kit-auto-<material>.png` (128 x 176); layout JSON and
   previews go to `autotile-notes/`. The game reads no JSON. `at_maps.py`, `at_steps.py` draw test maps.
6. **Game**: `src/data/backdrops/koh-ker.js`:

```js
const autotileKit = (material, shading) => ({
  name: `kk-${material}`, file: `autotile/kit-auto-${material}`,
  autotile: true, depthShade: 0.16, depthMax: 0.32, ...shading,
});
tileKits: [autotileKit('earth', { shade: 'earth', oddStones: true }), ...]
```

and in `src/art/painted-themes/koh-ker.js`: `ground: { sand, rock, grass, kitShades: { earth: '#3c241c', ... } }`,
each shade the darkest tone of its own stone. 7. `loadAutoKit` (`tile-kits.js`) keeps the atlas; `autoAtlases` waits until all kits of the zone have loaded;
`laidStretch` paints the zone once into one canvas; each frame blits the part in view.

Lessons in `autotile-notes/handoff.md`: odd stones 1 in 6, not 1 in 3; no drip stains in row 3; a faint side
outline makes earth read soft; `t`'s first row must be full paint; small props get `sink: 3` so the
mat covers their feet; drop separate kerb, nose and pier dressing, which clashes with clean joints.

**For Sambor's sheets**: the paintings exist in `~/ComfyUI-Shared/output/sambor-prei-kuk/`
(`sp-tile-<zone>-blocks`, `-b`, `-fringe`). They differ from Koh Ker's: a block, a frame, a bar, small
blocks and strips on one 1368 x 768 sheet, no grass on the block, rims already painted on all four
sides (pale stone on moat, fig and terrace). So `at_block.py` cannot read them as they are. Write a
new front end that finds the pieces by box and hands `at_pieces.py`'s part names on; then reuse
`at_edged.py`, `at_variety.py`, `at_atlas.py`:

| Atlas piece               | From the sheet                                                                           |
| ------------------------- | ---------------------------------------------------------------------------------------- |
| `tl t tr l c r bl b br`   | block A at 48 x 48 (more `t`, `l`, `r`, `b`, `c` from the frame's outside and seed `-b`) |
| `innerTL..BR`             | the frame's cells diagonal to its hole (only their 8 x 8 corner quarter is used)         |
| `capL capM capR`, `half*` | the bar at 48 x 16, its upper half for `half*`                                           |
| `single`                  | the small block                                                                          |
| `colT colM colB`          | left half of `l`-side cells + right half of `r`-side cells                               |
| `riserL/R`                | rows 0-7 of the rounded corner over plain top course                                     |
| lip                       | upper strip: its blades in row 0, its mat over the first 5-6 rows of every top piece     |
| `hang`                    | `sp-tile-<zone>-fringe` at 16 tall; longer cuts as hanging dress                         |

The strip under the lip on the block sheets is mostly a second lip, not a fringe; take the fringe
from its own job. The Ravine's two lips = two kits (`sp-ravine`, `sp-ravine-bed`), laid by `materials`; their
joint falls on the ravine's walls, where an edge is right.

## 10. Checks that will judge the mission

- `test/unit/data/tile-road-rules.test.js`: rises on 8; each lock wave's `at` (and a boss zone's middle) on a
  **ground** run at least 112 px level with no water, even if the fight is on a deck above; `tile` deck widths
  on 16; each deck within 56 of ground or a lower deck within 48 px sideways.
- `terrain-rules.test.js`: first 300 px level at 0; crates on level ground (`zone.left - 120`,
  `zone.left + 444`), 12 px each side.
- `tile-road-scenes.test.js`: every zone has a scene plate and a known kit; every dress name listed and on
  disk; atlas 128 wide, 144 or 176 tall if `autotile`, else 128.
- `moat-rules.test.js`: plain moats at most 48 wide with level banks; `air` and `pool` are exempt.
- Copy `test/integration/render/koh-ker-edges.test.js` for the new road: it fails on any open side with no
  edge piece. Add one for section 2: `(zone.left + offset) % 16 === 0` for every ground step, deck and block.

## 11. The plan against this

| Plan                                       | Verdict                                                                                    |
| ------------------------------------------ | ------------------------------------------------------------------------------------------ |
| rows -32 in the maps                       | off the screen; ground at -16 shows one block, so the lowest floor is -16                  |
| Ravine: bed 64 down from the rim           | needs the ledge the map has: a 64 wall cannot be climbed; raiders need steps of 48 or less |
| rim at +48, tower 135 tall                 | its top is on row 1, behind the HUD; +32 is safer, as the plan says                        |
| cave under the bank's overhang             | means B + D; raise the overhang's walk line to +40 or more over the cave floor + 8         |
| earth pillar under the lookout, hung slabs | block + deck, or a picture deck with a long rope and `sink`                                |
| a fighter knocked in the moat wades back   | `shallows` over low ground, not `pool`                                                     |
| Dig ceiling with gaps of light             | blocks `[a, b, 216, 96]` with gaps, `backs` behind the gaps too, or sky shows on the rides |
| squeeze 48 clear                           | `solid: true` block; jump is stopped at 18 px                                              |
| toppled tower, shell, pier, tree           | section 7; new code, small                                                                 |
| ladders and a climb                        | impossible today, and not wanted                                                           |
