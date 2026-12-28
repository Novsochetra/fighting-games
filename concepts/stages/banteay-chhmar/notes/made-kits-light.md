# Made: the kits of the open zones and two back walls

`bc-baray`, `bc-bed`, `bc-cause`, `bc-sanct`, and the back walls `bc-baray-back` and `bc-cause-back`. All drawn in code, stone by
stone, in the colours of the paintings `tile-baray-*`, `tile-cause-*`, `tile-sanct-*`; no painting's grid is in them.

## Draw them again

```sh
cd concepts/stages/banteay-chhmar/scripts
~/flux3-env/bin/python bc_kits.py [baray bed cause sanct]
~/flux3-env/bin/python bc_kit_backs.py
```

The same pictures every run. One file a kit: `bc_kit_{baray,bed,cause,sanct}.py` (ramps and measures at the top). The parts come from
Neak Pean's `np_kit_*`; new here are `bc_kit_{earth,straw,clay,marks,lotus,mould,strands,ends,backs,openings}.py`.

## Pictures

| Picture         | Size                            | What                                                                                            |
| --------------- | ------------------------------- | ----------------------------------------------------------------------------------------------- |
| `kit-bc-*`      | 128 x 176                       | the atlas                                                                                       |
| `mat-bc-*`      | 768 x 96, `bc-sanct` 384        | tops, undersides, ledges, treads, sides                                                         |
| `fill-bc-*`     | 768 x 272, `bc-sanct` 384 x 256 | the wall in the world's own rows: row 184 is rise 0, so damp and tide lines stand at one height |
| `fringe-bc-*`   | as wide, at most 48 tall        | what hangs under every underside                                                                |
| `ends-bc-*`     | the fringe four times over      | its left end, right end, a run one block long, and the stone of an arch's spandrel              |
| `bc-baray-back` | 384 x 208                       | old laterite culvert, warm and dim, a niche with a small jar at column 58                       |
| `bc-cause-back` | 384 x 208                       | wet sandstone with day coming through corbelled slots at columns 21 and 49, then every 70 to 90 |

## How to use them

- **The cracked lake bed is a second top**: `materials: [[at(10), at(28), 'bc-bed']]` in the baray's map, over its bed (blocks 10 to 27).
  No map asks for it yet; without that line the bed wears `bc-baray`'s straw.
- **`bc-sanct`'s mouldings are tied to the world's rows**: they are right under a walk line at R 32 (row 152) and come round every 128 rows.
  At another height the top still carries its petals, but the bands under it start somewhere else. Its petals are one block wide, so a pier
  or a corner always ends on a whole one: keep piers on blocks.
- A back wall is laid from the **left end** of each back. A back 48 wide shows columns 0 to 48 only, one 80 wide shows the niche.
  Best 24 to 56 tall; over that `bc-baray-back` goes into the dark.
- `bc-cause-back` is not used by any map yet: the causeway's arches are open to the lake. It is for a bay that should be closed, for example
  `[at(53), at(57), 40, -24, 'bc-cause-back']`.
- Leave 24 or more under an arch's crown, or its hanging strip is cut to its tips.

## Two switches on these kits

Both are small hooks in the shared engine that do nothing for a kit without them (`changed-shared-files.md`, section 7).

- `ends: true`: the hanging strip runs along an arch in one curve (`strip-flow.js`), where it was cut at every step and left white slits.
- `snug: true`: a back wall is shaded and painted up to 8 px behind the ground beside a hollow (`strip-snug.js`), where a pale upright strip stood.

All seven kits of the mission ask for both; `bc-gallery`, `bc-yard` and `bc-heart` are the other kit builder's.

## Checked

- With the game's strip drawer: stairs of 8 and 16, a lone block, piers one block wide, ledges 8 to 32 thick, hollows, arches, long runs.
- In the real mission: baray at 60, 380, 560, 980; causeway at 60, 160, 520, 760, 900, 1000; sanctuary at 0 and 120.
- `test/unit/data/banteay-chhmar-kits.test.js`, `test/unit/render/tiles/strip-{flow,snug}.test.js`, and the older strip tests.

## Weak

- `bc-bed` was only seen with the strip drawer, not in the mission.
- On a curve the strip's stones lean with it, as they are drawn column by column. Steps of 16 rows in one block lean most: arches with
  steps of 8 look best.
- The shaded end of a pier one block wide is dark from top to foot; two blocks are kinder to the eye.
- For the maker of `bc-gallery-back`, `bc-yard-back` and `bc-heart-back`: seen at 15:58, nearly all their pixels had alpha 250, not 255, so the
  sky shows through a little and `banteay-chhmar-kits.test.js` fails on them. `warmed` in `bc_kit_shade_air.py` clips the alpha with the colours.
