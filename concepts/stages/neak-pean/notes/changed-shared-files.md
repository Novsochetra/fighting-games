## Long runs for strip kits (`mat: true`) — part tile kits (np-edge, np-causeway, np-isle)

Taken byte for byte from Sambor Prei Kuk's branch (`dreamy-khayyam-9f7b41`), so both sides of a later merge
hold the same lines. A kit without `mat: true` is laid exactly as before.

- new `src/render/tiles/strip-mats.js` and its test `test/unit/render/tiles/strip-mats.test.js`
- `strip-looks.js`: one line, `mat: pictureOf(kit.mat)`
- `strip-rims.js`: `runCellOf(look, piece, place)` in place of `stripCellOf(piece, place)`, twice
- `tile-kits.js`: loads `mat-<name>.png` when the kit says `mat: true`, and lists it in `kitPictures`

`mat-<name>.png`: a multiple of 16 wide (256 or more), 96 tall: rows of lips, tops, undersides, ledges 16
thick, treads 8 thick, then eight cells of left side and eight of right.

## Tests that stood on Phnom Da's road — part wiring

- `test/integration/sim/surface-ambush.test.js`: its test road uses `neakPean` and `neakPeanDoor` in place of
  `phnomDa` and `phnomDaDoor`, which this branch does not have. At the merge either pair serves; keep Phnom Da's.
- `test/unit/data/moves.test.js`: the Yeak's eight moves are out of the written list here; at the merge they go
  back in where Phnom Da has them, before any move of Sovanmacha's.
- `test/unit/data/missions.test.js`: the rule that every boss has a slam and a charge strip leaves out one who
  never leaves her pools (`inPools`).

## Neak Pean's own jars, stakes and falling boardwalk — part dressing (edge, gallop, causeway)

- `src/data/lake-sprites.js`: an import of `./neak-pean-sprites.js` (new, ours), `...NEAK_PEAN_SPRITES` in
  `LAKE_SPRITES`, and the `neakPean` line of `LAKE_PROP_SETS` now names `npBreakables`, `npFence`, `npPlanks`

## The Prow Bearer's board and charge — part prow

No other type has these fields, so every older raider plays as before.

- `src/sim/brains/enemy/melee.js` (Phnom Da's too): a type may set `lungeFar`, how far off it still
  lunges (72 where it says nothing); two lines in `tryAttack`
- `src/sim/combat/guard.js`: a move's `guard` keeps the shield up or down for the whole of it; a type's
  `shieldTop` lets a blow from a hero that high over its feet past
- `src/sim/combat/block-hit.js`: a type's `hint` names the hint a blocked blow shows (`shield` else);
  `src/data/hints.js` has `prow`
- `src/data/enemies/enemy-moves.js`: `PROW_MOVES` after `RIVER_MOVES`
- `test/unit/data/moves.test.js` (Phnom Da's too): `prowSwing`, `prowRush` after `oarChop`
- `src/data/enemies/enemy-sprites.js`: one `prow` line (its strips are `PROW_STRIPS` in his type file)
- `src/data/enemies/atlas/index.js`: the two `prow` lines; `assets/sprites/enemies/README.md`: a section

## Basins and clear water (part water)

Hooks in Phnom Da's flood files; everything else is in files of our own (`data/basins.js`,
`data/missions/basins.js`, `data/missions/basins-layout.js`, `sim/hazards/basins.js`,
`sim/hazards/basin-shore.js`, `render/scene/clear-water/`, `art/clear-water-colors.js`). A road without
`basins` and without `clearWater` behaves and is drawn as before (`draw-water.test.js` holds the drawing to it).

- `src/data/missions/floods.js`: `layoutFlood` lays `basins` out and takes a flood without `levels`; `floodOf`
  leaves the waves fought in a basin out of its limits; `createFloods` only for a zone with `levels`; `floodAt`
  takes the last water at a spot, as basins come after the zones' own; `joinAt` meets the water that reaches to
  the edge (`nextTo`), a basin's or the zone's
- `src/data/missions/moats.js`: `carve` asks `floodsGap` if a gap is the flood's to fill
- `src/sim/reset-run.js`: `withBasins(mission, createFloods(mission))`
- `src/sim/hazards/flood-rise.js`: `raise` and `settleFloods` hand a basin to `basins.js`
- `src/sim/hazards/flood-shore.js`: `nearestShore` asks `basinShore` first
- `src/render/scene/flood/flood-art.js`: `loadFlood` adds the clear pictures, and makes no silt sheet for them
- `src/render/draw-world.js`, `src/render/draw-scene.js`: the five planes come from `clear-water/draw-water.js`,
  which hands a road of silt on to `flood/draw-flood.js`
- `src/data/lake-washes.js`: a third wash, `jade`; `src/data/lake-sprites.js` spreads our
  `clear-water-sprites.js`; `src/data/fx-sprites.js`: `jadeSplash`; `src/art/fx-colors.js`: `jadeFoam`
- `src/sim/hazards/lurkers.js`: `splashOf` gives `jadeSplash` where the theme says `clearPools`
- `test/unit/data/lake-washes.test.js`: `jade` in its list of washes

## Small life that goes its own ways, and lamps that play — part air

- `src/render/scene/ambient/index.js` (Phnom Da's too): one import and one entry, `npLife` (ours:
  `np-life.js`, `np-paths.js`). No other road names it.
- `src/render/tiles/tile-live.js` (Phnom Da's too): one import and one call in `drawPlaying`,
  `glowAsItPlays` (ours: `np-lamp-glow.js`). It halos only pieces whose `lit` list is one of
  `NEAK_PEAN_DRESS`'s own, so no other road changes.

## The Gallop (part gallop)

Everything else is in files of our own (`data/gallop-*.js`, `sim/gallop/`, `render/scene/gallop/`,
`render/scene/layer-loops.js`, `audio/live/balaha-sounds.js`). A road whose zones have no `gallop` has
`game.gallop` null: every hook below then does nothing.

- `src/data/missions/layout.js`: `gallop` in `KEPT`
- `src/sim/hazards/road-hazards.js`: `createGallop`; `updateGallop` before `updateBoats`
- `src/sim/hazards/boat-motion.js`: `paceOf` gives `boat.run.step` for a boat with a run
- `src/sim/hazards/raider-boats.js`: a boat kind's `raceSpeed` and `bowOver` (how it comes alongside) and
  `fallsBack` (it leaves behind, not by the nearer edge); kinds without them race and leave as before
- `src/sim/stage/camera.js`: `cameraTarget` asks `gallopView` first
- `src/data/boats.js`, `src/data/lake-sprites.js`, `src/audio/live/live-sounds.js`: an import and a spread each
- `src/data/lake-washes.js`: the `jade` wash's `egret` is `npFlock`
- `src/render/scene/boats.js`: `placeOf` adds `boat.bob`; `boat-lanes.js`: `drawPullers` after `drawBoats`
- `src/render/draw-world.js`: `drawGallop` three times (`far`, `behind`, `front`);
  `src/render/fighters-on-road.js`: the fighters are drawn inside `onTheSwell`
- `src/render/scene/zone-scenes.js`: `drawLayer` draws a layer through `drawRuns` (one plain draw unless the
  layer has a `loop`)
- `src/render/scene/clear-water/clear-sheets.js`, `src/render/scene/flood/flood-sheets.js`: the water strips
  shift by `flood.slide`
- `src/data/backdrops/neak-pean-scene-gallop.js`: `loop` on four layers, `offsetY` on the front one
- `src/data/backdrops/neak-pean-air-gallop.js`: the cloud of birds, gold shape, fish, dragonflies and litter
  taken out, as the crossing now draws its own at its own speed; haze, flock, sun road and glitter stay
- `test/unit/audio/live-sounds.test.js`: `gong`, `hoof`, `whinny`, `bells`

## Sovanmacha (part boss)

She is a wader with one flag more, `inPools`, on her type; everything else of hers is in files of our own
(`data/enemies/types/lake-maiden.js`, `boss-kits/sovanmacha.js`, `moves/maiden-*.js`, `pool-sheet.js`,
`data/pool-fx-sprites.js`, `sim/bosses/maiden-*.js`, `sim/hazards/maiden-*.js`, `render/fighters/maiden.js`,
`render/fx/maiden-*.js`, `audio/live/maiden-sounds.js`). A boss without the flag plays as before.

Phnom Da's files too:

- `src/sim/bosses/wading.js`: `wadingFrame` asks `maidenFrame` first for a type `inPools`
- `src/sim/bosses/yield.js`: `startYielding` begins with `maidenFalls` for her; `...MAIDEN_YIELD` in `PHASES`
- `src/sim/brains/enemy/think-enemy.js`: `playMaidenRise` in place of `playRise` for her
- `src/render/fighters/wading.js`: `drawMaiden` and `drawMaidenMark` in place of the wader's own

Lists, one import and one spread or entry each: `src/data/enemies/enemy-sprites.js` (`maiden`),
`src/data/enemies/atlas/index.js` (`maiden`), `src/data/enemies/boss-bodies.js` (`maiden`),
`src/data/enemies/enemy-moves.js` (`MAIDEN_MOVES`, last), `src/data/fx-sprites.js` (`POOL_FX_SPRITES`),
`src/art/fx-colors.js` (`maidenGold`), `src/audio/live/live-sounds.js`, `src/sim/brains/enemy/boss-movement.js`
(`pools`), `src/sim/bosses/move-cues.js` (`MAIDEN_CUES`), `src/sim/hazards/flights.js` and `shot-rules.js`,
`src/render/fx/boss-hazards.js` (`MAIDEN_DRAWERS`), `src/render/fx/hazards.js` (`MAIDEN_MARKS`)

- `src/sim/items/loot-drops.js`: the boss's chest of a type `inPools` falls on the paving (`chestSpot`)

Our mission's files, of other parts:

- `25-neak-pean-island.js`: the pool's basin, the moat, the hollows and two `npPoolSlab28` platforms;
  the kind must keep that name, as `sim/hazards/maiden-stones.js` takes the slabs away by it
- `neak-pean-decks-temple.js`: the decks `npPoolSlab28`
- `neak-pean-scene-island.js`: `grade.phaseTwo`; `painted-themes/neak-pean.js`: `goldNoon`, `goldLift`;
  `neak-pean-air-island.js`: more gold glitter once she has turned

Tests: `test/unit/data/moves.test.js` (her thirteen, last), `test/unit/audio/live-sounds.test.js` (three
sounds), `test/unit/data/neak-pean-scenes-temple.test.js` (a grade's `phaseTwo` is checked too), and
`test/regression/bugs/`: `boss-boxes-fit-art` (a boss may name its own close blows), `boss-effects-off-grid`,
`boss-frames-cut-off`, `boss-art-pixel-art` (she is in their lists)

## The raft that goes down, and the gate at the screen's edge — part zone island

- `src/render/ride/exits.js` (Phnom Da's too): one import, `isSinking` asked before `drawExit`, and the
  spot's two lines moved into `spotOf`, as `drawExit` was at its limit. Only a carrier that `sinks` (ours,
  `NP_WELL.carrier`) is touched; the rest is in our own `src/render/ride/raft-sinks.js`
- `src/data/doors.js`: `neakPeanDoor` has no `shownPast` any more, so its edge falls where every other
  door's does, between the doorway's far pillar and the window; `neak-pean-door.test.js` asks for that
- `src/sim/bosses/maiden-places.js`, `maiden-water.js` (Sovanmacha's): the water before the arches fills
  the whole screen now, so `waterAtHer` keeps the row behind the paving (`BEHIND_PAVING`) by itself, and
  her rings (`ringAt`) lie on the water before the arches, over her shape (`waterOverHer`)
- `concepts/.../np_layers_temple.py`: `isle` is drawn by `np_zone_island.py`

## Baray's Edge — part zone edge

- `neak-pean-decks.js` (four `npEdge*` decks), `neak-pean-ways.test.js` (where the sluice's upper way starts),
  `concepts/.../np_layers_water.py` (`edge` is drawn by `np_zone_edge.py`). No Phnom Da file was touched

## Drowned Causeway — part zone causeway

- `neak-pean-decks.js`: one line for `cwWalk32High`, `cwWalk48High`, `cwStage64`
- `src/data/backdrops/neak-pean-life-lake.js`: only its `CAUSEWAY_LIFE` entry, and `ISLAND_CROWNS`, the trees that
  stir on each size of the island
- `assets/sprites/lake/np-planks.png`: drawn again by `np_zone_causeway_bamboo.py`, weathered and on longer
  posts (only this scene's falling planks use it); its row in that folder's `README.md` names the script.
  `np_dress_water.py` still writes the old one: after a rerun of it, run `np_zone_causeway_bamboo.py` again
- No Phnom Da file was touched

## The Four Pools — part zone pools

- `src/data/backdrops/neak-pean-decks-temple.js`: spreads `NEAK_PEAN_POOLS_DECKS` (new,
  `neak-pean-decks-pools.js`) in front of its own list, which only moved in by one indent
- `src/data/backdrops/neak-pean-dress-pools.js`: spreads `NEAK_PEAN_POOLS_SCENE_DRESS` (new,
  `neak-pean-dress-pools-scene.js`)

## The clear water, second round (part water)

`np_water*.py`, `fx/*clear-*`, `fx/*flood-*`, `fx/caustics*`, `fx/lake-floor*`, `fx/shoal-fish*`, `dress/np-sunk-*`,
`np-weed-*`, `np-stems-*`, `np-bubbles-*` and `render/scene/clear-water/` are this part's; `made-water.md` says how a
scene asks for them and what it can drop.

- `src/render/scene/flood/flood-art.js` (Phnom Da's): `loadFlood` hands the backdrop's whole flood spec on to the clear
  water, so `drowned` reaches it; no other flood reads it
- `src/data/missions/floods.js` (Phnom Da's): a zone keeps its `flood.drowned`
- `src/render/scene/boats.js`, `src/data/lake-washes.js`: `jade` says `seenInto`, so a hull by the road, itself seen
  under the line, gets no mirror over it; a boat in the lane beyond keeps its own, as every boat of other missions
- `src/data/backdrops/neak-pean.js`, `neak-pean-dress.js`: an import and a line each (`neak-pean-drowned.js`,
  `neak-pean-dress-sunk.js`)
- `src/data/backdrops/neak-pean-air-water.js`: `causticArch` lies on the stones over the line, not under it
- `scripts/np_air_life.py`: the fish come from `np_water_fish.py`; `scripts/np_air_light.py`: `arch_caustics` is turned
  over, brightest at its lowest row
- `scripts/np_water_tools.py`: `reach` and `breaks` of the causeway's look are gone, every look has them now
- `test/support/clear-art.js`, `test/unit/render/scene/boats.test.js`, `test/unit/data/floods.test.js`

## The shared life and far air, second round — part air

Ready to ask for now, from `neak-pean-air-life.js`: `visitor` (an egret that lands, fishes and leaves), `flock` (new
birds), `haze` (flat bands), `shimmerRows`, `sunRoad`, `warmth` and `shine` (a flame's pool on stone and on water),
`butterfly` (`rests`), `litter` (`lies` or `floats`). **Far flocks and haze go behind the scene's layers by themselves.**
A layer may ask for `airBehind: [effects]` (drawn just before it) and `stir: [[left, top, width, height], ...]` (its
leaves move in tufts). `neak-pean-life.js` adds to every scene; the Gallop's clouds (`gallop-sky`, drifting, and
`gallop-shore`) come from there, before the scene's own layers. `np_layers_water_mirror.py` holds the new broken image
and waterline (`Water`, `reflect`, `waterline`); `np_layers_water_gallop.py` is the Gallop polisher's from now on.

- `src/render/scene/zone-scenes.js` calls `layer-air.js` before each layer, `zone-scenes-load.js` cuts the tufts of
  `layer-stir.js`; nothing changes for a layer that asks for neither
- `src/render/scene/cover-tells.js`: `flushAway`, asked for by our egret only
- `src/data/lake-washes.js`: `jade` names no `egret` any more, `src/render/scene/lake-life.js` flies none then: the
  lake's flock (`npFlock`, half-size pixels) flew over the air's own. `np-flock.png` and `npFlock` in
  `gallop-sprites.js` have no user left and can go (the Gallop polisher's files)
- `src/render/scene/layer-warp.js`: draws a layer's stirring leaves after its picture (`drawStir`), nothing without
- `src/render/scene/ambient/np-life.js`, `loops.js`: `poses`, a mover's own `alpha`, and `share` for what lies behind a
  layer; asked for by Neak Pean only
- `src/render/tiles/np-lamp-glow.js`: one pool for a piece, not one for each flame; `neak-pean/glow-halo.png` is smaller
  and in three flat steps
- `concepts/.../np_layers_water_sky.py`: gone, the Causeway's plate is `np_zone_causeway_sky.py`'s own;
  `np_layers_water.py` builds the Gallop and `cause-isle` only; `np_layers_water_things.py` clears the islet's straw hill
- `edge-plate.png`, `cw-plate.png`: painted again by their own scripts for that reason

## The Island's polish — part zone island

No other road uses any of these fields, so every other one draws as before.

- `src/data/missions/terrain.js` (Phnom Da's too): a platform may name the picture it shows (`art`), its
  kind staying what the game knows it by; `src/render/tiles/tile-decks.js` draws by `art ?? kind`
- `src/render/scene/layer-warp.js`: a layer with `sway: { amount, period }` goes a little way and back
- `concepts/.../np_rides_well.py`: no longer draws `np-well-mouth`

## The Gallop after the judge

- `src/sim/stage/zones.js`: a zone with `gallop` calls its waves by `gallopCalls`; `nextWaveReady(game, standing, zone)`
- `src/sim/stage/ambush.js`: raiders may climb up from the lake (`sendAboard`), counted as still to come
- `src/sim/fighters/arena-bounds.js`: the right bound stops short of Balaha (`laneEnd`)
- `src/sim/hazards/raider-boats.js`, new `astern.js`: a boat kind with `astern` comes up from behind on a farther row
- `src/render/scene/boats.js`, `boat-water.js`: an astern boat is not turned; a convoy's waterline may `swell`
- `src/render/scene/zone-scenes.js`: a layer may say when it is drawn (`shown(game)`)
- `src/data/missions/layout.js`: `crateSpot` keeps the crate clear of the Gallop's jetty, and a zone may say where the crate
  before it stands (`crate`, from its left wall); `mission-layout.test.js` has a test for it. Left out, all is as it was
- `src/art/fx-colors.js`: `lakeShade`
- `concepts/.../np_layers_water.py`, `np_layers_water_gallop.py`: the Gallop's layers `isle0..2`, rounded mooring
  posts and a cupped lotus leaf in front

## Sovanmacha after the judge — part boss

Every hook asks for `def.inPools`, a kit's `beats` or a move's `leant`, which only she has; every other boss plays and is
drawn as before. New files of ours: `sim/bosses/{beats,held-health,maiden-rest,maiden-gift}.js`,
`sim/brains/enemy/boss-beats.js`, `sim/combat/armor-flash.js`, `sim/hazards/maiden-slab.js`,
`render/fighters/maiden-{body,dance,foam,gold-shape,rest,under-water}.js`, `render/scene/ambient/np-boss-room.js`,
`tools/atlas_halves.py`.

Phnom Da's files too:

- `src/sim/brains/enemy/boss-kit.js`: a kit with `beats` goes to `thinkByBeats`
- `src/sim/combat/hit-reaction.js`: a type's `sways` is the most a blow moves it
- `src/sim/stage/spawn-enemy.js`: no name is called out for a boss `inPools` as she is placed
- `src/sim/stage/loot-time.js`: the loot's time waits for `isYetToGive`; a yield may say more about its banner
- `src/render/fighters/enemy-fighter.js`: `drawMaidenBody` for her, and her tell's wash as thin as a wader's
- `src/render/draw-fighters.js`, `src/render/fighters/wading.js`: hand `view` on
- `tools/pack_enemy_sheets.py`: one import and one call, `fitted`: an atlas module of more than 140 lines is cut in two

Others:

- `src/sim/combat/apply-hit.js`, `src/sim/summons/burn.js`: `takenOf` (`sim/bosses/held-health.js`) in place of the plain subtraction;
  `apply-hit.js` also `armorFlashOf`, and the bell of a blow on one who leans
- `src/sim/combat/hit-feedback.js`: the number is size 3 on one who leans, and over her crown
- `src/sim/stage/reinforcements.js`: none while a boss `inPools` fights
- `src/sim/items/loot-drops.js`: her chest waits (`maiden-gift.js`); `chestContents` is exported
- `src/sim/fx/effects.js`, `src/render/hud/alerts.js`: a banner may have a `place`; no health bar while `isUnnamed`
- `src/render/fx/summons.js`: `drawPavingBursts`, the bursts that stand behind the paving
- `src/render/scene/ambient/np-life.js`: `shareBesideHer`
- Tests: `moves`, `boss-kits`, `live-sounds`, `boss-effects-off-grid`, `boss-art-pixel-art` (her new effects),
  `test/integration/sim/missions.test.js` (the last mission's boss may be named later)

### Second round (the drawing, the water, the fight's second half)

Again only what has a `pool`, a move's `leant`, `opens`, `lifts` or `titled`, or a banner's `place.plate`: all hers.

- `src/sim/fighters/physics.js`: at the end of `wade`, for one with a `pool`: `countStagger`, `letGo`, `takeSeat`
- `src/sim/combat/hit-reaction.js`: `absorbsHit` also asks `isSteady` (`sim/bosses/maiden-steady.js`)
- `src/sim/combat/exposed.js` (new, ours): `isExposed`, `ringsOut`; read by `hit-damage.js`, `hit-feedback.js`, `apply-hit.js`
- `src/sim/combat/apply-hit.js`: a blow that takes nothing shows no number and sounds dull (`turnAside`, `maiden-veil.js`)
- `src/sim/bosses/announce.js`: a move with `titled` has its name on a banner at the top
- `src/render/hud/alerts.js`, `banner-plate.js` (new), `src/art/hud-colors.js` (`waterPlate`, `plateLine`)
- `src/render/fighters/enemy-fighter.js`: one `inPools` has no red wash, only the mark over her head
- `dev/tour/src/timeline/seek.js`: a jump puts her two slabs back (`settleSlabs`, nothing where a road has none)
- `src/data/enemies/boss-bodies.js` (`maiden`): 30 tall, her tail reaches 41
- `src/data/backdrops/neak-pean-decks-temple.js`: `npPoolStone22` is gone, and its picture
- `src/render/fx/maiden-slabs.js` draws a slab from `view.backdrop.tiles.decks`, by the `art` of its platform: **the two
  pedestals of the island must stay platforms of kind `npPoolSlab28`** at 0 and 172, 28 wide
- Tests: `boss-art-pixel-art` (her effects), `live-sounds` (`maidenVeil`, `maidenStone`), `seek` (the slabs)

## The Prow Bearer and the rides after the judge — part prow and rides

Only a raider type that asks (`woodBoard`, `fromAhead`, `turns`, extra strips) draws or behaves differently, except
where said.

- `src/sim/stage/spawn-enemy.js`: on a road that asks (`noEntryOverWalls` on its spec, ours only) nobody walks in
  over ground above the screen; `fromAhead` types enter from the road ahead
- `src/sim/combat/guard.js`: a move's `guard` may be a tick the shield stays up to
- `src/sim/combat/block-hit.js`, `sim/combat/knock-out.js`, `sim/fx/update-effects.js`, `material-bursts.js` (`wood`),
  new `sim/fx/loose-board.js`: a `woodBoard` sheds chips, says one BLOCK at a time and flies off on a knockout
- `src/sim/enemy-animation.js`: optional `block`, `turn`, `getup` and `dead` strips
- `src/render/fx/effects.js`, `render/fighters-on-road.js`, new `render/fighters/loose-board.js`: the board on the road
- `src/data/enemies/enemy-sprites.js`: the prow's walk pace; `src/art/fx-colors.js`: `boardWood`, `boardPaint`,
  `boardSpark`
- `src/render/ride/shaft.js`, `draw-ride.js`, `carrier.js`, `ride-art.js`, `ride-layout.js`, `zone-band.js`, new
  `shaft-windows.js`, `riding-carrier.js`, `ride-lurkers.js`, `ride-sack-art.js`: layer `ticks` and `ceiling`, carrier
  bob and sway, waiting boarders, a dropped sack
- `src/render/scene/zone-scenes.js`: a ride may name hung layers as overhead
- `src/sim/stage/ride.js`, `ride-fights.js`, new `ride-sack.js`, `src/data/missions/exits.js`: `creep`, `sack`,
  raiders `seen` before they board

## The shared water, birds and tells after the second judge

- `src/render/scene/ambient/np-life.js`, new `np-open-water.js`: a mover with `open` plays only over open water
- `src/render/scene/cover-tells.js`, new `cover-flush.js`: `flushCeiling`, `flushHop`, a tell's `roofed` twin
- `src/data/missions/specs/25-neak-pean-tells.js`, `src/data/backdrops/neak-pean-dress-egret.js`: the frog under a
  roof; egrets level off and leave by the side
- `src/render/tiles/tile-taking-off.js`: a flight may name a `ceiling` row
- `src/render/scene/clear-water/clear-sheets.js`, `weirs.js`: a notch draws the water's own rows; tint 3 rows lower on
  what stands in the water
- `src/data/backdrops/neak-pean-drowned.js`, `neak-pean-life-temple.js`, `neak-pean-air-water.js`,
  `neak-pean-air-life.js`; `np_water.py`, `np_water_tools.py`, `np_water_sunk.py`, `np_air_life.py`, `np_air_birds.py`,
  new `np_air_swallows.py`
- Tests: new `np-open-water`, `clear-sheets`; added to `neak-pean-life`, `cover-tells`, `tile-taking-off`,
  `draw-water`

## Keeping the other roads as they were (the tests' mender)

- `src/sim/step.js`: road hazards rest only during a ride's own steps, not on the tick that starts it (that tick had
  moved every later hazard on a road with a ride by one tick)
- `src/data/doors.js`: `ironWorksDoor.steps` is `[0, 47]` again (it had been `[0, 67]`, the steps of our door)
- `src/render/scene/zone-scenes-load.js`: a stirring layer passes its own boxes to `cutTufts`
- `src/render/scene/clear-water/line-cuts.js`: meets nothing where a canvas gives back no pixels
- `scenario-taProhm.json` is the committed recording again

## Baray's Edge reworked after the second judge

- `src/data/backdrops/neak-pean-kits.js`, `test/unit/data/neak-pean-kits.test.js`: the kit `np-dyke`, only the Edge's
  (`np-edge` is the Gallop's alone now)
- `src/data/missions/specs/25-neak-pean-tells.js`: the cover `stores`
- `np_dress_water_big.py`, `np_dress_water.py`: the landing pavilion, its gong and the spirit house are no longer saved
  by them; `pavilion()` stays, as `np_zone_edge_landing.py` paints the Edge's own from it

## The Four Pools after the second judge

- `src/render/scene/ambient/index.js`: `npRefill`, one import and one entry; new `np-refill.js`,
  `np-refill-water.js` and `test/unit/render/ambient/np-refill.test.js`
- `src/render/scene/clear-water/weirs.js`, `draw-clear.js`: `drawChurn` and `drawPour` are out, `drawFalls` is
  called by itself; the foam of a basin that fills is `npRefill`'s
- `src/data/missions/basins.js`, `src/sim/hazards/basins.js`: a basin's optional `pace`; without one it is
  `BASIN.pace` as before
- `src/art/clear-water-colors.js`: `silt`, `jade`, `jadeLight`, `foamLight`, `foamBody`
- `src/data/backdrops/neak-pean-hoist.js`: `np-hoist-pit` draws `dress/pool-pit`. `np_rides_hoist.py` still
  writes the old `ride/np-hoist-pit`, which nothing shows
- `np_rides_craft.py`: the cradle without its drum, a hazed rail, a grooved wheel; only `np-cradle-*` rewritten
- `src/data/backdrops/neak-pean-life-temple.js`: the pools' stirring boxes and one tray's light
- `src/render/scene/layer-share.js`: `fade: 'ends'`, a layer that still fades at a side its scene is not cut on; only
  `neak-pean-scene-layers.js` asks for it. Since the Gallop has a `cutAt`, the Causeway had a cut at its start alone,
  so its far lake no longer gave way and stood in the pools' forest. Tests in `layer-share`, `neak-pean-scenes-water`

## The Conduit reworked after the second judge

- `np_rides_well.py`: the well's foot and basin come from `np_zone_conduit_well.py`; the sluice gate is toned down
  (`shaded_gate`)
- `src/data/backdrops/neak-pean-well.js`: `FLOODS`, the tick the tide and the gush begin
- `captures/conduit-arrival-top.png`, `captures/conduit-raft-top.png` taken again, and from them `ride/np-hoist-shaft`,
  `np-hoist-mouth`, `np-well-shaft`, `np-well-foot`, `np-well-basin`, `np-well-sluice`, `np-sluice-*`
- `np_layers_temple.py`: the Conduit's old layers are gone from it

## The Island after the second judge

- `src/render/scene/ambient/index.js`: `npIsland`, one import and one entry; new `np-island/` (`take-off`, `wake`,
  `wet-stone`) and `test/unit/render/ambient/np-island.test.js`
- `src/data/backdrops/neak-pean-well.js`: the layer `ride/np-well-arches` in place of `np-well-head` and
  `np-well-head-back`, and the carrier's `sinks`; `opening.curb` is the paving's face
- `src/render/ride/raft-sinks.js` and its test: the raft goes down behind the paving's face, not into it
- `src/data/backdrops/neak-pean-kits.js`: `np-isle` hangs no fringe
- `src/art/painted-themes/neak-pean.js`: `goldLift` is paler (`#ffc86e`); only the island asks for it
- `np_door_light.py`: `VIEW`, each view with its own horizon; `props/doors/neak-pean.png`, `neak-pean-out.png` rebuilt
- `src/data/backdrops/neak-pean-dress-island.js`, `np_temple_isle.py`, `np_temple_life.py`: 23 pieces no road placed are
  gone with their pictures. `is-incense` and `is-coconut` stay for the Pools, `is-finial-tall` for
  `np_zone_causeway_works.py`
- `np_dress_temple.py`: it no longer clears `is-*.png`, which would take the island's own stone and light away
- `np_layers_temple_isle.py`, `np_layers_temple_isle_far.py`: gone, nothing ran them

## The Gallop after the second judge

Each hook asks for the Gallop's own data; without it nothing changes on any other road.

- `src/sim/stage/ambush.js` (`yetToBoard`), `src/sim/brains/enemy/think-enemy.js` (one who is `posed` does not
  think), `src/sim/enemy-animation.js` (`fighter.posed` first), `src/sim/hazards/boat-wreck.js` (a boat's own `hits`)
- `src/render/draw-world.js`: `drawRiders`, the plane `lake`; `draw-fighters.js`, `fighters-on-road.js`: riders are
  drawn with their raft
- `src/render/draw-scene.js`, `scene/zone-scenes.js`, new `scene/layer-depth.js`: a layer with a depth of its own, and
  the far horse among the layers
- `src/render/text/draw-text.js`, `fx/floaters.js`, `hud/combo.js`, `hud/alerts.js`: `rim`, asked for by a mission's
  `wordRim` (`25-neak-pean.js`), so all of Neak Pean has it; `src/art/hud-colors.js`: `wordRim`
- `src/render/scene/ambient/index.js` (`lakeLanes`), `scene/boat-lanes.js`, `scene/flood/flood-sheets.js`
- `src/render/fx/effects.js`: `gear` draws nothing there, it is drawn with the fighters
- `src/sim/fx/loose-gear.js`, new `src/data/gear-pieces.js` (its data, moved out), new
  `test/unit/sim/fx/loose-gear.test.js`: gear comes down on what is under it, not on its bearer's height; wood floats
- `np_water.py`, `np_layers_water.py`, `np_layers_water_gallop.py`, `np_gallop_inks.py` (`PEOPLE`)

## The Causeway after the third judge

- `src/data/backdrops/neak-pean-life-lake.js`: `...CAUSEWAY_LAKE` at the end of the Causeway's `far` life, one import
- `fx/clear-depth-0.png`: written by `np_zone_causeway_depth.py` now; `np_water.py` would write the old one over it
- `np_zone_causeway_kit.py`: `naga()` cut clear of a stray block of the terrace; only the Causeway uses it

## The Four Pools after the third judge

- `src/data/backdrops/neak-pean-hoist.js`: the cradle's `glow` is now `glows` (`air-warm-0`), which is lit once the zone is
  cleared and on the ride, as the halo hung in the pools' open sky; `np-hoist-gantry` shows `dress/pool-gantry`, drawn by
  `np_zone_pools_hoist.py` from `ride/np-hoist-gantry.png`, which must stay as its source
- `src/data/missions/specs/25-neak-pean-tells.js`: `poolSilt` is 44 wide, not 54, as its picture is narrower
- `src/art/clear-water-colors.js`: `jadeLight` is out, only the pools' refill used it

## The Island after the third judge

- `src/data/backdrops/neak-pean-well-head.js`, `neak-pean-well.js`, `src/render/ride/raft-sinks.js` and their tests: the
  drum sinks (`ride/np-well-sinks-*`), then `np-well-face`; `opening` has no `drum`; `sinks.under` in place of `tall`
- `np_rides_drum.py`: only the drum now; `np_zone_island_well.py` makes what lies before the raft
- `src/sim/bosses/maiden-places.js` (`WATERS`), `src/render/fighters/maiden-under-water.js` (`RING`) and
  `maiden-in-water.test.js`: measured again on the far mouths of the new vaults (34 to 83, 114 to 163), drawing only
- `np_door.py`, `np_door_light.py`: `farther`, `LANDING`; `props/doors/neak-pean.png`, `neak-pean-out.png` rebuilt, the
  same numbers
- `np_zone_island_light.py`: `SERPENTS`; `np_zone_island_moss.py`: `WEED`

## Baray's Edge after the third judge

- `src/data/missions/basins.js` (`lookOf`), `basins-layout.js` (its comment), `src/render/scene/clear-water/draw-clear.js`
  (`drawBehind`), `draw-water.test.js`: a basin's look may say `back: false`, and no face of water is drawn behind what
  stands in it. Left out it is true, so every other basin is as it was
- `src/data/missions/specs/25-neak-pean-tells.js`: the cover `jars` shows `ed-hide-jars`
- `src/data/backdrops/neak-pean-decks.js`: `npEdgePerch64` is out, only the Edge used it
- `np_dress_water_props.py`: `hide-jars` and `cold` are out, only the Edge's cover used them; `BAMBOO` and `woven()` for the
  breakable basket. `sprites/lake/np-breakables.png`: frames 4 and 5, the basket, dull straw now, in every zone with one

## The Prow Bearer and the rides after the third judge

Asked for by our own data (`woodBoard`, a move's `splinters` and `mark`; `leaps`, `lands`, `swings`,
`rests`, `gifts` on an exit; `wet`, `sill`, `ticks` on a layer), so nothing else changes.

- `src/sim/enemy-animation.js`, `sim/fighters/state-update.js`, `sim/combat/knock-out.js`, `combat/block-hit.js`,
  `combat/apply-hit.js`, `sim/fx/update-effects.js`, `sim/bosses/move-cues.js`, `render/fighters-on-road.js`,
  `render/fighters/enemy-markers.js`, `windup.js`, `audio/live/live-sounds.js` and its test: one hook each to our own
  `getup-ticks.js`, `board-bearer.js`, `wood-board.js`, `loose-gear.js` (two), `prow-cues.js`, `prow-sounds.js`
- `src/render/fighters/enemy-fighter.js`: the cracks over the board, and `lookOf`, a leaping raider's own sheet
- `src/data/enemies/enemy-sprites.js`: `sheet` moved to `sprite-sheet.js`, our sheets to `neak-pean-sheets.js` (the file was
  over 150 lines); `atlas/index.js`: `boarders` (the board's cracks are rows of `prow.png` now)
- `src/data/missions/mission-enemies.js`: a mission also loads the leaps' sheet
- `src/data/missions/exits.js`: the options a ride may ask for are a list now
- `src/sim/stage/ride.js`: `rideActs`, `stepActs` from new `ride-acts.js` (sack, gifts, swing); `ride-motion.js`: `rests`
- `src/sim/stage/ride-fights.js`, `ride-sack.js`: `lands` and `leaps` on a fight, raiders `from: 'above'`, the deck struck
- `src/render/ride/draw-ride.js`, `riding-carrier.js`, `ride-fight.js`, `ride-lurkers.js`, `ride-sack-art.js`,
  `ride-layout.js`, `ride-art.js`, `shaft.js`, `shaft-windows.js`, `raft-sinks.js`, new `shaft-water.js`
- `src/render/ride/carrier.js`: a glow may have several pictures (`names`)
- `src/data/backdrops/neak-pean-fx.js`: `np-torchlight`
- `np_rides_things.py` (`basin`), `np_rides_joint.py` (`roof_brick`), `np_rides_near.py` (unused imports out)
- `test/integration/dev/tour/ride-preview.test.js`: the fights still due are read off the ride's own progress

## The Conduit after the third judge

- `src/render/scene/clear-water/weirs.js`: `drawFroth`, a fall's foam stands against its wall and lies on water only;
  it holds for every zone with a fall. Test in `weirs.test.js`
- `src/data/backdrops/neak-pean.js`: `floodLooks` has `well`; the list in `clear-art.test.js` too
- `src/data/backdrops/neak-pean-well.js`: the carrier waits as `np-raft-moored`; a layer `STILL_WET` till the tide comes
- `np_rides_craft.py`: `afloat()` and `np-raft-afloat` are gone (the Conduit was its only user)
- `np_rides_silt.py`: more silt on `cz-bell` (0.34 to 0.52), as that picture is lighter now
- `captures/conduit-arrival-top.png` patched at the sump's beam, and from it `ride/np-hoist-shaft`, `np-hoist-mouth`

## The Island after the fourth judge

- `src/data/missions/basins.js`, `basins-layout.js`, `render/scene/clear-water/clear-beds.js`, `draw-clear.js`: a basin
  may be `within` its zone's own water; asked for only by the Island. Tests in `basins.test.js`, `clear-beds.test.js`
- `src/data/pool-fx-sprites.js`: `isleBreach`, `isleDeep`, `isleDusk`; `maidenSocket` out, with its picture, `sockets()` in
  `np_maiden_small.py` and its row in `np_maiden_water.py`; `sprites/fx/README.md`; `boss-art-pixel-art.test.js`
- `src/render/fx/maiden-slabs.js` (`drawSocket`), `maiden-mark.js`; new `maiden-lane.js`
- `src/render/fighters/maiden.js`, `maiden-dance.js`, `maiden-gold-shape.js`, `maiden-under-water.js` (since then part of it is
  `maiden-waters.js`); new `maiden-under-arch.js`, `maiden-wind-up.js`; `sim/bosses/maiden-places.js`: `lakeLine`
- `src/art/fx-colors.js`: `lakeDusk`
- `src/render/ride/raft-sinks.js`: `tips`, `drifts`, laps (new `raft-laps.js`), the zone's decks drawn again before the raft;
  `exits.js` hands it the decks; `backdrops/neak-pean-well.js`: the two numbers
- `np_door.py`, `np_door_trim.py`: `tuft`, `grass`; `props/doors/neak-pean.png` and `neak-pean-out.png` built again
- `np_rides_overflow.py`: its sheet comes from `np_zone_island_sheet.py`; `ride/np-overflow-*` built again
- `data/backdrops/neak-pean-dress-island.js`: `is-edge-left`, `is-edge-right`

## Painted anew, 2026-12-26 — part gallop: who does what

- mine: `np-raft`, the raiders' rafts and wrecks, `np-buffalo-turn`, `np-limb`, `np-boy`, `np-climb`, `np-marigolds`,
  the pale pieces that pass (`dress/pale-*`, the pale lotus and lily pads too), `gallop-{far,trees,mid,near,front}.png`,
  `np-covers`
- water: `np-bow-wave`, `np-stern-foam`, `np-great-spray`, `np-spray-fan`, `np-hoof-*`: file names, cells and anchors stay
  as in `src/data/gallop-water-sprites.js`; the raft's new waterline is row 198 of the road as before, its hull 192 wide
- small: `np-leap-fish`, `np-egrets*`, `np-gift`, the lake's floor (`fx/lake-floor-*`), `np-weed-*`, `np-stems-*`,
  `np-sunk-*`; the raft's lamp `np-raft-lamp` keeps its cell (17 x 30, eight frames)

## Painted anew, 2026-12-26: part rides, who does what

- mine: everything in `assets/backdrops/neak-pean/ride/` but the water (`np-pour`, `np-spatter`, `np-gush*`, `np-surge`,
  `np-overflow`, `np-tide`, `np-column`, `np-hiss`: "water", same names and sizes please) and `np-carp*` ("small");
  `dress/pool-pit`, `dress/pool-gantry`; the raft's chamber in the Conduit (`ride/np-well-foot` is 171 wide now and
  stands from 994, `np-well-basin`, `fx/conduit-well-lip*`)
- `25-neak-pean-conduit-dress.js`, `CONDUIT_WELL_DRESS`: `cz-relief` taken out, as the chamber's painting has its own
  carved panel; the Conduit's builder may drop its picture and script
- a helper others may like: `np_rides_paint.calmed(sheet)` puts the loose grain of a painting together into clusters

## Painted anew, 2026-12-26: part island, who does what

- mine: `island-*.png`, `dress/is-*` but the water, `decks/npIslePedestal*`, `npPoolSlab28`, `sprites/fx/isleBreach`,
  `isleDusk`, the end door (`props/doors/neak-pean*.png`), `sprites/lake/np-fence.png` (new `np_fence.py`), and
  `ride/np-well-curb`, `-face`, `-sinks-*`, which `np_zone_island_well.py` cuts out of the new paving
- water: `dress/is-wake-*` keeps its name, size (84 x 11) and six beats. The Island's gutter is gone: the painted paving has
  no spout, so `dress/is-spout*` and `np_zone_island_spout.py` are not wanted any more and I take them out
- `src/data/doors.js`: only the entry `neakPeanDoor` (width, feet row, opening, steps of the new gate)

## Painted anew, 2026-12-26: part edge, who does what

- mine: the whole dyke as four pictures over the tiles, `dress/ed-dyke-a..d` (wall, stair, culvert, vaults, bank with its root,
  basins; `np_zone_edge_dyke.py`, `_wall`, `_stone`, `_turf`), the kit `np-dyke`, hut, plank ways, jetty, pavilion, gong, covers,
  cooking place, windlass, spirit house, tree, bund, `edge-*.png`, `decks/npEdge*`
- water: `dress/ed-pools-0..7` keeps its name, size (196 x 78, its top left at offset 652, row 122) and eight frames, but is ONLY
  water now: no kerbs, no stone, no reeds, those are painted in `ed-dyke-c` under it. Stone's places in the picture's own
  px: basin one is open from x 8 to 33, water line y 18, its kerb begins at y 26; a hollowed lip at x 29 to 42 sends its water
  down to basin two (x 40 to 70, line y 34, kerb y 41); the second lip at x 67 to 80 sends it to basin three (x 74 to 180, line y 42,
  kerb y 50); the kerb's notch lies at x 133 to 149, its rim at y 53, and a wet run goes down the wall from there to y 76, where
  the lake lies. `ed-weir-0..7` (62 x 48, between the gate's pillars) and `ed-spray-0..7` (70 x 30) stay as they are placed
- small: the lamps `lantern-hung` (culvert, hut) and the jetty's lamp post `lantern-post`; the hen, the egrets, the breakables; the lake's
  bed (second and third strip of `e-beds.png`; I make the ditch, `ed-ditch-*`, from the first); the smoke `ed-smoke-0..7` and `fx/air-smoke-*` from `e-small.png`; the flames of
  the cooking place: I set `ed-cook-fire-0..7` together from the painted tripod and `np-fx-flame`
- done since: the jetty's lamp post is gone, `dress/ed-lamp-post` (mine, painted) stands on the dyke at offset 312; the Edge no longer
  uses `lantern-post` nor `heron`. `lantern-hung` hangs at 176, 820 and 1061. One hen stands at -14, the other at 972 now
- `src/render/draw-world.js`, `src/render/scene/crate.js`: a mission may name a painted crate (`paintedCrate`, a piece of its dressing;
  `25-neak-pean.js` says `ed-crate`); without one the drawn crate stays, so every other mission is as it was. `test/unit/render/scene/crate.test.js`
- `src/data/missions/basins.js`, `basins-layout.js`, `src/render/scene/clear-water/clear-sheets.js` (`seenOf`), `draw-clear.js`: a basin may say
  `hidden`, so many px from its left wall over which no water is drawn; only the first basin of the Edge does (the root lies there).
  Drawing only: the basin's place and level in the fight are untouched
- `src/data/backdrops/neak-pean-kits.js`: `dyke` has `fringe: false`, `depthMax: 0`. `test/unit/data/neak-pean-kits.test.js` and `neak-pean.test.js`
  ask for a fringe picture only of a kit that hangs one, so `fringe-np-drain.png` and `fringe-np-isle.png` may go too (their owners)
- `test/unit/data/neak-pean-dress-water.test.js`: a deck's boards on the walked row are measured, not the whole picture, as a hut's thatch
  hangs out over its porch
- scripts: `np_kit_rubble.py` stays, as the Gallop's `np_kit_edge.py` and `np_kit_rims.py` read it; `np_kit_ashlar.py` has no reader any more and
  can be deleted by the lead

## Painted anew, 2026-12-26: part causeway, who does what

- mine: the kit `np-causeway` (`fill-`, `mat-`, `fringe-` are as wide as the zone now), `cw-*.png`, and of `dress/cw-*`: arches,
  weir and its pier, piers, gate, slab, crane, boat house, poles, lintel, tree, ferry rope, deep, slopes, mound, offering tray,
  shadows, beams, dawn, warm; `decks/cw*`
- the walk that breaks, `sprites/lake/np-planks.png`, is mine too: it is cut from the same painting as `cwWalk48High` and
  `cwWalk32High` on its two sides (`rework/cw-walk.png`), and keeps its size (3 frames of 66 x 87, walk on row 8)
- water: `dress/cw-cascade-0..7` keeps its name, size (128 x 50) and place; the new weir's two mouths lie where the old ones
  did; `dress/cw-ripple-*`, `cw-rise-*`, `cw-glitter-*`
- `np_kits.py`: `causeway` is out of `ZONES`; its four sheets come from `np_kit_causeway.py`
- `np_dress_water.py` and `np_dress_water_decks.py`: they write `np-planks.png` no more (`np_zone_causeway_bamboo.py` does)
- `np_layers_water_cause.py`: only the island the Four Pools' far tower is cut from is left; `cause-far`, `-front`, `-mid`, `-near`,
  `-plate` had no reader and lie in the scratchpad's `unused/causeway/`
- `np_zone_causeway_lamps.py` paints the offering no more (`np_zone_causeway_props.py` does); `np_zone_causeway_works.py` holds only
  the kingfisher and the butterflies; with new lamps `np_zone_causeway_stone.py` and `_glow.py` can go
- `neak-pean-decks.js`: walk rows of `cwLookout48` (44) and `cwFerry32` (11)
- small: `cw-lantern-post`, `cw-lamp-stone`, `cw-lamp-niche`, `cw-boat-lamp` (names, sizes and frames as they are), `cw-roots-a..c`,
  `cw-kingfisher`, `cw-carp`, `cw-silver`, the weed and lotus under the water, the breakables

## Painted anew, 2026-12-26: part pools, who does what

- mine: `pool-*.png` (sky, far, mid, under, bank, air, stand, canopy, front), the kit `np-pools`, `decks/pool*`, and of
  `dress/pool-*`: `pool-stone` (the whole road's stone, offsets -128 to 1152, one picture over the tiles), `pool-fig`, the three far
  walls `pool-wall-full/-dry/-deep`, vault, spouts' plaques, horse, gutter, silt covers, way stone and blocks, shade, sun. Gone:
  the quoins, wedge, undercut, slump, corbel, `pool-ox-wall`, `pool-wall-roots`, `pool-wall-lane`, `pool-floor-*`, `pool-silt-bed`,
  `pool-vault-shade`, `pool-way-root`: all of that is painted in `pool-stone` now
- rides: `pool-stone` runs on under your pit to the offset 1152: lotus kerb of `o-kit.png` (38 high, top on row 120), below it
  the bricks of `o-wall-b.png`. One tone for the material: `brickwork()` and `stonework()` in `np_pools_paint.py`, please use them for
  `o-pit`'s edge too, or the raw red stands out beside mine
- small: `lantern-post-0..7` (offset 384, on my fig's wall): its bare bamboo post is painted, the thing at the right of
  `o-bridge.png` (a sixth of the picture is 31 x 81, the arm to the right); I leave the post and its lantern to you
- water: `pool-stream-*`, `-pour-*`, `-gush-*`, `-spray-*`, `-rings-*`, `-burst-*`, `-puddle-*`, `-weep-*`, `-drip-*`, the weir `pool-weir`; I keep
  their names, sizes and places. The mouths moved a little, see below
- `np_kits.py`: `isle` is out of `ZONES`; the Island's four plain tile sheets come from `np_zone_island_tiles.py`, `np_kit_isle.py`
  is gone (nothing else read it)
- `src/render/fighters/maiden-dance.js`: only the numbers of `FLAME`, now the ember of the lamp that hangs in the gate's door
- `np_zone_island_well.py` lets rides' own drum down (`drum()` of `np_rides_drum.py`, `rework/d-head`), so nothing jumps when it goes
  behind the arches; `ride/np-well-sinks-*` are 160 wide now, to its own right side. `outside()` there has no reader any more,
  rides may drop it with its `CLOSED_*`. Please take the dark red line off the right side of `ride/np-well-drum`: it shows over the paving
- `test/unit/data/neak-pean-well-head.test.js`: the jars must be hidden till the drum's rim is under them, not longer; the
  painted arches' crowns are open over the water, so the jars' feet are seen in them from then on
- fights (whoever tunes the waves), a question from pools: `25-neak-pean-pools.js` calls the third wave at `at(51)` now. Offset 816
  lies between the two piers (768 to 800 and 848 to 880), so the only floor there is the pool's bed, and `limitOf` in
  `data/missions/basins.js` lets the round pool run down to the ankles as soon as two waves are done: the candle boat and the lotus
  lie on the bed. If that is not meant, a place over a pier (`at(53)` to `at(54)`, as your comment says, or `at(48)` to `at(49)`) keeps
  it full. I changed nothing there
- `test/unit/data/neak-pean-dress-temple.test.js`: a piece of dressing may have 48 colours for each 384 px of its width, not
  sixteen: the painters' colours are kept now. No plum and no emerald, as before. `cz-*` in the Conduit are still caught by it
- pools, second round: of `dress/pl-*` only the seventeen the game shows are left, cut anew by `np_zone_pools_garden.py`; the
  others, `hide-punt`, `-silt`, `-stones` and the decks nobody stood on (`npDredge*`, `npBambooBridge*`, `npStoneLintel*`,
  `npCisternWalk*`, `npWellRaft`, `npPoolPedestal32`, `npIsleSlab48`) are out of `neak-pean-dress-pools*.js`,
  `neak-pean-decks-temple.js` and `25-neak-pean-tells.js`. With them went `np_temple_shrine`, `_ox`, `_roots`, `_pools`, `_water`,
  `_works`, `_decks` and `_life`, `np_kit_shade_ferns`, `_kerb` and `np-pools-back`; `np_dress_temple.py` cuts only the Conduit's
  and the Island's pieces now. `np_kit_shade_pools.py` keeps four ramps for the rides
- pools: `neak-pean-air-water.js` has no `spout()` any more (nothing but its test used it, and `pl-spout-*` are gone); the test of
  the spouts' mouths in `neak-pean-dress-temple.test.js` went with it
- conduit, small: `cookpot()` in `np_zone_conduit_props.py` reads its old picture from `paled/cookpot-*.png` now, one line
- small: the breakable jars' new colour (seen at 3:30 and 3:530) is a mauve grey, which no stone or clay here has; `squirrel` in
  `neak-pean-dress-gallop.js` is placed nowhere now, the pools' own is `pool-squirrel`, from the same painting at half its size
- pools: `dress/pool-pier` is gone, `dress/pool-horse` (36 x 60, a post on the kerb) stands for it; the waters start where the new
  mouths are: elephant 173/168, gutter 199/108, horse 728/92, ox 998/167 (`neak-pean-air-pools-water.js`, only the numbers of `WATER`)

## Painted anew, 2026-12-26: part conduit, who does what

- mine: `conduit-*.png`, the kit `np-drain` and `np-drain-back`, `decks/npDrain*`, `dress/cz-*` but the flames; the whole stone of
  the road is one picture over the tiles, `dress/cz-stone` (offsets -48 to 1156)
- `src/data/backdrops/neak-pean-kits.js`: only the kit `drain`: `fringe: false`, as its stone hangs no edge of its own
- `src/data/backdrops/neak-pean-air-conduit*.js`: `CRATE_DAY`, `KNUCKLE` and `TROUGH` are gone, with their pictures
- `test/unit/data/neak-pean-dress-temple.test.js`: the exception for `cd-drip` is out, as nothing hangs by that name
- `np_temple_conduit.py`, `np_temple_hung.py`, `np_temple_life.py`: cut down to what the game still shows; the unused `cd-*` pictures
  lie in the scratchpad's `unused/conduit/`
- water: the pipe's mouth is at the offset 702, the wet knuckle of root under it (painted in `cz-rootwall`) at 692, rows 97 to 112;
  the curtain comes from under the vault's tooth at row 62, no trough. The falls are your `np_water_conduit.py` now
- rides, please: `ride/np-hoist-mouth` (424 wide) now hangs a second roof over the Conduit's own one, from the same painting at another
  size and with black lines, down into the sump's hole of day (offsets 324 to 420). The zone has its vault, `dress/cz-stone`, from the
  offset 95 on. Let the mouth end at the offset 104, and end the shaft in the vault's own uppermost courses:
  `np_zone_conduit_stone.crown(40)` gives them, 40 rows high over the screen's top, ragged where the painting's roof ends, first
  column the offset -48 (your wall's column 224)
- rides: `fx/conduit-well-lip` stands before my floor with a straight left edge from the row 172 down: end its outer side in whole
  stones, or let `cz-stone` show there and drop it. The band over the throat at the raft's place (rows 0 to 30) ends on a ruler line
  too. `np_zone_conduit_well.py` and `_brick.py` had no reader any more and lie in
  the scratchpad's `unused/conduit/scripts/`; nor has `np_rides_hole.py`, the last to read `captures/`
- small: the torches (`cz-torch` 16 x 30, `cz-torch-face` 13 x 27), `cz-cookpot` 25 x 30, `cz-lamp` 17 x 18, `cz-mallet` 12 x 29 and the roots
  `cd-roots-40`, `-64` keep their names, sizes and places; `_flames`, `_props` and `np_temple_hung.py` draw them till your pictures come

## Painted anew, 2026-12-26: part gallop, what I touched outside my own files

- `src/data/boats.js`: `breakOf(boat)`, the picture of a boat whose back is broken (a kind may have `breaks`, ticks); a boat's kind may
  have `density`, its sheet px to one of the road's (1 when it is left out, so every older boat is drawn as before)
- `src/render/scene/boats.js`, `src/render/scene/boat-water.js`: draw by that `density`, and a breaking boat by `breakOf`
- `src/data/gallop-boarding.js` (mine): the prow raider rows with frames 5 to 8 of his new `attack` and crouches in `hop` 1. Part
  prow: if that strip's order changes again, `RIDING.prow`, `STROKES.prow` and `CROUCH.prow` go with it
- `src/sim/gallop/limb.js`, `LIMB.stern`: the drowned tree's twigs spare who stands behind the jars, so nobody is swept into the lake
- `test/integration/sim/neak-pean-gallop-fight.test.js`: crowded pairs are compared with all pairs without a division, as a run may
  have none
- sizes that changed: `np-boy` 72 x 96, `np-limb` 364 x 230 (one frame), `np-climb` 5 x 124 x 132 (new), `np-buffalo-turn` 4 frames,
  `np-marigolds` 8 x 9 x 9, `np-covers` 2 x 264 x 176, `np-sandbar` 415 x 114, all rafts at density 2, `dress/pale-canoe` 247 x 62,
  `pale-broken-walk` 157 x 48, `pale-stake-row` 59 x 19
- small: I cut `np-gift` too (`np_gallop_flowers.py`), as its flowers are the garland's; same cells. `np-raft-lamp` is yours
- scripts others run as well: `np_gallop_small.py` (buffalo, beads and basket are out), `np_gallop_extra.py` (canoe, stage and seated boy
  are out), `np_gallop_quiet.py` (fewer names; its sources lie in `concepts/stages/neak-pean/paled/`, out of the game),
  `np_gallop_inks.py` (`BUFFALO`, `PEOPLE` are out), `np_gallop_lake.py` (the lake is cut from `np-water-plane-b`; `calm_plate`, `lanes`
  and `back` keep their names for `np_layers_water.py` and `np_water.py`, a lane's strip is 590 wide)
- causeway: the island's last size in my zone (`gallop-isle2`) stands 24 px further left than your `isle-a` now, as it grows where it
  stands; the landing's tree hides the whole of it while the scenes change, so nothing is asked of you
- gone: `np_gallop_turn.py`, `np_layers_water_spit.py`, `np_gallop_mid_more.py`; pictures `dress/pale-lotus-deep-*`,
  `pale-dugout-pole`, `tree-island`, `stranded-stage-*`, `dead-post-tall`

## Painted anew, 2026-12-26: part island, changed in others' files

- `src/sim/bosses/maiden-places.js`: only the numbers of `WATERS` (27 to 85, 107 to 165), the mouths of the painted arches; only drawing
  reads them. `src/render/fighters/maiden-waters.js`: only the numbers of `RING`. `test/unit/render/fighters/maiden-in-water.test.js`: the
  piers and one column measured again; all of it passes
- `src/data/backdrops/neak-pean-drowned.js`: the Island's two shoals keep inside the new arches
- `np_maiden_fx.py`: `plain_slab()` is out; `decks/npPoolSlab28` is a painted pedestal from `np_zone_island_pedestals.py`
- `np_dress_water_props.py`: the sheet `fence` is out; `sprites/lake/np-fence.png` comes from `np_fence.py`
- `np_zone_island_roots.py` keeps only `painted()`, which `np_rides_roots.py` draws the rides' roots with: rides may cut theirs from
  `rework/d-roots` or `il-tree` and drop both
- gone, with no reader left: `np_zone_island_arches`, `_carving`, `_clouds`, `_joins`, `_kerb`, `_masonry`, `_moss`, `_panels`, `_paving`, `_quoins`,
  `_spout`, `np_door_light`, `np_door_trim`, `np_kit_isle`, `np_kit_kerb`; they lie in the scratchpad's `unused/island-paint/`
- READMEs of `sprites/fx` (`isleBreach`, `isleDusk`), `sprites/lake` (`np-fence`) and `sprites/props` (the gate's row)

## Painted anew, 2026-12-26: part Sovanmacha, what I touched outside her own files

How her sheet is made, its frames and where her hand and her fin are: `made-boss.md`.

- `tools/sheet_packing.py`, `tools/pack_enemy_sheets.py`: a sheet that says `bands` is cut across into bands; one without packs pixel for
  pixel as before. `test/support/packed-sheets.js`, new `src/data/enemies/atlas/numbers-of.js`; `atlas/maiden-more.js` is gone
- `src/render/fighters/enemy-sprites.js`, `src/render/fighters/tint.js`, `test/unit/render/fighters/enemy-sprites.test.js`: a frame of many pieces is drawn and tinted
  piece by piece
- `src/render/fighters/enemy-fighter.js`: the call of `drawMaidenBody` lost an argument
- `src/data/enemies/boss-bodies.js` (`maiden`): head, `hurtShape` and the reach of her slap by the painted body
- `src/sim/combat/hit-feedback.js` (`numberLook`): numbers on who fights from the pools come up beside her crown, not on her face; for
  everyone else as before
- `src/data/pool-fx-sprites.js`: `isleDeep` (90 x 73, 4 frames), new `maidenTurn` (98 x 103, 3 frames)
- her water, logic only, no picture and no number of its harm: `src/sim/hazards/maiden-balls.js` (leaves from `maidenPoint(boss, 'ball')`),
  `maiden-wave.js` (starts at `MAIDEN_POINTS.fin`), `maiden-carp.js`, `maiden-carp-way.js`, `maiden-slab-back.js`, `maiden-slab.js` (no
  `.at()` and `.findLast()`, for old phones), `src/render/fx/maiden-hazards.js` (the clip lies on whole pixels)
- `src/data/enemies/moves/maiden-kerb.js`: the box of `tailSlap` is `[11, -14, 40, 14]`, was 56 wide: it reached further than the fin.
  **Whoever holds her numbers: look at it once**, and at `LEAP.over` in `maiden-shows.js`, 60 in place of 68
- tests: `maiden-rests` out of `maiden-beats`, `maiden-slabs` out of `maiden-hazards`; `maiden-tucked` is gone, as it held the split at her
  hips; new `maiden-breath`. In `maiden-in-water` and `maiden-under-arch` only what she is drawn as changed
- gone: `np_maiden_{bend,dive,figure,fin,head,hips,keys,light,master,parts,poses,rig,scales,tails,turn}.py`, `np_zone_island_deep.py`,
  `src/sim/bosses/maiden-hips.js`; the five `chatgpt/mermaid-*.png`. Scripts and pictures lie in the scratchpad's `unused/maiden-doll/`
- small, for the island: a standing lotus leaf (about x 218 from the left wall) stands before her tail at her place in the open pool.
  It hides her well, but keep it from growing higher than her hips

## Played and mended, 2026-12-26: part fights

Each line leaves every other road as it was: what is new is only read where a file of ours asks for it.

- `src/sim/fighters/terrain-motion.js` (Phnom Da's too): `wadesIn` asks `stepsOffRoof` (new `src/sim/gallop/thatch.js`) last, so whoever
  walks off a roof marked `open` steps down onto the deck under it
- `src/sim/hazards/boats.js`: a boat kind's roof may have a fourth entry, an object spread onto the roof (`{ open: true }`, only `npRaft`)
- `src/sim/hazards/drown.js` (Phnom Da's too): `climbOut` takes `costs`, `MOAT.heroDamage` when it is left out; `basin-shore.js`,
  `src/data/missions/basins.js`: a basin may say what a fall into it `costs` (only the Island's pool, 5)
- `src/sim/hazards/flood.js` (Phnom Da's too, fault 1): a raider struck while he swims in no longer swims, and drowns like any other
- `src/sim/bosses/guard-counter.js` (fault 2): only a `guard` with `glintAt` sends a blow back, as the ox boss's does
- `test/unit/data/missions.test.js`: the list of Neak Pean's ambushes, with the two lone raiders
- `test/unit/data/tile-road-rules.test.js`: `levelRunAround` counts its last column too: a terrace of 7 blocks is 112 px, not 111
- whoever moves a wave of ours: its place says where the flood keeps the floor dry. The Causeway's second wave comes over the sunken
  steps, so the zone names its `floors`; without them the water lay 8 px lower till that wave was beaten
- the recorded runs of the road (`test/regression/fixtures/scenario-neakPean*.json`) change with all this: the last step, for the lead

## Painted anew, 2026-12-26: part prow, what I touched outside his own files

How his sheet is made and what is still open: `made-prow.md`.

- `src/sim/enemy-animation.js`: a raider's type may name a `look`; its sheet then plays that look's strips (`looks` in
  `neak-pean-sheets.js`). `reel` holds two frames for 22 ticks. A sheet without `looks` plays as before
- `src/sim/combat/knock-out.js`: who is knocked out lets go of what his type `drops`; before, it asked for the bow board
- `src/sim/combat/wood-board.js`: the sixth light blow breaks the board for good (`bereft`), and the last BLOCK goes as "guard break!"
  comes, as they lay over each other
- `src/data/enemies/neak-pean-sheets.js` (`prowSheet`), `src/data/gear-pieces.js`, `src/sim/fx/loose-gear.js`, `src/sim/shield-frames.js`
- `src/data/gallop-boarding.js` is untouched: his `attack` and `hop` keep the order it counts on. Seen in the game, he rows and boards
- `assets/sprites/enemies/README.md`: his section; `chatgpt/README.md`: the `raider-*` strips are out
- recorded runs: `neakPean` and `neakPeanCoop` were off before and change with him too. Left for whoever records them at the end
- gone: `np_prow_{falls,frames,inks,limp,made,marks,rig,scarf,shots,tables,tidy,turns}.py`; the three `chatgpt/raider-*.png` lie in the
  scratchpad's `unused/`

## Painted anew, 2026-12-26: part water, what I touched outside my own files

Which painting each strip comes from, and which orders are open: "Painted anew" in `made-water.md`. Before and after: `painted-water.jpg`.

Data and drawing of the game. Boxes, tells and ticks of her water are as they were:

- `src/data/pool-fx-sprites.js`: the frames and anchors of her water strips, and `maidenBurst`, `maidenSmack`; `src/data/fx-sprites.js`:
  only `jadeSplash` (124 x 80); `src/data/clear-water-sprites.js`: `npWake`, `npSpray`
- `src/data/gallop-water-sprites.js`, `src/data/gallop-scenery.js`, `src/render/scene/gallop/prints.js`: the raft's water
- `src/render/fx/maiden-hazards.js`, `src/sim/hazards/maiden-balls.js`: which strip is played. The mermaid's artist edits them too
- `src/data/backdrops/neak-pean-air-water.js`: `fall`, `gush`, `onBeat` are gone, a leaper's splash lies 7 px up;
  `neak-pean-air-pools-water.js`, `neak-pean-fx.js`: the names that went with them
- `specs/25-neak-pean-conduit.js`: a comment. The curtain's beat is still the wind's; `neak-pean-air.test.js` holds the two together
- `test/regression/bugs/boss-art-pixel-art.test.js`: `maidenBurst` and `maidenSmack` are checked too

Scripts of others:

- `np_rides.py`: parts `flood` (`np_water_rides`) and `overflow` (`np_water_overflow`); `np_rides_water.py`, `np_rides_sluice.py`,
  `np_rides_drum.py`: their water is out, the gate takes `mouth()` from `np_water_rides`. `np_rides_water.py` puts painted crowns to the
  carp (`np-carp`) as well, but **that picture was not built again**: `np_rides.py water` also writes the flame, which others own
- `np_zone_conduit.py`, `np_zone_conduit_light.py`, `np_zone_edge.py`: call the painted falls, draw none
- `np_water_edge.py` reads the dyke (`ed-dyke-c`, `-d`): whoever paints it again runs `np_zone_edge.py` for the falls too
- `np_air_water.py` draws only the ring; `np_maiden_fx.py` no puddle; `np_water_marks.py` no weirs, splashes or waves
- gone: `np_zone_edge_{weir,pools,pool_falls,pool_inks}.py`, `np_zone_conduit_{curtain,falls,fx,strands}.py`,
  `np_zone_causeway_fall.py`, `np_rides_{overflow,surge}.py`, `np_zone_island_{sheet,wake}.py`, `np_gallop_spray.py`,
  `np_maiden_{column,jet,smack,small,splash,swell,water,wave}.py`; 59 pictures `fx/air-{curtain,fall,foam,gush,lip,spurt}*`. They
  lie in the scratchpad's `unused/water-scripts/`, `unused/fx-water/` and `unused/lake-water/`, all but `np_gallop_spray.py`

Seen, and somebody else's:

- **pools**: while the emptied pool fills, its water ends in a straight upright edge just before the silt heap on the right. The heap's
  new outline and the span the water may fill no longer meet
- **mermaid**: `poolSplash` is asked for at scales 1.4, 0.8 and 0.6 (`maiden-stones.js`, `maiden-slab-back.js`, `maiden-swim.js`). Two
  pixels of a strip are one of the world, so 1.5, 1 and 0.5 keep the painter's pixels whole

## Painted anew, 2026-12-26: part rides, what I touched outside my own files

What each picture is cut from: `made-rides.md`.

- the roof the hoist breaks through is the Conduit's own now: the shaft's last 40 rows are `np_zone_conduit_stone.crown()`, and
  `ride/np-hoist-mouth` hangs only over the cradle's hole and 37 px at the hole of day. **Conduit: after a change of the vault run
  `np_rides.py hoist` again**
- `fx/conduit-well-lip` ends its left side in whole stones; the lintel over the raft's chamber has a broken underside, no ruler line
- `ride/np-well-drum`: the dark red line is gone; `outside()` in `np_rides_drum.py` too
- `src/render/ride/shaft-water.js` (only Neak Pean's layers are `wet`): a fall's picture goes on under itself down to the water, and
  `bursts` lets a fall break loose at a tick; `reach` is out. `src/render/ride/shaft-surge.js` (only Neak Pean's): in a full basin the
  flood begins under the white of its front
- `src/render/ride/ride-sack-art.js`: the bucket whole on its rope, then without rope, then without sling
- `25-neak-pean-exits.js`: only the dressing (`np-hoist-mouth`, `np-well-lap`), nothing of the rides' ticks, ways or fights
- water: `flame` and `glint` are out of `np_rides_water.py`, the glow out of `np_rides_sluice.py` (now in `np_rides_light.py`);
  `np-overflow-*` must go on covering the columns 0 to 168 as the drum is let down
- tests: `neak-pean-ride-walls`, `ride-sack-art`, `shaft-water` follow the new pictures
- gone, in the scratchpad's `unused/rides-scripts/` and `unused/ride/`: `np_rides_{bed,cut,hole,joint,lotus,raft_light,roof,roots,silt,things}`,
  `np-glint-*`, `np-hoist-bed-4`, `np-hoist-gantry`, `np-well-noon`
- island: nothing reads `np_zone_island_roots.py` any more

## Painted anew, 2026-12-26: part small, shared files touched

- `render/scene/clear-water/lake-bed.js`: `WEED_ROOM`, the floor's painting stands 25 rows over its bed's row;
  `fx/lake-floor-*` is 512 x 51 (was 36), `test/support/clear-art.js` says so, `neak-pean-drowned.js` comment
- `neak-pean-dress-lamps.js`: `lantern-post` lit at [20, 18]; `neak-pean-sprites.js` header; `sprites/lake/README.md`
- causeway's: `np_zone_causeway_water_life.py` (carp and fry cut from the painting, ripple kept)
- gallop's: `np_gallop_small.py` (egrets and flock out, now `np_small_egrets.py`), `np_gallop_swimmers.py` (drawn carp,
  broken water and leap fish out; `gold()` kept)
- conduit's: `np_zone_conduit.py`, `_props.py` (torch and lamp out; the maul a step less orange), `_flames.py` (torch out),
  `np_temple_conduit.py` (no hung pieces)
- water's: `np_water.py` (no floor part), `np_water_sunk.py` (bubbles only), `np_dress_water*.py` (drawn hen, dragonfly,
  post, rack, lotus and moss out)
- sizes that changed: roots and vines, deep lotus, weed, sunk things, `hen` 13 x 13, `cw-kingfisher` 16 x 15,
  `cw-lamp-niche` 16 x 23, `cz-torch-face` 16 x 27 (was 13 wide), `air-monitor` 27 wide (was 21)
- conduit: `cz-torch` and `cz-torch-face` are niche lamps now, not torches (same names and places)

## Round 5, 2026-12-26: part causeway, shared files touched

- `src/data/backdrops/neak-pean-life-lake.js`: only `CAUSEWAY_LIFE` (no `shimmerRows`, a short `sunRoad`, the egret's spot is
  `CAUSEWAY_PERCH`); `EDGE_LIFE` and `GALLOP_LIFE` as they were. `test/unit/data/neak-pean-life.test.js` has a test for the spot
- `src/data/neak-pean-sprites.js` with `sprites/lake/np-planks.png`: a frame is 80 wide, its anchor at 40 (was 66, 33)
- `np_zone_causeway_kit.py` is gone (its ramps were used no more; `np_zone_causeway_layers.py` cuts the dead trees itself)
- names no zone lists any more: `cw-roots-*`, `cw-sprout`, `cw-blades`, `cw-lantern-post`, `cw-lamp-stone`, `cw-lamp-niche`,
  `cw-warm-*`, `cw-block`, `cw-beam-weir`, `cw-beam-quay`, `cw-butterfly`, `cw-sledge`, `cw-glitter-*`, `cw-teal-*`, `strider`; their pictures wait
  for the helper at the end. `np_small_lamps.py` still makes the three lamps

## Round 5, the Conduit

- `scripts/np_water_conduit.py`: only the runnel is left in it; the Conduit's falls are `np_zone_conduit_{falls,threads,lip}.py`
- gone (nothing imported them): `np_zone_conduit_{light,mist,props,shade}.py`; `np_temple_conduit.py` (`cd-mallet`) and the plain
  `cd-roots-*` of `np_small_plants.py` are read by `np_zone_conduit_things.py` (`cz-roots-*`) or by nothing
- `test/unit/data/neak-pean-dress-temple.test.js`: at least forty pieces of dressing, was sixty (round 5 takes one small thing in three away)
- `chatgpt/rework/request-7-conduit.md`: numbers 17 to 19 say what they are still wanted for
- unused now, for the last clearing: `fx/conduit-{day,mist-*,shade,gutter,thread-*,warm-cook-*}`, `dress/cz-{cookpot-*,gecko,mallet,frieze,drum,jar}`,
  `dress/cd-mallet`, `pl-{bowl,basket-silt,mushrooms,broadleaf,windlass}` if no other zone has them. `dress/cd-roots-*` must stay: `cz-roots-*` are cut from them

## Round 5, 26 December: part island, what I touched outside my own files

- `src/data/backdrops/neak-pean-life.js`, `-life-temple.js`: `ISLAND_LIFE` is out (petals and the carp that leapt through the mermaid);
  its test in `neak-pean-life.test.js` too
- `src/render/scene/ambient/np-island/`: new part `footings.js`; it reads `maidenSlab` shots with `comes` and the platforms right of the
  paving, and changes nothing in the sim. Boss: the two stones' places and row are still yours (`maiden-slab-back.js`)
- `np_door.py`, `doors/neak-pean.png` and `-out`: same size, same opening, same steps; the doorway is painted now, no longer clear
- `sprites/fx/isleBreach.png`: same frames; the corner that is gone shows the new lake. After a change of `island-far`,
  `island-temple`, `is-shore` or `is-mirror` run `np_zone_island_breach.py` again
- `ride/np-well-{curb,face,sinks-*}`: built again from the new paving, columns 0 to 160 hold the same stones in a greyer tone
- water: my `is-pads` lays the far lake's rows over the first rows of `island-flood-back` between columns 198 and 264
- no longer asked for by anything: `dress/is-swell-*`, `is-beams-*`, `island-*` pads; `sprites/fx/isleDusk.png` since the dance changed

## Round 5, 2026-12-26: part edge, shared files touched

- `np_water_edge.py`: `BASINS` begins at the second basin and the first trickle is out, as the tree's bank now stands there; weir, spray
  and pools go through `settled()` of `np_zone_edge_tone.py`, a step darker; the pools' top line is broken
- `np_small_breakables.py`, `sprites/lake/np-breakables.png` (the whole mission's): the clay jar is cut from `e-things.png` like its shards,
  the fish basket is old straw instead of gold, the second jar ash instead of celadon. Same eight frames in the same order
- `neak-pean-decks.js`: `npEdgeSluice128` (was `npEdgeSluice96`) walked on row 10; bridge and stilt walk on row 0
- `specs/25-neak-pean-edge.js`: the ground from 500 to 692 is one level of 64, one hollow under the tree, two basins fewer lines; the dugout
  and the second wave stand 24 further on. **`test/regression/fixtures/scenario-neakPean*.json` have to be recorded again**

## Round 5, the Four Pools

- rides': `np_rides_craft.py`, the timber's tone is `DRY, STRENGTH` (dry grey-brown) in place of `HONEY`; `ride/np-cradle-*`, `ride/np-rope`
  and `dress/pool-gantry` made again with `np_rides.py craft`, shapes as before
- `specs/25-neak-pean-tells.js`: `poolSilt` 44 x 38 (was 40 high), `poolLow` 44 x 36 (was 54 wide)
- `src/render/scene/ambient/np-refill.js` (only the pools' refill): the gush is four painted beats, `spoutFrame(age, share)`; its test follows
- `src/data/backdrops/neak-pean-life-temple.js`: only `POOLS_LIFE`, its boxes follow the new pictures and the candle boat's shine is out
- `np_pools_paint.py`: `settled()` and `MIDDLE`, new; nothing else changed
- `np_water_pools.py`: `pool-stream`, `pool-gush` and `pool-gush-lip-*` are out; `np_zone_pools_spouts.py` makes what took their place
- names the pools list no more: `pl-{baskets-silt,bowl,mushrooms,broadleaf,windlass}`; `pl-moss-long` stays for the Conduit
- pictures gone to the scratchpad's `unused/pools-round5/`: those, `pool-far`, `decks/poolShelter`, `pool-{gush*,stream,gutter,way-stone}`,
  `pool-{candle-boat,puddle,fish-jade,fish-deep}-*`

## Round 5, 2026-12-26: the Gallop, shared files touched

- `src/data/backdrops/neak-pean-life-lake.js`: only `GALLOP_LIFE`'s `sunRoad` (narrower, fewer, fainter)
- `src/render/draw-world.js`: the Gallop's front plane is given the backdrop too, for its front plants
- `src/data/lake-washes.js`: `jade` has no `wake` and no `spray` any more; the Gallop's own `raiders-wash.js` draws both
- `src/render/scene/boats.js`: a raiders' boat of a kind with `astern` (only `npLogRaft` and its break and wreck) is cut off at its own
  waterline, as `wash.opaque` does; every other boat is drawn as before
- `scripts/np_layers_water.py`: the Gallop's sky and shore come from `np_gallop_sky.py`; `scripts/np_layers_water_sky.py`: its Gallop functions and
  the unused `glare` are gone, the Edge's and the Causeway's are as they were
- `test/unit/render/scene/boats.test.js`: one test for the far raft's waterline
- the Gallop's zone wears the tiles `np-dyke`; no zone wears `np-edge` now (`kit-`, `mat-`, `fill-`, `fringe-np-edge` and its line in `neak-pean-kits.js`
  may go, but not `np-edge-back`)
- unused now, for the last clearing: `sprites/lake/np-wake.png`, `np-spray.png` and `npWake`, `npSpray` in `clear-water-sprites.js`;
  `dress/pale-{dead-tree-tall,dead-tree-small,dead-trees-thin,dead-stump,dead-posts,driftwood,sunk-*,reeds-*,drowned-trunk,stake-row}`;
  `gallop-front.png`; the folder `concepts/stages/neak-pean/paled/`; `np_gallop_quiet.py` is in the scratchpad's `unused/gallop-scripts/`

## Round 5, 2026-12-26: Sovanmacha, shared files touched

- `src/sim/combat/hit-damage.js`: `isShed` and a share of a blow for a type with `shedsBlows` (only hers); every other type as before
- `src/sim/combat/hit-reaction.js`: `absorbsHit` weighs a shed blow by what was struck; for every other type the number is the same
- `src/sim/combat/apply-hit.js`: what a blow is heard and seen to meet went to the new `hit-answer.js` (the file was at 150 lines)
- `src/data/pool-fx-sprites.js`: new `maidenTell`, `maidenShed`, `maidenTurn`, others of hers measured again; `maidenAim`, `maidenGlint`, `maidenScale`
  and `isleDusk` are out
- `src/render/scene/clear-water/shoals.js`: a shoal makes way for a fighter with a `pool` (only her) as it does for a wading hero
- `test/unit/data/missions.test.js`: one who lives in pools needs strips of her own and no `walk` or `ko` (it failed before too)
- `test/unit/data/moves.test.js`: her moves in their order; `test/regression/bugs/boss-art-pixel-art.test.js`: her new strips
- `test/regression/fixtures/scenario-sovanmacha.json`: recorded anew. `scenario-pheh.json` and `scenario-neakPean*.json` are the lead's, last
- the sheet `maiden` was packed again: 228,415 bytes (was 228,566), so the enemies' sheets did not grow
- pictures gone to the scratchpad's `unused/boss-round5/`: `sprites/fx/{maidenAim,maidenGlint,maidenScale}.png`; `np_maiden_fx.py` is gone, and the README of
  `sprites/fx` tells of the new strips. Asked for by nothing any more, still there: `sprites/fx/isleDusk.png` and `scripts/np_zone_island_dusk.py`
- `test/unit/data/lake-washes.test.js` fails since `jade` lost its `wake` and `spray` (the Gallop's change)

## Round 5, 2026-12-26: the rides, shared files touched

- `src/data/missions/exits.js`: two new options of an exit, `guards` and `liftsOff`; `src/sim/stage/ride-acts.js` hands `guards` on.
  Only the hoist's exit (`specs/25-neak-pean-exits.js`) asks for them, so every other ride runs tick for tick as before
- `src/sim/stage/zones.js`: `updateZones` calls `stepLiftOff(game)` first; it does nothing without `liftsOff`
- `src/sim/combat/block-hit.js`: `sayGuard` in front of `sayBlock`; away from a deck with `guards` it is `sayBlock` as it was
- `src/render/ride/exits.js`: a carrier with `flickers` and one that is wound up; `src/render/ride/shaft-surge.js`: the flood's deep
  water spreads softly from the gush and over the full basin's wall, no upright edge
- water: `np_water_rides.py`, the surface and tide are darker with a broken line of foam, `np-pour` and `np-spatter` are toned by `IN_SHADE`;
  `np_rides_water.py` keeps `BODY` and `DEEP`, as `np_zone_conduit_water.py` reads them
- `chatgpt/rework/request-6-pools.md` no 19 is cancelled, `request-7-conduit.md` no 18 points to `wanted/rides-fires.md`

## Round 5, 2026-12-26: water, shared files touched

- `src/render/ride/raft-laps.js`: the laps take their colours from `src/art/clear-water-colors.js` and are few; only the raft's landing at the
  Island uses it. `test/unit/render/ride/raft-sinks.test.js`: its lap test says so
- `src/data/clear-water-sprites.js`: `npFish` is 60 x 56 at two pixels to one, cut from the painted carp; only a lake with `wash: 'jade'` shows it, and
  where and when it leaps is as before
- `src/data/backdrops/neak-pean-air-pools-water.js`: the weir at the way in hangs in `dress/pool-trickle-0..7`; `pour` has no other pictures any more
- `src/data/backdrops/neak-pean-air-edge-water.js`: one twinkle, in the culvert's mouth; the second lay on the dark pier
- `scripts/np_zone_conduit_falls.py`: the curtain strikes the step beside the higher block (`FEET`) and its foam is dimmer (`IN_DRAIN`);
  `scripts/np_zone_conduit_raft.py`: the stones beside the bay sink into the water; `scripts/np_small_bed.py`: `dry_tops`, what stands out of the water is dull
- `scripts/np_water_bodies.py`: new `hanging`, `trickles`, `jade`, `crowned`; `paler` lifts the deepest inks, so every foot made with it is calmer
- pictures gone to the scratchpad's `unused/water/`: `dress/pool-sheet.png`, `dress/pool-sheet-foam-0..3.png`

## Round 5, 2026-12-26: the raiders, shared files touched

Everything here asks the mission first (`crew`, `shotLook`, `knifeLook`, `reedLook` in `specs/25-neak-pean.js`, `keepsIn` on a zone, `alone` and
`braces` on a wave). A road without these plays as before: all other recorded runs in `test/regression` still replay tick for tick.

- `src/data/missions/layout.js`: a zone keeps `keepsIn`
- `src/data/fx-sprites.js`: takes in `fx-sprites-road-shots.js` (`pkPot`, `pkFlame`, `pkEmber`, `npKnife`, `npReed`)
- `src/sim/hazards/enemy-shots.js`, `projectiles.js`: a pot, its fire and a thrown knife carry the road's `look`
- `src/render/fx/enemy-shots.js`, `hazards.js`, `draw-world.js`: what has a `look` is drawn from a painting; the fire is handed the floor under it
  (`shot-surface.js`, `floor-levels.js`, `patch-fire.js`)
- `src/sim/hazards/lurkers.js` (Phnom Da's): what lies in the water is put there by the new `go-under.js`, with the road's reed and which of the two it is
- `src/render/fx/lurkers.js` (Phnom Da's): a reed with a `look` is drawn in it; without one it is `reedTell` as before. `reedTell.png` is untouched
- `src/sim/hazards/flood.js`: a diver swept off his feet goes under (`dive-again.js`)
- `src/sim/fighters/arena-bounds.js`: `keptIn`; a raider who was once inside it stays inside, thrown or not (`keptFrom`)
- `src/sim/stage/zones.js`: a wave met `alone` waits for a clear field, before and after it; `braces` goes to its raider
- `src/sim/stage/spawn-enemy.js`, `ride-fights.js`, `src/sim/enemy-animation.js`: each raider of a crew starts his idle and walk a frame later (`phase`)
- `src/sim/brains/enemy/think-enemy.js`: asks `braced`, `last-one`, `come-down`, `come-in`, `twins` and `face-stop`, one file each beside it
- `src/sim/combat/block-hit.js`: on a road with a crew BLOCK is said once at a time, over the head
- `test/unit/data/missions.test.js`: the ambushes of this road as they are now; `moves.test.js`: seven moves for the Prow Bearer, as his type has
- `assets/sprites/fx/README.md`: rows for the five pictures
- `test/regression/fixtures/scenario-neakPean*.json`, `scenario-pheh.json` (it walks on into this road) and `scenario-sovanmacha.json` (only its pictures)
  are the lead's to record, last of all

## Round 5, 2026-12-26: the unused pictures cleared, shared files touched

Nothing a player sees was meant to change. Everything taken out is in the scratchpad's `unused/tidy/` (`pictures/`, `scripts/`, `code/`,
`paled/`; `code-before/` and `scripts-before/` hold the files as they were).

- 589 pictures: unplaced decks, dressing, air effects, ride pieces, the `np-edge` kit, the drain and isle fringes, `sprites/fx/isleDusk.png`,
  `sprites/lake/np-flock.png`, and the folder `paled/`
- `src/data/backdrops/neak-pean-{decks,dress,dress-causeway,dress-gallop,dress-edge,dress-sunk,dress-conduit,dress-island,fx,air-birds,air-far,
air-life,air-lamps,air-kit,air-small,kits}.js`: the entries out; `dress-lamps` is gone
- `specs/25-neak-pean-tells.js`: covers nobody placed are out. `src/data/gallop-sprites.js`: `npFlock` is out
- `src/render/tiles/tile-live.js` calls `glowAsItPlays` no more; `np-lamp-glow.js` and its test are gone (only the unplaced lamps used them)
- tests: `neak-pean.test.js` names the twelve dress pictures only a cutter reads; `dress-water`, `dress-temple`, `kits` lose what went
- READMEs of `sprites/fx` and `sprites/lake`: the two rows
- scripts: 33 gone (nothing imported them, or they wrote only unused pictures; `np_zone_conduit_day.py` too, so a painted `d-light` needs
  new code for `fx/conduit-day`), and the writing code of unused pictures is out of the others. `np_dress_water.py` is one short file now
- kept though not drawn: `np-edge-back`, `sprites/lake/np-fence.png` (this road has no fences) and the twelve dress pictures
- `round5/in-use.md` is the pixel artists' work list

## Round 5, 2026-12-26: the Edge and the Gallop polished by hand

- new: `scripts/np_planes.py` (`calmed`, `firmed_up`), `scripts/np_zone_edge_firm.py` (each stone of the dyke in a few tones)
- `scripts/np_zone_edge_{dyke,sluice,bank}.py`, `np_gallop_{canoe,covers,limb,lotus,perches,passing,kerb}.py`: colours made firm as the last step.
  `np_zone_edge_dyke.py` leaves world x 695 to 836 as painted (`ORDERED`) until `edge-tree-pools` comes; take that out then
- `assets/sprites/lake/np-breakables.png` (the whole mission's), `np-covers.png`, `np-limb.png`, `edge-grove.png`: same size and frames
- each picture by name: `round5/polish-edge.md`

## Round 5, 2026-12-26: the Four Pools, the Conduit and both rides polished by hand

- new: `scripts/np_touch_source.py`: a repair on a cut-out before it is toned into many pictures, kept in `touch/sources/` (`raft`, `gate`);
  `np_rides_raft.py` and `np_rides_well.py` ask it
- `scripts/np_zone_pools_{stones,stand,heads,lotus}.py`, `np_zone_conduit_{things,carved,wood,roothall}.py`, `np_small_conduit.py`,
  `np_rides_{craft,raft,well}.py`: colours made firm as the last step. `np_zone_pools_stones.one_stone` turns lichen specks into the stone's own tone
- no shared kit, sheet or list of the game was touched, and no code of the game; every picture keeps its size, place and frames
- each picture by name: `round5/polish-temple.md`

## Round 5, 2026-12-26: the Prow Bearer and the people of the lake polished by hand

- new: `scripts/np_prow_inks.py`: his thirty colours, fixed, so the hand repairs still fit when a pose is painted again; `np_prow.py` uses it
- `scripts/np_gallop_{people,rafts,flowers}.py` and the lamp of `np_gallop_small.py`: colours made firm as the last step;
  `np_gallop_people.in_indigo` leaves the rower's skin alone; `np_gallop_flowers.py` takes some fire out of the petals
- `src/data/enemies/atlas/prow.js`, `prow-more.js`, `prow-more-more.js`: written again by `tools/pack_enemy_sheets.py prow`
- no shared kit, sheet or list was touched; every picture keeps its size, place and frames
- each picture by name: `round5/polish-prow.md`

## Round 5, 2026-12-26: the Causeway and the Island polished by hand

- `scripts/np_zone_causeway_{gate,deep,tree,growth,crane,arch,props,bamboo}.py`, `np_zone_island.py`, `np_zone_island_{stone,pedestals}.py`,
  `np_door.py`: colours made firm as the last step
- `ride/np-well-{curb,face,sinks-*}.png` built again by `np_zone_island_well.py` from the firm paving and the rides' newer drum
- no shared kit, sheet or list of the game was touched, and no code of the game; every picture keeps its size, place and frames
- each picture by name: `round5/polish-causeway.md`

## Round 5, 2026-12-26: the animals polished by hand

- new: `scripts/np_settle_together.py` (one palette for all frames of an animal), `scripts/np_whole.py` (loose specks off, pin holes filled)
- `scripts/np_air_birds.py`, `np_small_egrets.py`, `np_zone_edge_birds.py`: the painted eye holds each flying pose, so the head stays still
- `scripts/np_gallop_{swimmers,buffalo,extra}.py`, `np_small_fish.py`: colours made firm; `np_small_fish.py` asks `np_touch_source.py`
  for `touch/sources/leaping-carp-{0,1,2}`; `np_water_wash.py` cuts that carp off one row higher, at the water
- `scripts/np_rides_water.py`: the carp of the lift is now turned from `dress/cw-gold-0.png` as mended by hand, so lay `cw-gold` before it runs
- `assets/sprites/lake/np-{egrets,egrets-far,buffalo,buffalo-turn,gold,horse-mirror,horse-poses-mirror,fish,leap-fish}.png`: same size and frames
- no shared kit, sheet or list of the game was touched, and no code of the game
- each picture by name: `round5/polish-animals.md`

## Round 5, 2026-12-26: the ground and the plants before it polished by hand

- new: `scripts/np_zone_edge_walk.py` (the bare laterite walk before the Gallop), `scripts/np_jade_ink.py` (near-black outlines in three jade inks)
- `scripts/np_zone_edge_dyke.py`, `np_gallop_bank.py`: lay that walk and the thin end of the turf
- `scripts/np_kit_causeway.py`, `np_kit_causeway_wall.py`: colours firm before the wet and drowned tones, plain ends for corner cells, no shade on air
- `scripts/np_zone_pools_front.py`, `np_zone_pools_garden.py`, `np_zone_island_front.py`, `np_zone_causeway_layers.py`: jade inks and firm colours as the last step
- `scripts/np_gallop_lotus.py`: `jade_lined()` for the two lotus groups only; the pads and `pale-lotus-low` come out as before
- the kits `np-dyke`, `np-causeway` and `np-pools` are worn by this mission alone; same size, same cells, the walked top row whole
- no shared kit, sheet or list of the game was touched, and no code of the game
- each picture by name: `round5/polish-ground.md`

## Round 5, 2026-12-26: Sovanmacha polished by hand

- new: `scripts/np_maiden_{grid,things,planes,gold}.py` (cloth, skin, hair, gold and line sorted first, then a few planes each);
  `scripts/np_maiden.py` uses them; `settled` of `np_maiden_inks.py` is gone, nobody asked for it any more
- `assets/sprites/enemies/maiden.png`, `packed/maiden.png`, `src/data/enemies/atlas/maiden.js`: same frames, same size packed; no other sheet was packed
- `assets/sprites/fx/{isleDeep,maidenTurn}.png` by hand; `isleBreach.png` built again behind the newest temple
- `assets/sprites/enemies/README.md`: her strips counted again, and the repairs named
- no shared kit, sheet or list of the game was touched, and no code of the game but her atlas
- each picture by name: `round5/polish-mermaid.md`

## Round 5, judge B over the hand repairs

- `assets/sprites/lake/np-breakables.png` (this mission's own): same size and frames; the broken jars' insides and the crate's dark tone
- no shared kit, sheet, list or code of the game was touched
- each picture by name: `round5/polish-check-edge.md`

## Round 5, judge A over the hand repairs

- `assets/sprites/enemies/maiden.png`, `packed/maiden.png`: same frames, same size packed; no other sheet was packed
- `assets/sprites/boats/np-log-raft-{break,wreck}.png`, `assets/sprites/lake/np-buffalo.png` (this mission's own): same size and frames
- no shared kit, sheet or list of the game was touched, and no code of the game
- each picture by name: `round5/polish-check-mermaid.md`

## Tests after round 5 — part tests

- `dev/tour/src/autopilot/drive.js`: the tour's autopilot reads a zone's `keepsIn`, so a hero waiting at the closed
  edge for raiders still walking in is not taken for stuck. A zone without `keepsIn` plays as before.
- `test/regression/bugs/tonle-sap-fish-leaps.test.js`: the lake sheets are loaded once, not on every tick. With this
  road's sprites in the list the test passed its 5 s limit; what it checks is unchanged.

## Round 5, the last round on the shore

- `src/data/door-sprites.js`: one more way in, `banteaySreiDoorMistOut` (`doors/banteay-srei-out-mist.png`, new). Only this road asks for it
  (`entryInMist` in `25-neak-pean.js`); Banteay Srei's own door and its picture are untouched
- `test/unit/data/neak-pean-door.test.js`, `neak-pean-ride-walls.test.js`: the new way in and the roof's tip by name
- `src/data/backdrops/neak-pean-hoist.js`: the roof's tip goes out of the top with the roof (`overhead`)
- `scripts/np_gallop_brush.py`, `np_gallop_sky.py`: warmer tones, so all `gallop-*.png` layers and `fx/gallop-lanes.png` were built again, same size
- `scripts/np_zone_edge_walk.py`: `tuft()` takes the columns of the tuft, as before without them
- the road between the Edge and the Gallop steps up 8 and 16 (`GROUND` in `25-neak-pean-gallop.js`), so the recorded runs
  `scenario-neakPean*.json` have to be recorded again, with what else changed: the lead's, last
- each point by name: `round5/last-shore.md`

## Round 5, the landing of the Gallop painted new

- `src/data/backdrops/neak-pean-drowned.js`: the Causeway's painted bed begins at the zone's wall (was 384 before it); its first blocks, stems and
  shoal stand under its own paving
- `src/data/backdrops/neak-pean-scene-gallop.js`: `cutBlend: 64`; `src/data/gallop-scenery.js`: `GATE_TREE` 1578; `src/data/gallop-light.js`: `past` 146
- `src/data/missions/specs/25-neak-pean-causeway-dress.js`: the same tree for this side of the border; reeds and offering moved on past its foot, the
  egret on the ground gone. `25-neak-pean-gallop-dress.js`, `neak-pean-dress-gallop.js`, `neak-pean-air-gallop.js`: the Gallop's own
- new: `assets/backdrops/neak-pean/dress/gl-gate-day-{0..3}.png`, `fx/air-leaf-fig-{0,1,2,lying}.png`, `test/unit/data/neak-pean-landing.test.js`
- gone: `assets/backdrops/neak-pean/dress/gl-kerb.png`, `scripts/np_gallop_kerb.py`
- all of these belong to this mission alone; no shared kit, sheet, list or code of the game was touched
- each point by name: `made-gallop.md`, "The landing, painted new"

## Round 5, the last faults of the mermaid, the prow raider and the animals

- `assets/sprites/enemies/{maiden,prow}.png`, their `packed/` sheets and `src/data/enemies/atlas/{maiden,prow,prow-more,prow-more-more}.js`: same frames; both packed sheets are smaller; no other sheet was packed
- `assets/sprites/fx/maiden{Plop,Shed,Ring,Veil,Burst,Ball,Gather,Jet,Foam}.png` (`scripts/np_water_maiden.py`): same size and frames, one tone
- new: `assets/sprites/lake/np-tow.png` (`scripts/np_gallop_tow.py`), `npTow` in `src/data/gallop-sprites.js`; `src/render/scene/gallop/buffalo.js` draws it in place of the dashed line; `assets/sprites/lake/README.md` names it
- new: seven `air-egret-far-*` poses (`scripts/np_air_birds.py`, `on_the_bank`), named in `src/data/backdrops/neak-pean-fx.js`; `visitor()` in `neak-pean-air-birds.js` takes a `look`, as before without one
- no other mission's kit, sheet or list was touched
- each picture by name: `round5/last-creatures.md`

## Round 5, the last faults in the pools, the Conduit and the rides

- `src/data/backdrops/neak-pean-hoist.js`: one more layer, `ride/np-hoist-lakebed`. `neak-pean-well-head.js`: one more, `ride/np-well-jambs`
- `src/data/backdrops/neak-pean-dress-pools.js`, `neak-pean-dress-pools-water.js`, `neak-pean-dress-conduit.js`: `pl-fern`, `pl-lily-pads`, `pl-moss-long` out;
  `pl-pads-a`, `pl-pads-b` in; the blocks sink 2 (was 11). `neak-pean-air-pools-water.js`: the elephant's pour 1 px to the right
- `src/data/missions/specs/25-neak-pean-pools-dress.js`, `25-neak-pean-conduit-dress.js`: the places of these pieces only
- new cutters: `np_rides_lakebed.py`, `np_rides_lap.py`, `np_zone_pools_pads.py`, `np_zone_pools_moss.py`, `np_zone_conduit_roots.py`; changed: `np_rides_hoist.py`,
  `np_rides_pit.py`, `np_rides_drum.py`, `np_rides_well.py`, `np_water_rides.py`, `np_water_pools.py`, `np_zone_pools_spouts.py`, `np_zone_pools_leaves.py`,
  `np_zone_pools_garden.py`, `np_zone_conduit_things.py`
- `np_zone_pools_garden.py` as a whole does not give every other picture of its list again pixel for pixel (later touches): write single pieces
- records of repair for pictures that are gone or cut again are out of `touch/`; new there: `ride/np-well-throat`
- new test: `test/unit/data/neak-pean-lakebed.test.js`; one more case in `neak-pean-well-head.test.js`
- all of these belong to this mission alone; no shared kit, sheet, list or code of the game was touched
- each point by name: `round5/last-temple.md`

## Round 5, the road played again (`played-3.md`)

Shared code; each is asked for by this mission's data only, but for the one marked "every road", where the recorded runs are unchanged:

- `src/sim/coop/{heroes,falls,partner}.js`, `src/sim/stage/{camera,ride,exits}.js`, `src/sim/fighters/arena-bounds.js`: `leavesFallen: true` on a mission leaves a
  hero who fell for good behind, and a ride waits for one who may still go on. New `isOnTheWay` in `heroes.js`
- `src/sim/stage/crew.js` (`heroFaced`), `src/sim/brains/enemy/{melee,perch}.js`: a mission's `crew` looks at the hero before it, others at player one as before
- `src/sim/brains/enemy/{keep-up,think-enemy}.js` (the first is new), `src/sim/stage/spawn-enemy.js` (`entryX`, `isBarred` split out): `keepsUp` of a crew
- `src/sim/hazards/covers.js`: a raider hidden for a later fight stays hidden while a wave marked `alone` stands; only this road has one
- `src/sim/gallop/{aboard,balaha-comes}.js`, `src/data/gallop-run.js` (`BALAHA.patience`): the raft waits for both heroes; only this road gallops
- `src/data/hints.js`: one more hint, `oar`; `src/data/enemies/types/river-raiders.js` (this road's own) asks for it
- `src/sim/brains/player/gate-run.js`: every road: a hero who runs on the spot on his way through the door hops
- `src/data/missions/specs/25-neak-pean{,-crew,-pools}.js`: this mission's own; the Pools' third wave is called at `at(53)`, so the round pool stays full
- new tests: `neak-pean-fallen`, `neak-pean-ending`, `river-crew-two-heroes`, `river-crew-keeps-up`; more cases in `neak-pean-gallop`, `neak-pean-pool`,
  `neak-pean-fights`, `river-raiders`
- no picture was touched

## Round 5, the landing judged (judge D)

- `src/sim/stage/camera.js`: `cameraTarget` also asks `landingView` (`src/sim/gallop/view.js`), which is `-Infinity` where no raft is drawn, so every
  other road keeps its camera
- `src/render/scene/clear-water/lake-bed.js`: a floor may name `fades`, its last px in ever fainter steps; one without it is drawn as before
- this mission's own: `src/sim/gallop/view.js`, `src/data/gallop-run.js` (`GALLOP_VIEW.landed`, `landing`), `src/data/backdrops/neak-pean-drowned.js`,
  `src/data/missions/specs/25-neak-pean-gallop-dress.js` (one `np-sunk-blocks`)
- pictures, by hand, in `touch/`: `fx/shoal-fish-0..2` (every zone of this mission), `dress/cw-offering-0..7`
- new test: `test/unit/sim/gallop/view.test.js`; one more case in `lake-bed.test.js`
- the recorded runs: all 39 are the same with and without the two shared edits. `neakPean`, `neakPeanCoop`, `sovanmacha` and `pheh` do not match
  their files, and did not before them; `pheh` is Banteay Srei's and differs in its fight, so find out why before it is recorded again

## Round 5, the causeway's new paintings (`round5/cut-causeway.md`)

- `scripts/np_water_causeway.py` (the water's): `SILL` 8 and `SPOUT` (92, 5), so that the falls hang from the new weir
- `scripts/np_small_lamps.py`: only the niche for `np_small_conduit.py` is left; the boat house's lamp comes from `np_zone_causeway_boatlamp.py`,
  which reads the finished picture, so run it after `np_touch.py lay`
- `scripts/np_zone_causeway_bamboo.py`: no more lookout (`np_zone_causeway_lookout.py`) and no more `cw-poles` (`np_zone_causeway_covers.py`)
- `scripts/np_zone_causeway_props.py`: no more raft (`np_zone_causeway_ferry.py`)
- `scripts/np_zone_causeway_light.py`: the lookout's three casts
- `scripts/np_zone_causeway_painted.py`: `drowned` takes the water's row and tone; two more names in `MATCHED`
- `src/data/backdrops/neak-pean-drowned.js`: one more thing in the causeway, a trunk where its floor begins
- `src/data/backdrops/neak-pean-decks.js`: the walked rows of `cwLookout48` (46) and `cwFerry32` (21)
- more cases in `test/unit/data/neak-pean-{landing,scenes-water}.test.js`

## Round 5, what the raiders hide behind (`round5/cut-cover.md`)

- `src/data/missions/specs/25-neak-pean-tells.js`: only the boxes of `poolSilt` and `poolLow`, and where the egret of `poolLow` sits
- `src/data/missions/specs/25-neak-pean-causeway.js`: the three covers, the jar by the lintel, the two hiding waves' places;
  `25-neak-pean-pools.js`: both covers, and the second wave is called at `at(31)`, as far before its cover as it was
- the recorded runs of `neakPean` and `neakPeanCoop` should change with these places (not run here)
- `dress/hide-lintel` is gone: only the old `cw-lintel` was cut from it (`scripts/np_dress_water.py`, `CUT_FROM` in `test/unit/data/neak-pean.test.js`)
- `scripts/np_zone_causeway_props.py`: no more lintel and jars; `scripts/np_zone_causeway_gate.py`: no more slab; `scripts/np_zone_causeway_light.py`:
  the covers' casts
- new: `scripts/np_zone_causeway_covers.py`; `scripts/np_zone_pools_covers.py` cuts `o-silt.png`

## Round 5, the new paintings in the pools, the Conduit and the rides (`cut-temple`)

- shared code: `src/render/scene/ambient/falling-water.js`: a fall may say `outside`, and then goes past a pool's own water to the floor before it; one
  without it is drawn as before. One more case in `test/unit/render/ambient/falling-water.test.js`
- this mission's own data: `neak-pean-air-pools-water.js` (mouths), `25-neak-pean-pools-dress.js` (three places), `neak-pean-scene-pools.js` (the roof starts 516
  columns before the zone, was 420; `pool-canopy-end` is gone), `neak-pean-hoist.js` (`overhead`), `neak-pean-life-temple.js` (where the roof stirs),
  `neak-pean-air-conduit{,-light}.js` (`DAY`), `neak-pean-well{,-surge}.js` (`noonOn`); `neak-pean-ride-walls.test.js` asks for the one roof
- cutters: new `np_zone_pools_roof.py`, `np_zone_conduit_day.py`; written again `np_zone_pools_heads.py`, `np_zone_pools_lotus.py`, `np_rides_flames.py`; shorter
  `np_zone_pools_leaves.py`, `np_zone_pools_front.py`; more in `np_zone_conduit.py` (`light`), `np_rides_light.py`
- `np_zone_pools_front.py` as a whole does not give `pool-front` again (later touches): write `pool-canopy` alone
- records of repair of the replaced pictures are out of `touch/`: `decks/poolLotusLeft`, `decks/poolLotusRight`, `pool-canopy`; the one of `ride/np-well-throat`
  is new and holds the 90 repairs of its left wall
- later the same evening: `np_zone_pools_forest.py` (`RUIN`), `np_zone_pools_stone.py` (`thin_kerb`), `np_rides_throat.py` (written again, shorter), `NICHE` in
  `neak-pean-well.js`; pictures `pool-bank`, `dress/pool-stone`, `ride/np-well-throat`

## Round 5, Sovanmacha in the painter's own pixels (`own-maiden`)

- `scripts/np_spray.py` (the water's): `water(..., on_stone=True)`; `False` keeps a painting's cream crest, which the rule for wet stone takes out.
  Without the word it does what it did
- `scripts/np_water_maiden{,_heave}.py`: the wave off `w-roll`, the swell off `w-swell-b`
- hers: `scripts/np_maiden{,_cut,_strips,_carp,_deep}.py` written again, new `np_maiden_colours.py`; gone: `np_maiden_{planes,things,gold,grid,inks}.py`
  and `np_gallop_swimmers.py` (the gold one of the Gallop comes from `np_maiden_deep.py` now)
- `src/data/enemies/pool-sheet.js`: 11 bands in place of 12, so that her packed sheet is smaller than before; `atlas/maiden.js` packed again
- `src/data/pool-fx-sprites.js`: sizes and anchors of `maidenWave`, `maidenSwell`, `maidenCarp`, `isleDeep`, `maidenTurn`;
  `src/data/gallop-water-sprites.js`: of `npGold`
- the Gallop's: `src/data/gallop-passers.js` (`GOLD`: `y`, `reach`, and `hull` as rows and how far in), `src/render/scene/gallop/swimmers.js` hides
  her along the hull and not behind an upright line. New test: `test/unit/render/scene/gallop/gold.test.js`
- `src/render/fx/maiden-{hazards,slabs,gift}.js`: which carp is drawn when, the two under a slab further apart
- records of repair out of `touch/`: `enemies/maiden`, `fx/isleDeep`, `fx/maidenTurn`, `lake/np-gold`

## Round 5, the causeway's new paintings judged (`round5/cut-causeway.md`)

- `scripts/np_kit_causeway_wall.py`, `np_kit_causeway.py`: the drowned rows come from `rework/cw-wall-wet.png`; only `fill-` and `mat-np-causeway` changed, `kit-` and `fringe-` are the
  same pixel for pixel. Run `np_touch.py lay` for `kit-`, `mat-` and `fill-np-causeway` after it
- `scripts/np_zone_causeway_{weir,ferry}.py`: the mouths' place in the old wall; the raft's wood
- `src/data/missions/specs/25-neak-pean-causeway-dress.js`: `cw-slab` no longer `behind`

## The painter's own raiders (`own-prow`)

- this road's own: `assets/sprites/enemies/prow.png` and its `packed/`, `atlas/prow{,-more,-more-more}.js`, `sprites/lake/np-climb.png`, `sprites/fx/npKnife.png`,
  `sprites/fx/npReed.png`; `neak-pean-sheets.js` (`pace.walk` 9, was 7)
- `test/unit/data/prow-raider.test.js`: 40 colours; every worn row is looked at but `getup` 3 and `loose` 4
- cutters: new `np_prow_start.py`; written again `np_prow_cut.py`, `np_prow_board.py`, `np_gallop_climb.py`, `np_crew_knife.py`; no more `np_prow_cracks.py`
- records of repair out of `touch/`: `sprites__enemies__prow`, `sprites__lake__np-climb`, `sprites__fx__npReed`
- `scenario-neakPean*.json` do not match (his pictures and pace among other parts' changes): the lead records them last. No other raider's sheet is touched
- src/render/scene/ambient/hide-tell.js: a scene without `hat` colours gets no drawn hat (the owner: no enemy drawn by code); Neak Pean's hat line is out. Bokor and Banteay Srei keep theirs.

## Round 5, the new paintings of the Gallop and of the Edge's dyke (`round5/cut-gallop.md`)

- `scripts/np_zone_edge_stone.py`: no more `pools()`; `scripts/np_zone_edge_dyke.py`: no more `ORDERED`, `BEDS`, `DROWNED`; its foot is new, `np_zone_edge_foot.py`
- `scripts/np_water_edge.py` (the water's): the two basins under the caves are painted, only strokes of light, the lip and the two falls are laid over them
- records of repair of `dress/ed-dyke-a..d` are taken again over the cutter's new output: `a`, `b` and `d` are the same pixel for pixel as the hand artists left them,
  `c` keeps their repairs left of column 243. The ones of `np-hat-man`, `np-pole-boy`, `np-rower` and `dress/pale-canoe` went with their pictures
- `src/data/missions/specs/25-neak-pean-edge.js`: the two basins of flood water are narrower and end before the painted kerbs
- `src/render/scene/clear-water/shoals.js` and the new `raft-shoal.js`: only a shoal that goes along with a raft (`aboard`) is changed; every other one is drawn as before
- `scripts/np_gallop_wood.py`: `near_things()` (`g-front`) in place of `front_plants()`; new `scripts/np_gallop_vote.py`; no more `np_gallop_boy.py`
- the Gallop's own: `gallop-people.js` (`ACTS`), `gallop-fronts.js` (each kind has its row), `gallop-fields.js` (three more landmarks), `gallop-run.js` (`hand` of the three
  throws), `gallop-balaha.js` (he turns by the front)
- `scenario-neakPean*.json` do not match (the baskets leave at another height): the lead records them last

## Round 5, judge over the temple's new paintings

- `scripts/np_zone_pools_roof.py`: six creepers instead of fourteen, none where the divers leap; `np_zone_pools_heads.py`: no line darker or colder than the garden's joints;
  `np_zone_conduit_day.py`: the day a third dimmer; `np_zone_pools_pads.py`: `pl-pads-a` is gone, nothing wears it
- by hand in Pixelize, notes in `touch/`: `dress/pool-stone.png` (half a lotus beside the vault), `ride/np-well-shaft.png` (the candle of the first noon niche)
- `25-neak-pean-pools-dress.js`, `neak-pean-air-pools-water.js`, `neak-pean-dress-pools-water.js` (this mission's own): the lily is off the stepping stone, the elephant's water two rows up
- no shared kit, sheet or list of the game was touched

## Round 5, the new paintings of the falling water and of the well (`round5/cut-water.md`)

- this mission's own data: new `neak-pean-air-falls.js` (`fallOf`); `neak-pean-air-{causeway,pools-water,conduit,conduit-falls}.js`; `neak-pean-ride-parts.js` (`playing` takes a `count`),
  `neak-pean-well-{head,surge}.js` (`STIRS`: tide and column in six looks). No engine file, shared kit, sheet or list of the game was touched
- `fx/weir-0.png` is 8 x 64 (was 48): `weirs.js` reads its height from the picture
- new cutters `np_water_falls.py` (every fall's body, lip, foot and the tones of each place) and `np_water_tide.py`; written again `np_water_causeway.py`, `np_water_rides.py`, `np_water_overflow.py`
- out of `np_water_bodies.py`: `broad`, `veil`, `hanging`, `trickles`, `crowned`; out of `np_water_join.py`: `backed`, `ribbon`; out of `np_water_pieces.py`: `tongues`, `bursts`, `curtain`, `ribbons`, `crest`;
  `np_zone_conduit_threads.py` is gone. Nothing else used them
- `np_rides_well.py`, `np_rides_raft.py`, `np_rides_drum.py` and `np_rides_throat.py` ran once more with the ride's water, then `np_touch.py lay`: the stone and the raft are as their artists left them
- new test `test/unit/data/neak-pean-falls.test.js`
- records of repair in `touch/`: `dress/cw-fall-left`, `dress/cw-fall-right`

## Round 6, the False Naga's sheet (BODY)

- `src/data/enemies/neak-pean-sheets.js` and `src/data/enemies/atlas/index.js`: one import and one line each for `falseNaga`. Its packed sheet takes 1.3 MB; all enemy sheets together are under their 64 MB again
- tests: `falseNaga` in the list of `test/regression/bugs/boss-frames-cut-off.test.js`; new `test/unit/data/false-naga-sheet.test.js`; `fixtures/scenario-falseNaga.json` recorded again after the last cut of the sheet
  (only the drawing calls differ from FIGHT's of 20:53, no number of the fight)
- this boss's own: `src/data/enemies/false-naga-sheet.js`, `atlas/falseNaga.js`, `assets/sprites/enemies/{,packed/}falseNaga.png`; scripts `np_false_naga.py`, `_cut`, `_colours`, `_strips`, `_measure`

## Round 5, judge over the Gallop's new paintings

- the Gallop's own: `src/sim/gallop/poses.js` and `gallop-run.js` (`waits.stroke`: he paws in the drawing with the lowered head), `horse-poses.js` and `gallop-horse-sprites.js`
  (14 poses, `paw` is gone), `gallop/horse.js` (`TIED_LOW`), `gallop-sprites.js` (`npGift` in cells of 32), `gallop-fronts.js` (the cattails ten rows lower)
- `sprites/lake/np-gift.png`: the hat man's own basket (`np_gallop_flowers.py`), its old record in `touch/` is gone; `np-horse-poses.png` and its mirror are a frame shorter, every other frame the same
- `dress/ed-dyke-c.png` (`np_zone_edge_foot.py`: `KERB`, `NOTCH`, `footing`) and `dress/ed-pools-0..7.png` (`np_water_edge.py`: `pools`, `SPILT`); 89 old repairs under the new course no longer fitted and
  are out of the record, six new ones by hand; `-a`, `-b` and `-d` are the same pixel for pixel
- new test `test/unit/sim/gallop/poses.test.js`, one more in `fronts.test.js`. No engine file, shared kit, sheet or list of the game was touched

## Round 6, the False Naga's drones, shots and water (HELPERS)

- `src/data/fx-sprites.js`: one import and one spread for `false-naga-fx-sprites.js`, beside `POOL_FX_SPRITES` until FIGHT takes that out
- `assets/sprites/fx/README.md` and `assets/sprites/lake/README.md`: a row for each new strip; `lake/np-gold.png` is gone for `lake/np-false-naga.png`
- `test/regression/bugs/boss-art-pixel-art.test.js`: one list, `falseNaga`
- this mission's own: `gallop-passers.js` (`GOLD` is now `FALSE_NAGA`), `gallop-water-sprites.js` (`npGold` is now `npFalseNaga`), `render/scene/gallop/{swimmers,draw-gallop}.js` (`drawFalseNaga`),
  `neak-pean-air-causeway.js` (`LOOMS` for the gold carp), `neak-pean-air-pools-water.js` (`LOOKOUT`, a drone), `neak-pean-leaps.js` and `neak-pean-well.js` (olive carp and one drone), comments in `25-neak-pean-exits.js`
- scripts: `np_rides_water.py` (its carp are the causeway's olive ones), `np_zone_causeway_water_life.py` and `np_zone_pools_garden.py` (the gold carp are out)
- new: `render/fighters/false-naga-deep.js` and `false-naga-deep-waters.js` (between which painted stones of the island the long shape is seen), `render/fx/false-naga-{hazards,drone,shot,wave,column,tell,lane,slabs}.js`
- `dress/cw-gold-*`, `dress/pool-fish-gold-*`, `lake/np-gold.png`, the gold `ride/np-carp*` and `gold.test.js` lie in `scratchpad/unused/sovanmacha/`

## Round 5, judge over the new water

- cutters: `np_water_falls.py` (`STEPS`, lighter `CURTAIN`, softer `WELL`, every foot a tone under its crest), `np_water_weirs.py` (`STEPS`), `np_zone_conduit_falls.py` (the curtain's brim ends unevenly, a crest for the lone thread),
  `np_water_edge.py` (`weir` is 70 x 48, `spray` is gone), `np_water_rides.py` (the painted heap in the gate, `np-pour-lip`), `np_water_overflow.py` and `_under.py` (few threads, uneven feet, dimmer plumes),
  `np_water_causeway.py` (one lip a row lower), `np_zone_island_well.py` (painted foam for the white dots); out of `np_water_bodies.py`: `jade`, which nothing used
- this mission's own data: `neak-pean-ride-parts.js` (`lip`, over the slot of every fall in the well), `neak-pean-dress-edge.js` and `25-neak-pean-edge-dress.js` (`ed-spray` is out: it lay on dry stone)
- new `ride/np-pour-lip-0..1.png`; `dress/ed-spray-0..7.png` lie in `scratchpad/unused/r5-judge-water/`. No engine file, shared kit, sheet or list of the game was touched

## Round 5, the painter's second paintings (`round5/cut-again.md`)

- shared, small additions: `src/data/lake-hazards.js` (`BREAKABLE_KINDS.openCrate`, as strong and as full as `crate`) and `src/sim/hazards/breakables.js` (its shards, the crate's). Only this mission's sheet has the
  frames 8 and 9, and only this mission sets the kind; every other mission keeps its crates
- `assets/sprites/lake/README.md`: `np-breakables.png` has ten frames; `src/data/neak-pean-sprites.js`: the same
- this mission's own data: `neak-pean-scene-causeway.js` (`STEPS`, `PACES`: the island's pace on its first two steps), `neak-pean-dress-causeway.js` (`crate` out, `cw-mooring` in), `25-neak-pean-causeway-dress.js` (the rope, one lotus),
  `25-neak-pean-causeway.js` (`openCrate` at `at(47)`)
- tests: new `test/unit/data/breakable-frames.test.js`; one more in `test/unit/sim/breakables.test.js` and `neak-pean-scenes-water.test.js` (the island's tower keeps its place at each step; a layer that goes before the zone's end need not
  reach it)
- scripts: `np_layers_temple_kit.py` (`ramped` takes a mask, `where`; without it nothing changes); new `np_crates.py`, `np_zone_causeway_mooring.py`, `np_zone_causeway_slab.py` and `np_zone_causeway_sledge.py` (both out of
  `np_zone_causeway_covers.py`, which was written again; they give today's pictures to the pixel), `np_small_breakables.py`, `np_zone_edge_things.py` and `np_dress_water.py` (no crate), `np_zone_causeway_crane.py` (`HOOK`),
  `np_zone_causeway_props.py` (`SAGE`), `np_zone_pools_forest.py` (`shaded_tree`), `np_zone_conduit_roothall.py` (`calmed`)
- records of repair in `touch/`: new for `cw-poles`, `cw-lintel` and `cw-mooring`; the crane's moved with its load; the two crate frames of `np-breakables` anew. The replaced pictures and records lie in `scratchpad/unused/cut-again/`

## Round 6, the False Naga in place of the first boss (FIGHT)

Everywhere below a call, an import or a word of the first boss became the False Naga's; where something is new it is said. All other missions' recorded runs are the same (36 of 39; the three that differ are `pheh`, `neakPean`, `neakPeanCoop`, as before).

- new in shared rules: `sim/combat/boxes.js` (`reachesOut` of a move: a part stretched far out can be struck there), `sim/stage/loot-time.js` (`yields.isToldLater`: the boss tells of its end itself, later),
  `render/scene/zone-grade.js` and `scene-air.js` (the second light and `afterBoss` of a boss in the pools wait for `holdsWaterBack`, in `sim/bosses/false-naga-freed.js`)
- `sim/bosses/beats.js`, `sim/brains/enemy/boss-beats.js`: the last part of a fight in beats is `last` (was `danced`), a kit's list `beats.last`, `lastIsDue`, `struckClose`
- names only: `sim/bosses/{held-health,move-cues,wading,yield}.js`, `sim/brains/enemy/{boss-movement,think-enemy}.js`, `sim/combat/{armor-flash,exposed,hit-answer,hit-damage,hit-feedback,hit-reaction}.js`,
  `sim/fighters/physics.js`, `sim/hazards/{flights,shot-rules}.js`, `sim/items/loot-drops.js`, `sim/stage/{reinforcements,spawn-enemy}.js`, `render/fighters/{enemy-fighter,enemy-sprites,wading}.js`,
  `render/fx/{boss-hazards,hazards,summons}.js`, `render/hud/alerts.js`, `render/scene/clear-water/shoals.js`, `render/scene/ambient/{np-boss-room,np-life}.js`, `np-island/*`, `dev/tour/src/timeline/seek.js`
- lists: `audio/live/live-sounds.js` (28 sounds for 6), `art/{fx-colors,boss-colors}.js`, `art/painted-themes/neak-pean.js`, `data/enemies/{atlas/index,boss-bodies,boss-kits/index,enemy-moves,enemy-types,neak-pean-sheets}.js`,
  `data/fx-sprites.js` (`pool-fx-sprites.js` is gone, `isleBreach` stands in `false-naga-fx-sprites.js`), `data/enemies/false-naga-sheet.js` (the strike marks `bite 5/2`, `slap 9/6`)
- this mission's own: specs `25-neak-pean{,-island,-island-dress}.js`, backdrops `neak-pean-{air-island,air-island-life,air-life,decks-temple,scene-island,well}.js`, words in `gallop-fronts.js` and `gallop-run.js`
- tests under the new names; `fixtures/scenario-falseNaga.json` in place of the old boss's run; `docs/boss-kits.md`, the game's `README.md`, `assets/sprites/{fx,enemies}/README.md`; a note at the head of `plan.md` and `direction.md`
- scripts: `np_painted_colours.py` (was a part of the old boss's; `np_false_naga_small.py` reads it), words in seven others
- gone to `scratchpad/unused/sovanmacha/`: 109 files (code, tests, sheet, 18 effect strips, 8 scripts, `made-boss.md`)

## Round 5, judge over the painter's second paintings (`round5/cut-again.md`)

- no engine file, shared kit, list or enemy sheet was touched. `assets/sprites/lake/np-breakables.png` (this mission's own sheet): the frames 3 and 9 are low wrecks put together from the painter's own crates, until `cw-crates-wreck` is painted
- this mission's own data: `25-neak-pean-pools.js` (the roped crate at `at(42)`, whole on its stone; the low heap and its hidden diver at `at(34) - 4`), `25-neak-pean-tells.js` (`poolLow` is 42 wide, as its picture now is)
- cutters: `np_zone_pools_covers.py` (`o-silt.png` cut in few calm tones; the low heap 44 wide, whole between the bridge's legs), `np_zone_causeway_sky.py` (`NEARER`: the near island in the far one's tone, no jump of colour at
  the first step), `np_zone_causeway_far.py` (`PILLARS`: the nearest is out, it stood behind the ferry rope's peg); `cw-isle-a.png` and `cw-mid.png` cut again
- repairs in `touch/`: `cw-poles`, `cw-lintel`, `cw-sledge`, `cw-mooring`, `ed-crate`, `np-breakables`; new for both `pool-silt-*`, whose old records and pictures lie in `scratchpad/unused/r5-again/`
- `np_touch.py check` stops at `dress/cw-gold-0.png`: records in `touch/` whose pictures went to `scratchpad/unused/sovanmacha/`. Not mended here

## Round 6, the director of the False Naga's fight

Everything here does nothing for a scene, a move or a boss without the new field. All other missions' recorded runs are the same (36 of 39; `pheh`, `neakPean` and `neakPeanCoop` differ as before and wait to be recorded again).

- a second set of pictures under another light (`robbed`, `robs` on a plate or a layer): `render/scene/zone-scenes-load.js` (loads them, the road waits for them), `zone-scenes.js`, `zone-plates.js`, new `render/scene/robbed-light.js`; `scene-air.js` leaves out what belongs to the other light (`underLight`)
- a hero who is struck keeps his colours and gets a white line round him where a scene says `hitRim`: `zone-scenes-load.js`, `render/draw-fighters.js`, `render/fighters/{zone-tint,draw-fighter,hero-fighter}.js`, `art/painted-themes/neak-pean.js` (`tints.struck`). Only the island says it
- `sim/bosses/burrow.js`: a move with `keepsFacing` does not turn its boss as it comes up
- lists: `data/enemies/boss-bodies.js` (`falseNaga.reach.bladeTail`), `art/fx-colors.js` (`falseNagaCold`), `data/false-naga-fx-sprites.js` (`falseNagaBlow`), `data/enemies/false-naga-sheet.js` (strike mark `slap 9/4`)
- this mission's own: backdrops `neak-pean-{scene-island,air-island,air-island-life}.js`; new pictures `island-{sky,cloudbank,clouds,far,temple}-robbed.png`, `dress/is-{shore,mirror}-robbed-{0..3}.png` (`np_zone_island_robbed.py`) and `sprites/fx/falseNagaBlow.png` (`np_false_naga_blow.py`). No picture that was there has changed
- `fixtures/scenario-falseNaga.json` recorded again

## Round 6, the mend after the fresh judge of the False Naga's fight

Everything here does nothing for a scene, a move or a boss without the new field. All other missions' recorded runs are the same (36 of 39; `pheh`, `neakPean` and `neakPeanCoop` differ as before and wait to be recorded again).

- a hero lost before a boss or behind the other hero gets a thin pale line where a scene says `crowdRim`: `render/scene/zone-scenes-load.js`, `render/fighters/{zone-tint,draw-fighter}.js`, new `render/fighters/lost-in-crowd.js`, `art/painted-themes/neak-pean.js` (`tints.crowd`). Only the island says it
- the score and the last number of a boss with `inPools` stand 60 px beside it: new `sim/combat/beside-body.js`, `sim/combat/{knock-out,hit-feedback}.js`
- lists: `art/fx-colors.js` (`falseNagaEdge` new, `falseNagaCold` lighter), `data/false-naga-fx-sprites.js` (`falseNagaSplash` new, `falseNagaSteam` has 6 frames)
- this mission's own: `render/scene/ambient/np-island/{index,deep-light}.js`, backdrops `neak-pean-{scene-island,air-island-life}.js`. The new effect's field is `burns`, not `lights`: `render/scene/daybreak.js` reads every `lights` as a list
- pictures: new `dress/is-deep-light-{0..3}.png`, `dress/is-turn-light-{0..2}.png`, `sprites/fx/falseNagaSplash.png`; made again `sprites/fx/{falseNagaDeep,falseNagaTurn,falseNagaBlow,falseNagaSteam,isleBreach}.png`. `jadeSplash.png` and `steam.png`, which they are cut from, are as they were
- `assets/sprites/fx/README.md` (rows of the splash, the blow and the steam), `fixtures/scenario-falseNaga.json` recorded again

## Round 6, mending the Gallop (`round6/mended-gallop.md`)

Nothing here changes a zone without a gallop, a lake or the new field.

- `sim/enemy-animation.js`: the idle frame asks `fighter.waits` first (only the Gallop's raiders have it)
- `render/scene/boat-lanes.js`: at a gallop the raiders' rafts are drawn row by row, the farthest first; `boats.js`: a hull seen under clear water gets the ripples of new `gallop/hull-laps.js` in place of `drawWaterline`; `boat-water.js`: `swell` is gone, only that hull used it
- `render/draw-world.js` (`flooded` holds the `view`), `render/scene/clear-water/draw-clear.js`: what swims low over a lake's floor (the False Naga) is drawn between the floor and what stands on it
- `render/scene/clear-water/lake-bed.js`: a floor that `fades` does so at both ends (only the Gallop's says it)
- `art/fx-colors.js`: `jadeLap`, `marigoldSunk`, `marigoldDeep` new
- backdrops of this mission: `neak-pean-scene-edge.js` (`cutAt` behind the mooring tree, no `cutBlend`), `neak-pean-drowned.js` (two weeds and a deeper drum in the Gallop), `25-neak-pean-causeway-dress.js` (`reeds-mid` is gone: cattails on bare paving), `25-neak-pean-edge-dress.js` (`gl-first-tree`, the mooring tree both zones lay; its place is `FIRST_TREE` in `data/gallop-scenery.js`)
- pictures more than one zone shows: `fx/lake-floor-0.png` and `fx/lake-floor-light-*` lose the loose black bars over their stones (`np_small_bed.py`, `unlined`); `dress/reeds-mid-*` moved to `scratchpad/unused/r6-gallop/` (`np_dress_water.py`), `dress/pale-lily-pads*` as well (`np_gallop_lotus.py`, `np_gallop_wood.py`)
- cutters: new `np_gallop_mooring.py` and `np_gallop_plants.py`; `touch/` notes of the log raft's wreck and of the hat man are gone with the pictures they mended

## Round 6, the False Naga cut again (`round6/mended-snake-body.md`)

Nothing here changes another mission.

- tests: `test/support/packed-sheets.js` (`pixelsWrong` looks only at the pieces of its own row: the same answer, many times faster on a big sheet), `test/regression/bugs/enemy-sheet-memory.test.js` (`MOST_MEGABYTES` 80, was 64)
- lists: `art/fx-colors.js` (`falseNagaSunk` has two inks now, `falseNagaCold` is gone), `data/enemies/false-naga-sheet.js` (`density` 1.5, `slap` 5 frames, `headAtEnd`), `data/enemies/atlas/falseNaga.js`
- this mission's own: `sim/bosses/false-naga-places.js` (`waterLines`), `sim/bosses/false-naga-end-frames.js` (`lightsGone` is gone: its lights are painted dark), `render/scene/ambient/np-island/deep-light.js` and
  `data/backdrops/neak-pean-air-island-life.js` (`stones` of the deep light: it lies behind the island's stones)
- lists: `data/false-naga-fx-sprites.js` (`falseNagaBurst`), its name in `test/regression/bugs/boss-art-pixel-art.test.js`, `assets/sprites/fx/README.md`, `assets/sprites/enemies/README.md`; strips `rise 6, bite 6, rest 6, leap 6, end 9`; `FALSE_NAGA_LIES`
- new `render/fighters/false-naga-pose.js` (what it shows, and how much higher its coil lies in it), used by its water, arch, foam and mirror; new `false-naga-foam.test.js`
- cutters: `np_false_naga{,_strips,_measure,_cut}.py` (two pixels of the sheet to one of the screen), new `np_false_naga_burst.py`
- gone to `scratchpad/unused/r6-snake-body/`: `false-naga-{cold,deep-waters}.js`

## Round 6, mending the Conduit (`round6/mended-conduit.md`)

Nothing here changes another mission: the new fields are said by Neak Pean's raft only.

- `render/ride/carrier.js`: a carrier's `glows` may burn `during` a share of the ride and be laid on with a `blend` of their own (new `lightsAt`)
- `render/ride/ride-lurkers.js`: raiders seen waiting on a wall also stand right on a ride that goes up (new `rowOnScreen`); the hoist goes down as before
- lists: `data/backdrops/neak-pean-fx.js` (`np-lamplight` 3 pictures)
- this mission's own: `data/backdrops/neak-pean-{well,well-surge,air-conduit-falls,air-conduit-light}.js`, `specs/25-neak-pean-{exits,conduit-dress}.js`: the raft has a `lurk`, one `fights` with a diver and `jams` that never hold it before half way; its first gift comes from the right. **The recorded runs of the raft change**
- tests: `carrier-glow.test.js` (a case more), `neak-pean-rides.test.js` (both), `neak-pean-ride-walls.test.js` (the wick of the side tunnel's lamp), `neak-pean-kits.test.js` (the drain's tiles are clear under its painting)
- cutters: new contents of `np_rides_{sluice,lap,light}.py`, `np_zone_conduit_{roothall,carved,kit,stone}.py`, new `np_zone_conduit_break.py`, `np_water_conduit.py`; `np_rides_chamber.py` lost `shaded_gate`, `touch/sources/gate.json` is gone
- gone to `scratchpad/unused/r6-conduit/`: `ride/np-sluice-glow.png`, the spout of the root hall, the old lintel's cutter, the old notes of hand work

## Round 6, the Island mended (`round6/mended-island.md`)

Nothing here changes another mission.

- pictures the whole mission shows: `fx/glints-{0..3}.png`, `fx/glints-pale-{0..3}.png` (`np_water_light.py`), `fx/air-star-{0..3}.png`, `fx/air-star-gold-{0..3}.png` (`np_air_light.py`): bent strokes of the painted light in place of bars and crosses
- `render/ride/raft-sinks.js`: what has grown over the paving (`carrier.sinks.grown`) is drawn over it once more before the moored raft; without the field nothing changes. Its test has one case more
- this mission's own: `data/backdrops/neak-pean-well.js` (`grown`), `neak-pean-drowned.js` (the Island's shoal: one, of four) and `test/unit/data/neak-pean-drowned.test.js` ("four to eight"), `neak-pean-air-island.js`, `neak-pean-air-island-life.js`, `25-neak-pean-island.js` (`glints: null`, `hidden` of the pool)
- pictures new: `dress/is-pool-{0..3}.png`, `dress/is-tree-grip-0.png`; gone to `scratchpad/unused/r6-island/`: `dress/is-pads-*`, `np_zone_island_pads.py`, `np_zone_island_temple_cut.py`
- cutters: new `np_even.py` (a painting whose squares drift, one pixel to a square; for every zone), `np_zone_island_pool.py`. After `np_zone_island_pedestals.py`, `np_touch.py lay` for `npPoolSlab28`, `npIslePedestalA` and `is-laid-0`

## Round 6, the Four Pools mended (`round6/mended-pools.md`)

Nothing here changes another mission.

- `render/scene/ambient/np-paths.js`: one path more, `shoal` (new `np-shoal-path.js`, new test `np-shoal-path.test.js`)
- `render/scene/clear-water/shoals.js`: the shoals of the clear water swim in one bent line of two sizes, eight pictures (`clear-art.js`, `test/support/clear-art.js`); their data keep their form
- helpers of this mission: `data/backdrops/neak-pean-air-life.js` (`shoal`), `neak-pean-air-small.js` (`litter` knows the kinds `turn-fig` and `turn-dry`, six pictures), `neak-pean-fx.js` (`fry-barb`, `air-turn-fig`, `air-turn-dry` new, `air-leaf-dry` gone), `neak-pean-life-temple.js` (`POOLS_LIFE`), `neak-pean-drowned.js` (fewer fish in the two full pools)
- `data/backdrops/neak-pean-hoist.js`, `specs/25-neak-pean-exits.js`: the cradle's fire pot stands higher, the first raider lands 12 px further in. **The recorded run of the hoist may change**
- `specs/25-neak-pean-pools.js`: the jar of the emptied pool is a basket, the jar beside the horse is gone. **The recorded runs may change**
- pictures every zone shows: `fx/shoal-fish-{0..7}.png`, `fx/air-fry-{0..3}.png` (`np_water_fish.py`), new `fx/air-turn-{fig,dry}-{0..5}.png` (`np_air_leaves.py`)
- `np_false_naga_lake.py`: only the numbers of the drone that spies in the pool (`frames(DRONE, 'np-drone')`; do not run its `main` for it)
- hand repairs: `np_zone_pools.py` and `np_rides.py` lay those of the pictures they cut by themselves

## Round 6, mending the Causeway (`round6/mended-causeway.md`)

Nothing here changes another mission.

- pictures more than one zone shows: `sprites/lake/np-breakables.png` (the two wrecks are new paintings, the two crates a step browner; jars and baskets as they were) and `dress/ed-crate.png` (Baray's Edge: the same wood); `kit-`, `fill-` and `mat-np-causeway.png` (browner walls; the Gallop's right bank uses the kit); `sprites/lake/np-planks.png`
- `data/backdrops/neak-pean-decks.js`: `cwLookout48` (its walk on row 33) and `cwFerry32` (row 1)
- `data/backdrops/neak-pean-life-lake.js`: `CAUSEWAY_PERCH`, as the far ruin stands 70 columns farther right
- this mission's own: `data/backdrops/neak-pean-{dress,air}-causeway.js`, `specs/25-neak-pean-causeway-{dress,stone}.js`
- cutters: new `np_crates.py` (used by `np_small_breakables.py`), `np_zone_causeway_{wind,joints,stork,sledge,boatwater}.py`; new contents of `np_zone_causeway_{tree,lookout,ferry}.py`
- gone to `scratchpad/unused/r6-causeway/`: `dress/cw-turf-{vines,thick}.png`, the old tree, sledge, lookout and raft with their cutters and notes, the notes `touch/*cw-gold-*` of pictures long gone. The notes without a picture are gone from `touch/`

## Round 6, mending the Edge (`round6/mended-edge.md`)

Nothing here changes another mission.

- `render/scene/flood/flood-marks.js`: rings and foam of a flood that is a `basin` are clipped to its walls; only this mission has basins. Its test has one case more
- pictures every zone of the mission shows: `fx/air-egret-{far,mid}-*.png` (new cutter `np_air_birds_small.py`, saved by `np_air_birds.py`; the far one is 22 px square now, `FAR_VISITOR.feet` 11), `fx/air-turn-{fig,dry}-{0..5}.png` (new cutter `np_air_leaves.py`, no longer `np_small_critters.py`), `fx/air-petal-*`
- gone from the mission: `air-leaf-*`, `air-leaf-fig-*`, `air-leaf-dry-*`. `neak-pean-air-small.js` (`litter`: `turn-fig` if no kind is said, two leaves if no count), `neak-pean-fx.js`, and one word each in `neak-pean-air-{gallop,causeway,island-life}.js`; `np_gallop_gate.py` paints no leaf any more
- lists: `neak-pean-kits.js` (`NEAK_PEAN_BACK_TEXTURES` without `np-edge-back`), `neak-pean-decks.js` (`npEdgeBridge112`, `npEdgeWalk80`, `npEdgeWalk56`), `neak-pean-dress-edge.js`, `neak-pean-dress-causeway.js` (`dugout-laden` gone), `neak-pean-drowned.js` (the Edge's drums gone, `ed-boards` in), `test/unit/data/neak-pean.test.js` (`CUT_FROM` without `buffalo-soaking`)
- this mission's own: `specs/25-neak-pean-edge{,-dress,-lights}.js`, `neak-pean-air-edge{,-land,-water}.js`, `neak-pean-scene-edge.js`. The walk's two lengths are 80 and 56 wide, a gap of 14 between them (were 48 and 32): **the recorded runs of the mission may change**
- cutters: new `np_cells.py` (a painting drawn small, each cell takes the tone that fills most of it; for every zone), `np_zone_edge_{ground,grove,steps}.py`; `np_kit_shade_{backs,niches,bonds}.py` and `np_kits_shade.py` lost the Edge's back wall. (`np_kits_shade.py` has no order `backs` any more and lays the Conduit's own `np-drain-back.png`)
- gone to `scratchpad/unused/r6-edge/`: `np-edge-back`, `npEdgeBridge96`, `npEdgeWalk{48,32}`, `ed-buffalo-{0,1}`, `buffalo-soaking-{0,1}`, `dugout-laden`, `ed-egret-far-*`, the old leaves, `np_zone_edge_birds.py`

## Round 6, the False Naga's fight (`round6/mended-snake-fight.md`)

Nothing here changes another mission: their recorded runs are the same as their files (35 of 39; `pheh`, `neakPean`, `neakPeanCoop` and `falseNaga` are the lead's, last. `falseNaga` differs only in its pictures).

- `sim/summons/bursts.js`: a burst may `drift` sideways, and `behind` may be `'back'`; `render/fx/summons.js`: `drawBackBursts` for those, called only by `render/fighters/false-naga.js` before the body
- `render/hud/alerts.js`: the boss's plate fades by `hiddenShare(boss)`, and is not shown before the boss has its name (`isUnnamed`); both say nothing for another boss. New `render/hud/fainter.js`, new test `boss-bar.test.js`
- `sim/brains/enemy/boss-beats.js`: a boss that swam, or whose rest would be hidden (`restsHidden`), does not wait for its rest
- `data/enemies/boss-bodies.js`, `art/fx-colors.js` (`falseNagaEdge` is gone), `data/false-naga-fx-sprites.js` (`falseNagaGush` new, `falseNagaBlow` and `falseNagaSteam` with new sizes), `assets/sprites/fx/README.md`
- this mission's own: `render/scene/ambient/np-island/take-off.js`, `data/backdrops/neak-pean-air-island{,-life}.js` (the dragonfly flies off with the birds)
- lists in tests: `test/unit/data/moves.test.js`, `test/regression/bugs/boss-art-pixel-art.test.js` (`falseNagaGush`, `falseNagaBlow`)
- cutters: `np_false_naga_blow.py` (now from `x-steam`), `np_false_naga_water.py` (`gush`)

## Round 6, the raiders mended (`round6/mended-raiders.md`)

Nothing here changes another mission: every new rule asks for a field of `mission.crew` (`specs/25-neak-pean-crew.js`), and their recorded runs are the same (35 of 39; `pheh` differs from where it walks on into this road, `falseNaga` in its pictures). **The recorded runs of `neakPean`, `neakPeanCoop` and `pheh` change.**

- `sim/brains/enemy/`: new `turns.js` (who may strike), `line.js` and `line-order.js` (how the others wait), `flank.js` (the leap over the hero); a call or a word in `think-enemy.js`, `melee.js`, `slinger.js`, `twins.js`, `last-one.js`, `climb.js`, `come-down.js`
- `sim/fighters/{separate,update-fighter}.js` (room between them), `sim/step.js`, `sim/combat/{hit-reaction,knock-out}.js` and `sim/stage/revive.js` (what a bearer lets go of when he is knocked down), `sim/hazards/leap-down.js` (lands without a blow while two strike)
- `sim/fx/{loose-gear,kept-gear}.js`, new `sim/fx/beside-bearer.js`, `data/gear-pieces.js`: a loose piece stops at its lower corner and tips over
- `sim/shield-frames.js` has `lookOf` now, out of `sim/enemy-animation.js`; `data/enemies/neak-pean-sheets.js` (`wornOf`, the cracked board's hop and rush)
- the Prow Bearer's own: `data/enemies/types/prow-raiders.js`, `data/enemies/moves/prow-moves.js`, `sim/bosses/prow-cues.js`, `data/enemies/atlas/prow*.js`
- the reeds, every zone: `sprites/fx/npReed.png` (24 frames), new `sim/hazards/reeds.js`, `sim/hazards/go-under.js`, `render/fx/lurkers.js`, `data/fx-sprites-road-shots.js`; the first reed of `specs/25-neak-pean-causeway.js`; one word in `gallop-boarding.js`
- `sprites/fx/npKnife.png`; the `README.md` of `sprites/fx` and `sprites/enemies`
- tests: new `unit/sim/brains/{turns,line,flank,climb-crew}`, `unit/sim/leap-down`, `integration/sim/river-crew-turns`, `support/river-crew.js`
- cutters: `np_prow{,_cut,_poses,_strips,_board,_inks,_start}.py`, `np_crew_knife.py`, `np_crew_reed.py`. After `np_prow.py` run `tools/pack_enemy_sheets.py prow`
- gone to `scratchpad/unused/r6-raiders/`: `npKnife-round5.png`, `npReed-round5.png`

## Round 6, the leftovers of the scenes (`round6/finished-scenes.md`)

Nothing here changes another mission: the shared code below asks for a field only this mission writes.

- `render/scene/clear-water/{shoals,draw-clear}.js`: a shoal with `shows` is seen by so much over the water's tint too (`drawShoalsOver`); written only in `data/backdrops/neak-pean-drowned.js`. `shoals.test.js` has one case more
- `render/fighters/false-naga-foam.js`: the ring in the open pool goes through `drawInLake`, so the island's stones hide it; one case more in its test
- helpers of this mission: `data/backdrops/neak-pean-air-small.js` (`litter`: the leaves of a group turn at one pace, each from another picture on), new `test/unit/data/neak-pean-leaves.test.js`; `neak-pean-air-conduit.js` (its drops have `drift: 1`; one case more in `neak-pean-air.test.js`); `neak-pean-air-pools{,-fish}.js` (`BARBS_OVER`, `SWALLOWS` on the `back` plane); `neak-pean-air-causeway.js` (`cw-silver` gone, a shoal of four in `neak-pean-drowned.js` for it)
- `specs/25-neak-pean-edge.js`: the basket on the stilt walk is a jar (one blow, three coins). **The recorded runs of the mission may change.** `specs/25-neak-pean-causeway-stone.js`: one slope more, only seen
- pictures: `conduit-hall`, `dress/{pool-way-blocks,ox-cart-jars,ed-hide-canoe}`, `decks/npEdgeSluice128` (by hand, `touch/`)
- `np_touch.py`: `lay_again(assets)`, called at the end of `np_zone_pools.py`, `np_zone_island_pedestals.py`, `np_small_breakables.py`, `np_rides.py` and `np_zone_causeway_water_life.py`, so no repair is lost after them. `check` names a note without a picture and goes on
- `np_kits_shade.py` draws only the shapes of `np-drain` and lays the Conduit's painting over them itself; `np_kit_shade_{backs,backs_stone,niches}.py` are gone. `np_zone_causeway_water_life.py` cuts only the carp: it would have laid older rings over those of `np_water_rings.py`
- gone to `scratchpad/unused/r6-finish/`: `dress/cw-silver-{0..3}.png`, those scripts, the notes `touch/` of `cw-silver-*`, `reeds-mid-*`, `np-carp-5`, `np-carp-back-5`

## Round 7, the raiders (`round7/mended-raiders.md`)

Other missions play the same: every new rule asks for a field of the river crew. **The recorded runs of Neak Pean change.**

- `sim/fighters/physics.js`: `TUMBLE_GRAVITY` is exported, nothing else
- `sim/brains/enemy/think-enemy.js`: one walking in takes `paceEntry` (1 for all but the first Prow Bearer, `braced.js`); `hop.js`: `hop` and `leap` ask `takesLeap` first
- `sim/hazards/lurkers.js`: a lurker bursts when `claimLeap` lets him; `sim/stage/crew.js`: `claimLeap`, and `joinCrew` gives a raider the road's `timelines`
- `sim/enemy-animation.js`: a move is drawn with the road's `timelines` over it, and a walk may have a `walkPace` of its own
- this mission's own: `braced.js`, `fx/{kept-gear,beside-bearer,loose-gear}.js`, `data/gear-pieces.js`, `specs/25-neak-pean-crew.js` (`divesApart`, `timelines`), `scripts/np_crew_knife.py`, `sprites/fx/npKnife.png`
- tests: new `test/unit/sim/brains/braced.test.js` and `test/unit/sim/stage/crew.test.js`; one case more in `fx/kept-gear.test.js`

## Round 7, mending the Island (`round7/mended-island.md`)

Nothing here changes another mission: the new fields are asked for by this mission only.

- `render/ride/raft-sinks.js` (only this mission's raft `sinks`): `quench` puts the lamp out, the rings go with the raft, `grown` is a list. Its test has two cases more
- `render/ride/ride-life.js`: a lift whose art says `daylight: false` has no light laid over the screen's top as it arrives; without it all is as it was. One case more in its test
- `art/painted-themes/neak-pean.js`: the ride colour `daylight` is gone, nothing asks for it any more
- this mission's own: `data/backdrops/neak-pean-{well,well-head,air-island,air-island-life}.js`, new `neak-pean-air-island-spring.js`, `render/scene/ambient/np-island/{index,spring,dusk-tree}.js`, new test `unit/render/ambient/np-island-spring.test.js`
- pictures of the ride: `ride/np-well-curb.png` (200 wide now) and `ride/np-well-sinks-*.png` (np_zone_island_well.py, after np_zone_island_stone.py)
- cutters: new `np_zone_island_spring.py`; changed `np_zone_island_{temple,masonry,pedestals,well}.py`
- not changed: `np_zone_pools_stones.py` cuts the small sanctuary of the Pools from `il-sanctuary.png` still

## Round 7, mending the False Naga (`round7/mended-snake.md`)

Nothing here changes another mission. **The recorded runs of Neak Pean change** (the leap's clock, the bite that turns into the peck, the vents, the end).

- `data/enemies/false-naga-sheet.js`: strips `leap 10, end 8`, `FALSE_NAGA_LIES` to frame 7; sheet, `packed/falseNaga.png` and `data/enemies/atlas/falseNaga.js` made again. All other strips are pixel for pixel as they were
- `data/false-naga-fx-sprites.js`: `falseNagaFlash`, `falseNagaFire`, `falseNagaJet` new; `falseNagaBlow`, `falseNagaSteam`, `falseNagaBurst` have new frames. Their names in `test/regression/bugs/boss-art-pixel-art.test.js` and `assets/sprites/fx/README.md`; the snake's words in `assets/sprites/enemies/README.md`. `blast.png`, which two are cut from, is as it was
- this mission's own: `data/enemies/moves/false-naga-{leaps,bites}.js`, `sim/bosses/false-naga-{leap,bite,cues,breaks,end,end-frames,freed,rest,vents,water}.js`, `sim/hazards/false-naga-wave.js`, `render/fighters/false-naga-{breath,over-lake}.js`, `render/fx/false-naga-slabs.js`
- cutters: `np_false_naga_{blow,burst,strips,held,measure,cut}.py`, `np_false_naga.py`, new `np_false_naga_fire.py`
- gone to `scratchpad/unused/r7-snake/`: the paintings `x-leap-*`, `x-sink`, `x-steam`, `x-steam-2`, the old strips and the old steam

## Round 7, mending the Conduit and the ride up the well (`round7/mended-conduit.md`)

Nothing here changes another mission. **The recorded runs of Neak Pean change** (a second raider on the raft, when the ride waits, one carp's gift).

- this mission's own: `specs/25-neak-pean-exits.js` (only `GIFTS` and `CONDUIT_EXIT`), `specs/25-neak-pean-conduit-dress.js`, `data/backdrops/neak-pean-{well,ride-parts,air-conduit,air-conduit-light,air-conduit-falls,dress-conduit}.js`; `trickle` of `neak-pean-ride-parts.js` is gone, nothing asked for it any more
- cutters: new `np_rides_{throat_foot,joint,raft_whole}.py`, `np_zone_conduit_niches.py`; changed `np_rides_{bed,throat,lap,well,chamber,raft,drum}.py`, `np_water_overflow.py`, `np_zone_conduit_{wall,roothall,flames,fore,falls}.py`, `np_small_conduit.py`; `np_water_falls.py` has one reader more (`poured`)
- the hand repairs of `np-well-throat` and `np-well-shaft` are notes on the source now: `touch/sources/{throat,well}.json`
- tests: `unit/data/neak-pean-rides.test.js` (one case more), `integration/sim/neak-pean-rides.test.js`
- gone to `scratchpad/unused/r7-conduit/`: `dress/cz-torch-*`, `dress/cz-torch-face-*`, `fx/conduit-warm-{side,face}-*`, their notes, `np_small_lamps.py`

## Round 7, the Four Pools (`round7/mended-pools.md`)

Nothing here changes another mission. **The recorded runs of Neak Pean change** (where the four raiders land on the cradle).

- the Conduit's: `scripts/np_zone_conduit_day.py` (`before_it`: the beam `fx/conduit-day-sump-0` keeps off the earth that hangs from the hoist's shaft; run it after `np_rides.py hoist`) and one line of `specs/25-neak-pean-conduit-dress.js` (`cz-roots-64` hangs 3 px higher)
- `specs/25-neak-pean-exits.js`: `np-hoist-mouth` stands at 104, as it is 32 px high now; `CRADLE_LEAP`, for the cradle's two fights only
- `scripts/np_water_looks.py`: the first rows of the pools' own `clear-depth`, no other zone's
- new `scripts/np_rides_ragged.py`; `np_rides_{hoist,craft,gallery}.py`
- `dress/pl-pads-b` is gone (`scratchpad/unused/r7-pools/`), with the hand repairs `touch/` of `np-hoist-mouth`. `dress/pl-lily-bloom` stays: the Conduit uses it
- `np_zone_pools.py garden` cuts `pool-fish-brown-*` from the causeway's `cw-carp-*`, which are others now, and their hand repairs no longer fit: the four pictures in the game are still the old, repaired ones. Whoever runs `garden` puts them back or mends the new ones

## Round 7, mending the Causeway (`round7/mended-causeway.md`)

Nothing here changes another mission: the clear water's fish are only in this mission's data (`data/backdrops/neak-pean-drowned.js`). **The recorded runs of `neakPean` and `neakPeanCoop` may change**: the first crate of the Causeway and the stone sledge stand elsewhere (`specs/25-neak-pean-causeway.js`), and the last wave behind the sledge is told by a frog, no longer by the egret.

- `render/scene/clear-water/`: new `shoal-places.js` (the three loose shapes of a shoal and each fish's own small sway); `shoals.js` asks it where each fish is and which painted kind it is, and holds no places of its own now; `clear-art.js`: `shoal-fish` has 12 pictures (was 8)
- `data/backdrops/neak-pean-drowned.js`: every zone's shoals have three or four fish and a `shape`; none is left under the Causeway's quay and in the emptied pool (`specs/25-neak-pean-pools.js`); `neak-pean-air-pools-fish.js`: one barb, not a row
- `data/backdrops/neak-pean-scene-causeway.js` (`cutAt: GIANT`) and `neak-pean-scene-pools.js` (`fade: 'ends'`, `uncut`): the border of the lake and the wood, see `round7/border.md`
- `specs/25-neak-pean-tells.js`: `FROG_TELL` is exported, and `hide` takes a tell as its third argument (the egret's when none is given)
- tests: new `shoal-places.test.js`; `shoals`, `draw-water`, `neak-pean-drowned` (three or four fish, no two shoals of one shape side by side), `neak-pean-scenes-temple` (the giant's trunk is solid where the lake ends), `support/clear-art.js`
- cutters: `np_water_fish.py` (the slim fish, `shoal-fish-8` to `11`), `np_zone_causeway_{props,covers,boathouse,boatlamp,lake,tree}.py`, new `np_zone_causeway_boat.py`, `np_dress_water.py` (no `sunk-post`); the notes in `touch/` of `cw-poles`, `cw-lamp-post`, `cw-boathouse` and `cw-shore-tree` are the same repairs on the new tones
- gone to `scratchpad/unused/r7-causeway/`: `dress/{sunk-post,cw-mooring,cw-rise-4,cw-rise-5}.png`, the old `cw-sunk-lintel.png` and `cw-rise-*`, `np_zone_causeway_mooring.py`, the notes `touch/` of `cw-mooring` and `cw-sunk-lintel`, and the cutters as they were

## Round 7, mending the Gallop (`round7/mended-gallop.md`)

Other missions play and look the same: each hook asks for a field that only this mission sets. **The recorded runs of Neak Pean change** (one limb in a ride, where the log raft lies, where bow boarders land, gear that slides off).

- `render/fighters/loose-gear.js`: `drawGear` is exported; gear that is `afloat` is not drawn there but with the lake
- `sim/fx/beside-bearer.js`: gear with `within` stays inside that part of a short deck
- `sim/hazards/raider-boats.js`: a boat's kind may have `seats` for its crew; without it they stand spread as before
- `render/scene/clear-water/{draw-clear,lake-bed}.js`: `clear`, how much of a lake's floor is seen; 1 but while the False Naga passes
- this mission's own: `data/gallop-{run,scenery,fight,people,boats,boarding,passers,plunges}.js`, `data/backdrops/neak-pean-scene-gallop.js`; new `sim/gallop/{gear,tumbles}.js`, `render/scene/gallop/afloat.js`; changed `sim/gallop/{index,astern,isle,limb,stranded,leaps,leaps-aboard,balaha-comes}.js`, `render/scene/gallop/{draw-gallop,plunges,limb-tree,people,swimmers,horse,garland,pullers,thatch}.js`
- tests: new `unit/sim/gallop/{gear,tumbles,isle}.test.js`, `unit/render/scene/gallop/{plunges,afloat}.test.js`; cases more in `unit/sim/gallop/{astern,limb,boarders,leaps}.test.js`, `unit/render/scene/gallop/{passers,draw-gallop,thatch,limb-tree,people}.test.js`, `unit/render/scene/clear-water/lake-bed.test.js`
- cutters: new `np_gallop_palms.py`; changed `np_gallop_{covers,sky,raft}.py`, `np_layers_water_gallop.py`
- pictures: `sprites/lake/np-covers.png` (second frame only), `sprites/boats/np-raft.png`, `backdrops/neak-pean/gallop-{trees,far,plate,shore}.png`. The old ones lie in `scratchpad/unused/r7-gallop/`

## Round 7, mending the Edge (`round7/mended-edge.md`)

Nothing here reaches another mission. No rule of the fight, no cover's size or place is changed.

- `data/backdrops/neak-pean-scene-gallop.js`: first layer `MORNING`, the Edge's plate over the Gallop's own sky and lake until the raft is under way (see `round7/border.md`)
- `np_layers_water_gallop.py` `trees()` and `gallop-trees.png`: the wooded islet stands at column 425, was 262
- `dress/ed-glow-lamp` is four pictures now (`ed-glow-lamp-0` to `3`), live; new `dress/ed-hearth-*`, `ed-hearth-glow-*`, `ed-leaf-*`, `ed-ripple-*`, `ed-drip-far-*`. If one of them is looked for by its old name in the join, take the entries of `neak-pean-dress-edge.js` and `neak-pean-air-edge*.js` whole
- cutters: new `np_zone_edge_{flames,ledge,leaves}.py`; changed `np_zone_edge{,_sky,_front,_ditch,_things,_light,_props,_shade,_sluice,_lake}.py`
- hand repair: 47 pixels more in `touch/` of `ed-dyke-c`
- gone to `scratchpad/unused/r7-edge/`: `edge-reveal.png`, `edge-isle.png`, `dress/ed-canoe-moored.png`, `dress/ed-glow-lamp.png`, the old `edge-front.png`, and the cutters as they were

## Round 7, last look, third part (`round7/last-third.md`)

Nothing here reaches another mission; all of it is the False Naga's or the Island's own.

- `render/fighters/false-naga{,-deep,-swell}.js`, `sim/bosses/false-naga-{swell,swim,leap}.js`, `data/enemies/moves/false-naga-swims.js`, `specs/25-neak-pean-island.js` (`TORN_END` 24)
- `backdrops/neak-pean/dress/is-joins.png`, cut by `np_zone_island_stone.py`; the old one lies in `scratchpad/unused/r7-third/`
- new test `unit/render/fighters/false-naga-swell.test.js`

## Round 7, the last look, first half (`round7/last-first.md`)

Nothing here reaches another mission or a rule of the fight; the recorded runs stay.

- `data/backdrops/neak-pean-drowned.js`: the Edge's lake floor begins at -128, under the land (was 128, a ruler line in the open lake); one case more in `neak-pean-drowned.test.js`
- `data/backdrops/neak-pean-air-causeway.js` with the new `dress/cw-pools-pier.png` (`np_zone_causeway_weir.py`): the foot of the Pools' own corner, its painted pixels, before the Causeway's lake. It is cut from `pool-way-corner`: cut it again if that one changes
- pictures and their cutters: `gallop-mid.png` (`np_layers_water_gallop.py`, the hut at column 640, was 470), `cw-mid.png` and `cw-near.png` (`np_zone_causeway_far.py`, `SHADED`), `dress/ed-hide-jars.png` (`np_zone_edge_props.py`), `dress/ed-glow-lamp-0` to `3` (`np_zone_edge_flames.py`, `LANTERN`)
- `touch/sprites__boats__np-raft.json`: the same 465 repaired pixels, in the darker tones of the jars, posts and basket; the picture is not changed
- the old pictures lie in `scratchpad/unused/r7-first/`

## Round 7, the last look, second half (`round7/last-second.md`)

Nothing here reaches another mission or a rule of the fight. **The recorded runs of Neak Pean change in their drawn frames only** (16 of 20, and 17 of 20 with two players; every one of the 160 samples of the fight is the same with and without this change). The two fixtures of 22 December were already out of date before it, in all samples.

- the reeds, every zone: `sprites/fx/npReed.png` (24 frames of 40 x 36), its entry in `data/fx-sprites-road-shots.js`, `REED_HIGH` 27 in `render/fx/lurkers.js` (was 22, only for a road with `reedLook`), `np_crew_reed.py`
- `backdrops/neak-pean/pool-stand.png` (`np_zone_pools_stones.py`, from `il-nagas`), `ride/np-cradle-jade-*.png` (`np_rides_craft.py`), `dress/cz-stone.png` (`np_zone_conduit_lip.py`), `dress/pool-fish-brown-0` to `3` (`np_zone_pools_garden.py`)
- `specs/25-neak-pean-conduit-dress.js`: `pl-lotus-flat` at 677, was `pl-lily-bloom`
- gone to `scratchpad/unused/r7-second/`: `dress/pl-lily-bloom.png` with its entry in `neak-pean-dress-pools-water.js`, the notes `touch/` of it and of the four `pool-fish-brown`, the old pictures and the cutters as they were
