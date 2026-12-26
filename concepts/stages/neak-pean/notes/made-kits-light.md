# Made: the tile kits `np-edge`, `np-causeway`, `np-isle`

Drawn stone by stone in code, in the colours and the manner of the paintings (`tile-edge-*`,
`tile-causeway-*`, `tile-isle-*`), so nothing in them was cut from a painting. Pictures lie in
`assets/backdrops/neak-pean/`, one picture pixel to one world pixel.

| Picture           | Size                | What it is                                                                                  |
| ----------------- | ------------------- | ------------------------------------------------------------------------------------------- |
| `kit-np-*.png`    | 128 x 176           | the atlas of 16 px cells; walk line on its row 16                                           |
| `mat-np-*.png`    | 512 x 96            | long runs: lips, tops, undersides, ledges, treads, then 8 cells of left side and 8 of right |
| `fill-np-*.png`   | 512 x 272           | the wall, laid in the world's own rows: row 0 is the screen's top, row 184 the ground line  |
| `fringe-np-*.png` | 512 x 46, 46 and 33 | what hangs under an underside; its first 5 rows lie over the underside's foot               |

- **np-edge**: rust-red laterite rubble with an ochre stone here and there, a thick olive mat with odd
  tufts and tiny flowers, roots, creepers and moss under it. Damp brown and mossy from about y 190.
- **np-causeway**: honey-grey blocks of mixed sizes, a worn pale kerb with moss in and under it, broken
  teeth and trailing weed. Jade-green with barnacles from about y 167, as its water stands at y 172.
- **np-isle**: pale honey stone, finely jointed, a lit slab over a row of lotus petals (8 px each), short
  neat growth. Jade-stained from about y 165, as its water stands at y 168.

## Use

`src/data/backdrops/neak-pean-kits.js` names them (`mat: true` needs the hook in
`changed-shared-files.md`); their shades are `npEdge`, `npCauseway`, `npIsle` and the same with `Back` in
`ground.kitShades` of the theme. A fill is tied to world rows: a zone whose water stands elsewhere
wants its own `TIDE` in the script. `test/unit/data/neak-pean-kits.test.js` holds all five kits to
their sizes.

## Redraw

`cd concepts/stages/neak-pean/scripts && ~/flux3-env/bin/python np_kits.py` gives the
Edge's, the same pictures every run (the Island's tiles come from `np_zone_island_tiles.py`, the
Causeway's from `np_kit_causeway.py`). `np_kit_edge.py` holds the kit's colours and measures; `np_kit_rubble.py` and `np_kit_ashlar.py` lay the stones, `np_kit_light.py` lights
them, `np_kit_rims.py` makes sides, corners and feet, `np_kit_turf.py` the tops,
`np_kit_growth.py`, `np_kit_hang.py`, `np_kit_vines.py` moss, teeth and what trails,
`np_kit_sheet.py` lays the sheets out.

## Weak

- Where an arch's underside steps by half a block the engine tapers the hanging strip to nothing at the
  step, so a sharp V of sky shows (Baray's Edge, under the canoe) and stones are cut on the slant.
- `np-isle`'s inner corners carry the petals' lower half, as every arch of the island is one block
  thick. An overhang two blocks thick there would show two petals inside the wall.
- Ends (corner, riser and lone cells) are one picture each, so two pillars of one width have the same
  outer stones on their first block; no mark or crack is on them.
- A step of half a block in `np-isle` cuts the petals of the lower top short on the higher side.
