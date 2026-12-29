# The Deep (zone 4)

Paths are from `apps/web/games/steel-and-dust/`; pictures in `assets/backdrops/phnom-banan/`; scripts in
`concepts/stages/phnom-banan/scripts/` (`PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_zone_deep_<x>.py`).
Offsets are from the zone's left wall, `b` is a block (`16b + 4`).

## What is where

| Offset     | What stands there                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------------- |
| -300 - 160 | the landing of rubble in the one shaft of light, wet stalagmites, a slope up to b9                             |
| 160 - 350  | the low boardwalk over dark water, the high walk over it (crate), two crowds of sleepers, a torch on its stump |
| 350 - 480  | the calm place: the raft, a stepping stone, the underground fall (focal) in its mist                           |
| 480 - 720  | the great undercut rock on one stem with its low arch: torch, hung tub at 540, tub sledge, sacks (the ambush)  |
| 720 - 820  | the wet passage between aqua and honey crystals, the hung deck over it, its ropes over a beam                  |
| 820 - 930  | the camp (focal): the pit prop with its lantern, rails, the full cart, sleepers over them, a torch             |
| 930 - 1152 | crystals at the foot of the camp's deck (jar on top), the hoist                                                |

The ground and the roof are the tile kit `pb-deep`, made in Pixelize from `chatgpt/ground/deep-block-warm.png` and
`deep-wall-warm.png` (tile 16, 31 colours, middle_dark 0.3, wall_light 1). Both, and the teeth, are the paintings toned
from blue to a warm grey brown by `pb_deep_tones.py`: the user found the first set too blue for a cave. Over them lie the stone teeth
(`dress/dp-teeth-0` to `-2`, from `deep-teeth-warm.png`) and behind them the dark wall of the crystal passage
(`dress/dp-bay`): `pb_deep_teeth.py`. After the roof (`-deep-roof.js`, copied in `pb_zone_deep_map.py`) or the kit
changes, run `pb_deep_teeth.py`, then `pb_zone_deep_joins.py`.

## New names

- Dress (`phnom-banan-dress-deep-rock.js`): `dp-teeth-*`, `dp-bay`, `dp-boardwalk`, `dp-spire-a-wet`, `-c-wet`, `-g`,
  `dp-crystal-aqua-great`, `-aqua-fan`, `-aqua-small`, `-honey-tall`, `-aqua-hang`, `-honey-hang` (a glint runs over
  them), `dp-sleepers-row`, `-dozen`, `-great` (eyes open), `dp-mine-cart`, `-rail`, `-prop`, `-beam`,
  `hide-deep-sacks`, `hide-deep-tub-sledge`, `dp-tub-sway` (8 frames), `dp-tub-torn`, `dp-tub-fall`.
- Covers `deepSacks`, `deepTubs`, `deepCart`. Decks `pbDeepWalk128`, `pbDeepFloat64`, `pbDeepHung112`, `pbDeepCamp96`.
- Layers `deep-dusk-far`, `deep-dusk-columns`, `deep-haze` (far columns, the old line with its lamps).
- The stream `fx/river-far`, `-back`, `-mid`: the same sizes and cells as `stream-*`, which the game no longer loads.
- `ride/dp-join-fall`, `ride/dp-join-hoist`: loose stones of the block on the Deep's roof, where the walls of both rides meet it.

## The stream

First at tick 620, then every 1320 for 150 (with its warning and clearing about 340: a quarter of the time), and once
as he passes b17. Dark bats of three sizes in a winding river, one in five gliding, few great ones; the dark is thick
under the roof and thins to 0.4 of itself at the foot of the picture.

## Weak

- While the fall comes in there is a level line for a few frames in the open mist left of the rock, where the ride's
  painted mist ends on the Deep's own.
- The way up over the hoist (`pb-hoist-foot`) is darker and flatter than the rock beside it. It has to meet the ride's
  wall, so both want painting anew together.
- The roof is many stones of one size; behind the status bars it matters little.
- Not played by hand, on a phone, or with sound: seen in pictures of the running game and in the tests.
