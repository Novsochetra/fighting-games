# The eclipse: what is made, and how to use it

Paths are under `apps/web/games/steel-and-dust-2/`. All of it is drawn by code; there is no picture file. It runs in the real game.

## The idea in one number

The sun has a **phase**: 0 whole, 1 gone, 2 whole again with the moon on its other side. Everything (sun, shade, lamps, rims, flecks, stars,
horizon) reads that one number, so nothing can jump. The road takes it from 0 to 1 with the heroes' way; the boss moves it in the last zone.

| Zone      | Phase, start to end         | Light                                                       |
| --------- | --------------------------- | ----------------------------------------------------------- |
| baray     | 0 (to 42% of it), then 0.22 | gold morning, nothing taken from the colours                |
| causeway  | 0.22 to 0.38                | thinner, silver begins                                      |
| moat      | 0.38 to 0.5                 | silver to pewter                                            |
| gallery   | 0.5 to 0.64                 | pewter to steel                                             |
| yard      | 0.68 to 0.8                 | steel above, dusty rose low; the first planet; lamps strong |
| heart     | 0.82 to 0.92                | teal hush, bronze rims, two planets, first stars            |
| sanctuary | 1                           | black sun, corona, all stars, amber round the horizon       |

Between two zones (300 px on foot, or a ride) it slides on from the one to the other. The last bead of light passes on the shield bridge.

## Files

| File                                                          | What                                                                           |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| `src/data/backdrops/banteay-chhmar-eclipse.js`                | sun's place and size, bites, streaks, flecks, stars, horizon, raiders' tint    |
| `src/data/backdrops/banteay-chhmar-light.js`                  | **the grade**: one row for a phase. This is the file to tune                   |
| `src/data/backdrops/banteay-chhmar-flecks.js`                 | where the flecks of light lie, by zone                                         |
| `src/art/painted-themes/banteay-chhmar-eclipse.js`            | every colour (the theme's key `eclipse`)                                       |
| `src/sim/stage/sun.js`                                        | what a boss calls                                                              |
| `src/render/scene/eclipse/`                                   | the drawing, small files                                                       |
| `test/unit/render/scene/eclipse/`, `test/support/lit-road.js` | tests; `test/support/pixel-canvas.js` is a canvas that paints in plain numbers |

Sun: middle **x 118, y 68**, radius 13; it stands still on the screen. Glow about 3 radii under a whole sun, 1 at the end. Corona's long rays reach
40 px from the disc on one slant (up left, down right), the short ones 14 to 25. Keep that place clear of layers for a good part of every zone.

## For who paints skies and layers

- The shade is laid by code, over everything but the HUD, by _multiply_. **Do not paint it in as well**: a colour painted dark for the heart gets
  darker still. What is left of a colour's brightness, measured: gallery 0.87 to 0.79, yard 0.78 to 0.74, heart 0.74 to 0.70, sanctuary 0.66 in
  the sky and 0.70 on the ground. That is the darkest.
- A scene's own `grade` is **not drawn** on this road; one light stands in its place. Leave the field out.
- `sanct-sky` paints its own amber, so the band of code (rows 62 to 100, then plain down to 148, over the plate and behind the layers) only warms it, at half
  strength: `horizon.cover`. Its foot is `horizon.row`. A plate without amber wants `cover: 1`.
- When the sun comes back, the baray's plate fades in over the sanctuary's (`newDay`), so paint no second sky for the end.
- **Both rides need `openAir: true`** in their art (`BC_ROPEWAY`, `BC_INCLINE`), or the sky rides away with the zone and the sun sinks. Tried: with it the sun
  stands still through both.

## Lamps

Nothing to do for a piece of dressing: **every piece with `lit: [[x, y]]` gives light by itself**, one pool for all its flames. The pool falls on stone, decks and
still dressing, a second flat one on the floor under it, a small halo in the air, and a little on whoever stands near. Options on the piece:

| Field              | Meaning                                                                                                                                                                    |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `pool: 'small'`    | reach 24, a candle (if you name none); `'middle'` 38, a lamp; `'large'` 58, a fire; `false` none                                                                           |
| `glow: 'lamp'`     | or `'candle'`, `'fire'`, `'firefly'`: its colour                                                                                                                           |
| `poolOnWall: true` | the wall behind it is a layer of the scene, not the road's stone: the pool is then not cut to stone. Only where that wall fills the pool, or it hangs in the air as a disc |
| `wakes: 'passed'`  | dark until a hero comes within 70 px, then it catches, nearly goes out, and burns. For the yard's row                                                                      |

A piece that `wakes: 'passed'`: `file` is its unlit picture and `frames` the burning ones (or `awake` one burning picture).

    'ya-lamp': { file: 'dress/ya-lamp-out', frames: ['dress/ya-lamp-0', …], period: 7, lit: [[9, 5]], pool: 'middle', wakes: 'passed' },

A light with no piece of its own (a painted fire, a doorway) goes in the zone's `lights` list in its `-dress.js` spec:

    { kind: 'lamp', at: 740, rise: 84, size: 'large', color: 'fire', passed: true, wall: true }

A lamp more than 1.8 times its reach over the floor does not light it: `middle` 68 px, `large` 104 px. Flames flicker by an eighth, slowly.

## Flecks of light

Groups in `-flecks.js`: `{ at, rise, width, height }`, `at` and `rise` their middle. Cut to the road's own stone. `on: 'wall'` lays them on whatever is there: only
over a wall that fills the group. `alpha` makes one fainter. They are round in the baray and are crescents from the causeway on, turned the
other way than the sun, as they are in truth. They belong under trees and broken roofs: **move them to where the trees end up**.

## Rims

They begin at phase 0.64, are half at 0.8 and nearly whole at 0.9: every edge of the road's stone and decks turned up or left gets a bronze pixel and half a one inside. By itself. Raiders of the heart and
sanctuary get it too (`raiders: { tint, rim }`). Scene layers do not: paint it on them.

## For the boss's builder (`src/sim/stage/sun.js`)

| Call                          | What                                                                                                                                                    |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `setSunStep(game, step)`      | five steps of light, 0 gone, 1 the last bead, 2 a thread, 3 a crescent, 4 nearly half. Slides in 40 ticks. A bite takes one, a gong gives one           |
| `moveSun(game, phase, ticks)` | the same for any phase and time                                                                                                                         |
| `flareSun(game)`              | the corona flares for 44 ticks: a gong's stroke, his roar. To be seen only at step 0 or 1                                                               |
| `bringBackSun(game)`          | the end. 36 ticks black, one bead at 48, it stands as the stone of a ring to 130, then the light grows to full at 600. Call it once; again does nothing |

Until one is called the road's own phase stands: black. If nobody calls `bringBackSun`, the sun comes back as the fight is over. All of it is kept on `game.stage`, so a new
try begins black again. For anything of his that answers the light: `sunPhase({ game, mission, backdrop, cameraX })` in `src/render/scene/eclipse/sun-phase.js`.

## Life that answers the light (when; the life builder draws it)

| Phase       | Where                                             | What                                             |
| ----------- | ------------------------------------------------- | ------------------------------------------------ |
| 0.15        | baray, the ford                                   | dogs and ducks stop; the first villagers look up |
| 0.5         | end of the moat                                   | cicadas begin                                    |
| 0.62 to 0.7 | gallery's top, the ride, first 200 px of the yard | egrets fly home, right to left, over 300 ticks   |
| 0.74        | yard, from about 600 px                           | the first planet; bats                           |
| 0.82        | heart                                             | birds asleep on the rail; fireflies              |
| 1           | sanctuary                                         | nothing flies                                    |
| 1.04 to 1.2 | the end, 48 to 260 ticks after `bringBackSun`     | a cock crows, birds go up                        |

## Cost

A frame lays one picture of the light (384 x 216) and multiplies it once; the rest is small pictures. Everything is baked and made again only when the phase has moved by 1/160.

## Checked

- Unit tests of the folder and of every shared file touched: 23 files, 165 tests. Integration `scenery`, `doorway`, `soldier-light`: 14.
- Other roads: with all of this in, at about 16:10 on 22 December, 35 of the 36 recorded runs were the same call for call. The one that was not, `pheh`, is changed by this
  only from its render 29 on, where it has walked into this road.
- **Since then all recorded runs fail, not from this**: `src/render/wall/homeward.js` ends `drawHomeward` with `painter.alpha(1)` even when nobody goes home, one call
  more in every frame of every road. It should return before that when there is nobody.
- `strip.png` in the eclipse's work folder: the seven zones in the real game. Raiders were looked at in the causeway, gallery, yard and heart.

## Weak

- The rides were seen only in a lab, with `openAir` set by hand. Neither ride has it yet, so in the game the sun moves off with the zone.
- The end (the sun's return) and the boss's steps were seen only in the lab: nothing calls them yet.
- How long a frame takes was not measured, on a phone or here.
- The numbers of the light were set on kits and layers that were still being made. Look at the heart again when its plate is final.
- The flecks are where the plan has trees, not where the trees now stand.
- Lamps on moving things (a ride's carrier, a boat) give no pool: only the lamp's own picture.
- A deck's pool does not follow the deck when it sinks by its few pixels.
- The gallery's wall group of flecks needs its wall layer: without one the crescents hang in the air.
