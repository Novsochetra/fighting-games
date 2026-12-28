# Made: the Hive Titan, the boss

Paths are under `apps/web/games/steel-and-dust-2/`. He fights in the zone `sanctuary`, in place of the first boss.

## What he is

A machine from beyond the sky that lives on suns: a head of night blue plates, amber where the horizon lights them, and two claws on thrusters, no body.
Each is a part with its own place, pose and box, all on `boss.duel`. The head floats behind the terrace and only the claws
come over it (the type says `apart: true`). `boss.x` is only the part nearest to the hero.

| Where                                                                                          | What                                                                                                                        |
| ---------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `src/data/enemies/hive-titan-beats.js`                                                         | **the file to tune**: the beats of every act, in ticks                                                                      |
| `src/data/enemies/moves/hive-titan-moves.js`, `boss-kits/hive-titan.js`, `types/hive-titan.js` | moves as lists of acts, the kit, the type (hp 355, `hard: 0.5`)                                                             |
| `src/data/enemies/hive-titan-poses.js`, `hive-titan-sheet.js`                                  | looks and claw poses with the frames between them; strips and thruster places                                               |
| `src/data/missions/face-home.js`                                                               | a zone's `faceHome: { at, gongs }`; in the spec `27-banteay-chhmar-sanctuary.js`                                            |
| `src/sim/bosses/hive-titan/`                                                                   | one file an act or two, `play.js` runs them, `next-move.js` picks, `gongs.js`, `parts.js`, `hover.js`, `end.js`, `wreck.js` |
| `src/sim/hazards/hive-titan-waves.js`, `dusk-stones.js`, `hive-titan-rules.js`                 | what he leaves on the floor                                                                                                 |
| `src/render/fighters/hive-titan/`, `src/render/fx/hive-titan-hazards.js`                       | `drawHiveTitanBehind` and `drawHiveTitanOver`; his waves and stones                                                         |
| `src/art/hive-titan-colors.js`, `src/audio/live/hive-titan-sounds.js`                          | colours; 21 sounds made by code                                                                                             |
| `src/data/hive-titan-fx-sprites.js`                                                            | sizes and anchors of `assets/sprites/fx/hiveTitan*.png`                                                                     |

## Art

He was painted in violet. `scripts/bc_hive_titan_tones.py` gives every picture of him one set of colours out of his scene
(the user, 2026-12-28), one colour to each plate, and joins the pixels that lie alone: before it the sheet had 655 colours
and 29 of 100 pixels lay alone. `NONE` is for his head with the power off, which no light reaches.

| Picture                                                                                    | Cut from `chatgpt/`                      | By                                |
| ------------------------------------------------------------------------------------------ | ---------------------------------------- | --------------------------------- |
| `assets/sprites/enemies/hiveTitan.png` (244 x 244 cells, feet 122, 152, 26 colours): looks | `head-*.png`                             | `scripts/bc_hive_titan_sheet.py`  |
| the same sheet: claw poses (one claw; the other is its mirror)                             | `claws-1` to `claws-5.png`               | the same                          |
| `fx/hiveTitanOrb`, `Burst`, `Jet{Down,Up,Side,Lean}`                                       | `fx-orb-2`, `fx-burst-2`, `fx-jet-2.png` | `scripts/bc_hive_titan_fx.py`     |
| `fx/hiveTitanBlast`, `Pop`, `Wreck` (12 pieces, 4 turns each)                              | `fx-blast.png`, `wreck.png`              | the same                          |
| `fx/hiveTitanWave`, `Dust`, `Bead`, `Gong`                                                 | kept from the first boss's art           | no script in the tree writes them |

After the sheet script run `python3 tools/pack_enemy_sheets.py hiveTitan`. The design he was painted from is
`chatgpt/hive-titan.png`.

## Moves, in ticks from the start of an act

| Move                                       | Sign, then the blow                                                                 | Way out                           |
| ------------------------------------------ | ----------------------------------------------------------------------------------- | --------------------------------- |
| Piston Claw                                | follows till 46, falls from 56, lands 61 with a low wave each way, lies lit from 72 | walk out, jump the wave           |
| Raking Claw                                | scrapes from 24, rushes 62 to 120                                                   | jump, or stand on a gong's plinth |
| Vice Grip                                  | claws draw back from 26, aim locks at 46, rush 62, meet 84                          | jump, or keep out from between    |
| Sun Eater                                  | head low by 26, pulls from 46, bites 192                                            | run away from him                 |
| Black Suns                                 | first of 4 spat at 46, then one every 15; each flies 66                             | step off the spot                 |
| Last Ring of Light (below 35%, every 1800) | swallows at 64, first of 3 rings 78, then every 96; each closes from 36 to 132      | stand on the open side            |

- After a claw strikes he lies with `Open Core` (108, ends early once it took 7% of his strength); after Sun Eater and
  the Last Ring he is `Overheated` (116, 8.5%). Exposed, a blow counts double; otherwise half.
- At half strength: `Overload` (92, roar at 28), then `Two Pistons`, `Rake and Piston`, `Black Suns and Rake`
  (5 stones), and every act runs 1.18 times as fast (`play.js`).
- He comes down in 204 ticks: claws fall at 62 and 78, lights 116, roar and his card at 142.
- Each move of the five comes once before any comes again; the first two of a fight are Piston Claw and Raking Claw.

## The gongs

- One at a time takes up the light, the one further from the hero: the first after 660 ticks, then 1260 after one is struck.
- A blow on a ready one stuns him (`Short Circuit`, 226, ends early at 15% taken). He is not stunned in his coming,
  his roar, a stun or the Last Ring. A gong that is not ready only stirs.

## The end (`END` in `end.js`)

Gongs sound at 34 and 62, mouth opens 96, the sun comes out 112, is back at 124, he cracks at 186, claws burst at 212
and 232, the head at 268, "The sun is free" at 300, rest at 372. His pieces fall and lie on the terrace.

## For other builders

- The gongs are drawn with him. Put no gong of your own on the two plinths.
- He moves the sun: `moveSun` as he comes, `flareSun` at roars and gongs, `setSunStep` for the Last Ring and a stun,
  `bringBackSun` in the end.
- He calls no raiders (`fightsAlone`) and shows his own card (`callsHimself`, `namePlace`).
- A move can be seen without playing up to it: `test/support/hive-titan-duel.js` (`duelWithHiveTitan()`), then
  `startMove(game, game.boss, 'hiveTitanClap')`.

## Tests

- `unit/data/hive-titan-{moves,poses}`: moves and their acts, signs before blows, the kit, looks and claws on the sheet.
- `unit/sim/hive-titan-{parts,hazards,next-move}`.
- `integration/sim/hive-titan` (his blows, the gongs) and `hive-titan-fight` (the autopilot wins, no raiders, two heroes,
  the end).
- `integration/render/hive-titan-drawing`: every move and the end on the pixel grid.
- Also in `regression/bugs/boss-effects-off-grid`.
