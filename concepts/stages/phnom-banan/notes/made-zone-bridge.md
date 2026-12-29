# Zone 1, the Sangker Bridge: what is where

Offsets are from the zone's left wall (world 1752). The road rise is in brackets.

## The way

| Where            | What stands there                                                                                                                                           |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| -300 to -72 [56] | first long spans, open under them; rail; the islet of stones and reeds at -150; the gate at -106 with its brass lantern and two kramas                      |
| -72 to 120 [48]  | the mat-roofed boat moored under the deck at -20; rail; two jars at 78; the boats' mark (tall pole with a krama) at 110; a kingfisher on an old stump at 58 |
| 120 to 248       | the sagging span [48, it falls], over the sunk length [8]; the rice barge moored behind it at 184                                                           |
| 248 to 440       | **focal**: the fishermen's house on its stage [64], roof [112] to walk on; the landing under it [16] with baskets, a dugout pulled up, a crate; wave 1      |
| 440 to 520       | treads [24, 32, 40], each on posts in the river; the first cover, fish baskets, at 488                                                                      |
| 520 to 664 [24]  | the low span: rail, fish drying on a rack, a jar; wave 2 comes by boat and lies alongside                                                                   |
| 664 to 760       | the pulled-down span: the rope walk [56] on two posts that stand in the river, the raft on jars [8]                                                         |
| 760 to 888 [40]  | the last stub: cut bamboo as cover, a thatched stall, the cargo boat with a krama under it; wave 3                                                          |
| 888 on           | treads down to the far bank                                                                                                                                 |

Behind it, far to near: `br-plate` (late sky, sun road at column 118, river in eight steps of value),
`hill-br-1` to `-12` (the hill, one step at a time), `br-far` (sugar palms, a hamlet on stilts), `br-mid`
(two bars with egrets, an islet with a rain tree, old stakes), and `br-front` before the road.

## New names

- Decks: `brStage192`, `brRidge96`, `brRopeWalk96`, `brRaft64`.
- Dressing (`phnom-banan-dress-zone-bridge.js`): `br-gate br-mark br-rail-96/128 br-treads-up
br-treads-down br-house br-stall br-barge br-matboat br-cargo br-dugout br-islet br-baskets br-jars
br-krama br-lantern`; `br-sampan` is played by the air.
- Water: `flood: { look: 'bridge' }`, the sheets `fx/bridge-*`. Its two clear sheets are the Riverbank's own,
  stroke for stroke: run `pb_zone_bridge_water.py` again whenever `pb_zone_river_water.py` changes.
- Scripts: `pb_zone_bridge_{sky,hill,shores,water,poles,decks,house,boats,islet,things}.py`. Run `house` before
  `boats`, and `poles` before both.

## Two things that are not plain to see

- The road from -300 to -150 belongs to the Riverbank's stretch, so what is mine there (the first trestle, a
  rail, half of the islet) goes in through `BRIDGE_APPROACH`, spread into the Riverbank's dressing.
- The two waters meet in a straight line at -150. The islet stands on it and hides it. Do not move it alone.

## What is still weak

- The first tall cover (`fishBaskets`) is a brighter orange than the bamboo round it. Covers are not mine to redraw.
- The far planes go over into the stair's woods between 740 and 900 by thinning out, so for a few steps the
  hill is seen through the stair's palms.
- The hill grows in twelve steps: on a slow walk the change from one to the next can be seen.
- The sagging span is still the shared `pbSpan`; its dark rope is heavier than the ropes round it.
