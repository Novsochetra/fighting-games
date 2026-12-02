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
| `trail-near.png`      | 948×216 | three spans of jungle trees, spirit houses, boulders, bamboo; `offsetY` -8 |
| `trail-front.png`     | 640×216 | leaves, fern, boulder and post; `offsetY` 12                           |
| `river-near.png`      | 630×216 | the riverbed carvings: the reclining god and the lotus stones          |
| `river-front.png`     | 640×216 | boulders, driftwood, a crate; `offsetY` 12                             |
| `climb-near.png`      | 384×216 | the cliff and the falls (`climb-back`), one screen                     |
| `climb-front.png`     | 384×216 | fern, roots, moss and lianas at the sides; `offsetY` -8                |
| `summit-near.png`     | 640×216 | the brick ruins, elephant and lion, frangipani                         |
| `summit-front.png`    | 640×216 | a fallen column, bricks, dry grass, a jar; `offsetY` 12                |
| `pool-near.png`       | 504×216 | the pool under the falls (`k2-pool-back`), opaque but its left end     |
| `pool-front.png`      | 504×216 | fern, boulders, a stone arch, reeds; `offsetY` 12                      |
| `glow-halo.png`       |         | a copy of the Tonle Sap's                                              |

Near layers carry 48 colours and lean toward the dawn haze, more near the road, so the hero never
stands against a dark mass; front layers carry 40. The front pieces' feet run off the painting's
bottom: they stand on row 215 and `offsetY` 12 keeps the cut below the screen. A near layer's ends
thin out in an ordered dither over its last 28 to 48 columns, so no layer stops on a straight line
where the road leaves its zone. The trail's canopy and the climb's hanging pieces run off the top:
they are drawn 8 rows higher (`offsetY` -8), so a screen shake never shows the sky over them.
