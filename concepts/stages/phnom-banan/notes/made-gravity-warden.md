# The Gravity Warden, as built

The design is `gravity-warden.md`. Paths are from `apps/web/games/steel-and-dust-2/`.

## Files

- Data: `src/data/enemies/gravity-warden-beats.js` (every tick of the fight, in one place),
  `gravity-warden-hits.js`, `moves/gravity-warden-moves.js`, `boss-kits/gravity-warden.js`,
  `types/gravity-warden.js`, `atlas/warden.js` (made by the packer), `src/data/gravity-warden-fx-sprites.js`.
- Sim: `src/sim/bosses/gravity-warden/`. `play.js` runs the acts, `next-move.js` picks, `weight.js` holds the
  low gravity, `end.js` his end. Things he throws: `src/sim/hazards/gravity-warden-*.js`.
- Render: `src/render/fighters/gravity-warden/` (him, his ring, his signs),
  `src/render/fx/gravity-warden-{hazards,marks}.js`. Code-painted colours: `src/art/warden-colors.js`.
- Sound: `src/audio/live/gravity-warden-{layers,sounds,moods}.js`, 27 sounds, all made by code.
- Grouped to stay under the size limits: `src/data/late-boss-fx-sprites.js` and
  `src/sim/hazards/late-boss-rules.js` hold False Naga, Krut and the Warden.
- Tests: `gravity-warden*` in `test/unit/`, `test/integration/`, with `test/support/gravity-warden-duel.js`.

## Shared files with a small change

- Lists: `enemies/phnom-banan-sheets.js`, `atlas/index.js`, `enemy-types.js`, `enemy-moves.js`,
  `boss-kits/index.js`, `fx-sprites.js`, `hints.js` (`wardenSun`), `art/boss-colors.js`,
  `bosses/phnom-banan-cues.js`, `brains/enemy/boss-movement.js` (`hang`), `hazards/shot-rules.js`, `flights.js`,
  `render/fx/{boss-hazards,hazards}.js`, `audio/live/phnom-banan-sounds.js`.
- Low gravity: `sim/fighters/{physics,terrain-motion}.js`, `items/loot-motion.js`,
  `render/ride/hoist-drops.js`, `stage/revive.js`.
- Hanging in the air: `sim/fighters/separate.js` (`hasNoFeet`), `stage/spawn-enemy.js`, `enemy-animation.js`.
- Blows: `combat/hit-damage.js` (`shareTaken`), `combat/deflect-shots.js` (the ball's wide box),
  `bosses/yield.js`, `brains/enemy/boss.js`.
- Drawing: `render/fighters/{draw-fighter,enemy-fighter}.js`, `render/scene/scene-air.js` (`isEndOver`: the
  tower lamps wait for his last light).
- Mission: `specs/26-phnom-banan.js`, `-towers.js` (`boss: 'warden'`), `-stream.js` (`TOWERS_STREAM` has
  `sky: true`: the bats cross the sky and push nobody).
- Tests: `boss-effects-off-grid`, `boss-art-pixel-art`, `boss-frames-cut-off`, `enemy-sprites`, `enemy-strips`,
  `missions`, `live-sounds`. The first three now check him too; `enemy-sprites` and `enemy-strips` leave out a boss who `hangs`:
  he has no walk strip and three frames of defeat, and his 740 health is above the Bayon Guardian's.

## Moves, in ticks (60 a second)

| Move         | Sign and blow                                                                         | Over | The way out                    |
| ------------ | ------------------------------------------------------------------------------------- | ---- | ------------------------------ |
| Coming       | ring pieces from 10, comes down 92 to 142, lamps 184, name and roar 192               | 232  | no blow                        |
| Hammer Fall  | mark locks 33, falls 46, lands 50, one wave forward                                   | 82   | step off, jump the wave        |
| Twin Fall    | locks 34, falls 51, lands 55, a wave each way, four marked stones                     | 92   | step off, jump                 |
| Long Sweep   | line locks 44, goes 52, ends 74, strikes 18 to 38 units up                            | 96   | jump over, or stand behind him |
| Falling Sun  | thrown 54, flies 96, in reach 20 ticks or more                                        | 166  | leave the mark, or hit it back |
| Pull         | opens 14, draws from 24, blinks 118, 131, 144, ring of light 160                      | 190  | walk or dash out; chest open   |
| Zero Weight  | sign 80, columns marked 66 before, weight back at 178, 270 and 362                    | 404  | leave the marks                |
| Burnt Out    | on the floor after every third move and after Zero Weight, wakes 96                   | 112  | his open time                  |
| Struck       | by his own ball: 24 twice, wakes 150                                                  | 168  | his open time                  |
| Roar at half | roar 26; then pace 1.15, two Hammer Falls 56 apart, the ball splits in two            | 76   | no blow                        |
| End          | sinks 44, ring falls, lamps out 78 to 134, falls 142, last light 176 to 290, loot 312 | 348  |                                |

34 ticks of hover between moves. Zero Weight comes below 35 % and again every 1700 ticks.

## What differs from the design

- A closed body takes 0.4 of a blow, not half, with 740 health, so the open chest matters.
- Hammer marks lock 17 ticks before the blow, not 12: at 12 one could not step off.
- The sweep strikes lower and starts slowly, so a jump on seeing the arm go is in time.
- When weight comes back it is 1.5 times as heavy for 34 ticks.
- He drifts to the middle of the court to lie down; beaten at the gate he covered it.
- Small balls that would land off the screen are left out.

## Good to know

- `strikes.js` must not import `end.js` or `play.js`, also not by way of others: the cycle left the hit tables
  undefined in some load orders. That is why the hits are data.
- Column marks are drawn by the boss, over the ultimate's dim, or they cannot be seen.
- `readyDarkLamps` makes his dark-lamp copies while he is still unseen, so they cost no frame later.
- A test filter for him: `npx vitest run gravity-warden`.
