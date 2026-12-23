# Code notes: how a road's scenes are drawn and how its art is registered

Read on `claude/beng-mealea-f2577c` at `745beed1` (2026-12-22). `G` = `apps/web/games/steel-and-dust-2/`.
World pixels (w): the view is `VIEW_WIDTH` 384 x `VIEW_HEIGHT` 216, the road's surface `GROUND_Y` 184,
canvas `RENDER_SCALE` 2 (`G/src/config.js`). Every "x" in a zone's data is an offset from the zone's
left wall unless it says otherwise.

## 0. The short version for Beng Mealea

- **One backdrop object** `BENG_MEALEA` in `G/src/data/backdrops/beng-mealea.js` (split into
  `beng-mealea-scenes.js`, `-air.js`, `-lights.js`, `-dress.js`, `-dress-pieces.js`, `-rides.js`, ...
  because lint caps files at 150 lines and functions at 40). Register it as `bengMealea` in
  `PAINTED_BACKDROPS` (`G/src/data/backdrops/index.js`). Backdrop/theme files carry **no** number
  prefix (`banteay-srei-*.js`); only mission specs do (`G/src/data/missions/specs/24-beng-mealea*.js`).
- **One theme** (all its colours, the only place hex is allowed) `BENG_MEALEA` in
  `G/src/art/painted-themes/beng-mealea.js`, registered as `bengMealea` in
  `G/src/art/painted-themes/index.js`. `test/unit/data/backdrops.test.js` demands the two key sets be
  equal and each theme be used by a mission (`theme: 'bengMealea'` in the mission spec).
- **Every PNG** of the road goes under `G/assets/backdrops/beng-mealea/` (+ `fx/`, `dress/`, `decks/`,
  optional `autotile/`). Nothing is loaded that the data does not name, and there is **no manifest or
  offline list to edit**: the offline download is every file under the game folder
  (`apps/server/src/offline/game-files.js`, `playedFilesOf`), minus `assets/screenshots|social|trailer/`,
  `*.md`, `dev/`, dotfiles and any file that has a `packed/<same name>` twin.
- **A missing PNG never errors**: it "settles" and that piece is just not drawn (the loading screen waits
  for settle, not success). Only tests catch a missing file (section 11).
- **Biggest engine fact for the plan**: a zone laid from an _older_ 128 x 128 kit (`kit-<name>.png`,
  the plan's choice) has exactly **one kit per zone** (`zone.tiles` is one name; `lay-ground.js`
  ignores `materials`). Two grounds in one zone (the plan's bank + causeway in the Naga Causeway, deck +
  rubble in the Rubble Field) need either the **autotile** kit format (`autotile: true`, zone
  `materials: [[from, to, kit]]`, all materials autotile) or decks/dress drawn from pictures. See 5.4.

## 1. The layer model: what is drawn, in what order

`renderFrame` (`G/src/render/render-frame.js`):
`drawScene` (or `drawRide` while riding) -> `drawZoneGrade` -> screen flashes -> vignette -> wipe -> HUD.

`drawScene(painter, { view, setLayer, scene, riders = true, sky = true })` in `G/src/render/draw-scene.js`:

| #   | Call                                        | What                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Shakes                     |
| --- | ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- |
| 1   | `drawPaintedBackdrop`                       | the road-wide `backdrop.layers` (empty `[]` on tile roads)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | no / yes past the farthest |
| 2   | `drawZoneScenes(..., 'back')`               | each zone's **plate** (`drawZonePlates`, `zone-plates.js`), then every zone's `layers`, all zones together sorted by `layer.order ?? layer.parallax` (farthest first)                                                                                                                                                                                                                                                                                                                                                                                                                                | plate no, layers yes       |
| 3   | `drawCanopyRustle`                          | trees swaying over a raider waiting in them (`spec.canopy`); nothing otherwise                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | yes                        |
| 4   | `drawAir('back')`                           | `backdrop.ambient` (road-wide) + each zone scene's `ambient` with `plane: 'back'`, clipped to the zone's span                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | yes (setLayer(0, true))    |
| 5   | `drawWorld` (`draw-world.js`), camera space | water (lake, moats) -> **ground** (tile stretches: behind-pieces, back walls, ground, still dress, wall holes, dress lamps, live dress, picture decks) -> landings, props (end door), trees, platforms (sprite decks), cover stir, **cover tells**, pools, **exits** (lift carriers, breaking floor), lake life/boats -> **zone lights** (washes, cones, glows) -> timber props -> crumbles -> **falling blocks** -> crates -> road props (campfires) -> pickups -> hazards -> **fighters** -> lake front -> overhead props -> projectiles, particles, effects, loot sparkles, floaters, player tags | yes                        |
| 6   | `drawCrownCover`                            | crown leaves laid back over a raider dropping out of a tree                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | yes                        |
| 7   | `drawAir('front')`                          | air in front of the fighters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | yes                        |
| 8   | `drawFronts`                                | `backdrop.fronts` (road-wide), each zone scene's `fronts` (sorted by parallax), air with `plane: 'over'`, then `drawForeground` (theme `foreground`, `'none'` on every tile road)                                                                                                                                                                                                                                                                                                                                                                                                                    | yes                        |

So in the plan's table: "0.03" = zone `plate`; "0.12-0.25" and "0.45 near" = zone `layers` (parallax < 1);
"1.0 play plane" = the tile ground + dress + decks + props drawn in world space (step 5), or a scene
layer at `parallax: 1` (gate pillars); "front" = zone `fronts` (parallax > 1).

`setLayer(x, shakes)` (`G/src/render/camera-transform.js`) sets the transform for the next draws: the
second argument turns screen shake and zoom punch on. Plates never shake; world and fronts do.

## 2. Declaring a zone's scene (`scenes` of the backdrop)

Loaded by `loadZoneScenes` (`G/src/render/scene/zone-scenes-load.js`). The zone spec picks it by
`scene: '<key>'`. Shape:

```js
<sceneKey>: {
  plate: { name, parallax: 0.03, shiftX?, offsetY? },   // `${folder}/${name}.png`
  grade: { multiply: [themeGradeName, alpha], lift?: [...], sun: [name, alpha, 'left'?],
           phaseTwo?: {grade}, fadeOver?: px, fadeTint?: [name, alpha] },
  layers: [layer, ...],   // behind the fight, parallax < 1 (by convention and test on painted roads)
  fronts: [layer, ...],   // before the fight, parallax > 1
  ambient: [effect, ...], // this zone's air (section 7)
  cutAt?: px, cutBlend?: px, cutOwnStart?: bool, airBlend?: px,
  phaseTwo?: [effect], afterBoss?: [effect], daybreak?: {...},
  enemyTint?: [tintName, alpha, blend?], raiderTint?: [...], sunkTint?: { spans, tint, rim },
}
```

### 2.1 A layer's options (all optional but `name`, `parallax`)

| Key                                    | Effect (file)                                                                                            |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `name`                                 | `assets/backdrops/<folder>/<name>.png`                                                                   |
| `parallax`                             | drift share of the camera; sort key; `>1` = near front, `<1` = behind                                    |
| `shiftX`                               | px along from its normal place                                                                           |
| `offsetY`                              | rows down (negative = hangs from above: canopy)                                                          |
| `anchor: 'zone'`                       | left edge on the screen's left as the zone starts (also automatic in a zone a ride reaches)              |
| `once: true`                           | one copy only (else whole copies side by side across the span)                                           |
| `fade: true`                           | fades with the zone's share (half-screen cross-fade into the next zone)                                  |
| `fadeOut: [from, to]`                  | fades out over camera offsets into its own zone                                                          |
| `ride: false`                          | stands on the ground: left out of the still sky on an open-air ride, carried by the band (`carryLayers`) |
| `order`                                | sort key in place of parallax (KK reflections `order: 0.61` sit over the water at 0.6)                   |
| `uncut: true`                          | never clipped by the scene cut (the trees/pillars the cut stands behind)                                 |
| `inZone: true`                         | span ends at the zone's right wall                                                                       |
| `drift`                                | px/tick self-scroll (cloud sea, mist)                                                                    |
| `bob`                                  | px vertical breathing (canopy)                                                                           |
| `sinkY` / `rideSinkY`                  | sinks that far as the camera crosses the zone / as a ride climbs                                         |
| `lights: [[x, y], ...]`                | halo glows breathing on painted lamps (`glow-halo.png`, `scene-lights.js`)                               |
| `flow: { name, x, y, frames, period }` | pouring water: a sheet of frames side by side laid over the layer (`layer-flows.js`)                     |
| `plume: { foot, lean, sway, period }`  | bends rows 0..foot in 3-row bands: smoke leaning (`layer-warp.js`)                                       |
| `ripple: { top, amount, period }`      | shifts rows from `top` down in 2-row bands: water (`layer-warp.js`)                                      |

Where a copy lands (`layerTiles`, `G/src/render/scene/zone-scenes.js`):

```js
const start =
  (anchored === null
    ? (span.from - cameraX) * layer.parallax + MIDDLE * (1 - layer.parallax) // MIDDLE = 192
    : (anchored - cameraX) * layer.parallax) + (layer.shiftX ?? 0);
const count = layer.once
  ? 1
  : Math.max(1, Math.floor(((span.to - span.from) * layer.parallax) / width));
```

`sceneSpan(mission, i)` runs from half way along the road before the zone to half way along the road
after it (first zone from -384, last to `mission.length + 384`). An unanchored layer's left edge sits on
the screen's middle when the screen's middle reaches `span.from`. Rule of thumb for width: a single copy
covers the zone if `width >= (span.to - span.from) * parallax + 192`; in the **first** zone the camera
starts at x 0 (`flow.js`) with `span.from` -384, so the left edge is at `192 - 576 * parallax` on the
first frame and the screen's left of it shows only the plate (KK's road uses `shiftX: -80` / `-46` on
its far/mid to close that gap). BS's first zone starts at x 300 (300 px of road before it). BS uses widths: far 490-606, mid 760, near 900,
front 1100-1200, smoke 400-640, plates 504; zones are 3 screens (1152) with 300 px of road between.

### 2.2 Plates, cuts and fades

- `drawZonePlates`: the plate of the zone under the screen's middle, `x = (span.from - cameraX) *
parallax + shiftX`; over the last `VIEW_WIDTH/2` of the span the next zone's plate fades in over it.
  A plate with `offsetY > 0` mirrors its top rows above itself. Make plates opaque (BS plates are
  504 x 216 RGB): nothing is drawn behind them but the canvas clear.
- `cutAt` (offset from the zone's left wall): the scene stops on that line and the next starts on it, both
  whole (no cross-fade); used where something stands in front (BS gate pillars, KK forest giants).
  `cutBlend` turns the cut into a dithered/faded soft edge (`soft-cut.js`, `dither-edge.js`), with each
  plate filling the screen's left (`fillLeft`). `cutOwnStart` keeps a ride-reached zone's scene off the
  zone before it. `airBlend` softens where its air stops.
- `ride: false` layers, `RIDE_SHOWS` (`zone-scenes.js`): on an open-air ride the still sky leaves them
  out; bands bring them (`riding: 'grounded'`), fronts arrive from below (`'near'`) and above
  (`'overhead'`, `offsetY < 0`).

## 3. Zone grade (the tint over the whole frame) and enemy tints

`G/src/render/scene/zone-grade.js`, drawn after the scene, before the HUD, with colours from the
theme's `grade` table:

```js
// per zone weight (cross-fades over the last half screen, `grade.fadeOver` to change; on a ride from
// the zone left to the zone ahead by ride progress)
multiply: [name, alpha]  -> globalCompositeOperation 'multiply', full-screen fill
lift:     [name, alpha]  -> 'screen', full-screen fill (daylight lifting shadows)
sun:      [name, alpha, 'left'?] -> 'lighter', 180 px of 12 px columns from the right edge (or left),
          alpha * (1 - x/180)^2, rows 0-60 and 130-216 at half strength
phaseTwo: { multiply, sun, ... }  // replaces the grade over 60 ticks once the zone's boss turns
fadeTint: [name, alpha]           // extra multiply while the zone is only partly weighted
```

`daybreak` (BS court): `{ plate, grade, fade: ticks, douse: { pieces, out, stagger }, quench:
[effectObjects or colourNames], thin: [layerNames] }` - after the boss falls the daybreak plate/grade fade
in, listed dress pieces swap to `out` one by one, listed air fades, listed layers thin to 20%
(`daybreak.js`).

Enemy tints (`G/src/render/fighters/zone-tint.js`): a scene's `enemyTint: ['moonlit', 0.3]`
(`[themeTintName, alpha, blend?]`) recolours raider sprites in that zone; `raiderTint` (non-boss only),
`sunkTint: { spans: [[from, to]], tint, rim }` for raiders below the road. Colours come from theme
`tints` (BS has `{ dawn, smoke }`, unused by BS scenes; Bokor/Koh Rong use `moonlit`).

## 4. The theme file (colours)

`G/src/art/painted-themes/<name>.js`, read through `scenePalette(themeId)`
(`G/src/render/scene/scene-palette.js`) and directly by several drawers. Keys BS uses (copy its shape):

```js
export const BANTEAY_SREI = {
  ground: { sand: '#b8745a', rock: '#2a3a40', grass: '#9a8a3e', rim: '#f6c890' }, // + kitShades
  foreground: 'none',            // tile roads: their own fronts stand before the fighters
  debris: ['#c07a5e', ...],      // what a perch drop / cover leap knocks loose (sim/hazards)
  ambient: { mist, mote, bird, bat, rain, lightning, steam, smoke, glints: [..], shaft, leaves: [..],
             trickle: [light, dark], fireflies: [core, halo], hat: [straw, shade, edge], lamps,
             liftDust, embers, ash, flame: [outer, mid, core], sparks, butterflies, plume, shimmer, ... },
  pool: { body, line, glint },   // a `'pool'` moat's water (pool-water.js)
  tints: { dawn: '#f0a878', smoke: '#c88a6a' },
  grade: { firstLight, redDawn, smoke, sunrise, court, sunRim, blaze },
  lights: { cone, dark, amber, mote },  // + any colour a zone `lights` wash names (KK: shade, deepShade)
  ride: { glow, core, ring, mote, arrow, arrowEdge, rope, ropeEdge, shaft, dust, wash, crack },
};
```

- `ground.rim`: the 1 px warm line along every top of an older kit (`rim` of the kit = alpha).
- `ground.kitShades: { <shade>: '#...' }`: the colour each kit darkens toward (kit `shade` names it);
  without it a kit darkens toward `ground.rock`. KK, TP and Bokor use it; BS does not.
- `ride` merges over `RIDE_COLORS` (`G/src/art/ride-colors.js`) via `rideColors(theme)`.
- Each ambient kind needs its colour key or it silently draws nothing (table in section 7).

## 5. Tile kits

Declared in the backdrop's `tileKits`, loaded by `loadTileKits` (`G/src/render/tiles/tile-kits.js`).
A zone spec names one: `tiles: 'bs-moat'`. Three formats exist; all keep a 128-wide atlas.

### 5.1 Older kit: `kit-<name>.png`, 128 x 128, 8 x 8 cells of 16 (BS, and every block kit's fallback)

`CELLS` in `G/src/render/tiles/tile-cells.js` (`[row, first column, count]`):

```js
top: [0, 0, 8],
fill: [1, 0, 8],  fill1: [1, 0, 4],  fill2: [1, 4, 4],   // fill1/fill2 with `fillCourses`
deep: [2, 0, 8],
capL: [3, 0, 1], capR: [3, 1, 1], faceL: [3, 2, 2], faceR: [3, 4, 2], innerL: [3, 6, 1], innerR: [3, 7, 1],
under: [4, 0, 6], underL: [4, 6, 1], underR: [4, 7, 1],
hang: [5, 0, 8],                       // transparent below what hangs
half: [6, 0, 4], ledgeL: [6, 4, 1], ledgeM: [6, 5, 2], ledgeR: [6, 7, 1],   // half: painted in the top 8 rows
back: [7, 0, 8],
```

Variant = `tileHash(column, y) % count` (fixed per place). Where each piece goes:

- Ground (`drawTileGround`, `tile-ground.js`), per 16 px column from `surfaceOf` (the height table under
  the column's middle; open water/air columns are skipped) down to the screen's foot:
  top cell = `capL` if the ground left of it is lower by more than `STEP_UP` (8), `capR` if right is,
  `innerL`/`innerR` if a taller face rises beside it, else `top`. A lone tread half a block off the
  16 px grid is `half` (so a walked stair of 8 px steps = alternating `top`/`half`). Courses under:
  `faceL`/`faceR` where that course's side stands over lower ground, else `fill` (`fill1`/`fill2` by
  course with `fillCourses`) for 2 courses, then `deep`. `deepFrom: 'neighbours'` counts courses from
  the lowest ground within 2 columns. `pairs: true` lays fills two cells wide.
- Shading: `rim` (alpha, theme `ground.rim`) = 1 px line on every top + down the left of `capL`;
  `depthShade` per course past the 2 fills, capped at `depthMax`, in the kit's shade colour
  (`stretchShading`: `ground.kitShades[kit.shade] ?? ground.rock`).
- Free blocks (zone `blocks: [[from, to, topRise, bottomRise, { solid? }]]`, rises over the road, and
  `kind: 'tile'` platforms not `bare`, `depth` default 16) = masses (`drawMass`,
  `tile-masses.js`): one course tall -> `ledgeL`/`ledgeM`/`ledgeR`; taller -> top row `capL`/`top`/`capR`,
  sides `faceL`/`faceR`, inside `fill` (2 courses) then `deep`, last course `underL`/`under`/`underR`;
  `hang` under about 2 columns in 3. Sides are only the first/last column.
- Back walls (`drawBack`): `back` cells over the wall, its `texture` picture over them, then
  `backShade` (kit option) in the shade colour, `cap` (broken course of `top`/`capR` cells over it) and
  `broken` (ends bitten off course by course).
- Rides and exits also take cells of the zone's kit: `fill`/`deep`/`under`/`hang` for the seam under a
  zone on a ride (`ride/seams.js`, `ride/underside.js`), `top` for a sagging floor, `faceL`/`faceR`/
  `capL`/`capR` round a fall's hole and a lift's opening, `under` for a shattering block with no picture.
  **A kit with clear `fill`/`deep` (the plan's boardwalk) shows clear seams on a ride.**
- There is **no separate lip**: whatever lies on the top (plan's E) must be inside the 16 px top cells.

Kit options seen (`{ name, ...shading }`): `rim`, `depthShade`, `depthMax`, `fillCourses`, `shade`,
`backShade`, `deepFrom`, `capRows`, `pairs`.

```js
// BS (G/src/data/backdrops/banteay-srei.js)
tileKits: [
  { name: 'bs-moat', rim: 0.3, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
  { name: 'bs-wall', rim: 0.3, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
  { name: 'bs-burn', rim: 0.2, depthShade: 0.12, depthMax: 0.45 },
  { name: 'bs-terrace', rim: 0.35, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
],
backTextures: ['back-hollow', 'back-gallery', 'shaft-terrace'],
```

The whole stretch (zone span, or from the previous zone's right wall when a ride reaches it) is laid
**once** into its own canvas (`laidStretch`, keyed on `terrain.heights`/`terrain.platforms`) and blitted;
only wall holes, dress lamps and live dress are drawn per frame (`tile-stretches.js`).

### 5.2 Autotile kit (KK): `autotile: true`, `file: 'autotile/kit-auto-<m>'`, 128 x 128/144/176

`AUTO_CELLS` in `G/src/render/tiles/auto-cells.js`:

```js
lipL: [0,0,1], lip: [0,1,4], lipR: [0,5,1], lipOne: [0,6,1],        // drawn ONE ROW ABOVE a top cell
tl: [1,0,1], t: [1,1,4], tr: [1,5,1], colT: [1,6,1], single: [1,7,1],
l: [2,0,2], innerTL: [2,2,1], innerTR: [2,3,1], innerBL: [2,4,1], innerBR: [2,5,1], r: [2,6,2],
c: [3,0,8],
bl: [4,0,1], b: [4,1,4], br: [4,5,1], colB: [4,6,1], colM: [4,7,1],
capL: [5,0,1], capM: [5,1,4], capR: [5,5,1],                          // a one-course ledge (bar)
hang: [6,0,8],                                                         // under undersides, 2 in 3
back: [7,0,8],
c2: [8,0,8],                                                           // odd stones, 1 fill in 6 (`oddStones`)
halfL: [9,0,1], halfM: [9,1,4], halfR: [9,5,1], halfOne: [9,6,1],     // free treads (176 tall atlas)
riserL: [10,0,2], riserR: [10,2,2],                                   // top over a half-block drop
```

The ground, blocks and tile decks of the stretch go into one half-block grid (`auto-grid.js`), each cell's
piece is picked from its neighbours (`auto-pieces.js`: the 3 x 3 block, ledges, pillars, inner corners as
quarters), then the eased depth shade (`auto-depth.js`: from 24 to 72 px under a smoothed surface, up to
`depthMax`), then lips over every open top (`lipOf`) and `hang` under undersides (`auto-over.js`).
A zone may lay other autotile kits by column: `materials: [[from, to, 'kk-earth']]` (all must be
autotile). It is also laid out once as an older kit (`olderLayout`) for rides/falling blocks/backs.
**This is a 1:1 home for the plan's 3 x 3 cut**: A -> `tl t tr / l c r / bl b br`, B's inside ->
`innerTL/TR/BL/BR`, C -> `capL capM capR` (and `halfL halfM halfR`), D -> `single`/`halfOne`, E -> `lip*`
(and it may stand above the walk line), F -> `hang`; `-b` seed variants fill the 4/8-wide runs and `c2`.
Declared as in KK:

```js
const autotileKit = (material, shading) => ({
  name: `kk-${material}`, file: `autotile/kit-auto-${material}`, autotile: true,
  depthShade: 0.16, depthMax: 0.32, ...shading,           // depthShade only switches the shade on
});
tileKits: [autotileKit('earth', { shade: 'earth', oddStones: true }), ...]
```

### 5.3 Block kit (TP, Bokor): `blocks: true` (+ `caps: true`)

`block-<name>.png`: one seamless tile of the wall laid in world space on an 8 px cell grid, courses 16
tall starting with a full mortar row, joints on cell columns (`block-ground.js`, `block-sheet.js`);
`cap-<name>.png`: 8 tall, middle + left end 8 + right end 9 + alone 9 (`block-cap.js`; a 16-tall cap also
carries a grass block). Options: `bricks: { width, course, shifts }` (falling bricks cut from the wall and
**wall holes**, 5.5), `wholeEnds`. Still needs `kit-<name>.png` 128 x 128 for rides/backs/test.

### 5.4 One kit per zone (older and block kits)

`loadedStretch` (`stretch-ground.js`) takes `tiles.kits[zone.tiles.kit]` alone; `layGround` lays every
column and mass from it. Only the autotile path reads `zone.tiles.materials`. Siblings (Phnom Da,
Sambor Prei Kuk) are each building a third format, **strip kits** (`autotile + strip + fringe + mat`:
`fill-<name>.png`, `fringe-<name>.png`, `mat-<name>.png`, `src/render/tiles/strip-*.js`), uncommitted and
with _different_ diffs to the same files (`tile-kits.js`, `auto-*.js`, `tile-stretches.js`,
`tile-dress.js`, `tile-live.js`, `wall-holes.js`): do not build on it until one lands on main.

### 5.5 Back walls, textures and wall holes

Zone spec `backs: [[from, to, topRise, bottomRise, texture?, { cap?, broken? }]]`
(`layoutZoneTiles` -> `placeBack`, `G/src/data/missions/tile-layout.js`); `texture` must be listed in
the backdrop's `backTextures` (`assets/backdrops/<folder>/<texture>.png`), tiled sideways from the wall's
left end with its **bottom row on the wall's bottom**, clipped to the wall. Backs are laid first in the
stretch, behind the ground (BS: `[[720, 816, 64, 16, 'back-hollow']]`; the burn zone's
`[768, 1152, 216, 0, 'shaft-terrace', { broken: true }]` is the hoist's shaft painting continuing down).

Wall holes (`wall-holes.js`, `falling-blocks.js` `wallHoles`/`wallBrickOf`): only for a block kit with
`bricks`. A loose falling block becomes the brick of the ceiling over it, and its hole shows a second
canvas of what lies behind the stretch (gap art, backs, `behind` dress), laid only once a brick falls.
An older or autotile kit's falling block draws its `fallingBlocks` picture instead and leaves no hole.

## 6. Dress, decks, covers: pictures placed by hand

### 6.1 The `dress` table (backdrop) = the road's general picture registry

`loadDress` (`tile-kits.js`): every key loads `place.file ?? place.frames?.[0] ?? 'dress/<key>'`
(`.png` under the folder). **Anything the code looks up by name in `tiles.dress` must be a key here**:
placed dress, cover pictures, tell frames (`tell.sprite`, `tell.flush`), cover stir (`sprung`), gap art,
zone-light `glow` pieces, `daybreak.douse.out`, and the `fallingBlocks` names (`hanger`, `open`, `block`,
`shatter`, `prop`, `propFallen`, `propStone`).

Per-piece options:

| Key                         | Meaning                                                                                  |
| --------------------------- | ---------------------------------------------------------------------------------------- |
| `file`                      | path under the folder without `.png` (default `dress/<key>`)                             |
| `sink`                      | rows sunk into its floor (BS: 2 small, 3 covers, matching their contact shadow)          |
| `anchor: 'left'`            | x is its left edge (else centred)                                                        |
| `behind: true`              | laid behind the ground, in front of the back walls                                       |
| `lift`                      | a hanger's rows up into what it hangs from                                               |
| `lit: [[x, y]]`             | halo lamps on its flames (breathe, flicker 0.4), in its own pixels                       |
| `frames: [files]`, `period` | plays (each placement on its own phase); `wind: true` plays the later half while gusting |
| `awake`, `wakes: 'flush'    | 'sprung'`                                                                                | second picture while the boss is up / after a cover burst |
| `flies: { dx, dy, ticks }`  | unseen until a raider bursts from cover, then flies off playing its frames               |
| `bolts: true`               | runs off when a hero comes within 60                                                     |
| `live: true`                | drawn each frame instead of baked (a still piece in front of a live one)                 |

BS builds its table in two files:

```js
// banteay-srei-dress-pieces.js: plain lists by shadow depth
export const SMALL = [...numbered('moat', 12), ..., 'gate-east', 'lamp-shelf', ...]; // sink 2
export const COVERS = ['hide-straw', 'hide-cart', ...];                                // sink 3
export const FLAT = [...numbered('vine', 3), 'spout', 'beam-falling', 'heron-0', ...]; // no sink
// banteay-srei-dress.js
const animated = (names, period) => ({ file: `dress/${names[0]}`, frames: names.map((n) => `dress/${n}`), period });
const PLACED = {
  torch: { ...animated(frames('torch', 4), 6), sink: 2, lit: [[8, 4]] },
  kingfisher: animated(['kingfisher-0', 'kingfisher-0', 'kingfisher-0', 'kingfisher-1'], 40),
  doves: animated(frames('dove', 7), 5),
  'gantry-moat': { file: 'dress/gantry-moat', anchor: 'left', sink: 2 }, ...
};
export const BANTEAY_SREI_DRESS = {
  ...Object.fromEntries(SMALL.map((n) => [n, { sink: 2 }])),
  ...Object.fromEntries(COVERS.map((n) => [n, { sink: 3 }])),
  ...Object.fromEntries(FLAT.map((n) => [n, {}])), ...LIT, ...PLACED,
};
```

### 6.2 Placing dress in a zone spec

`dress: [[offset, name, where?, lift?]]` (`placeDress`, `tile-layout.js`; `placeDress`/`placeHanger`,
`G/src/render/tiles/tile-dress.js`):

- `where` omitted / a number: stands on the ground under it, raised that many px (negative = into the
  wall face below the walk line: BS `inWall`/`overLip` helpers);
- `'top'`: on the highest surface there (a deck or ledge); `'hang'`: hangs from the underside of the lowest
  block over it (the tallest `name-N` of its kind that ends 24 px clear of the floor, else none);
  `'sky'`: hangs from the screen's top; `'behind'`: on the ground, behind the other pieces.
- Covers come in automatically from `covers: [[at, piece, { width, height, where, tuft }]]` (`coverDress`).
- BS helpers (`20-banteay-srei-dress-kit.js`): `each(name, xs, where)`, `strew(names, [from, to], step,
where)` (nudged so no rhythm shows), `inWall([[x, name, depth]])`, `overLip(xs, names, lengths)`.

### 6.3 Decks drawn from a picture

Backdrop `decks: { <kind>: { file: 'decks/<kind>', walk: <surface row>, sink?: px under a fighter, ride? } }`;
a zone platform `{ at, width, top, kind: '<kind>', solid? }` uses it, centred on its span with row `walk`
on the deck's surface (`tile-decks.js`). `kind: 'tile'` decks are kit masses (`depth`, `bare`).
`PLATFORM_SPRITES` kinds (`G/src/data/platform-sprites.js`, `assets/sprites/platforms/`, legs repeat the
last row) are global: do not reuse their names. The test accepts a kind from `PLATFORM_SPRITES`, the
backdrop's `decks` or `PROP_SPRITES`.

## 7. Air, life and light on black

A scene's `ambient` list is drawn by `drawSceneAir` (`G/src/render/scene/scene-air.js`) per zone, clipped
to the zone's span, with `cameraX` replaced by `cameraX - zone.left` (so `x` in an effect is an offset from
the zone's left wall). Each effect: `{ kind, plane: 'back'|'front'|'over', ... , color?, ride?: false,
withLayers?: true, during?: [from, to] (rides only) }`. `color: 'embers'` draws the kind in another theme
colour. `drawAmbientEffect` skips an effect whose theme colour is missing.

Kinds, their theme colour key and the params they read (`G/src/render/scene/ambient/index.js`):

| kind                                                                                 | colour                   | params                                                                                                                                   |
| ------------------------------------------------------------------------------------ | ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `birds`                                                                              | `bird`                   | `period` (ticks between crossings, a crossing takes min(period, 720)), `y` - a 3-5 bird flock of 5 px silhouettes crossing right to left |
| `bats`                                                                               | `bat`                    | `period`, `y` - 2-4 bats darting, either way                                                                                             |
| `fireflies`                                                                          | `fireflies` [core, halo] | `count`, `drift`, `top`, `bottom`                                                                                                        |
| `butterflies`                                                                        | `butterflies` [...]      | `count`, `top`, `bottom`, `drift`                                                                                                        |
| `motes`                                                                              | `mote`                   | `count`, `drift`, `top`, `bottom`                                                                                                        |
| `leaves`                                                                             | `leaves` [...]           | `count`, `drift`, `wind`, `fleck`                                                                                                        |
| `mist`                                                                               | `mist`                   | `y`, `height`, `drift`, `strength`                                                                                                       |
| `glints`                                                                             | `glints` [...]           | `count`, `top`, `bottom`, `drift`, `seed`, `left`, `span`                                                                                |
| `shafts`                                                                             | `shaft`                  | `shafts: [{ x, width, floor }]`, `slope`, `fade: [top, foot]`, `world`, `drift`, `motes`, `alpha`                                        |
| `smoke`                                                                              | `smoke`                  | `emitters: [{x, y}]`, `tileWidth`, `drift`, `lean`                                                                                       |
| `flames`                                                                             | `flame` [3]              | `emitters`, `drift`, `size`, `round`                                                                                                     |
| `ash`                                                                                | `ash`                    | `count`, `drift`, `wind`, `top`, `bottom`                                                                                                |
| `trickle`                                                                            | `trickle` [light, dark]  | `emitters`, `drops: true` (water drips)                                                                                                  |
| `puddleRings`                                                                        | `glints`                 | `spots: [{ x, y }]`                                                                                                                      |
| `gusts`                                                                              | `gusts`                  | `count`, `speed`, `length`, `top`, `bottom`, `drift`, `alpha`                                                                            |
| `shimmer`                                                                            | `shimmer`                | `emitters`, `width`, `height`                                                                                                            |
| `rain` / `splashes` / `sheen`                                                        | `rain`                   | `count, speed, length, drift, alpha` / `y, perSecond` / `y, height, alpha`                                                               |
| `cloudFlash`, `strike`                                                               | `strike`                 | storm (KK)                                                                                                                               |
| `lightSprites`                                                                       | `shaft` (must exist!)    | `lights: [{ name, x, y, alpha, flicker?, pulse?, width?, height?, parallax?, whenReady? }]`                                              |
| `hideTell`                                                                           | `bird` (+ `hat`)         | none: the straw-hat raider rising behind a cover                                                                                         |
| `steamWisps`, `coneMotes`, `lanternArcs`, `fogTide`, `ghostLights`, `glowSteps`, ... | see index.js             |                                                                                                                                          |

Motion is deterministic: per-particle constants come from `trait(seed, slot)` / `hashInt`, never
`Math.random` (recorded runs replay exactly). `scrollX(baseX, { cameraX, drift })` wraps over a cycle
16 px wider than the view each side.

**Painted life** is dress (6.1): loops (`frames`/`period`: BS kingfisher, frog, heron, fish, flies,
geckos, doves), birds bursting out on a cover flush (`flies`, KK parakeets), beasts lifting heads
(`awake` + `wakes: 'flush'`, KK oxen), a creature fleeing the hero (`bolts`), hanging roots swaying
(`'hang'`/`'sky'` placement). **The plan's dove tell** is a cover tell like Bokor's crow
(`G/src/data/missions/specs/18-bokor-life.js`):

```js
export const CROW_TELL = {
  sprite: 'crow-tell',
  period: 120,
  twitch: 8,
  glintRange: 120,
  burst: 'leaves',
  flush: 'crow-flight',
  flushTicks: 6,
  flushRise: 0.6,
  flees: true,
};
```

`drawCoverTells` (`G/src/render/scene/cover-tells.js`) draws `sprite` frames (frame 0 at rest, the rest
its twitch, every `twitch` ticks from the start of each `period`) centred on the cover's top + `tuft`,
3 rows sunk; while the raider gathers, it shakes through its twitch; on the flush it plays `flush` frames
every `flushTicks`, climbing `flushRise` px a tick. Both names are `dress` keys (frames via `frames`).
Egrets: the lake's flock is a lake sprite (`assets/sprites/lake/egret.png`, `lake-life.js`) for lake
roads only; a wading egret is a dress loop (KK `mt-egret` is a still).

**Light on black (additive)**: backdrop `fx: ['halo-fire', 'pool-torch', ...]` loads
`assets/backdrops/<folder>/fx/<name>.png` (`loadFx`, `G/src/render/scene/ambient/fx-sprite.js`), each also
given a dark edge copy (`FX_COLORS.fxEdge`) for `box.edge`. `drawFx` draws it with
`globalCompositeOperation = box.blend ?? 'lighter'`, so black adds nothing. Uses: a `lightSprites` effect
(`x` from the zone's left wall at the sprite's middle, `y` its top row, `flicker` swing around `alpha`, or
`pulse` ticks per breath; `whenReady` only once the zone's exit is set), the falling blocks' `glow`/`warn`,
carrier `glows`, KK storm effects. Also additive: `glow-halo.png` (the one halo every lamp `lit`/`lights`
breathes in, strength 0.38, `scene-lights.js`), cones (`lights/cones.js`), the grade's `sun`.

BS's lamp kit (`banteay-srei-lights.js`), a pattern worth copying:

```js
const torch = (x, floor) => [
  { name: 'wash-torch', x, y: floor - 62, alpha: 0.7, flicker: 0.18 },
  { name: 'halo-torch', x, y: floor - 65, alpha: 0.85, flicker: 0.2 },
  { name: 'pool-torch', x, y: floor - 6, alpha: 0.8, flicker: 0.15 },
];
const glow = (lights) => ({ kind: 'lightSprites', plane: 'front', lights, ride: false });
const ROAD = 184;
const at = (rise) => ROAD - rise;
```

**Zone lights on the world** (zone spec `lights`, placed by `layoutZoneLights`,
`G/src/data/missions/zone-lights.js`; drawn by `drawZoneLights`, `G/src/render/lights/zone-lights.js`,
after the ground and props, before the fighters), colours from theme `lights`:

```js
{ kind: 'wash', color: 'shade', from, to, topRise = 216, bottomRise = -32, alpha, alphaTo?, litAlpha?,
  litAlphaTo?, blend?: 'multiply', cut?: true }          // cut: the cones are cut out of it
{ kind: 'cone', at, topRise, floorRise, topWidth, floorWidth, slant?: 12, alpha?: [0.16, 0.06], pool?, color?: 'cone' }
{ kind: 'glow', piece: '<dress key>', at, rise }         // a picture centred on its spot, after washes/cones
```

## 8. Rides: exits, carriers, falls, shafts

Zone spec `exit: { kind: 'lift' | 'fall', at, width, ride: ticks, arriveAt?, brace?: 24, midFloor?,
ease?, art: '<ride key>', standAboard?, opening?: true | 'ride' | false, down?, jolt?, board? }`
(`layoutExit`, `G/src/data/missions/exits.js`); the exit's `kit` is the zone's kit. Rides are vertical
only (`rideDirection`: fall or `down` = -1, else +1): **there is no sideways ride** (the plan's ferry is
not an exit kind). Art: backdrop `rides: { <key>: {...} }`, loaded by `loadRides`
(`G/src/render/ride/ride-art.js`); every name is a picture under the folder (`dress/...` allowed).

On the road, `drawExits` (`G/src/render/ride/exits.js`): before the ride the carrier stands at the exit
(lit while waiting + `drawExitCue` style `cue: 'light'|'halo'|'dust'`); a lift is drawn at the top once it
arrived (`ropeTop`, lift opening); a fall: `cracked: true` draws cracks and dust puffs, during the brace
the floor sags 3 px (kit `top` cells), then the hole: `hole` picture over the pit (`holeRise`; `holeAlone`
draws only it) else the pit in the theme's `ride.shaft` colour washed with `ride.wash`, with kit
`faceR`/`faceL`/`capR`/`capL` round it, and a dust burst in `ride.dust`.

During the ride (`drawRide`, `draw-ride.js`): fill with the theme's `ride.shaft` colour -> plates (`shaft.plates: [from, to]`
of its own, else the two zones' plates cross-fading by progress) -> open sky (`openAir`: the zone left's
sky still, the ahead's fading in over `skyFade: [from, to]`) -> shaft `back` layers -> the two zones as
bands (each `drawScene` with `riders: false`, `sky: !openAir`) -> joins (`seams` of kit courses;
`seams: 'under'` skips the course over the lower zone; `holeShaft` tiled down a fall's hole; lift opening
from `opening: { shaft, curb }` pictures or kit caps) -> counterweight -> carrier + heroes (+ fall `slabs`
cut from kit cells) -> `carryFronts` fronts -> ride life -> `events` (`sparks`, `beam`, `arrows`) ->
`ambient` (with `during`) -> shaft `front` layers -> `wash` (darkening `wash * sin(pi * progress)`).

```js
carrier: { name, lit?, top: rowTheHeroesStandOn, ropes?: [x offsets], rope?: picture, ropeTop?, ropeSway?,
           sway?: { amount, period }, dust?, glow?: [x, y], glows?: [{ name, at, size, alpha }],
           frames?: [{ at: progress, name }], slabs?: count },
shaft: { height, endsAtArrival?, arrivalSky?, seams?: true | 'under' | false, plates?: [from, to],
         layers: [{ name, from?: px past the zone left's edge, x?, width?, parallax?: 1, repeat?, front?,
                    rows?, fade?: [inFrom, inTo, outFrom, outTo], drift?, frames?, period?, flies?, lights? }] },
cracked?, hole?, holeShaft?, holeRise?, holeAlone?, opening?: { shaft, curb }, cue?, wash?,
openAir?, kitCourses?, carryFronts?, carryLayers?, skyFade?, ambient?, events?,
```

A ride scrolls `VIEW_HEIGHT + shaft.height` (`rideLayout`); BS's fall shaft is 684 tall (a 9:16 painting
at 0.5 = 384 x 684), its hoist 832. BS `bsFall` uses `carrier: { slabs: 0 }` and its own
`fall-debris`/`fall-embers` front layers instead of kit slabs.

## 9. Other drawn things a builder may touch

- Falling blocks: backdrop `fallingBlocks: { hanger, open, block, shatter, prop, propFallen, propStone,
glow, warn }` (dress keys, `glow`/`warn` fx keys); zone `fallingBlocks: [{ at, trigger, stays? }]`
  (`G/src/render/scene/falling-blocks.js`). BS: `{ shatter: 'beam-falling', glow: 'halo-fire', warn: 'pool-fire' }`.
- Crumbling ledges: cracks + dust in `ride.crack`/`ride.dust` (`crumbles.js`).
- Pools: zone `moats: [[from, to, 'pool']]` + backdrop `poolRipples: true`, theme `pool`; `'air'` gaps may
  show dress `art` (4th element) clipped to the gap (`stretch-behind.js` `drawGapArt`).
- Campfires/oil fires: `FX_SPRITES.campfire` sheet (`campfires.js`), `unseen` ones are painted dress.
- Breakables/fences/planks on the road: mission `lakeProps: '<set>'` -> `LAKE_PROP_SETS`
  (`G/src/data/lake-sprites.js`), sheets in `assets/sprites/lake/` (`ROAD_PROP_SPRITES`, 8 frames
  48 x 30, anchor 24,29). BS borrows `kohKer`.
- End door / way in: `DOORS` (`G/src/data/doors.js`: `file, width, feetY, opening, steps, shownPast?`) ->
  `doors/<file>.png` and `doors/<file>-out.png` in `assets/sprites/props/doors/` (door-sprites.js makes
  `<kind>` and `<kind>Out`); mission `endWall: '<kind>'`, next mission `entry: '<kind>Out'`; documented in
  `assets/sprites/props/README.md`.
- A lake: backdrop `lake: true` loads `lake.png` and `lake-front.png` (painted-backdrop.js); boats in
  `assets/sprites/boats/` (`BOAT_KINDS`, `G/src/data/boats.js`).

## 10. Where the PNGs live (all under `G/assets/`)

| What                                         | Path                                                               | Size seen                                                                                                                     |
| -------------------------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| zone plates                                  | `backdrops/<folder>/<plate>.png`                                   | 504 x 216 (RGB fine)                                                                                                          |
| zone layers / fronts                         | `backdrops/<folder>/<name>.png`                                    | 216 tall; widths in 2.1                                                                                                       |
| older kits                                   | `backdrops/<folder>/kit-<name>.png`                                | 128 x 128                                                                                                                     |
| autotile kits                                | `backdrops/<folder>/<file>.png` (KK `autotile/kit-auto-*.png`)     | 128 x 128 / 144 / 176                                                                                                         |
| block kits                                   | `block-<name>.png`, `cap-<name>.png` (+ `kit-<name>.png`)          | e.g. 96-144 x 64; cap 8 tall                                                                                                  |
| back textures                                | `backdrops/<folder>/<name>.png`                                    | any; bottom-aligned                                                                                                           |
| lamp halo                                    | `backdrops/<folder>/glow-halo.png`                                 | BS 48 x 48                                                                                                                    |
| light on black                               | `backdrops/<folder>/fx/<name>.png`                                 | any                                                                                                                           |
| dress, tells, covers, falling-block pictures | `backdrops/<folder>/dress/<name>.png` (or `file`)                  | any                                                                                                                           |
| decks                                        | `backdrops/<folder>/decks/<kind>.png`                              | any                                                                                                                           |
| ride pictures                                | `backdrops/<folder>/<name>.png`                                    | shaft layers 384 wide (BS `fall-shaft` 384 x 684, `shaft-terrace` 384 x 832); `shaft.plates` is supported but no road uses it |
| platform sprites                             | `sprites/platforms/<file>.png`                                     | 80 wide, 2x density                                                                                                           |
| doors                                        | `sprites/props/doors/<file>.png`, `-out.png`                       |                                                                                                                               |
| road breakables                              | `sprites/lake/<file>.png`                                          | 8 frames of 48 x 30                                                                                                           |
| fx strips                                    | `sprites/fx/<name>.png` (`FX_SPRITES`, `G/src/data/fx-sprites.js`) | frames at 2x                                                                                                                  |

Docs to touch: `assets/backdrops/README.md` stops at the Bayon (no tile road is in it; optional);
`assets/sprites/*/README.md` for any sprite (siblings updated enemies, fx, lake, props); the game's
`README.md` mission paragraph, `index.html` meta descriptions and `game.json` `description` ("twenty
painted missions") - siblings edit the same lines (merge conflicts).

## 11. What tests check on the art

- `test/unit/data/backdrops.test.js`: `PAINTED_BACKDROPS` keys == `PAINTED_THEMES` keys; each used by a
  mission; road-wide `layers` 216 tall, >= 256 wide, 0 < parallax < 1; road-wide `fronts` 216 tall,
  > = 256 wide, parallax > 1; road-wide `ambient` effects on `back`/`front` and draw within 1800 ticks.
  > (Zone scene layers of a tile road are **not** size-checked; `zone-scenes.test.js` covers only
  > cross-section roads and asserts that list is exactly `['tonleSap', 'phnomKulen']`.)
- `test/unit/data/tile-road-scenes.test.js` (every road with `tileKits`): every zone's scene has a
  `plate` and its kit is in `tileKits`; every plate, layer, front, `backTextures` entry, deck `file` and
  `dress` entry (`file ?? dress/<key>`) exists; each kit's atlas (`kit.file ?? kit-<name>`) is **128
  wide** and **128 tall** (autotile: 128, 144 or 176); every zone dress name is a `dress` key.
  Not checked: `fx/`, ride pictures, `glow-halo.png`, frame files beyond the first.
- `test/unit/data/tile-road-rules.test.js`: every walked surface a multiple of 8 off `GROUND_Y`; every
  lock wave on a level run >= 112; boss floor level >= 112 around its middle; `tile` deck widths a
  multiple of 16; picture decks registered; every deck within 56 of the footing beside it (48 reach).
- `test/integration/render/scenery.test.js`: the first zone's plate is drawn, its kit is listed, no
  `ground.png`; the frame at tick 90 differs from tick 2 for **every** mission (the first zone needs
  moving air).
- `test/unit/data/missions.test.js`: the theme order list (append `bengMealea` after the siblings').
- Pixel tests read PNGs with `test/support/png-alpha.js`: 8-bit, non-interlaced, **RGBA (type 6) or
  indexed (type 3) with tRNS only** (RGB plates can only be size-checked with `png-size.js`). Per-mission
  pixel tests exist (TP block tiles opaque + mortar rows; Tonle Sap no sliced edges), none general.
- Lint (`npm run check`): no hex outside `src/art/` (Stylelint/`local/no-raw-hex`), files <= 150 lines,
  functions <= 40, complexity 10, depth 3, 4 params.

## 12. One complete zone, exactly as written: Banteay Srei's Moat Causeway

Backdrop (`G/src/data/backdrops/banteay-srei.js`) - the kit and backs it uses are in 5.1; `poolRipples:
true`. The scene (`banteay-srei-scenes.js`):

```js
const far = (name, extra = {}) => ({ name, parallax: 0.12, fade: true, ...extra });

// the plumes lean left, away from the sun; each picture's plumes stand on their fires by row 172
const smoke = (name, parallax = 0.1) => ({
  name,
  parallax,
  order: 0.11,
  fade: true,
  plume: { foot: 172, lean: 7, sway: 2, period: 320 },
});

const mid = (name) => ({ name, parallax: 0.25, fade: true, ride: false });
const near = (name) => ({ name, parallax: 0.45, fade: true, ride: false });

const MOAT_CUT = 1302;

const gatePillars = (name, cut) => ({
  name,
  parallax: 1,
  anchor: 'zone',
  shiftX: cut - 224,
  once: true,
  uncut: true,
  order: 2,
  ride: false,
});

export const BANTEAY_SREI_SCENES = {
  moat: {
    plate: { name: 'back-first-light', parallax: 0.03 },
    grade: { multiply: ['firstLight', 0.14], sun: ['sunRim', 0.06] },
    layers: [
      smoke('moat-smoke'),
      far('moat-far'),
      {
        name: 'moat-water',
        parallax: 0.2,
        fade: true,
        ride: false,
        ripple: { top: 170, amount: 1, period: 80 },
      },
      mid('moat-mid'),
      // the mist lies on the water behind the causeway, not over the stones
      { name: 'moat-mist', parallax: 0.3, drift: -0.15, fade: true, ride: false },
      near('moat-near'),
      gatePillars('wall-pillars', MOAT_CUT),
    ],
    fronts: [{ name: 'moat-front', parallax: 1.3 }],
    cutAt: MOAT_CUT,
    ambient: MOAT_AIR,
  },
  // wall, burn, terrace, court ...
};
```

Its air (`banteay-srei-air.js`) and lights (`banteay-srei-lights.js`):

```js
const HIDE_TELL = { kind: 'hideTell', plane: 'front' };

export const MOAT_AIR = [
  { kind: 'glints', plane: 'back', count: 8, top: 176, bottom: 200, drift: 0.2, seed: 3 },
  { kind: 'bats', plane: 'back', period: 640, y: 64 },
  { kind: 'birds', plane: 'back', period: 520, y: 40 },
  { kind: 'fireflies', plane: 'front', count: 7, drift: 1.1, top: 120, bottom: 176 },
  MOAT_GLOW,
  HIDE_TELL,
];

export const MOAT_GLOW = glow([
  lamp(-70, at(0) - 3),
  ...torch(320, at(16)),
  ...torch(548, at(16)),
  ...torch(820, at(16)),
  ...torch(990, at(32)),
  ...torch(1132, at(32)),
  lamp(470, at(16) - 14, 0.8),
  pool(-70, at(0)),
  pool(336, at(16)),
  pool(470, at(16), 0.8),
  dawn(1070, at(32)),
]);
// lamp = (x, y, alpha = 0.7) => ({ name: 'halo-lamp', x, y: y - 11, alpha })
// pool = (x, floor, alpha = 0.6) => ({ name: 'pool-torch', x, y: floor - 4, width: 40, height: 8, alpha, flicker: 0.15 })
// dawn = (x, floor, tall = false) => ({ name: tall ? 'shaft-dawn-140' : 'shaft-dawn-96', x,
//          y: floor - (tall ? 136 : 92), alpha: 0.6, flicker: 0.16 })
```

Theme entries it reads (`G/src/art/painted-themes/banteay-srei.js`): `grade.firstLight '#b8d0d0'`,
`grade.sunRim '#ffd8a0'`, `ambient.glints`, `.bat`, `.bird`, `.fireflies`, `.shaft` (for `lightSprites`),
`.hat` (for `hideTell`), `pool`, `ground.rim`. The zone spec
(`G/src/data/missions/specs/20-banteay-srei-moat.js`) picks the scene and kit and places its dress:

```js
export const MOAT_CAUSEWAY = {
  label: 'Moat Causeway',
  scene: 'moat',
  screens: 3,
  tiles: 'bs-moat',
  ground: [
    [-300, 0],
    [296, 0],
    [296, 8],
    [312, 8],
    [312, 16],
    [960, 16],
    [960, 24],
    [976, 24],
    [976, 32],
    [1152, 32],
  ],
  moats: [
    [560, 592, 'pool'],
    [640, 672, 'pool'],
    [720, 768, 'pool'],
    [800, 856, 'pool'],
  ],
  platforms: [
    { at: 96, width: 48, top: 40, kind: 'tile', depth: 16 },
    { at: 408, width: 64, top: 48, kind: 'bsLintel64Low' },
    { at: 632, width: 40, top: 48, kind: 'bsHangDeck40' },
    { at: 720, width: 48, top: 16, kind: 'bsPlankBridge', solid: true },
    { at: 808, width: 40, top: -4, kind: 'bsBoat', solid: true },
    { at: 920, width: 48, top: 56, kind: 'tile', depth: 16 },
  ],
  covers: [cover(150, 'straw'), cover(250, 'cart'), cover(884, 'boat')],
  dress: MOAT_DRESS,
  // breakables, waves ...
};
// 20-banteay-srei-moat-dress.js (excerpt)
const CAUSEWAY = [
  [400, 'posts-run', 'behind'],
  ...each('torch', [320, 548, 820, 990, 1132]),
  ...strew(['moat-10', 'moat-0', 'moat-11', 'moat-5', 'moat-10'], [330, 552], 24),
  [1080, 'gate-east', 'behind'],
  ...each('moat-10', [420, 456], 'top'),
];
const FACES = [
  ...overLip(
    [340, 404, 498, 600, 700, 880, 1000, 1100],
    ['vine-1', 'vine-0', 'vine-2'],
    [30, 20, 40],
  ),
  ...inWall([
    [372, 'spout', 40],
    [1294, 'seam-pilaster', 73],
  ]),
];
const SPAN = [
  [616, 'kingfisher', 22],
  ...each('lotus-pad-0', [568, 652, 742, 818], 146), // raised to the pool's water, 12 under the road
  [784, 'heron'],
  [620, 'gantry-moat', 'behind'],
];
export const MOAT_DRESS = [...DIKE, ...CAUSEWAY, ...FACES, ...SPAN];
```

Note the torches are placed twice on purpose: the picture as dress (`torch`, `lit` halo) and the light
as `lightSprites` at the same x in the scene's air.

## 13. Risks

- Older 128 x 128 kit = one kit per zone, no lip above the walk line, `hang` only under masses; the
  plan's mixed-ground zones and its E/F strips fit the autotile format better (5.2). Decide before cutting.
- Boardwalk with clear `fill`/`deep`: ride seams and fall holes take those cells (5.1).
- `lightSprites` and `hideTell` silently vanish without `ambient.shaft` / `ambient.hat`+`bird` in the theme.
- Two sibling worktrees rewrite `src/render/tiles/*`, `ride/*`, `scene/*`, and all three touch
  `backdrops/index.js`, `painted-themes/index.js`, `missions/index.js`, `doors.js`, `door-sprites.js`,
  `fx-sprites.js`, `lake-sprites.js`, `missions.test.js`, README/index.html/game.json: expect conflicts.
- No ride goes sideways: the rope ferry needs a lake/boat lane or new code, not an `exit`.
