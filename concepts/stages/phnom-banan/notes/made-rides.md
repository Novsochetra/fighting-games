# The fall and the hoist

Paths are from `apps/web/games/steel-and-dust/`; pictures in `assets/backdrops/phnom-banan/ride/` and the `ride-*`
ones in `.../fx/`; scripts in `concepts/stages/phnom-banan/scripts/`. Draw them again from there:

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_rides.py [hoist] [bats] [fall] [light]

## Use it

- `src/data/missions/specs/26-phnom-banan-exits.js`: `SHRINE_EXIT` (206 ticks, the first 56 on the groaning
  planks), `DEEP_EXIT` (960 ticks, one stop at 0.42 for a Hanger and a Scrapper), and what stands at their ends.
- `src/data/backdrops/phnom-banan-fall.js` (`PB_FALL`), `phnom-banan-hoist.js` (`PB_HOIST`): the art. The times of
  each show are in `show`; those of the hoist count from its first bat, 560 ticks before the end.
- `skyAhead: 0.12` leaves the towers' sky standing while the rim sinks. `kitCourses: 4` ends the summit's own
  bricks at the foot of its screen; without it they are drawn over the painted well, two screens deep.
- The band of bats that pours over the rim is the bat stream's own `back` sheet, mirrored.
- Look at them: `shot.mjs --at 3:<1152 + n>:1` for the fall and `4:<1152 + n>:1` for the hoist, n from 0 to 300.

## Pictures

| Picture                                               | Size                      | What, and where it stands                                                                |
| ----------------------------------------------------- | ------------------------- | ---------------------------------------------------------------------------------------- |
| `pb-fall-wall`                                        | 624x948                   | limestone to slate; the hero falls down column 296; last row on the Deep's first         |
| `pb-fall-planks`, `-sagging`, `-gone`                 | 112x24, 2x2               | the floor, middle on the ride's                                                          |
| `pb-fall-hole`, `-mouth`                              | 132x48, 156x58            | the hole left in the shrine's floor; the one in the Deep's roof                          |
| `pb-hoist-wall`                                       | 672x1104                  | slate, limestone, umber, laterite; deck down column 332; row 0 on the summit's walk line |
| `pb-hoist-roost-0..3`                                 | 672x304                   | sleeping bats over the wall's last 304 rows; heads turn                                  |
| `pb-hoist-0..7`                                       | 125x108                   | the platform; 0 to 3 lantern at rest, 4 to 7 leaning; deck on row 87                     |
| `pb-hoist-rope`, `ride-rope`                          | 5x8                       | tiles down                                                                               |
| `pb-hoist-foot`, `-posts`                             | 200x74, 200x136           | the way up in the Deep's roof, the guide posts                                           |
| `pb-fall-brow`                                        | 624x46                    | rock before the joint under the Shrine Cave; its row 16 on the joint                     |
| `pb-torch-0..5`, `pb-candles-0..3`, `pb-trickle-0..3` | 22x44, 30x18, 20x236      | on the wall, by its column and foot row                                                  |
| `ride-bats`                                           | 264x264                   | cells of 44: 6 beats; rows large at three slopes, then small                             |
| `ride-bats-far`                                       | 816x216                   | 6 frames of 136, tiles down                                                              |
| `ride-bat-great`                                      | 460x92                    | 5 beats of 92                                                                            |
| `ride-dark`                                           | 768x440                   | the dark with the lantern's round in its middle                                          |
| `ride-weight`                                         | 37x60                     | the counterweight                                                                        |
| `ride-boards`, `ride-stones`                          | 352x176, 88x132           | cells of 44 (8 turns, 4 kinds) and 22 (4 turns, 6 kinds)                                 |
| `ride-ring`, `ride-cold`, `ride-slits`                | 184x1152, 384x150, 112x40 | the ring in 16 steps of 72 rows, its glow, light between the planks                      |

The hoist's upper end, in the paving of the five towers, is told in `made-zone-towers.md`.

## Traps

- `fill-pb-deep.png` darkens with depth and wraps, so its last rows are darker than the roof's first: `deep_wall` in
  `pb_rides_matter.py` levels them. If the Deep's or the summit's kit is painted again, run `hoist` and `fall` again.
- A `'sky'` piece is drawn only where the floor under it is as high as the picture is tall, and inside the zone.

## Weak

- The walls are drawn by script from the kits' own rock, not painted.
- The hoist's right half is only wall while the deck keeps to the left third of the screen for the towers' sake.
- The bats before the picture fly in even speeds; a flock that turns together would be better.
- Neither ride has a sound of its own yet: no groan of the planks, no wings.
- Not tried on a phone; the bat rise lays some 120 small pictures a frame.
