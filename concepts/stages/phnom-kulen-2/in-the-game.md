# How a zone goes into the game

The zone file in `scene/` is the source of truth. Paths below without a folder are in
`apps/web/games/steel-and-dust-2/`.

## 1. Pictures

1. In `scripts/pk_to_game.py`, name in `IN_THE_AIR` what moves, is lit or lies over the heroes. Everything else goes
   where the zone file asks for it: scene layers in the folder itself, `ON_TOP` in `dress/`, the air in `fx/`.
2. `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python scripts/pk_to_game.py <zone>`. It changes no pixel, cuts the corner
   pictures (`low_corners`), leaves out far pieces that never come into view, and writes the gates and the goods too.
3. `scripts/pk_scene_lists.py <zone file>` prints the lists of the zone file as the game wants them.

## 2. Columns

- A zone is written in the columns and rows of its design (`designOf` in `specs/14-phnom-kulen-design.js`).
- Zone 1: `designOf(-300)`, 4 screens. Zones 2 to 6: `designOf(-296)`, `screens: 852 / 384`, `sceneFrom: at(0)`, so its
  sky, tiles and dress begin at its own column 0. The fight is columns 296 to 1148.
- Far picture: `parallax: 0.028, shiftX: -12` for a picture 432 wide. The trees in the mist go at 0.3.
- Where a zone begins or ends under rock, `cutAt` with a `cutBlend` of 32 ends its sky there (the cave's mouth). Its
  layers then need `endsAt` or `within`.

## 3. Floors

- `FLOORS` go to `ground`, `BLOCKS` and `BACKS` as they are. A roof starts at row -32, and is `solid` only where a leap
  reaches it.
- The top of a block is no floor by itself: each one a hero can stand on also needs a deck.
- A deck's row is one or two under the first painted row, on the lit top of the stone. Look at the hero's feet at 4x.
- A leap is 53 high: no step over 52. Raiders hop 48.

## 4. Files of a zone

| File                                          | What                                             |
| --------------------------------------------- | ------------------------------------------------ |
| `src/data/missions/specs/14-phnom-kulen-*.js` | floors, decks, water, goods, waves, dress        |
| `src/data/backdrops/phnom-kulen-scene-*.js`   | far picture, mist pieces, big pieces             |
| `src/data/backdrops/phnom-kulen-air-*.js`     | animals, falling water, light, mist              |
| `src/data/backdrops/phnom-kulen-tiles.js`     | its tile set, and the names of its dress         |
| `src/data/backdrops/phnom-kulen-scenes.js`    | the scene and its `fx` pictures                  |
| `src/art/painted-themes/phnom-kulen.js`       | the two shades of its ground, colours of its air |
| `test/support/kulen-routes.js`                | its ways and its jumps                           |

## 5. Checks

- Each half screen of the real game beside the design's, then the hero's feet on every deck.
- `phnom-kulen-route`, `-waves`, `-scenes` and `-pictures` tests. They read the lists above, so a new zone needs only its
  entry in `kulen-routes.js`.
- Eight real screens go in `shown/game-<n>-<zone>.png`.
- `phnom-kulen-door-to-door` plays the whole road with the tour's autopilot: every wave, nobody held up. It never climbs,
  so a raider on a high way is for `kulen-routes.js` to prove reachable.
- The recorded runs are in `test/support/kulen-scenario.js`. None starts on the trail: the bot stands for good under the
  slinger on his bough. `phnom-kulen-runs` fails when a new recording stops short; then take another seed.
