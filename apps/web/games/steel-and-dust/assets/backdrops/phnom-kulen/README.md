# Phnom Kulen backdrops

Mission 14, golden dawn on the holy mountain. Cut from the Krea-2 paintings in
`~/ComfyUI-Shared/output/phnom-kulen/` (kept off the repository) by
`concepts/stages/phnom-kulen/scripts/export_game.py`, which also writes the mission's lake, platform
and prop sprites:

```sh
python3 concepts/stages/phnom-kulen/scripts/export_game.py apps/web/games/steel-and-dust
```

| File                  | Size    | What it is                                                             |
| --------------------- | ------- | ---------------------------------------------------------------------- |
| `back.png`            | 580×216 | the dawn plate over the jungle and the falls (`back`), opaque, 48 colours |
| `ground.png`          | 208×72  | the trail's grass and earth (`k2-ground-trail`), tiles; `groundTop` 4  |
| `deep.png`            | 208×216 | the earth under the road (`tools/road_body.py earth`), `deep: { from: 32 }` |
| `cliff.png`           | 12×64   | the ground's cut face (`tools/painting_layers.py face`)                |
| `gully.png` | 40×52 | the shade of the trail's gully, its mouth hazed in the theme's `mist`, laid over the road's own paving across the breach (`ground.png`) |
| `ground-river.png` | 129×72 | the River of Lingas' wet carved sandstone (`k3-ground-river`), its own ground |
| `ground-summit.png` | 216×72 | the Summit Ruins' paving over brick (`k2-ground-ruins`), its own ground |
| `ground-pool.png` | 159×72 | the Tiger's Pool's rock shelf with small pools (`k2-ground-pool`), its own ground |
| `climb-falls.png` | 528×160 | twelve frames of the great falls pouring 5 rows a frame, laid over `climb-near.png` at 282, 53 |
| `cliff-river.png` | 12×64 | the river's step face, cut from `ground-river.png` (`tools/painting_layers.py face`) |
| `cliff-summit.png` | 12×64 | the summit's step face, cut from `ground-summit.png` |
| `trail-near.png` | 1053×216 | three and a third spans of jungle trees, spirit houses, boulders, bamboo; `offsetY` -8 |
| `trail-front.png`     | 640×216 | leaves, fern, boulder and post; `offsetY` 12                           |
| `river-near.png` | 636×216 | the reclining god and the lotus stones, the raiders' logging works before the far trees, a boulder heap at the end |
| `river-front.png`     | 640×216 | boulders, driftwood, a crate; `offsetY` 12                             |
| `climb-near.png` | 640×216 | a clump of jungle trees (`k4-tree-clump-b`), the cliff and the falls (`climb-back`), the rim the climb ends at (`k4-climb-rim-b`) |
| `climb-front.png` | 384×216 | leaves and a boulder low in the corners; `offsetY` 12 |
| `summit-near.png` | 780×216 | the brick ruins, elephant, lion, frangipani, then the raiders' camp and the broken cage |
| `summit-front.png`    | 640×216 | a fallen column, bricks, dry grass, a jar; `offsetY` 12                |
| `pool-near.png` | 574×216 | the pool under the falls (`k2-pool-back`), bones and the cage door, its edge behind a fig tree (`k4-end-tree-b`); `offsetY` -8 |
| `pool-front.png`      | 504×216 | fern, boulders and reeds; `offsetY` 12                                 |
| `glow-halo.png`       |         | a copy of the Tonle Sap's                                              |

Near layers carry 48 colours and lean toward the dawn haze, more near the road, so the hero never
stands against a dark mass; front layers carry 40. The front pieces' feet run off the painting's
bottom: they stand on row 215 and `offsetY` 12 keeps the cut below the screen. A near layer's ends
thin out in an ordered dither over its last 16 to 40 columns, so no layer stops on a straight line
where the road leaves its zone. The trail's canopy and the pool's plate run off the top: each is
laid 8 rows lower than it is drawn (`offsetY` -8), over 8 rows that repeat its paint upside down,
so a screen shake never shows the sky over it.
