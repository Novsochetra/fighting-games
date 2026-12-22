# Engine reference: scenery, light and air

For the mission Sambor Prei Kuk (theme id `samborPreiKuk`, files `22-sambor-prei-kuk*.js`). Read from
the code at 745beed1. Paths are under `apps/web/games/steel-and-dust-2/` (then `steel-and-dust/`). "w" = a world pixel: the view
is 384 x 216 w, drawn at 2x (`RENDER_SCALE`), 60 ticks a second, `GROUND_Y` = 184 (rise 0).
A row for a rise is `184 - rise`: +16 is 168, +48 is 136, +64 is 120, -16 is 200.

## 1. Where each thing lives, and what to create

| Create                                                                                           | What                                                                              | Copy from                              |
| ------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------- | -------------------------------------- |
| `src/data/backdrops/sambor-prei-kuk.js`                                                          | the backdrop record (section 2)                                                   | `banteay-srei.js` (27 lines, cleanest) |
| `src/data/backdrops/sambor-prei-kuk-{scenes,air,lights,dress,dress-pieces,rides}.js`             | split parts, lint holds files to 150 lines                                        | same names of `banteay-srei`           |
| `src/art/painted-themes/sambor-prei-kuk.js`                                                      | every colour drawn in code (section 3); the only place for hex here               | `banteay-srei.js`                      |
| `src/data/backdrops/index.js`, `src/art/painted-themes/index.js`                                 | `samborPreiKuk: SAMBOR_PREI_KUK` in both                                          | -                                      |
| `assets/backdrops/sambor-prei-kuk/`                                                              | `*.png` plates, layers, `glow-halo.png`; `fx/*.png`; `dress/*.png`; `decks/*.png` | -                                      |
| mission spec: `theme`, each zone's `scene`, `tiles`, `dress`, `covers`, `lights`, `dust`, `wind` | names the above                                                                   | `specs/20-banteay-srei-moat*.js`       |

`test/unit/data/backdrops.test.js` fails until a theme is in BOTH indexes AND used by a mission: land
the three together.

## 2. The backdrop record

```js
export const SAMBOR_PREI_KUK = {
  folder: 'sambor-prei-kuk',
  groundTop: 0,
  crossSection: false, // all ground from tile kits; no ground.png is loaded
  layers: [], // road-wide layers: unused by missions 17-20, everything is per scene
  scenes: SAMBOR_PREI_KUK_SCENES,
  tileKits: [
    /* { name, rim, depthShade, depthMax, fillCourses } or autotile, see the tiles notes */
  ],
  backTextures: ['back-cave'], // tiling pictures for `backs` (Koh Ker 128x128, Bokor 80x48 to 510x104)
  fx: ['shaft-a', 'halo-torch'], // names in fx/, the ONLY pictures ambient effects can draw
  dress: SAMBOR_PREI_KUK_DRESS,
  decks: SAMBOR_PREI_KUK_DECKS,
  rides: SAMBOR_PREI_KUK_RIDES,
  poolRipples: true, // moving dashes on pool water
  lake: true, // only if a zone is a lake (the raft): loads lake.png and lake-front.png
  fallingBlocks: { shatter, glow, warn, prop, propFallen, propStone, block, hanger, open }, // dress names; glow and warn are fx names
  ambient: [], // road-wide air; keep [] (its emitters are tested against near.png)
};
```

`fighterLight: true` adds a lamp glow behind every fighter (night roads). Not wanted here.

## 3. Theme colours (`src/art/painted-themes/sambor-prei-kuk.js`)

An ambient effect whose colour key is missing from `ambient` is **silently not drawn**, even one that
draws only pictures (`lightSprites` needs `shaft`, `seaStrip`/`glowSteps`/`seaTrails`/`beamSweep` need
`seaGlow`, `steamWisps` needs `steam`). An effect may name another key instead: `color: 'mote'`.

Keys: `ground { sand, rock, grass, rim, kitShades: { <kit shade>: hex } }`; `foreground: 'none'` (or
ferns, scrub, rubble, ruins, scrap, spikes: code-drawn clumps at 1.25; 17-20 all use `none`); `debris`
[4] (grit thrown by leaps); `ambient`; `pool { body, line, glint }`; `tints`; `grade`; `lights`; `ride`.

A draft in the plan's colours:

```js
ambient: {
  mist: '#ead9ac', mote: '#fff0c0', bird: '#2a3038', vulture: '#2a3038', shaft: '#ffe2a0',
  leaves: ['#b08a3c', '#8a8a48', '#c8a050'], seeds: ['#e8c878', '#d0a050'],
  butterflies: ['#f0b040', '#fff0c0'], glints: ['#fff8dc', '#f8e4a8', '#c8d8c8'],
  sandDrift: ['#ead0a0', '#d8b07c'], windStreaks: ['#f0dcb0', '#d8b888'],
  flame: ['#d8501c', '#ffa03a', '#fff0b0'], glow: '#ffb050', smoke: '#d8c4a0',
  trickle: ['#e0c090', '#8a5a40'], shimmer: '#fff0c0', brickDust: '#c08a60',
},
pool: { body: '#4a7a70', line: '#e8e0b8', glint: '#fff8dc' },
tints: { gold: '#ffe0a8', figShade: '#a8b890', digShade: '#9a8a78' },
grade: { morning: '#ffe8b8', clear: '#fff8e4', hot: '#fff0cc', leaf: '#d8e8b0', dig: '#a89880', noon: '#fff8e0', sunGold: '#ffd890' },
lights: { cone: '#fff0c0', mote: '#fff0c8', shade: '#2a4c58', amber: '#ffb050' },
```

## 4. Scenes: one per zone, switched by the camera

A zone names its scene by `scene: 'forest'`. Every zone of a tiled road MUST have a scene with a
`plate` (tested). Fields of a scene (`zone-scenes-load.js`; anything else is dropped by the loader):

| Field                                                  | What                                                                                                                           |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `plate: { name, parallax: 0.03, shiftX, offsetY }`     | the one far picture. Never tiles. `offsetY` > 0 mirrors its top rows above it                                                  |
| `layers: [layer]`                                      | behind the ground, sorted by `order ?? parallax`, across all zones at once                                                     |
| `fronts: [layer]`                                      | in front of the fighters and of the front air                                                                                  |
| `ambient: [effect]`                                    | air on this zone's stretch only, clipped to it                                                                                 |
| `phaseTwo`, `afterBoss: [effect]`                      | air added once the boss turns / the fight is over (boss zone only)                                                             |
| `grade`                                                | see section 8                                                                                                                  |
| `enemyTint`, `raiderTint`, `sunkTint`                  | see section 8                                                                                                                  |
| `cutAt: offset`                                        | the scene ends on a vertical line at that offset, not by fading; stand something on the line (a layer `once, uncut, order: 2`) |
| `cutBlend: px`, `airBlend: px`                         | a soft cut; a full scratch canvas read back on the CPU each frame it shows. Avoid unless needed                                |
| `cutOwnStart: true`                                    | after a ride: its slow layers never reach back over the zone left                                                              |
| `cutOwnEnd: true`                                      | before a ride: they never stand in the sky of the zones after it (the Fig Ruin)                                                |
| `daybreak { plate, grade, fade, douse, quench, thin }` | a new plate and grade cross-fade in when the boss is down (`daybreak.js`)                                                      |

**Stretch of a scene.** Zones are 300 w apart; a stretch runs from `left - 150` to `right + 150`
(first zone from `-384`, last to `length + 384`). The plate and any layer with `fade: true` cross-fade
over the last 192 w of the stretch, judged at the screen's middle. A layer WITHOUT `fade` just runs out.

### Layer fields

`name` (`<name>.png`), `parallax`, plus:

| Field                                  | Effect                                                                                                                                                                               |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `shiftX`, `offsetY`                    | move it. A picture need not be 216 tall: Koh Ker's `tiers-treetops` is 504x64 at `offsetY: 188`, `road-canopy` 2200x72 at the top                                                    |
| `anchor: 'zone'`                       | its left edge is on the screen's left as the zone starts. Automatic in a zone reached by a ride                                                                                      |
| `once: true`                           | one copy                                                                                                                                                                             |
| `fade: true`                           | cross-fades with the plate. Use on every back layer                                                                                                                                  |
| `fadeOut: [from, to]`                  | gives way between two camera offsets inside the zone                                                                                                                                 |
| `sinkY`                                | sinks that many rows as the camera crosses the zone (climbing)                                                                                                                       |
| `drift`                                | px a tick, + is right; the layer moves by itself. **This is how dust or haze drifts**                                                                                                |
| `bob: 1`                               | up and down n px on a 5.8 s sine (a canopy hanging in the wind)                                                                                                                      |
| `ripple: { top, amount, period }`      | rows under `top` shift sideways in bands of 2: water. Only that layer kind                                                                                                           |
| `plume: { foot, lean, sway, period }`  | rows above `foot` lean, most at the top: smoke. NOT for hanging roots (fixed at the bottom)                                                                                          |
| `flow: { name, x, y, frames, period }` | ONE looping sheet (frames side by side) laid over a spot of the layer. **Oxen idling at 0.75 are this**: the layer's own picture must not hold the oxen, or a moved head shows twice |
| `lights: [[x, y]]`                     | `glow-halo.png` added at those pixels, breathing (alpha about 0.24 to 0.38)                                                                                                          |
| `order`                                | draw order in place of parallax (a reflection over water, pillars over all)                                                                                                          |
| `uncut`, `inZone`, `ride: false`       | ignore `cutAt`; stop at the zone's right wall; do not hang in the air on an open-sky ride                                                                                            |

Layers are always drawn source-over with their own alpha. **No additive layer** (see gap 1).

### Where a layer lands, and how wide it must be

Copies laid = `max(1, floor(stretch * parallax / width))`, never past the stretch. There is no endless
tiling: a layer too narrow runs out; one too wide is simply cut by the view. x on screen:

- default: `(stretchFrom - camera) * p + 192 * (1 - p) + shiftX`: at a later zone's first screen its
  left edge stands at 151 (p 0.12), 106 (0.25), 38 (0.45), -13 (0.6): paint may start there, or use
  `shiftX: -160 / -110 / -40`, or
- `anchor: 'zone'`: `(zone.left - camera) * p + shiftX`: 0 at the zone's first screen. Simplest.

Width that covers a whole zone when anchored (from its first screen until the next stretch):

| parallax               | 3 screens | 2 screens | what 17-20 ship              |
| ---------------------- | --------- | --------- | ---------------------------- |
| 0.03 plate             | 504       | 504       | 504x216 always, RGB          |
| 0.12 far               | 517       | 471       | 490 to 728                   |
| 0.25 mid               | 662       | 566       | 760                          |
| 0.45 near              | 884       | 711       | 900                          |
| 0.6 (water, back wall) | 1050      | 820       | 1512, 904                    |
| 0.8                    | 1272      | 965       | 1500                         |
| 1.0 front, set pieces  | 1494      | 1110      | 1344                         |
| 1.2 front              | 1716      | 1255      | 1000 to 2200                 |
| 1.3 front              | 1827      | 1328      | 1000 to 1900, with bare gaps |

The plan's strips of 504 w at 0.12 fit 2-screen zones; for 3 screens make them about 520, or anchor
them and let the last 13 px fade with the zone. The plan's `sp-moat-surface` (504 at 0.6) lays only
1 copy in a 3-screen zone (stretch 1452 * 0.6 = 871): repeat it to 1008+ in the picture. `sp-dig-back`
(504 at 0.6) in 2 screens also gives 1 copy: repeat to 1008. Bokor's `back-cellar-long` is 904x216.
At parallax 1 or more the default placing starts far left (-218 at 1.2): use `anchor: 'zone'`.

**Drifting layers** draw each copy twice (`x + shift` and one width back), so the layer reaches up to
one width left into the zone before. Give it `fade: true`, or the same layer in both zones (as Bokor's
fog). The picture must tile (`looped()` in `concepts/stages/bokor/scripts/bk_fx.py` cross-fades ends) and
be repeated inside the file so one copy crosses a 3-screen zone: a 504 tile twice (1008) at 0.5, three
times (1512) at 0.6 to 0.8, four times (2016) at 1.15. Keep it short (54 rows) and place it by `offsetY`.

### Copy-ready scene (all fields checked against the loader)

```js
const far = (name) => ({ name, parallax: 0.12, anchor: 'zone', fade: true });
const mid = (name) => ({ name, parallax: 0.25, anchor: 'zone', fade: true, ride: false });
const near = (name) => ({ name, parallax: 0.45, anchor: 'zone', fade: true, ride: false });
const DUST_BACK = { name: 'dust-low-back', parallax: 0.5, drift: 0.12, offsetY: 150, fade: true };
const DUST_FRONT = { name: 'dust-low-front', parallax: 1.15, drift: 0.2, offsetY: 182, fade: true };

forest: {
  plate: { name: 'back-forest', parallax: 0.03 },
  grade: { multiply: ['morning', 0.1], sun: ['sunGold', 0.1, 'left'] },   // sun is on the upper LEFT
  layers: [far('forest-far'), mid('forest-mid'), near('forest-near'),
    { name: 'ox-camp', parallax: 0.75, anchor: 'zone', shiftX: 60, once: true, fade: true, ride: false,
      flow: { name: 'oxen-idle', x: 0, y: 118, frames: 4, period: 40 } },
    DUST_BACK],
  fronts: [{ name: 'forest-canopy', parallax: 1.2, anchor: 'zone', bob: 1 },
    { name: 'forest-front', parallax: 1.3, anchor: 'zone' }, DUST_FRONT],
  ambient: FOREST_AIR,
}
```

## 5. Draw order of a frame

1. `plate`(s), then `layers`, then air on plane `back`. **Back air is behind the ground, its back walls
   and dress**: in the Dig and wherever a `back` wall fills the view, use plane `front`.
2. Lake and moats; the tiled ground, laid once per stretch into a canvas: back walls, `behind` dress,
   blocks, dress; then its lamps' halos; then live dress; then decks from pictures.
3. End door and way in, struck trees, platforms, cover tells, pool water, exits (raft, hoist).
4. The zone's `lights` (washes, cones, glows): over ground and dress, **behind the fighters**. Our breakables, fences and planks come
   after them (`propsInLight`). `shade` and `lamp` lights are laid with the ground in step 2, on its stone alone (see `pieces.md`).
5. Timber props, crumbles, falling blocks, crates, road props, pickups, hazard marks.
6. Fighters, near lake water, projectiles, particles.
7. Air on plane `front`: over the fighters (so its light falls on them). 8. `fronts`. 9. Air on plane
   `over`. 10. Foreground clumps. 11. `grade`. 12. Flashes, vignette, HUD.

Dress is never in front of the fighters. What must be is a `front` layer at parallax 1 with
`anchor: 'zone'` (Koh Ker's `moat-gate-front`). There is no vertical camera, so all 216 rows of a
picture are seen; the HUD lies over the top rows (Koh Rong dropped its moon 18 rows to clear the score).
Shake moves everything but the plate. `shakeOverscan: true` on the mission stretches the layers over the still line it opens at
the edges (Koh Ker); ours is `'edges'`, which stretches nothing and mirrors the picture's own last pixels into the bare strips on
all four sides, under the HUD (`src/render/shake-edges.js`): no layer needs spare art for the shake.

## 6. Ambient effects (`src/render/scene/ambient/index.js`)

All: `{ kind, plane: 'back' | 'front' | 'over', color?, ride?: false, withLayers?: true }`. They are pure
functions of the tick and camera (hashes, never `Math.random`), so replays match. In a scene `x` is an
offset from the zone's left wall; `y`, `top`, `bottom` are SCREEN ROWS (write them as `184 - rise`).
`drift` = share of the camera's movement: 1 = stands in the world, 0.3 = far, 1.1 = nearer.
Emitters take `drift: 1` and no `tileWidth` to stand once at their spot. **Give `drift` always**:
emitters without it hang on the screen (default 0).

Cost = average rects a frame, measured by running the real drawers; "area" in screens when it matters.

### What this mission needs

| kind           | fields (units, default)                                                                                                                                                                                                                                                                                                                         | colour                                    | rects                                               |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | --------------------------------------------------- |
| `shafts`       | `shafts: [{ x, width, floor? }]`, `slope` (px right per px down, 0.45 = light from the upper left), `drift` or `world: true`, `alpha` (plain peak, 0.1); `fade: [top, foot]` makes it additive with soft edges and a breath of 3 s; `motes: n` per shaft; `floor` row makes it end in a pool. A plain shaft ends at row 184 whatever the ground | `shaft` (+`mote`)                         | 66 plain, 196 with `fade`, 127 with floor and motes |
| `motes`        | `count`, `drift`, `top`, `bottom`; rise slowly, twinkle, 1 px                                                                                                                                                                                                                                                                                   | `mote`                                    | 0.75 each                                           |
| `coneMotes`    | `cones: [{ x, top, bottom, width }]`, `count` 9 a cone; sink inside a shaft                                                                                                                                                                                                                                                                     | `mote`                                    | up to 9 a cone                                      |
| `leaves`       | `count`, `drift`, `wind` (px a tick, + right), `fleck: true` (3x2, else 2x1); fall 0.25 to 0.6 a tick over the whole height                                                                                                                                                                                                                     | `leaves` [any n]                          | 2 each                                              |
| `mist`         | `y`, `height`, `drift` 0, `strength` 1 (alpha 0.10, 0.14, 0.18 bands); **always creeps LEFT**                                                                                                                                                                                                                                                   | `mist`                                    | 142, 0.2 screens                                    |
| `sandDrift`    | `count`, `top`, `bottom`, `wind` 0.5 (right), `drift`; low streaks 3 to 11 px. The best ground dust in code                                                                                                                                                                                                                                     | `sandDrift` [n]                           | 1 each                                              |
| `gusts`        | `count`, `speed`, `length`, `top`, `bottom`, `drift`, `alpha` 0.6; blows LEFT, a **negative speed blows right** (Preah Vihear)                                                                                                                                                                                                                  | `gusts` [2]                               | 1 to 2 each                                         |
| `veil`         | `y`, `height`, `thickness` 0.2, `wind` 0.6, `drift`; whole screen swells with the storm; left, a negative wind rolls right                                                                                                                                                                                                                      | `veil`                                    | 50, 1.1 screens                                     |
| `plumes`       | `count`, `speed`, `y`, `drift`; dust rolling at a foot line; left, negative = right                                                                                                                                                                                                                                                             | `plume`                                   | 3 each                                              |
| `smoke`        | `emitters`, `drift`, `lean` 1 (right) or -1; also stone dust off a ledge (`color: 'brickDust'`)                                                                                                                                                                                                                                                 | `smoke`                                   | 4 each                                              |
| `trickle`      | `emitters: [{ x, y, fall }]`, `drift: 1`; sand in spells. `drops: true` = water drips                                                                                                                                                                                                                                                           | `trickle` [2]                             | 7 each                                              |
| `shimmer`      | `emitters`, `width`, `height`, `drift`: heat over rock                                                                                                                                                                                                                                                                                          | `shimmer`                                 | 21 each                                             |
| `birds`        | `period` ticks, `y`: 3 to 5 birds of 5 px in a V, **right to left**, crossing in 12 s                                                                                                                                                                                                                                                           | `bird`                                    | 11                                                  |
| `vultures`     | `count`, `x`, `y`, `radius`, `turn` 0.009, `drift` 0.1: soaring kites, 9 px                                                                                                                                                                                                                                                                     | `vulture`                                 | 5 each                                              |
| `butterflies`  | `count`, `top`, `bottom`, `drift`                                                                                                                                                                                                                                                                                                               | `butterflies` [n]                         | 4 each                                              |
| `glints`       | `count`, `top`, `bottom`, `drift`, `left` 0, `span` 416 (screen px wide), `seed`                                                                                                                                                                                                                                                                | `glints` [1-3]                            | 0.4 each                                            |
| `flames`       | `emitters`, `drift: 1`, `size` 6 (3 = candle, 8 = basket, 10 = big), `round: true`                                                                                                                                                                                                                                                              | `flame` [outer, middle, core] + `glow`    | 18 to 39 each                                       |
| `lightSprites` | `lights: [{ name, x (centre), y (TOP row), width?, height?, alpha, flicker 0.12, pulse?, parallax 1, whenReady? }]`; additive only; `pulse` = breath in ticks (10% to 100%); `whenReady` = lit once the exit waits                                                                                                                              | needs `shaft`                             | 1 picture each                                      |
| `seaStrip`     | `sprite`, `from`, `to`, `surface` (top row), `drift` (+ right), `alpha`, `swash { reach, period, rise }`, `shore [[x, y]]`; tiles an fx picture along a stretch of the WORLD, source-over                                                                                                                                                       | needs `seaGlow` or `color: 'mote'`        | 1 to 3 pictures                                     |
| `seaTrails`    | `trails: [{ sprite, from, to, y, speed, every, start, alpha, near: [a, b] }]`: a picture that crosses and is flipped going left; additive only                                                                                                                                                                                                  | needs `seaGlow` or `color`                | 1 picture                                           |
| `boatMirrors`  | `y, alpha, period, mirrors: { <boat kind>: [fx names] }, wake: { frames, period, y, under, alpha }`: under each convoy boat its reflection, frames as wide as its sprite, and one wake behind the last boat under way; clipped to the open water; plane `front` lays it over the near swell                                                     | needs `glints`                            | 1 picture a boat, 1 wake                            |
| `waterStrip`   | `from`, `to`, `surface`, `depth`, `drops`, `shimmer`: edge-on pool with waders' rings, in code                                                                                                                                                                                                                                                  | `cisternWater` [deep, under, line, glint] | about 50, not measured                              |
| `puddleRings`  | `spots: [{ x, y }]`                                                                                                                                                                                                                                                                                                                             | `glints`                                  | 3 each                                              |
| `hideTell`     | none; a hat over the cover. **Needs `hat` or it throws** (`colors.hat` is read unguarded). Not wanted: our tell is the dove                                                                                                                                                                                                                     | `bird`, `hat`                             | -                                                   |

Also there, not for us: `rain`, `rainSpan`, `rainSplashes`, `sheen`, `splashes`, `strike`, `cloudFlash`,
`lightning`, `fogTide`, `fogDevils`, `lanternArcs`, `steam`, `steamPuffs`, `steamWisps`, `ash`, `embers`,
`sparks`, `glow`, `plume`, `braziers`, `mirage`, `devil`, `tumbleweeds`, `pennants`, `lampIntro`,
`ghostLights`, `glowSteps`, `beamSweep`, `windCurl` (the zone wind's cue; up to 1882 rects while it warns).

### Recipes for the plan's air

| Wanted                           | Today                                                                                                                                                                                                                                                                                                           |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| slow parallel dust shafts        | `shafts` in code, `slope: 0.45`, `fade: [0.22, 0.1]`, `drift: 0.7`; 196 rects each, so 1 or 2 in view (plain with `alpha: 0.2`: 66). Or a painted shaft cut into `fx/`, as `lightSprites` with `parallax: 0.7` and `pulse: 420`: 1 draw each, richer. They stand on their parallax; they do not slide with time |
| a shaft that lands on a floor    | `shafts` plane `front`, `world: true`, `floor: <row>`, `motes: 8` (Ta Prohm's yard), or a zone-light `cone` behind the fighters                                                                                                                                                                                 |
| dapple on the ground             | see gap 3; today a soft ellipse per spot: zone light `glow` (behind the fighters) or `lightSprites` (on them too), one entry a spot, `y` set to that spot's walk row                                                                                                                                            |
| drifting motes                   | `motes` back 12 to 26 + front 8 to 10; used in most zones of 17 to 20                                                                                                                                                                                                                                           |
| low ground dust                  | painted: a layer with `drift` (behind at 0.5, front at 1.15); or `seaStrip` with `color: 'mote'`, at road pace. In code: `sandDrift` with `top: walkRow - 12`                                                                                                                                                   |
| leaves falling                   | `leaves`, `wind: 0.12`, `fleck: true`, 8 to 16. Winged seeds: a second one with `color: 'seeds'`. Painted leaves (`sp-fx-leaves`) are only 2 to 4 w at game size: not worth cutting but for the litter burst                                                                                                    |
| hot wind on the rims and terrace | `gusts` with `speed: -2`, `color: 'windStreaks'`, `plane: 'back'`                                                                                                                                                                                                                                               |
| flames and halos                 | dress with `frames` for the flame and pole, `lightSprites` for halo, pool and wall wash (section 8)                                                                                                                                                                                                             |
| glints, lotus                    | `glints` + lotus as animated dress (`'mt-lotus': animated([...], 40)`) or painted in the water layer                                                                                                                                                                                                            |
| egrets, fish on the raft         | free: any lake zone draws a flock of 3 painted egrets every 16 s and leaping fish (`src/data/lake-life.js`)                                                                                                                                                                                                     |

<!-- prettier-ignore -->
```js
export const FOREST_AIR = [
  { kind: 'shafts', plane: 'back', slope: 0.45, drift: 0.6, alpha: 0.2,
    shafts: [{ x: 60, width: 14 }, { x: 170, width: 20 }, { x: 300, width: 10 }] },
  { kind: 'shafts', plane: 'front', world: true, slope: 0.45, fade: [0.24, 0.14], motes: 8,
    shafts: [{ x: 90, width: 22, floor: 184 }] },
  { kind: 'motes', plane: 'back', count: 22, drift: 0.4, top: 40, bottom: 176 },
  { kind: 'motes', plane: 'front', count: 8, drift: 1.1, top: 50, bottom: 186 },
  { kind: 'leaves', plane: 'front', count: 12, drift: 1.1, wind: 0.14, fleck: true },
  { kind: 'sandDrift', plane: 'front', count: 12, top: 158, bottom: 186, wind: 0.35, drift: 1 },
  { kind: 'birds', plane: 'back', period: 900, y: 38 },
  { kind: 'butterflies', plane: 'back', count: 4, top: 110, bottom: 170, drift: 0.6 },
  FOREST_GLOW, // lightSprites: section 8
];
```

## 7. Dress: pieces, frames, life

Backdrop side (`dress: { name: place }`, picture `dress/<name>.png` unless `file`):

| Field                                 | What                                                                                                                                                                                             |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `anchor: 'left'`                      | x is its left edge; default is its middle                                                                                                                                                        |
| `sink`                                | rows set down into the ground (2 to 3 when a contact shadow is painted under its foot)                                                                                                           |
| `lift`                                | a hanger's rows up into what it hangs from                                                                                                                                                       |
| `behind: true`                        | behind the ground blocks (still pieces only: a live one is always drawn over the ground)                                                                                                         |
| `lit: [[x, y]]`                       | halo at a flame. **Only for still pieces.** With `frames` it draws nothing: use `lightSprites`                                                                                                   |
| `frames: [files], period`             | loops, each copy on its own beat. Repeat names to pause: `['gecko-0','gecko-0','gecko-1','gecko-0']`                                                                                             |
| `wind: true`                          | first half of `frames` when calm, second half while the zone's `wind` gusts                                                                                                                      |
| `awake: file`, `wakes`                | another picture while the zone's boss is up (default), for 150 ticks after a raider bursts from cover (`'flush'`: Koh Ker's oxen lift their heads), or once its own cover is sprung (`'sprung'`) |
| `flies: { dx, dy, ticks }` + `frames` | unseen until any raider bursts from cover, then plays and moves: birds going up. Fires for EVERY piece at every burst                                                                            |
| `bolts: true`                         | runs off (3 px a tick, fades in 40) when a hero is within 60 w; once a run; one picture, no frames                                                                                               |
| `live: true`                          | a still piece drawn after live ones (the cart in front of the oxen)                                                                                                                              |

Zone side: `dress: [[offset, name, where, lift?]]`, `where`:
nothing = on the ground, first in list = furthest back; a number = that many px over the ground (negative
= down the face); `'behind'`; `'top'` = the highest deck there; `'hang'` = from a block's underside;
`'sky'` = from the top of the screen. `covers: [[offset, piece, { width, height, tuft: [dx, dy], where, stir, sprung, rise }]]`
are dress too: do not list them twice.

- **Swaying roots**: only `'hang'` and `'sky'` pieces sway, stiffly, 1.5 px either side in 4.7 s, behind the
  fighters. The engine picks the tallest of a family that clears the floor by 24 px: name them
  `hang-root`, `hang-root-104`, `hang-root-128`, `hang-root-152` (Ta Prohm). If none fits, none is drawn.
- **Sizes**: 1 texel = 1 w, never scaled. The prompts' "s" sizes are half: oxen 110x70 s is 55x35 w
  (Koh Ker's are 88x44). Only `fx/` pictures can be drawn smaller (`width`, `height`).
- Still dress costs nothing a frame (baked in the stretch); live dress 1 draw each while its stretch is
  in view, with no culling to the screen: keep a zone under about 40 live pieces.
- Contact shadows and cast shades are dress too: Koh Ker's `contact-16/24/32/48` (3 rows) and
  `shade-16..96` (12 rows, `anchor: 'left'`), laid by hand (`17-koh-ker-tiers-light.js`).
- Helpers to copy: `strew`, `each`, `inWall`, `overLip` in `specs/20-banteay-srei-dress-kit.js`.

**Doves as the tell.** `hideIn(kinds, { cover, tell })` with:

<!-- prettier-ignore -->
```js
export const DOVE_TELL = { sprite: 'dove-tell', period: 120, twitch: 8, glintRange: 120, burst: 'leaves',
  flush: 'dove-flight', flushTicks: 6, flushRise: 0.6, flees: true };
// dress: 'dove-tell': animated(['dove-0', 'dove-1'], 6), 'dove-flight': animated(['dove-2','dove-3','dove-2','dove-3'], 5)
```

(the shape of Koh Rong's gull and Bokor's crow, 12 to 16 px birds). `flees` = it goes while he gathers
himself (22 ticks). It climbs straight up only; add `flies` pieces beside it for a flock going off to
the right. A dove at rest on an EMPTY cover is plain dress (`[at, 'dove-rest', 'top']` will not find a
cover's top: give the height as a number, `[at, 'dove-rest', 36]`).

## 8. Light on the zone

**Grade** (whole picture, under the HUD): `{ multiply: [name, a], lift: [name, a], sun: [name, a, 'left'], phaseTwo, fadeOver, fadeTint }`,
names from the theme's `grade`. Used values: multiply 0.06 to 0.28, sun 0.05 to 0.16 (0.32 in a climax), lift
(a screen wash) 0.1. `sun` is a glow 180 w wide on ONE side; ours is always `'left'`. Neighbours blend
over the last 192 w; a ride blends from one to the other. A side in a colour not in the theme is skipped silently.

**Zone lights** (spec `lights`, behind the fighters; colours from the theme's `lights`):

```js
{ kind: 'cone', at: 120, topRise: 200, floorRise: 0, topWidth: 30, floorWidth: 56, slant: 60, alpha: [0.2, 0.08], pool: 0.18, color: 'cone' }
{ kind: 'wash', color: 'shade', from: 400, to: 520, topRise: 44, bottomRise: -16, alpha: 0.12, alphaTo: 0.4, blend: 'multiply', litAlpha: 0.2, cut: true }
{ kind: 'glow', piece: 'pool-amber', at: 436, rise: 2 }   // a DRESS picture, centred, source-over
```

`slant` default 12 px right over its fall. `cut` lets cones cut holes in the wash (not with `alphaTo`).
A cone costs 246 rects: 2 or 3 in view at most; a painted shaft as `lightSprites` is 1.

**Tints.** `enemyTint: [name, alpha, blend = 'multiply', rim]` over raiders and boss standing in the zone (`rim`, a tint's name, outlines them),
`raiderTint` raiders only (wins), `sunkTint: { tint, rim, spans }` below the road. Names from `tints`.
Costs one more tinted frame a raider. **The heroes, doors, props and platforms are never tinted.**
Use for the Dig (`['digShade', 0.25]`) and the Fig Ruin (`['gold', 0.26, 'screen', 'figEdge']`).

**Halos.** `glow-halo.png` in the folder is one picture shared by `lit` dress, layer `lights`, landings and
rides. 31x31 to 48x48; RGB on black is fine, it is added.

**A torch** as Banteay Srei builds it: dress `torch` (4 frames, period 6) + three `lightSprites`:

```js
const torch = (x, floor) => [
  { name: 'wash-torch', x, y: floor - 62, alpha: 0.5, flicker: 0.18 }, // 44x64
  { name: 'halo-torch', x, y: floor - 65, alpha: 0.6, flicker: 0.2 }, // 48x48
  { name: 'pool-torch', x, y: floor - 6, alpha: 0.6, flicker: 0.15 }, // 72x12
];
```

**Light added onto a bright picture hardly shows** (Koh Rong found it on sunlit sand and lays rings
source-over instead). This mission is sunlit almost throughout: additive dust at the plan's 0.2 to 0.4
over a pale sky or lit brick will vanish or wash to white. Cut the dust with **brightness as alpha**
(`cleared()` in `concepts/stages/koh-ker/scripts/kk_fx.py`, `glow()` in Bokor's `bk_cut.py`) so the
same picture can be laid source-over (`fronts`, `seaStrip`) or added (`lightSprites`).

## 9. Water

- **Gaps with water seen**: zone `moats: [[from, to, 'pool']]`; **a causeway standing in water**:
  `shallows: [[from, to]]`. Both draw a flat band from row 196 (12 under rise 0, fixed) to the screen's
  foot, alpha 0.85, in the theme's `pool` colours, over the feet of dress and ground, with a line and
  glints; `poolRipples: true` moves dashes on it. Things floating on a pool are raised by hand: its bed
  is deep, so Banteay sets lotus pads at `146`, buds `147` over the "ground" of a pool span.
- **A painted front water** (`sp-moat-water`): `seaStrip` with `surface: 196`, `drift: 0.1`, in the spans of
  water; bodies sink behind it. Koh Rong's `sea-night` is 456x93.
- **The moat seen across**: a layer at 0.6 with `ride: false` (Koh Ker's `moat-water`), or with `ripple`
  (Banteay's, 752x216, `{ top: 170, amount: 1, period: 80 }`), `glints` over it on plane `back`.
- **The raft (lake zone)**: backdrop `lake: true` + `lake.png` (drawn from row 186, drifts 0.15) and
  `lake-front.png` (from row 196, see-through, drifts 0.35), tiled at world pace over the span.
- Still water below a high deck: `waterStrip`.

## 10. Gaps: what the plan wants that is not there, and the smallest change

1. **Additive layers** (dust-low, shafts as tiling sheets). Layers are source-over. Either cut to alpha
   (no code) or add `blend`: in `src/render/scene/zone-scenes.js` `drawLayer`, set
   `context.globalCompositeOperation = layer.blend ?? 'source-over'` round the tiles and restore it.
2. **Dust that doubles for four seconds after a fall, and oxen, doves or leaves that react to it.** Nothing
   in the air knows of a fall; `wakes: 'flush'` and `flies` answer only to a raider bursting from cover.
   Change: the topple sets `game.lastFall = { tick, x }`; `src/render/scene/ground.js` `sinceFlush` also
   counts it (oxen startle and dove flocks go up for free); a `stirs: 2` field read in `drawLayer`
   (`look.game`) and in `light-sprites.js` multiplies alpha and eases back over 240 ticks. Particles thrown
   by the sim (`addDust`, `burstLeaves` in `src/sim/fx/`) need no render change.
3. **Dapple clipped to the tiles and swaying.** No effect clips to the ground, none sways sideways. Skip the
   clip: put each dapple patch at its floor's row. Sway: `sway: { reach, period }` in
   `src/render/scene/ambient/light-sprites.js` `drawLight` (add `reach * Math.sin(...)` to `x`). A true clip
   needs `game.terrain`: a path from `groundAt` and the platforms round the draw, same file.
4. **Hanging roots and boughs that sway in FRONT.** A front layer only bobs. Add `hang: { to, amount, period }` to
   `bendOf` in `src/render/scene/layer-warp.js`: like `plume` turned over, rows shifted more the lower they
   hang. One draw a 3-row band, about 24 for a 72-row picture.
5. **Hornbills, egrets, a kingfisher flying across, painted.** `birds` are 5 px code marks; `seaTrails` moves a
   picture but adds it (a dark hornbill vanishes) and has no frames. Add `blend` and `frames, period` to a
   trail in `src/render/scene/ambient/sea-trails.js` (`drawFx` already takes `blend` and `flip`), used as
   `{ kind: 'seaTrails', color: 'bird', plane: 'back' }`; add a `parallax` as `light-sprites.js` has.
6. **Fighters' shadows that shorten zone by zone.** `drawShadow` in `src/render/fighters/draw-fighter.js` is a
   fixed bar, 14 w by the fighter's scale, 2 rows, alpha 0.35, always under the feet. Would need a scene
   field (`shadow: { width, shift, alpha }`) passed as `zoneTint` is. Low value: put long shadows in the
   dress (`shade-*`) and skip it.
7. **Phnom Da's door tinted gold in code.** Not possible: doors are not tinted. The way is another baked sprite
   (`entryAtDusk` / `DuskOut` in `props-layout.js`, `door-sprites.js`), or the zone's grade alone.
8. **Lions' amber eyes far off, seen from the Ravine**: possible today. `lightSprites` plane `back`,
   `parallax` and x worked out as that layer's, `pulse: 240`.
9. **A lit candle with a halo in one piece**: `lit` is ignored with `frames`. Either use both lists as Banteay
   does, or in `src/render/tiles/tile-live.js` `drawPlaying` call `drawLights` when `art.lit` (5 lines).
10. **One-shot pictures (the dust burst along a fallen tower).** No ambient kind plays once on an event. Either a
    strip in `src/data/fx-sprites.js` (`assets/sprites/fx/`, half scale, so "s" sizes hold; loaded for every
    mission), spawned by the sim, or with gap 2's hook a dress piece with `flies: { dx: 0, dy: 0, ticks }`.
11. A new ambient kind = a file in `ambient/`, a line in its index, a test in `test/unit/render/ambient/`.

**Rides** have air of their own (`ambient` in the ride's art, plane `front`, `x` on the screen, plus
`during: [from, to]` in shares of the ride and `layer: <shaft picture>` to scroll with it; `ride-air.js`).

## 11. Sizes, cost, preload

| Road         | PNG on disk (KB) | files | unpacked (MB) |
| ------------ | ---------------- | ----- | ------------- |
| ta-prohm     | 3160             | 178   | 15.8          |
| preah-vihear | 1821             | 212   | 19.5          |
| koh-ker      | 1778             | 347   | 30.9          |
| bokor        | 2672             | 282   | 35.2          |
| koh-rong     | 2393             | 328   | 21.4          |
| banteay-srei | 1787             | 306   | 25.3          |

- **No test and no check limits scenery size, count or rects.** Limits that exist: enemy sheets under 64 MB
  unpacked in all (`enemy-sheet-memory.test.js`), hero strips (`hero-strip-memory.test.js`), and a fight frame of
  mission 1 under 900 rects (`phone-heat.test.js`, not ours). Hold to: under 3 MB on disk, under 30 MB
  unpacked, under about 500 rects of air in any zone (Ta Prohm's yard, the worst, averages 923; Banteay's
  zones 32 to 182 by using pictures for light).
- **Loading**: everything the backdrop record names (plates, layers, fronts, flows, fx, halo, kits, dress and all
  its frames, decks, rides) loads at once when the mission is first drawn; the loading screen holds the clock
  until each has loaded or failed. A missing file is just not drawn: no error, no test for most (below).
  Then the NEXT mission's backdrop starts loading, so ours loads during the mission before it.
- **Pictures are never freed**: `view.backdrops` keeps every road played (`src/render/scene/backdrop.js`), each image also as an
  `ImageBitmap`. Unpacked size is what a phone pays: crop transparent rows (`offsetY`) and columns. A
  1827x216 front is 1.6 MB; the same cut to its 60 painted rows is 0.44 MB.
- Each zone's ground is one more canvas: stretch width x 216 rows, or 648 with an autotile kit (3.8 MB for
  3 screens), laid ahead of the heroes and let go behind them (section 15).
- A picture not named in the record never loads, but still ships and goes into the offline
  download: do not leave spares there. Plates are RGB, everything else RGBA.

## 12. Tests that will look at this mission by itself

- `test/unit/data/backdrops.test.js`: theme in both indexes and used by a mission.
- `test/unit/data/tile-road-scenes.test.js`: every zone has a scene, a `plate` and a listed kit; plates, layers,
  fronts, back textures, decks and dress (first file only) are on disk; kits are 128 wide and 128 high (autotile
  128, 144 or 176); every placed dress name is in the record. It does **not** check `fx`, `flow`, `awake`, later
  `frames`, `daybreak`, `glow-halo` or that a `lightSprites` name is in `fx`: write that test for this road
  (`test/unit/data/sambor-prei-kuk.test.js`, beside `banteay-srei.test.js`), and that every effect's colour exists.
- `test/integration/render/scenery.test.js`: the first zone's plate is drawn, no `ground.png`, and the first screen's
  picture changes between tick 2 and 90 (some air must move there).
- `test/unit/data/zone-scenes.test.js` (216 tall, 256 wide, fits its zone) skips roads with `crossSection: false`.
- `test/unit/data/tile-road-rules.test.js`: surfaces on 8 px steps, fights on level runs of 112 w (terrain).
- Lint: no hex outside `src/art/`; 150 lines a file, 40 a function, 4 parameters, complexity 10.

Look at it in the map tour (`dev/tour/`), which plays every zone and ride in the real game.

## 13. The paintings already made

The plan's "Nothing has been run" is out of date: about 155 files are in
`~/ComfyUI-Shared/output/sambor-prei-kuk/`, second tries in `~/ComfyUI-Shared/output/round-2/sambor-prei-kuk/`
(names `-r2`, `-r2b`). Looked at for this note:

- `sp-fx-dust-low` and `-b` are unusable: a nearly black purple dither. `-r2` / `-r2b` are real gold dust, mauve at
  the top and dense at the foot: cut to alpha, tint pale gold, thin the foot, make it tile, squash to 54 rows.
- `sp-fx-dust-shafts` (5 clean parallel shafts from the upper left) beats `-b`. Cut each alone into `fx/`, 60 to
  110 x 200 w. They lean 0.4 to 0.5, so `slope: 0.45` in code matches.
- `sp-fx-dapple`: patches of dots, no canopy shape. Cut 4, squash each to about 60 x 10 w for a floor seen edge-on.
- `sp-fx-light`: discs, pools, a doorway, 2 shafts, glare, sparkle: straight into `fx/`. `sp-fx-flame`: the 4 frames
  of a row barely differ; use `flames` in code at the wick, or 2 frames plus `flicker`.
- `sp-fx-dust-burst`: 5 opaque billows, lay source-over; the fourth has a heart-shaped hole, mend or skip it.
- `sp-forest-canopy`: 4 or 5 huge leaves a bough, each 20 to 40 w at the planned size: out of scale. `sp-mock-forest`
  has a far better canopy of round leaf masses. `sp-fig-hang`: 5 separate bunches, good as `'sky'` dress and front.
- `sp-life-oxen`, `sp-life-doves`: 3 and 4 poses, all facing RIGHT; erase the painted ground line under the oxen;
  ox pose 2 grazes. `sp-life-birds`: 3 hornbill wing poses, only 1 flying egret (let it glide).
- `sp-moat-surface`: lotus band whose ends do not match. `sp-moat-water`: bricks and a hoop painted in it: tile the
  left third only, or use the `pool` colours. `sp-forest-far`: a bright broken scrap of tower at its right: erase it.

## 14. Air and light per zone, in this engine's terms

| Zone    | Back                                                                  | Front                                                                               | Grade                                                  | Lights and life                                                                                                       |
| ------- | --------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| forest  | 3 painted shafts at 0.7, motes 22, birds, butterflies, dust layer 0.5 | 1 world shaft with a floor by the spirit house, leaves 12, motes 8, dust front 1.15 | morning 0.10, sun left 0.10                            | spirit house candles, torch at the landing; oxen as a `flow` layer; dove tells                                        |
| raft    | glints on the far water at 0.6, free egrets                           | glints on the near water, 1 or 2 leaves                                             | clear 0.04, sun left 0.06                              | jetty torch (a landing sprite's own `lights` and `flames`)                                                            |
| moat    | glints 18, birds, motes 8                                             | dust front thin, dragonflies as dress                                               | clear 0.05, sun left 0.08                              | lotus dress on pools, `poolRipples`                                                                                   |
| ravine  | shimmer on the rims, a kite (`vultures` 1), gusts right 8             | motes 8 at 1.4, sandDrift 14                                                        | hot 0.10, sun left 0.14                                | multiply `wash` in the bed and cave, one candle `glow`; far amber eyes                                                |
| fig     | shafts 3, motes 24                                                    | 1 world shaft, leaves 14, roots as a front layer                                    | leaf 0.14, sun left 0.05                               | dapple `glow`s, candles, dig camp torches, geckos                                                                     |
| dig     | nothing (a back wall hides it)                                        | motes 14, `coneMotes`, trickle at the loose blocks                                  | dig 0.14                                               | painted day shafts x 3 as `lightSprites` (Bokor's cellar lays each twice, 0.85 + 0.45), dark `wash` 0.22, `enemyTint` |
| terrace | birds, motes streaks (`gusts` right 10)                               | sandDrift 10                                                                        | noon 0.03, lift 0.06, sun left 0.08; `phaseTwo` hotter | no torches; marigolds and doves in `afterBoss`                                                                        |

`afterBoss` can only add air (petals, birds, a `lightSprites` wash). It cannot add dress: the marigolds hung on
the lions at the end belong to the statue's own picture, or a `daybreak.douse` swap (a fire's picture for another).

## 15. How the mission is kept light (2026-12-22)

What it does, all without changing a pixel. "Before" is the worktree at 17:19 that day.

- **The backdrop is asked once.** `backdropSettled` (`scene/backdrop.js`) remembers a backdrop whose every
  picture is in; until then it asks them all, as before. `layersOfPlane` (`zone-scenes.js`) and
  `zonesHaveAir` (`scene-air.js`) keep their answer per mission.
- **The ground is laid ahead, a step a frame.** `drawChangedFrame` calls `layRoadAhead`
  (`tiles/road-ahead.js`) after the frame is drawn, never inside `renderFrame`, as the recorded runs count
  its calls. `tiles/laid-stretches.js` starts a stretch 1.5 screens before it shows (the one ahead first) and
  takes one step of `layingSteps` (`stretch-laying.js`): 8 columns of strip ground, one shade, or one half of
  a lamp. A stretch that shows before its last step is finished in that frame, so none shows half laid.
- **What is behind is let go** at 2 screens, at once after a ride (`stage.roadFrom`, but not while the ride
  still shows the zone it leaves), and when another mission starts.
- **Pixels are read once per shade and once per lamp**, over its own box, and the loops are 8 to 10 (shade) and
  3 (lamp) times faster.
- **Off screen, not drawn**: live pieces and lamp glows, on strip kits only (older roads keep their recorded
  calls).

A new laying job must be a generator that yields between pieces of work (`lib/steps.js` runs one to its end
for a test). A piece that changes the ground's picture must be in `piecesKey` (`stretch-pieces.js`), or a
crumbled ledge will not lay it again.

### Frame time, CPU slowed 4 times (ms of script a frame)

Median of three runs, old and new in turns, the first frame of a run left out.

| Where                | median before | after | 95% before | after |
| -------------------- | ------------- | ----- | ---------- | ----- |
| Dry Forest, walking  | 6.8           | 4.3   | 8.0        | 5.2   |
| Moat, walking        | 7.3           | 4.6   | 8.4        | 6.9   |
| Ravine, walking      | 6.7           | 4.5   | 8.4        | 6.0   |
| fall into the Dig    | 7.4           | 4.2   | 10.9       | 9.7   |
| lift to the Gallery  | 7.0           | 4.5   | 9.7        | 7.7   |
| Fig Ruin, fights     | 8.7           | 6.3   | 12.8       | 10.1  |
| Dig, fights          | 8.5           | 6.6   | 12.5       | 10.2  |
| Lion Terrace, fights | 7.1           | 5.2   | 10.1       | 8.4   |

On a quieter Mac, minutes apart: Sambor's fights 5.2 to 5.9 after, Banteay Srei's 4.0 to 4.5 (4.7 to 5.1
before). So Sambor still costs about a third more a frame.

The one long frame as a zone's ground comes into view:

| Zone         | before     | after                                             |
| ------------ | ---------- | ------------------------------------------------- |
| Old Moat     | 42 to 53   | 8 to 10                                           |
| Moat         | 119 to 158 | not walked: 34 steps, the largest 3 ms            |
| Ravine       | 157 to 191 | 18 to 19, laid before; 36 steps, the largest 4 ms |
| Fig Ruin     | 209 to 258 | 10; 79 steps, the largest 6 ms                    |
| Dig          | 145 to 212 | 13 to 22                                          |
| Gallery      | 39 to 55   | 8 to 11                                           |
| Lion Terrace | 42 to 71   | not timed on its lift: 20 steps, the largest 2 ms |

The test's hero cannot pass the walls before the Moat and the Ravine, so "before" there, and at the Terrace, is
the cost of jumping straight in. A jump (the tour's scrub, a test) still lays its stretch in one frame, as it did.

**The longest frame inside a fight did not change** beyond the spread of the runs: 15 to 19 before and 13 to 15
after at the Fig, 25 to 30 and 19 to 24 at the Dig, 21 to 28 and 23 to 25 at the Terrace. What is left there is
every mission's: `coverShakenEdges` (a copy of the screen during a shake, up to 13 ms) and `playMoveCues` (one
67 ms frame, seen once, as a boss sound was first made). The mission's very first stretch is also still laid in
one go, about 200 ms, under the loading screen.

### Memory of kept canvases, phone screen, one run from the first zone to the last

| Road         | before | most, after | at the boss, after |
| ------------ | ------ | ----------- | ------------------ |
| sambor       | 32.3   | 20.0        | 6.9                |
| koh-ker      | 20.4   | 14.1        |                    |
| banteay-srei | 10.6   | 8.8         |                    |

MB. Decoded pictures of roads already played (`view.backdrops`) are not in these figures and are still kept.

### Tried and dropped, as each changed a few pixels while the picture zooms on a punch

- Not drawing the plain ground under full tiles.
- A canvas of 288 rows in place of 648. It would take more than half of the memory above away. Whoever
  may change a handful of pixels in those frames can have it.

### Loading, from a built copy, 10 Mbit/s and 80 ms, HTTP/2 (as the live site answers)

The mission alone, asked for from the title, until the first tick of play:

| Road         | requests | KB   | seconds | HTTP/1.1, as `npm start` here |
| ------------ | -------- | ---- | ------- | ----------------------------- |
| sambor       | 1232     | 4399 | 4.8     | 19.9                          |
| banteay-srei | 301      | 2675 | 2.8     | 5.0                           |
| ta-prohm     | 180      | 3468 | 3.1     | 4.4                           |

In a run it loads during the mission before, so a player waits only on Continue or the mission list. With the
CPU also slowed 4 times: 5.7 s against 2.8 s.

**Is packing the small dress pictures worth it?** A little, and not first. 1085 of the 1232 files are PNGs
under 4 KB (745 KB). Packed for a test into four sheets, the same art asked for in one go took:

| Way      | apart, 1232 requests | packed, 151 requests |
| -------- | -------------------- | -------------------- |
| HTTP/2   | 4.6 s                | 4.1 s                |
| HTTP/1.1 | 19.7 s               | 4.7 s                |

The sheets came to 1215 KB, more than the files apart, as each file is indexed by its own few colours and the
mixed sheets had to be full colour; as lossless WebP the four were 434 KB. So on the live site packing gains
half a second, and it matters only where a server speaks HTTP/1.1. Fewer bytes gain more: 1 MB is 0.8 s.

How, once the art is still: a build step, not files in the repo, so painters keep one PNG a piece. It reads the
backdrop record's dress, packs pictures under 4 KB and 512 px by zone into sheets at most 1024 wide with a
1 px gap, groups them by palette so a sheet stays indexed (256 colours), and writes a map from name to
`{ sheet, x, y, w, h }`. The loader then cuts each piece out into its own bitmap (`createImageBitmap(sheet, x,
y, w, h)`), so no drawing code changes and no neighbour can bleed in. The offline list and
`bundle-game.js` must name the sheets and leave the packed files out.

### How it was checked

- The game's own picture, hashed every 7 ticks in both versions side by side: Sambor 1355 pictures (all zones,
  the ground between them, the rides, fights), Ta Prohm, Koh Ker, Banteay Srei and Bokor 230 each: none differ.
- `shots.mjs`, desk and phone: Sambor 204 shots, none differ. Banteay Srei 42, Ta Prohm 36, Koh Ker 51: one
  each differs, and does so between two runs of the old code too (the hero's idle pose in a run's first shot;
  a phone's touch buttons by 1 in 255).
- One fight picture differed once, under a heavy load, before the last changes. It never came back in 8 more
  runs of the same walk; its cause is not known.
- Tests: `test/integration/render/road-ahead.test.js`, `test/unit/render/backdrop.test.js`,
  `test/unit/render/tiles/`, `test/unit/lib/steps.test.js`.
