# Air: light, moving water, small life

## Files

- Pictures: `assets/backdrops/neak-pean/fx/air-*.png` (250), painted by `scripts/np_air.py`:
  `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_air.py` from `scripts/`. Its parts: `np_air_light`
  (shafts, dapples, the sun's road), `_far` (haze, shimmer, twinkles, lamp pools), `_water`, `_life` (fish,
  swallows), `_small` (butterflies, dragonflies, leaves, petals), `_birds` with `_wings`, `_stands`, `_stands_mid`
  (every egret, also the ones in `dress/`; run it alone after `np_dress_water.py`, which writes the old birds).
- Names loaded: `src/data/backdrops/neak-pean-fx.js`. Dressing pictures an air plays are added by `air()` itself.
- Helpers, all from `neak-pean-air-life.js`: `flock`, `visitor` (`-air-birds.js`), `haze`, `shimmerRows`, `sunRoad`
  (`-air-far.js`), `warmth`, `shine` (`-air-lamps.js`), `butterfly`, `dragonfly`, `litter` (`-air-small.js`), and
  `fish`, `swallow`, `glitter`, `motes`. `-air-kit.js` holds `air`, `loops`, `movers`, `lights`, `shaft`, `row`, `frames`;
  `-air-water.js` holds `spout`, `causticWall`, `causticArch`, `leaper`.
- One zone each: `neak-pean-air-{edge,gallop,causeway,pools,conduit,island}.js`, the scenes' own.
- **Shared life by zone: `neak-pean-life.js`**, one line a zone, from `neak-pean-life-lake.js` (edge, gallop, causeway)
  and `neak-pean-life-temple.js` (pools, conduit, island). `withLife` adds it to the scene, so no scene file is touched.
- Engine: `render/scene/ambient/np-life.js`, with the ways in `np-paths.js`, `np-flights.js` (flocks, a landing bird)
  and `np-falls.js` (butterflies, leaves); `render/scene/layer-air.js` (`airBehind`), `layer-stir.js` (`stir`).
- Tests: `unit/data/neak-pean-{air,life}`, `unit/render/ambient/np-{life,flights,falls}`,
  `unit/render/scene/layer-{air,stir}`, `unit/render/tiles/np-lamp-glow`.

## How a scene asks

x is the zone offset on the plane's own parallax, rows are the screen's (`row(rise)` = 184 - rise). In the zone's air
file, or in its entry of `neak-pean-life-*.js`.

| Wanted                   | Call                                                                                                           |
| ------------------------ | -------------------------------------------------------------------------------------------------------------- |
| Far egrets (14 px)       | `movers('back', flock([430, 62], [-90, 44], { count: 5, start: 500 }))`, screen spots                          |
| Near egrets (28 px)      | the same with `far: false`. Never both sizes over one scene (a test holds it)                                  |
| An egret that lands      | `movers('back', visitor(from, [x, foot], to, { parallax: 0.6, stay }))`; `near: true` on the road              |
| Haze behind the trees    | `movers('back', haze(row, { parallax, speed, alpha }))`                                                        |
| Shimmer on the far lake  | `movers('back', shimmerRows(topRow))`, two sheets at two speeds                                                |
| Dashes on the sun road   | `loops('back', sunRoad(sunX, [top, foot], { count: 26 }))`                                                     |
| Leaves stirring          | `stir: [[left, top, width, height], ...]` on the layer, boxes round the crowns in picture px                   |
| Drifting clouds          | a layer of their own with `drift` (px a tick; 0.02 is slow), whole pixels by itself                            |
| Something behind a layer | `airBehind: [loops(...), movers(...)]` on that layer                                                           |
| A butterfly that rests   | `movers('road', butterfly(x, y, { kind: 'gold', rests: 200 }))`; 'white', 'blue' too                           |
| Leaves, petals           | `movers('road', litter([x0, x1], [top, floor], { kind, count, lies: true }))` on stone, `floats: 12` on water  |
| A flame's light          | nothing for dressing with `lit`: it has its pool. For a painted flame `loops('road', warmth(x, y, { phase }))` |
| That light on water      | `loops('front', shine(x, waterRow, { phase }))`, or `shine(x, 0, { onWater: true })` where it rises            |

- Far flocks and haze go behind all the scene's layers by themselves, whatever plane they are asked on. A flock is kept
  below the status bars (row 52), glides now and then, and its gaps are uneven by themselves.
- `stir`: tufts of a crown slide by one pixel in three groups, never all together, and rest a good part of the time.
  Draw the box over leaves only: whatever lies in it moves.
- Keep it calm: one flock, one or two butterflies, two or three leaves in sight at a time.
- `spout(head, left, top, { beat })`: head and water together. **Do not also place that head from the dressing.**
- Falling water is no longer the air's: each zone has its own, painted ("Painted anew" in `made-water.md`).
- `shaft(name, x, y)`, x the middle of the beam's top: morning, morning-thin, green, green-thin, hole, hole-wide,
  hole-thin. They lean right (light from upper left).
- Fish go on the `road` plane so the clear water lies over them. If you move a pool, move its fish.

## The island coming nearer

- A layer's own stretch: `fadeIn: [from, to]` and `fadeOut: [from, to]`, camera offsets into the zone; two sizes of the
  island at the same foot row and slightly different parallax cross over while a pillar or a tree is in front
  (`cw-isle-a/b/c`). On a ride, where the camera hardly moves, `shown: (game) => ...` on each stage (`gallop-isle0/1/2`).
- Shore and mirror: `Water`, `reflect`, `waterline` in `np_layers_water_mirror.py`: one thin pale line, the thing washed
  35 to 45% toward the sky, then level strokes that thin out downward. Used by the Edge, the Gallop and the first islet.
- `lakeLayers(folder, lead)` as before for everything that moves by parallax.

## What a scene can now drop

- Gallop, `neak-pean-air-gallop.js`: `SUN_ROAD` and `glitter`; `sunRoad` and `shimmerRows` lie in `neak-pean-life-lake.js`.
- Island, `neak-pean-air-island-life.js`: `egrets()` (they turn on the spot over the horse) for one `flock`,
  `fallingLeaf` with `leafRing` for `litter(..., { floats })`, `flutter` for `butterfly`.
- Causeway, `neak-pean-air-causeway.js`: `paleButterfly` for `butterfly(..., { kind: 'white' })`.
- Edge, `neak-pean-air-edge-water.js`: `sunRoad` and `shines` for the shared ones; `edge-shimmer-a/b` and `edge-haze`
  for `shimmerRows` and `haze`. They are good as they are: only fewer pictures to keep.
- No longer used, and can go: `np-flock.png` with `npFlock` in `gallop-sprites.js`; `cause-*.png` but `cause-isle.png`
  (the pools' `pale_tower` cuts it); `pools-*.png` (not `pool-*`).
- Not to be dropped, only good to know: a plate of ours is painted without a dithered pixel now (`glare`),
  so `edge-plate` and `cw-plate` were painted again from their own scripts, with nothing else in them changed.

## Conduit curtain as a hazard

The curtain pours on ticks 152 to 239 of every 240, dribbling from 104. The engine's wind pushes on the same beat with
`wind: { period: 240, warn: 48, gust: 88 }`, toward +x, only fighters on their feet.

## Cost of a frame

About 270 to 410 pictures drawn, 1.1 to 1.3 ms on this Mac without a GPU wait. The far air and the stir are 3 to 30 of
those pictures and at most 0.2 ms.

## Weak or missing

Of the shared air:

- The Edge's and the Causeway's visitors stand on a plane behind the road: things placed later in front may hide them.
- `stir` moves tufts of a painted crown; branches in a box move with the leaves. Boxes are fitted to the layers as they
  stand: a tree moved in a picture needs its box moved (a test only holds that the box is painted).
- `warmth` has no user yet: every lamp placed so far is dressing with `lit`, which has its pool by itself.
- Near flocks (`far: false`) and the blue butterfly are drawn and loaded, and no scene asks for them yet.
- The pools' chapels have no pouring heads of their own but those its polisher placed.
- Motion was judged in stills a few ticks apart and by what changes between them, not by eye at full speed.

Seen in the far pictures of others, not touched:

- Pools, `np_zone_pools_bank.py`, `pale_tower`: its cut takes half a tree's crown at each side, seen as grey lumps with
  an upright edge right of the lion and left of the tree chapel. Clearing columns 0 to 19 above row 42 and columns 70
  on between rows 28 and 56 of the cut mends it.
- Causeway, `np_zone_causeway_sky.py`: the cloud of `cw-isle-a` hangs over the hills down to the water, and `cw-isle-c`
  has stray pale dashes beside its tall tree and over its right one; both and the plate's own cloud read as scribbles.
  The Gallop's `gallop_sky` cuts whole cumulus from the same painting. `cw-isle-c` is near full strength, not washed.
- Gallop: the shared sun road lies over the old one until `SUN_ROAD` and `glitter` go.

## After the second judge — shared birds, fish and tells

- A leaper is played only over open water: `open` on its movers, read by `np-open-water.js`, which wants water in
  every column of the arc, deep enough and with no deck or arch in it. A spot that fails never plays. No stretch at
  Baray's Edge is open, so no fish leaps there. Open stretches: causeway x339-430, pools x199-338, 727-738, 808-818,
  888-898, island x207-234.
- The leaping carp is olive and silver (`leaping` in `np_air_life.py`); one leaps by the island.
- Swallows are drawn from the side, jade grey with a rust throat (`np_air_swallows.py`), washed by `alpha`.
- The egret on a cover levels off under the status bars (`flushCeiling: 56`) and leaves by the side. Under a roof the
  same cover shows a frog that hops off (`tell.roofed`, `cover-flush.js`). A scene asks for nothing new for this.
- `egret-bolting` has `speed` and `ceiling`; a bolting dress entry may set both.

Weak:

- Where a leaper's arc is closed by a deck, the scene simply loses that fish.
- The frog is small (10 px) and leaves in 14 ticks: easy to miss in a fight.
