# Neak Pean: the pictures in use, 26 December (after the clearing of unused ones)

The pixel artists' work list. Each table is sorted by how much of the screen one frame covers, the largest first.

- Paths are under `apps/web/games/steel-and-dust-2/assets/backdrops/neak-pean/`; a path that begins with `sprites/` is under `assets/`.
- `name-{0..7}.png` is one animation in separate files. Its colours are those of the richest frame; its crumbs are the sum over all frames.
- colours and crumbs (islands of 1 to 3 pixels) are from `tools/pixels.py`, counted on the whole file, so a sheet or a layer of leaves scores high by nature.
- stands: the painted part of one frame in screen pixels (the screen is 384x216), capped at the screen; `2:1` marks two picture pixels to one screen pixel. For a sprite sheet the frame size is the file's own, and `stands` is already at the size it is drawn.
- zones: 0 edge, 1 gallop, 2 causeway, 3 pools, 4 conduit, 5 island. It comes from the data and from a log of what the game drew at 8 or 9 spots a zone, so a rare event may be missing.
- cutter: the script that writes the file (several: the last one run wins). Empty: packed or made by another tool.
- Not listed: the hero, the loot, the HUD and the pictures other missions own (`slinger`, `assassin`, `cutter` and `bomber` raiders, the Preah Khan fire pot, `jadeSplash`, `reedFish`). Leave them.

## Zone 0 Baray's Edge

| picture                              | size        | colours | crumbs | stands  | % screen | zones | cutter (np_*.py)            |
| ------------------------------------ | ----------- | ------: | -----: | ------- | -------: | ----- | --------------------------- |
| `edge-plate.png`                     | 440x216     |      44 |      0 | 384x216 |    100.0 | 0     | zone_edge                   |
| `dress/ed-dyke-c.png`                | 384x120     |    1220 |      5 | 384x111 |     33.1 | 0     | zone_edge                   |
| `dress/ed-dyke-b.png`                | 344x120     |     556 |      0 | 344x103 |     28.2 | 0     | zone_edge                   |
| `dress/ed-dyke-a.png`                | 408x120     |     319 |      0 | 384x82  |     19.2 | 0     | zone_edge                   |
| `dress/ed-dyke-d.png`                | 208x120     |     589 |      0 | 205x77  |     13.6 | 0     | zone_edge                   |
| `decks/npEdgeSluice128.png`          | 136x118     |     478 |      0 | 136x118 |     13.0 | 0     | zone_edge                   |
| `edge-grove.png`                     | 1250x216    |      28 |     12 | 93x152  |     11.0 | 0     | zone_edge                   |
| `dress/ed-great-tree-3.png`          | 222x100     |      34 |      4 | 200x99  |      9.2 | 0     | zone_edge                   |
| `dress/ed-ditch-{0..7}.png`          | 440x21 (x8) |     744 |      0 | 384x21  |      9.0 | 0     | zone_edge                   |
| `dress/ed-pavilion.png`              | 97x121      |      95 |      0 | 97x121  |      8.7 | 0     | zone_edge                   |
| `decks/npEdgeHut96.png`              | 118x100     |      54 |      1 | 112x100 |      6.9 | 0     | zone_edge                   |
| `edge-ditch.png`                     | 1500x216    |      40 |      9 | 384x42  |      4.5 | 0     | zone_edge                   |
| `dress/ed-bund.png`                  | 130x38      |      65 |      0 | 130x32  |      3.6 | 0     | zone_edge                   |
| `dress/ed-jetty.png`                 | 117x52      |      25 |      0 | 117x52  |      3.0 | 0     | zone_edge                   |
| `edge-front.png`                     | 2147x216    |      24 |      1 | 384x54  |      3.0 | 0     | zone_edge                   |
| `edge-reveal.png`                    | 416x216     |      29 |     50 | 88x65   |      2.3 | 0     | zone_edge                   |
| `dress/ed-hide-jars.png`             | 56x38       |      36 |      0 | 56x38   |      2.1 | 0     | zone_edge                   |
| `dress/ed-weir-4.png`                | 62x48       |      29 |      2 | 61x32   |      2.0 | 0     | zone_edge                   |
| `dress/ed-hide-stores.png`           | 48x48       |      35 |      0 | 48x48   |      2.0 | 0     | zone_edge                   |
| `dress/ed-hide-canoe.png`            | 76x40       |      29 |      0 | 76x40   |      1.9 | 0     | zone_edge                   |
| `dress/ed-pools-2.png`               | 196x78      |      38 |      5 | 143x44  |      1.5 | 0     | zone_edge                   |
| `dress/ed-cast-deck.png`             | 92x15       |       1 |      0 | 88x15   |      1.4 | 0     | zone_edge                   |
| `dress/ed-winch.png`                 | 70x42       |      35 |      0 | 70x42   |      1.4 | 0     | zone_edge                   |
| `dress/ox-cart-jars.png`             | 49x39       |      16 |      0 | 49x39   |      1.4 | 0     | dress_water                 |
| `decks/npEdgeBridge96.png`           | 111x12      |      32 |      0 | 111x12  |      1.3 | 0     | zone_edge                   |
| `dress/ed-lamp-post.png`             | 29x58       |      34 |      0 | 29x58   |      1.1 | 0     | zone_edge                   |
| `dress/ed-mirror-pillars-{0..5}.png` | 148x19 (x6) |     159 |     37 | 136x19  |      1.0 | 0     | zone_edge                   |
| `decks/npEdgeWalk48.png`             | 60x48       |      32 |      0 | 55x41   |      0.9 | 0     | zone_edge                   |
| `dress/ed-cast-tree.png`             | 148x14      |       1 |      2 | 131x12  |      0.8 | 0     | zone_edge                   |
| `dress/ed-glow-lamp.png`             | 32x30       |       3 |      0 | 31x28   |      0.8 | 0     | zone_edge                   |
| `decks/npEdgeWalk32.png`             | 44x48       |      32 |      0 | 41x48   |      0.8 | 0     | zone_edge                   |
| `dress/ed-mirror-hut-{0..5}.png`     | 130x19 (x6) |      44 |     56 | 108x19  |      0.6 | 0     | zone_edge                   |
| `dress/np-sunk-finial.png`           | 22x22       |      20 |      0 | 22x22   |      0.4 | 0     | small_bed                   |
| `dress/ed-cast-palm.png`             | 66x12       |       1 |      0 | 52x12   |      0.4 | 0     | zone_edge                   |
| `dress/ed-cast-small.png`            | 26x11       |       1 |      0 | 22x11   |      0.2 | 0     | zone_edge                   |
| `dress/ed-ring-{0..5}.png`           | 33x7 (x6)   |       2 |      6 | 27x7    |      0.0 | 0     | water water_rings zone_edge |
| `dress/ed-shine-{0..3}.png`          | 30x16 (x4)  |       1 |      6 | 10x13   |      0.0 | 0     | water water_rings zone_edge |
| `dress/ed-glint-{0..2}.png`          | 9x3 (x3)    |       3 |      1 | 9x3     |      0.0 | 0     | zone_edge                   |
| `dress/ed-drip-{0..8}.png`           | 15x43 (x9)  |       1 |     14 | 5x3     |      0.0 | 0     | zone_edge                   |
| `dress/ed-twinkle-small-{0..7}.png`  | 12x6 (x8)   |       2 |     14 | 4x1     |      0.0 | 0     | zone_edge                   |

## Zone 1 The Gallop

| picture                            | size                      | colours | crumbs | stands     | % screen | zones | cutter (np_*.py)         |
| ---------------------------------- | ------------------------- | ------: | -----: | ---------- | -------: | ----- | ------------------------ |
| `gallop-plate.png`                 | 472x216                   |      64 |      0 | 384x216    |    100.0 | 1     | gallop_lake layers_water |
| `sprites/lake/np-light-gold.png`   | 384x152 frames in 384x152 |       2 |      0 | 384x121    |     53.6 | 1     | gallop_light             |
| `gallop-sky.png`                   | 800x96                    |      26 |      0 | 384x96     |     44.4 | 1     | gallop_sky layers_water  |
| `sprites/lake/np-light-silver.png` | 384x152 frames in 384x152 |       3 |      0 | 384x77     |     34.5 | 1     | gallop_light             |
| `sprites/lake/np-covers.png`       | 264x176 frames in 528x176 |     578 |      2 | 240x160    |     22.1 | 1     | gallop_covers            |
| `gallop-shore.png`                 | 472x96                    |       3 |      0 | 384x96     |     18.7 | 1     | gallop_sky layers_water  |
| `sprites/boats/np-raft.png`        | 401x148                   |      96 |      0 | 200x74 2:1 |      9.7 | 1     | gallop_raft              |
| `gallop-isle2.png`                 | 490x216                   |      38 |     16 | 119x91     |      5.7 | 1     | layers_water             |
| `sprites/lake/np-sandbar.png`      | 415x114 frames in 415x114 |      32 |      0 | 204x46     |      5.7 | 1     | gallop_small             |
| `sprites/lake/np-limb.png`         | 364x230 frames in 364x230 |      96 |      1 | 182x115    |      5.5 | 1     | gallop_limb              |
| `gallop-trees.png`                 | 790x216                   |      56 |     29 | 384x107    |      4.3 | 1     | layers_water             |
| `fx/gallop-lanes.png`              | 590x196                   |      24 |     56 | 384x184    |      4.1 | 1     | gallop_lake layers_water |
| `gallop-isle1.png`                 | 490x216                   |      43 |     17 | 101x78     |      4.0 | 1     | layers_water             |
| `gallop-isle0.png`                 | 490x216                   |      41 |      9 | 82x63      |      2.9 | 1     | layers_water             |
| `gallop-far.png`                   | 526x216                   |      56 |      7 | 384x46     |      2.6 | 1     | layers_water             |
| `fx/air-haze-{0..1}.png`           | 256x22 (x2)               |       1 |      0 | 256x14     |      2.5 | 1     | air                      |
| `dress/pale-stage.png`             | 221x77                    |      92 |      0 | 110x38 2:1 |      2.1 | 1     | gallop_perches           |
| `dress/pale-old-blocks.png`        | 96x26                     |      94 |      0 | 96x26      |      2.0 | 1     | gallop_passing           |
| `dress/pale-fishing-sweep.png`     | 180x154                   |      96 |      2 | 90x77 2:1  |      2.0 | 1     | gallop_perches           |
| `dress/pale-canoe.png`             | 247x62                    |      88 |      0 | 124x31 2:1 |      1.4 | 1     | gallop_canoe             |
| `gallop-near.png`                  | 2007x216                  |      57 |     20 | 384x107    |      1.4 | 1     | layers_water             |
| `dress/front-cattails.png`         | 50x51                     |      89 |      0 | 50x51      |      1.4 | 1     | gallop_passing           |
| `dress/pale-cattails.png`          | 50x51                     |      89 |      0 | 50x51      |      1.4 | 1     | gallop_passing           |
| `dress/pale-dead-tree-nest.png`    | 51x81                     |      62 |      1 | 51x81      |      1.4 | 1     | gallop_passing           |
| `gallop-mid.png`                   | 1917x216                  |      58 |     59 | 384x98     |      1.2 | 1     | layers_water             |
| `dress/pale-lotus-a-{0..5}.png`    | 112x76 (x6)               |      96 |      0 | 54x36 2:1  |      1.2 | 1     | gallop_lotus             |
| `dress/np-sunk-trunk.png`          | 60x27                     |      15 |      0 | 60x27      |      1.2 | 1     | small_bed                |
| `dress/front-post.png`             | 45x39                     |      93 |      0 | 45x39      |      1.1 | 1     | gallop_passing           |
| `dress/pale-boy-stump.png`         | 80x107                    |      95 |      2 | 40x54 2:1  |      1.0 | 1     | gallop_perches           |
| `dress/pale-lotus-b-{0..5}.png`    | 94x76 (x6)                |      96 |      0 | 46x34 2:1  |      0.9 | 1     | gallop_lotus             |
| `dress/pale-broken-walk.png`       | 157x48                    |      96 |      0 | 78x24 2:1  |      0.7 | 1     | gallop_canoe             |
| `dress/pale-lotus-low.png`         | 78x46                     |      88 |      0 | 39x22 2:1  |      0.6 | 1     | gallop_lotus             |
| `dress/pale-lily-pads-bloom.png`   | 84x40                     |      71 |      0 | 42x20 2:1  |      0.5 | 1     | gallop_lotus             |
| `dress/pale-lily-pads.png`         | 88x34                     |      63 |      0 | 44x16 2:1  |      0.4 | 1     | gallop_lotus             |
| `sprites/lake/np-boy.png`          | 72x96 frames in 648x96    |      96 |      0 | 20x32      |      0.4 | 1     | gallop_boy               |
| `dress/pale-dead-fork.png`         | 27x40                     |      52 |      0 | 27x40      |      0.4 | 1     | gallop_passing           |
| `sprites/lake/np-hat-man.png`      | 72x80 frames in 648x80    |     142 |      0 | 26x26      |      0.4 | 1     | gallop_people            |
| `sprites/lake/np-rower.png`        | 72x80 frames in 648x80    |     163 |      0 | 26x26      |      0.4 | 1     | gallop_people            |
| `sprites/lake/np-elder.png`        | 72x80 frames in 648x80    |      96 |      0 | 20x32      |      0.4 | 1     | gallop_people            |
| `sprites/lake/np-pole-boy.png`     | 72x80 frames in 648x80    |      87 |      0 | 16x32      |      0.3 | 1     | gallop_people            |
| `sprites/lake/np-climb.png`        | 124x132 frames in 620x132 |      48 |      0 | 28x19      |      0.3 | 1     | gallop_climb             |
| `sprites/lake/np-gift.png`         | 24x24 frames in 96x24     |      57 |      0 | 12x10      |      0.1 | 1     | gallop_flowers           |
| `sprites/lake/np-hoof-rings.png`   | 48x14 frames in 192x14    |       4 |      2 | 16x3       |      0.0 | 1     | gallop_small             |
| `sprites/lake/np-marigolds.png`    | 9x9 frames in 72x9        |      65 |      0 | 3x3        |      0.0 | 1     | gallop_flowers           |

## Zone 2 Drowned Causeway

| picture                                             | size                   | colours | crumbs | stands  | % screen | zones | cutter (np_*.py)                           |
| --------------------------------------------------- | ---------------------- | ------: | -----: | ------- | -------: | ----- | ------------------------------------------ |
| `cw-plate.png`                                      | 448x216                |      32 |      0 | 384x216 |    100.0 | 2     | zone_causeway_sky                          |
| `cw-isle-{1..7}.png`                                | 784x216 (x7)           |      40 |     10 | 197x143 |     13.2 | 2     | zone_causeway_sky                          |
| `cw-near.png`                                       | 1370x216               |      40 |      8 | 384x124 |      6.7 | 2     | zone_causeway_layers                       |
| `cw-isle-a.png`                                     | 450x216                |      39 |      1 | 127x90  |      5.6 | 2     | zone_causeway_sky                          |
| `dress/cw-crane-{0,1,2,3,4,5,6,11,12,13,14,15}.png` | 132x97 (x12)           |      94 |      0 | 116x97  |      4.7 | 2     | zone_causeway_crane                        |
| `cw-far.png`                                        | 582x216                |      39 |      7 | 384x70  |      4.3 | 2     | zone_causeway_sky                          |
| `dress/cw-weir-pier.png`                            | 93x71                  |     185 |      0 | 93x71   |      3.4 | 2     | zone_causeway_weir                         |
| `decks/cwLookout48.png`                             | 59x92                  |      73 |      0 | 59x92   |      3.2 | 2     | zone_causeway_bamboo                       |
| `cw-mid.png`                                        | 877x216                |      40 |      8 | 384x105 |      2.4 | 2     | zone_causeway_layers                       |
| `sprites/lake/np-planks.png`                        | 80x87 frames in 240x87 |      34 |      0 | 72x15   |      1.0 | 2     | zone_causeway_bamboo                       |
| `cw-front.png`                                      | 2440x216               |      40 |      1 | 384x26  |      0.6 | 2     | zone_causeway_layers                       |
| `dress/cw-arch-light-7.png`                         | 191x54                 |       1 |     45 | 187x33  |      0.4 | 2     | zone_causeway_arch                         |
| `dress/cw-offering-7.png`                           | 28x11                  |      19 |      0 | 28x11   |      0.3 | 2     | zone_causeway_props                        |
| `dress/cw-gold-{0..7}.png`                          | 25x13 (x8)             |      14 |      0 | 25x13   |      0.2 | 2     | zone_causeway_water_life                   |
| `dress/cw-quay-light-{3..4}.png`                    | 172x38 (x2)            |       1 |     63 | 159x17  |      0.2 | 2     | zone_causeway_arch                         |
| `dress/cw-boat-lamp-{3..4}.png`                     | 8x17 (x2)              |      22 |      0 | 8x17    |      0.1 | 2     | small_lamps                                |
| `dress/cw-ripple-{0..5}.png`                        | 44x9 (x6)              |       2 |      4 | 37x7    |      0.0 | 2     | water water_rings zone_causeway_water_life |
| `dress/cw-rise-{0..5}.png`                          | 34x9 (x6)              |       2 |      4 | 19x5    |      0.0 | 2     | zone_causeway_lake                         |

## Zone 3 The Four Pools

| picture                             | size       | colours | crumbs | stands  | % screen | zones   | cutter (np_*.py)   |
| ----------------------------------- | ---------- | ------: | -----: | ------- | -------: | ------- | ------------------ |
| `pool-air.png`                      | 1432x216   |     400 |      0 | 384x216 |    100.0 | 3 hoist | zone_pools         |
| `pool-sky.png`                      | 520x216    |       7 |      0 | 384x216 |    100.0 | 3 hoist | zone_pools         |
| `pool-mid.png`                      | 860x216    |      22 |     12 | 384x216 |     48.6 | 3 hoist | zone_pools         |
| `pool-bank.png`                     | 1180x216   |      27 |      0 | 384x198 |     47.9 | 3 hoist | zone_pools         |
| `pool-under.png`                    | 1100x216   |      28 |      4 | 384x216 |     38.0 | 3 hoist | zone_pools         |
| `dress/pool-stone.png`              | 1304x216   |      95 |      0 | 384x128 |     30.7 | 3 hoist | zone_pools         |
| `dress/pool-wall-dry.png`           | 244x82     |      28 |      0 | 244x82  |     20.0 | 3 hoist | zone_pools         |
| `pool-stand.png`                    | 1432x216   |     175 |      0 | 384x162 |     17.3 | 3 hoist | zone_pools         |
| `dress/pool-wall-full.png`          | 188x69     |      28 |      0 | 188x69  |     15.5 | 3 hoist | zone_pools         |
| `dress/pool-wall-deep.png`          | 216x54     |      40 |      0 | 216x54  |     14.0 | 3 hoist | zone_pools         |
| `kit-np-pools.png`                  | 128x176    |      93 |      0 | 128x160 |     14.0 | 3 hoist | zone_pools         |
| `dress/pool-fig.png`                | 110x187    |      24 |      0 | 108x187 |     11.4 | 3 hoist | zone_pools         |
| `dress/pool-shade.png`              | 1280x216   |       1 |     25 | 384x110 |     10.8 | 3 hoist | zone_pools         |
| `dress/pool-pit.png`                | 104x90     |      32 |      0 | 104x90  |     10.4 | 3 hoist | rides              |
| `dress/pool-vault.png`              | 101x94     |      40 |      0 | 101x94  |      9.9 | 3 hoist | zone_pools         |
| `dress/pool-gantry.png`             | 139x134    |      28 |      0 | 139x134 |      7.5 | 3 hoist | rides              |
| `decks/poolDredge.png`              | 190x110    |      16 |      0 | 147x110 |      6.3 | 3       | zone_pools         |
| `decks/poolBridgeB.png`             | 112x91     |      40 |      0 | 112x91  |      6.2 | 3       | zone_pools         |
| `decks/poolRoot.png`                | 154x75     |      24 |      1 | 130x75  |      6.0 | 3       | zone_pools         |
| `fx/air-shaft-green.png`            | 111x140    |       1 |      0 | 79x134  |      4.5 | 3 hoist | air                |
| `dress/pool-mud.png`                | 210x20     |       1 |      2 | 210x20  |      4.1 | 3 hoist | zone_pools         |
| `dress/pool-ox.png`                 | 49x51      |      16 |      0 | 49x51   |      2.8 | 3 hoist | zone_pools         |
| `dress/pool-horse.png`              | 56x43      |      44 |      0 | 55x43   |      2.6 | 3 hoist | zone_pools         |
| `dress/pool-silt-cover.png`         | 59x40      |      28 |      0 | 59x40   |      2.3 | 3 hoist | zone_pools         |
| `dress/pool-lion.png`               | 43x46      |      44 |      0 | 43x46   |      2.3 | 3 hoist | zone_pools         |
| `dress/pool-elephant.png`           | 43x44      |      44 |      0 | 43x44   |      2.2 | 3 hoist | zone_pools         |
| `decks/poolBridgeC.png`             | 69x85      |      40 |      0 | 69x85   |      2.1 | 3       | zone_pools         |
| `pool-front.png`                    | 1700x216   |      24 |      2 | 384x42  |      2.0 | 3       | zone_pools         |
| `decks/poolLotusLeft.png`           | 36x56      |      60 |      0 | 36x56   |      2.0 | 3 hoist | zone_pools         |
| `decks/poolLotusRight.png`          | 37x56      |      60 |      0 | 37x56   |      1.9 | 3 hoist | zone_pools         |
| `fringe-np-pools.png`               | 384x29     |      30 |      8 | 349x29  |      1.8 | 3 hoist | zone_pools         |
| `dress/pool-silt-low.png`           | 45x45      |      28 |      0 | 45x45   |      1.8 | 3 hoist | zone_pools         |
| `dress/pl-lotus-deep.png`           | 48x62      |      14 |      0 | 48x62   |      1.5 | 3 hoist | zone_pools         |
| `fx/air-shaft-green-thin.png`       | 67x128     |       1 |      0 | 51x119  |      1.5 | 3       | air                |
| `dress/pool-weir.png`               | 29x44      |      32 |      0 | 29x44   |      1.5 | 3       | zone_pools         |
| `dress/pool-lotus-fallen-a.png`     | 58x28      |      28 |      0 | 58x28   |      1.4 | 3 hoist | zone_pools         |
| `dress/pool-sun.png`                | 1280x216   |       1 |      3 | 384x48  |      1.4 | 3 hoist | zone_pools         |
| `dress/pool-torch-warm-{0..2}.png`  | 84x84 (x3) |       1 |      0 | 28x76   |      1.3 | 3 hoist | zone_pools         |
| `dress/pool-lotus-fallen-b.png`     | 57x28      |      28 |      0 | 57x28   |      1.3 | 3 hoist | zone_pools         |
| `dress/pool-spout-{0..3}.png`       | 46x47 (x4) |      20 |     17 | 45x47   |      1.3 | 3       | zone_pools         |
| `decks/poolBridgeA.png`             | 60x23      |      40 |      0 | 59x23   |      1.0 | 3       | zone_pools         |
| `dress/pool-lintel.png`             | 50x17      |      16 |      0 | 50x17   |      1.0 | 3 hoist | zone_pools         |
| `fx/air-caustwall-{0..7}.png`       | 96x56 (x8) |       1 |     36 | 92x56   |      1.0 | 3 hoist | air                |
| `dress/pool-drum.png`               | 28x21      |      16 |      0 | 28x21   |      0.7 | 3 hoist | zone_pools         |
| `dress/pool-bucket-{0..4}.png`      | 26x57 (x5) |      16 |      0 | 18x57   |      0.5 | 3 hoist | zone_pools         |
| `dress/pool-lotus-stone.png`        | 23x22      |      16 |      0 | 23x22   |      0.4 | 3 hoist | zone_pools         |
| `fx/air-dapple-b-{0..7}.png`        | 72x12 (x8) |       1 |      0 | 64x9    |      0.4 | 3 hoist | air                |
| `fx/air-dapple-a-{0..7}.png`        | 72x12 (x8) |       1 |      0 | 62x10   |      0.4 | 3 hoist | air                |
| `dress/pl-lily-pads.png`            | 27x19      |      10 |      0 | 27x19   |      0.3 | 3 hoist | zone_pools         |
| `dress/pl-jug.png`                  | 15x22      |      11 |      0 | 15x22   |      0.3 | 3 hoist | zone_pools         |
| `dress/pl-basket-silt.png`          | 15x15      |      16 |      0 | 15x15   |      0.2 | 3 hoist | zone_pools         |
| `dress/pool-puddle-wide-{0..3}.png` | 34x6 (x4)  |       6 |      0 | 32x6    |      0.2 | 3       | zone_pools         |
| `dress/pool-bend-{0..1}.png`        | 15x11 (x2) |      20 |      0 | 14x10   |      0.1 | 3 hoist | zone_pools         |
| `dress/pl-spade.png`                | 8x29       |       7 |      0 | 8x29    |      0.1 | 3 hoist | zone_pools         |
| `fx/air-leaf-dry-lying.png`         | 5x4        |       5 |      0 | 5x4     |      0.0 | 3       | air small_critters |
| `fx/air-leaf-dry-{0..2}.png`        | 5x5 (x3)   |       5 |      0 | 4x5     |      0.0 | 3 hoist | air small_critters |
| `dress/pool-weep-{0..3}.png`        | 5x10 (x4)  |       2 |      0 | 3x10    |      0.0 | 3 hoist | zone_pools         |
| `dress/pool-drip-{0..7}.png`        | 3x34 (x8)  |       2 |     16 | 1x13    |      0.0 | 3 hoist | zone_pools         |

## Zone 4 The Conduit

| picture                           | size         | colours | crumbs | stands  | % screen | zones        | cutter (np_*.py)      |
| --------------------------------- | ------------ | ------: | -----: | ------- | -------: | ------------ | --------------------- |
| `conduit-hall.png`                | 600x216      |      32 |      0 | 384x216 |    100.0 | 4 hoist well | zone_conduit          |
| `conduit-light.png`               | 504x216      |      16 |      0 | 384x216 |    100.0 | 4 hoist well | zone_conduit          |
| `conduit-drain.png`               | 866x216      |      40 |      0 | 384x216 |     83.8 | 4 hoist well | zone_conduit          |
| `fx/np-torchlight-{0..3}.png`     | 88x88 (x4)   |       1 |    186 | 79x79   |      4.8 | 4 hoist      | rides                 |
| `decks/npDrainLintel96.png`       | 96x64        |     141 |      0 | 96x64   |      4.2 | 4 hoist      | zone_conduit          |
| `decks/npDrainWalk160.png`        | 160x64       |      52 |      0 | 160x64  |      3.0 | 4 well       | zone_conduit          |
| `conduit-fore.png`                | 1312x216     |      24 |      0 | 384x22  |      2.2 | 4 hoist      | zone_conduit          |
| `fx/conduit-well-lip-right.png`   | 54x42        |     321 |      0 | 54x42   |      2.2 | 4 well       |                       |
| `fx/conduit-pour-{0..5}.png`      | 64x118 (x6)  |      49 |     17 | 38x90   |      1.9 | 4            | zone_conduit          |
| `fx/conduit-burst.png`            | 64x118       |      49 |      3 | 31x90   |      1.8 | 4            | zone_conduit          |
| `fx/conduit-dribble-{0..4}.png`   | 64x118 (x5)  |      47 |      4 | 31x90   |      1.7 | 4            | zone_conduit          |
| `fx/conduit-well-lip.png`         | 49x43        |     263 |      0 | 49x43   |      1.6 | 4 well       |                       |
| `fx/conduit-warm-face-{0..2}.png` | 104x104 (x3) |       2 |     29 | 45x83   |      1.6 | 4 well       | zone_conduit          |
| `decks/npDrainShelf64.png`        | 64x48        |      32 |      0 | 64x48   |      1.5 | 4 hoist      | zone_conduit          |
| `fx/conduit-warm-side-{0..2}.png` | 104x104 (x3) |       4 |      9 | 43x82   |      1.3 | 4 hoist      | zone_conduit          |
| `fx/conduit-wallnet-{0..7}.png`   | 866x216 (x8) |      96 |      8 | 384x77  |      1.2 | 4 hoist well | zone_conduit          |
| `fx/conduit-ebb-{0..3}.png`       | 64x118 (x4)  |      27 |     20 | 35x71   |      1.0 | 4            | zone_conduit          |
| `fx/conduit-rootfall-{0..5}.png`  | 40x118 (x6)  |      42 |     30 | 28x90   |      0.8 | 4            | zone_conduit          |
| `fx/conduit-warm-lamp-{0..2}.png` | 34x34 (x3)   |       3 |      3 | 28x28   |      0.7 | 4 hoist      | zone_conduit          |
| `fx/conduit-runnel-{0..3}.png`    | 100x34 (x4)  |      11 |     67 | 93x33   |      0.5 | 4 hoist      | zone_conduit          |
| `dress/cz-torch-face-{0,2,3}.png` | 16x27 (x3)   |      36 |      0 | 16x23   |      0.3 | 4 hoist well | small_conduit         |
| `dress/cz-torch-{0,2,3}.png`      | 16x30 (x3)   |      36 |      0 | 16x23   |      0.3 | 4 hoist well | small_conduit         |
| `dress/cz-lamp-{0,2}.png`         | 17x18 (x2)   |      14 |      0 | 16x14   |      0.2 | 4 hoist well | small_conduit         |
| `fx/conduit-swell-{0..2}.png`     | 64x118 (x3)  |      21 |      4 | 16x32   |      0.1 | 4 well       | zone_conduit          |
| `fx/conduit-seep-{0..2}.png`      | 64x118 (x3)  |      16 |      0 | 13x12   |      0.1 | 4 well       | zone_conduit          |
| `fx/air-shine-{0..3}.png`         | 26x14 (x4)   |       1 |      5 | 9x13    |      0.0 | 4 hoist well | air water water_rings |
| `fx/conduit-grit-{1..7}.png`      | 20x56 (x7)   |       2 |     88 | 15x30   |      0.0 | 4            | zone_conduit          |

## Zone 5 The Island

| picture                             | size         | colours | crumbs | stands      | % screen | zones  | cutter (np_*.py)          |
| ----------------------------------- | ------------ | ------: | -----: | ----------- | -------: | ------ | ------------------------- |
| `island-sky.png`                    | 504x216      |     370 |      0 | 384x216     |    100.0 | 5 well | layers_temple zone_island |
| `island-far.png`                    | 544x216      |     988 |      0 | 384x143     |     61.9 | 5 well | layers_temple zone_island |
| `island-temple.png`                 | 416x216      |     375 |      0 | 348x136     |     31.4 | 5 well | layers_temple zone_island |
| `sprites/props/doors/neak-pean.png` | 272x207      |     107 |      0 | 136x104 2:1 |     11.8 | 5 well | door                      |
| `island-cloudbank.png`              | 504x216      |      24 |      0 | 133x74      |      5.5 | 5 well | layers_temple zone_island |
| `dress/is-mirror-{0..3}.png`        | 201x25 (x4)  |     252 |      8 | 201x25      |      4.5 | 5 well | zone_island_mirror        |
| `dress/is-shore-{0..3}.png`         | 253x27 (x4)  |      24 |     21 | 251x27      |      1.9 | 5 well | zone_island_life          |
| `dress/is-front-lotus-{0..3}.png`   | 50x49 (x4)   |      32 |      0 | 50x49       |      1.5 | 5 well | zone_island_front         |
| `dress/is-rim-{0..3}.png`           | 345x123 (x4) |       2 |    519 | 343x123     |      1.2 | 5      | zone_island_glory         |
| `island-clouds.png`                 | 512x216      |      24 |      3 | 354x34      |      1.2 | 5 well | layers_temple zone_island |
| `dress/is-front-reeds-{0..3}.png`   | 45x39 (x4)   |      31 |      0 | 45x39       |      0.8 | 5 well | zone_island_front         |
| `dress/is-pads-{0..3}.png`          | 65x22 (x4)   |      59 |      3 | 65x22       |      0.8 | 5 well | zone_island_pads          |
| `dress/is-shimmer-{0..3}.png`       | 322x95 (x4)  |      49 |    148 | 321x95      |      0.7 | 5 well | zone_island_life          |
| `dress/is-glow-{0..2}.png`          | 21x33 (x3)   |       3 |      0 | 21x33       |      0.7 | 5 well | zone_island_life          |
| `dress/is-footing-{0..1}.png`       | 24x20 (x2)   |      44 |      0 | 24x20       |      0.5 | 5      | zone_island_pedestals     |
| `decks/npIslePedestalB.png`         | 28x16        |      44 |      0 | 28x16       |      0.5 | 5 well | zone_island_pedestals     |
| `dress/is-laid-{0..1}.png`          | 28x16 (x2)   |      61 |      0 | 28x16       |      0.5 | 5      | zone_island_pedestals     |
| `decks/npIslePedestalA.png`         | 28x16        |      61 |      0 | 28x16       |      0.5 | 5 well | zone_island_pedestals     |
| `dress/is-dapple-{0..3}.png`        | 116x20 (x4)  |       1 |     10 | 110x20      |      0.3 | 5 well | zone_island_shade         |
| `dress/is-way-{0..2}.png`           | 56x55 (x3)   |       2 |     24 | 56x55       |      0.3 | 5      | zone_island_glory         |
| `dress/is-ripple-{0..5}.png`        | 164x27 (x6)  |       1 |    208 | 164x27      |      0.3 | 5 well | zone_island_life          |
| `dress/is-nets-{0..5}.png`          | 136x12 (x6)  |       1 |     99 | 135x12      |      0.1 | 5 well | zone_island_life          |
| `dress/is-road-{0..3}.png`          | 24x24 (x4)   |       2 |     11 | 16x23       |      0.1 | 5      | zone_island_glory         |

## Shared by several zones (one artist only; say who takes it)

| picture                                 | size                   | colours | crumbs | stands      | % screen | zones                  | cutter (np_*.py)        |
| --------------------------------------- | ---------------------- | ------: | -----: | ----------- | -------: | ---------------------- | ----------------------- |
| `dress/cw-dawn.png`                     | 730x216                |       1 |      0 | 384x216     |    100.0 | 2 3                    | zone_causeway_light     |
| `fill-np-causeway.png`                  | 1792x272               |    1358 |      0 | 384x216     |    100.0 | 1 2 3 hoist            | kit_causeway            |
| `fill-np-drain.png`                     | 384x256                |      40 |      0 | 384x216     |    100.0 | 3 4 hoist well         | kits_shade zone_conduit |
| `fill-np-dyke.png`                      | 1536x272               |      36 |      0 | 384x216     |    100.0 | 0 1 2                  | zone_edge               |
| `fill-np-isle.png`                      | 512x272                |      28 |      0 | 384x216     |    100.0 | 4 5 well               | zone_island_tiles       |
| `fill-np-pools.png`                     | 384x256                |      40 |      0 | 384x216     |    100.0 | 2 3 hoist              | zone_pools              |
| `np-drain-back.png`                     | 384x208                |      40 |      0 | 384x208     |     96.3 | 3 4 hoist well         | kits_shade zone_conduit |
| `dress/gl-gate-tree.png`                | 442x196                |     281 |      0 | 378x196     |     64.9 | 1 2                    | gallop_gate             |
| `edge-fields.png`                       | 1040x216               |      32 |      4 | 347x166     |     56.4 | 0 1                    | zone_edge               |
| `dress/cz-stone.png`                    | 1204x216               |     192 |      0 | 384x216     |     41.9 | 3 4 hoist well         | zone_conduit            |
| `mat-np-pools.png`                      | 384x96                 |      68 |      0 | 384x80      |     34.6 | 2 3 hoist              | zone_pools              |
| `mat-np-isle.png`                       | 512x96                 |      28 |      0 | 384x80      |     26.2 | 4 5 well               | zone_island_tiles       |
| `dress/cz-rootwall.png`                 | 160x216                |      48 |      0 | 145x216     |     24.6 | 3 4 hoist well         | zone_conduit            |
| `mat-np-drain.png`                      | 384x96                 |      40 |      0 | 384x81      |     24.2 | 3 4 hoist well         | kits_shade zone_conduit |
| `mat-np-causeway.png`                   | 1792x96                |     365 |      0 | 384x80      |     22.5 | 1 2 3 hoist            | kit_causeway            |
| `dress/is-joins.png`                    | 384x80                 |     289 |      0 | 384x80      |     22.4 | 4 5 well               | zone_island_stone       |
| `island-waterline.png`                  | 384x80                 |      32 |      0 | 372x48      |     21.5 | 4 5 well               | zone_island_stone       |
| `mat-np-dyke.png`                       | 1536x96                |     148 |      0 | 384x56      |     18.5 | 0 1 2                  | zone_edge               |
| `dress/cw-boathouse.png`                | 130x88                 |     145 |      0 | 130x88      |     13.4 | 2 3                    | zone_causeway_boathouse |
| `pool-canopy.png`                       | 1780x216               |      96 |      0 | 384x72      |     13.1 | 2 3 hoist              | zone_pools              |
| `kit-np-isle.png`                       | 128x176                |      28 |      0 | 128x160     |     12.3 | 4 5 well               | zone_island_tiles       |
| `sprites/props/doors/neak-pean-out.png` | 272x207                |     107 |      0 | 136x104 2:1 |     11.8 |                        | door                    |
| `kit-np-drain.png`                      | 128x176                |      40 |      0 | 128x161     |     11.5 | 3 4 hoist well         | kits_shade zone_conduit |
| `kit-np-causeway.png`                   | 128x176                |     248 |      0 | 128x160     |     11.2 | 1 2 3 hoist            | kit_causeway            |
| `dress/cw-arch-great.png`               | 191x96                 |     113 |      0 | 190x94      |     11.0 | 2 3                    | zone_causeway_arch      |
| `dress/gl-bank.png`                     | 264x52                 |     217 |      0 | 264x46      |     10.6 | 1 2                    | gallop_bank             |
| `fx/lake-floor-0.png`                   | 512x51                 |      64 |      0 | 384x37      |     10.1 | 0 1 2 3 4 hoist well   | small_bed               |
| `dress/cw-beam-span.png`                | 144x216                |       2 |      0 | 119x175     |      9.7 | 2 3                    | zone_causeway_light     |
| `dress/cw-arch-quay.png`                | 172x79                 |     108 |      0 | 172x79      |      9.4 | 2 3                    | zone_causeway_arch      |
| `kit-np-dyke.png`                       | 128x176                |     137 |      0 | 128x160     |      9.3 | 0 1 2                  | zone_edge               |
| `dress/ed-great-tree-{0..2}.png`        | 222x100 (x3)           |      34 |     12 | 200x99      |      9.2 | 0 1                    | zone_edge               |
| `dress/gl-kerb.png`                     | 280x34                 |     184 |      0 | 273x34      |      9.1 | 1 2                    | gallop_kerb             |
| `dress/cw-gate.png`                     | 145x115                |      40 |      0 | 145x115     |      9.0 | 2 3                    | zone_causeway_gate      |
| `fringe-np-causeway.png`                | 1792x21                |      35 |      0 | 384x21      |      5.9 | 1 2 3                  | kit_causeway            |
| `dress/cw-shore-tree.png`               | 167x74                 |     938 |      3 | 167x74      |      5.5 | 2 3                    | zone_causeway_tree      |
| `dress/cw-crane-{7..10}.png`            | 132x97 (x4)            |      94 |      0 | 114x97      |      4.7 | 2 3                    | zone_causeway_crane     |
| `dress/cw-weir.png`                     | 79x52                  |      66 |      0 | 79x52       |      4.6 | 2 3                    | zone_causeway_weir      |
| `dress/cz-pillar.png`                   | 38x151                 |      45 |      0 | 38x151      |      3.6 | 3 4 hoist well         | zone_conduit            |
| `dress/cz-heap.png`                     | 57x72                  |      36 |      0 | 57x72       |      3.6 | 3 4 hoist well         | zone_conduit            |
| `dress/cw-shadows.png`                  | 1132x92                |       2 |      0 | 384x72      |      3.4 | 2 3                    | zone_causeway_light     |
| `dress/cw-deep.png`                     | 1040x78                |    1384 |      0 | 384x72      |      3.2 | 2 3                    | zone_causeway_deep      |
| `dress/cw-pier-high.png`                | 50x72                  |     102 |      0 | 50x72       |      3.0 | 2 3                    | zone_causeway_gate      |
| `dress/cw-slope-left.png`               | 93x46                  |     704 |      0 | 93x46       |      3.0 | 2 3                    | zone_causeway_deep      |
| `edge-haze.png`                         | 768x216                |       1 |      0 | 384x33      |      2.9 | 0 1                    | zone_edge               |
| `dress/cw-slope-right.png`              | 95x45                  |     663 |      0 | 95x45       |      2.8 | 2 3                    | zone_causeway_deep      |
| `edge-mid.png`                          | 737x216                |      35 |     32 | 384x44      |      2.6 | 0 1                    | zone_edge               |
| `dress/cz-cover.png`                    | 66x44                  |      48 |      0 | 66x44       |      2.4 | 3 4 hoist well         | zone_conduit            |
| `edge-isle.png`                         | 416x216                |      29 |     58 | 88x65       |      2.4 | 0 1                    | zone_edge               |
| `dress/cw-poles.png`                    | 65x36                  |      20 |      0 | 65x36       |      2.2 | 2 3                    | zone_causeway_bamboo    |
| `edge-near.png`                         | 1160x216               |      24 |     23 | 113x94      |      2.1 | 0 1                    | zone_edge               |
| `glow-halo.png`                         | 54x42                  |       1 |      0 | 52x42       |      2.1 | 3 4 hoist well         |                         |
| `dress/ed-weir-{0,1,2,3,5,6,7}.png`     | 62x48 (x7)             |      30 |     15 | 61x32       |      2.0 | 0 1                    | zone_edge               |
| `dress/cw-sunk-lintel.png`              | 51x52                  |      34 |      0 | 51x52       |      1.9 | 2 3                    | zone_causeway_props     |
| `dress/cw-jars.png`                     | 53x37                  |      40 |      0 | 53x37       |      1.9 | 2 3                    | zone_causeway_props     |
| `dress/cw-heap.png`                     | 101x19                 |     346 |      0 | 101x19      |      1.9 | 2 3                    | zone_causeway_deep      |
| `dress/cw-lintel.png`                   | 58x36                  |      16 |      0 | 58x36       |      1.9 | 2 3                    | zone_causeway_props     |
| `dress/cz-bell.png`                     | 42x62                  |      48 |      0 | 42x62       |      1.8 | 3 4 hoist well         | zone_conduit            |
| `dress/cw-mound.png`                    | 88x24                  |     373 |      0 | 88x24       |      1.7 | 2 3                    | zone_causeway_deep      |
| `dress/cw-pier-low.png`                 | 33x57                  |      98 |      0 | 32x55       |      1.6 | 2 3                    | zone_causeway_gate      |
| `dress/cw-slope-low.png`                | 67x32                  |     474 |      0 | 67x32       |      1.5 | 2 3                    | zone_causeway_deep      |
| `dress/ed-pools-{0,1,3,4,5,6,7}.png`    | 196x78 (x7)            |      38 |     45 | 143x44      |      1.5 | 0 1                    | zone_edge               |
| `dress/cw-slope-foot.png`               | 68x32                  |     445 |      0 | 68x32       |      1.5 | 2 3                    | zone_causeway_deep      |
| `decks/cwWalk48High.png`                | 64x59                  |      76 |      0 | 56x59       |      1.3 | 2 3                    | zone_causeway_bamboo    |
| `dress/dugout-laden.png`                | 74x19                  |      12 |      0 | 74x19       |      1.2 | 0 1                    | dress_water             |
| `dress/cz-timbers.png`                  | 39x57                  |      20 |      0 | 37x57       |      1.2 | 3 4 hoist well         | zone_conduit            |
| `decks/cwWalk32High.png`                | 60x59                  |      77 |      0 | 47x59       |      1.1 | 2 3                    | zone_causeway_bamboo    |
| `dress/ed-spirit-house-{0..3}.png`      | 31x63 (x4)             |      11 |      0 | 31x63       |      1.1 | 0 1                    | zone_edge               |
| `dress/pool-way-corner.png`             | 12x80                  |      32 |      0 | 12x80       |      1.0 | 2 3                    | zone_pools              |
| `dress/np-sunk-lintel.png`              | 50x17                  |      20 |      0 | 50x17       |      1.0 | 1 3 hoist              | small_bed               |
| `dress/cw-lotus-{0..2}.png`             | 52x49 (x3)             |      14 |      0 | 37x45       |      0.9 | 2 3                    | zone_causeway_props     |
| `dress/cz-block-a.png`                  | 32x24                  |      48 |      0 | 32x24       |      0.9 | 3 4 hoist well         | zone_conduit            |
| `dress/cw-slab.png`                     | 38x23                  |      40 |      0 | 37x23       |      0.8 | 2 3                    | zone_causeway_gate      |
| `dress/np-sunk-drum-tipped.png`         | 23x30                  |      20 |      0 | 23x30       |      0.7 | 0 1                    | small_bed               |
| `dress/np-sunk-drum.png`                | 30x23                  |      20 |      0 | 30x23       |      0.7 | 0 3                    | small_bed               |
| `dress/cw-lamp-post.png`                | 24x47                  |      37 |      0 | 24x47       |      0.7 | 2 3                    | zone_causeway_props     |
| `dress/cw-turf-thick.png`               | 39x30                  |      35 |      0 | 39x30       |      0.7 | 2 3                    | zone_causeway_growth    |
| `dress/cz-roots-{40,64}.png`            | 36x57 (x2)             |      20 |     15 | 36x57       |      0.7 | 3 4 hoist well         | zone_conduit            |
| `dress/cz-block-b.png`                  | 26x26                  |      48 |      0 | 26x26       |      0.7 | 3 4 hoist well         | zone_conduit            |
| `dress/np-weed-c-{0..3}.png`            | 34x30 (x4)             |      14 |      0 | 33x30       |      0.7 | 2 4 5 well             | small_bed               |
| `dress/cw-turf-vines.png`               | 38x35                  |      39 |      0 | 38x35       |      0.6 | 2 3                    | zone_causeway_growth    |
| `dress/crate.png`                       | 22x24                  |      16 |      0 | 22x24       |      0.6 | 2 3                    | dress_water             |
| `fx/gallop-flood-back-{0..3}.png`       | 512x26 (x4)            |       2 |      0 | 384x17      |      0.6 | 1 2                    | gallop_lake water       |
| `dress/pl-fern-wide.png`                | 36x27                  |      16 |      0 | 36x27       |      0.6 | 3 4 hoist well         | zone_pools              |
| `dress/sunk-post.png`                   | 14x38                  |      16 |      0 | 14x38       |      0.5 | 2 3                    | dress_water             |
| `dress/cw-turf-right.png`               | 38x30                  |      38 |      0 | 38x30       |      0.5 | 2 3                    | zone_causeway_growth    |
| `dress/cw-turf-left.png`                | 38x29                  |      35 |      0 | 38x29       |      0.5 | 2 3                    | zone_causeway_growth    |
| `sprites/lake/np-breakables.png`        | 48x30 frames in 384x30 |     178 |      0 | 20x22       |      0.5 | 0 2 3 4 hoist well     | small_breakables        |
| `dress/np-sunk-jar.png`                 | 26x18                  |      20 |      0 | 26x18       |      0.5 | 0 3                    | small_bed               |
| `fx/lake-floor-light-{0..7}.png`        | 512x51 (x8)            |       3 |    197 | 384x29      |      0.5 | 0 1 2 3 4 hoist well   | small_bed               |
| `dress/cw-arch-light-{0..6}.png`        | 191x54 (x7)            |       1 |    279 | 187x33      |      0.4 | 2 3                    | zone_causeway_arch      |
| `dress/np-sunk-blocks.png`              | 30x17                  |      20 |      0 | 30x17       |      0.4 | 1 2 3                  | small_bed               |
| `dress/pool-way-blocks.png`             | 29x17                  |      16 |      0 | 29x17       |      0.4 | 2 3                    | zone_pools              |
| `dress/pl-lily-bloom.png`               | 29x17                  |      12 |      0 | 29x17       |      0.4 | 3 4 hoist well         | zone_pools              |
| `dress/ed-crate.png`                    | 19x18                  |      12 |      0 | 19x18       |      0.4 | 0 2 3 4                | zone_edge               |
| `dress/is-edge-left.png`                | 4x80                   |      49 |      0 | 4x80        |      0.4 | 4 5 well               | zone_island_stone       |
| `decks/cwFerry32.png`                   | 33x18                  |      27 |      0 | 33x18       |      0.3 | 2 3                    | zone_causeway_props     |
| `dress/cw-quay-light-{0,1,2,5,6,7}.png` | 172x38 (x6)            |       1 |    180 | 159x17      |      0.3 | 2 3                    | zone_causeway_arch      |
| `dress/reeds-mid-{0..2}.png`            | 22x30 (x3)             |      16 |      0 | 21x30       |      0.3 | 1 2 3                  | dress_water             |
| `dress/cz-torch-1.png`                  | 16x30                  |      36 |      0 | 16x23       |      0.3 | 3 4 hoist well         | small_conduit           |
| `dress/cz-torch-face-1.png`             | 16x27                  |      36 |      0 | 16x23       |      0.3 | 3 4 hoist well         | small_conduit           |
| `dress/is-edge-right.png`               | 4x80                   |      62 |      0 | 4x64        |      0.3 | 4 5 well               | zone_island_stone       |
| `dress/cw-offering-{0..6}.png`          | 28x11 (x7)             |      19 |      0 | 28x11       |      0.3 | 2 3                    | zone_causeway_props     |
| `dress/pl-moss-long.png`                | 24x11                  |       7 |      0 | 24x11       |      0.3 | 3 4 hoist well         | zone_pools              |
| `dress/np-stems-low-{0..3}.png`         | 20x22 (x4)             |      14 |      0 | 19x22       |      0.3 | 0 1 2                  | small_bed               |
| `dress/pl-fern.png`                     | 19x17                  |      10 |      0 | 19x17       |      0.2 | 3 4 hoist well         | zone_pools              |
| `fx/air-smoke-{0..7}.png`               | 11x56 (x8)             |       8 |      8 | 9x40        |      0.2 | 0 4 hoist well         | small_yard              |
| `fx/air-caustarch-{0..7}.png`           | 64x14 (x8)             |       1 |     25 | 59x14       |      0.2 | 0 3 hoist              | air                     |
| `dress/np-weed-b-{0..3}.png`            | 23x22 (x4)             |      14 |      0 | 23x22       |      0.2 | 0 1 3 5 hoist well     | small_bed               |
| `dress/np-weed-a-{0..3}.png`            | 25x14 (x4)             |      14 |      0 | 24x14       |      0.2 | 0 2 3 hoist            | small_bed               |
| `dress/mooring-post.png`                | 7x28                   |      16 |      0 | 7x28        |      0.2 | 2 3                    | dress_water             |
| `dress/pl-moss.png`                     | 21x9                   |       8 |      0 | 21x9        |      0.2 | 3 4 hoist well         | zone_pools              |
| `dress/cz-lamp-1.png`                   | 17x18                  |      14 |      0 | 16x15       |      0.2 | 3 4 hoist well         | small_conduit           |
| `dress/ed-spray-{0..7}.png`             | 70x30 (x8)             |      10 |     39 | 62x11       |      0.2 | 0 1                    | zone_edge               |
| `sprites/lake/np-raft-lamp.png`         | 26x40 frames in 208x40 |      81 |      0 | 12x18       |      0.2 | 0 1 2 3 4 5 hoist well | gallop_small            |
| `dress/ed-lamp-hung.png`                | 12x20                  |      27 |      1 | 12x20       |      0.2 | 0 1                    | zone_edge               |
| `dress/cw-boat-lamp-{0,1,2,5,6,7}.png`  | 8x17 (x6)              |      22 |      0 | 8x17        |      0.1 | 2 3                    | small_lamps             |
| `fx/air-ring-{0..3}.png`                | 29x5 (x4)              |       2 |     12 | 24x5        |      0.0 | 0 2 3 4 5 well         | air water water_rings   |
| `fx/air-leaf-lying.png`                 | 5x4                    |       5 |      0 | 5x4         |      0.0 | 0 3                    | air small_critters      |
| `fx/air-leaf-{0..2}.png`                | 5x5 (x3)               |       5 |      0 | 4x5         |      0.0 | 0 3 5 hoist well       | air small_critters      |
| `fx/air-twinkle-l-{0..2}.png`           | 11x1 (x3)              |       1 |      1 | 11x1        |      0.0 | 1 2                    | air                     |
| `fx/air-petal-lying.png`                | 4x3                    |       4 |      0 | 4x3         |      0.0 | 3 4                    | air small_critters      |
| `fx/air-petal-{0..2}.png`               | 4x4 (x3)               |       4 |      0 | 4x3         |      0.0 | 3 4 hoist              | air small_critters      |
| `fx/air-star-{0..3}.png`                | 5x5 (x4)               |       2 |      2 | 5x5         |      0.0 | 3 5 hoist well         | air                     |
| `fx/air-twinkle-m-{0..2}.png`           | 6x1 (x3)               |       1 |      2 | 6x1         |      0.0 | 1 2                    | air                     |
| `fx/air-twinkle-s-{0..2}.png`           | 3x1 (x3)               |       1 |      3 | 3x1         |      0.0 | 1 2                    | air                     |
| `fx/air-mote.png`                       | 1x1                    |       1 |      1 | 1x1         |      0.0 | 0 3 4 5 well           | air                     |

## Ride: the hoist (leaving the Four Pools)

| picture                              | size         | colours | crumbs | stands  | % screen | zones   | cutter (np_*.py)  |
| ------------------------------------ | ------------ | ------: | -----: | ------- | -------: | ------- | ----------------- |
| `ride/np-hoist-shaft.png`            | 660x648      |     128 |      0 | 384x216 |    100.0 | hoist   | rides rides_hoist |
| `ride/np-cradle-jade-0-{0..2}.png`   | 111x150 (x3) |     137 |      0 | 111x150 |      6.1 | hoist   | rides             |
| `ride/np-cradle-jade-1-{0..2}.png`   | 111x150 (x3) |     138 |      0 | 111x150 |      6.1 | hoist   | rides             |
| `ride/np-cradle-jade-2-{0..3}.png`   | 111x150 (x4) |     138 |      0 | 111x150 |      6.1 | 4 hoist | rides             |
| `ride/np-cradle-{0..3}.png`          | 111x150 (x4) |      36 |      0 | 111x150 |      6.1 | 3 hoist | rides             |
| `ride/np-hoist-side-l.png`           | 24x314       |      28 |      0 | 23x216  |      4.2 | hoist   | rides             |
| `ride/np-hoist-bloom.png`            | 120x40       |       1 |     14 | 115x40  |      3.9 | hoist   | rides             |
| `ride/np-hoist-side-r.png`           | 24x235       |      28 |      0 | 24x216  |      3.5 | hoist   | rides             |
| `ride/np-torchlight-over-{0..3}.png` | 88x88 (x4)   |       1 |    112 | 65x65   |      3.5 | hoist   | rides             |
| `ride/np-hoist-bed-{0..3}.png`       | 104x28 (x4)  |     175 |      0 | 101x28  |      3.4 | hoist   | rides             |
| `ride/np-sack.png`                   | 20x153       |      31 |      0 | 20x153  |      1.1 | hoist   | rides             |
| `ride/np-spill-{0..3}.png`           | 26x82 (x4)   |      11 |     40 | 25x78   |      0.5 | hoist   | rides             |
| `ride/np-drip-{0..3}.png`            | 14x30 (x4)   |       7 |     16 | 13x30   |      0.1 | hoist   | rides             |
| `ride/np-hoist-grit-{0..3}.png`      | 150x120 (x4) |       4 |     93 | 133x88  |      0.1 | hoist   | rides             |
| `ride/np-rope.png`                   | 5x9          |      14 |      0 | 5x9     |      0.1 | 4 hoist | rides             |

## Ride: the well (leaving the Conduit)

| picture                          | size          | colours | crumbs | stands  | % screen | zones  | cutter (np_*.py) |
| -------------------------------- | ------------- | ------: | -----: | ------- | -------: | ------ | ---------------- |
| `ride/np-well-shaft.png`         | 384x860       |      96 |      0 | 384x216 |    100.0 | well   | rides            |
| `ride/np-well-throat.png`        | 384x340       |      96 |      2 | 384x216 |     44.4 | well   | rides            |
| `ride/np-tide-{0..3}.png`        | 384x80 (x4)   |      93 |     24 | 384x79  |     34.9 | well   | rides            |
| `ride/np-well-drum.png`          | 168x93        |      96 |      0 | 167x91  |     16.4 | well   | rides rides_drum |
| `ride/np-well-sinks-{0..4}.png`  | 160x80 (x5)   |     197 |    135 | 160x80  |     12.4 | well   | zone_island_well |
| `ride/np-overflow-{0..12}.png`   | 184x124 (x13) |     129 |    233 | 173x94  |     11.3 | well   | rides            |
| `ride/np-column-{0..3}.png`      | 108x80 (x4)   |      79 |      8 | 108x79  |      9.8 | well   | rides            |
| `ride/np-well-curb.png`          | 128x80        |      69 |      0 | 128x80  |      7.3 | 5 well | zone_island_well |
| `ride/np-well-side-r.png`        | 24x602        |      28 |      0 | 24x216  |      4.8 | well   | rides            |
| `ride/np-well-side-l.png`        | 24x602        |      28 |      0 | 24x216  |      4.7 | well   | rides            |
| `ride/np-well-face.png`          | 128x32        |      67 |      0 | 128x32  |      4.6 | well   | zone_island_well |
| `ride/np-raft-beam-2-{0..3}.png` | 106x63 (x4)   |      59 |      0 | 106x63  |      4.0 | well   | rides            |
| `ride/np-raft-deep-{0..3}.png`   | 106x63 (x4)   |     167 |      0 | 106x63  |      4.0 | well   | rides            |
| `ride/np-raft-noon-0-{0..3}.png` | 106x63 (x4)   |      59 |      0 | 106x63  |      4.0 | well   | rides            |
| `ride/np-raft-noon-1-{0..3}.png` | 106x63 (x4)   |      59 |      0 | 106x63  |      4.0 | well   | rides            |
| `ride/np-raft-noon-2-{0..3}.png` | 106x63 (x4)   |      59 |      0 | 106x63  |      4.0 | 5 well | rides            |
| `ride/np-raft-{0..3}.png`        | 106x63 (x4)   |      59 |      0 | 106x63  |      4.0 | well   | rides            |
| `ride/np-raft-beam-0-{0..1}.png` | 106x63 (x2)   |      59 |      0 | 106x63  |      4.0 | well   | rides            |
| `ride/np-raft-beam-1-{0..1}.png` | 106x63 (x2)   |      59 |      0 | 106x63  |      4.0 | well   | rides            |
| `ride/np-raft-moored.png`        | 106x63        |      55 |      0 | 106x63  |      4.0 | 4 well | rides            |
| `ride/np-sluice-glow.png`        | 72x72         |       1 |     33 | 65x65   |      3.5 | well   | rides            |
| `ride/np-sluice-{1..3}.png`      | 37x43 (x3)    |      45 |      0 | 37x43   |      1.8 | well   | rides            |
| `ride/np-raft-wet.png`           | 108x20        |      33 |      0 | 100x17  |      1.8 | well   | rides            |
| `ride/np-pour-{0..3}.png`        | 10x336 (x4)   |       7 |     84 | 8x216   |      1.1 | well   | rides            |
| `ride/np-gush-in-{0..4}.png`     | 76x34 (x5)    |      20 |     35 | 73x27   |      0.8 | well   | rides            |
| `ride/np-gush-{0..3}.png`        | 76x34 (x4)    |      20 |     51 | 73x27   |      0.8 | well   | rides            |
| `ride/np-surge-{0..3}.png`       | 44x24 (x4)    |      10 |      9 | 34x13   |      0.3 | well   | rides            |
| `ride/np-spatter-{0..3}.png`     | 26x12 (x4)    |      10 |     16 | 18x11   |      0.1 | well   | rides            |
| `ride/np-hiss-{0..5}.png`        | 22x58 (x6)    |       2 |     27 | 4x42    |      0.0 | well   | rides            |

## Both rides

| picture                    | size      | colours | crumbs | stands  | % screen | zones          | cutter (np_*.py)  |
| -------------------------- | --------- | ------: | -----: | ------- | -------: | -------------- | ----------------- |
| `ride/np-well-foot.png`    | 171x193   |     177 |      0 | 171x193 |     37.9 | 3 4 hoist well | rides             |
| `ride/np-well-lap.png`     | 384x23    |      48 |      0 | 379x21  |      6.6 | 3 4 hoist well | rides             |
| `ride/np-well-basin.png`   | 112x48    |     106 |      0 | 112x48  |      6.5 | 3 4 hoist well | rides             |
| `ride/np-hoist-mouth.png`  | 388x25    |      31 |      0 | 382x25  |      3.7 | 3 4 hoist well | rides rides_hoist |
| `ride/np-well-sluice.png`  | 37x43     |      30 |      0 | 37x43   |      1.8 | 3 4 hoist well | rides             |
| `ride/np-flame-{0..3}.png` | 5x11 (x4) |       4 |      0 | 5x10    |      0.0 | hoist well     | rides             |

## The boss, Sovanmacha

| picture                       | size                        | colours | crumbs | stands | % screen | zones | cutter (np_*.py)      |
| ----------------------------- | --------------------------- | ------: | -----: | ------ | -------: | ----- | --------------------- |
| `sprites/fx/maidenSwell.png`  | 128x116 frames in 512x116   |       6 |      0 | 56x58  |      2.3 |       | water_maiden          |
| `sprites/enemies/maiden.png`  | 212x250 frames in 2756x3000 |      36 |     77 | 42x92  |      1.5 |       | maiden                |
| `sprites/fx/isleBreach.png`   | 104x80 frames in 832x80     |      32 |      0 | 37x33  |      1.1 |       | zone_island_breach    |
| `sprites/fx/maidenSmack.png`  | 188x76 frames in 1128x76    |       5 |      0 | 79x27  |      0.9 |       | water_maiden          |
| `sprites/fx/maidenWave.png`   | 152x48 frames in 912x48     |       5 |      0 | 66x22  |      0.5 |       | water_maiden          |
| `sprites/fx/maidenColumn.png` | 92x136 frames in 1104x136   |       6 |      0 | 25x42  |      0.5 |       | water_maiden          |
| `decks/npPoolSlab28.png`      | 28x16                       |      45 |      0 | 28x16  |      0.5 |       | zone_island_pedestals |
| `sprites/fx/maidenTurn.png`   | 90x93 frames in 270x93      |      24 |      0 | 22x35  |      0.4 |       | maiden_deep           |
| `sprites/fx/isleDeep.png`     | 82x66 frames in 328x66      |      24 |      0 | 39x32  |      0.3 |       | maiden_deep           |
| `sprites/fx/maidenBurst.png`  | 62x36 frames in 248x36      |       7 |     20 | 28x16  |      0.2 |       | water_maiden          |
| `sprites/fx/maidenBall.png`   | 60x36 frames in 240x36      |       7 |     17 | 26x13  |      0.2 |       | water_maiden          |
| `sprites/fx/maidenJet.png`    | 86x42 frames in 516x42      |       5 |     11 | 38x10  |      0.1 |       | water_maiden          |
| `sprites/fx/maidenVeil.png`   | 52x56 frames in 260x56      |      11 |     12 | 16x18  |      0.1 |       | water_maiden          |
| `sprites/fx/maidenCarp.png`   | 44x34 frames in 132x34      |      21 |      0 | 18x9   |      0.1 |       | maiden_carp           |
| `sprites/fx/maidenPuddle.png` | 54x13 frames in 54x13       |       7 |      3 | 26x6   |      0.1 |       | water_maiden          |
| `sprites/fx/maidenPlop.png`   | 36x28 frames in 180x28      |      11 |     11 | 15x11  |      0.1 |       | water_maiden          |
| `sprites/fx/maidenTell.png`   | 72x48 frames in 360x48      |       6 |      0 | 23x5   |      0.1 |       | water_maiden          |
| `sprites/fx/maidenGather.png` | 36x38 frames in 180x38      |       7 |      6 | 16x18  |      0.1 |       | water_maiden          |
| `sprites/fx/maidenRing.png`   | 36x14 frames in 108x14      |      11 |      2 | 16x5   |      0.1 |       | water_maiden          |
| `sprites/fx/maidenShed.png`   | 28x44 frames in 84x44       |      11 |     15 | 10x10  |      0.1 |       | water_maiden          |
| `sprites/fx/maidenFoam.png`   | 94x14 frames in 752x14      |       7 |     12 | 36x3   |      0.0 |       | water_maiden          |

## The raiders (their sheets may not grow)

| picture                                   | size                        | colours | crumbs | stands     | % screen | zones              | cutter (np_*.py) |
| ----------------------------------------- | --------------------------- | ------: | -----: | ---------- | -------: | ------------------ | ---------------- |
| `sprites/boats/np-buffalo-raft-break.png` | 200x106                     |      96 |      2 | 100x36 2:1 |      2.9 | 1                  | gallop_rafts     |
| `sprites/boats/np-buffalo-raft-wreck.png` | 218x106                     |      96 |      2 | 108x40 2:1 |      2.8 | 1                  | gallop_rafts     |
| `sprites/boats/np-buffalo-raft.png`       | 180x106                     |      96 |      0 | 90x36 2:1  |      2.7 | 1                  | gallop_rafts     |
| `sprites/boats/np-log-raft-wreck.png`     | 220x106                     |      96 |      2 | 110x44 2:1 |      2.3 | 1                  | gallop_rafts     |
| `sprites/boats/np-log-raft-break.png`     | 198x106                     |      96 |      1 | 98x38 2:1  |      2.3 | 1                  | gallop_rafts     |
| `sprites/boats/np-log-raft.png`           | 182x106                     |      96 |      0 | 90x38 2:1  |      2.2 | 1                  | gallop_rafts     |
| `sprites/enemies/oarsman.png`             | 160x96 frames in 1440x672   |      16 |      0 | 23x42      |      0.7 | 1 hoist            |                  |
| `sprites/enemies/boarders.png`            | 160x96 frames in 1120x384   |      32 |      0 | 31x26      |      0.4 | hoist              | boarders         |
| `sprites/enemies/poler.png`               | 176x128 frames in 1760x896  |      16 |      0 | 22x31      |      0.4 | 0 1 2 3 4          |                  |
| `sprites/enemies/prow.png`                | 160x118 frames in 1600x5074 |      30 |    211 | 29x31      |      0.4 | 4                  | prow             |
| `sprites/enemies/diver.png`               | 160x96 frames in 1440x576   |      16 |      0 | 25x28      |      0.4 | 0 2 3 hoist        |                  |
| `sprites/fx/npReed.png`                   | 40x28 frames in 640x28      |      23 |     56 | 17x7       |      0.0 | 0 2 3 4 hoist well | crew_reed        |
| `sprites/fx/npKnife.png`                  | 26x26 frames in 208x26      |      12 |      0 | 3x12       |      0.0 |                    | crew_knife       |

## The small animals and the horse

| picture                                  | size                       | colours | crumbs | stands | % screen | zones                  | cutter (np_*.py)         |
| ---------------------------------------- | -------------------------- | ------: | -----: | ------ | -------: | ---------------------- | ------------------------ |
| `sprites/lake/np-buffalo.png`            | 138x84 frames in 552x84    |     508 |      0 | 64x34  |      1.4 | 1                      | gallop_buffalo           |
| `sprites/lake/np-horse.png`              | 148x116 frames in 1184x116 |      16 |      0 | 56x48  |      1.4 | 1                      | gallop_horse             |
| `sprites/lake/np-horse-poses.png`        | 148x140 frames in 1924x140 |      16 |      0 | 48x46  |      1.3 | 1                      | gallop_horse             |
| `sprites/lake/np-buffalo-turn.png`       | 138x84 frames in 552x84    |     581 |      0 | 55x40  |      1.3 | 1                      | gallop_buffalo           |
| `dress/ed-buffalo-{0..1}.png`            | 56x19 (x2)                 |      13 |      0 | 56x19  |      0.9 | 0 1                    | zone_edge                |
| `sprites/lake/np-horse-mirror.png`       | 148x58 frames in 1184x58   |      15 |      4 | 58x27  |      0.7 | 1                      | gallop_extra             |
| `sprites/lake/np-gold.png`               | 108x56 frames in 432x56    |    3380 |      0 | 46x20  |      0.7 | 1                      | gallop_swimmers          |
| `sprites/lake/np-horse-poses-mirror.png` | 148x76 frames in 1924x76   |      15 |      4 | 47x25  |      0.6 | 1                      | gallop_extra             |
| `dress/egret-bolting-{0..11}.png`        | 34x34 (x12)                |      10 |      0 | 24x31  |      0.4 | 0 1 2 3                | air_birds                |
| `dress/egret-flight-{0..7}.png`          | 34x34 (x8)                 |      10 |      0 | 24x31  |      0.4 | 0 2 3 4                | air_birds                |
| `ride/np-carp-back-{0..6}.png`           | 64x46 (x7)                 |      19 |      8 | 26x23  |      0.3 | well                   | rides                    |
| `ride/np-carp-{0..6}.png`                | 64x46 (x7)                 |      19 |      8 | 26x23  |      0.3 | well                   | rides                    |
| `dress/cz-turtle.png`                    | 22x16                      |      24 |      0 | 22x16  |      0.3 | 3 4 hoist well         | zone_conduit             |
| `sprites/lake/np-egrets.png`             | 68x60 frames in 408x60     |      65 |      0 | 32x20  |      0.2 | 1                      | small_egrets             |
| `dress/cw-silver-{0..3}.png`             | 48x12 (x4)                 |       8 |      0 | 44x8   |      0.2 | 2                      | zone_causeway_water_life |
| `dress/pool-squirrel.png`                | 21x16                      |      13 |      0 | 21x16  |      0.2 | 3 hoist                | zone_pools               |
| `sprites/lake/np-horse-far.png`          | 54x44 frames in 432x44     |      12 |      0 | 21x18  |      0.2 | 1                      | gallop_horse             |
| `dress/egret-tell-{0..2}.png`            | 22x29 (x3)                 |       9 |      0 | 18x26  |      0.2 | 0 1 2 3 4 5 hoist well | air_birds                |
| `fx/air-egret-mid-land-{0..1}.png`       | 26x26 (x2)                 |      10 |      1 | 17x21  |      0.2 | 0 2                    | air_birds                |
| `fx/air-egret-mid-{0..7}.png`            | 26x26 (x8)                 |      10 |      2 | 17x21  |      0.2 | 0 2 5                  | air_birds                |
| `fx/air-egret-mid-bank.png`              | 26x26                      |       9 |      0 | 24x15  |      0.2 | 0 2                    | air_birds                |
| `fx/air-egret-mid-glide.png`             | 26x26                      |       9 |      0 | 24x12  |      0.1 | 0 2                    | air_birds                |
| `fx/air-carp-{0..3}.png`                 | 21x12 (x4)                 |       9 |      0 | 21x10  |      0.1 | 0                      | air                      |
| `dress/cw-carp-{0..3}.png`               | 20x11 (x4)                 |      14 |      0 | 20x11  |      0.1 | 2                      | zone_causeway_water_life |
| `dress/pool-fish-brown-{0..3}.png`       | 20x11 (x4)                 |      10 |      0 | 20x11  |      0.1 | 3 hoist                | zone_pools               |
| `dress/pool-fish-gold-{0..3}.png`        | 20x11 (x4)                 |      10 |      0 | 20x11  |      0.1 | 3 hoist                | zone_pools               |
| `dress/frog-leap-{0..1}.png`             | 16x14 (x2)                 |      10 |      0 | 16x14  |      0.1 | 0 1 2 3 4              | dress_water              |
| `dress/cw-kingfisher-{0..4}.png`         | 16x15 (x5)                 |      14 |      0 | 13x14  |      0.1 | 2 3                    | small_yard               |
| `dress/cz-frog-{0..1}.png`               | 13x11 (x2)                 |      24 |      0 | 13x11  |      0.1 | 3 4 hoist well         | zone_conduit             |
| `sprites/lake/np-leap-fish.png`          | 60x56 frames in 420x56     |      59 |      6 | 18x14  |      0.1 | 1                      | small_fish               |
| `fx/air-egret-far-{0..7}.png`            | 18x18 (x8)                 |      11 |      2 | 12x16  |      0.1 | 2 5 well               | air_birds                |
| `dress/frog-{0..1}.png`                  | 11x10 (x2)                 |      11 |      0 | 11x10  |      0.1 | 0 1 2 3 4 5 hoist well | dress_water              |
| `dress/hen-{0..4}.png`                   | 13x13 (x5)                 |      12 |      1 | 13x13  |      0.1 | 0 1                    | small_yard               |
| `fx/air-egret-mid-stand-{0..3}.png`      | 26x26 (x4)                 |      10 |      0 | 15x14  |      0.1 | 0 2 5 well             | air_birds                |
| `sprites/lake/np-egrets-far.png`         | 42x38 frames in 252x38     |      71 |      1 | 18x11  |      0.1 | 1                      | small_egrets             |
| `fx/air-leap-level.png`                  | 18x8                       |      10 |      0 | 18x8   |      0.1 | 0 2 3                  | air small_critters       |
| `fx/air-darkfish-{0..3}.png`             | 18x7 (x4)                  |       7 |      0 | 18x5   |      0.1 | 5 well                 | air                      |
| `fx/air-leap-up.png`                     | 14x11                      |      10 |      0 | 14x11  |      0.1 | 0 2 3                  | air small_critters       |
| `fx/air-leap-down.png`                   | 14x11                      |      10 |      0 | 14x11  |      0.1 | 0 2 3                  | air small_critters       |
| `fx/air-carp-small-{0..3}.png`           | 14x9 (x4)                  |       8 |      0 | 14x7   |      0.1 | 0 4 well               | air                      |
| `dress/ed-egret-far-{0..7}.png`          | 18x16 (x8)                 |      10 |      0 | 8x10   |      0.1 | 0 1                    | zone_edge                |
| `fx/air-egret-far-glide.png`             | 18x18                      |       7 |      0 | 16x8   |      0.1 | 2 5 well               | air_birds                |
| `dress/swallows-{0..3}.png`              | 8x8 (x4)                   |      10 |      0 | 8x8    |      0.0 | 0 2 3 4                | air_birds                |
| `dress/ed-butterfly-{0..1}.png`          | 8x6 (x2)                   |       6 |      0 | 8x6    |      0.0 | 0                      | zone_edge                |
| `fx/air-butterfly-gold-{0..2}.png`       | 8x7 (x3)                   |       6 |      0 | 8x6    |      0.0 | 0 3 well               | air small_critters       |
| `fx/air-butterfly-white-{0..2}.png`      | 5x7 (x3)                   |       6 |      0 | 5x7    |      0.0 | well                   | air small_critters       |
| `fx/air-fry-{0..3}.png`                  | 10x5 (x4)                  |       3 |      0 | 10x3   |      0.0 | 0 3 4 5 hoist well     | air                      |
| `fx/air-dragonfly-blue-{0..2}.png`       | 11x6 (x3)                  |       8 |      2 | 11x6   |      0.0 | 0 4 5 well             | air small_critters       |
| `fx/air-star-gold-{0..3}.png`            | 5x5 (x4)                   |       2 |      2 | 5x5    |      0.0 | 5                      | air                      |

## Water and weather strips (the water artist's: leave)

| picture                             | size                     | colours | crumbs | stands  | % screen | zones                  | cutter (np_*.py)     |
| ----------------------------------- | ------------------------ | ------: | -----: | ------- | -------: | ---------------------- | -------------------- |
| `fx/clear-depth-0.png`              | 384x104                  |     104 |      0 | 384x104 |     47.5 | 2 3                    | water water_front    |
| `fx/clear-shore-0.png`              | 384x104                  |     104 |      0 | 384x104 |     47.5 |                        | water water_front    |
| `fx/conduit-clear-depth-0.png`      | 384x104                  |      83 |      0 | 384x104 |     47.5 | 4 hoist well           | water water_front    |
| `fx/conduit-clear-shore-0.png`      | 384x104                  |      83 |      0 | 384x104 |     47.5 | 3 4 hoist well         | water water_front    |
| `fx/edge-clear-depth-0.png`         | 384x104                  |     103 |      0 | 384x104 |     47.5 | 0                      | water water_front    |
| `fx/edge-clear-shore-0.png`         | 384x104                  |     103 |      0 | 384x104 |     47.5 | 0 1                    | water water_front    |
| `fx/gallop-clear-depth-0.png`       | 384x104                  |     101 |      0 | 384x104 |     47.5 |                        | water water_front    |
| `fx/gallop-clear-shore-0.png`       | 384x104                  |     101 |      0 | 384x104 |     47.5 | 1 2                    | water water_front    |
| `fx/island-clear-depth-0.png`       | 384x104                  |     110 |      0 | 384x104 |     47.5 | 4 5 well               | water water_front    |
| `fx/island-clear-shore-0.png`       | 384x104                  |     110 |      0 | 384x104 |     47.5 |                        | water water_front    |
| `fx/pools-clear-depth-0.png`        | 384x104                  |     107 |      0 | 384x104 |     47.5 | 3 hoist                | water water_front    |
| `fx/pools-clear-shore-0.png`        | 384x104                  |     107 |      0 | 384x104 |     47.5 | 3 hoist                | water water_front    |
| `fx/well-clear-depth-0.png`         | 384x104                  |      75 |      0 | 384x104 |     47.5 | 4 well                 | water water_front    |
| `fx/well-clear-shore-0.png`         | 384x104                  |      75 |      0 | 384x104 |     47.5 |                        | water water_front    |
| `fx/conduit-flood-{0..3}.png`       | 384x104 (x4)             |     193 |      0 | 384x95  |     42.8 | 3 4 hoist well         | water water_front    |
| `fx/edge-flood-{0..3}.png`          | 384x104 (x4)             |     253 |      0 | 384x95  |     42.8 | 0 1                    | water water_front    |
| `fx/flood-{0..3}.png`               | 384x104 (x4)             |     251 |      0 | 384x95  |     42.8 | 0 1 2 3 4 5            | water water_front    |
| `fx/gallop-flood-{0..3}.png`        | 384x104 (x4)             |     238 |      0 | 384x95  |     42.8 | 1 2                    | water water_front    |
| `fx/island-flood-{0..3}.png`        | 384x104 (x4)             |     262 |      0 | 384x95  |     42.8 | 4 5 well               | water water_front    |
| `fx/pools-flood-{0..3}.png`         | 384x104 (x4)             |     245 |      0 | 384x95  |     42.8 | 3 hoist                | water water_front    |
| `fx/well-flood-{0..3}.png`          | 384x104 (x4)             |     183 |      0 | 384x95  |     42.8 | 4 well                 | water water_front    |
| `fx/flood-near-{0..3}.png`          | 512x40 (x4)              |       1 |     40 | 384x33  |     11.5 | 2 3 4 5 well           | water                |
| `fx/conduit-flood-back-{0..3}.png`  | 384x26 (x4)              |     198 |      0 | 384x24  |      8.4 | 3 4 hoist well         | water water_front    |
| `fx/edge-flood-back-{0..3}.png`     | 384x26 (x4)              |     236 |      0 | 384x24  |      8.4 | 0 1                    | water water_front    |
| `fx/flood-back-{0..3}.png`          | 384x26 (x4)              |     244 |      0 | 384x24  |      8.4 | 2 3                    | water water_front    |
| `fx/island-flood-back-{0..3}.png`   | 384x26 (x4)              |     212 |      0 | 384x24  |      8.4 | 4 5 well               | water water_front    |
| `fx/pools-flood-back-{0..3}.png`    | 384x26 (x4)              |     253 |      0 | 384x24  |      8.4 | 3 hoist                | water water_front    |
| `fx/well-flood-back-{0..3}.png`     | 384x26 (x4)              |     198 |      0 | 384x24  |      8.4 |                        | water water_front    |
| `fx/flood-mirror.png`               | 512x15                   |       1 |      0 | 384x15  |      6.6 | 0 1 2 3 4 5 hoist well | water                |
| `fx/flood-wet.png`                  | 512x10                   |       1 |      0 | 384x6   |      1.4 | 0 1 2 3 4 5 hoist well | water                |
| `fx/clear-meets-{0..3}.png`         | 384x16 (x4)              |       8 |      0 | 384x6   |      1.2 | 2 3                    | water water_front    |
| `fx/conduit-clear-meets-{0..3}.png` | 384x16 (x4)              |       8 |      0 | 384x6   |      1.2 | 3 4 hoist well         | water water_front    |
| `fx/edge-clear-meets-{0..3}.png`    | 384x16 (x4)              |       8 |      0 | 384x6   |      1.2 | 0 1                    | water water_front    |
| `fx/gallop-clear-meets-{0..3}.png`  | 384x16 (x4)              |       8 |      0 | 384x6   |      1.2 | 1 2                    | water water_front    |
| `fx/island-clear-meets-{0..3}.png`  | 384x16 (x4)              |       8 |      0 | 384x6   |      1.2 | 4 5 well               | water water_front    |
| `fx/pools-clear-meets-{0..3}.png`   | 384x16 (x4)              |       8 |      0 | 384x6   |      1.2 | 3 hoist                | water water_front    |
| `fx/well-clear-meets-{0..3}.png`    | 384x16 (x4)              |       8 |      0 | 384x6   |      1.2 | 4 well                 | water water_front    |
| `dress/cw-cascade-{0..7}.png`       | 128x50 (x8)              |      30 |    114 | 84x39   |      1.0 | 2                      | water water_causeway |
| `dress/pool-burst-{0..3}.png`       | 72x34 (x4)               |      11 |     29 | 61x23   |      1.0 | 3                      | water_pools          |
| `fx/rush-{0..3}.png`                | 256x22 (x4)              |       5 |     49 | 256x14  |      0.9 |                        | water                |
| `fx/splash-l-{0..4}.png`            | 62x38 (x5)               |       7 |     24 | 54x34   |      0.8 |                        | water                |
| `fx/caustics-{0..7}.png`            | 256x64 (x8)              |       2 |     61 | 256x22  |      0.7 | 0 1 2 3 4 5 hoist well | water                |
| `sprites/lake/np-great-spray.png`   | 92x78 frames in 736x78   |      11 |      4 | 42x31   |      0.7 | 1                      | water_raft           |
| `sprites/lake/np-stern-foam.png`    | 332x36 frames in 1660x36 |      11 |      0 | 157x14  |      0.7 | 1                      | water_raft           |
| `dress/pool-trickle-{0..7}.png`     | 30x34 (x8)               |      22 |     20 | 28x31   |      0.5 | 3                      | water_pools          |
| `fx/caustics-bed-{0..7}.png`        | 256x6 (x8)               |       3 |     58 | 256x6   |      0.4 | 0 2 3 4 5 hoist well   | water                |
| `fx/flood-surge-{0..3}.png`         | 150x24 (x4)              |       5 |     18 | 127x12  |      0.4 |                        | water                |
| `dress/is-wake-{0..5}.png`          | 84x11 (x6)               |       7 |     20 | 84x11   |      0.3 | 5                      | water water_small    |
| `sprites/lake/np-spray-fan.png`     | 88x50 frames in 528x50   |      11 |     14 | 41x18   |      0.3 | 1                      | water_raft           |
| `fx/weir-0.png`                     | 8x48                     |       7 |      1 | 8x48    |      0.3 | 4 well                 | water water_weirs    |
| `dress/pool-pour.png`               | 11x48                    |       7 |      5 | 9x48    |      0.3 | 3 hoist                | water_pools          |
| `sprites/lake/np-bow-wave.png`      | 104x36 frames in 624x36  |      11 |     14 | 46x12   |      0.3 | 1                      | water_raft           |
| `fx/wake-{0..3}.png`                | 56x12 (x4)               |      12 |     11 | 52x10   |      0.2 | 0 2 3 4 5              | water                |
| `fx/glints-pale-{0..3}.png`         | 512x24 (x4)              |       3 |     95 | 374x24  |      0.2 | 3 4 hoist well         | water                |
| `dress/pool-foam-{0..3}.png`        | 30x18 (x4)               |      10 |     22 | 28x13   |      0.2 | 3 hoist                | water_pools          |
| `sprites/lake/np-fish.png`          | 60x56 frames in 240x56   |      68 |      6 | 22x14   |      0.2 | 1                      | water water_wash     |
| `fx/glints-{0..3}.png`              | 512x24 (x4)              |       3 |     94 | 384x24  |      0.1 | 0 1 2 3 4 5 well       | water                |
| `dress/pool-spray-{0..5}.png`       | 34x18 (x6)               |      10 |     18 | 18x12   |      0.1 | 3 hoist                | water_pools          |
| `fx/air-splash-{0..4}.png`          | 21x13 (x5)               |      10 |     14 | 18x12   |      0.1 | 0 2 3                  | water water_small    |
| `fx/splash-s-{0..4}.png`            | 22x12 (x5)               |      10 |     14 | 18x12   |      0.1 | 2 3 4                  | water                |
| `fx/weir-lip-{0..3}.png`            | 16x12 (x4)               |       7 |     12 | 16x12   |      0.1 | 4 well                 | water water_weirs    |
| `fx/weir-foam-{0..3}.png`           | 36x12 (x4)               |      10 |     13 | 21x11   |      0.1 | 4 well                 | water water_weirs    |
| `fx/clear-line-{0..3}.png`          | 384x16 (x4)              |       2 |      4 | 333x6   |      0.1 | 2                      | water water_front    |
| `fx/conduit-clear-line-{0..3}.png`  | 384x16 (x4)              |       2 |      4 | 333x6   |      0.1 | 4 hoist well           | water water_front    |
| `fx/edge-clear-line-{0..3}.png`     | 384x16 (x4)              |       2 |      4 | 333x6   |      0.1 | 0                      | water water_front    |
| `fx/gallop-clear-line-{0..3}.png`   | 384x16 (x4)              |       2 |      4 | 333x6   |      0.1 | 1 2                    | water water_front    |
| `fx/island-clear-line-{0..3}.png`   | 384x16 (x4)              |       2 |      4 | 333x6   |      0.1 | 5 well                 | water water_front    |
| `fx/pools-clear-line-{0..3}.png`    | 384x16 (x4)              |       2 |      4 | 333x6   |      0.1 |                        | water water_front    |
| `fx/well-clear-line-{0..3}.png`     | 384x16 (x4)              |       2 |      4 | 333x6   |      0.1 |                        | water water_front    |
| `sprites/lake/np-hoof-spray.png`    | 36x28 frames in 144x28   |      11 |     10 | 16x10   |      0.1 | 1                      | water_raft           |
| `fx/wade-{0..3}.png`                | 44x9 (x4)                |       7 |      0 | 40x6    |      0.1 | 0 2 3 4                | water                |
| `dress/pool-rings-{0..7}.png`       | 69x5 (x8)                |       2 |      3 | 58x5    |      0.1 | 3 hoist                | water water_rings    |
| `fx/shoal-fish-{0..2}.png`          | 10x4 (x3)                |       7 |      0 | 10x4    |      0.0 | 0 1 2 3 4 5 hoist well | water                |
| `dress/ed-leg-ring-{0..5}.png`      | 26x5 (x6)                |       2 |      2 | 18x3    |      0.0 | 0                      | water water_rings    |
| `fx/flood-lap-{0..3}.png`           | 14x6 (x4)                |       4 |      0 | 8x3     |      0.0 | 0 2 3 4 5 hoist well   | water                |
| `fx/ring-{0..3}.png`                | 42x7 (x4)                |       2 |      2 | 22x5    |      0.0 | 0 2 3 4                | water water_rings    |
| `dress/np-bubbles-{0..7}.png`       | 9x36 (x8)                |       3 |     19 | 4x29    |      0.0 | 2 3 4 5 hoist well     | water water_sunk     |

## Loaded but never drawn on this road (no fences here): do not repair

| picture                     | size                   | colours | crumbs | stands | % screen | zones | cutter (np_*.py) |
| --------------------------- | ---------------------- | ------: | -----: | ------ | -------: | ----- | ---------------- |
| `sprites/lake/np-fence.png` | 52x62 frames in 156x62 |      24 |      0 | 49x62  |      1.6 |       | fence            |

## On disk but not drawn (a cutter reads them; `np-edge-back` is listed by the backdrop and worn by no zone): do not repair

| picture                            | size       | colours | crumbs | stands  | % screen | zones | cutter (np_*.py) |
| ---------------------------------- | ---------- | ------: | -----: | ------- | -------: | ----- | ---------------- |
| `np-edge-back.png`                 | 384x208    |      29 |      0 | 384x208 |     96.3 |       | kits_shade       |
| `dress/hide-lintel.png`            | 58x36      |      16 |      0 | 58x36   |      1.9 |       | dress_water      |
| `dress/drowned-trunk.png`          | 35x60      |      16 |      0 | 35x60   |      1.4 |       | dress_water      |
| `dress/buffalo-soaking-{0..1}.png` | 56x19 (x2) |      13 |      0 | 56x19   |      0.9 |       | dress_water      |
| `dress/lotus-a-{0..2}.png`         | 52x49 (x3) |      16 |      0 | 37x45   |      0.9 |       | small_plants     |
| `dress/cd-roots-{40,64}.png`       | 36x57 (x2) |      26 |     15 | 36x57   |      0.7 |       | small_plants     |
| `dress/tall-basket.png`            | 21x21      |      16 |      0 | 21x21   |      0.4 |       | dress_water      |
| `dress/kingfisher-{0..1}.png`      | 13x14 (x2) |      14 |      0 | 13x14   |      0.1 |       | dress_water      |
