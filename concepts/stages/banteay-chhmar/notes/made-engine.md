# Made: the shared engine, and how our mission asks for it

For a builder who has never seen the engine. All of it is in our tree and works on test roads of our own. Nothing here
shows until a zone, a kit or a scene asks for it by name: missions 1 to 20 are drawn and played as before.

- `G` = `apps/web/games/steel-and-dust`. `GUIDES` = `/private/tmp/claude-501/s/080488854776/scratchpad/guides`.
- An offset is px from the zone's left wall. A **rise** is px over the zone's 0; its screen row is `184 - rise`.
- Phnom Da made most of the engine (tiles, flood, air, rides, raiders). Neak Pean made the clear water, the long `mat`
  runs and the small things of the layers. Where a guide in `GUIDES` differs from this page, this page is right for our tree.
- What was changed by hand, and what the merge has to know: `changed-shared-files.md` beside this file.

## 1. Which guide to read for what

| You build                           | Read in `GUIDES`                                                                  | Mind                                                                                                             |
| ----------------------------------- | --------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| a zone's ground, platforms, hollows | `made-tile-engine.md` 1 to 3, `terrain.md`                                        | `made-wiring.md` has one whole zone as an example                                                                |
| a tile kit's pictures               | `made-tile-engine.md` 4, `tiles.md`, `art-tiles.md`                               | plus `mat` and `top` in section 3 here                                                                           |
| scenes, layers, air                 | `scenes.md`, `made-air-engine.md`, `art-backdrops.md`, `code-render-backdrops.md` |                                                                                                                  |
| water                               | section 4 here, then `made-water.md` of Neak Pean                                 | `made-flood.md` tells how water rises; its `glints`, `shade`, `reeds`, `flood-near` are true of clear water only |
| the moat's boat                     | `made-crossings.md`                                                               |                                                                                                                  |
| the rope-way and the incline        | `made-rides.md`, `rides.md`                                                       |                                                                                                                  |
| raiders, ambushes                   | `made-raiders.md`, `fighters.md`                                                  |                                                                                                                  |
| the Hive Titan                      | `made-hive-titan.md`                                                              |                                                                                                                  |
| doors, cards, the mission's lists   | `made-doors-cards.md`, `wiring.md`, `made-wiring.md`                              |                                                                                                                  |

Neak Pean's notes: `.claude/worktrees/neak-pean/concepts/stages/neak-pean/notes/` (read only).

## 2. Numbers that decide a map

| What                                     | Number                                                                                                                                   |
| ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| screen                                   | 384 x 216; the road's 0 is row 184, the screen's foot is rise -32, its top is rise 184                                                   |
| a block                                  | 16. Write offsets as `at(block)`, from the zone's own `gridOf(pad)`: ours are 4, 8, 12, 0, 4, 8, 12                                      |
| walked up without a jump                 | a step of 8                                                                                                                              |
| hero's jump                              | peak 53, so 61 with a step up; plan 48, never over 56 (`tile-road-rules.test.js`)                                                        |
| raiders                                  | hop up 9 to 48; at 49 to 61 they stop at the foot                                                                                        |
| gap                                      | hero 74 (106 with the dash in the air), raiders 76; plan 32 to 48. `moats` without a third word may be 48 at most (`moat-rules.test.js`) |
| under a roof                             | 48 from floor to underside; the check refuses less than 32                                                                               |
| an upper way more than 53 over the lower | needs a way up at both ends                                                                                                              |
| water over a floor                       | to 4: ankles, pace 0.85; to 12: wading, 0.67; deeper: out of his depth, set on the nearest shore, -10                                    |
| a hollow                                 | stay 16 or more clear of `zone.left - 150`, the middle of the road between two zones, or its end is cut there                            |

A deck (`platforms`) lets one through from below. `solid: true`: nobody drops through it. `roof: true`: raiders leap up on it from
under it. Never put a `solid` block under a `roof` deck.

## 3. Tiles

```js
// src/data/backdrops/banteay-chhmar-kits.js, listed as the backdrop's `tileKits`
{ name: 'bc-baray', autotile: true, strip: true, fringe: true, tops: true, mat: true,
  depthShade: 1, depthMax: 0.32, shade: 'bcBaray', backTone: 'bcBarayBack', backShade: 0.42 }
```

`shade` is the tone deep ground eases into, never past `depthMax`; `backTone` is laid over back walls, as much as `backShade`, so that raiders read
against them. Both names go in the theme's `ground.kitShades`. The kits of Phnom Da
(`.claude/worktrees/vigilant-bardeen-a18cf5/.../src/data/backdrops/phnom-da-kits.js`) are tuned ones to begin from.

| File in the backdrop's folder | Size                                          | What                                                    |
| ----------------------------- | --------------------------------------------- | ------------------------------------------------------- |
| `kit-<name>.png`              | 128 x 176                                     | the atlas; cells in `GUIDES/tiles.md` 3                 |
| `fill-<name>.png`             | any multiple of 16, opaque; 384 x 128 is good | the stone, laid by the world's own pixels               |
| `fringe-<name>.png`           | width a multiple of 16, at most 48 tall       | hangs under every underside                             |
| `top-<name>.png` (`tops`)     | width a multiple of 16, 32 tall               | the walked top as one long picture, its blades over it  |
| `mat-<name>.png` (`mat`)      | width a multiple of 16, 256 or more; 96 tall  | long runs so that no stone comes back every four blocks |

`mat` rows, 16 px each: 0 blades, 1 tops, 2 undersides, 3 whole ledges, 4 treads (half height), 5 eight cells of a left side and
then eight of a right side. With both `tops` and `mat`, `tops` is used for blades and tops. This is what answers the user's
"no visible grid" (rule 3): make `mat` and `top` 384 or wider.

```js
tiles: 'bc-heart',
hollows: [[at(12), at(17), 40], [at(20), at(28), 56, 16]],            // [from, to, underside's rise, floor's rise]
materials: [[at(30), at(40), 'bc-gallery']],                           // another kit; the two meet in interlocked stones
backs: [[at(20), at(28), 72, 16]],                                     // [from, to, top, bottom, texture, { broken: true }]
blocks: [[at(38), at(45), 64, 48]],                                    // [from, to, top, bottom, { solid: true }]
platforms: [{ at: at(38), width: 112, top: 64, kind: 'tile', bare: true, roof: true }],
dress: [[at(9), 'root', 'hang'], [at(3), 'lamp'], [at(5), 'jar', 'top']],
```

- A hollow is a picture: the ground over it stays solid to everyone, and nobody can be inside. A **walked** lower way is
  always `ground`; the upper way is a deck on `blocks` over it (sections 1 and 2 of `made-tile-engine.md`).
- An arch: `...archOf(at(9), at(16), { spring: 16, crown: 48 })` from `src/data/missions/hollow-shapes.js`.
- `platforms: [{ ..., kind: 'plank', art: 'bcPlankLong' }]`: `art` shows another picture of the backdrop's `decks`, and the
  game still treats it as its `kind`. One kind, several pictures: no plank twice on a screen.
- `dress` words: none = on the ground, a number = that much over it, `'top'`, `'hang'`, `'sky'` (from the screen's top), `'behind'`.

## 4. Water

A backdrop has **one** kind of water for the whole mission. For our jade pools and teal moat that is clear water:

```js
// the backdrop
flood: true, clearWater: true, floodLooks: ['baray', 'moat', 'heart'],
drowned: { causeway: { things: [[606, 'sunk-block', 216]], shoals: [{ x: [580, 650], y: 192, count: 6 }] } },
// the painted theme: a diver bursts out in jade
clearPools: true,
// a zone's spec
flood: {
  look: 'moat', glints: 'glints', shade: 0.1,
  levels: [-12, -12, -12, -12],             // may be left out if the zone has basins alone
  basins: [
    [at(13), at(23), 48],                   // full to R 48 all the time
    [at(29), at(42), [null, null, 4, 4]],   // one for the start and one after each wave; null is dry
    [at(-10), at(8), -12, { look: 'heart', over: true, falls: false }],
  ],
  drowned: { floor: { row: 198, spans: [[128, 1152]] } },
},
```

- **`levels`** (waves + 1 of them) is the water of the whole zone, and it only rises. **`basins`** are waters of their own height:
  a pool in a hollow of the ground, a dammed moat, steps of pools. They fill and empty at 0.3 px a tick.
- A basin's end is a wall that stands over the water, or a **sill**: ground at most 8 under the level with something lower
  outside. At a sill the fall, its foam and its rings are drawn by themselves (the spillway of the causeway). Any other end is an upright
  edge of water in the open: `test/unit/data/basin-rules.test.js` fails on it.
- Basin options: `look`, `glints`, `shade` of its own; `over: true`, the water lies before the ground too, as a lake's does;
  `falls: false`, you hang your own picture of the fall there.
- `glints: 'glints'` is gold, `'glints-pale'` silver (moat, gallery). `shade` 0 to 1 for water under a roof. `reeds: true` puts reeds at the screen's
  foot. `still: true`: this water meets the zone before it in a step, not in a slope, and laps at no wall.
- `drowned`: `things` are `[offset, dress name, row of its foot, 'behind']`; `shoals` `{ x: [from, to], y, count, ticks, start, within }`; `floor`
  `{ row, spans }`. Paint them in warm light, the water tints them.
- A gap (`moats: [[from, to, 'air']]`) under a basin or in a zone with levels is deep water.
- Water never stands more than 4 over the floor of a wave that is still to be fought.
- The moat zone, a lake: `lake: [104, 1048], wash: 'jade', flood: { levels: [-12, -12, -12] }` (one level more than its waves). The jade wash has the wake,
  spray, fish and splash of clear water and no egrets of its own: herons are the scene's air or dressing.

**Pictures it needs** in `<folder>/fx/`. A missing file does not stop the game; that part is only not drawn.

| Names                                                                                                                                          | Size                     | Row on the line               |
| ---------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ | ----------------------------- |
| `flood-0..3`, `flood-back-0..3`                                                                                                                | 512 x 104, 512 x 26      | 8, 4                          |
| `clear-line-0..3`, `clear-meets-0..3`                                                                                                          | 512 x 16                 | 8                             |
| `clear-depth-0`, `clear-shore-0`                                                                                                               | 512 x 104                | 0 is just under it            |
| `glints-0..3`, `glints-pale-0..3`                                                                                                              | 512 x 24                 | added light                   |
| `caustics-0..7`, `caustics-bed-0..7`                                                                                                           | 256 x 64, 256 x 6        | added light                   |
| `weir-0`, `weir-lip-0..3`, `weir-foam-0..3`                                                                                                    | 8 x 32, 16 x 12, 36 x 12 | lip 6, foam 9                 |
| `lake-floor-0`, `lake-floor-light-0..7`                                                                                                        | 512 x 36                 | silt from row 15              |
| `shoal-fish-0..2`                                                                                                                              | small                    | swim, swim, turn              |
| `flood-surge`, `flood-lap`, `flood-near`, `reeds`, `ring`, `wade`, `wake` `-0..3`; `splash-l`, `splash-s` `-0..4`; `flood-mirror`, `flood-wet` | as Neak Pean's           | see `LINES` in `water-art.js` |

For each name in `floodLooks` also `<look>-flood`, `-flood-back`, `-clear-depth`, `-clear-shore`, `-clear-line`, `-clear-meets`; the plain names are the look of
a zone that names none. Neak Pean's `scripts/np_water*.py` draw all of these from a few colours (`LOOKS` in `np_water_tools.py`): copy
the scripts into our `scripts/`, give them our colours, and do not use its pictures.

**The other water**, Phnom Da's brown silt that hides what is in it, is what a backdrop with `flood: true` and no `clearWater` gets: one sheet a
scene, `fx/water-<scene>.png`, with its colours in `FLOOD_LOOKS` (`src/art/flood-colors.js`). Our map does not need it.

## 5. Layers and air

A layer of a scene may say, beside the older fields (`GUIDES/scenes.md`):

| Field                                          | Does                                                                                    |
| ---------------------------------------------- | --------------------------------------------------------------------------------------- |
| `sway: { amount: 6, period: 2400 }`            | goes that many px to each side and back in so many ticks: cloud, mist                   |
| `stir: [[left, top, width, height], ...]`      | the leaves in these boxes of its picture stir, a pixel at a time                        |
| `airBehind: [{ kind: 'loops', loops: [...] }]` | moving pictures just behind this layer: a flock, haze, light on far water. Only `loops` |
| `shown: (game) => boolean`                     | the layer is drawn only while this is true; its `airBehind` is always drawn             |
| `fadeIn: [from, to]`, `fadeOut: [from, to]`    | comes and goes between two offsets of the camera                                        |

The sun that is eaten as one walks is another builder's, in `src/render/scene/eclipse/`: read his note for it.

Air is `ambient` of a scene, each effect on a `plane`: `back`, `road` (over the tiles, under the fighters), `front`, `over`, `near`.

```js
{ kind: 'loops', plane: 'road', loops: [
  { frames: ['fire-0', 'fire-1', 'fire-2'], x: 420, foot: 152, period: 7 },                 // `y` its top row or `foot`
  { frames: ['fall-0'], x: 316, y: 120, fall: { to: 184, speed: 2.4, lip: {...}, foam: {...} } },
  { frames: ['lamp-light-0'], x: 500, foot: 2, onWater: true, comesOn: [300, 460] },
] },
{ kind: 'swimmers', plane: 'road', part: 'body', swimmers: [DUCKS] },
```

Every name in `frames` must also stand in the backdrop's `fx` list; a piece of dressing as `'dress/duck-0'`. More loop fields: `alpha`, `blend`, `flip`,
`parallax`, `phase`, `shows`, `aboard`, `underWay`, `opens`. `ambience: { rain, water, cave, thunder }` in the zone's spec is its sound.

A bird in the dressing that flies as a hero comes: `heron: { frames: [...], period: 7, bolts: { near: 90, speed: 2.1, rise: 1.2, ceiling: 56 } }`. `ceiling` is the
highest **row** it climbs to: use it so that no bird crosses the status bars.

## 6. Raiders and fights

```js
import { hideIn, surfaceIn, boatIn, dropIn } from '../ambushes.js';
waves: [
  { ...surfaceIn(['diver', 'knife', 'diver'], [at(10), at(20)]), at: at(12) },
  { ...hideIn(['knife', 'sling'], { cover: at(16), tell: MYNA }), at: at(12) },
],
```

- `diver`, `poler`, `oarsman` may be named like any raider. A diver needs water by a floor at most 56 over it.
- What tells of a hidden raider: `{ sprite, period, twitch, drops, glintRange, burst, flush, flushTicks, flushRise, flushAway, flushCeiling, flushHop, roofed }`.
  `flush` is what leaves the cover as he leaps: `flushRise` and `flushAway` px a tick, `flushCeiling` its highest row, `flushHop` for one that jumps
  and lands. `roofed: { ... }` is another tell for a cover under a roof, where a bird has no sky.
- `posted: [{ kind: 'sling', at: at(30), rise: 104 }]` is for the **moat only**: he stands on a perch over the boat's lane from the start and leaps down on
  the boat as it comes by. On dry ground he would never come down. His kind has to be in a wave or in `reinforcements` too, or its pictures are not loaded.
- `noEntryOverWalls: true` on the **mission's** spec: no raider walks in over a wall higher than the screen (lesson "Play" 1). Set it.
- A lift may stop to fight: `exit.fights: [{ at: 0.3, kinds: ['knife', 'grunt'], from: 'ledge', first: 'left' }]`, `at` the share of the way.

## 7. Rides (rope-way, incline)

`exit: { kind: 'lift' | 'fall', down, at, width, arriveAt, ride, brace, ease: [in, out], midFloor, board, driftOver: [from, to], standAboard, jolt, opening, art, fights }`.
Ground under the deck must be level in both zones (`test/unit/data/tile-road-rules.test.js`). A lift goes straight up or down: the slant of our two rides is
the picture behind moving across (`panned`, `drifts` of the ride's art, `made-rides.md`), as `direction.md` says.

## 8. Do not use

- **`heroesTo`** in a zone: it works here, but Phnom Da has taken it out again since, so it goes at the merge.
- `FLOOD_LOOKS` names of Phnom Da (`fields`, `canal`, `village`, `cut`, `cave`, `terraces`, `court`) for a new silt look.
- The pictures `pd-*` and `np-*` in `assets/sprites/`: they came with the engine's lists. Our boats, planks and jars need their own.

Neak Pean has more that is not here because it hangs on its own mission: a raft at a gallop, a pool that refills, far animals with a
life of their own (`npLife`), a walking light, a rim round words, and extras of its lifts (a load that creeps, things ticking by in the shaft, a deck that bobs).
If you want one, read it there and make a small one of our own.

## 9. See it, check it

- Water, falls, basins and drowned floors on a real screen before our zones exist:
  `node /private/tmp/claude-501/s/080488854776/scratchpad/work/engine/clear-lab.mjs --port 9115 --at 0:60,0:500,1:560 --out <folder>`. It adds the test road
  `test/support/basin-road.js` to the running page only, and lends it Neak Pean's water pictures. The sky is a loading pattern: that road has no scenes.
- After each change of a spec, `source` the scratchpad's `tools/env.sh`, then from the root of our tree:
  `npx vitest run --project unit hollow-rules basin-rules flood-rules moat-rules terrain-rules tile-road-rules --testTimeout 60000`.
- On this loaded computer a test over 5 s is stopped, which is no fault: run that file again with `--testTimeout 60000`.
- Phones of three years ago: no `.at(-1)` in `src/`, use `lastOf` and `findLast` of `src/lib/lists.js`. `test/regression/bugs/older-phone-built-ins.test.js` reads every `.at(`, so
  take `at` out of the grid (`const { at } = gridOf(8)`) and never write `grid.at(3)`.
