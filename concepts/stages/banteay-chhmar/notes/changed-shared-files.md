# Shared files changed for Banteay Chhmar

For whoever merges the branches. Paths are under `apps/web/games/steel-and-dust-2/`. PD = Phnom Da
(`.claude/worktrees/vigilant-bardeen-a18cf5`), NP = Neak Pean (`.claude/worktrees/neak-pean`). All three are cut from `745beed1`, and
PD and NP were still being changed when this was copied: PD at 14:06 to 14:16, NP at 14:16, on 2026-12-22.

**The engine in our tree = PD's, byte for byte, with NP's general parts hung on it at the hooks below.** No file of either
mission, its boss, its door or its scenes is here. Every other builder adds the shared files of his own part at the end.

Sections 1 to 6 tell of the first branch, `banteay-chhmar`, before the engine was in `steel-and-dust-2`. Some files
they name are not in this tree. The boss is now the Hive Titan (`made-hive-titan.md`).

## 1. The short way to merge

1. Merge PD, then NP, then ours. For a file in no table below, take PD's: ours is a copy of it.
2. PD wrote its flood drawing anew (one sheet for a look, `water-sheet.js`, `flood-looks.js`). NP's clear water, and Phnom Banan's branch,
   still stand on the older one (`flood-art.js` with a picture a frame, `flood-near.js`). **The two do not fit together as they are.** Section 3 is
   how they do here; take our files of that section for the merged game, and give NP's `clear-water/` files the same imports.
3. Everything in section 2 is small and made at the place NP has it.

## 2. Hooks made by hand

| File                                                                                                    | What was added to PD's                                                                                                                                               | Same as NP?                                                                                               |
| ------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| `src/render/tiles/strip-looks.js`                                                                       | `mat: pictureOf(kit.mat)`                                                                                                                                            | yes                                                                                                       |
| `src/render/tiles/strip-rims.js`                                                                        | pieces come from `runCellOf(look, piece, { column, top })` instead of `stripCellOf`; PD's `tops` still come first                                                    | yes, beside PD's newer `tops`                                                                             |
| `src/render/tiles/tile-kits.js`                                                                         | `mat` loaded beside a kit and counted in `kitPictures`                                                                                                               | yes                                                                                                       |
| `src/data/missions/terrain.js`                                                                          | a platform's `art` is kept                                                                                                                                           | no: NP keeps it in `deckExtras`, which with PD's `tread` is over the lint's complexity                    |
| `src/render/scene/zone-scenes.js`                                                                       | `airBehind` and `shown` of a layer, in `drawPlaced`                                                                                                                  | in part: NP's raft at a gallop (`drawRuns`, `passedBy`) and its lifts' `hung` are not here                |
| `src/render/scene/ambient/loops.js`                                                                     | `shareCome` thins a loop out by the layer's `share`                                                                                                                  | yes                                                                                                       |
| `src/data/missions/floods.js`                                                                           | `basins`; `levels` may be left out; `look`, `still`; no wave in a basin holds the zone's water down; a basin comes before its zone's water in `floodAt` and `nextTo` | the same rules on PD's newer file; the fields of its look come from our `src/data/missions/clear-look.js` |
| `src/sim/hazards/flood-rise.js`                                                                         | basins filled and settled apart from the levels                                                                                                                      | yes                                                                                                       |
| `src/render/scene/flood/flood-art.js`                                                                   | `clearWater: true` loads the clear water instead                                                                                                                     | no, section 3                                                                                             |
| `src/render/draw-world.js`, `src/render/draw-scene.js`                                                  | the water's planes come from `clear-water/draw-water.js`; `drawNearFlood` before `drawNearAir`                                                                       | no, section 3                                                                                             |
| `src/render/scene/boats.js`                                                                             | no mirror over a hull one sees under the water (`isMirrored`)                                                                                                        | yes                                                                                                       |
| `src/data/lake-washes.js`, `src/data/lake-sprites.js`, `src/data/fx-sprites.js`, `src/art/fx-colors.js` | the `jade` wash, its sprites, `jadeSplash`, `jadeFoam`                                                                                                               | yes, without what is NP's own                                                                             |
| `src/sim/stage/spawn-enemy.js`                                                                          | `noEntryOverWalls` on a mission                                                                                                                                      | yes                                                                                                       |
| `src/data/enemies/atlas/index.js`, `enemy-moves.js`, `enemy-sprites.js`, `enemy-types.js`               | the diver, the poler and the oarsman                                                                                                                                 | PD's lines without the Yeak's                                                                             |

**Two calls that break older phones are mended here and not yet at their owners.** `.at()` came in Chrome 92, and
`test/regression/bugs/older-phone-built-ins.test.js` fails on it:

- `src/render/scene/ambient/hide-tell.js` line 11 at PD: `BODY.at(-1)`, here `lastOf(BODY)`.
- `src/render/scene/clear-water/shoals.js` line 88 at NP: `beats.at(step)`, here an index that also takes the negative steps of
  the road's first second.

These hold NP's hooks too and were exactly NP's files when this was written (other builders of ours add to some of them): `src/data/missions/moats.js`, `src/sim/reset-run.js`, `src/sim/step.js`,
`src/sim/hazards/flood-shore.js`, `src/sim/hazards/lurkers.js`, `src/render/scene/lake-life.js`, `layer-warp.js`, `cover-tells.js`, `zone-scenes-load.js`,
`src/render/tiles/tile-decks.js`, `tile-taking-off.js`.

New from NP, byte for byte: `src/render/tiles/strip-mats.js`; `src/render/scene/layer-air.js`, `layer-stir.js`, `cover-flush.js`; `src/data/basins.js`,
`src/data/missions/basins.js`, `basins-layout.js`; `src/sim/hazards/basins.js`, `basin-shore.js`; `src/data/clear-water-sprites.js`;
`src/art/clear-water-colors.js`; `src/render/scene/clear-water/clear-beds.js`, `line-cuts.js`, `weirs.js`; the pictures `np-fish`, `np-spray`,
`np-wake` and `jadeSplash`; their tests. Two of them name a part we left at NP (`npLife` in a comment of `layer-air.js`, the colours of `np-refill` in
`clear-water-colors.js`): kept, so that the files stay the same.

**The three raiders are in.** The task was to leave them out unless that breaks things. It does: the tests of the lift's fights, of the ambush
out of the water and of the flood use them, and the diver is the only one who can come out of the water. PD and NP have them alike. No
road of ours meets them unless its spec names them.

## 3. Clear water on PD's flood

`src/render/scene/clear-water/` holds NP's folder and four files of our own, which carry what NP's files took from the older `flood/`:

| Ours             | Takes the place of NP's                                                                               |
| ---------------- | ----------------------------------------------------------------------------------------------------- |
| `water-art.js`   | `flood/flood-art.js` (the pictures a frame at a time, `LINES`, `sheetOf`, `loopFrame`, `playedFrame`) |
| `water-marks.js` | `flood/flood-marks.js`                                                                                |
| `water-near.js`  | `flood/flood-near.js`                                                                                 |
| `water-far.js`   | the far water in `flood/flood-sheets.js`                                                              |

`clear-art.js`, `clear-line.js`, `clear-mirror.js`, `clear-sheets.js`, `draw-clear.js`, `lake-bed.js` differ from NP's in their imports.
`draw-water.js` picks: a backdrop that loaded clear pictures is drawn by `draw-clear.js`, every other by PD's `flood/draw-flood.js`, call for call
(`test/unit/render/scene/clear-water/draw-water.test.js`). PD's silt has no water in the front plane, so `drawFloodNear` draws nothing for it.

## 4. Tests

- Tests of PD's that ran on its mission run here on roads of our own: new `test/support/{block-grid,canal-road,wader-game,plain-water-art}.js`, changed
  `test/support/{basin-road,clear-art}.js`; new `test/integration/render/strip-lab.test.js`, `test/unit/data/bridge-planks.test.js`,
  `test/unit/render/fighters/wader.test.js`, `test/unit/sim/{wader,yielding,flotsam}.test.js`. At the merge PD's own do the same work: keep either.
- Changed so as not to need a mission that is not here: `test/integration/sim/{basin-run,surface-ambush}`, `test/integration/dev/tour/ride-preview`,
  `test/regression/bugs/ferry-log-hop`, `test/unit/data/{basins,floods,mission-enemies,missions,moves}`, `test/unit/sim/{arena-bounds,posts}`,
  `test/unit/sim/stage/spawn-enemy`, `test/unit/render/fighters/wade-ring`, `test/unit/render/scene/clear-water/{clear-art,clear-sheets,draw-water}`.
- `test/unit/render/scene/flood/flood-art.test.js`: it counted a silt road's pictures for every road with a flood; a clear one has 193, so it now
  asks only that all are on disk.
- `test/regression/fixtures/`, `pheh`: his fight replays to the last tick. From his fall on the run differs, as he is no longer the last boss
  and it walks on into the next mission. PD and NP change it for the same reason: record it once, after the last merge.
- At the merge take PD's `moves.test.js` (ours leaves out the Yeak's eight moves) and, in `missions.test.js` ("meet every enemy type"), take out our
  `Object.keys(RIVER_RAIDERS)` once a road meets them.
- Not touched, they still count twenty missions: `props-layout`, `lake-obstacles`, `lakes`, `landings`. They are the wiring's.

## 5. What moved at PD after the copy

Seen at 15:15. Ours is older here: **take PD's**.

- `src/data/missions/layout.js`, `src/sim/fighters/arena-bounds.js`: `heroesTo` is gone again. No spec of ours may use it.
- `src/render/fighters/wading.js`, `src/render/draw-fighters.js`: the mark of a wading boss moved to a file of its own, `wader-mark.js`.
- `src/render/scene/ambient/swimmers.js`: `nearer` and `rides`, for what swims nearer to the viewer.
- `src/sim/hazards/spouts.js` (`roomFor`), `src/render/fighters/enemy-fighter.js` (a gold edge on a blow his armour takes).
- `src/data/boats.js` (`pdFerryDusk`), `src/data/road-prop-sprites.js`, `src/render/scene/boats.js`, `boat-dusk.js`, `ambient/loops.js`, `src/data/lake-hazards.js`,
  `src/sim/hazards/breakables.js`; two pictures `pd-stage-*-lashed.png`. NP's `np-wake.png` was painted again at 15:10.

## 6. Not done

- `docs/architecture.md`, `docs/boss-kits.md` and the lists in `assets/sprites/{enemies,fx,lake,props}/README.md`: PD and NP both write the rows for these
  parts in their branches. Here they would only be conflicts.
- The version: it goes up once, with the mission.

## 7. The strip kits' two switches (from `made-kits-light.md`)

New, ours alone: `src/render/tiles/strip-flow.js`, `src/render/tiles/strip-snug.js` and their tests. A kit asks with `ends: true` and `snug: true`; no kit of
another mission does, and without them every call is as it was.

| File                                   | What was added                                                                                     |
| -------------------------------------- | -------------------------------------------------------------------------------------------------- |
| `src/render/tiles/strip-fringe.js`     | `drawFringes` gives the undersides of a kit with `ends` to `drawFlows`; the others go to `drawRun` |
| `src/render/tiles/strip-looks.js`      | `ends: pictureOf(kit.ends)`                                                                        |
| `src/render/tiles/tile-kits.js`        | `ends-<name>.png` loaded beside a kit and counted in `kitPictures`                                 |
| `src/render/tiles/strip-back-shade.js` | `shadeTucks` after the walls' shade and after the cast shade; `shadeUnder` takes a width           |
| `src/render/tiles/strip-backs.js`      | `layTexture` hands a painted wall to `laySnugTexture` when a kit of the zone is `snug`             |

## 8. The eclipse (from `made-eclipse.md`)

New, ours alone: `src/render/scene/eclipse/`, `src/sim/stage/sun.js`, their tests, `test/support/{pixel-canvas,pixel-context,pixel-blends,lit-road}.js`. A backdrop asks with
`eclipse`; without it every call is as it was: 35 of 36 recorded runs matched with it in, and `pheh` is changed by it only where he has walked into this road (see "Checked" in the note).

| File                                                          | What was added                                                                                       |
| ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `src/render/scene/painted-backdrop.js`                        | `eclipse: loadEclipse(loaders, spec)`, null for other roads                                          |
| `src/render/scene/zone-scenes.js`                             | `drawEclipseSky` right after `drawZonePlates`                                                        |
| `src/render/draw-world.js`                                    | `drawEclipseOnRoad` right after `drawRoadAir`                                                        |
| `src/render/render-frame.js`                                  | `drawEclipseLight` in place of `drawZoneGrade` where the backdrop has `eclipse`                      |
| `src/render/scene/ground.js`, `src/render/tiles/tile-live.js` | `look.burns` and `wakes: 'passed'`: a lamp unlit till a hero comes by                                |
| `src/render/tiles/tile-stretches.js`                          | the laid stretch keeps `from`, `to`, `placed`; new `laidStretches`                                   |
| `src/render/tiles/tile-decks.js`                              | `drawDecks` split into `decksInView` and `deckSpot`, which the rims and pools use too; same calls    |
| `src/render/fighters/zone-tint.js`                            | a zone's `raiders` of `eclipse` where its scene names no `raiderTint`; `enemyTintOf` written shorter |
| `src/data/missions/zone-lights.js`                            | the kind `lamp`                                                                                      |
| `src/lib/color.js`                                            | `mixColors`                                                                                          |

## 9. The mission in the lists (wiring)

One line or one entry each, all of them named `banteayChhmar`, `BANTEAY_CHHMAR`, `hiveTitan` or `bc…`:

| File                                                                                           | What was added                                                                                               |
| ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| `src/data/missions/index.js`, `src/data/backdrops/index.js`, `src/art/painted-themes/index.js` | the mission last, its backdrop, its colours                                                                  |
| `src/data/enemies/enemy-types.js`, `boss-kits/index.js`, `src/art/boss-colors.js`              | the Hive Titan, the two quarry raiders, the three soldiers of the wall                                       |
| `src/data/doors.js`                                                                            | `banteayChhmarDoor`                                                                                          |
| `src/data/lake-sprites.js`                                                                     | `LAKE_PROP_SETS.banteayChhmar`                                                                               |
| `assets/audio/announcer/`                                                                      | `mission-26-start`, `mission-26-complete`                                                                    |
| `test/unit/data/{missions,lakes,lake-obstacles}`, `test/integration/dev/tour/autopilot`        | the mission; the bosses are asked for by their road's theme (`bossOf`) and no longer by a place from the end |

`game.json`, `package.json` and `RELEASED` are not changed: players do not get the mission yet, and the version is not raised.

## 10. The morning's dressing (from `made-dress-morning.md`)

| File                       | What was added                                                                                                                  |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `src/data/lake-sprites.js` | `BANTEAY_CHHMAR_SPRITES` spread into `LAKE_SPRITES`; `LAKE_PROP_SETS.banteayChhmar` names `bcBreakables`, `bcFence`, `bcPlanks` |

New, ours alone: `src/data/banteay-chhmar-sprites.js`; `assets/sprites/lake/{bc-breakables,bc-fence,bc-planks}.png`. The lists in
`assets/sprites/lake/README.md` are not touched.

## 11. The two quarry raiders (from `made-raiders.md`)

New, ours alone: `src/data/enemies/quarry-sheets.js`, `moves/quarry-moves.js`, `types/quarry-raiders.js`, `src/sim/bosses/quarry-cues.js`,
`src/sim/combat/crate-shield.js`, `src/sim/hazards/stone-sack.js`, `src/render/fx/stone-sack.js`. No road without these two kinds is changed by any line below.

| File                                                  | What was added                                                                                |
| ----------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `src/data/enemies/enemy-moves.js`, `enemy-sprites.js` | `...QUARRY_MOVES`, `...QUARRY_SHEETS`                                                         |
| `src/data/enemies/atlas/index.js`                     | five sheets                                                                                   |
| `src/data/fx-sprites.js`                              | `bcSack`, `bcCrateBurst`                                                                      |
| `src/data/missions/mission-enemies.js`                | a type's `otherSprites` are loaded with its road                                              |
| `src/sim/bosses/road-cues.js`                         | `...QUARRY_CUES`                                                                              |
| `src/sim/combat/apply-hit.js`                         | `meetGuard`: `breaksOnCrate` before `blocksHit`; only a type with `crate` is looked at        |
| `src/sim/hazards/shot-rules.js`, `flights.js`         | `stoneSack`                                                                                   |
| `src/sim/hazards/enemy-shots.js`                      | a shot with `arc` is lobbed, as the fire pot already was; `stoneSack` among the shots         |
| `src/render/fx/hazards.js`                            | how `stoneSack` is drawn                                                                      |
| `src/sim/enemy-animation.js`                          | a sheet with a `getup` strip plays it instead of the end of `ko` backwards                    |
| `src/sim/wall/stone-frames.js`                        | any sheet with a `block` strip shows it while a blow is turned, not the wall's soldiers alone |
| `assets/sprites/enemies/README.md`                    | a section for the two                                                                         |
| `test/unit/data/moves.test.js`                        | the nine new moves at the end of the list                                                     |

## Water, air and small life (from `made-water-life.md`)

| File                                                                | What was added                                                                            |
| ------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `src/render/scene/ambient/index.js`                                 | `...BC_AMBIENT` in the registry, and its import                                           |
| `src/data/backdrops/banteay-chhmar.js`                              | a zone air's `behind` becomes its layer's `airBehind`; `fx` is gathered with `picturesOf` |
| `src/data/backdrops/banteay-chhmar-dress.js`                        | `...WATER_PIECES`                                                                         |
| `src/data/missions/specs/27-banteay-chhmar-causeway.js`, `-moat.js` | `glints: 'glints-pale'` on the flood                                                      |

## 12. The Hive Titan (from `made-hive-titan.md`)

New, ours alone: `src/sim/bosses/hive-titan/`, `src/render/fighters/hive-titan/`, `src/render/fighters/part-of-place.js`,
`src/render/fx/hive-titan-hazards.js`, `src/sim/hazards/{hive-titan-waves,dusk-stones,hive-titan-rules}.js`,
`src/data/enemies/hive-titan-{beats,poses,sheet}.js`, `moves/hive-titan-moves.js`, `boss-kits/hive-titan.js`, `types/hive-titan.js`,
`atlas/hiveTitan.js`, `src/data/hive-titan-fx-sprites.js`, `src/data/missions/face-home.js`, `src/art/hive-titan-colors.js`,
`src/audio/live/hive-titan-sounds.js`, their tests. Nothing below changes a road without him: each asks for a field only he has.

| File                                                                                                                                                         | What was added                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| `src/data/enemies/enemy-moves.js`, `atlas/index.js`, `banteay-chhmar-sheets.js` (in `newest-sheets.js`)                                                      | his moves, atlas and sheet                                                                                                    |
| `src/data/fx-sprites-banteay-chhmar.js` (in `fx-sprites.js`), `src/audio/live/live-sounds.js`                                                                | his effects and sounds                                                                                                        |
| `src/data/missions/zone-extras.js`                                                                                                                           | `...layoutFaceHome(spec, left)`: where he floats and the gongs                                                                |
| `src/data/missions/specs/27-banteay-chhmar-sanctuary.js`                                                                                                     | `faceHome`                                                                                                                    |
| `src/sim/brains/enemy/boss.js`                                                                                                                               | a type that is `apart` thinks with `thinkHiveTitan`                                                                           |
| `src/sim/bosses/road-cues.js`                                                                                                                                | `...HIVE_TITAN_CUES`                                                                                                          |
| `src/sim/bosses/yield.js`                                                                                                                                    | a boss `apart` is ended by `hive-titan/end.js`                                                                                |
| `src/sim/stage/spawn-enemy.js`                                                                                                                               | `announceBoss` is exported; not called for a type that `callsHimself`; the card stands at `namePlace`                         |
| `src/sim/stage/surfacing.js`                                                                                                                                 | `surfaces.quiet`: no splash                                                                                                   |
| `src/sim/stage/loot-call.js`                                                                                                                                 | a comment names his end                                                                                                       |
| `src/sim/combat/boxes.js`                                                                                                                                    | `hurtBox(fighter, area)`: of a boss with `parts`, the box of the part that the area reaches; `null` while none can be reached |
| `src/sim/combat/resolve-hits.js`, `src/sim/hazards/{shot-hits,shockwaves}.js`, `src/sim/summons/strike.js`                                                   | hand `hurtBox` the area of the blow                                                                                           |
| `src/sim/combat/hit-damage.js`                                                                                                                               | `hard`: the share of a blow he takes while not exposed                                                                        |
| `src/sim/hazards/shot-rules.js`, `flights.js`, `src/render/fx/boss-hazards.js`, `hazards.js`                                                                 | `dustWave`, `duskStone`                                                                                                       |
| `src/render/fighters/wading.js`, `src/render/draw-fighters.js`                                                                                               | `drawHiveTitanBehind` before the waders; `drawPartOfPlace` draws him in his place among the fighters                          |
| `src/art/boss-colors.js`                                                                                                                                     | his ultimate's colours                                                                                                        |
| `test/unit/data/{moves,missions,enemy-strips}`, `test/unit/audio/live-sounds`, `test/integration/sim/missions`, `test/regression/bugs/boss-effects-off-grid` | his names in the lists; a boss `apart` needs no whole set of strips                                                           |
| `docs/boss-kits.md`                                                                                                                                          | entry 19, the last of the list                                                                                                |

## The waking wall and its three soldiers (from `made-soldiers.md`)

New, ours alone: `src/data/wall-soldiers.js`, `src/data/missions/wall-places.js`, `src/data/enemies/{wall-sheets,sheet-spec}.js`,
`src/data/enemies/{types/wall-soldiers,moves/wall-moves}.js`, `src/art/wall-soldier-colors.js`, `src/sim/wall/`, `src/sim/fighters/stride.js`,
`src/sim/brains/enemy/drummer.js`, `src/render/wall/`. The recorded runs of the other roads are the same tick for tick and call for call.

| File                                                                          | What was added                                                                                                         |
| ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `src/data/enemies/enemy-sprites.js`                                           | `sheet()` moved to `sheet-spec.js`; `...WALL_SHEETS`                                                                   |
| `src/data/enemies/atlas/index.js`, `enemy-moves.js`                           | the three sheets; `...WALL_MOVES`                                                                                      |
| `src/data/missions/hazards-layout.js`, `layout.js`                            | a zone's `wallPlaces` and `soldiersGoHome`                                                                             |
| `src/data/missions/mission-enemies.js`                                        | a carved soldier's sheet is loaded with the road, also where no wave names him                                         |
| `src/sim/hazards/road-hazards.js`                                             | `wallPlaces`, `wallPeace`, `updateWallPlaces`                                                                          |
| `src/sim/stage/zones.js`                                                      | a wave's soldier wakes in the wall (`wakesInWall`); `holdsTheRoad` keeps the road shut until one walking home is there |
| `src/sim/combat/knock-out.js`                                                 | a type that `goesHome` kneels instead of dying                                                                         |
| `src/sim/combat/guard.js`, `block-hit.js`                                     | `shieldRest`: a shield that turns one blow and is then down for a while                                                |
| `src/sim/combat/apply-hit.js`                                                 | nobody hits a soldier in the stone or on his way home                                                                  |
| `src/sim/fighters/state-update.js`, `physics.js`, `terrain-motion.js`         | the same two are moved by `sim/wall/`, not by the ground                                                               |
| `src/sim/fighters/update-fighter.js`                                          | counts down `shieldRest` and `quickened`; `keepStride`                                                                 |
| `src/sim/enemy-animation.js`                                                  | a sheet with `stride` picks its walk frame by the way gone, so feet do not slide; `ownFrame`                           |
| `src/sim/brains/enemy/think-enemy.js`, `movement.js`, `melee.js`              | a type that `drums` has the drummer's brain; the `quickened` are faster; `secondMove`                                  |
| `src/sim/brains/enemy/hop.js`                                                 | a `heavyFooted` raider leaps low and fast                                                                              |
| `src/sim/bosses/road-cues.js`                                                 | `...WALL_CUES`                                                                                                         |
| `src/render/draw-world.js`                                                    | `drawOnWalls` holds what was `drawFloodOnWalls` and the wall's places; `drawHomeward`                                  |
| `src/render/draw-fighters.js`, `fighters/draw-fighter.js`, `enemy-fighter.js` | a soldier in the stone or gone as light is not drawn here; `isLeavingAlive`; `drawStoneGlow`                           |
| `test/unit/data/moves.test.js`, `test/unit/sim/{guard,hop}.test.js`           | the five moves; the resting shield; the low leap                                                                       |
| `src/data/missions/specs/27-banteay-chhmar-{gallery,heart}.js`                | the places and `soldiersGoHome`; keep covers and dressing off the carvings (12 w each side of a place)                 |

## The moat's boats (from `made-boat.md`)

Each is a small hook to files of the boats' own (`data/boats-banteay-chhmar.js`,
`sim/hazards/{war-boat,crossing,boat-niches}.js`, `render/scene/bc-boats/`); without such a boat
on the road each behaves as before.

| Shared file                                                                    | The hook                                                                                |
| ------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| `src/data/boats.js`                                                            | `...BANTEAY_CHHMAR_BOATS` in `BOAT_KINDS`                                               |
| `src/sim/hazards/boats.js`                                                     | `awaitingHeroes` on the boats made; `mayCastOff` in `castOff`; `updateWarBoat`          |
| `src/sim/hazards/boat-motion.js`                                               | a boat's own `speed`; `nearestConvoyBoat` passes over an `absent` one                   |
| `src/sim/hazards/raider-boats.js`                                              | a kind's `arriveSpeed`, `leaveSpeed`; `stays` until its raiders are gone; `placeNiches` |
| `src/sim/hazards/raider-boat-launch.js`                                        | a kind's `lane`; `withNiches`, `takeNiche`                                              |
| `src/sim/hazards/boat-wreck.js`                                                | a `stone` boat does not sink                                                            |
| `src/sim/stage/zones.js`                                                       | waves come by `roadReached`; the zone is not left while `stillCrossing`                 |
| `src/render/scene/boats.js`                                                    | a `drawn` kind is drawn by `STONE_BOATS`; `loadStoneParts` into `sheets.parts`          |
| `src/render/scene/boat-lanes.js`                                               | `drawGatePanel` behind every hull                                                       |
| `src/render/scene/boats-under-way.js`                                          | an `ownWater` boat leaves no engine wake                                                |
| `src/data/backdrops/banteay-chhmar-air-moat.js`, `scripts/bc_layers_islets.py` | the drowned tower and its egrets 52 columns on, into the crossing's quiet               |
| `test/integration/sim/banteay-chhmar-ways.test.js`                             | the moat tests wait for the boat to moor                                                |

## 13. The west gate and the crickets (from `made-door-cards.md`)

New, ours alone: `src/data/bc-gate.js`, `src/render/scene/props/bc-gate.js`, `src/sim/stage/gate-day.js`, `src/audio/live/weather/crickets.js`,
their tests, `assets/sprites/props/doors/banteay-chhmar-gate.png`.

| File                                             | What was added                                                |
| ------------------------------------------------ | ------------------------------------------------------------- |
| `src/data/doors.js`                              | `banteayChhmarDoor`'s own measures in place of the stand-in's |
| `src/render/scene/props/prop-sprites.js`         | `gate: loadGatePicture(...)` among the sheets                 |
| `src/render/scene/props/index.js`                | `drawProps` takes `game` and ends with `drawGate`             |
| `src/render/draw-world.js`                       | hands `game` to `drawProps` (no line added)                   |
| `src/render/fighters/doorway.js`                 | `drawGate` after the door is drawn over a hero in its hole    |
| `src/sim/step.js`                                | `cueGateDay` after `cueSummary`                               |
| `src/audio/live/weather.js`, `weather/levels.js` | the `crickets` level and its chirps                           |
| `assets/sprites/props/README.md`                 | a paragraph on the gate                                       |

## The Numbering Yard (from `made-zone-yard.md`)

| File                                                               | What was added                                                                                                |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------- |
| `src/data/missions/hazards-layout.js`                              | a zone's `swingBlocks`                                                                                        |
| `src/sim/hazards/road-hazards.js`                                  | `swingBlocks` made and updated                                                                                |
| `src/render/draw-world.js`                                         | `drawSwingBlocks` before the road's props; two reads of `mission` joined into one line, for the file's length |
| `src/data/backdrops/banteay-chhmar-decks.js`                       | `bcRopeSlab48` is walked 20 rows down its picture (its sling stands over it)                                  |
| `src/data/backdrops/banteay-chhmar-flecks.js`                      | the yard's two patches of crescents lie on the sand and on the heap's foot                                    |
| `assets/…/decks/bcStackWalk112`, `bcStackWalk96`, `bcRopeSlab48`   | redrawn under their names                                                                                     |
| `assets/…/dress/ya-*`, `yard-{heap,mid,near,front}.png`            | removed: nothing named them any more                                                                          |
| `test/integration/sim/banteay-chhmar-ways.test.js`                 | the second stacks end a block earlier                                                                         |
| `test/unit/data/banteay-chhmar-dress-eclipse.test.js`              | `yd-swing` hangs, in place of the `ya-` pieces                                                                |
| `concepts/…/chatgpt/{mason-things,hanging-things,village-dog}.png` | copied in, the sources of `yd-*`                                                                              |

## Zone gallery (the Carved Gallery's scene)

Only additions, but for the gallery's own rows:

- `src/data/backdrops/banteay-chhmar-dress.js`: spreads `GALLERY_MORE_PIECES` (`banteay-chhmar-dress-gallery-more.js`).
- `src/data/backdrops/banteay-chhmar-decks.js`: `bcGalleryVault112`, `bcGalleryStage128`.
- `src/data/backdrops/banteay-chhmar-flecks.js`: the gallery's groups lie flat on its new floors.
- `src/data/backdrops/banteay-chhmar-drowned.js`: the gallery's `things`.
- `src/data/missions/specs/27-banteay-chhmar-tells.js`: covers `heap` and `duskCrates`.
- `test/integration/sim/banteay-chhmar-ways.test.js`: the gallery's rows for the vault and the stage.

No engine file was changed. The gallery's birds use a layer's `airBehind` with `bcFlight`; `layer-air.js` says only pictures may be
asked for there, and `bcFlight` is one (it takes no colour).

## The Long Causeway's scene (from `made-zone-causeway.md`)

| Shared file                                                                                                                                 | The hook                                                                                                                       |
| ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `src/data/missions/tile-layout.js`, `src/render/tiles/auto-grid.js`, `strip-ground.js`                                                      | a hollow's fifth element `{ plain: true }`: the kit hangs no stones and no moss under it, as an arch of the dress stands there |
| `src/data/missions/planks-layout.js`, `src/sim/hazards/falling-planks.js`, `src/render/scene/lake-props.js`                                 | `fallingPlanks: [[middle, rise, 'boards']]`: a sheet of their own, by its name in the road's `LAKE_PROP_SETS`                  |
| `src/data/lake-sprites.js`, `src/data/banteay-chhmar-sprites.js`                                                                            | `boards: 'bcBridgeBoards'`                                                                                                     |
| `src/data/backdrops/banteay-chhmar-dress.js`, `banteay-chhmar-decks.js`                                                                     | `...CAUSEWAY_MORE_PIECES`; the deck `bcLookout64`                                                                              |
| `src/data/backdrops/banteay-chhmar-drowned.js`, `banteay-chhmar-flecks.js`                                                                  | the causeway's own lists: the carved slabs and the woven trap are gone, the flecks lie under its trees                         |
| `test/unit/data/{bridge-planks,tile-layout}.test.js`, `test/unit/sim/falling-planks.test.js`, `test/unit/render/tiles/strip-ground.test.js` | a test each for the two hooks                                                                                                  |

## Other shared files

| File                                                                                               | What changed, and why                                                     |
| -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `dev/tour/src/autopilot/drive.js`                                                                  | the walk to the door after the win is not counted as being stuck          |
| `src/data/lake-prop-sets.js`                                                                       | the set `banteayChhmar`: its breakables, fence, planks, boards and crates |
| `src/data/missions/zone-extras.js`                                                                 | keeps a zone's `soldiersGoHome`                                           |
| `src/sim/stage/next-wave.js`                                                                       | a wave comes by `roadReached`, so the moat's crossing brings its waves    |
| `src/sim/hazards/shot-rules.js`                                                                    | the venom shots moved to `venom-rules.js`, for the file's length          |
| `src/render/scene/ambient/index.js`                                                                | Neak Pean's kinds moved to `np-kinds.js`, ours come from `bc-kinds.js`    |
| `src/render/draw-in-front.js`                                                                      | `drawHomeward`: a soldier going home as light                             |
| `src/render/tiles/laid-stretches.js`                                                               | `laidStones`: the laid road, for the eclipse's light                      |
| `src/render/scene/zone-plates.js`                                                                  | a plate's `turnAt` says where the next sky comes in                       |
| `src/render/ride/{draw-ride,zone-band,arrival-kit}.js`                                             | a ride with `cutsFoot` cuts the zone left at its screen's foot            |
| `test/regression/bugs/{enemy-sheet-memory,enemy-sheets-per-mission}.test.js`                       | the limits raised to 106 and 27 MB for this road's sheets                 |
| `test/unit/data/{lakes,lake-obstacles,mission-ambushes,strip-kit-pictures}.test.js`                | the mission in the lists; known seams of four of its kits                 |
| `test/unit/render/ride/{arrival-kit,zone-band}.test.js`, `test/unit/sim/stage/spawn-enemy.test.js` | `cutsFoot`; `noEntryOverWalls` here too                                   |
