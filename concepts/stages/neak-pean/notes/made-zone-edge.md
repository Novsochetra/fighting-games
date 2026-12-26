# Baray's Edge, scene `edge` (zone 0): what is painted, and from which picture

Offsets are px from the zone's left wall, rows are the screen's. All pictures of the zone: `np_zone_edge.py [name ...]` in
`../scripts`; sources lie in `../chatgpt/rework/` unless another folder is named. Before and after: `round5/after-edge.jpg`.

| What                                                                       | Offsets                  | Picture in the game                          | From                                      | Script                     |
| -------------------------------------------------------------------------- | ------------------------ | -------------------------------------------- | ----------------------------------------- | -------------------------- |
| Sky, far shore, lake                                                       | all                      | `edge-plate`                                 | `np-sky-edge`, whole                      | `_sky`                     |
| Island, sandbar, boat, lotus, one dead tree                                | the lake                 | `edge-reveal`, `-isle`, `-mid`, `-near`      | see `_bar`; `g-dead` (118)                | `_lake`, `_bar`            |
| The dyke's wall, stairs of whole stones, its end in the lake               | -300 to 1044             | `ed-dyke-a..d` over the kit `np-dyke`        | `e-wall` (512)                            | `_wall`, `_stone`, `_dyke` |
| The age of its stone, one tone to a stone                                  | all                      | in the same, and the sluice                  | -                                         | `_age`                     |
| Turf, corners, the hanging foot over the ditch                             | all                      | in the same, and `edge-ditch`                | `edge-turf` (512)                         | `_turf`, `_ditch`          |
| Culvert and the two vaults                                                 | 114, 842, 915            | in `ed-dyke-b`, `-d`                         | `e-arches` (236, 268)                     | `_stone`                   |
| Second bank, roots and leaning tree, whole, to the stones its roots end in | 480 to 692               | in `ed-dyke-c`; `ed-great-tree-0..3`         | `edge-tree-bank` (222)                    | `_bank`                    |
| Kerbs of the two basins                                                    | 692 to 836               | in `ed-dyke-c`                               | `e-pools` (205)                           | `_stone`, `_dyke`          |
| Broken sluice: pillars, lotus lintel, fallen leaf                          | 328 to 464               | `decks/npEdgeSluice128`, walked on row 10    | `chatgpt/sluice` (150)                    | `_sluice`                  |
| Fisher's hut, each leg a stretch of its own pole longer                    | 740 to 836               | `decks/npEdgeHut96`, walked on row 52        | `e-hut` (134)                             | `_hut`                     |
| Bridge, two lengths of the stilt walk                                      | 372, 980, 1044           | `decks/npEdgeBridge96`, `-Walk48`, `-Walk32` | `edge-walks` (192, 186)                   | `_walks`                   |
| Pavilion and jetty; the bronze gong between its posts                      | 868 to 976, 1028 to 1140 | `ed-pavilion`, `ed-jetty`                    | `chatgpt/np-landing` (308); `edge-props`  | `_landing`                 |
| Covers: jars, dugout, stores                                               | 100, 652, 1120           | `ed-hide-jars`, `-canoe`, `-stores`          | `edge-props` (208), `e-things` (160)      | `_props`, `_things`        |
| Windlass, lamp post, the lamp in the culvert                               | 286, 6, 176              | `ed-winch`, `ed-lamp-post`, `ed-lamp-hung`   | `edge-props`                              | `_props`                   |
| Four egrets far off                                                        | the sky                  | `ed-egret-far-0..7`                          | `chatgpt/egret-fly` (74)                  | `_birds`                   |
| Spirit house, food crate                                                   | -162, -120               | `ed-spirit-house-0..3`, `ed-crate`           | `np-edge-near`, `np-breakables-crates-r2` | `_things`                  |
| Bund under the cart                                                        | -89                      | `ed-bund`                                    | the wall and its turf                     | `_bund`                    |
| Ditch: bed, fallen blocks                                                  | -300 to 140              | `ed-ditch-0..7`, `edge-ditch`                | `e-beds`, first strip; `e-wall`           | `_ditch_water`, `_ditch`   |

Light: `_tone.py` holds the morning (air, foam, the lake's colour on every row) and `settled()`, which brings a painting down into it:
one multiply, less saturation, and what is still too light only a part of the way up. Whoever adds a thing on the lake asks `lake(row)`.

## Round 5, what changed

- the sky is one painting with a soft tone; no sun disc, beams, drifting sparks, far silver trees or paddy glints. A few dashes under
  the sun are the lake's only light. White in the back: 8 to 43 % before, 0 now
- the great tree's bank moved 24 to the left, so the painting ends by itself: its right root goes into its own stones. The first small
  trough, its white bar and the front root are out; the road is one level top from 500 to 692 and goes down to 24 there. The basins
  begin behind the bank's stones
- stone: grey-brown, orange only in the top rows, brown-green from the waterline down, also under the basins and in the sluice's channel
- sluice cut larger and whole; chains, mat, strips, the bridge's two legs and the notch are out. Way over it: 332 to 460, height 80
- out: hut's red piers, chips, paddle, tripod with its flames and smoke, candles and their glow, three neon lanterns, round clods,
  the post on the first screen, stump and white trees behind the fight, rings on the far lake, mirrors of tree and pavilion
- moved: winch to the sluice, lamp post to the stair's foot, jar and basket away from the pillar, second wave's start and hide +24

## Still drawn by a script

- light and shade: `ed-cast-*`, `ed-glow-lamp`, the mirrors `ed-mirror-*` (taken from the painted pictures), glints, rings, drops
- the ditch's moving water over its painted bed, the thin strip of earth where the paddies end

## Open

- `chatgpt/rework/wanted/edge-tree-pools.md` (priority 2): the two basins with their water in one painting. When it lands: `pools()` in
  `np_zone_edge_dyke.py` lays it so that its bank stands on 678 to 692 (try row 138), instead of `stones.pools()`, and `basins()` in `np_water_edge.py` goes; the falls stay
- `edge-hut-2.md` is cancelled
- no longer used: `edge-far`, `edge-shimmer-*`, `ed-root-front`, `ed-gate-leaf-*`, `ed-cook-fire-*`, `ed-smoke-*`, `ed-chips`, `ed-paddle`,
  `ed-paddy-*`, `ed-glow-fire`, `ed-glow-candles`, `ed-mirror-tree-*`, `ed-mirror-pavilion-*`, `ed-twinkle-0..7`, `decks/npEdgeSluice96`
- the water agent's flood, falls and drowned things, and the small agent's hen, frog and butterfly stand in this zone and are theirs
