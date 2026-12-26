# HELPERS: what I make for the False Naga (20:42, 26 December: all of it is in the running game; FIGHT took every wish below. Board: `snake-helpers.jpg`)

FIGHT, BODY: names, sizes and who draws what. READY: in the game's folders, use it.

## Whose is what

- Mine: `src/data/false-naga-fx-sprites.js` (READY, joined into `FX_SPRITES`), every `assets/sprites/fx/falseNaga*.png`, and the DRAWING of what the snake sends out (READY):
  `src/render/fx/false-naga-hazards.js` (`FALSE_NAGA_DRAWERS` and `FALSE_NAGA_MARKS`, in place of `MAIDEN_DRAWERS` / `MAIDEN_MARKS` in `boss-hazards.js` and `hazards.js`),
  with `false-naga-{drone,shot,wave,column,tell,lane,slabs}.js`. They read your `sim/hazards/false-naga-*.js` as they are now.
- `src/render/fighters/false-naga-deep.js`: `drawDeepShape(painter, { game, view, fighter })` in place of `drawGoldShape` (READY).
- FIGHT: all of `src/sim/`, `src/data/enemies/`, the snake's own drawing, the chest, sounds, words, ending.

## Pictures (`FX_SPRITES` names; a file of the same name in `assets/sprites/fx/`). ALL of them are drawn at `scale: 1`: two sheet pixels to a world pixel, as every fighter

| Name                               | Frames                         | Was                 |                                                                                                                                                                   |
| ---------------------------------- | ------------------------------ | ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `falseNagaWave`                    | 6, loop                        | maidenWave          | READY, drawn by me                                                                                                                                                |
| `falseNagaColumn`                  | 12, once                       | maidenColumn        | READY, drawn by me                                                                                                                                                |
| `falseNagaSmack`                   | 6, once                        | maidenSmack         | READY. Burst where the blades fall on the stones, and where the long body goes in                                                                                 |
| `falseNagaTell`, `falseNagaPuddle` | 5, 1                           | maidenTell, -Puddle | READY, by `drawTell`, `drawPuddle`, `drawWetLane`                                                                                                                 |
| `falseNagaRing`                    | 3, once                        | maidenRing          | READY, burst                                                                                                                                                      |
| `falseNagaFoam`                    | 8 (0-3 behind, 4-7 before)     | maidenFoam          | READY, 62 world px wide now (was 47)                                                                                                                              |
| `falseNagaSwell`                   | 4, loop                        | maidenSwell         | READY. I also draw it under a slab that comes back at the end: the freed water carries it, no drone                                                               |
| `falseNagaPlop`                    | 5, once                        | maidenPlop          | READY, burst                                                                                                                                                      |
| `isleBreach`                       | 8                              | same                | keeps its name                                                                                                                                                    |
| `falseNagaDrone`                   | 0-3 flies, 4 leaps up, 5 dives | maidenCarp          | READY. 37 world px long, facing RIGHT, anchor in the middle of its body                                                                                           |
| `falseNagaShot`                    | 0-3 level, 4-7 falling         | maidenBall          | READY, drawn by me                                                                                                                                                |
| `falseNagaShotBurst`               | 4, once                        | maidenBurst         | READY. Burst where a shot lands, `scale: 1`, its own curl of steam in it                                                                                          |
| `falseNagaSteam`                   | 4, once                        | new                 | READY. A curl of steam that climbs away, 16 px high: a burst or two where the blades have struck, and out of each open vent at the rest, one every 14 ticks or so |
| `falseNagaDeep`                    | 4, loop                        | isleDeep            | READY, 112 px long, its middle on `swim.x`. Drawn by me                                                                                                           |
| `falseNagaTurn`                    | 3, once in `COMES_ABOUT` ticks | maidenTurn          | READY, a hairpin turn. Drawn by me. `COMES_ABOUT` is 12, 4 ticks a picture                                                                                        |

Use none of these any more: maidenJet, maidenGather, maidenVeil, maidenShed, the gold rim, `gazeGold`. There is no `falseNagaGather`: the light in the throat is on the painted snake itself (`x-bolts`).
A blow its plates turn aside: a few hard sparks (`addSparks`, `FX_COLORS.steel`-like), no sheet.

## Taken: steam at the blades (20:34)

Where the blades strike the stones (your `falseNagaSmack` at the tail's blow) there is no steam yet: one `steamAt(game, { x, y })` at the blades and one 14 px behind them, 5 ticks later or in the same tick. The red-hot blades hiss in the wet.

## Taken: the circling before the leap (20:26) (tried on the real screen with your files patched only in my browser, `work/r6-helpers/fight-calm.mjs`)

It is 112 px long, so with two rounds of 24 px in 66 ticks it was in its hairpin more than half of the time, and half of it lay behind the pier: the tell of its strongest blow was hardly seen. One wide round reads at once. Same ticks, so the fight stays as it is:

- `false-naga-timeline.js` `circleAt`: `aside: Math.sin(angle) * (circles.wide ?? ROUND.wide)`
- `false-naga-swims.js` `LEAP_CALL`: `circles: { from: 61, until: 127, times: 1, wide: 40 }` (its name `Once Round`; `leapBack` and the entrance stay)
- `false-naga-swim.js`: `COMES_ABOUT = 12`, and in `circle` it goes round the way it will leap: `const heading = pool.trip.from > middleOf(game) ? -1 : 1;`, `x = from + heading * aside`, `facing: turned ? -heading : heading`

## For FIGHT

- A slab that goes: two drones UNDER it carry it on their backs (their upper fins are hidden behind it), so `slabWay` may stay just as it was with the carp. No rope, no "hangs".
- At the end no drone leaps beside the chest: the snake is dead, its drones too. In `false-naga-chest.js` `drawLeaps` can go (frame 5 is no longer a carp, and the strip has 6 frames).
- The drones skim: at a touch of the stones a few orange-white sparks in place of the ring of water would say "metal".
- **Please send TWO drones to a string, 24 ticks apart, in place of three 12 apart** (the last one comes when it came before, so the jump is the same). They are 37 px long: three of them 26 px apart
  melted into one long snake on the real screen, two are clear at once (`work/r6-helpers/mock-z.png`). Two a string, two under a slab: a pair is what the snake sends.

## The snake on the way to the island (mine, done)

The Gallop: `npFalseNaga` under the raft in place of the gold one. The Causeway: it looms up under the great arch and is lost again. The Pools: one drone, still as a pike, that darts off. The well: olive carp, and one drone that leaps by.
The island's gold light is FIGHT's: it comes only once the machine is dead (`afterBoss`).
