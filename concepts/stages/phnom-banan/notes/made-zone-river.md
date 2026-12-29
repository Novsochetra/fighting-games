# The Riverbank, zone 0

Offsets are from the zone's left wall (world x 300). All pictures come from `scripts/pb_zone_river_*.py`.

## What is where

| Offsets     | What is seen                                                                                                  |
| ----------- | ------------------------------------------------------------------------------------------------------------- |
| -300 to 60  | the gate, three sugar palms, a fish rack, a stilt house, a blue boat with a mat roof at its landing           |
| 60 to 220   | the mooring pole, the beached boat (cover), wave 1                                                            |
| 220 to 400  | the creek under the fallen palm, dugout and buffalo behind; the great wheel (focal) at 346                    |
| 400 to 580  | the trough that runs over and falls down the bank, the lit cave, the perch, the bamboo pile (cover), wave 2   |
| 590 to 740  | the loading stage with crane and jute sacks, over the brick culvert in ankle water                            |
| 740 to 960  | the rain tree with its keg stack, the cooking fire and its smoke, the great root over the second cave, wave 3 |
| 930 to 1152 | the arch the river runs through, the ox cart (cover), the lookout, the toll bar, the raiders' boat            |

## Names

- Tiles `pb-shore` (kit, mat, fill, fringe). Its brows are painted for the hollows at 28, 49 and 58 blocks: move a
  hollow and `pb_painted_kit.py` must be run with new columns. Fringe columns are (300 + offset) mod 512.
- Layers `river-shore` (.25), `river-standing` (.55), `river-reeds` (front, 1.25).
- Decks `pbRiverStage144`, `pbRiverPerch48`. Dress `rb-*`, in `phnom-banan-dress-shore.js`.
- Air `river-smoke-*`, `river-stake`, `river-dragonfly-*`, and `rb-toll-0` to `7`: the bar swings up as the zone is won
  (`src/render/scene/ambient/pb-toll-bar.js`, which counts from the GO arrow's time).
- The ration crate always stands at 444: nothing of the scene may be put there.

## What is weak

- The strip kit lets a bank's side be ragged by 3 px at most, so where a cave begins the edge is straight; roots, stones
  and the fall cover it.
- The basket, jar and crate are the shared ones, and a little more saturated than the scene.
- The cooking fire's flame is low.
- The stilt house is the shared picture, not the ordered `fisher-house`.
- `river-mid.png`, `river-near.png` and `river-front.png` (from `pb_layers_day.py`) are no longer used by any scene. They
  are left in place, for whoever tidies.

2026-12-29, the user's wish: no supply box under the water wheel's channel (its ration is out of `crates`, `26-phnom-banan.js`).
The trough that stood behind it is two of the bank's own worn stones now (`pb_river_trough.py`), not orange laterite.
