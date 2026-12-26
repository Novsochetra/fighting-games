# Neak Pean: dressing of the pools, the conduit and the island

Since 26 December this holds only for what is left of it: `cd-mallet`, `cd-roots-*`, `is-incense`, `is-coconut`, `is-finial-tall`,
`hide-blocks` and `hide-drain-jars`. The pools' `pl-*` come from `np_zone_pools_garden.py`, the spouts from `np_zone_pools_heads.py`.

143 pieces and 12 picture decks, all cut or drawn at one picture pixel to one world pixel.
The catalogue at 3x, with sizes and the spouts' mouths marked:
`work/dress-temple/catalogue.png`.

## Files

- `concepts/stages/neak-pean/scripts/np_dress_temple.py` cuts everything
  (`~/flux3-env/bin/python np_dress_temple.py [catalogue.png]`); the parts are `np_temple_*.py`.
  It deletes and rewrites only `dress/pl-*`, `dress/cd-*`, `dress/is-*` and my five `dress/hide-*`.
- Art: `assets/backdrops/neak-pean/dress/` and `decks/`.
- Data: `src/data/backdrops/neak-pean-dress-pools.js`, `-dress-pools-water.js`, `-dress-conduit.js`,
  `-dress-island.js`, `neak-pean-decks-temple.js` (spread into `neak-pean-decks.js`).
- Test: `test/unit/data/neak-pean-dress-temple.test.js`.

The data files were written once from the script's own numbers. A redraw that changes a size, a
mouth, a flame or a root's height must change its entry too.

## How to place

Entry `[x, name, where, lift]`: x is the piece's centre from the zone's left wall. With no `where`
it stands on the ground under x; a number raises it that many rows (negative: down the face);
`'hang'` hangs it from the underside over x.

- **Spouts** (`mouth` in the data): with `left = x - round(width / 2)` and `top` = the piece's top,
  water leaves from `(left + mouth[0], top + mouth[1])`. All four pour to the right. They are wall
  pieces: raise them on a chapel wall or a kerb face.
- **Roots** (`root-kerb*`): set on the kerb with no `where`. Their `sink` already puts 7 rows above
  the walk line and the rest down the face. Put them near an edge.
- **Lotus on long stems** (`lotus-deep*`): `water` is the row that meets the surface. Under it are
  24 (short), 40 (plain) and 62 rows (long). Raise by `water rise - ground rise - that number`,
  and pick a length that gives 0 or less, or the stems end above the bed.
- **Sunken steps and blocks** (`sunk-*`): on the bed, under the clear water.
- **Root curtains** `cd-roots-40/-64/-96` and drips `cd-drip-*`: `'hang'`. `cd-root-wall` stands
  behind the basin: give it first, then `cd-basin`.
- **Flames** carry `lit`, so they glow in the scene's halo.
- **Covers**: `hide-punt`, `hide-silt`, `hide-stones`, `hide-blocks`, `hide-drain-jars` replace the
  stand-ins. The specs already name them.
- **Decks**: give a platform its picture by name as its `kind` (today the specs say `'tile'`):
  `npDredgeLeft` at pools block 13 and `npDredgeRight` at 19; `npBambooBridge64` and `32` at 31 and
  37; `npStoneLintel96` at conduit 20; `npCisternWalk64` at 58. A kind other than `'tile'` also stops
  the tile engine drawing that deck or hanging things from it: check each after the change.

## Pieces

**Pools (`pl-`)**: chapel 65x98, chapel-moss 67x98, spout-elephant 43x42, spout-lion 43x44, spout-horse 42x44, spout-ox 44x44, basket-silt 15x14, baskets-silt 29x14, basket-reed 17x15, trestle 42x15, sieve 25x23, tools 23x42, tarp-screen 57x30, tarp-old 46x28, mats 17x13, crate-bronze 31x23, sledge-stones 56x26, crate-bells 21x21, sheerlegs 62x105, crane 106x100, windlass 39x30, wheel 26x26, basket-rope 16x46, shelter 68x54, punt 84x29, silt-heap 48x48, cookpot 23x28 x4, fern 20x18, fern-frond 16x16, moss 21x9, moss-long 25x12, jug 15x21, basket-woven 16x19, bowl 18x11, mushrooms 13x11, leaves 18x7, fallen-leaves 18x9, spade 8x29, stele 13x21, silt-mound 28x10, fern-wide 36x26, broadleaf 38x32, stump 34x42, cracks-32 30x8, cracks-48 46x8, cracks-64 62x8, puddle 24x5 x4, puddle-wide 40x5 x4, tree 102x121, lintel-fallen 50x17, finial 19x27, drum 24x19, balaha 74x76, sunk-steps 56x32, sunk-blocks 42x20, sunk-block 24x17, sunk-drum 24x19, sunk-lintel 50x17, sunk-jar 15x21, lotus-deep 36x55 x2, lotus-deep-long 34x80 x2, lotus-deep-short 28x34 x2, lily-pads 30x15, lily-bloom 26x15, lotus-flower 9x26, lotus-bud 8x20, reeds 23x32 x4, reeds-tall 24x40 x4, frog 12x8 x6, frog-left 12x8 x4, snail 13x8, turtle 19x11 x4, butterfly 7x7 x6, root-kerb 58x52, root-kerb-long 42x67, root-kerb-wide 78x37.

**Conduit (`cd-`)**: jar 15x19, barrel 19x22, tools 30x33, pipe 23x17, mushrooms 17x14, pots 26x20, coil 19x13, mallet 28x16, fern 27x23, leaves 24x11, rubble 31x24, jar-stack 27x36, shoring 35x60, gully 30x32, pillar-cap 31x54, cover-jars 40x48, cover-blocks 52x40, pillar 24x56, pillar-tall 24x88, corbel 32x27, corbel-right 32x27, corbel-low 24x18, lintel-fallen 50x17, basin 72x26, torch 14x37 x4, torch-wall 10x27 x4, lantern 15x34, lamp 15x13, roots-40 28x40, roots-64 34x55, roots-96 40x94, drip-a 10x27 x4, drip-b 14x37 x4, drip-c 7x20 x4, root-wall 84x100 x4, gecko 16x8.

**Island (`is-`)**: finial 20x21, vase 14x32, vase-tall 12x34, incense 16x21, coconut 12x13, bananas 13x12, marigold-post 15x28, jar 16x19, garland 19x27, marigold-wreath 11x14, spirit-post 19x38, fruit-stand 19x27, jasmine 29x18, marigold-bowl 16x20, leaf-tray 34x21, candles 18x22 x4, altar 29x29 x4, lamps-row 43x12 x4, slab 56x21, wellhead 56x28, wellhead-stacked 56x29, pedestal 32x30, finial-tall 24x42, finial-green 19x27, butterfly 7x7 x4, butterfly-pale 7x7 x5.

**Covers**: hide-punt 66x42, hide-silt 58x43, hide-stones 48x48, hide-blocks 59x45, hide-drain-jars 54x44.

**Decks**: npDredgeLeft 64x100, npDredgeRight 64x100, npBambooBridge32 32x76, npBambooBridge64 64x76, npBambooBridge96 96x76, npStoneLintel96 96x64, npStoneLintel128 128x64, npCisternWalk64 64x48, npCisternWalk96 96x48, npWellRaft 114x61, npPoolPedestal32 32x96, npIsleSlab48 48x18.

## What is weak

- The zones' dressing lists (`25-neak-pean-*-dress.js`) were empty when this was written, so only
  the covers are in the game. The rest was seen in a trial placement, not in its final places.
- No picture deck is wired: the specs' platforms are still `'tile'`.
- Silt cracks read as a low crust with dark gaps, faint under a busy bed. A side view shows little
  of a crack.
- The stone lintel's carving repeats every 40 px.
- The roots' lying part ends bluntly; lap one end with a tree, a stump or a fern.
- The pedestal slab decks (`npIsleSlab48`, `npPoolPedestal32`) are plain.
- `cd-cover-jars` and `cd-cover-blocks` are smaller twins of two covers.
