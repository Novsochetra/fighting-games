# How a mission is defined and wired into Steel & Dust (notes for building Beng Mealea)

Read on 2026-12-22 from this worktree (`claude/beng-mealea-f2577c`, at 745beed1, v1.28.7, 20 missions).
Paths are under `apps/web/games/steel-and-dust-2/` unless they start with `apps/`, `docs/`, `tools/` or
`concepts/`. "Offset" always means world px from the zone's left wall; "rise" means world px above
the road line.

## 0. The ten things most likely to bite

1. **There is no vertical camera.** `src/sim/stage/camera.js` moves `camera.x` only. Every zone is
   one fixed 384 x 216 window; only a ride (`exit`) shows vertical travel. See section 6.
2. **Mission number = position in `MISSION_SPECS`.** On this branch Beng Mealea appended after
   Banteay Srei is **mission 21**, not 24. Announcer clips, title card, saved runs, leaderboard,
   boss HP and the "entry = previous road's door" test all follow the position. The `24-` file
   prefix is only a name. See section 7.
3. **The Bayon must stay the longest road** (`test/unit/data/missions.test.js`:
   `MISSIONS[BAYON].length === max`). Bayon = **7476**. The plan's zones 3 + 2 + 3 + 3 + 3 + boss
   lay out to 300 + 5760 + 5 x 300 = **7560**, 84 too long. Shave 0.25 screen somewhere (e.g. the
   Causeway at `screens: 2.75` gives 7464) or change that test on purpose.
4. **Entry door test.** `missions.test.js` and `props-layout.test.js` require
   `entry === MISSIONS[i-1].endWall + 'Out'` (or `+ 'Broken'` after a gate). On this branch that
   is `'banteaySreiDoorOut'`. Both siblings (Phnom Da, Sambor Prei Kuk) use exactly that stand-in.
   The plan's Preah Khan door (`pk-door-end`) can only come in after Preah Khan is merged.
5. **Lake zones are fenced by tests to the Tonle Sap**: `lakes.test.js` (`['tonleSap']`),
   `landings.test.js`, `lake-obstacles.test.js` (drift/gyro only on the Tonle Sap),
   `missions.test.js` (every wave of a lake zone must be `boatIn`, every boatIn on a lake). Both
   siblings are adding a rope ferry right now (Phnom Da `pdFerry` with `ropeAt`/`rope`/`calm`,
   poled `pdPunt`/`pdLongboat`; Sambor Prei Kuk `spRaft`, `spCanoe` with `quiet`/`wake`/`raceSpeed`)
   in `src/data/boats.js`, `lakes.js`, sim `boats`/`raider-boats`. Expect three-way merge
   conflicts there; build the Beng Mealea raft on whichever lands first.
6. **Plain moats are listed by name** (`moat-rules.test.js`: Angkor Wat, 3 x Tonle Sap, Phnom
   Kulen). A plan "breach" that swallows raiders is a plain moat `[from, to]` and needs that test
   changed; `'pool'` and `'air'` gaps are not on the list.
7. **Every zone of a tile road needs `tiles` and a scene with a `plate`**
   (`tile-road-scenes.test.js`), the lake zone included, and every walked surface must be a
   multiple of 8 (`tile-road-rules.test.js`).
8. **Crates must land on level ground** (`terrain-rules.test.js`, every mission): spots are
   `zone.left - 120` before every zone not reached by a ride and `zone.left + 444` in every zone of
   2+ screens; only every other spot survives (rations only), but keep +-12 px level at all of them.
9. **Solid ceilings stop jumps.** A hero's head is 30-32 px over his feet and a jump peaks 56 px:
   a `solid` block less than ~88 px over the floor bumps every jump. The plan's Passages vault at
   +96 over a +32 floor (64 clear) must be drawn with non-solid blocks except where a squeeze is
   meant.
10. **Spec helpers: keep your own.** The tour's save server (`apps/server/src/dev/scene/
mission-files.js`) treats every spec file a mission imports from the same `specs/` folder as
    part of that mission. Importing `17-koh-ker-ground.js` (`groundOf`) or
    `20-banteay-srei-dress-kit.js` would pull Koh Ker's or Banteay Srei's file into Beng Mealea's
    edits. Copy what you need into a `24-beng-mealea-kit.js`; import shared helpers only from
    `../ground-shapes.js`, `../ambushes.js` (outside the folder, never edited).

## 1. Units, rows and the view

`src/config.js`:

```js
export const VIEW_WIDTH = 384; // world px, one screen
export const VIEW_HEIGHT = 216;
export const GROUND_Y = 184; // the road line: rise 0
export const RENDER_SCALE = 2; // the canvas is 768 x 432
```

- `y = GROUND_Y - rise`. Rise 0 is row 184; the screen's top row 0 is rise 184; its bottom row 216
  is rise -32.
- 1 w (the plan's unit) = 1 world px = 2 canvas px. Tile kits are 16 w blocks; a tread is 8 w
  (`STEP_UP = 8` in `src/sim/stage/terrain.js`: walkable without a jump; anything taller is a wall,
  `isWall`).
- Hero: standing body 32 tall (`STANDING_SHAPE = [6, 32, 12, 32]`, `src/sim/combat/boxes.js`),
  head 30 for ceilings (`HEAD`, `src/sim/fighters/ceilings.js`), jump `vy -6.6`, `GRAVITY 0.3`,
  peak 56 px (`JUMP = 56` in `tile-road-rules.test.js`), running jump clears 48 (moat-rules).
- Raiders hop faces up to 48 (`HOP_REACH`, `src/sim/brains/enemy/hop.js`, peak 53); a `roof`
  deck they leap from under, however high.
- HUD: top bar 28 px across the width (`TOP_BAR_HEIGHT`), lives box to row 46 on the left
  (`HUD_BOTTOM`, `src/render/hud/top-bar.js`).

## 2. The mission spec

The real Banteay Srei (`src/data/missions/specs/20-banteay-srei.js`):

```js
export const BANTEAY_SREI = {
  name: 'Banteay Srei', // title card sub line, share text, tests by name
  theme: 'banteaySrei', // key into PAINTED_BACKDROPS and PAINTED_THEMES: the de facto id
  boss: 'pheh', // ENEMY_TYPES key; must equal zones.at(-1).boss
  reinforcements: ['lurker', 'firepot', 'mantlet'], // kinds a war horn / raider calls in
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'], // cycled over crate spots
  props: [], // vestigial: layoutMission overwrites `props`
  lakeProps: 'kohKer', // LAKE_PROP_SETS key (src/data/lake-sprites.js): jars, fence, planks art
  entry: 'kohRongDoorOut', // PROP_SPRITES key of the way in, behind the start (x = 10)
  entryAtDawn: true, // entry's `Out` -> `DawnOut` (needs a DOOR_SPRITES line + png)
  endWall: 'banteaySreiDoor', // DOORS key (src/data/doors.js) or a wall with a `Broken` sprite
  zones: [MOAT_CAUSEWAY, GATE_WALL, BURNING_GALLERIES, LIBRARY_TERRACES, SANCTUARY_COURT],
};
```

Every mission-level key in use (`node` dump over `MISSION_SPECS`):

| key                                                            | used by           | meaning                                                                                                                        |
| -------------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `name theme boss reinforcements crates entry endWall zones`    | all 20            | required                                                                                                                       |
| `props`                                                        | 11-20             | always `[]`, ignored                                                                                                           |
| `lakeProps`                                                    | 14,15,17-20       | which sheets the breakables, fences and falling planks are drawn from (default `'lake'`)                                       |
| `pieces`                                                       | 14,15             | `[{ kind, zone, at }]` set pieces drawn as props, feet on the road (Ta Prohm's trunk `{ kind: 'tpTrunk', zone: 2, at: 1500 }`) |
| `entryAtNight` / `entryInMist` / `entryAtDusk` / `entryAtDawn` | 13 / 18 / 19 / 20 | swap the entry sprite to `NightOut`/`MistOut`/`DuskOut`/`DawnOut` (`ENTRY_LIGHTS`, `props-layout.js`)                          |
| `shakeOverscan`                                                | 17                | widen shaken layers so no still sky shows at the edges (`src/render/camera-transform.js`)                                      |

`MISSIONS = MISSION_SPECS.map(layoutMission)`; a laid mission is the spec plus `index`, `number`
(`index + 1`), `length`, laid `zones`, `terrain`, `crates`, every road prop list (`kegs`, `covers`,
`fallingBlocks`, ...), `boats`, `landings`, `props` (entry, pieces, end wall), `wayIn`, `wayOut`.

## 3. How `layoutMission` lays the road (`src/data/missions/layout.js`)

```js
const FIRST_ZONE = 300; // first zone's left wall
const ROAD = 300; // road between two zones, always, even when a ride skips it
const LEAD_IN = 110; // a zone starts once the lead hero is this far past its left wall
const FOLLOW_LEAD = Math.round(VIEW_WIDTH * 0.58); // 223
```

- Zone `left` = 300 for the first, then previous `right + 300`. `right = left + screens * 384`
  (`screens` may be fractional: 2.5, 2.75, 3.5); a boss zone is always 1 screen.
- `length` = last zone's `right`. Late roads: Ta Prohm 5040, Preah Vihear 5232, Koh Ker 6492,
  Bokor 6492, Koh Rong 6300, Banteay Srei 6108; the Bayon 7476 is the maximum allowed.
- `zone.at` = `left + 110` (or `left` when `bossWaitsAt`); `label` defaults to `Zone N-k`.
- Waves: a plain array is `{ kinds, ambush: null }`; a wave with no `at` is spread evenly from
  `zone.at` to `right - 223`; `at` is an offset; the **last wave of a zone is the lock wave**
  (`lock: true`).
- Crates: spots before every zone not reached by a ride (`left - 120`) and in each 2+ screen zone
  (`left + 384 + 60`), `items[i % n]`, kept only if `'ration'` (weapon crates are off) and not over
  water. Real result for Banteay Srei: `180@0 1632@32 3648@0 5604@16` (x@rise).
- Terrain is laid only if some zone has `ground`, `platforms`, `moats`, `gullies` or `lake`;
  otherwise `FLAT_TERRAIN` (no height table).
- Order: `layoutZones` -> `layoutExits` -> `layoutTerrain` -> `layoutProps` -> `layoutCrates`,
  `layoutRoadProps` (hazards-layout.js), `layoutBoats`, `layoutLandings`, `layoutWayIn/Out`.

## 4. The zone spec: every key

Keys in use across the 20 specs, and which missions use them:

```
screens ground waves platforms boss label     everywhere
scene 13-20   tiles blocks dress exit 15-20   backs 15,17-20   covers 17-20   lights 15,17,18
moats 11,13,15-17,19,20   gullies 14   shallows 17   materials 17
breakables 13-20   fences 13-15,17   fallingPlanks 13,14   fallingBlocks 15,17,20
timberProps 15   rootStrikes 15   wind 16   crumble 16   oilFires 20
trees nests 1-3,5,6   kegs 4   campfires 4,19   quicksand 7   hammers conveyors vents 8
boulders spikeTraps 9   towers slabs 12
lake piers drift gyro boats raft 13
bossWaitsAt 19,20   bossBounds dust turnRaiders 19
```

### 4.1 Identity and look

| key         | shape                           | example                                  | notes                                                                                                       |
| ----------- | ------------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `label`     | string                          | `'Moat Causeway'`                        | HUD, tour, tests by label                                                                                   |
| `scene`     | key of `backdrop.scenes`        | `'moat'`                                 | far `plate`, `layers`, `fronts`, `grade`, `ambient`, `cutAt` live in `src/data/backdrops/<theme>-scenes.js` |
| `screens`   | number                          | `3`, `2.5`, `3.5`                        | ignored on a boss zone                                                                                      |
| `tiles`     | kit name in `backdrop.tileKits` | `'bs-moat'`                              | lays the ground from `assets/backdrops/<folder>/kit-<name>.png` (`layoutZoneTiles`, tile-layout.js)         |
| `materials` | `[[from, to, kit]]`             | Koh Ker moat `[[-300, 112, 'kk-earth']]` | a stretch laid in another kit                                                                               |

### 4.2 `ground`: the height table (`src/data/missions/terrain.js`)

A list of `[offset, rise]` corners joined by straight lines; the same offset twice is a sheer step
whose new height starts on that column. Offsets may be negative to reach back over the 300 px road
before the zone. Columns no zone touches stay at rise 0. `groundAt(terrain, x)` reads it; past the
road's end it holds the last value.

```js
// Banteay Srei Gate Wall: the road before it at 32, down 8-steps to 16, up to the wall-walk at 80
ground: [[-300, 32], [16, 32], [16, 24], [32, 24], [32, 16], [272, 16], [272, 32], [304, 32],
  [304, 48], [336, 48], [336, 64], [368, 64], [368, 80], [592, 80], [592, 16], [640, 16], ...,
  [720, 16], [1152, 16]],
```

- The next zone's first point at `-300` sets the road between: start it at the height the last
  zone ended on (Gate Wall starts `[-300, 32]` because the Causeway ended `[1152, 32]`).
- The first 300 columns of the mission must stay at rise 0 (`terrain-rules.test.js`: level 0..300,
  `groundAt(0) === 184`), so the first zone's ground starts `[-300, 0]`.
- Shapes (`src/data/missions/ground-shapes.js`, each starts and ends at rise 0): `mound(from, to,
rise, slope)`, `bank(from, to, rise)`, `ramp(from, to, rise)`, `stairs(from, [[w, rise]...])`,
  `terrace(from, to, rise, slope)`, `ledge(from, to, rise, slope)`, `contour(from, [[run, rise]...])`,
  `dais(from, steps)`. Tile roads write corners by hand (or Koh Ker's `groundOf('x r  x r ...')`
  string reader, `17-koh-ker-ground.js`; copy it, do not import it).
- A ride-reached zone may wall off the road before it: Ta Prohm Root Tunnels `[-300, 216], [0, 216],
[0, 0]` (a wall over the screen top, never walked), Gallery Roof `[-300, 120], [0, 120], [0, 48]`.
- Painted (non-tile) roads are held to rise <= 40 and walls <= 24 (`terrain-rules.test.js`); tile
  roads are not, but every walked column must be a multiple of 8.

### 4.3 `platforms` (decks)

```js
{ at, width, rise | top, kind, depth?, solid?, bare?, hung?, legsUp?, roof? }
```

- `rise`: over the ground under its left end; `top`: over the road line (`y = GROUND_Y - top`).
  Tile missions use `top`.
- `kind`: `'tile'` (drawn from the zone's kit; width a multiple of 16), a `PLATFORM_SPRITES` key
  (`src/data/platform-sprites.js`), a key of the backdrop's `decks` (Banteay Srei's `bsLintel64Low`,
  `bsHangDeck40`, `bsBoat`), or a `PROP_SPRITES` key (Ta Prohm's `tpTrunk`).
- `solid: true` -> `afloat`: nobody drops through (a bridge, a boat, the trunk). `bare: true`: drawn
  by the block it stands on, not by itself. `depth`: a tile deck's thickness. `hung`: Koh Rong's
  pallet hung on a rope (`hung: 60`). `legsUp`: legs stop that far over the ground. `roof: true`: a
  road over another road; raiders under it leap up through it (Ta Prohm Gallery Roof `{ at: 796,
width: 208, top: 96, kind: 'tile', bare: true, roof: true }` over a gallery walked at +16).
- A deck over an `'air'` gap measures `rise` from the gap's bed: Preah Vihear's `overAir(rise)`
  (`16-preah-vihear-air.js`). With `top` you avoid that.
- Rules (`tile-road-rules.test.js`): the deck's top within 56 px of the highest footing within 48 px
  of its ends (ground, or a lower deck).

Real examples: Banteay Srei moat `{ at: 720, width: 48, top: 16, kind: 'bsPlankBridge', solid: true }`,
`{ at: 808, width: 40, top: -4, kind: 'bsBoat', solid: true }` (a boat moored below the road line),
`{ at: 96, width: 48, top: 40, kind: 'tile', depth: 16 }`.

### 4.4 `blocks` (overhangs, ceilings) and `backs` (walls behind) (`tile-layout.js`)

```js
blocks: [[from, to, topRise, bottomRise, { solid }?]]     // kit stone standing free of the ground
backs:  [[from, to, topRise, bottomRise, texture|null, { cap, broken }?]]
```

- A block's top above the view (`topRise` 216 or 248) makes a ceiling; `solid: true` stops a
  rising head (`layoutCeilings` -> `terrain.ceilings`, `bumpCeiling`). Ta Prohm's squeeze:
  `[592, 736, 216, 64, { solid: true }]` over a floor at 16 = 48 clear.
- Banteay Srei Gate Wall: `blocks: [[720, 816, 80, 64]]` (a wall-walk's broken end, 16 thick) over
  `backs: [[720, 816, 64, 16, 'back-hollow']]` (a hollow you walk into under it), plus a `bare`
  tile deck `{ at: 720, width: 96, top: 80, kind: 'tile', bare: true }` that is its walk surface.
- Burning Galleries: roof blocks with gaps one tile wide (fire shows through), and two beams above
  the view `[152, 184, 248, 232]` that its `fallingBlocks` drop from.
- `backs` texture names must be listed in the backdrop's `backTextures`.

### 4.5 Water and gaps (`moats.js`, `lakes.js`, `hazards-layout.js`)

| key        | shape                     | example                                  | behaviour                                                                                                                                                          |
| ---------- | ------------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `moats`    | `[from, to]`              | Angkor Wat, Tonle Sap                    | water under the screen bottom (`MOAT_LEVEL = 224`); a body in it is out; listed by name in `moat-rules.test.js`, <= 48 wide, level banks, clear of the lock screen |
| `moats`    | `[from, to, 'pool']`      | BS `[560, 592, 'pool']`                  | water seen just under the road (`POOL_LEVEL = 196`), between piers                                                                                                 |
| `moats`    | `[from, to, 'air', art?]` | Ta Prohm `[572, 636, 'air', 'gap-deep']` | open air; shows far scenery (or `art`); no splash                                                                                                                  |
| `gullies`  | same as moats             | Kulen `[[320, 360]]`                     | the hero can walk off its edge                                                                                                                                     |
| `shallows` | `[[from, to]]`            | Koh Ker `[[128, 576], [608, 1104]]`      | ground standing in seen water                                                                                                                                      |
| `lake`     | `[from, to]`              | Tonle Sap `[60, 1476]`                   | open water bank to bank (`LAKE.level = 196`); see 4.11                                                                                                             |

### 4.6 `dress` (tile roads only; `placeDress`)

`[offset, name, where?, lift?]`, `name` a key of the backdrop's `dress`:

- no `where`: on the ground; a number: raised that many px (negative sinks it into the wall:
  Koh Ker `inWall('tier-niche', [[760, 44]])` -> `[760, 'tier-niche', -44]`),
- `'top'`: on the highest surface there (a deck); `'hang'`: from the underside there; `'sky'`:
  from the top of the screen; `'behind'`: on the ground behind the other pieces, in front of backs;
  `lift`: extra px for a word placement (the tour's editor writes it).
- Covers are added to the dress automatically (`coverDress`).
- Banteay Srei's kit helpers (`20-banteay-srei-dress-kit.js`): `each(name, xs, where)`,
  `strew(names, [from, to], step, where)` (nudged so no rhythm shows), `inWall`, `overLip`.

### 4.7 `covers` and hiding waves (`covers-layout.js`, `ambushes.js`)

```js
covers: [[offset, piece, { width, height, where?, tuft?, stir?, sprung?, rise? }]]
// BS: export const cover = (at, name) => [at, ...COVERS[name]];
//     COVERS.cart = ['hide-cart', { width: 42, height: 40 }]
waves: [{ ...hideIn(['lurker', 'knife', 'grunt', 'sling'], { cover: 250, tell: DUST_TELL }), at: 200 }]
```

- `cover` is the offset of one of the zone's covers, or an array of offsets (one picked each
  play). The first raider hides; the rest walk in.
- A tell (`20-banteay-srei-tells.js`): `{ sprite: 'tell-dust', twitch: 10, period: 120,
glintRange: 120, burst: 'grit', flush: 'tell-burst', flushTicks: 8, drops: true }`
  (`flees`, `stir`/`sprung` on Koh Rong).
- Rules (`missions.test.js`): no ambush in a boss zone; a lock wave may ambush only by `hide` or
  `boat`; ambush counts per road are listed literally (`...Array(8).fill(['Banteay Srei', 'hide'])`).

### 4.8 `waves`

| form                                                                                     | example                                                           |
| ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| `['knife', 'sling']`                                                                     | spread                                                            |
| `{ kinds, at }`                                                                          | BS `{ kinds: ['knife', 'mantlet', 'firepot', 'knife'], at: 430 }` |
| `{ kinds, at, from: 'left' \| 'right' }`                                                 | Ta Prohm `{ kinds: ['shield'], at: 610, from: 'right' }`          |
| `dropIn(kinds)` / `burrowIn(kinds)` / `boatIn(kinds)` / `hideIn(kinds, { cover, tell })` | `src/data/missions/ambushes.js`                                   |

Max 4 kinds a wave; every kind must exist in `ENEMY_TYPES`, every enemy type must appear somewhere
(`missions.test.js`). `dropIn` only on a road whose backdrop has `canopy` or `perches`. A tile
road's lock wave must start on a level run of 112 px (`tile-road-rules.test.js`).

### 4.9 `lights` (`zone-lights.js`; colours from `PAINTED_THEMES[theme].lights`)

```js
{ kind: 'cone', at, topRise, floorRise, topWidth, floorWidth, alpha: [top, floor], pool }
{ kind: 'wash', color, from, to, topRise = 216, bottomRise = -32, alpha, alphaTo?, litAlpha?,
  litAlphaTo?, blend?, cut? }
{ kind: 'glow', piece, at, rise }   // a dress picture laid over the washes (a lamp's pool)
```

Ta Prohm tunnels (`15-ta-prohm-tunnel-lights.js`): a `'dark'` wash over the whole zone with
`cut: true`, cones under each ceiling hole, amber washes at lamps, a wash that brightens when the
exit is lit (`litAlpha`). Koh Ker tiers (`17-koh-ker-tiers-light.js`): shade washes, `glow`
pools. Shadows and contact shadows there are dress pieces (`shade-48`, `contact-16`).

### 4.10 Hazards and road props (`hazards-layout.js`, `root-hazards-layout.js`, ...)

| key                                                            | shape                                                                            | real example (mission)                                                                                                  |
| -------------------------------------------------------------- | -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `breakables`                                                   | `[offset, kind, 'top' \| raise?, lift?]`                                         | BS `[120, 'jar', 'top']`, `[348, 'crate']`                                                                              |
| `fences`                                                       | `[offset]` (stakes to break)                                                     | Koh Ker `[1092]`, Ta Prohm root curtain `[660]`                                                                         |
| `fallingPlanks`                                                | `[offset]` middles of gaps they bridge                                           | Tonle Sap `[322]` over `moats: [[300, 344]]`                                                                            |
| `fallingBlocks`                                                | `[{ at, trigger, stays? }]`                                                      | Ta Prohm `{ at: 208, trigger: 140, stays: true }` (becomes a step); falls from the lowest block over it or the view top |
| `timberProps`                                                  | `[{ at }]`                                                                       | Ta Prohm `[{ at: 938 }]`: one blow drops its block                                                                      |
| `rootStrikes`                                                  | `[{ at, every, first, glow? }]`                                                  | Ta Prohm roof `{ at: 1120, every: 260, first: 120, glow: 'amber' }`, during the last wave                               |
| `crumble`                                                      | `{ platform, block, below, warn }`                                               | Preah Vihear edge `{ platform: 0, block: 0, below: 0.5, warn: 120 }` (boss phase two)                                   |
| `wind`                                                         | `{ strength, period, gust, warn, cover: [[from, to]] }`                          | Preah Vihear causeway                                                                                                   |
| `campfires`                                                    | `[offset]` or `[offset, raise]`                                                  | Koh Rong hill `[570]`, Raider Camp `[520]`                                                                              |
| `oilFires`                                                     | `[offset]` (campfire flames, not drawn)                                          | BS `[500, 600, 680]`                                                                                                    |
| `kegs`                                                         | `[offset]`                                                                       | Raider Camp `[420, 650]`                                                                                                |
| `hammers`                                                      | `[offset]` (Iron Works steam drop hammer, its own fx art, `src/data/hammers.js`) | Iron Works `[370]`                                                                                                      |
| `conveyors`                                                    | `[{ at, segments, direction }]`                                                  | Iron Works `{ at: 830, segments: 2, direction: -1 }`                                                                    |
| `trees nests spikeTraps boulders quicksand vents slabs towers` | `[offset]`                                                                       | forests, desert, Bayon                                                                                                  |

Wall holes are not a spec key: a falling block whose ceiling block is laid from a kit with
`bricks` (Ta Prohm tunnel kit: `bricks: { width: 24, course: 16, shifts: [0, 8, 16, 8] }`) shatters
out as that ceiling's own brick and leaves a hole that shows the back wall
(`src/render/tiles/wall-holes.js`, `src/render/scene/wall-brick.js`).

Several of these are fenced by tests: `campfires-layout.test.js` (`CAMPS = ['Raider Camp', 'Koh
Rong', 'Banteay Srei']`), `oil-fires-layout.test.js` (only Banteay Srei), `lake-obstacles.test.js`
(roads allowed breakables, fences, falling planks; drift/gyro only Tonle Sap).

### 4.11 `exit`: rides between zones (`exits.js`, `src/sim/stage/exits.js`, `ride.js`)

```js
exit: {
  kind: 'fall' | 'lift',
  at, width,        // the carrier: on the zone's LAST screen (fromCameraX = right - 384)
  ride,             // ride length in ticks (60 = 1 s); BS hoist 520, fall 150
  brace?,           // ticks of rumble/crack first (default 24; falls use 36)
  ease?,            // [ticks speeding up, ticks slowing] (default lift [40, 40], fall [12, 20])
  arriveAt?,        // landing x as an offset into the next zone (else same screen x)
  midFloor?,        // floor height ridden at mid-ride (falls: 120)
  art,              // key of backdrop.rides (shaft layers, carrier, hole, cue, ambient)
  opening?,         // lift: show the opening true | 'ride' | false
  down?, jolt?, board?, standAboard?,  // Koh Rong: down lift, jam at 0.45, board inset 16
}
```

Banteay Srei Gate Wall -> Burning Galleries (a fall, like the plan's Gallery Roofs -> Passages):
`{ kind: 'fall', at: 1072, width: 80, arriveAt: 72, ride: 150, brace: 36, midFloor: 120, art:
'bsFall', standAboard: true }`. Burning Galleries -> Library Terraces (a hoist, like the plan's
block hoist): `{ kind: 'lift', at: 1056, width: 96, ride: 520, ease: [40, 60], arriveAt: 64, art:
'bsHoist', standAboard: true }`.

When the zone is clear the camera holds its last screen, the exit cues; when every standing hero is
on it on foot (`x` within `[at + board, at + width - board]`), the heroes are carried over at once
(`shift`), the ride is only a picture (nothing fights, clock waits), `stage.roadFrom` stops the
camera looking back, `waveIndex = -1`, `landed` holds the camera until they walk off. No crate
is placed before a zone reached by a ride (`reachedByRide`).

### 4.12 The lake zone (Tonle Sap's Boat Chase, the only one)

```js
{ label: 'Boat Chase', scene: 'lake', screens: 4,
  lake: [60, 1476], piers: ['pierMarket', 'pierForest'], drift: true, gyro: true,
  boats: ['longboat', 'ferry', 'longboat', 'ferry'],
  waves: [boatIn(['knife', 'assassin']), ...] }
```

Boats (`BOAT_KINDS`, `src/data/boats.js`: `{ file, width, deckLeft, topY }`) are laid in a row
from the near bank (`CONVOY_GAP = 26`) and sail together to `mooring = x + (lakeWidth - convoy
length)` once a hero is aboard. The lake zone's lock does not pin the screen (`lockScreen` skips
`lake`). One raft of 144 w = `boats: ['bmRaft']` with a new `BOAT_KINDS.bmRaft`. Landings:
`piers` (two piers at the lake's ends), `raft` (a boss pool raft mid-screen). All fenced to the
Tonle Sap by tests (section 0, item 5).

### 4.13 The boss zone

```js
{ boss: 'pheh', bossWaitsAt: 200, label: 'Sanctuary Court', scene: 'court', tiles: 'bs-terrace',
  ground: [[-300, 16], [248, 16], [248, 24], [264, 24], [264, 32], [384, 32]],
  platforms: [{ at: 140, width: 48, top: 48, kind: 'bsLintel48Low' }, ...],
  covers: [cover(108, 'courtPediment')], dress: COURT_DRESS }
```

- `screens` forced to 1; waves become `[boss]` or `{ kinds: [boss], waitsAt: left + bossWaitsAt }`.
- `bossWaitsAt` (offset): he stands there from the moment the zone is entered (`zone.at = left`).
- `bossBounds: [from, to]`, `dust: 'seaSpray'` (an `FX_COLORS` key), `turnRaiders: [[kind, offset]]`
  (Koh Rong's cove); `crumble` (Preah Vihear's edge).
- Rules: a level run of 112 around the screen's middle (`tile-road-rules.test.js`); no ambush; the
  mission's `boss` must be a boss type no other road owns (`missions.test.js`: own bosses ===
  number of boss types), and `MISSIONS.at(-n).boss` is listed literally.
- The end door must stand on the boss screen, cut by the road's end (`props-layout.test.js`); the
  hero's gate run hops faces in the way (`HOP_REACH = 12` look-ahead, `gate-run.js`) and climbs the
  door's steps.

## 5. How zones chain, start to end

1. **Way in.** `entry` sprite stands at x = 10 on the level start (rise 0 at 0..300). `startWayIn`
   (`src/sim/stage/way-in.js`) puts the hero in its doorway and walks him down its steps
   (`wayIn = doorwayOf(props[0])`). `announceMission` stamps "Mission N" + name and
   `saveCheckpoint`s the run.
2. **Zone.** Lead hero passes `zone.at` -> `game.arena = { left, right }` (camera clamped), first
   wave released (or waits for its own `at`). Each later wave waits until the hero reaches its
   `at` with at most one raider left. The lock wave pins the arena to one screen
   (`lockScreen`, `src/sim/stage/zones.js`).
3. **Between zones.** Cleared: arena null, walk the 300 px road to the next zone. Or the zone's
   `exit` opens on its last screen and carries the heroes (section 4.11).
4. **Boss.** The mission's own boss falls -> loot time (`src/sim/stage/loot-time.js`) -> clear
   (`stageClear`: "Mission complete", or "All clear" on the last mission) -> summary.
5. **Way out / gate run.** At `WAY_OUT_AT` the hero runs for the door (`holdForWayOut`,
   `src/sim/stage/way-out.js`; `gate-run.js`, `doorway-steps.js`), unless it is the last mission.
6. **Hand-off.** Wipe (`mission-wipe.js`, ticks in `src/data/mission-handoff.js`), then
   `enterNextMission` (`src/sim/stage/flow.js`): `resetRun(game, missionIndex + 1)` keeps score,
   coins, clock, continues, lives and ULT; the next road opens on its `entry`, which is this road's
   `endWall + 'Out'` (the same building turned round).

## 6. Height limits and how bold the terrain can be

**Why the limits.** The camera never moves up or down (`camera.x` only; `createCameraTransform`'s
`offsetY` is used only by rides). So a fighter at rise r has his feet on row 184 - r, his head on
~152 - r and the top of his jump on ~96 - r, always in the same 216-row window, under a HUD that
covers rows 0..28 (and 0..46 at the left). Bosses are 1.8-2x+ the hero (60-100 px tall).

| rise        | feet row | head row | jump top   | what it is good for                                                                   |
| ----------- | -------- | -------- | ---------- | ------------------------------------------------------------------------------------- |
| -16         | 200      | 168      | 112        | lowest walked floor used (Bokor, Koh Rong, Ta Prohm); 16 rows of ground left under it |
| 0           | 184      | 152      | 96         | the road                                                                              |
| +32         | 152      | 120      | 64         |                                                                                       |
| +64         | 120      | 88       | 32         | plan's cap for walked ground; jump just clears the top bar                            |
| +80         | 104      | 72       | 16         | highest walked ground in use (Koh Ker, Banteay Srei)                                  |
| +96         | 88       | 56       | 0          | plan's cap for shelves; Ta Prohm's gallery roof deck is walked here                   |
| +112 / +120 | 72 / 64  | 40 / 32  | off screen | highest decks in use (BS, Koh Ker, Ta Prohm's hanging stones)                         |

The plan's "walk -16..+64, shelves <= +96" sits inside what the shipped roads already do (walk -16..+80,
decks to +120); keep the boss arena and lock screens low, since bosses are tall and fights there
are long. Vertical progress beyond one window is done with rides: each zone re-bases its heights
(Ta Prohm: yard -> fall -> tunnels at 0..64 -> lift -> roof at +48..+96).

**What the engine can already do:**

- **One height per column.** The ground is a single height table (`Int16Array`), so a second road
  over the ground is always a **deck**: a wide `platform` (`kind: 'tile', bare: true, roof: true`,
  optionally `solid`) with ground (or a gap) under it. Raiders under a `roof` deck leap up
  through it (`climb.js`). Fighting on the ground under a boardwalk with raiders on top is just
  decks over ground (Ta Prohm's yard gopura, its Gallery Roof's 208 w roof over the gallery).
- **Overhangs and ceilings:** `blocks` (drawn from the kit; `solid` ones stop heads), `backs`
  (cave walls behind). **Tunnels:** a whole zone under ceiling blocks whose tops are above the
  view, lit by `lights` cones through holes (Ta Prohm Root Tunnels). **Squeezes:** a solid block
  48 px over the floor.
- **Gaps:** `'air'` moats (fall out of the world), `'pool'` (seen water), plain moats (unseen
  water), gullies, a lake.
- **Below the road:** ground down to -16 in play; deeper only as a pit you never stand in, or as a
  ride shaft. Decks may sit below the road line (`top: -4`, BS's moored boat).
- **Not there yet (siblings are adding):** Sambor Prei Kuk's `hollows` (`[from, to, undersideRise,
floorRise]`: ground that ends in the air, drawn down to an underside), its `pair`, `topples`,
  wave `standing` posts, `bossWakes`; Phnom Da's `flood`, `floats`/`sinks` decks, `pedestal`,
  `spots`, kept `ambience`/`raiderBoat`; onward pools `[from, to, 'pool', 'onward']`. None of these
  exist on this branch.

## 7. Every place that lists missions in order or uses an index or a number

There is no mission `id` field. `theme` is unique and is the only id-like key; everything else is
the position in `MISSION_SPECS` (index 0-based, number 1-based).

| place                                                                                                                                                                                                                                                                            | uses                                                                     | by id possible?                                                                                                                                                                                                                                                 |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/data/missions/index.js`                                                                                                                                                                                                                                                     | `MISSION_SPECS` order; `missionAt(i)`, `isLastMission(i)`                | the list itself                                                                                                                                                                                                                                                 |
| `src/data/mission-handoff.js` `startCall(n)`/`clearCall(n)` -> `assets/audio/announcer/mission-NN-start.mp3`, `-complete.mp3`; `src/audio/announcer.js` loads this road's two and the next start                                                                                 | number                                                                   | no; files are by number. `announcer-calls.test.js` wants exactly 2 x MISSIONS.length files                                                                                                                                                                      |
| last mission's clear call says "All clear!"                                                                                                                                                                                                                                      | number of the last                                                       | adding a road means re-voicing the old last one's `-complete` (both siblings changed `mission-20-complete.mp3`); `concepts/stages/koh-rong/scripts/announcer_say.py <n> <word> <last\|more>` (macOS `say`), `tools/announcer_voice.py` only knows one..thirteen |
| `src/sim/stage/flow.js` `announceMission`: card "Mission N" + `name`                                                                                                                                                                                                             | `mission.number`                                                         | name only for the sub line                                                                                                                                                                                                                                      |
| `src/sim/stage/stage-clear.js`, `way-out.js`, `handoff-cues.js`, `src/render/overlays/wipe-timing.js`, `src/sim/step.js`, `src/ui/credits/supporters-feed.js`                                                                                                                    | `isLastMission(index)`: "All clear", no way out, no wipe, credits        | no                                                                                                                                                                                                                                                              |
| `src/sim/reset-run.js`                                                                                                                                                                                                                                                           | `missionAt(i)`; `lootSeedFor(index)`                                     | no                                                                                                                                                                                                                                                              |
| `src/data/boss-toughness.js` `bossHpOn(index, hp)` (+4% per index)                                                                                                                                                                                                               | index                                                                    | no: Beng Mealea's boss gets 1.80x at index 20, 1.92x at index 23                                                                                                                                                                                                |
| `src/sim/hints.js`                                                                                                                                                                                                                                                               | `missionIndex === 0`                                                     | n/a                                                                                                                                                                                                                                                             |
| `src/sim/stage/checkpoint.js` (`sd_run.mission` = index), `src/data/saved-run.js` (0..length-1), `src/ui/menus/menu-text.js` ("Continue mission N", game-over "Mission N")                                                                                                       | index                                                                    | no; appending keeps old saves valid, inserting shifts them                                                                                                                                                                                                      |
| `src/sim/stage/run-end.js` (entry.mission = index + 1), `src/data/leaderboard.js` (1..length), `src/online/read-board.js`, `score-body.js`, `src/ui/leaderboard/board-table.js`, `src/ui/post/post-panel.js`, `src/ui/share/share-text.js` ("Mission N: name", "All N missions") | number                                                                   | no                                                                                                                                                                                                                                                              |
| `game.json` `leaderboard.missions` (server rule, `apps/server/src/catalog/leaderboard-rules.js`, max 99; `catalog-entry.test.js` = MISSIONS.length) + descriptions in `game.json`, `index.html`, `README.md`                                                                     | count                                                                    | n/a                                                                                                                                                                                                                                                             |
| `src/render/scene/backdrop.js`, `src/render/scene-loaded.js`, `src/render/fighters/enemy-sheets.js` (`MISSIONS[i + 1]` loads next road and its enemy sheets), `src/data/missions/mission-enemies.js`                                                                             | index -> theme                                                           | goes through `.theme`                                                                                                                                                                                                                                           |
| `src/data/doors.js`, `src/data/door-sprites.js`                                                                                                                                                                                                                                  | door kinds by name; light variants (`kohRongDoorDawnOut`) listed by hand | yes, by name                                                                                                                                                                                                                                                    |
| `src/data/backdrops/index.js`, `src/art/painted-themes/index.js`, `src/data/lake-sprites.js` `LAKE_PROP_SETS`                                                                                                                                                                    | by theme / lakeProps key                                                 | yes                                                                                                                                                                                                                                                             |
| dev tour: `dev/tour/src/panel.js` (lists MISSIONS in order), `tour.js`, `main.js`, `start-mission.js`, `editor/editor.js`, `editor-frame.js`, `editor-persist.js` (index kept in localStorage), `live-mission.js` (`MISSIONS[index] = ...`)                                      | index                                                                    | no                                                                                                                                                                                                                                                              |
| `apps/server/src/dev/scene/mission-files.js` (the tour's save): a mission document is "its place in `MISSION_SPECS`", files = the spec and same-folder imports                                                                                                                   | index                                                                    | no                                                                                                                                                                                                                                                              |
| tests: `missions.test.js` (count 20, theme order list, ambush list, `at(-n).boss`, Bayon longest), `props-layout.test.js` (entry by previous `endWall`, gates list), `announcer-calls.test.js`, `catalog-entry.test.js`                                                          | position / literal lists                                                 | scenarios find by theme: `test/support/banteay-srei-scenario.js` `MISSIONS.findIndex((m) => m.theme === 'banteaySrei')`, `test/support/late-scenarios.js`                                                                                                       |

## 8. Minimum files for a new mission, and the shared lists (one line each)

**New files (own):**

- `src/data/missions/specs/24-beng-mealea.js` (`export const BENG_MEALEA = {...}`) and one file per
  zone, `24-beng-mealea-<zone>.js` (+ `-dress.js`, `-lights.js`, `-tells.js`, `-kit.js` helpers).
- `src/data/backdrops/beng-mealea.js` (+ `-scenes.js`, `-rides.js`, `-dress.js`, `-air.js`,
  `-lights.js`): `folder`, `crossSection: false`, `groundTop`, `layers: []`, `scenes`, `tileKits`,
  `backTextures`, `dress`, `decks`, `rides`, `fx`, `ambient`, `fallingBlocks` art.
- `src/art/painted-themes/beng-mealea.js` (soil/air colours, `lights` colours, `tints`, `ride`).
- `assets/backdrops/beng-mealea/` (kits `kit-<name>.png` 128 x 128/144/176, plates, layers,
  `dress/`, `fx/`), `assets/sprites/props/doors/beng-mealea.png` and `beng-mealea-out.png`.
- `assets/audio/announcer/mission-NN-start.mp3`, `mission-NN-complete.mp3` (NN = position).
- Mission tests: `test/unit/data/beng-mealea.test.js`, `test/integration/sim/beng-mealea-route.test.js`,
  `test/support/beng-mealea-scenario.js` (+ regression fixtures if a scenario is added).

**Shared lists to edit (keep each to one line or one entry):**

| file                                                                                                                                                                                                                                                                                                                | edit                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `src/data/missions/index.js`                                                                                                                                                                                                                                                                                        | import + append `BENG_MEALEA` to `MISSION_SPECS`                                                                      |
| `src/data/backdrops/index.js`                                                                                                                                                                                                                                                                                       | import + `bengMealea: BENG_MEALEA`                                                                                    |
| `src/art/painted-themes/index.js`                                                                                                                                                                                                                                                                                   | import + `bengMealea: BENG_MEALEA`                                                                                    |
| `src/data/doors.js`                                                                                                                                                                                                                                                                                                 | `bengMealeaDoor: { file, width, feetY, opening, steps, shownPast? }` (gives `bengMealeaDoor` and `bengMealeaDoorOut`) |
| `src/data/door-sprites.js`                                                                                                                                                                                                                                                                                          | only if the next road enters it in another light                                                                      |
| `src/data/enemies/enemy-types.js`                                                                                                                                                                                                                                                                                   | spread a new `types/<group>.js` (boss `ap` with `boss: true`, any new raider kinds)                                   |
| `src/data/enemies/boss-kits/index.js`, `enemy-moves.js`, `enemy-sprites.js`, `atlas/index.js`, `boss-bodies.js`, `src/art/boss-colors.js`                                                                                                                                                                           | the boss's kit, moves, sheet (a stand-in body is fine: `thmor` uses `sprite: 'colossus'`)                             |
| `src/data/lake-sprites.js` `LAKE_PROP_SETS`                                                                                                                                                                                                                                                                         | only for own breakables art; else `lakeProps: 'kohKer'` etc.                                                          |
| `src/data/boats.js` `BOAT_KINDS`                                                                                                                                                                                                                                                                                    | the raft, if the crossing is a lake zone                                                                              |
| `game.json` (`missions`, description), `index.html` (two descriptions), `README.md`, `docs/architecture.md` (Missions)                                                                                                                                                                                              | count and one sentence                                                                                                |
| `package.json` + lock                                                                                                                                                                                                                                                                                               | minor bump (new mission): 1.28.7 -> 1.29.0 here; coordinate with siblings                                             |
| tests: `missions.test.js` (21, theme list, ambush list, `at(-n)`), `props-layout.test.js` (`OWN_ENTRY` once the entry is not the previous door), `lake-obstacles.test.js`, `campfires-layout.test.js`, `moat-rules.test.js`, `lakes.test.js`, `landings.test.js`, `moves.test.js`, `test/support/late-scenarios.js` | as each feature needs                                                                                                 |

`concepts/stages/banteay-srei-20/rebase-notes.md` is the model for building a mission at a slot
whose predecessors are not merged yet: it lists every shared edit with "on the move" instructions
(stand-in entry, announcer clips, at(-n) shifts, version). Write one for Beng Mealea.

## 9. Beng Mealea against the engine (quick fit check of plan.md)

- Six zones (Causeway 3, Raft 2 lake, Rubble Field 3, Gallery Roofs 3, Passages 3, Sanctuary
  boss) = 7560 long: over the Bayon's 7476 (item 0.3).
- Causeway -> raft: a lake zone walked onto from its own near bank (Tonle Sap pattern); the
  slinger on a standing causeway length and raiders leaping from it are not supported in a lake
  zone (every wave must be `boatIn`); the drifting balk is `drift` (Tonle Sap only, logs art).
- The scaffold is plain ground (8 w half-block treads) + `dress 'behind'`; no code.
- Gallery Roofs -> Passages: `exit: { kind: 'fall', ... art: 'bmFall' }` like BS's `bsFall`.
- Passages vault at +96: `blocks` with `topRise >= 216`, bottomRise 96, **not solid** except the
  squeeze; ceiling holes = gaps between blocks + `lights` cones; falling stones = `fallingBlocks`
  (+ kit `bricks` for wall holes); flooded stretch = `'pool'` moats or `shallows`.
- Passages -> hoist: `exit: { kind: 'lift', ride: 540 (9 s), ease, arriveAt, art: 'bmHoist',
standAboard: true }` with the shaft in `backdrop.rides.bmHoist`. A raider cutting in mid-ride is
  not possible: nothing fights during a ride.
- Old timber that gives way one span after another, the Sawyer, the lure light, lamps going out
  and the rope line are new code ("Left to code" in prompts.md); `fallingPlanks` today drops one
  span under the hero, flush with a bank, over a gap.
