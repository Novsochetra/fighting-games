# Shared engine parts, and how Beng Mealea uses them

**Since 2026-12-22 22:55 the branch stands on Phnom Da's commit 722d06b0, and its parts are the finished ones.
What we had copied early is gone or replaced: `join-phnom-da.md` says file by file what of ours stayed on top.
Below, what is said of PD is how the parts were first taken; how to use them is still right but for the names
in "Data of ours moved to their way" there. Only the parts from SPK are still copies of an open worktree.**

Taken 2026-12-22 about 09:12 from the uncommitted work of Phnom Da (PD, `vigilant-bardeen-a18cf5`) and
Sambor Prei Kuk (SPK, `dreamy-khayyam-9f7b41`), all on `745beed1`. Paths are under
`apps/web/games/steel-and-dust-2/`. Nearly everything is opt-in: a road whose spec does not use a part never meets it. Three
changes reach every road, and missions 1 to 21 still replay the same with them:

- `sim/hazards/fences.js`: a fence no longer holds a hero whom the locking screen has brought past it.
- `sim/hazards/slabs.js`: who lands counts on a slab only if his feet are within a pixel of its top, not on a floor under it.
- `render/scene/backdrop-image.js`: a picture that fails to load is asked for again, three times in all.

SPK said (through the orchestrator): copying is fine; it will change over to PD's boats and planks.
Its `rubble.js`, `rubble-particles.js`, `layer-laying.js` and sea trails are settled.
**`sim/stage/posts.js` is still moving there: take it again before the merge.**

## 1. How a spec or a backdrop uses each part

### Hollow ground and strip kits (PD)

```js
// zone spec: [from, to, rise of the underside, rise of a floor of its own (left out: under the screen)]
tiles: 'bm-cause',
hollows: [[at(8), at(12), 8], [at(13), at(20), 8, -16]],     // the block left between them is a pillar
materials: [[at(-18), at(4), 'bm-bank']],                    // another strip kit; they meet in stones
backs: [[at(26), at(39), 56, 0]],                            // [from, to, top, bottom, texture?, options?]
dress: [[at(9), 'bm-root', 'hang']],                         // hangs from the lowest underside there
// a lower road under an upper one: the lower is the ground, the upper a deck on blocks
platforms: [{ at: at(26), width: 224, top: 64, kind: 'tile', bare: true, roof: true }],
blocks: [[at(26), at(40), 64, 48]],

// backdrop
tileKits: [{ name: 'bm-cause', autotile: true, strip: true, fringe: true, depthShade: 1, depthMax: 0.34,
  shade: 'bmCause', backTone: 'bmCauseBack', backShade: 0.42 }],
// theme: ground.kitShades must have `bmCause` and `bmCauseBack`
```

Pictures: `kit-<name>.png` 128 x 176 (walk line = row 0 of row 1, row 3 opaque), `fill-<name>.png`
opaque, multiples of 16, `fringe-<name>.png` a multiple of 16 wide and at most 48 tall, tips in its last
rows. `test/unit/data/strip-kits.test.js` holds every strip kit to this, and `hollow-rules.test.js` every
road with hollows; both start by themselves with the first kit or hollow.

An underside equal to the walk line takes the ground's picture away whole (a stage painted on its own).
A hollow must stay 16 or more clear of `zone.left - 150`. The hero can never be inside a hollow.

**`archOf` is in `data/missions/hollow-shapes.js`**, and Phnom Da's specs use it.

Use: `hollows: [...archOf(at(29), at(36), { spring: 16, crown: 40 })]`.

### The rope ferry (PD)

```js
// data/boats.js, BOAT_KINDS
bmRaft: {
  file: 'bm-raft.png', width: 144, deckLeft: 8, topY: 40,
  speed: 1,                       // w a tick, in place of 0.65
  calm: true,                     // no bow wave, a low ripple instead
  ropeAt: [72, 6],                // its pulley, in sprite pixels
  lights: [[20, 14]],             // lamps (halo)
  roofs: [[66, 46, 40]],          // [from the deck's left end, width, rise]: a deck that sails with it
  carriesAir: true,               // a jump over it goes along
  rope: { hang: 720, most: 90 },  // a heavy rope that dips into the water; left out, a light bow
},
bmDugout: { file: 'bm-dugout.png', width: 88, deckLeft: 10, topY: 3,
  poled: true,                    // keeps off the banks, waits while anyone stands on it, poles away
  bowOver: 4,                     // lies end on, only so much of its bow over the deck
  crew: 2 },
bmDugoutWreck: { ... },          // always `<kind>Wreck` (wreckOf)

// LAKE_SPRITES (a file of our own, spread in lake-sprites.js as road-prop-sprites.js is)
bmStageNear: { file, frameWidth, frameHeight, anchorX, anchorY, ropeAt: [99, 19], lights: [[78, 33]] },
bmStageFar: { ..., anchorX: 0, ropeAt: [6, 19], frames: 4, period: 7 },   // it may play
bmDrift: { ..., frames: 2, draught: 18 },                               // `draught`: how low it rides

// zone spec
lake: [104, 1096], piers: ['bmStageNear', 'bmStageFar'], boats: ['bmRaft'],
raiderBoat: 'bmDugout',           // or [the one from behind, the one from ahead]
drift: { sheet: 'bmDrift', frames: [0, 1], first: 230, every: 200 },     // ticks; `true` is the old log
egrets: 240,                      // seen no further than this past the lake; false: none
wash: 'bmMoat',                   // an entry of ours in LAKE_WASHES; left out: the Tonle Sap's blue
hollows: [[0, 104, 0], [1096, 1152, 0]],                                 // no ground under the stages
```

- A wash is `{ wake, spray, fish, egret, splash, foam, opaque }`: names in `LAKE_SPRITES`, `splash` in
  `FX_SPRITES`, `foam` in `FX_COLORS`; `opaque` cuts hulls at the waterline.
- Every wave of a lake zone must be `boatIn` (`missions.test.js`).
- The rope's colours are `LAKE_COLORS.ropeLight`, `rope`, `ropeEdge`, for every ferry. Where a heavy
  rope goes under it rings in `siltFoam`, which is not a clear moat's colour: leave `rope` out, or give
  it a colour of its own.
- The ferry does not bob, a pole does not move, and nobody has tried a second deck standing in the lake.

### A bridge of falling planks, gaps with one way out (PD)

```js
fallingPlanks: [[at(60), 32], [at(64), 32], [at(68), 32]],   // [middle, rise], 64 w apart, near end first
gullies: [[at(58), at(70), 'pool', 'onward']],                // whoever falls in comes out on the far bank
```

End to end they are one bridge: once a place goes the rest follow, and one jumped over goes too. A plain
number is still one plank, flush with its bank. A planks sprite with `places: n` has 8 frames a place
(whole, slack, 3 falling, 3 of a rope end) and is drawn by `bridge-places.js`; one without draws its 3
frames as before. Over dry ground (a pit, not a gap) the boards fall on past the pit's floor.

### Rides (PD)

```js
// zone spec
exit: { kind: 'lift', at, width, arriveAt, ride: 540, standAboard: true, art: 'hoist',
  fights: [{ at: 0.4, kinds: ['knife', 'shield'], from: 'ledge', first: 'right' }],
  driftOver: [0.2, 0.8] },        // it crosses the screen only between these shares of the ride

// ride art in the backdrop
carrier: { name, lit, braced: 'ride/roof-cracked', frames: [{ at: 1e-6, name: 'ride/roof-gone' }] },
panned: true,                     // the zones turn with him, so nothing slides along its wall
carryFronts: 'clear',             // the fronts of the zone left are shaken away as it braces
lotus: false, daylight: 'dusk',   // no lotus glow; a colour of the theme's `ride`
shaft: { layers: [{ name, drifts: 1 }, { name, join: true }] },
```

- `fights`: at that share the lift stops until the raiders are beaten. Heroes fight all the way, held to
  the deck; the clock runs; the road's hazards sleep. `from` is `'ledge'` only (`SETS_OFF` in
  `ride-fights.js` is the place for another way in). Works on a `lift`.
- `drifts`: a layer that keeps with the deck (1 = all the way). `join`: over the zones and behind the
  heroes, to hide the line a zone's picture ends on.
- A `hole` under a carrier with a picture shows from the brace on, with no cracks drawn over it.
- The tour shows such a ride at any spot, plays past its fights, and its autopilot fights on the deck.

### Air, birds, light, weather sound

```js
// zone air, PD. Every name is in the backdrop's `fx` list; 'dress/duck-0' comes from dress/
{ kind: 'loops', plane: 'road', loops: [{ frames, x, y | foot, width, height, period: 8, phase: 0, alpha,
  blend: 'lighter', flip, parallax: 1, onWater: true, shows: [172, 156], aboard: true,
  fall: { to: 216, speed: 2.4, lip: { frames, sink }, foam: { frames, period, sink } } }] }
{ kind: 'cloudFlash', ..., soft: true, sprite: 'fx-cloud' }
{ kind: 'lightSprites', lights: [{ ..., flash: { period: 900, soft: true } }] }   // lit by that flash
// zone air, SPK
{ kind: 'seaTrails', trails: [{ frames, period: 8, blend: 'source-over', parallax, solid: true, from, to, y,
  speed, every }] }
// what swims (PD): it paces between `from` and `to` (offsets), resting `rest` ticks at each, or crosses
// once every `every`; `sink` rows of its picture lie under the water, `wake` is how far its dashes trail.
// It lies on the road's own water (a lake's, a pool's), or on its `row` on a far layer (`parallax`)
{ kind: 'swimmers', plane: 'road', swimmers: [{ frames: four('dress/buffalo-swim'), period: 14, from: 430,
  to: 740, speed: 0.2, rest: 90, paces: true, sink: 1, bob: 1, bobPeriod: 140, wake: 30,
  followers: [{ frames: four('dress/calf-swim'), behind: 48 }] }] }
// light through leaves, SPK: it moves with them, and sinks no further than its `depth`
{ kind: 'lightSprites', lights: [{ ..., pulse: 240, depth: 0.2, sway: { reach: 4, period: 170 } }] }
// a scene's layer, SPK
{ name: 'bm-shafts', parallax: 0.6, alpha: 0.7, blend: 'lighter' }
// a piece of dressing, PD: it flies off from a hero, once a run; art faces right
egret: { frames: [rest, leap..., wing up, wing down], period: 7, bolts: { near: 90 } }
// zone spec, PD: 0 to 1, or [[offset, level], ...]; thunder is the period of the zone's `cloudFlash`
ambience: { water: 0.35, cave: 0.5, rain: [[300, 0], [900, 0.4]], thunder: 900 }
```

The plane `road` lies over the tiles and under lights and fighters, and goes with the ground on a ride.
Nobody has listened to the weather sounds yet (`GAINS` in `audio/live/weather/voices.js`).

### Raiders and bosses

```js
waves: [{ kinds: ['knife'], at: 400, standing: [['sling', 560], ['grunt', 600, 48]] }],   // SPK
// [kind, offset]: on the top of what is there; [kind, offset, raise]: on the first surface no higher
crateAt: 520,                                      // PD: where a wide zone's inner crate stands
throwLump(game, { x, y, vx, vy, debris: 'bmDebris' })  // SPK, sim/fx/rubble.js: 3 tones in FX_COLORS

// types (PD)
airStrip: 'hop',        // a strip of 2 frames: going up, coming down
lungeChance: 0.03,      // a tick, in place of 0.04
yields: { banner: 'Her light goes out', ticks: 140 },
// boss kit and moves (PD)
greeting: 'apRise',     // the kit's first move, once
calm: true,             // a move that strikes nobody: no red blink, no "!"
sheltered: true,        // a stone 12 or more over the floor stops it; its `lane: 'reach'` ends there
```

- A raider at his post fights once his wave comes or a blow finds him; until then he is not counted,
  not pointed at, and only turns to watch. A sling throws no more than 50 up or down, or as far down as
  its zone's `throwsDown` says.
- **`yields` is a general one, ours, in PD's file name.** The boss is not thrown, nothing bursts off
  them, the banner is theirs, and they play the strip `yield` of their sheet through in `ticks` (124)
  and keep its last frame. `boss.yielding = { phase: 'bow' | 'rest', time }`; the loot time waits for
  `rest`. An end with more to it (the Ap's light going to the gate) adds phases in `updateYielding`.
- `sheltered` reads terrain only: ground, decks, blocks that fell. `sim/bosses/yeak-cues.js` holds
  the two beats of it for every boss (the lane cut at the stone, the clang).

## 2. Files

`scripts/shared_engine.txt` has each with its source, how it was taken and the sha1 of the sister's file then.

### Byte for byte from PD

- `dev/tour/`: `index.html`
- `dev/tour/src/editor/`: `describe.js`, `moves.js`, `object-kinds.js`, `scene-objects.js`, `spec-ops.js`
- `dev/tour/src/timeline/`: `ride-preview.js`
- `src/art/`: `lake-colors.js`
- `src/audio/`: `index.js`
- `src/audio/live/`: `weather.js`
- `src/audio/live/weather/`: `bake.js`, `beds.js`, `cues.js`, `levels.js`, `paints.js`, `voices.js`
- `src/data/missions/`: `exits.js`, `lakes.js`, `planks-layout.js`, `tile-layout.js`
- `src/render/fighters/`: `danger-zone.js`, `enemy-markers.js`, `windup.js`
- `src/render/ride/`: `carrier.js`, `draw-ride.js`, `exits.js`, `fall.js`, `ride-art.js`, `ride-fight.js`, `ride-joins.js`, `ride-layout.js`, `ride-life.js`, `ride-wash.js`, `shaft.js`, `strip-seam.js`, `zone-band.js`, `zone-kit.js`
- `src/render/scene/`: `boat-lanes.js`, `boat-water.js`, `boats-under-way.js`, `boats.js`, `bow-sprays.js`, `bridge-places.js`, `ferry-rope.js`, `lake-life.js`, `lake-water.js`, `landings.js`, `moat-splashes.js`, `road-air.js`, `water-scene.js`
- `src/render/scene/ambient/`: `cloud-flash.js`, `falling-water.js`, `fx-sprite.js`, `playing-frame.js`, `swim-path.js`, `swimmer-wake.js`, `swimmers.js`
- `src/render/tiles/`: `auto-cells.js`, `auto-courses.js`, `auto-depth.js`, `auto-grid.js`, `stretch-behind.js`, `stretch-canvas.js`, `stretch-ground.js`, `stretch-shading.js`, `strip-back-shade.js`, `strip-backs.js`, `strip-cells.js`, `strip-depth.js`, `strip-fringe.js`, `strip-ground.js`, `strip-joins.js`, `strip-looks.js`, `strip-neighbours.js`, `strip-older.js`, `strip-rims.js`, `strip-stretch.js`, `tile-dress.js`, `tile-kits.js`, `tile-live.js`, `tile-stretches.js`, `tile-taking-off.js`, `wall-holes.js`
- `src/sim/brains/enemy/`: `boss-kit.js`, `melee.js`
- `src/sim/combat/`: `resolve-hits.js`, `shelter.js`
- `src/sim/fighters/`: `state-update.js`
- `src/sim/hazards/`: `boat-motion.js`, `boats.js`, `lake-raid.js`, `raider-boats.js`
- `src/sim/stage/`: `loot-time.js`, `ride-motion.js`

### Byte for byte from SPK

- `src/render/fx/`: `particles.js`, `rubble-particles.js`
- `src/render/scene/ambient/`: `sea-trails.js`
- `src/sim/fighters/`: `arena-bounds.js`
- `src/sim/fx/`: `rubble.js`, `update-effects.js`
- `src/sim/hazards/`: `covers.js`
- `src/sim/stage/`: `posts.js`

### Hunks

| File                                                                                         | From    | Taken                                                                                                                                                    | Left out                                                                                   |
| -------------------------------------------------------------------------------------------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `src/data/boats.js`                                                                          | PD      | `wreckOf`                                                                                                                                                | their boat kinds, with the comments on the fields                                          |
| `src/data/lake-washes.js`                                                                    | PD      | the file, `clear` only                                                                                                                                   | the `silt` wash and its pictures                                                           |
| `src/data/missions/layout.js`                                                                | PD, SPK | PD: `KEPT` (`dust`, `ambience`, `raiderBoat`, `crateAt`), `drift` as written, crate at `crateAt`. SPK: `standing`                                        | PD: `flood`, `pedestal`, wave `spots`. SPK: `pair`, `bossWakes`, its own `raiderBoat` line |
| `src/data/missions/mission-enemies.js`                                                       | PD, SPK | PD: the kinds of `exit.fights`. SPK: the kinds of `standing`                                                                                             | SPK: `twin`                                                                                |
| `src/data/missions/moats.js`                                                                 | PD      | `'onward'`                                                                                                                                               | gaps in a flooded zone                                                                     |
| `src/art/fx-colors.js`                                                                       | PD      | `siltFoam` (the heavy rope's rings use it)                                                                                                               | `floodSpout`                                                                               |
| `src/render/draw-world.js`                                                                   | PD      | `waterSceneOf`, the road air, `landings` and `halo` to the boat lanes, `drawInFront` exported; ours: her light, a first time under the ground (`behind`) | the flood's planes, waders, reeds                                                          |
| `src/render/fighters/draw-fighter.js`                                                        | PD      | one who yields does not blink out                                                                                                                        | `wades`                                                                                    |
| `src/render/scene/ambient/index.js`                                                          | PD      | `loops`, `swimmers`, kinds that need no colour                                                                                                           | `swallows`                                                                                 |
| `src/render/scene/ambient/light-sprites.js`                                                  | PD, SPK | PD: `flash`. SPK: `sway`, `depth`. Ours: a light's `lamp` and `cold` (`lamp-glow.js`)                                                                    | SPK: `stirs`                                                                               |
| `src/render/scene/ambient/loops.js`, `scene/scene-air.js`, `data/missions/hazards-layout.js` | PD      | all. Ours on top: a loop's `lamp`; `whileLit`; derricks, lures, lamps, waded shallows, slabs with art                                                    | nothing                                                                                    |
| `src/render/scene/ambient/water-row.js`                                                      | PD      | `waterRowAt` of a pool or a lake                                                                                                                         | `floodRowAt`                                                                               |
| `src/render/scene/zone-scenes.js`, `layer-laying.js`                                         | SPK     | `alpha`, `blend`, `laidWith`                                                                                                                             | `stirs`: it counts from a topple's landing                                                 |
| `src/render/hud/alerts.js`, `src/sim/hazards/root-strikes.js`, `src/sim/stage/zones.js`      | SPK     | what a raider at his post is left out of; `manPosts`, `relievePosts`                                                                                     | the pair's heads; `wave`, `turned`, `sprite` of root strikes; `wakes`                      |
| `src/sim/bosses/move-cues.js`                                                                | PD      | the place in the list, for `YEAK_CUES`                                                                                                                   | `YEAK_CUES`                                                                                |
| `src/sim/bosses/yield.js`                                                                    | PD      | the names, `phase` and `time`, `isYielding`                                                                                                              | his bow, wade, climb and stone: ours is a general one (below)                              |
| `src/sim/combat/knock-out.js`                                                                | PD, SPK | PD: `flashFall`, `startYielding`. SPK: posted raiders are not standing                                                                                   | `wades`, `restPair`                                                                        |
| `src/sim/enemy-animation.js`                                                                 | PD      | `airStrip`, a strip of one's own while yielding; ours: one who runs from her light (`spooked`) goes twice as fast on his feet                            | `wadingFrame`, a sheet's `pace`                                                            |
| `src/sim/hazards/bridge-planks.js`                                                           | PD      | the place chain, the splash in a gap's own water                                                                                                         | the flood's row and its `stirs`                                                            |
| `src/render/scene/lake-props.js`                                                             | PD      | the file                                                                                                                                                 | ours on top: a hurdle's sheet, the saw's cut, boards that lie                              |
| `src/sim/hazards/falling-planks.js`                                                          | PD      | the file                                                                                                                                                 | ours on top: `after`, `lands` (`dropped-spans.js`), `startShaking` exported                |
| `src/sim/brains/enemy/think-enemy.js`                                                        | SPK     | the file                                                                                                                                                 | ours on top: `takeOwnWay` (`own-ways.js`) in place of `tryClimb`                           |
| `src/sim/brains/enemy/slinger.js`                                                            | SPK     | `throwsDown`                                                                                                                                             | ours on top: a zone may say it too                                                         |
| `src/sim/hazards/moat.js`                                                                    | PD      | `onward` in `bankBeside`                                                                                                                                 | the move of `climbOut` and `ringOut` into `drown.js` (only the flood needs it)             |
| `src/sim/reset-run.js`                                                                       | PD      | a boat's `roofs` in the run's platforms                                                                                                                  | floods, floating decks                                                                     |
| `src/sim/stage/ride-fights.js`                                                               | PD      | all but the water                                                                                                                                        | `from: 'water'`                                                                            |
| `src/sim/stage/ride.js`                                                                      | PD, SPK | PD: fights, `driftOver`. SPK: `manPosts` for the zone ahead                                                                                              | SPK: the sleeping pair                                                                     |
| `src/sim/step.js`                                                                            | PD      | `rideOn`, the road's hazards asleep on a ride                                                                                                            | `updateFlood`                                                                              |
| `dev/tour/src/autopilot/steer.js`                                                            | PD      | it fights on a ride's deck                                                                                                                               | drowned ground                                                                             |

### Tests

- Byte for byte: PD 52, SPK 1 files.
- PD's own, on its lakes and kinds: raider boats, boat roofs, boats, drift logs, boat lanes, landings, ferry rope, bridge places
  and planks, lake life, planks layout, water row, ride fights, posts, strip kits, melee, layer laying.
- On a small road of the tests' own (`support/fight-ride.js`): `ride-fight`, the tour's `ride-preview`, the strip kits' drawing.
- New: `yield`, `boss-greeting`, `sheltered-moves`, `calm-moves`, `rubble`,
  `zone-scene-light`, `crateAt` in `mission-layout`.

### Ours alone

The body of `src/sim/bosses/yield.js`, the paragraphs in `docs/architecture.md`.

## 3. Seen and not taken

- By the brief: the flood and all that serves it (wading, `floats`, `drown.js`, `surfaceIn`, water spots),
  both missions' content, topples, the lion pair.
- SPK, where PD's shape won or theirs will change: its `boats.js` fields (`quiet`, `wake`, `wreck`,
  `raceSpeed`), its `raiderBoat`, its planks `[at, raise, width]`, `lakeLife`, `slowDeck` and `catchUp` in
  `leap.js` (tied to `quiet`).
- General, small, nobody asked for them; each is a file or a hunk away: PD rain that leans and rings on water, a layer's `fadeIn`, a plate's `turnAt`,
  `swallows`; SPK a layer's `hang` (roots that
  swing), `mat` runs for strip kits, `carriesOn`, `lungeRange`, a round low sun.

## 4. At the merge

- A byte file merges by itself while the sister has not changed it since; if she has, hers wins. A hunk
  file: keep the sister's side whole, then ours on top.
- These are new on both sides with other bodies, so git will call them add/add conflicts:
  `sim/bosses/yield.js` (keep PD's phases for a boss with a pedestal, ours for one without),
  `sim/hazards/bridge-planks.js`, `lake-washes.js`, `water-row.js`, `ride-fights.js` and SPK's
  `layer-laying.js` (take the sister's, add our washes).
- `knock-out.js`: PD stills a boss that `wades`, ours one that `yields`; both lines stay.

- Ours, on files the sisters change too, each a line or two that calls a file of our own: `spawn-enemy.js`
  and `terrain-motion.js` (`entry-spots.js`: the way in; `byBridge`), `terrain.js` (`bridgeAt`), `zones.js`
  (`from` as a list), `think-enemy.js` (`left-behind.js`), `climb.js` (nobody drops off stones into a lake),
  `drift-logs.js` (`air-boats.js`: a raider on a raft with `carriesAir` hops a balk straight up; as PD had
  it he lands past the prow, so tell PD).
- `tile-road-rules.test.js` measures a deck in a lake from the raft's deck.

## 5. How to take it again

```sh
concepts/stages/beng-mealea/scripts/shared_engine.sh              # names of what changed since
concepts/stages/beng-mealea/scripts/shared_engine.sh -d           # with diffs, ours then theirs
concepts/stages/beng-mealea/scripts/shared_engine.sh -d posts     # one file
```

It only reads. For a `bytes` file copy the sister's over ours; for `hunks` lay in what is new and leave
out what the table says. Then put the new `shasum` of the sister's file in `shared_engine.txt`.

## 6. Checked

- Every road of missions 1 to 20 drawn at every 190 w and through every ride, 1770 frames, base against
  ours: the same draw calls, but for alpha set to the 1 it already is around the Tonle Sap's boats.
- All 36 recorded runs pass, no recording changed.
- The game's unit tests 3386 (5 skipped: they wait for the first hollow and the first strip kit),
  integration 873, regression 1065 (1 skipped, as before); `bundle-game` and `independence` 13; ESLint
  and Prettier on the game and the docs.
