# Changed shared files

## Doors (door-cards)

- `src/data/doors.js`: `phnomBananDoor`'s numbers.
- `assets/sprites/props/README.md`: one row at the end.
- Ours, but written by other builders: `specs/26-phnom-banan-stream.js` (third fire bowl from block 20 to 17: it stood in front of the door),
  `backdrops/phnom-banan.js` (`towers` air wrapped in `withDoorLight`).

## A layer on one stretch of its zone (layers-cave)

- `src/render/scene/zone-scenes.js`: the import of `layerCut` and one line in `layersOfPlane`,
  `cut: layerCut(layer, zone, zoneCut(mission, zoneScenes, index))` in place of
  `cut: layer.uncut ? null : zoneCut(...)`. The rule itself is ours: `src/render/scene/layer-within.js`,
  tested in `test/unit/render/scene/layer-within.test.js`. A layer that does not name `within` is cut as before.

## Bat stream, fires and smoke (stream)

- `src/sim/hazards/road-hazards.js`: `...createStreamHazards(mission)` and `updateStreamHazards(game)` after
  `updateWind`.
- `src/data/missions/layout.js`: `batStream` in `zoneExtras`, only where the zone writes one.
- `src/data/missions/hazards-layout.js`: `fires: layoutFires(...)` (an empty list on every other road).
- `src/render/scene/painted-backdrop.js`: `bats: loadBatStream(loaders, spec)` (null without `batStream`).
- `src/render/scene/backdrop.js`: `...batStreamPieces(backdrop.bats)`.
- `src/render/draw-scene.js`: `drawStreamFar` at the end of `drawSky`, `drawStreamFront` at the end of `drawFronts`.
- `src/render/draw-world.js`: `drawFightersInStream` (`src/render/fighters-in-stream.js`, ours) in place of
  `drawFightersOnRoad`: it draws those between the stream with its fires and the smoke.
- `src/render/scene/ground.js`: `flamesLean(game)` in `gusting`, so lamps that only shine lean too.
- `src/render/scene/ambient/index.js`: the ambient kind `batRibbon`.
- `src/audio/live/live-sounds.js`: `...BAT_SOUNDS`; its test lists the five names.
- Ours, but written by other builders: `backdrops/phnom-banan.js` (`batStream: PHNOM_BANAN_STREAM`),
  `specs/26-phnom-banan-deep.js` and `specs/26-phnom-banan-towers.js` (`batStream`, `fires`).

## The Gong Bearer (gongman)

- `src/data/enemies/types/cave-raiders.js`: the `gongman` stand-in is now `...GONG_BEARER`
  (`types/gong-bearer.js`); the `HEAVIES` import went with it.
- `src/data/enemies/enemy-moves.js`: `...GONG_MOVES` after `...PROW_MOVES`; `test/unit/data/moves.test.js`
  lists `gongShove`, `gongSwing`, `gongBeat` there.
- `src/data/enemies/enemy-sprites.js`: `gongman`; `atlas/index.js`: its two lines.
- `src/data/hints.js`: `gong`.
- `src/sim/brains/enemy/think-enemy.js`: `def.gong` takes `thinkGongBearer`; `melee.js` exports `isReady`;
  `movement.js`: `walk` is `GONG.hurry` times faster while `animTime < hurriedUntil`.
- `src/sim/combat/block-hit.js`: a gong rings (`ringGong`) instead of the wooden shield's sparks.
- `src/sim/bosses/move-cues.js`: `...GONG_CUES`.
- `src/render/fx/effects.js`: the effect `soundRing`.
- `src/audio/live/live-sounds.js`: `...GONG_SOUNDS`; its test lists the four names.

## Air behind the far layers (air)

- `src/data/backdrops/phnom-banan.js` (the join): the import of `behindLayers` and, in `withAir`,
  `behind` with `layers: behindLayers(scene.layers, behind)`. The rule is ours:
  `src/data/backdrops/phnom-banan-air-behind.js`.
- Ours, but written by other builders: `specs/26-phnom-banan-shrine.js` and `-deep.js` (`flood.look`,
  `glints: 'glints-pale'`), `-stair.js` (`flood.look`, `ambience`).

## The Smoke Carrier (smoker)

- `src/data/enemies/types/cave-raiders.js`: the `smoker` stand-in is now `...SMOKE_CARRIER`
  (`types/smoke-carrier.js`); the `RANGED` import and the stand-ins' comment went with it.
- `src/data/enemies/enemy-moves.js`: `...SMOKE_MOVES` after `...GONG_MOVES`; `test/unit/data/moves.test.js`
  lists `smokeLob`, `smokeFan`, `smokeShove` after `gongBeat`.
- `src/data/enemies/enemy-sprites.js`: `smoker` and its `SMOKE_STRIPS` import; `atlas/index.js`: its two lines.
- `src/sim/brains/enemy/think-enemy.js`: `def.smoker` takes `thinkSmokeCarrier` in `thinkRaider`;
  `slinger.js` exports `keepDistance`.
- `src/sim/bosses/move-cues.js`: `...SMOKE_CUES`.
- `src/sim/hazards/flights.js`: `smokePot`; `shot-rules.js`: `...SMOKE_RULES` (both from `smoke-pots.js`).
- `src/render/fx/hazards.js`: `smokePot: drawSmokePot`.
- `assets/sprites/enemies/README.md`: its section.
- Lint at the time of writing, from all builders' lines together, for whoever merges: `move-cues.js`,
  `enemy-sprites.js` and `shot-rules.js` are over 150 lines and `thinkEnemy` has complexity 11. My
  share is two lines in each of the three files; `thinkEnemy` itself I did not touch.

## Dressing of the river, bridge, stair and cliff path (dress-day)

- `src/data/lake-sprites.js`: the import and spread of `PHNOM_BANAN_SPRITES`
  (`src/data/phnom-banan-sprites.js`, ours), and `LAKE_PROP_SETS.phnomBanan` now names `pbBreakables`,
  `pbFence`, `pbPlanks` in place of Neak Pean's.
- `src/data/backdrops/phnom-banan-decks.js` (shared with the other builders of decks): walk rows of
  `pbPalm160` (8), `pbRope96` (16), `pbRoots128` (6), and two new names, `pbGalleryRoof80` and
  `pbPavilion128`.

## The Roof Hanger (hanger)

- `src/data/enemies/types/cave-raiders.js`: the `hanger` stand-in is now `...HANGER_RAIDERS`
  (`types/hanger-raider.js`); the `FOOT_SOLDIERS` import and the sentence about him went with it.
- `src/data/enemies/enemy-moves.js`: `...HANGER_MOVES` last; `test/unit/data/moves.test.js` lists
  `hangerHook`, `hangerCross`, `hangerPull`, `hangerRopeAway`, `hangerRopeBack`, `hangerFlip` last.
- `src/data/enemies/enemy-sprites.js`: `hanger` and its `HANGER_STRIPS` import; `atlas/index.js`: its two lines.
- `src/sim/brains/enemy/think-enemy.js`: `def.roofRope` tries `tryRopeAway` in `thinkRaider`.
- `src/sim/bosses/move-cues.js`: `...HANGER_CUES`.
- `src/sim/hazards/drop-styles.js`: a type with `drops: 'roof'` waits and lets go as `ROOF` (`roof-drop.js`).
- `src/render/fighters/draw-fighter.js`: `drawRoofRope` for `def.roofRope`, and `isUnseen` (a move's
  `unseen` span draws nothing).
- `src/render/fx/ambush-hazards.js`: `drawHangingMark` for a drop mark with a `roofY`.
- `src/sim/fx/update-effects.js`: `...ROOF_PARTICLE_MOVERS`; `src/render/fx/particles.js`:
  `...ROOF_PARTICLE_DRAWS`.
- `assets/sprites/enemies/README.md`: its section.

## The mission itself (wiring)

The lists every new mission changes:

- `src/data/missions/index.js`, `src/data/backdrops/index.js`, `src/art/painted-themes/index.js`: import and entry.
- `src/data/lake-sprites.js`: `...PHNOM_BANAN_SPRITES` and `LAKE_PROP_SETS.phnomBanan`.
- `src/data/doors.js`: `phnomBananDoor`. `src/data/enemies/enemy-types.js`: `CAVE_RAIDERS`, `BAT_MOTHER`.
  `src/data/enemies/boss-kits/index.js` and `src/art/boss-colors.js`: `batMother`.
  `src/data/enemies/enemy-moves.js`: `...BAT_MOVES` (put in for the boss's builder, as no road loaded without it), and
  the names in `test/unit/data/moves.test.js`.
- `game.json`, `index.html`, `README.md`, `assets/sprites/lake/README.md`, `docs/architecture.md` (how many missions,
  `berthIn` in the list of ambushes), `package.json` and `package-lock.json` (1.30.0; do not raise it again).
- `assets/audio/announcer/mission-20-complete.mp3` and `mission-21-*.mp3`: only the last mission's says "All clear!".

One small hook each, to a file of ours or for a word a spec may now write:

- `src/data/missions/moats.js`: an `'air'` gully may be `'onward'` too, so a fall from the cliff path puts the hero
  out on the cave's side.
- The raiders' boats at the bridge (`src/data/bridge-boats.js`, `src/sim/hazards/bridge-boats.js`,
  `src/render/scene/bridge-boats.js`): `src/data/boats.js` spreads `BRIDGE_BOAT_KINDS`;
  `src/sim/hazards/road-hazards.js` makes and updates them; `src/data/missions/ambushes.js` has
  `berthIn(kinds, spots)`; `src/sim/stage/ambush.js` the branch `'berth'` and their crews among those still to
  come; `src/render/fighters-on-road.js` draws them first in `drawStoodOn`.
- `src/data/missions/root-hazards-layout.js`, `src/sim/hazards/falling-blocks.js`: `hang`, how far under the ceiling a
  dripstone's foot hangs. Without it a block hangs as before.
- `src/data/missions/planks-layout.js`, `src/sim/hazards/falling-planks.js`, `src/render/scene/lake-props.js`: a third
  word in a zone's `fallingPlanks`, the sheet these planks are drawn from.

A bug fixed that Neak Pean's and Phnom Da's branches have too:

- `src/sim/hazards/flood.js`, `wade`: it stirs the water the fighter stepped into. When the shore put him back on dry
  ground in the same tick, the flood under him was looked up again, was none, and the game stopped (`Cannot read
properties of null (reading 'stirs')`). Test: `test/integration/sim/basin-edge.test.js`.

Tests changed: `test/unit/data/missions.test.js` (twenty-two missions, the ambushes, the bosses in one list, a throw in
place of a blow, no slam or charge for a boss who flies), `lake-obstacles.test.js`, `root-hazards-layout.test.js`,
`test/unit/sim/root-hazards.test.js`, `test/unit/render/scene/lake-props.test.js`.

Ours, but written by another builder: `backdrops/phnom-banan-scene-shrine.js`, the cave's layers end half way down the
fall (`within: [MOUTH, FALL]`); they ran on for ever and hid the Deep and the evening sky over the towers.

## The fall and the hoist (rides)

- `src/render/ride/draw-ride.js`: `drawRideShow` twice (behind the heroes, before them), `drawSkyAhead` before
  the shaft, and in `drawBands` the band ahead goes without its sky where the art has `skyAhead`. All three do
  nothing for a ride whose art has neither `show` nor `skyAhead`. Ours: `ride-show.js`, `ride-sky-ahead.js`,
  `bat-rise.js`, `bat-flights.js`, `passing-weight.js`, `dark-fall.js`, `fall-light.js`, `falling-pieces.js`.
- `src/render/ride/ride-lurkers.js` (Neak Pean's): `sillRow`, so raiders also wait on a ledge over a lift that
  goes up. Its answer for a ride down is the old one.
- `src/art/painted-themes/phnom-banan.js`: `coldlight` in `ride`.
- `src/data/backdrops/phnom-banan-fx.js`: `...PB_FALL_FX`, `...PB_RIDE_FX`.
- `src/data/backdrops/phnom-banan-scene-deep.js`: `cutAt: 1302`, or the cave's far plate stands in the towers' sky.
- `specs/26-phnom-banan-deep-dress.js`, `-towers-dress.js`: the spreads of `DEEP_EXIT_DRESS`, `TOWERS_ARRIVAL_DRESS`.
- `test/support/ride-canvas.js`: new, a painter that records what a ride draws.

## The Bat Mother (boss)

Each is one word or one branch for a type that `flies`; without it all is as before.

- `src/data/enemies/enemy-sprites.js`: the function `sheet` (and `REGULAR`) moved to `read-sheet.js`, as the file was
  over 150 lines, and `gongman`, `smoker`, `hanger` and `batMother` stand in `phnom-banan-sheets.js`, spread by one line.
- `src/sim/bosses/move-cues.js`: the cues of the gong, the smoke, the hanger and the boss come from
  `phnom-banan-cues.js`, one import and one spread in place of four.
- `src/sim/brains/enemy/think-enemy.js`: `riseOf` plays `playBatArrival` for her; `isFree` holds the test of `idle` and
  `walk` (the function was too complex for lint).
- `src/data/enemies/boss-bodies.js`, `enemy-moves.js`, `atlas/index.js`, `src/data/fx-sprites.js`,
  `src/audio/live/live-sounds.js`: her entry or spread. `enemy-moves.js` had `...BAT_MOVES` already.
- `src/render/draw-fighters.js` (`drawBatMother`), `src/render/fighters/enemy-fighter.js` (`drawBatBody`),
  `src/render/fighters/wading.js` (her frames), `src/render/fx/boss-hazards.js` (`BAT_DRAWERS`), `src/render/fx/hazards.js`
  (`BAT_MARKS`), `src/render/hud/alerts.js` (no health bar before her name), `src/render/draw-scene.js` (`drawBatFarOff`,
  right after the sky).
- `src/sim/bosses/wading.js` and `yield.js` (`BAT_YIELD`, `firstPart`), `src/sim/fighters/physics.js` (`fly`),
  `src/sim/items/loot-drops.js` and `src/sim/stage/loot-time.js` (her chest waits for her to go, `bat-gift.js`),
  `src/sim/stage/reinforcements.js` (she fights alone), `src/sim/stage/spawn-enemy.js` (no roar as she comes),
  `src/sim/hazards/shot-rules.js`, `flights.js`, `road-props.js` (`strikeBrood`),
  `src/sim/brains/enemy/boss-movement.js` (`hovers`), `src/sim/combat/apply-hit.js` (`asideOf`, `ringRest`),
  `src/sim/combat/armor-flash.js`.
- `src/data/missions/specs/26-phnom-banan-towers.js` (ours): the right stub stands at tile 12, over the laterite stack;
  at 15 her feet stood in the flame of the second bowl.
- Tests: `live-sounds.test.js`, `moves.test.js` (names), `boss-boxes-fit-art.test.js`, `boss-art-pixel-art.test.js`,
  `boss-effects-off-grid.test.js`, `boss-frames-cut-off.test.js` (her lines).
- `docs/boss-kits.md` (15), `assets/sprites/enemies/README.md`, `assets/sprites/fx/README.md`.

Also `test/integration/sim/missions.test.js`: the last road's boss may name herself (`flies`), as `inPools` may.

Still red here, for the merge to settle:

- Neak Pean's picture `backdrops/neak-pean/dress/cz-timbers.png` is not in our tree. It fails two tests of
  `enemy-sheets-per-mission.test.js` and the replays `banteaySrei`, `pheh`, `neakPean`, `neakPeanCoop` and `sovanmacha`.
  With that one read lent from Neak Pean's tree all pass but `pheh`.
- `pheh` was recorded when Banteay Srei was the last road ("All clear"); now the run goes on into the next road. Neak Pean
  has recorded it anew: ours equals theirs in every tick of the game, and differs only in the draw counts of eleven
  frames on their road, whose dressing is older in our tree. Take their fixture, do not record it here.
- `maiden-beats.test.js`, "is never knocked out before she has turned and danced": `maidenVeil` is in Neak Pean's newer
  `pool-fx-sprites.js` and not in our copy, though our `maiden-veil.js` plays it. Until it comes, a blow that Sovanmacha
  turns aside stops the game in our tree.
- `enemy-sheet-memory.test.js`: 76 MB of sheets in all against 64; the Bat Mother's are 5 MB. Its ceiling wants setting
  anew once the six branches are one.

## The rides' sounds and the tub (tidy)

- `src/sim/stage/ride.js`: the import of `cueRide` and one call after `stepWaiting` (ours:
  `sim/stage/ride-cues.js`). The file is now at the 150 of lint in our tree.
- `src/sim/hazards/timber-props.js`: `knockProp` asks `PROP_KNOCKS` (`src/data/prop-knocks.js`, ours)
  for the road's own sound, else `timber`.
- `src/audio/live/live-sounds.js`: the three Phnom Banan spreads (bats, Bat Mother, gong) are now one,
  `...PHNOM_BANAN_SOUNDS` (`phnom-banan-sounds.js`); its test lists fourteen more names.
- `src/sim/fx/update-effects.js`: a blank line after `...ROOF_PARTICLE_MOVERS`.

## The Sangker Bridge (zone 1)

- `src/data/backdrops/phnom-banan-fx.js`: `'bridge'` among `PHNOM_BANAN_FLOOD_LOOKS`; the `floor` of the
  bridge's `drowned` is gone (its stones lay in deep water).
- `src/data/backdrops/phnom-banan-decks.js`: four decks of the bridge, `br*`.
- `src/data/backdrops/phnom-banan-dress.js`: spreads `PHNOM_BANAN_BRIDGE_MADE`.
- `src/data/missions/specs/26-phnom-banan-river.js`: two hollows more (`[73, 78, 48]`, `[79, 86, 48]`), the
  bridge's kit to `at(86)`, and `...BRIDGE_APPROACH` in its dress. The road between the zones was a block of
  clay with cut sides.
- `src/data/backdrops/phnom-banan-scene-river.js`: `turnAt` on its plate and `gives()` on its three planes, so
  each goes in 40 steps, one after another, not all as ghosts over 192.
- `src/render/scene/layer-air.js` and its test: air behind a layer that is cut with an open start stays in its
  own zone. The stair's bats showed as dark dashes in the sky of every zone before it.
- `chatgpt/bamboo-bridge.png`, `chatgpt/bridge-boats.png`: the two ordered sheets the bridge is cut from.
- New test: `test/unit/data/phnom-banan-zone-bridge.test.js`.

## The Riverbank (zone 0)

- `src/data/backdrops/phnom-banan-kits.js`: the strip kit `pb-shore` and three back walls, each painted for one
  hollow (`pb-shore-cave`, `pb-shore-den`, `pb-shore-culvert`).
- `src/data/backdrops/phnom-banan-decks.js`: `pbRiverStage144` and `pbRiverPerch48`.
- `src/data/backdrops/phnom-banan-dress.js`: spreads `PHNOM_BANAN_SHORE_DRESS` (all `rb-*`).
- `src/render/scene/ambient/index.js`: the kind `pbTollBar` (`pb-toll-bar.js`, ours).
- `fx/river-clear-shore-0.png`, `fx/river-clear-depth-0.png`: drawn anew by `pb_zone_river_water.py`. Run it after
  `pb_air_water.py`, which writes the older ones over them.
- `test/unit/data/phnom-banan-kits.test.js`: the kit in its list and among the materials taller than the view; a back
  painted for one hollow (`pb-shore-*`, and the stair's `st-*`, which failed here too) need not fill a screen.
- New tests: `test/unit/data/phnom-banan-shore.test.js`, `test/unit/render/ambient/pb-toll-bar.test.js`.

## The Deep (zone 4)

- `src/data/backdrops/phnom-banan-dress.js` (its table spread in), `phnom-banan-kits.js` (`pb-deep` without fringe and
  mat: the painted rock covers it), `phnom-banan-decks.js` (four decks), `phnom-banan-fx.js` (the tub's three names),
  `specs/26-phnom-banan-tells.js` (three covers).
- The bat stream, so the Five Towers see it too: `phnom-banan-stream.js` names the sheets `river-*`;
  `render/scene/bat-stream/dark.js` (thinner toward the floor), `draw-stream.js` (`DARK`), `loners.js` (fewer great
  bats). `stream-fires.test.js` reads the dark's bands.
- `src/render/scene/falling-blocks.js`: a timber prop may play frames (`propPicture`); a post without any is as before.
- `phnom-banan-fall.js` and `phnom-banan-hoist.js`: one `join` layer each.
- **A slip of mine, put right:** cleaning up my own pictures by a pattern I also deleted `dress/dp-spire-24`, `-40` and
  `-56` of the cave dress. I made them again with their own script (`slate_forms`, seeded); the 59 other pictures it
  makes came out the same pixel for pixel as those on disk, so these three should be as they were.

## The Naga Stair (zone 2)

- `src/data/backdrops/phnom-banan-dress.js`: spreads `PHNOM_BANAN_STAIR_SCENE_DRESS`
  (`phnom-banan-dress-stair-scene.js`, all names `st-*`).
- `src/data/backdrops/phnom-banan-decks.js`: `stRoots128`, `stPavilion112`.
- `src/data/backdrops/phnom-banan-kits.js`: two back walls, `st-cellar-back` and `st-drain-back`.
- `src/data/backdrops/phnom-banan-stream.js`: `GONG_WISP`, the thin line of bats that only the gong brings out.
- `src/data/phnom-banan-sprites.js`: `pbBarricade` (72 x 52, 3 states) and `pbBoulder` (45 x 45, 4 frames);
  `src/data/lake-sprites.js`: the `phnomBanan` set names them (`fence`, `boulder`). `pbFence` and
  `pb-fence.png` are used no more.
- `src/render/scene/temple-boulders.js`: a road's own stone where its set names one (`boulder`), else the
  temple's as before; the function takes `view`, which `road-props.js` hands it.
- `src/render/scene/ambient/gong-ribbon.js` (new) and one line in `ambient/index.js`: `gongRibbon`.
- `src/sim/bosses/gong-cues.js`: the third stroke notes the tick of the first call in `game.gongCalledAt`;
  `src/sim/hazards/stream-hazards.js` clears it with each road.
- Tests: `phnom-banan-ways` (new numbers for the torn stair and the old drain), `phnom-banan-air`
  (`gongRibbon` may lie behind a layer), `phnom-banan-scenes-day` (the stair's layers are `st-*`),
  `temple-boulders-layout` (looks past our road: our stone ends in the drain), `bat-ribbon`, `gong-bearer`.
  New: `phnom-banan-stair-scene.test.js`, `unit/render/temple-boulders.test.js`.
- Used no more by any code: `stair-far.png`, `stair-mid.png`, `stair-near.png` (`stair-front.png` is what
  `st-front.png` is made from), `phnom-banan-air-monkeys.js`.

## The towers scene and the rides (zone-towers)

- `src/data/bat-stream.js`: `FIRE_KINDS` gets `pedestal` and `altar`; `src/data/backdrops/phnom-banan-stream.js`: their looks.
- `src/data/backdrops/phnom-banan-decks.js`: `pbStubTower32`, `pbStubBroken32`; `-dress-covers.js`: `hide-tower-cornice`,
  `hide-tower-laterite`; `-dress.js`: the spread of `PHNOM_BANAN_TOWERS_STONE` (ours: `-dress-zone-towers.js`).
- `src/data/missions/specs/26-phnom-banan-tells.js`: the covers `towerCornice` and `towerLaterite`.
- `src/render/ride/exits.js`: `isSinking` asks `drawSinking`, then `drawHoistDown` (ours: `hoist-drops.js`). A carrier without
  `drops` is drawn as before.
- `src/render/ride/ride-art.js`: a carrier may name its `lip`, loaded with the rest.
- Tests: `phnom-banan.test.js` (the summit's low stones are no cover to hide behind), `phnom-banan-door.test.js` (the gate's
  light is the last of the towers' `afterBoss` loops).
