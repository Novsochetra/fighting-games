# Tile kits bc-gallery, bc-yard, bc-heart and their back walls

Drawn in code, stone by stone, in the colours of the paintings `tile-gallery-*`, `tile-yard-*` and `tile-heap-*`. Same pictures on every run:

    cd concepts/stages/banteay-chhmar/scripts
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_kits_shade.py [gallery yard heart backs]

## Pictures (assets/backdrops/banteay-chhmar/)

| Picture                | Size           | What it is                                                                               |
| ---------------------- | -------------- | ---------------------------------------------------------------------------------------- |
| `kit-bc-<name>.png`    | 128 x 176      | the autotile atlas                                                                       |
| `mat-bc-<name>.png`    | 768 x 96       | long runs: lips, tops, undersides, ledges, treads, sides                                 |
| `fill-bc-<name>.png`   | 768 x 256      | the wall, laid in the world's own rows; comes round only after two screens               |
| `fringe-bc-<name>.png` | 768 x 43 to 48 | what hangs under every underside                                                         |
| `ends-bc-<name>.png`   | 768 x 4 strips | its open ends, and the stone over an arch's curve                                        |
| `bc-<name>-back.png`   | 384 x 208      | the wall at the back of a hollow, last row on the hollow's floor, laid from its left end |

- **gallery**: moulded slab, roll and fillet to walk on, chipped; grey-buff blocks of every size, rust and pale lichen, moss, ferns.
- **yard**: a sand lip over dressed slabs on bearers, a duckboard in three places of 768; stacks with slits between; sand and masons' chips at world row 203 and lower.
- **heart**: a bulging moss lip with a bronze line; leaning blocks with darker ones in the gaps; silver roots that look for the joints by themselves.
- **gallery-back**: old blocks, plinth, corbelled steps; one shaft of light that ends on the floor in columns 40 to 65; baluster windows at columns 112 and 262.
- **yard-back**: `chatgpt/stone-rows` at its own size, on their bearers, before dimmer stacks; lamps at columns 89 and 311.
- **heart-back**: `chatgpt/fallen-hall`, seven bays, made smaller to 384 wide; candles at columns 87, 194 and 301. The seated figures in its bays are replaced by plain
  courses, as a fight goes on right before them and an arch would cut their heads.

Shade, depth and back tone are in `src/data/backdrops/banteay-chhmar-kits.js` (`archedKit`), colours in the theme's `kitShades`.

## For who sets the maps and the lights

- Put a warm light at the lamps and candles above: x = the hollow's left end + the column, about 8 over its floor.
- Backs tell their story in the lowest 32 to 56 rows and the first 80 to 144 columns. A hollow under 100 wide in the yard shows only half of the lamp's glow.
- An underside with less than about 40 rows under it shows only the tips of its strip. The long beards and roots of the heart need a roof 48 or more over the floor.
- The gallery's second hollow (blocks 78 to 84) names no back wall of its own.

## Scripts

`bc_kit_shade_*.py`: `matter` (ramps, noise, layers), `stones` (one stone, a pile), `lay` (how a wall is packed), `wear`, `growth`, `roots`, `seams` (roots along joints), `edges`,
`tops`, `moulding`, `stacks`, `wood`, `hang` (the strips), `ends`, `sheet` (the atlas and the mat), `air` (light and distance), `backs`, `given` (the two from ChatGPT's pictures).
`ends` is a copy of `bc_kit_ends.py`: if the strip's bands change in `strip-flow.js`, change both.

## What is weak

- A few very big plain blocks in the gallery's wall read a little flat under the zone's tint.
- The heart's roots mostly go downward; none crosses a wall from side to side.
- Side stones never cross a 16-row cell, so a tall pier shows a joint at every 16 rows, though stones differ in width.
- The ornament on the heart hall's pillars is fine texture at this size, not leaves one can read.
- Cave roofs, thin ledges and pillars were judged in the strip lab only: the maps of these three zones have few of them.
- The two upper ledges of the gallery’s back wall are straight lines from end to end; only a hollow over 50 deep would show them.
