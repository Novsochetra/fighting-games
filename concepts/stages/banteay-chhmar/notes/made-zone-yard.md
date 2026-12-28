# Zone 4, the Numbering Yard, as composed

Offsets from the zone's left wall (6492). Rises in rows over row 184.

## Screen by screen

| Offset      | What one sees                                                                                                                                                              | The way                                   |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| 0 to 260    | the sun and the towers, kept clear; lamp post, dog asleep in its light, the masons' shed with hens gone to roost, the cellar under the sand with its lantern               | sand 24, shed roof 72                     |
| 260 to 400  | the sifters' sand heap with sieve and shovel (cover), sorted stones going up in steps, somebody's hat over the yard                                                        | 40, 56, 72, sheer down to 16              |
| 400 to 620  | the raiders' crane with the slab on its hook (gold on it), planks over the lane from stack to stack, a lantern in the bay, a man asleep in a hammock in the niche under it | lane 16 or planks 72; slab 112; planks 64 |
| 620 to 740  | the great wheel turning in the wash pit, its spout and the fall onto the washing stone, a frog                                                                             | pit -8 or planks 64                       |
| 740 to 990  | the gantry: carved posts, two pulleys, the stone that swings on its beat, a block on a saw horse; the bearers' dark under the floor with glowing coals                     | floor 32, open in its middle              |
| 990 to 1152 | the heap of numbered stones, lamp post, the truck                                                                                                                          | 40, 32                                    |

Lanterns (`yd-lamp-post`, `-b`, `yd-lantern-short`, `-set`) hang dark until a hero passes (`wakes: 'passed'`), then burn with a
round stepped halo and a pool on floor and wall. The coals burn always.

## New names

- Pictures: `dress/yd-*`, decks `bcStackWalk112`, `bcStackWalk96`, `bcRopeSlab48` redrawn under their names, layers `yard-dusk-{heap,mid,near,front}`.
  All drawn by `scripts/bc_zone_yard.py` with its parts (`bc_zone_yard_*.py`).
- Covers `yd-hide-sand`, `yd-hide-stack`.
- **The swinging stone**, a danger any zone may have: `swingBlocks: [[offset, sheet]]` in a spec. `src/data/swing-blocks.js` (times, hurt),
  `src/data/missions/swing-blocks-layout.js`, `src/sim/hazards/swing-block{s,-beat}.js`, `src/render/scene/swing-blocks.js`. It is hauled aside under a red
  mark on the floor, let go, swings through once and hangs still again; it hits raiders and heroes alike.

## Take care

- `scripts/bc_ec_dress.py` and `bc_ec_data.py` still hold the yard's old pieces (`ya-*`): running them writes those pictures, the old decks and an old dress
  table over this one. Leave the yard's row out if they are run again.
- `yard-dusk-heap` is made from `yard_heap()` of `bc_layers_temple_yard.py`; the old layers `yard-{heap,mid,near,front}.png` are gone from the game.

## What is weak

- The water in the wash pit is only eight rows deep: it mirrors little of the wheel.
- The dark lintel in front (front layer, seen low at offsets 640 to 720) hides the foot of the pit for a few steps.
- The ride out: between the foot of the shaft's picture and the yard's sky there is a level line (the ride's own work).
- Two egrets cross the sun now and then.
