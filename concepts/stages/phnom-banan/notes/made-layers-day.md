# Made: the scenery layers of the river, the bridge, the stair and the cliff path

Pictures in `assets/backdrops/phnom-banan/`, all 216 tall, never scaled. Built by
`~/flux3-env/bin/python scripts/pb_layers_day.py [sky|glints|hill|river|bridge|stair|cliff]` (no name: all of
them); a rerun gives the same bytes.

| Picture                                           | Wide                      | Speed                       | What it is                                                                          |
| ------------------------------------------------- | ------------------------- | --------------------------- | ----------------------------------------------------------------------------------- |
| `river-plate`                                     | 470                       | 60/1986                     | blue sky, cream clouds, the river to the horizon at row 108; river and bridge       |
| `hill-0` .. `hill-12`                             | varies                    | as the plate                | the hill; 0 for the whole river zone, then a step at a time over the bridge         |
| `river-glints`                                    | 620                       | 0.16                        | the light on the open water, sliding 2 px                                           |
| `river-far`, `-mid`, `-near`, `-front`            | 497, 737, 1160, 2147      | 0.08, 0.25, 0.55, 1.25      | bank and paddies; sand bars, boats; palms, rain tree, bamboo; reeds                 |
| `bridge-far`, `-mid`, `-front`                    | 500, 820, 2199            | 0.08, 0.3, 1.25             | far shores, boats, reeds: the rest is air                                           |
| `valley-plate`                                    | 540                       | 82/1644                     | the valley with the river's loops, the tiny bridge and the village; stair and cliff |
| `stair-far`, `-mid`, `-towers`, `-near`, `-front` | 641, 972, 358, 1540, 2587 | 0.14, 0.32, 0.66, 0.62, 1.2 | forest in three depths, the summit, front leaves                                    |
| `cliff-spurs`, `-face`, `-front`                  | 620, 470, 700             | 0.6, 1, 1.2                 | wooded spurs below, the cliff on the road's plane, front leaves                     |

## How they are placed

- `phnom-banan-scene-day.js`: a layer's column is on the screen at `column - (camera - first) * parallax`,
  `first` being the camera as the scene first shows (`lead` before the zone's left wall: 300 for the river,
  534 for the others).
- The river's and the bridge's plates, and the stair's and the cave's, lie on the same columns: nothing jumps
  where one scene hands over to the next. Change `TURN` or a shift on both sides or not at all.
- The hill's steps change every so many px of camera, four px of overlap each (`SWAP`), so it never blinks.
- The stair's forest sinks as the heroes climb (`sinkY` 140, 70, 40), which opens the plain. It ends at
  `within` 1624, where the cave's pictures begin.
- The cliff path: `phnom-banan-scene-shrine.js` spreads `CLIFF_LAYERS` and `CLIFF_FRONTS` and takes
  `CLIFF_PLATE`. The face's columns are the zone's offsets from `CLIFF_FROM` (-420).
- `stir` boxes lie on crowns by the picture's own columns: a tree that moves in a picture moves its box too.

## Sources from ChatGPT

- `valley-view`: the valley plate. Its left frame (tree and wall) is painted over with more of its own plain by
  `pb_layers_day_quilt.py`; the tiny bridge lost its posts in the pixelizing and has them drawn back.
- `cliff-face`, `valley-woods`, `rain-tree`, `front-plants`: face, forest and palms, trees, front leaves.
- `river-hill` is not used: its green hill with red towers is not the hill of the bridge and the stair, which
  is grey rock with the brick flight, and its greens are as strong as the play plane's.

## Weak

- The bridge's sky is blue and the stair's is gold: they cross over 192 px of walk, where both show thinly.
- On the river the great palm and the rain tree of `river-near` stand behind the wheel and the camp, so the
  hill is partly hidden near offsets 350 to 750.
- The clock and the bars cover the middle tower's top on the last landing.
- Seen in still pictures of the real game only (t40): the sliding of glints, shimmer and crowns was not
  watched as it moves.
- The hill's last step, 12, is only on the screen at the bridge's right end.

Test: `test/unit/data/phnom-banan-scenes-day.test.js`.
