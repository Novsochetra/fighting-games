# The ground kits and their cutter

A kit is what the game's strip drawer lays wherever a road is solid: a fill, a lip on top, corners and an
underside. **Here a kit is only what lies under the painting.** The stones one sees are painted pieces of the
zone, one picture for a long stretch, and the screen note of the zone (`rework/<zone>-screen.md`) wins wherever
it says something else than this file. A kit still shows where no picture lies over it: under the wall's ride
down, at a picture's edge, on a few undersides.

| Kit           | Lies under                                                                                                                                                     | Made by                                                                  |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| `pk-laterite` | the Laterite Road, the dike and the landing of the Dry Baray, the painted parts of the wall, the galleries and the moat: a plain fill with no top and no grass | `pk_laterite_kit.py`                                                     |
| `pk-bed`      | the Dry Baray's bed, behind its painted bank                                                                                                                   | `pk_bed_kit.py`                                                          |
| `pk-wall`     | the middle of the Outer Wall, and the courses he falls past at its end                                                                                         | `pk_wall_painted_kit.py` (stones of `../chatgpt/rework/wall-face-2.png`) |
| `pk-gallery`  | the galleries and the moat, outside their painted stretches                                                                                                    | `pk_gallery_kit.py`                                                      |
| `pk-court`    | the Garuda Court, under its painted floor                                                                                                                      | `pk_court_kit.py`                                                        |
| `pk-road`     | a short stretch behind the baray's bank (offsets 1112 to 1288)                                                                                                 | `pk_kit_road.py`                                                         |

A kit is four pictures in `G/assets/backdrops/preah-khan/`: `kit-` (corners, ends, steps), `fill-` (a wall that
repeats, 512 x 160), `mat-` (what lies on top) and `fringe-` (what hangs below). All but `pk-laterite` and
`pk-wall` are cut from a ChatGPT ground, `../chatgpt/pk-ground-*.png`, by one script each. Those scripts read the picture on
its own pixels, `~/ComfyUI-Shared/output/preah-khan-pixel/chatgpt/<name>-pixel.png`, about 512 wide: make it again with
Pixelize (`brief.md`, 6).

## Make and look

```bash
cd C/scripts
python pk_sheet.py pk-ground-wall <folder> 6   # the halved sheet with a ruler, and its pieces' boxes
python pk_kit_road.py                          # cuts the kit, refuses a hole, a seam, pink, a soft pixel
node pk_kit_preview.mjs --out <folder> --kits pk-road --sky pk-sky-road
```

The preview is the game's own strip drawer in headless Chrome on a test map (steps of 8 and 16, a pit, caves, ledges
of 1, 2, 3 and 6 cells, a bridge), at x1 and x3, with the hero and a raider. `--shade`, `--back` and `--depth` stand for the
kit's `shade`, `backTone` and `depthMax`; `--sky` is one of the Krea skies. No dev server is needed.

## The modules

All boxes are `(left, top, right, bottom)` on the **halved** sheet: read them off the ruled picture.

| File                 | Holds                                                                                                                                                                                       |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `pk_sheet.py`        | `sheet(name)`: keyed, folded, halved. `cut`, `pieces`, `ruled`                                                                                                                              |
| `pk_sheet_stones.py` | `stones_of(sheet, box, joints)`: whole stones by course; `sized` (an exact size, no streaks), `relit` (sun on the right, dusk left and under), `mended` (fewer holes), `grained`, `rounded` |
| `pk_sheet_wall.py`   | `Mason` (stones, short ones, big ones, thin patches, tones, seed) and `laid_wall(mason, width, courses)`: the seamless `fill-`                                                              |
| `pk_sheet_runs.py`   | `grass_of`, `chained` (a long run from parts), `topped` (a mat or a coping over stones), `teeth_of`, `relit_teeth`, `before` (the underside's depth), `sprig`, `planted`                    |
| `pk_sheet_edges.py`  | `side`, `quoin`, `foot_corner`, `snug` and `drooped` (an end of grass), `end_of`, `thin_course`, `crested`                                                                                  |
| `pk_sheet_crest.py`  | `edged`, `edged_ends`: the worn upper edge of a stone top, one row over the walk line, open at joints and chips, round at ends                                                              |
| `pk_sheet_broken.py` | `cluster` (whole broken stones that narrow downward, for a fringe), `in_dusk` (the same farther in), `plugged` (no speck of sky between them)                                               |
| `pk_sheet_cells.py`  | `atlas`, `mat`, `problems`                                                                                                                                                                  |
| `pk_sheet_tone.py`   | `graded` (calmer, darks to teal), `folded`                                                                                                                                                  |
| `pk_sheet_save.py`   | `save_kit(name, parts, fringe, grade)`                                                                                                                                                      |

## Cutting another zone

Copy `pk_kit_road.py` and change its numbers. `parts` is what `save_kit` asks for:

- `fill`: `laid_wall`, 512 x 160. Courses are 16 apart and `save_kit` turns them so that a joint lies on the walk line at
  rise 0: a step of 16 always starts a new course.
- `mat`, `top`: 32 rows, the walk line on row 16. `mat` is what lies on the ground alone (grass, sand, or a coping: cut the
  painted strip into parts at its joints, `chained` to 512); `topped(one course of stones, mat)` is `top`.
- `ledge` (32 rows), `foot` (16), `tread` (8), `sides` (128 a hand), `ends`, `risers`, `feet`, `tread_ends`, `lone`: see `edges()`.
  A kit may bring `nooks` (a cell a hand): what stands where a roof one course thick meets a wall, instead of a little dusk.
- `chained` needs parts whose ends lie on joints: for a coping or teeth use `overlap=0`; for grass 5.
- `is_straw` tells grass from red laterite by hue. On sandstone and sand it takes the stone too: cut those by their rows.
- Stones that are joined by a slanted joint are named: `stones_of(sheet, box, joints=[(row, column)])`. Print how many it finds a
  course and look.

Traps: a line repeated to make a stone taller streaks (`spread` shifts its grain); two dark holes side by side make a face
(`pits`); the drawer shows only the last 13 rows of a
fringe over a low floor (5 of them over the foot), so `foot` and `ledge` carry cobbles of their own, and whatever is in those 13 rows lies over
the ledge's face: roots alone, never a stone. The walk row may have no clear pixel, so a top that is to be uneven, or round at its ends, is made
so by the row over it (`pk_sheet_crest.py`).

## What to know of each

- `pk-laterite`: the same laterite as the painted road, no grass, no rims, never seen by itself.
- `pk-wall`: its fill is laid of whole stones of the painted wall, which one where is in `pk_wall_painted_kit_courses.py`.
  The cells of its coping, corners and foot are those of `rework/old/ends-right/`, turned to the brown of the painted shade.
  Its shade is painted, so `depthMax` is 0.
- `pk-court`: worn sandstone slabs on a laterite kerb over a wall of one laterite, painted stone by stone for the
  court's own columns (`pk_court_mural.py`). Its slabs are `pk_court_slabs.py`'s; paving, ends, sand and underside are in
  `pk_court_paving`, `_ends`, `_sand`, `_fringe`; 56 colours. Slab joints lie on the 16 px columns, so a ledge or a step always
  ends in a whole slab. The fringe is 37 tall: stones and corbels in rows 5 to 23, roots alone under them.
- `pk-gallery`: coursed grey-buff sandstone under worn paving on a band of lotus petals, corbels and pale fig roots.
  Modules: `pk_gallery_paving` (slabs, petals), `_wall`, `_under` (beam, corbels, roots), `_broken` (the stones between the
  corbels), `_ends`, `_litter`, `_tone`, `_roof`, `_roof_stones`, `_dress`. `depthParts` 4 is the steps of the shade across a
  tile; without it a tile has one.
  - A joint of the fill is a tone of its stones, a step darker, not ink (`settled` in `pk_gallery_mortar.py`).
  - The paving is 16 rows: a slab of 8, then petals of 8, so a step of 8 shows a whole slab and a ledge one course tall is
    a cornice. Slab joints lie on the 16 px columns, petals are 8 wide.
  - The wall's stones are fitted at the painter's size and halved after, so no line of a stone is laid twice (`Carver` in `_wall`).
- `pk-bed`: warm dry mud, a crust of pale curled plates on sunken clods, old floods of mud under it, one brown with a line of
  shells, dead reeds. `fill-` 512 x 160, `mat-` 1024 x 96, `fringe-` 512 x 32. Mud has no courses, so it is not laid by
  `Mason`: `pk_bed_quilt.py` lays pieces of the painting over each other and joins each along the line where the two are most
  alike, mostly a crack (pixels are chosen, never mixed). `pk_bed_torn.py` breaks an edge off along the cracks.
  `pk_bed_ground.py` holds the floods in their order, by world row. Its sheet is halved by `pk_bed_sheet.py`, not `sheet()`: its
  cracks are brown and thin, so they are found first, then it is halved.
- `pk-road`: laterite blocks, dry grass, roots.

**A roof that is walked is a deck picture, not a kit.** The drawer gives each 16 px column one kit from top to
bottom, so a roof laid as a block would turn the hall's floor under it to roof too. A deck picture has no such tie, and is
walked as any other:

```js
// the backdrop: walk row 1, as a line runs over the ridge
decks: { pkRoof80: { file: 'gallery/low-roof-west', walk: 1 }, pkRoof64: { file: 'gallery/low-roof-east', walk: 1 } },
// the zone
platforms: [deck(col, [24, 29], 80, { kind: 'pkRoof80', roof: true }), deck(col, [37, 41], 64, { kind: 'pkRoof64', roof: true })],
```

## What the drawer asks of a road

- Over a step of 8 a stone of the wall behind can be half height. Lay steps of 16 where nothing painted covers them.
- With 48 or less from floor to underside only root tips or cobbles show. A cave that is to show a rich fringe needs 64,
  best 72.
- A lone block one cell wide has a fringe with straight sides. Lay ledges of 2 cells or more.
