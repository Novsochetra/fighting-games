# Made: the scenery layers of the shrine cave, the Deep and the five towers

Pictures in `assets/backdrops/phnom-banan/`, all 216 tall, at most 32 colours, drawn by
`concepts/stages/phnom-banan/scripts/pb_layers_cave.py [shrine] [deep] [towers]` (no argument: all three;
run it with `~/flux3-env/bin/python`). The same script gives the same pixels. Sources are the ChatGPT
pictures in `chatgpt/`: cavern-pale, cavern-deep, columns, drip-shrine, cave-roof, mine-rail, crystals,
bat-roost, front-plants, frangipani and towers-evening.

A layer's column shows at `column + shiftX - parallax * (camera - zone.left)`: every one is `anchor: 'zone'`.

| Zone   | Layer                | Parallax | Width   | shiftX | What it is                                              |
| ------ | -------------------- | -------- | ------- | ------ | ------------------------------------------------------- |
| shrine | `shrine-haze`        | 0.1      | 470     | 0      | far mint columns in haze, no see-through part           |
| shrine | `shrine-hall`        | 0.42     | 720     | 0      | middle columns, rimstone terraces, a quiet lake         |
| shrine | `shrine-niche`       | 0.78     | 244     | 524    | the drip shrine, the hall's focal piece                 |
| shrine | `shrine-niche-flow`  | with it  | 162 x 8 |        | 54 tall: candle flames and the falling drop             |
| shrine | `shrine-near`        | 0.8      | 1016    | 0      | near folds of stone under the roof                      |
| shrine | `shrine-camp`        | 0.8      | 1016    | 0      | amber rocks, timber and the diggers' lantern at the end |
| shrine | `shrine-day`         | 1        | 384     | 346    | the two openings: day and hanging leaves                |
| shrine | `shrine-front`       | 1.2      | 1420    | 0      | dark cones and folds in the corners                     |
| deep   | `deep-far` (plate)   | 0.1      | 480     | 0      | the wall as haze, a little cold light at its left       |
| deep   | `deep-columns`       | 0.4      | 700     | 0      | columns, mist, the second lake                          |
| deep   | `deep-fall-flow`     | with it  | 40 x 16 | x 260  | 152 tall: the white fall, a step lower in every frame   |
| deep   | `deep-near`          | 0.75     | 968     | 0      | the capped ledges, the rock mass and the sleeping bats  |
| deep   | `deep-mine`          | 0.76     | 968     | 0      | crystals, and the timber frame with its lantern         |
| deep   | `deep-front`         | 1.2      | 1320    | 0      | dark cones and folds in the corners                     |
| towers | `towers-sky` (plate) | 0.03     | 416     | 0      | evening, first stars, clouds lit from below             |
| towers | `towers-plain`       | 0.06     | 416     | 0      | the plain and the river's last shine                    |
| towers | `towers-five`        | 0.3      | 416     | 0      | the five towers, centres at 86, 138, 199, 257 and 296   |
| towers | `towers-near`        | 0.6      | 472     | -56    | frangipani trees and old walls at both sides            |
| towers | `towers-front`       | 1.15     | 472     | -56    | dark plants in both lower corners                       |

## How they are used

- `phnom-banan-scene-shrine.js` carries the cliff's layers on. The cave's own begin on the line -20 (the
  rock face of the cliff hides it) and end at 1302, half way down the fall: `within: [from, to]`, in px from
  the zone's left wall. `within` is ours, in `src/render/scene/layer-within.js`; see `changed-shared-files.md`.
- `phnom-banan-scene-deep.js` stands between its two rides: `cutOwnStart` and `cutAt: 1302`. Without the
  first its slow columns stood in the end of the shrine cave.
- Openings of `shrine-day` are over offsets 352 to 448 and 640 to 704. It moves with the road, so the hole
  in the roof must stay there too; if the roof moves, move `openings()` in `pb_layers_cave_shrine_near.py`.
- `shrine-niche` is the drip shrine of the hall. The dress piece `sh-niche` is the same thing: do not place
  both.
- Halos (`lights`) are in the picture's own columns and rows. Move them with the candles and lanterns.

## Weak

- From the hoist one sees three towers whole: the first stands behind the hoist's frame and the fifth
  partly behind the gate's house. Both are in the picture.
- The timber of `shrine-camp` and `deep-mine` is close in tone to the wooden things on the road.
- The sky has no large painted cloud, only thin bands.
- `deep-far` still shows small pale ledges in the haze; they are quiet, but there are many.
- The lake of the Deep is still but for the fall; its glints do not move in the layer.
- The Deep was looked at both before and during the bats' stream. The stream hides most of these layers.
