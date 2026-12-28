# Scenery of the Dry Baray, the Long Causeway and the Moat

Scene files: `src/data/backdrops/banteay-chhmar-scene-{baray,causeway,moat}.js` (`BARAY_SCENE`, `CAUSEWAY_SCENE`, `MOAT_SCENE`). Pictures: `assets/backdrops/banteay-chhmar/`, all 216 tall, at most 33 colours. Test: `test/unit/data/banteay-chhmar-scenes-water.test.js`.

Paint them again with `cd concepts/stages/banteay-chhmar/scripts; ~/flux3-env/bin/python -B bc_layers_water.py [part of a name ...]`. Every cut goes through `painting()` (Pixelize), kept in its cache; a new width takes about a minute.

## How it is laid

Column of a picture on the screen = `column - (camera - (zone.left - lead)) * parallax`; lead 300 in the baray, 534 on the lake. **The causeway and the moat are one lake.** Its far planes belong to `CAUSEWAY_SCENE`, have no fade where the zones meet and run on through the moat until the gallery's wall hides them (`fadeOut`, camera offset 2560 to 2600 from the causeway). So nothing but the light changes at that join. The two plates carry the same clouds, 44 columns apart, so the clouds stay in place as one plate fades into the other.

The baray does not fade into the lake: it is cut (`cutAt: 1302`, `cutBlend: 40`) in the middle of the road between the zones, and `lake-shore`, the great fig at the road's own pace, stands on the cut.

| Picture           | Width | Parallax | What stands in it (columns)                                                                                             |
| ----------------- | ----- | -------- | ----------------------------------------------------------------------------------------------------------------------- |
| `baray-plate`     | 448   | 0.03     | sky, clouds, the plain from row 95 down, its pools                                                                      |
| `baray-far`       | 526   | 0.1      | five towers and wall 170 to 358, foot row 98; trembles from row 88 down (heat)                                          |
| `baray-palms`     | 668   | 0.2      | palms, a belt of woods, the red tower at 500                                                                            |
| `baray-mid`       | 894   | 0.36     | straw ricks, stranded boat 404, shelter 488, houses 672 to 780                                                          |
| `baray-near`      | 1260  | 0.62     | dugout 286, nest tree 502, lotus stalks 594, shelter 640, palms 754, stilt house 862, barn 944                          |
| `baray-front`     | 2148  | 1.25     | dry straw, reeds and stones, under row 170                                                                              |
| `lake-shore`      | 330   | 1        | the fig, its middle on the cut                                                                                          |
| `causeway-plate`  | 452   | 0.03     | silver-gold sky, water from row 95 down                                                                                 |
| `moat-plate`      | 452   | 0.03     | the same, cooler; `turnAt` holds it until the gallery's wall covers most of it                                          |
| `moat-glitter`    | 120   | 0        | the road of light under the sun, screen columns 58 to 178                                                               |
| `lake-far`        | 588   | 0.07     | low woods along the far shore                                                                                           |
| `lake-temple`     | 588   | 0.07     | the five towers 154 to 390; lost in haze as the boat leaves (`fadeOut` 1250 to 1560)                                    |
| `lake-wall`       | 907   | 0.18     | low point 404 to 560, wall with five towers 560 to 830, a fig after it; no trees between the towers, so the sun is seen |
| `lake-front-wall` | 1470  | 0.36     | bank and fig 930 to 1100, the west front from 1100 on, mirrored 54 rows deep                                            |
| `lake-islets`     | 1604  | 0.42     | red shrine 470, stork tree 684, palms 806, stall on stilts 1010, far lotus on rows 112 to 122                           |
| `causeway-near`   | 1310  | 0.62     | old arches 680 to 980 (water line row 146), bare tree 1196 (row 144), lotus on rows 134 to 149                          |
| `moat-near`       | 895   | 0.62     | goes on at lake column 1290: gate tower at its column 256 (water line row 150), carved outer wall from 596, more lotus  |
| `moat-lotus`      | 1700  | 0.85     | large leaves on rows 163 to 184                                                                                         |
| `causeway-front`  | 2440  | 1.25     | dark lotus, reeds, a fern, stones                                                                                       |
| `moat-front`      | 2520  | 1.3      | low dark leaves and reeds                                                                                               |

**Move nothing in these without looking for who stands on it:** the falls in the arches, the egrets on the gate tower, and smoke and heat over the village (`-air-*.js`) are set to these places.

Mirrors are broken strokes painted into each layer under its own water line; `ripple` moves their rows by one pixel.

## Scripts

`bc_layers_kit` (tones in level strokes, haze, mirror, shoreline), `_sky`, `_plain` (cracked clay), `_lake` (water, leaves, blossoms), `_woods`, `_cuts` (what is cut from which painting), `_baray`, `_far_wall`, `_islets`, `_silver` (plates, glitter, fronts), `_water` (paints all).

ChatGPT pictures used: `far-temple`, `drowned-gate`, `causeway-arches`, `village-houses`, `clouds`, `front-plants`. Paintings: `baray-mid`, `baray-far-r2b`, `bed-near`, `village-near`, `cause-far`, `cause-mid`, `gallery-mid`, `heap-mid`, `sky-morning`, and `wall-boats` through the gallery's own carving scripts.

## What is weak

- `lake-wall`'s towers are cut from the painting by hand-set steps, as its woods and raiders' scaffold had to go: at four times their size their outline is plainer than the other towers'.
- The far temple is one picture at three sizes (188, 236 and 460 wide). `lake-temple` comes in after the dry lake's own is behind the fig (`fadeIn`) and is almost gone when `lake-front-wall` enters, so two of them are only on one screen for some steps, one of them faint.
- Behind the spillway the shrine, the arches and the stork tree stand close; it is the fullest screen of the three zones.
- On the boat the gate tower passes behind the first fight, not only in the quiet after it.
- `stand-{baray,causeway,moat}-*.png` are no longer named by anything and can go.
