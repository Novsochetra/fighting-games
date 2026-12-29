# Made: the cave kits and the summit kit

Pictures in `assets/backdrops/phnom-banan/`, drawn by `concepts/stages/phnom-banan/scripts/pb_kits_cave.py
[shrine] [deep] [summit] [backs]` (no argument: all). Nothing is random between runs: the same script gives
the same pixels.

| Kit         | Files                                       | Zone |
| ----------- | ------------------------------------------- | ---- |
| `pb-shrine` | `kit-`, `mat-`, `fill-`, `fringe-pb-shrine` | 3    |
| `pb-deep`   | `kit-`, `mat-`, `fill-`, `fringe-pb-deep`   | 4    |
| `pb-summit` | `kit-`, `mat-`, `fill-`, `fringe-pb-summit` | 5    |
| backs       | `pb-shrine-back`, `pb-deep-back`            | 3, 4 |

Sizes: kit 128 x 176, mat 480 x 96, fill 512 x 256, fringe 432 wide (39, 47 and 43 tall), back 512 x 224.
The three widths differ on purpose, so edge, wall and fringe never come round together.

## How they are laid

- The fill's rows are the screen's rows: row 0 is the screen's top, row 184 is rise 0, row 192 the water.
  Rows 176 to 196 are darker and damp in the two caves. Rows 224 to 255 are the roof's shade. Moving a
  zone's water off rise -8 leaves the damp band at the old height: change `WATER` / `RIVER` in the script.
- Shades are the theme's `kitShades`, amounts are in `phnom-banan-kits.js`, as the lead set them.
- Back walls: a zone's `backs` entry is `[from, to, top, bottom, 'pb-shrine-back']`. The picture starts at
  the wall's left end and stands on its foot, so the first column is 52 px in (shrine) or 38 px (deep). A
  wall of 80 px or more shows a whole column. No zone uses them yet.

## Where to change things

- `pb_kit_cave_matter` tones and noise, `_flow` flowstone, `_slate` broken beds, `_parts` corners and
  shade, `_atlas` the sheets, `_backs` the two walls.
- `pb_kit_shrine*`, `pb_kit_deep*`, `pb_kit_summit*`: ramps and wall in the plain file, edges in `_edges`
  / `_edge`, mantle in `_pad`, hanging things in `_fringe`, courses in `_wall`, plants in `_green`.
- The arena shows columns 392 to 512 and 0 to 264 of the summit's fill, rows 176 to 216. The noise seed 46
  in `pb_kit_summit.wall` was picked so that laterite carries that window; another seed may turn it grey.

## Weak

- Under low ledges only the last rows of a fringe show, so their tips start with a cut root.
- A roof that runs level for 100 px and more keeps a straight underside over its teeth in the shrine.
- The deep's hanging lumps are much alike under the low arches over the water.
- The summit's lotus band is even in places; its wear shows most where the edge is broken off.
- 16 px pillars in the shrine still look a little like stacked drums.
