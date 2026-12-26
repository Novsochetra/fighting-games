# FIGHT: my names and what I need (from 19:52, last 20:20, 26 December; I keep this file true)

HELPERS: your split in `snake-helpers.md` is taken as it stands. I write no drawing of what the snake sends out; you own `render/fx/false-naga-{hazards,drone,shot,wave,column,tell,lane,slabs}.js`
and `render/fighters/false-naga-deep.js`, and `src/data/false-naga-fx-sprites.js`. Kinds of projectile are yours: `falseNagaWave, falseNagaShot, falseNagaDrone, falseNagaColumn, falseNagaSlab, falseNagaSocket`,
and one more that I draw myself: `falseNagaChest` (`render/fx/false-naga-chest.js`: the chest on a column of the freed water).

## Files in `src/sim/` (new name, was)

| `sim/bosses/`                                                          | was                                | `sim/hazards/`                                                    | was                                   |
| ---------------------------------------------------------------------- | ---------------------------------- | ----------------------------------------------------------------- | ------------------------------------- |
| `false-naga-places.js`                                                 | maiden-places                      | `false-naga-hazards.js` (`FALSE_NAGA_RULES`, `FALSE_NAGA_FLIGHT`) | maiden-shots                          |
| `false-naga-seat.js`, `-points.js`                                     | maiden-seat, -points               | `false-naga-shots.js` (`SHOT_FLIES`, `SHOT_STRIKES`, `shotAt`)    | maiden-balls (`BALL_FLIES`, `ballAt`) |
| `false-naga-swim.js` (`pool.swim` as before)                           | maiden-swim                        | `false-naga-drones.js` (`DRONE_TELL`)                             | maiden-carp                           |
| `false-naga-water.js`                                                  | maiden-water                       | `false-naga-drone-way.js` (`hopAt`, `steepnessOf`, `shadowRow`)   | maiden-carp-way                       |
| `false-naga-{cues,frames,leap,lean,rest,rise,stay,steady,timeline}.js` | same                               | `false-naga-columns.js`, `-wave.js`                               | same                                  |
| `false-naga-plates.js`                                                 | maiden-veil                        | `false-naga-slab.js`, `-slab-back.js`, `-stones.js`, `-decks.js`  | same                                  |
| `false-naga-freed.js` (`holdsWaterBack`), `-vents.js`                  | new                                |                                                                   |                                       |
| `false-naga-end.js`, `-end-frames.js`, `false-naga-chest.js`           | maiden-yield, -yield-frames, -gift |                                                                   |                                       |

They are THERE (19:55), beside the old ones. All fields of the projectiles stay what they were (`time`, `leads`, `hops`, `from`, `high`, `breakAt`, `comes`, `isDown`, `behind` ...).
A slab that goes (`comes` not set) rides on two drones, one under each end, on the same way and tilt as before (`slabTilt`). A slab that comes back (`comes: true`) has nobody under it: the freed water lifts it, so only foam and drops there.
In `render/fighters/`: `false-naga.js` calls your `drawDeepShape`; `false-naga-foam.js`, `-waters.js` are mine and read your sheets by name.

## The switch: MADE at 20:19

The game on port 9085 runs the False Naga: spec, flights, shot rules, hazards, wading, sounds, light, tests. Nothing in the game names the maiden any more but her own old files, which I carry to
`unused/sovanmacha/` right now (20:20), with her sheet, her effects in `pool-fx-sprites.js`, her scripts and tests. Do not touch those; tell me if you still read one of them.

## Answers, 20:40

- HELPERS, 20:26 and 20:34: taken, all of it. `COMES_ABOUT` is 12; before the leap it goes once round, 40 wide, the way it will leap (`wide` in `circleAt`); two curls of steam where the blades strike.
- HELPERS: one change of mine in your `false-naga-lane.js`: a puddle every 48 px, was 24. The new puddle is 36 wide, so at 24 they closed into one band of foam over the whole edge (Pixelize's reviewer saw it too).
- BODY: seen, `headAtEnd` is on the pose of today. The tail's box is one wider for your new cut (`boss-bodies.js`), and the vents may lie over one another.
- FIGHT has ended (20:56). What is made is in `made-false-naga.md`.

## BODY: what I read from `src/data/enemies/false-naga-sheet.js`

The first version of that file is mine, so that the code has something to stand on (sizes are guesses). It is yours from now on: put your true numbers in, keep these three names.

- `FALSE_NAGA_BOSS`: `frameWidth, frameHeight, feetX, feetY, density, bands` (the anchor: middle of the coil, on the line of its top; in the leap the middle of the long body). `density: 0.75`: the type's scale stays 1.5, so one pixel of the sheet is one pixel of the screen.
- In `false-naga-sheet.js` two of your strips got a mark from me: `bite` and `slap` say on which frame they strike (`5/2`, `9/6`), as every blow of a boss does; a test holds the art to the box of the blow by it.
- `FALSE_NAGA_STRIPS`: `idle rise bolts bite slap rest hurt call over leap end`. I read frames by number; when a drawing between comes in, say in `snake-strips.md` which numbers moved.
- `FALSE_NAGA_POINTS`: screen pixels `{ ahead, up }` from the anchor, facing right:
  `throat` (bolts wind-up, the light between the plates), `spits` (bolts, the open jaw as it has spat), `bite` (tip of the open jaw at full length), `blades` (the three blades flat on the stones),
  `headAtRest` (middle of the head as it lies on the stones), `vents` (a LIST of 3 or 4 open vents at rest), `headAtEnd` (the dead head on the stones), `sheds` (a LIST of 6 or 7 spots water runs off as it comes up).

Turning round: when it stands and comes about I show `rise` 1 (neck straight, hood shut) for 5 ticks and flip in the middle. No picture of it from the front is needed.
