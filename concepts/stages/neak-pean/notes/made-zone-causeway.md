# Drowned Causeway, scene `causeway` (zone 2) — what is where

Blocks are `at(b) = 16b + 12` from the zone's left wall; R is a rise over the road's line (row 184).
The water stands at R12 (row 172), the lake before the weir at R-12 (row 196).

## The road, screen by screen

- **-196 to 20, the landing.** Two painted dead trees in the lake, one with a nest; reeds, the zone's one bowl of
  candles and an egret that takes off at the far end, then bare road, a raised block, a dip with a tipped slab in it
- **b1 to b8, the weir** (focal). Stairs R8, 16, 24, 40 to its head at R56; one broken sheet of water out of
  its two mouths and a side spout; on top only the weapon crate (`crate: at(6)`, on level ground). The stones that slid
  down by its buttress (`cw-weir-pier`) hide the red brick of the shared lake floor
- **b9 to b18, the quay on arches** at R48, over a wide arch (crown 32) and a narrow one. The pole stack
  (cover, b12) with a jar by its head (b9), then 70 w bare, the kingfisher on its post (308). Wave 1 at b13, out of the water
- **b19 to b28, the stepping pillars.** Tops R48 and R64, sunken steps at R0 under them to wade over;
  one lotus between them, the lookout on the second pillar (b25), the main thing there
- **b30 to b42, the standing span** at R64 on one great arch (crown 48), the island through and over it.
  Fallen lintel (cover, b31) with a jar (b33) between it and the gate, the ruined gate arch behind (553 to 698), whole on one screen
  with the island's tower in its opening. Only the naga, whole under the clear water, and the gold carp under the arch.
  Wave 2 at b36
- **b43 to b52, the boardwalk** at R64; loose planks that fall in its middle (b48); the zone's one lamp on its post (738); under it the drowned
  embankment at R8, a second way to walk, with a crate (b47) and one lotus
- **b54 to b65, the raiders' quay** at R48 and R56 over the boat house: a crane with a bundle and a stone on its
  ropes (the main thing), a crate (b57), the sledge with two roped temple blocks (cover, b63; its egret sits on its right end, `tuft`). Under it the boat house: a dark room between two piers with
  shelf, rope, oars, a lamp and a boat afloat in it. Wave 3 at b61
- **b66 to b67, the moat** with a low bamboo raft on six floats, in the water by a third
- **b68 to the end**, the far shore: an old fig whose roots go over the kerb and down the wall, painted with its stones

## What is painted now, and from which picture (2026-12-26)

Everything below is cut from a painting in `chatgpt/rework/` (`c-*`, `cw-*`) or the place named; the scripts cut,
scale, tone by one multiply, and pack. `np_zone_causeway_painted.py` holds the shared cutting and the one tone of the
road's stone (`HONEY`, `MATCHED`), and `drowned()` for what stands under the line.

| What                                                                                             | Picture                                                                  | Script                                       |
| ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ | -------------------------------------------- |
| Wall of the whole road (`fill-np-causeway`, as wide as the zone)                                 | `cw-wall-b` at 256                                                       | `np_kit_causeway_wall.py`                    |
| Kerbs, undersides, torn ends (`mat-`, `kit-`, `fringe-`)                                         | `c-kit` at 250, 170                                                      | `np_kit_causeway.py`                         |
| Quay and span (`cw-arch-quay`, `cw-arch-great`)                                                  | `c-arches` at 384                                                        | `np_zone_causeway_arch.py`                   |
| Gate, stepping pillars, tipped slab                                                              | `c-gate`, `c-arches`, `c-kit`                                            | `np_zone_causeway_gate.py`                   |
| Weir and its buttress                                                                            | `cw-weir` at 140, `cw-wall-b` in its mouths, `c-banks` at its foot       | `np_zone_causeway_weir.py`                   |
| Boat house, and its lamp's eight frames                                                          | `cw-boathouse` at 134                                                    | `np_zone_causeway_{boathouse,boatlamp}.py`   |
| Boardwalk, its three falling frames (`np-planks.png`)                                            | `edge-walks` at 228                                                      | `np_zone_causeway_bamboo.py`                 |
| Lookout; the raft                                                                                | `cw-lookout-b` at 70; `cw-ferry-c` at 50                                 | `np_zone_causeway_{lookout,ferry}.py`        |
| Whole stones over three joints (`cw-joint-weir`, `cw-joint-boathouse`, `cw-end-shore`)           | `cw-wall-ends` at 192                                                    | `np_zone_causeway_joints.py`                 |
| Sledge (`cw-sledge`); both crates' wrecks                                                        | `cw-sledge-b` at 68; `cw-crates-wreck` at 78                             | `np_zone_causeway_sledge.py`, `np_crates.py` |
| Crowns in the wind (`cw-gate-crown`, `cw-shore-crown`, six frames each)                          | cut out of `cw-gate` and `cw-shore-tree`                                 | `np_zone_causeway_wind.py`                   |
| The stork on the nest, three poses (`cw-stork`)                                                  | `cw-stork` at 110                                                        | `np_zone_causeway_stork.py`                  |
| Crane, 16 frames; its ropes sway by 1 to 2 px                                                    | `c-crane`                                                                | `np_zone_causeway_crane.py`                  |
| Lintels, jar heap, lamp post, oil lamps, lotus                                                   | `hide-lintel`, `hide-cause`, `edge-props`, `lotus-a`                     | `np_zone_causeway_props.py`                  |
| Turf over the broken edges                                                                       | `edge-turf`                                                              | `np_zone_causeway_growth.py`                 |
| Naga, banks, rubble, drowned things (`cw-deep`, `cw-slope-*`, `cw-mound`, `cw-heap`, `cw-block`) | `c-naga`, `c-banks`, `chatgpt/drowned-things`                            | `np_zone_causeway_deep.py`                   |
| Old fig at the far shore, with its kerb and wall                                                 | `cw-shore-tree-b` at 192                                                 | `np_zone_causeway_tree.py`                   |
| Drowned trees, gallery, pillars in the lake, front leaves (`cw-mid`, `cw-near`, `cw-front`)      | `chatgpt/dead-trees`, `c-gallery`, `np-cause-mid`, `chatgpt/reeds-front` | `np_zone_causeway_layers.py` with `_far.py`  |
| Sky, far shore and lake (`cw-plate`)                                                             | the art folder's `np-sky-edge` at 640                                    | `np_zone_causeway_sky.py cw-plate`           |

- The road's wall never repeats in one screen: `STRETCHES` gives each part its own place in the painting, and the
  joins lie behind an arch, a pier or a step. The span's outer pier leaves out every other outer stone
  (`Run.bond`), so wall and pier are bonded
- The hollows (`-bays.js`) begin and end behind the arches' outer piers, never beside them; the boat house needs none
- The boardwalk's two ends are broken in the painting itself, so nothing is cut off once the loose boards have fallen
- Still made by code: light and shade (`cw-shadows`, `cw-dawn`, `cw-beam-span` behind the gate), the water's net of light
  on the arches, the mirror strokes and few glints on the lake, the rings of a fish

## Names

- Scripts in `scripts/`, each run by itself; `np_zone_causeway_` `air`, `calm`, `far`, `painted` are what others use.
  `_water_life` and `_lake` make the fish, the ripple and the ring
- `np_water.py` writes the water; run `np_zone_causeway_depth.py` after it, as only this scene lays the plain
  `clear-depth-0`
- Data: `25-neak-pean-causeway-bays.js` (hollows), `25-neak-pean-causeway-stone.js` (stone, water and light, laid before
  the props), `25-neak-pean-causeway-dress.js` (props), `neak-pean-scene-causeway.js`, `neak-pean-air-causeway.js`,
  `neak-pean-air-causeway-lake.js`
- Decks: `cwWalk48High`, `cwWalk32High`, `cwLookout48`, `cwFerry32`

## Round 5, 2026-12-26: what was taken away and calmed

- Measured with `tools-look/calm.py`, before and after: x20 back 0.83, 24 % white -> 0.72, 0 %; x560 back 0.71, 22 % -> 0.64, 1 %;
  x1010 back 0.68, 21 % -> 0.62, 0 %; foot 0.47, 0.39, 0.37 -> 0.46, 0.37, 0.34 (the rest is the front water's)
- Out: the six vines cut flat under the arches, the lake's 620 dashes, the sky's ray bands, two beams, the drawn clouds, hills
  and teal, the dugout, five of seven lake trees; niche, pink lamp stone, plum lantern post, sledge, sprouts, blades, grass,
  shells, jasmine, second candle bowl, turtle, strider, lily, ducks, pillar egret, two sacks or jars; butterflies, dragonflies,
  one swallow, one leaping fish, two ripples, the warmth on the planks
- The egret behind the road lands on the gallery's highest stone (`CAUSEWAY_PERCH`, held by `neak-pean-life.test.js`)
- The wall under the line keeps the painter's own strokes and goes into deep jade toward the screen's foot; over the line its
  grain stays calm. The two loose slabs before it (748, 806) are out
- Sheet: `round5/after-causeway.jpg`

## Round 6: stone brown, wood browner, joints toothed

- One stone for walls, arches, weir, pillars, gate and boat house: `masonry()` with `WALLS` in `np_zone_causeway_painted.py`; only the course one walks on
  is pale (`stone()`, `walked()`), as the owner settled. Wood is a step browner and darker than any stone behind it
- Order of the cutters: `gate`, `tree`, then `wind`; `boathouse`, then `np_touch.py lay` for it, then `boatlamp`; after `np_small_breakables.py` lay
  its notes too, or the jars lose their hand work
- What was mended, picture by picture: `round6/mended-causeway.md`; before and after: `round6/mended-causeway.jpg`

## Weak

- The strip of the road's own water behind the road (rows 160 to 172, `flood-back`) is far bluer than the lake over it, whose tone
  there is about (120, 150, 142): the water artist's
- From about 930 on the camera is still, so the last screens are one picture
- Waves were looked at in stills, not played through by hand
