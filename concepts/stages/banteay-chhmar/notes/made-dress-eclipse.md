# Made: dressing of the gallery, yard, heart and sanctuary (builder dress-eclipse)

Catalogue at 3x with a hero beside each row (choose from it):
`/private/tmp/claude-501/s/080488854776/scratchpad/work/dress-eclipse/catalogue.png`

Pieces no zone uses are not kept in the game, in its tables or its pictures: the cutters below can make
them again.

## Files

- Cutters: `scripts/bc_ec_dress.py` runs all of `bc_ec_{gallery,yard,wheel,heart,sanct,small,hang,decks}.py`
  (helpers `bc_ec_lib.py`, `bc_ec_common.py`, `bc_ec_stone.py`), writes `dress/`, `decks/` and, through
  `bc_ec_data.py`, the four tables `src/data/backdrops/banteay-chhmar-dress-{gallery,yard,heart,sanctuary}.js`.
  Run from `scripts/`: `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_ec_dress.py [catalogue.png]`.
  The tables are written by it: change the cutter, not the table.
- `banteay-chhmar-decks.js`: only the walk rows of `bcCorbelRoof112` (6), `bcShedRoof80` (3) and
  `bcRopeSlab48` (80) were set.
- Test: `test/unit/data/banteay-chhmar-dress-eclipse.test.js`.

## How to set a piece

`[offset, name, where, lift]` in `27-banteay-chhmar-<zone>-dress.js`. Every piece is centred on its
offset and stands on its last row. Any zone may set any name.

- `'behind'` for the big ones that must not cover the fight's feet: `ga-colonnade*`, `ga-bay*`,
  `ga-frame*`, `ya-shed*`, `ya-gantry`, `ya-wheel`, `he-fig`, `he-doorway-*`. Most carry
  `behind: true` already.
- `'hang'` (under a block or hollow) or `'sky'`: `he-curtain`, `he-curtain-thin`, `ec-beard`,
  `ec-creeper`, `ya-hook`, `ec-chain-lamp`. Set the plain name; a shorter `name-N` is taken where
  the floor is near.
- `ya-swing-block` with `'sky'`: it carries its own rope up 44 rows and swings on its frames.
- `ga-frame` round the many-armed panel: `[1024, 'ga-frame', -8]`. Falling parts: `ga-frame-tipping`,
  `ga-frame-beam`, `ga-frame-fallen`, `ga-frame-post-left`, `ga-frame-post-right`.
- `he-fig` is 234x130 and holds a face tower: always behind, never under a deck or a cover.
- The covers `hide-slab hide-crates hide-sand hide-stack hide-roots hide-lintel` are set by the maps'
  `covers`; each is at least its box in `27-banteay-chhmar-tells.js`. `gecko` and `gecko-leap` are
  their tells.
- Lamps and flames light the halo by themselves (`lit`).

## Names and sizes (w x h, `xN` frames)

### gallery (55)

ga-pillar 22x56; ga-pillar-stump 24x23; ga-pillar-broken 22x43; ga-colonnade 143x83; ga-colonnade-broken 296x74; ga-bay 247x81; ga-bay-left 107x44; ga-bay-right 115x87; ga-heap-roof 71x32; ga-heap-slant 82x44; ga-heap-gable 72x37; ga-heap-small 55x26; ga-block 24x16; ga-block-b 17x12; ga-frame 196x141; ga-frame-post-left 44x141; ga-frame-post-right 44x141; ga-frame-beam 148x34; ga-frame-tipping 107x136; ga-frame-fallen 190x46; ga-winch 57x57; ga-winch-broken 58x20; hide-crates 46x44; hide-slab 49x43; ga-wagon 31x42; ga-pediment 28x47; ga-lintel-fallen 60x28; ga-crate-slab 28x25; ga-crate-stack 27x26; ga-slab-trestle 31x48; ga-tool-rack 26x27; ga-sledge 28x21; ga-pulley-coil 23x17; ga-sack 13x17; ga-tarp-screen 40x32; ga-crate 25x22; ga-chest 31x16; ga-saw-bench 58x25; ga-blade 53x5; ga-chisels 15x12; ga-mallet 10x19; ga-jar 14x17; ga-rope-peg 16x22; ga-rope-coil 16x16; ga-log 20x16; ga-two-man-saw 32x21; ga-mat 23x15; ga-wedges 14x16; ga-chips 18x9; ga-sawdust 24x10; ga-offering 18x12; ga-incense 16x17; ga-block-moss 26x19; ga-lamp 18x13 x4; ga-rubble 19x13.

### yard (37)

ya-gantry 181x99 x4; ya-swing-block 108x119 x10; ya-stack-a 48x50; ya-stack-tall 53x90; ya-stack-tarp 53x56; ya-stack-low 44x34; ya-stack-b 56x63; hide-stack 56x60; ya-shed 91x58; ya-shed-tarp 64x41; ya-block-pyramid 48x46; hide-sand 62x39; ya-sand-heap 34x18; ya-sieve 19x19; ya-jars 26x24; ya-logs 40x31; ya-lamp-post 22x51 x4; ya-tools 18x27; ya-pot 14x22; ya-bag 13x19; ya-square 21x27; ya-basket-rope 15x23; ya-rope-coil 17x18; ya-wedges 17x18; ya-bearers 26x16; ya-planks 58x11; ya-stool 17x14; ya-jar 16x19; ya-truck 48x24; ya-rails 48x6; ya-tagged-block 34x18; ya-tagged-block-b 24x22; ya-crate-sheeted 31x40; ya-wheel 132x92 x6; ya-hook 11x96; ya-hook-64 11x64; ya-hook-40 11x40.

### heart (30)

he-fig 234x130; he-doorway-propped 75x99; he-doorway-carved 60x81; he-pillar 25x84; he-pillar-low 25x60; he-pillar-stump 25x39; he-root 61x44; he-root-b 44x32; hide-roots 58x49; hide-lintel 58x48; he-winch-crate 36x47; he-heap 74x40; he-brazier 18x38 x4; he-candles 25x27 x4; he-candles-b 14x22 x4; he-spirit 19x43; he-fern 27x17; he-fern-dark 22x18; he-mushrooms 15x14; he-mushrooms-b 14x12; he-finial 16x25; he-drum-stone 24x20; he-ball 16x14; he-moss 22x9; he-moss-wide 40x8; he-curtain 40x88; he-curtain-60 40x60; he-curtain-36 40x36; he-curtain-thin 40x72; he-curtain-thin-48 40x48.

### sanctuary (22)

sa-gong 52x61 x8; sa-gong-small 44x53 x8; sa-drum 43x49; sa-gate-post 22x68; sa-gate-post-broken 22x42; sa-pedestal 36x25; sa-pedestal-small 16x16; sa-finial 14x25; sa-brazier 21x44 x4; sa-lamp 26x43 x4; sa-spirit-house 22x50; sa-banana 20x16; sa-lotus-bowl 16x18; sa-marigold-pot 15x18; sa-garland 17x13; sa-marigold-heap 17x13; sa-incense 12x18; sa-banana-great 26x26; sa-marigold-great 19x21; sa-lotus-great 21x18; sa-candles 31x27 x4; sa-candles-b 19x27 x4.

### any zone (in the gallery table) (23)

gecko 17x7 x2; gecko-leap 17x7 x2; ec-snail 13x8 x2; ec-snail-b 13x8 x2; ec-chips 26x7; ec-chips-b 16x6; ec-rubble 34x11; ec-leaves 30x5; ec-leaves-b 18x4; ec-petals 22x4; ec-dust 26x16 x4; ec-tuft 18x12; ec-tuft-b 18x9; ec-mushrooms 10x8; ec-leaf-pile 23x13; ec-beard 22x30; ec-beard-18 22x18; ec-creeper 57x104; ec-creeper-64 57x64; ec-creeper-40 57x40; ec-chain-lamp 21x72 x4; ec-chain-lamp-52 21x52 x4; ec-chain-lamp-36 21x36 x4.

### decks (11)

bcCorbelRoof112 112x54 walk 6; bcCutStage112 112x48 walk 0; bcFallenBeam112 112x32 walk 0; bcShedRoof80 80x51 walk 3; bcStackWalk112 112x56 walk 0; bcStackWalk96 96x48 walk 0; bcRopeSlab48 48x94 walk 80; bcScaffold64 64x48 walk 0; bcRootBridge160 160x37 walk 0; bcShieldBridge144 144x29 walk 0; bcGongPlinth32 32x16 walk 0.

## Weak

- The yard's small tools come from a grey tile sheet repainted in one ramp each: flat beside the
  ordered pictures.
- `ya-wheel`, the gecko, the snail, the hanging pieces and several decks are drawn by code.
- `bcRootBridge160` is flatter than the painted fig roots; `bcShieldBridge144` repeats one soldier
  six times; `bcCorbelRoof112`'s shafts are shortened and look busy at 1x.
- `ga-lintel-fallen`, `ga-pediment`, `ga-winch-broken` and the sand heap are plain.
- The catalogue was checked in the running game with trial placements only (the zones' dress lists
  were still empty); look at each piece again where the zone builder sets it.
