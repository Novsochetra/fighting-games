# Made: dressing of edge, gallop and causeway

Catalogue (3x, names and sizes): `scratchpad/work/dress-water/catalogue.png`. It is a scratch picture;
draw it again with `np_dress_water.py <out.png>`.

## Files

- Art: `scripts/np_dress_water.py` (saves and checks everything) over `np_dress_water_{tools,draw,motion,
big,middle,lotus,small,hang,lamps,life,props,decks}.py`.
- Pictures: `assets/backdrops/neak-pean/dress/` (ours have no `pl-`, `cd-`, `is-` prefix),
  `decks/np*.png`, `assets/sprites/lake/np-{breakables,fence,planks}.png`.
- Tables: `src/data/backdrops/neak-pean-dress-{edge,egret,gallop,causeway,lamps,make}.js`,
  `neak-pean-decks.js`, `src/data/neak-pean-sprites.js`.
- Test: `test/unit/data/neak-pean-dress-water.test.js`.

## How to place a piece

`[offset, name, where?]` in the zone's dress list. A piece stands centred on `offset`, its last row on
the ground. Keys are one list for the whole mission, so any zone may use any of them.

- Standing on ground: no `where`, or a raise in px. On the top surface there: `'top'`. Behind the other
  pieces: `'behind'` (use it for houses, trees, the pavilion).
- Hanging (`creeper-*`, `roots-*`, `fish-string*`, `*-swag*`, `lantern-hung`): `'hang'` or `'sky'`.
  `'hang'` draws nothing unless the piece ends 24 px above the floor under it. Use `'sky'` only where a
  crown or a frame is in the picture above, or it hangs from empty air.
- Gong: put `landing-pavilion` and `landing-gong` at the same offset with the same `where`.
- Lotus stands on the lake floor. Its pads ride 14 px over its foot (`lotus-a`, `lotus-b`), 44 px for
  `lotus-deep-*`: raise = water rise - ground rise - 14 (or 44).
- `sunk-*`: under the clear water, raise below zero.
- `stake-row` (fish weir for the sandbar), `fishing-sweep` (pole and line for the watch stage).
- `stranded-stage`: three fisher people on their own stage (63 px tall, legs 32); stands on the floor.
  `fisher-*`, `hen` and `buffalo*` alone need a floor, stage or raft under them.
- `egret` and `egret-flight` are the cover tell. `egret-bolting` is a bird that takes off.
- Live pieces (with frames) are drawn over still ones.

## Covers (cover key, picture, size)

| name in tells | dress key    | px    |
| ------------- | ------------ | ----- |
| canoe         | hide-canoe   | 68x23 |
| jars          | hide-jars    | 50x35 |
| baskets       | hide-baskets | 49x42 |
| lintel        | hide-lintel  | 58x36 |
| sledge        | hide-sledge  | 48x46 |
| poles         | hide-poles   | 66x37 |

`COVERS` in `specs/25-neak-pean-tells.js` says other heights for some (canoe 36, lintel 40, sledge 40).
Set `height` to the picture's so the egret sits on its top.

## Decks (platform `kind`)

`walk` is in the table; use these as the platform's `kind`, the number being its width. `Low`, none and
`High` are a drop of 32, 48 and 56 to what the legs stand on.

- `npWalk{32,48,64,80,96}[Low|High]`: the raiders' bamboo boardwalk.
- `npStage{48,64,80}[Low|High]`: watch, fishing and lookout stages.
- `npVeranda{64,80}` (walk 12), `npJetty{64,96}` (walk 21), `npBridge{64,112}` (walk 0, drop 48).
- `npFerryRaft{48,80}` (walk 41, sinks 1).

Prop set `lakeProps: 'neakPean'`: jar, crate, fish basket, sealed pot (whole and broken); the bamboo
barricade (whole, leaning, stumps); the 64 px boardwalk that gives way (`fallingPlanks`).

## All pieces (name width x height x frames)

landing-pavilion 108x134, landing-gong 108x134x8, spirit-house 29x50x4, stilt-hut 65x94, stilt-hut-tall
65x116, sugar-palms 75x124, rain-tree 121x107, broad-tree 113x70, watch-hut 46x87, dead-tree-nest 90x139,
dead-tree-tall 50x107, dead-trees-thin 35x93, dead-tree-small 13x69, dead-stump 47x53, dead-posts 35x49, dead-
post-tall 8x68, driftwood 68x46, drowned-trunk 35x60, sunk-prow 43x46, tree-island 110x124, crane 92x96, fish-
rack 34x42, stake-row 52x26, fishing-sweep 58x66, fish-rack-low 37x30, fish-rack-leaning 33x28, water-jar-big
21x24, water-jar 17x18, jar-toppled 27x20, pot-row 36x16, pot-stove 18x17, fish-basket 21x23, fish-basket-
spilled 29x21, silt-baskets 58x18, silt-screen 31x28, bronze-crate 37x28, wrapped-bundle 36x32, tool-rack
30x36, drying-cloth 37x34, cook-pot 30x36x4, crate 22x24, crate-pair 44x46, ox-cart-jars 49x39, ox-cart-tipped
57x37, dugout-pole 94x36, dugout-laden 74x19, dugout-on-logs 66x20, bamboo-bundle 11x62, raft-moored 80x34,
raft-lamp-post 60x34, raft-poles 88x14, mooring-post 7x28, mooring-posts-rope 20x28, mooring-line 37x26, post-
stump 9x21, rope-coil 13x17, paddle 8x32, sieve-basket 23x18, tall-basket 21x21, bamboo-stems 10x34, maul-and-
stakes 20x28, reeds-tall 35x36x3, reeds-mid 22x30x3, reeds-thin 17x26x3, lotus-clump 28x24, lotus-a 52x49x3,
lotus-b 48x44x3, lotus-deep-a 52x79x3, lotus-deep-b 48x74x3, lily-pads 36x4, lily-pads-bloom 36x9, lily-pad
12x4, sunk-block 28x18, sunk-steps 82x27, sunk-tumble 64x30, sunk-stones 24x17, sunk-rail 91x22, sunk-post
14x38, sunk-stack 28x39, sunk-stump 34x25, sunk-pillar-a 20x29, sunk-pillar-b 20x26, sunk-pillar-c 21x22,
bucket-tripod 26x49, lotus-bloom 12x18, lotus-bud 7x14, grass-straw 21x13x3, grass-straw-low 14x9x3, grass-
green 19x15x3, grass-green-low 13x9x3, sedge 14x15x3, weed 15x12x3, palm-shoot 18x26x3, marigold-tuft 12x9x3,
jasmine-tuft 12x8x3, fallen-leaves 21x3, pebbles 20x9, pebbles-small 14x7, laterite-lump 18x14, earth-heap
16x11, flat-stone 16x8, shells 16x10, nuts 12x11, weed-rope 18x10, mossy-log 18x10, white-jar 18x18, green-
basket 21x15, leaf-tray 30x22x4, candle-stone 27x26x4, candle-bowls 23x11x4, lotus-bowl 20x20, jasmine-stone
30x16, marigold-pot 19x21, fruit-tray 24x25, garland-stone 25x13, lotus-vase 8x26, creeper-a 19x47x8,
creeper-b 15x30x8, creeper-c 8x18x8, creeper-long 23x58x8, roots-a 20x38, roots-b 12x22, roots-wide 45x46,
fish-string 28x15x8, fish-string-long 46x15x8, garland-swag 38x13, garland-swag-small 22x9, jasmine-swag
30x11, oil-lamp 13x14x4, oil-lamp-stone 17x17x4, torch-pot 13x36x4, candle-cluster 17x25x4, lantern 13x28x4,
lantern-hung 17x30x8, lantern-post 30x58x8, gong-stand 36x40, egret-bolting 24x27x5, egret-tell 15x27x3,
egret-flight 22x27x2, kingfisher 13x14x2, kingfisher-dive 14x17, duck 21x11x2, heron 22x31x2, pond-heron
18x21x2, cormorant 37x28x2, swallows 11x10x4, frog 11x10x2, frog-leap 16x14x2, crab 14x10x3, turtle 21x16x2,
snail 11x7, monitor 30x18x2, squirrel 16x12x2, gecko 18x10, snake 19x14x2, buffalo 56x29x4, buffalo-soaking
56x19x2, dragonfly 9x6x4, damselfly 13x7x3, butterfly-gold 12x9x2, butterfly-white 7x9x2, strider 9x4x4,
fisher-old 19x31x4, fisher-pointing 28x27x4, fisher-boy 14x30x4, fisher-sitting 17x25x4, fisher-pair 21x30x4,
hen 10x9x5, stranded-stage 72x63x4, hide-canoe 68x23, hide-jars 50x35, hide-baskets 49x42, hide-lintel 58x36,
hide-sledge 48x46, hide-poles 66x37, barricade 45x61, barricade-broken 49x62

## Weak

- The zones' dress lists were empty when this was made: the pieces were tried by adding them in a copy
  of the screenshot tool, not as the zones will set them. Only two still pictures 40 ticks apart, never
  motion.
- Creepers, roots, stages, boardwalk, bridge, weir, sweep and fish rack are drawn by code, flatter than
  the paintings.
- The boardwalk and the barricade are much brighter gold than the stone around them.
- The leaning tree (`rain-tree`) is two painted trees sheared; no bare roots grip a bank.
- Most animals move by a nudge of the head: only the egret, swallows, insects and gong truly move.
- Gallop: the camera rides with the raft, so only its first screen was looked at.
