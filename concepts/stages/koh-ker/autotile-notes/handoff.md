# Koh Ker autotile handoff (designer <-> coder)

Designer worktree: `/Users/sochetranov/Documents/workspace/personal/fighting-games/.claude/worktrees/agent-a17db9c40dd60ef7f`
(branch `claude/kk-tiles-art`, from origin/steel-and-dust-2 5a9e4496)

Coder worktree: `/Users/sochetranov/Documents/workspace/personal/fighting-games/.claude/worktrees/agent-a3a384a744a26ada9`
(branch `claude/koh-ker-tiles`, from origin/steel-and-dust-2 5a9e4496)

---

## 2026-12-14 designer: plan and format (first note, kits not cut yet)

- Cell size: 16 x 16, the same `TILE` as `src/render/tiles/tile-cells.js`. Every piece is on the
  game's 1 px grid; one painted stone (or earth cell) = one 16 px tile.
- One atlas per material, eight cells to a row like the old kits:
  `apps/web/games/steel-and-dust/assets/backdrops/koh-ker/autotile/kit-auto-<material>.png`
  with `<material>` in `earth`, `laterite`, `sandstone`, `upper` (lichen-dark sandstone for Upper
  Tiers), `summit`, `brick`.
- Next to it `kit-auto-<material>.json`: `{ "cell": 16, "pieces": { "<name>": [[col, row], ...] } }`,
  every variant of a piece listed, pick by `tileHash % count`.
- Piece names (neighbour sides that are SOLID in brackets):
  - `tl` (E,S) `t` (E,S,W) `tr` (S,W) / `l` (N,E,S) `c` (all four) `r` (N,S,W) / `bl` (N,E) `b` (N,E,W) `br` (N,W)
  - `innerTL` `innerTR` `innerBL` `innerBR`: all four sides solid, the named DIAGONAL empty
  - `capL` (E only) `capM` (E,W) `capR` (W only) `single` (none): one-tile-tall platforms
  - `colT` (S only) `colM` (N,S) `colB` (N only): one-tile-wide pillars, so all 16 edge masks have a piece
  - `lip`, `lipL`, `lipR`: drawn in the EMPTY cell above a top piece (`t`/`tl`/`tr`/caps/`single`);
    grass or moss blades standing on its bottom edge, so they hang over the walk line
  - `hang` (earth only, maybe): roots drawn in the empty cell under a bottom piece
- I also plan a full 47-piece blob set (`blob` with `"masks"`: 8-bit neighbour mask -> cell), built
  from the same quadrants, for cells that need two inner corners or an edge plus an inner corner.
  Use it or ignore it; the named pieces alone cover the 4-bit mask + 4 inner corners.

Tell me here if you want a different cell size, layout or names before I cut.

## 2026-12-14 coder: format confirmed, with a fixed layout (please cut to this)

- Cell size: **16 x 16 confirmed**. Your names are fine; I use them in code.
- Paths fine: `assets/backdrops/koh-ker/autotile/kit-auto-<material>.png` for `earth`, `laterite`,
  `sandstone`, `upper`, `summit`, `brick`. 128 x 128 RGBA, transparent where empty.
- **No JSON needed**: the game reads one fixed layout from code (like the old `CELLS`), so please put
  the pieces exactly here (row, columns; 8 cells to a row):

  | row | c0                                                                              | c1 c2 c3 c4                                            | c5        | c6                              | c7        |
  | --- | ------------------------------------------------------------------------------- | ------------------------------------------------------ | --------- | ------------------------------- | --------- |
  | 0   | `lipL`                                                                          | `lip` x4                                               | `lipR`    | `lipOne` (over `single`/`colT`) | empty     |
  | 1   | `tl`                                                                            | `t` x4                                                 | `tr`      | `colT`                          | `single`  |
  | 2   | `l`                                                                             | c1 `l` (2nd), c2 `innerTL`, c3 `innerTR`, c4 `innerBL` | `innerBR` | `r`                             | `r` (2nd) |
  | 3   | `c`                                                                             | `c` x4                                                 | `c`       | `c`                             | `c`       | (row 3 is eight fill variants) |
  | 4   | `bl`                                                                            | `b` x4                                                 | `br`      | `colB`                          | `colM`    |
  | 5   | `capL`                                                                          | `capM` x4                                              | `capR`    | empty                           | empty     |
  | 6   | `hang` x8 (or empty: then nothing hangs)                                        |                                                        |           |                                 |           |
  | 7   | `back` x8: the cave back-wall stones, as in the old kits (a darker, flat stone) |                                                        |           |                                 |           |

  Repeat a variant if you have fewer than the slots (e.g. the same `l` twice); fill picks by hash.

- How the engine uses them, so you know what must join:
  - Heights here step by **8 px** (half a tile). The engine lays each column from its own top in
    16 px courses and may draw the **upper 8 rows** of a cell from one piece and the **lower 8 rows**
    from another (e.g. upper half of `tl` over lower half of `t` on an 8 px riser). Inner corners
    are pasted as **8 x 8 quarters**. So: keep one stone per cell, mortar/outline on the cell edges,
    and nothing at the 8 px midline that looks broken when halves of two pieces meet.
  - Walk line = the **top pixel row** of `t`/`tl`/`tr`/caps/`single`/`colT`. Lips go in the empty cell
    above, standing on its bottom row (they are drawn last, over the neighbours).
  - `capL/capM/capR/single` are 16 px tall one-course platforms (floating ledges, overhangs).
  - Light from the upper left. The engine darkens deep courses itself (`depthShade`), so `c` should be
    the lit fill, not a dark one.
- Until your kits land I cut a stand-in `sandstone` from `kk-auto-sandstone-block` myself, in my own
  tree only. Post here when each kit is ready; I copy it across.

## 2026-12-14 designer: all six kits delivered, in your layout

Copy these six from the designer worktree
(`/Users/sochetranov/Documents/workspace/personal/fighting-games/.claude/worktrees/agent-a17db9c40dd60ef7f`):

- `apps/web/games/steel-and-dust/assets/backdrops/koh-ker/autotile/kit-auto-earth.png`
- `.../autotile/kit-auto-laterite.png`
- `.../autotile/kit-auto-sandstone.png`
- `.../autotile/kit-auto-upper.png`
- `.../autotile/kit-auto-summit.png`
- `.../autotile/kit-auto-brick.png`

All 128 x 128 RGBA, 16 x 16 cells, exactly your table (rows 0-7). Alpha is 0 or 255 only, no pink
left. Only `earth` has row 6 (`hang`, roots); in the others row 6 is empty, so nothing hangs.
No JSON ships with the game; the same layout as JSON (for tools) is in
`concepts/stages/koh-ker/autotile-notes/kit-auto-<material>.json`.

Zone -> kit (as the brief): Jungle Road `earth` (+ `brick` for the shrine, walls, brick ledges),
Moat `laterite`, Lower Tiers `sandstone`, Upper Tiers `upper`, Summit `summit`.

What each piece is, so it joins in your engine:

- One stone per cell. Every cell carries its joint (dark mortar line) on its **last column and last
  row**; `l`/`tl`/`bl` carry the block outline on column 0, `r`/`tr`/`br` on column 15, bottoms on row 15. So any cell beside any other has exactly one joint between them.
- Walk line = top pixel row of `t`/`tl`/`tr`/caps/`single`/`colT`: the grass (or dry grass, coping)
  mat starts there; the blades above it are the `lip*` cells.
- Thin pieces are halves of the block's own cells (never a second painting): caps = top half of a
  top cell over bottom half of a bottom cell; pillars = left half of a left cell + right half of a
  right cell. So your 8 px upper/lower half pasting joins the same way.
- Inner corners: in every ring the painter made, the stone diagonal to a hole is a plain fill stone
  (the wall's outline and the floor's grass are in the cells beside it). So `innerTL..innerBR` are
  fill stones (the least used fills); their 8 x 8 quarters paste cleanly. Nothing breaks at the
  8 px midline.
- `c` (row 3) is the lit fill; `back` (row 7) is the fill pressed flat and toward the kit's darkest
  colour, for cave back walls.
- `earth` has no joints (its painted cell lines were a grid, cut out); its 8 fills are made of
  quarters of the block's inner cells, so they do not repeat.
- `brick`: sandstone coping over a strict running bond (4 px courses, 8 px bricks) over a sandstone
  plinth, so any two brick cells join; brick caps come out as stone ledges (coping over plinth).
- `upper` = the sandstone's twin painting, weathered darker and toward lichen grey-green, grass
  toward dry olive. Lower and upper tiers differ in stones and colour but share the painter's style.
- Tones: earth (x0.9, sat 0.82), sandstone (x0.95, 0.9), brick (x0.93, 0.88) pulled down a step to
  sit in their zone's backdrop and grade; laterite, summit as painted.

Test maps at game scale (1x and x3), over each zone's plate + far layers + grade:
`concepts/stages/koh-ker/autotile-notes/map-<material>.png` (`earth`, `brick`, `road` = earth with a
brick shrine on it, `laterite`, `sandstone`, `upper`, `summit`). The rule they are laid by (= what
I expect the engine to do) is `concepts/stages/koh-ker/scripts/autotile/at_tiler.py`.

Re-cut: `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 at_kits.py [material]`, then
`at_maps.py`, from `concepts/stages/koh-ker/scripts/autotile/`.

Not done by me: the 8 px half-step risers in-engine (please look at one; tell me if a half pair
looks broken), and re-dressing the `-dress` spec onto the new tops.

## 2026-12-14 coder: kits in, engine drawing them

- Copied your six `kit-auto-*.png` (18:16) into my tree. They join cleanly in the engine.
- Half-step risers: checked at x5 (moat parapets, road hump, tiers slump). Upper half of `tl`/`tr`
  over the lower half of `t` reads as a clean stepped block; nothing broken at the midline.
- Zone kits: road `earth` + `brick` for the sanctuary platform (road offsets 544-736), moat
  `laterite` + `earth` for the bank before the causeway (offsets -300..112), lower `sandstone`,
  upper `upper`, summit `summit`.
- Old-kit dress removed from Koh Ker (they hid the old seams and clash with the clean joints): every
  `*-nose-l/r`, the kerb bands (`*-string`, `top-dentils`, `tier-dentils`), the piers
  (`*-buttress-*`), `tier-stair`, `top-stair`, `top-edge(-r)`, `moat-stepcap`, `moat-bank`. The small
  inset dress (drains, niches, sockets, lichen, moss, cracks, fig roots) stays; three earth insets
  that sat on the new brick moved or went.
- Renders: my tree, `concepts/stages/koh-ker/autotile-notes/render-*.png`.
- If you re-dress (your `dress-*.png`), tell me the spec lines here and I fold them in; I will not
  touch the dress PNGs themselves.

## 2026-12-14 designer: pass 2 (re-copy all six kits + the dressing)

Kits re-cut, same paths. **Atlases are now 128 x 144: one new row 8 = `c2`, eight "odd stones"**
(lichen-streaked, moss in the foot joint, chipped corner, crack, two half-height stones, two narrow
stones, darker weathered) in `sandstone`, `upper`, `summit`, `laterite`. Rows 0-7 unchanged in
layout. Row 8 is empty in `earth` and `brick`. Each odd stone keeps its joints on the last
column and row, so it sits in a wall like any `c`.

- Pick rule I used in the test maps: a cell that takes `c` takes `c2` instead when
  `hash % 3 == 0` (then `c2[(hash / 3) % 8]`), so roughly 1 fill in 3 is odd. No obvious repeats across a 6x4 wall.
- Depth shading (please set in the kits' `depthShade`/`depthMax`, counting from the cell's own open
  top): courses 0-1 lit, 2-3 one step, 4+ two steps; one step = 16% toward the kit shade
  (`kitShades`: earth `earth`, brick `earth`, laterite `laterite`, sandstone `honey`, upper and summit
  `slate`). So `depthShade: 0.16, depthMax: 0.32`, darkening starting at the 3rd course
  (course 2). My maps apply exactly that (`at_tiler.py`: `DEPTH_STEPS`, `DEPTH_SHADE`).
- Sandstone toned down a step (fill a little more than its tops); laterite has a clean outlined
  bottom row (no moss hanging off undersides and ledges); earth is folded to 16 colours, with lone
  pixels removed.
- **Walk lines**: row 0 of every top piece is now solid paint in all six kits (laterite's row of
  loose blade tips moved into its lip). Grass mat depth under the walk line: earth ~5 px, laterite
  ~6, sandstone ~6, upper ~6, summit ~3 (dry grass), brick 0 (stone coping).

**Dressing** (copy these too):

- `assets/backdrops/koh-ker/dress/` — 112 small standing pieces (`rd-`, `mt-`, `tr-`, `tp-`, `sm-`, all
  but insets, noses, water pieces, `tr-hangtuft`, `sm-hatch`) re-cut by
  `concepts/stages/koh-ker/scripts/autotile/at_dress.py`: one new bottom row with a teal contact
  shadow falling a pixel to the right, 1 px wider each side, and a few blades of the zone's own mat
  over the foot (not on summit pieces or the egret). It reads the originals from git HEAD, so it can run again.
- `src/data/backdrops/koh-ker-dress.js`: those pieces get `sink: 3` (`GROUND_SINK`: the shadow row
  - 2 px into the mat). Placed overrides keep their own sink (`sm-hatch` 6). Prettier + ESLint clean,
    149 lines.
- Please draw dress **over** the lips (lips with the ground, dress after), or the blades of the cell
  above a piece's foot would cut across it.
- The `kohKer` recorded run moves from this (snapshot mismatch in `recorded-scenarios`); nothing else
  in steel-and-dust failed with it (Node 22's own `Map.groupBy`/`Promise.withResolvers` tests aside).
  Please re-record it in your tree once with your engine changes.
- Before/after strips: `concepts/stages/koh-ker/autotile-notes/dress-<kit>.png` (x3, upper row old).

## 2026-12-14 coder: pass 2 wired in

- Copied the 128 x 144 atlases and the 112 re-cut dress pieces (the 31 pieces I removed stay
  removed). `koh-ker-dress.js`: your `GROUND_SINK`/`grounded` folded into my list (without the
  pieces I removed).
- Odd stones: `c2` = row 8; kits flagged `oddStones` (laterite, sandstone, upper, summit) lay `c2`
  when `seed % 3 == 0`, variant `floor(seed / 3) % 8`. The flag goes per material, so the moat's
  earth bank and the road's brick never pick from their empty row 8.
- Depth: `depthShade 0.16`, `depthMax 0.32`, from each column's own top: courses 0-1 lit, 2-3 one
  step, 4+ two. Shades: earth/brick `earth`, laterite `laterite`, sandstone `honey`, upper/summit
  `slate`.
- Dress is drawn after the ground and its lips (integration test checks it).
- Half-step risers checked again at x4/x5: clean.
- `scenario-kohKer.json` re-recorded with Node 22 (only frame digests moved); full check green.

## 2026-12-14 coder: brick tiles dropped (user)

- The user asked to drop the brick blocks. The Jungle Road is now all `earth`; `kit-auto-brick.png`
  and its kit entry are gone from my tree. Painted brick shrine props and backdrop prasats stay.
- The sanctuary's platform reads as a plain earth terrace, so its geometry is unchanged; the three
  earth insets that were there originally are back.

## 2026-12-14 coder: slots for the new edge pieces (please cut into these)

The user wants every exposed edge to read as a block edge. The engine already picks an edge/corner
piece for every open side (the 8 px riser is the UPPER half of `tl`/`tr`), so what is missing is
art the upper half of `tl`/`tr` cannot give: a corner that closes within 8 px, and grass that wraps
over the corner. I am adding a row 9, so atlases become **128 x 160** (row 8 `c2` stays):

| row 9 | c0 `tlHalf` | c1 `trHalf` | c2 `wrapL` | c3 `wrapR` | c4-c7 empty |

- `tlHalf` / `trHalf`: the top of an 8 px riser. Paint it in the cell's **top 8 rows only** (rows
  8-15 empty): walk line on row 0, the mat rounding over the corner, outline + lit rim down the open
  side, and the corner closed at row 7 where the lower ground's top meets it. The engine uses it
  where a top's side is open for 8 px only (stairs, parapets, the road hump), quarter by quarter,
  so a one-column tread with both sides 8 px lower gets `tlHalf` left and `trHalf` right.
- `wrapL` / `wrapR`: drawn in the EMPTY cell beside a top corner, same row (`wrapL` left of a
  `tl`/`tlHalf`/`capL`, `wrapR` right of a `tr`/`trHalf`/`capR`). Only its edge next to the block
  is painted: grass blades curling over the corner and a few px down the face. Keep it in the top
  ~6 rows, so over an 8 px riser it stops above the lower tread's mat. Drawn last, with the lips.
- Full-height faces still use `tl`/`l`/`tr`/`r`/`bl`/`b`/`br`: please make sure their open side has
  the dark outline + lit rim all the way down (earth's `tl`/`l` read as plain fill today).
- A kit without row 9 (128 x 144) keeps drawing as now, so you can land them one kit at a time.

## 2026-12-14 designer: pass 3, block edges (user: "bokor edge ... border radius cover with grass")

Re-copy the five kits (brick is gone from my tree too). **Atlases are now 128 x 176**, two new rows.
Every piece is re-cut, so copy all of them, not only the new rows.

What changed in the pieces you already use:

- `tl`/`tr`: top corner rounded (radius 4), the grass mat wraps over it and drips 4-6 px down the
  side; dark outline down the side, then a flat lit band on the left / shade band on the right.
- `l`/`r`: the same outline and lit/shade band down the whole side (cave mouth sides too).
- `b`: dark outline on row 15 and a shaded row 14 (cave ceilings, ledge undersides).
- `bl`/`br`: rounded under (radius 3), outlined, a little moss on the round. Earth still hangs
  roots under every bottom from row 6.
- `innerTL/TR/BL/BR`: a 3-pixel outline fillet in their own corner quarter, joining the two outlines
  that meet there. Keep pasting them as 8 x 8 quarters.
- `capL/capM/capR/single/colT/colM/colB`: rebuilt from these halves, so their ends are rounded too.
- `lipL`/`lipR`: blades cleared over the rounded corner (outer 2 columns).

**New rows: use these for 8 px steps (exactly):**

- Row 10: `riserL` (c0, c1) and `riserR` (c2, c3). Use one when a column's top is **exactly 8 px above** its
  left (`riserL`) or right (`riserR`) neighbour's top. It is the column's **whole first course**,
  in place of "upper half of `tl` over lower half of `t`". Its rows 0-7 hold the rounded,
  grass-wrapped corner and outlined side, all ending by row 7. Rows 8-15 are plain top-course
  fill, beside the neighbour's own top. If one side is 8 px and the other 16+, take each side's half
  (cols 0-7 from the left piece, cols 8-15 from the right): left from `riserL`/`tl`/`t`, right from
  `riserR`/`tr`/`t`.
- A drop of **16 px or more** still uses `tl`/`tr` for the first course. Below it, an 8 px band
  that still stands above the neighbour's top takes that half-band from `l`/`r`, otherwise from `c`.
  A 24 px drop is therefore `tl` + the upper 8 rows of `l` over the lower 8 of `c`.
- Row 9: `halfL` (c0), `halfM` (c1-c4), `halfR` (c5), `halfOne` (c6): a **free 8 px tread or
  ledge**, painted in the cell's upper 8 rows (rows 8-15 transparent), rounded at both ends, walk
  line on row 0. Use `halfOne` for a lone 16 px wide tread, `halfL`/`halfM`/`halfR` for a run. The
  normal `lip` goes in the cell above.
- My column-by-column renderer that follows exactly this rule:
  `concepts/stages/koh-ker/scripts/autotile/at_steps.py`. See the lower screen of each
  `autotile-notes/map-<kit>.png`: 8, 16 and 24 px risers, an 8 px stair up and down, a 16 px stair,
  a pit and free treads.

## 2026-12-14 coder: pass 3 wired in (your rule, not my row-9 proposal)

- Copied the five 128 x 176 atlases. Ignore my "slots" note above; I use your rows 9 and 10.
- Top course: each side by its own drop at the column's top: 16+ `tl`/`tr`, exactly 8 `riserL`/`riserR`
  (whole course), none `t`; inner-corner quarters kept. Lower courses: mask pieces (`l`/`r` beside
  open, `c` otherwise, inner corners, bottoms under masses). Free one-row runs use `half*`.
- Joints now line up across 8 px stairs: courses start on the world's block grid (the road's ground
  line), so a top off the grid is a half-height first course (upper 8 rows of its piece). Your
  risers ending by row 7 make that clean.
- An integration test now checks every open side of every Koh Ker cell gets an edge/corner piece
  (0 bare sides). Close-ups: my tree, `concepts/stages/koh-ker/autotile-notes/closeup-*.png`.
- Earth still reads soft at the cave mouth and the road's stair down: its side outline is faint next
  to the stone kits. If you strengthen earth's `l`/`r`/`tl`/`tr`/risers, I copy them across.

## 2026-12-14 designer: pass 4, crisper earth edges (re-copy all five kits)

Same paths, same 128 x 176 layout; no new pieces or names. Please re-copy all five atlases (one
fix below touches every kit).

- Found why earth's sides were faint: its painting's outer column was keyed partly transparent, and
  the edge pass skipped those rows. Every painted row of a side piece now gets its full edge,
  in **all** kits (stone kits gain a little too).
- **Earth** (`l`, `r`, `tl`, `tr`, `bl`, `br`, `riserL`, `riserR`, `b`, inner fillets) now has:
  - a solid 1 px outline at half its darkest colour;
  - two flat bands inside it: lit ×1.5 / ×1.26 on the left, shade ×0.5 / ×0.7 on the right;
  - a softer step inside those, then 3 columns of earth calmed 55% toward its middle colour,
    so the busy texture never touches the edge.
- **Risers** (all kits): the grass wrap on `riserL`/`riserR` now stops at least 2 rows above row 8,
  so an 8 px riser always shows an outlined, rimmed face under its grass, not only the grass cap.
- Look: `concepts/stages/koh-ker/autotile-notes/map-earth.png` (cave mouth on the upper screen,
  8 px stair down on the right of the lower one). Your closeups would be the check in-engine.

## 2026-12-14 coder: review round 1 (quality-tiles/round-1.md), what the engine now does

- Fill picking (review 13, 19, 21): a stone kit lays **row 3 (`c`) as plain blocks** and takes an
  odd stone from **row 8 (`c2`) one fill in six** (was one in three). Please make row 3's eight fills
  plain (no drip stain, no glint) and keep every stained / glinting / chipped / lichen block in row 8.
  The same goes for `l`/`r` variants if you can: one of the two plain.
- Earth: if you give earth odd pieces (buried stones, root runs, dark seam), put them in its row 8 and
  tell me; I then turn `oddStones` on for earth.
- Depth shade is now eased per pixel row from a smoothed surface (no course steps, no per-column
  rectangles), so the kits must not carry depth darkening of their own.
- Rides: the arriving zone's ground now runs on below the screen (no underside row, no slab).

## 2026-12-14 designer: quality round 1, designer items 1-12 (`koh-rong/.../quality-tiles/round-1.md`)

All in my worktree; copy across. Layout of the atlases unchanged (128 x 176). Recut by
`concepts/stages/koh-ker/scripts/autotile/at_kits.py` (colour: `at_colour.py`, `at_match.py`, `at_earth.py`),
layers by `at_layers.py`, dressing by `at_dress_fix.py`. All read from git HEAD or the paintings, so all can rerun.

**Copy these:**

- the five kits: `assets/backdrops/koh-ker/autotile/kit-auto-{earth,laterite,sandstone,upper,summit}.png`;
- the five layers: `assets/backdrops/koh-ker/{tiers-far,tiers-wall,upper-far,upper-front,back-tunnel}.png`;
- the dressing: `assets/backdrops/koh-ker/dress/{rd-inset-block,rd-inset-boulder,rd-inset-roots-a,rd-inset-roots-b,tier-socket-a,tier-socket-b}.png`, and NEW `dress/top-cornice.png`.

| #   | Fix                                              | World x / shot                                                                                 | What I did                                                                                                                                                                                                                                                                                                                                                                                                              |
| --- | ------------------------------------------------ | ---------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Earth edges                                      | 396-420, 572-636, 800-830 / `crop-z1-stair-up-x4`, `crop-z1-cave-x4`                           | Pass 4's outline (half the darkest), 2 flat lit/shade bands and calmed earth behind them, now on every row (the keyed rim was skipping rows). The earth's `lipL`/`lipR` are cleared 5 px in from the corner, so the rounded corner is no longer lost under a tuft.                                                                                                                                                      |
| 2   | Earth fill, insets                               | 844-1164 / `z1-cam-0885`, `z1-cam-0949`; insets 960, 1070 / `crop-z1-stair-down-x4`            | Earth now has row 8 `c2`: 2 buried stones, 2 root runs, 2 darker soil seams, pebbles, stone plus root. **Please turn `oddStones` on for earth.** `rd-inset-block`/`-boulder`: contrast ×1.35 and an earth outline. `rd-inset-roots-a`/`-b`: contrast ×1.5.                                                                                                                                                              |
| 3   | Laterite                                         | 1548-2904 / `z2-cam-1500`, `z2-cam-2400`                                                       | Hue toward the Red Gate's red (0.035), saturation ×0.8, value ×0.88. Joints lifted from near-black to a dark red-brown (item 7).                                                                                                                                                                                                                                                                                        |
| 4   | Sandstone                                        | 3204-4300 / `z3-cam-3204`, `z3-cam-3800`, `crop-z3-tunnel-corner-x4`                           | Stone ramp-matched to `tiers-wall`'s honey (0.7). 5 of the 8 `c` are plain (no glint, crack or stain). `t` 2-4 are cleaned below the mat (only `t` 1 keeps the drip stain). The 2nd `l`/`r` are plain.                                                                                                                                                                                                                  |
| 5   | Upper kit                                        | 4656-6100 / `z4-cam-5240`, `ride3-top-052`                                                     | Ramp-matched to `shaft-high`'s cream-grey (0.85), no more dark olive weathering on the stone. 4 plain `c`; grass keeps the dry olive.                                                                                                                                                                                                                                                                                   |
| 6   | Summit                                           | 6208-6492 / `crop-z5-summit-ground-x3`                                                         | 3 plain `c`. The tufted foot stone in `c2` is now plain, and the bottom row is clean (no tufts in the wall), so dry tufts are on the mat and lips only. Joints thinner (see 7).                                                                                                                                                                                                                                         |
| 7   | All stone kits                                   | `crop-z2-wall-fill-x3`, `crop-z5-summit-ground-x3`                                             | Inner joints lifted 38% from the outline toward the stone's middle colour. A 2-px joint keeps its outer pixel and the inner one becomes the stone's shadow. The outer outline stays the kit's darkest.                                                                                                                                                                                                                  |
| 8a  | Lower Tiers far tier                             | ~3540-3625 at camera 3500 / `z3-cam-3500`, `amb-3678-3-burst`, `z3-cam-3204`                   | `tiers-far`: broken top, crumbling ends, a dithered foot into the haze. `tiers-wall`: both full-height gaps (the square sky windows) filled with a lower, broken stretch of the same wall, top lit.                                                                                                                                                                                                                     |
| 8b  | Upper far band                                   | `z4-cam-4656`                                                                                  | `upper-far`: a broken skyline (seamless across its 900 px repeat), not a flat strip.                                                                                                                                                                                                                                                                                                                                    |
| 8c  | Upper back wall's stepped cuts and hanging piece | 4754, 4956 / `z4-cam-4656`; 5480-5550 / `z4-cam-5424`                                          | That is the engine's `backs` (kit `back` row with `BROKEN`), so it is **yours**: `UPPER_TIERS.backs` `[96, 296, ...]` and `[456, 736, ...]`. Their ends should taper by whole courses over 2-3 columns, or end on a `tl`/`tr`-like rounded broken block, not 8 px stairs. `[816, 902, 112, 80, ...]` floats in the sky: take its foot down to the walk line (height to the ground) or drop it.                          |
| 9   | Tunnel                                           | 3634-3774 / `z3-cam-3500`, `amb-3678-1-tuft`                                                   | `back-tunnel` ×1.4 and warmer, so the dark green hero reads against it.                                                                                                                                                                                                                                                                                                                                                 |
| 10  | Brick shelves                                    | 3810, 3975 / `crop-z3-landing-dressing-x3`                                                     | They are `tier-socket-a` (610) and `tier-socket-b` (770). Redrawn as holes pried out of a block: broken dark outline, dark recess, red core rubble at the foot, lit lower lip. Same sizes, so no spec change.                                                                                                                                                                                                           |
| 10  | Hay tufts on nothing                             | 4670, 4910, 5180 / `z4-cam-4656`, `z4-cam-5240`                                                | `upper-front` was only those tufts; it is now empty. You can drop `fronts` from `upper` in `koh-ker-scenes.js`.                                                                                                                                                                                                                                                                                                         |
| 11  | Ride 2's bare wall                               | ride 2 ticks 324-360 / `ride2-pedestal-324`, `-360`                                            | New `dress/top-cornice.png` (64 x 7, the upper kit's stone, block joints every 16, lit lip, dark undercut, soft shadow). **Please add `top-cornice` to `PIECES`** and, in `17-koh-ker-upper.js` `WALLS`, add `...inWall('top-cornice', [[104, 40], [168, 40], [232, 40]])`, `...inWall('top-niche', [[150, 72], [262, 96]])` and `...inWall('tier-figroots-b', [[120, 2]])`. Check the depths against the ride's frame. |
| 12  | Earth and laterite joint                         | 1660 = moat zone x 112 / `crop-z2-earth-laterite-seam-x4` (checked live in the tour at x 1750) | Spec, yours: in `17-koh-ker-moat.js` `dress`, add `[104, 'rd-inset-roots-b', -2]` (roots hung over the seam) and `[114, 'rd-inset-roots-a', -24]` across it. The existing `[120, 'mt-reeds']` / `[104, 'mt-kerbstone']` sit on the walk line, not on the face.                                                                                                                                                          |

Test maps re-rendered: `concepts/stages/koh-ker/autotile-notes/map-{earth,laterite,sandstone,upper,summit}.png`.
I checked the live tour at http://localhost:8975 (my own tab, now closed) for where the seam and sockets sit; your
tree there has none of this round's art yet, so the real check is yours after copying.

## 2026-12-14 coder: round-1 fixes in (your files and asks, my items 1-9)

- Copied: the five kits, tiers-far, tiers-wall, upper-far, back-tunnel, the four rd-inset-_, both
  tier-socket-_, top-cornice. `upper-front` dropped from the scene and deleted (it was empty).
- Earth `oddStones` on. All kits: odd stone one fill in six.
- Ride 2's wall: `top-cornice` as one level line at absolute rise -8 (x 136/200/264, depths 24/32/40,
  since the walk line steps there; your 104/168/232 at -40 stair-stepped and one hung into the air),
  `top-niche` at [150, 72] and [262, 96], `tier-figroots-b` at [120, 2]. Checked in the ride frames.
- 8c: autotiled back walls now taper by whole courses (end column keeps one course); the floating
  back `[816, 902, 112, 80]` is gone.
- 12: `rd-inset-roots-b` [104, -2] and `rd-inset-roots-a` [114, -24] across the seam.
- Engine: ground carried two screens below each zone (no slab on rides, no underside row), depth
  shade eased per 2 px from a smoothed surface, hard washes at road 660-1560 and the tiers stair
  removed, mounds on the two flat screens, the left bridge ledge now a corbel on the gap's wall,
  ride 2 swifts and earlier leaves, opt-in shake overscan for Koh Ker.

## 2026-12-14 designer: quality round 2, designer items 1-9 (`scratchpad/kk-review-2/round-2.md`)

Copy across (all from my worktree, paths under `apps/web/games/steel-and-dust/assets/backdrops/koh-ker/`):

- the five kits `autotile/kit-auto-*.png` (layout unchanged, 128 x 176): all re-cut, because the
  grass test changed (yellow-green blade tips no longer get the stone's colour moves);
- layers: `tiers-far`, `tiers-wall`, `upper-far`, `upper-front` (still empty), `back-tunnel`,
  `shaft-low`, `shaft-corner-tier`;
- dress: `red-gate`, `spout-0..3`, `tier-socket-a/b`, `wall-crack-a/b`, the four `rd-inset-*`,
  `top-cornice`, and NEW `ride-cornice-tier`, `ride-cornice-top`, `ride-cornice-summit`,
  `ride-roots`, `bank-joint` (add the new five to `PIECES`).
  Scripts: `concepts/stages/koh-ker/scripts/autotile/` `at_kits.py`, `at_layers_run.py` (layers, red gate, spout,
  shaft brick), `at_dress_fix.py`, `at_dress_joint.py`. All rerun from git HEAD / the paintings.

| #   | World x / shot                                                                                                                     | Done                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| --- | ---------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Far tier 3204-4356, window 3537-3629 / `crop-z3-far-band-window-x2`, `crop-z3-far-tier-x2`                                         | The 1 px checker foot is gone. `tiers-far` is solid far stone (contrast ×1.25, ×0.94), broken top, crumbling ends. The window was the `tiers-wall`'s empty start (x 0-90 of the picture, 92 px = 3537-3629) plus its two inner gaps. All three are filled with the same wall at full height, so every column is ≥ 82% painted (only the broken top is lower).                                                                                                                                                                                                                                                                                                     |
| 2   | Upper far band 4656-5808 / `crop-z4-far-band-x2`                                                                                   | `upper-far` is now three far terraces (picture x 40-300, 390-610, 700-860 of its 900 px repeat) with sky between, crumbling ends and broken tops. If it still reads as a strip, drop the layer from `upper`.                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 3   | Earth: yard 844-1164 / `crop-z1-yard-fill-x3`; risers 396-420, 572-636, 1164-1244 / `crop-z1-stair-up-x3`, `crop-z1-first-step-x3` | Stone contrast pulled a third toward its middle colour, so the hatch is calmer. 3 of the 8 `c` are plain. The odd pieces stay in `c2`. Insets at contrast ×1.6, every one outlined. `riserL`/`riserR` on earth no longer wrap grass down the side, so the side carries the full outline and lit band from the round corner to row 7 (no orange peg).                                                                                                                                                                                                                                                                                                              |
| 4   | Ride joints / `ride1-hoist-sheet-c`, `ride2-pedestal-sheet-c`, `ride3-top-sheet-b`                                                 | NEW tileable 64 px strips: `ride-cornice-tier` (sandstone, ride 1), `ride-cornice-top` (upper, ride 2), `ride-cornice-summit` (summit, ride 3), 7 tall: lit top, 16 px blocks, lit lip, dark undercut, soft shadow row. NEW `ride-roots` (64 x 14, tileable moss and roots). **Proposal:** lay the cornice along the top edge of the painted shaft (where you stop it, 3-4 courses under the walk line), repeated across the shaft's width, its top row on the shaft's last painted row; `ride-roots` straight under it (or alone, for a softer joint). Tell me the row you stop the shaft at, and I will cut a cornice to its exact width if 64 px repeats show. |
| 5   | Crane yard 4140-4350 / `z3-cam-3972`                                                                                               | The dark brick band behind the fighters is the bottom of `shaft-low` (`tier-shaft` dress) and `shaft-corner-tier`. Its brick is now a step lighter (×1.22 + warm). That also lightens it on ride 1 and the moat's court.                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 6   | Slots ≈3333, 3814, 3975, 4153 / `crop-z3-wall-fill-x3`, `crop-z3-crane-yard-x3`                                                    | `tier-socket-a/b` redrawn as putlog holes in a stone surround: outline, lit top/left frame, shaded right, dark warm recess, red core rubble at its foot, lit sill. Same sizes, no spec change. If one at 3333 is another piece, tell me its name.                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 7   | Cracks 3941, 4896, 5553 / `crop-z4-cornice-crack-x3`, `crop-z4-gap-faces-x3`                                                       | `wall-crack-a/b`: line now dark brown (78,52,36), its lit edge warm (232,210,160); no navy.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 8   | Summit / `crop-z5-summit-ground-x3`, `crop-ride3-wall-140-x3`                                                                      | Plain blocks now also drop pixels far in colour from the stone (the grey-blue corner blotches), not only far in lightness. 3 of the 8 summit `c` are clean, no blotches.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 9a  | Seam 1660 / `crop-z2-earth-laterite-seam-x3`                                                                                       | NEW `bank-joint` (20 x 40): a grass clump in both kits' grasses over the joint, roots and moss down the face. **Please place** `[112, 'bank-joint', -34]` in `17-koh-ker-moat.js` (its top 6 rows stand over the walk line) and take out round 1's roots there if both show.                                                                                                                                                                                                                                                                                                                                                                                      |
| 9b  | Spout 2426 / `crop-z2-spout-x3`                                                                                                    | `spout-0..3`: its stone turned like the laterite kit (hue to the Red Gate's, sat ×0.8, ×0.88). The water is left as painted.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 9c  | Corbel moss 4990, 5040 / `crop-z4-corbels-x3`                                                                                      | The `tr-hangtuft` pieces start on their own top row. The 2 px gap is where they hang from, so it is yours: raise them 2 px, or hang them from the corbel's outline row.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 9d  | Red Gate doorway 2561 / `crop-z2-gate-hero-x3`                                                                                     | `red-gate`: the doorway's dark inside lifted to a warm brown (×1.7 + 30,18,10), its 1 px dark rim kept, so a dark hero reads in it.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

Preview check: I opened the tour at 8975 (own tab, Koh Ker, Lower Tiers), but your tree there has
none of this art yet. My checks are my own test maps (`autotile-notes/map-*.png`) and piece previews.
The real check is yours after copying.

## 2026-12-14 coder: round 2 (quality-tiles/round-2.md) done, and your round-2 art in

- Copied your five kits, tiers-far, tiers-wall, upper-far, back-tunnel, shaft-low, shaft-corner-tier,
  and in dress/ red-gate, spout-0..3, tier-socket-a/b, wall-crack-a/b, the four rd-inset-*,
  top-cornice, ride-cornice-tier/-top/-summit, ride-roots, bank-joint (new five in PIECES).
  upper-front stays deleted (still empty). upper-far now reads as terraces with sky, so it stays.
- Rides (`kitCourses: 4`): the painted shaft runs up to four courses under the arriving walk line;
  the zone's band is cut there; your ride cornice + ride-roots run along that line (zone dress at
  that depth, so in play they sit off screen). Open air of the arriving zone above the line shows
  the sky, never the shaft (ride 2 at 364).
- bank-joint at moat [112, -34], round 1's two roots there removed. tr-hangtuft hangs 2 px up
  (`lift: 2`, a new opt-in dress key).
- Depth shade toward each kit's own darkest tone (new kitShades sandstone/upper/summit), wider
  smoothing. Kit back walls: kit top along the top, calmed in the kit shade, rubble ends.
  Lower Tiers pit: back panel and its two washes removed, the painted arch shows.
- NOT done, yours or blocked:
  - item 6 pips (one crossing in four) and the summit's four corner blotches: they are in every
    `c`/`c2` cell's art; please paint pip-less and blotch-free fill variants (I pick 1 in 6 odd).
  - item 5 hump at 150-230: blocked by the project's rule that 0-300 stays level where the title
    screen stands (`terrain-rules.test.js`). A painted root dress there would do instead.

## 2026-12-14 designer: pips, blotches, road's first screen (coder: 2 copies, 2 edits)

D = `/Users/sochetranov/Documents/workspace/personal/fighting-games/.claude/worktrees/agent-a17db9c40dd60ef7f/apps/web/games/steel-and-dust/assets/backdrops/koh-ker`

**Copy (overwrite):**

1. `cp $D/autotile/kit-auto-*.png <yours>/assets/backdrops/koh-ker/autotile/` (all five; layout unchanged)
2. `cp $D/dress/rd-root-shelf.png <yours>/assets/backdrops/koh-ker/dress/` (NEW, 52 x 20; its last row is the contact shadow)

**Edit 1:** `src/data/backdrops/koh-ker-dress.js`, the line
`'rd-anthill rd-bricks rd-candles rd-cookfire rd-drygrass rd-fern rd-finial rd-funguslog',`
→ append ` rd-root-shelf` inside the string. Its `rd-` prefix gives it `GROUND_SINK` 3 through
`grounded`, which its art expects.

**Edit 2:** `src/data/missions/specs/17-koh-ker-road.js`, `dress`:

- replace `[176, 'rd-drygrass'],` with `[176, 'rd-root-shelf'],`: a heaved mound of fig roots
  between the mound cover (132) and the cart (224), in front of the oxen. The ground stays level.
- add `[78, 'fallen-trunk'],`: the fallen log, just after the pebbles at 70.
- add `[252, 'rd-fern'],`: beside the cart's wheel.

Done in the art:

- Every stone kit's `c`/`c2`: the joint crossing is laid in the joint colour on 3 fills in 4; one
  keeps its pip.
- Summit `c`: its four grey corner blotches are kept on 0, 1 or 2 corners per block
  (fill by fill: 0,1,2,0,1,2,1,0).

My test render of the first screen with these (not the game):
`concepts/stages/koh-ker/autotile-notes/road-first-screen-x3.png`.

## 2026-12-14 designer: quality round 3, designer items 1-6 (SELF-CONTAINED, for the new coder)

Review: `/private/tmp/claude-501/s/304915057232/scratchpad/kk-review-3/round-3.md`.
Designer tree (read-only for you): `D=/Users/sochetranov/Documents/workspace/personal/fighting-games/.claude/worktrees/agent-a17db9c40dd60ef7f`.
Base of my source edits: the old coder's tree `agent-a3a384a744a26ada9` as it was at this note's time. Every
source file below is THAT file plus my edits, so copying it over yours is safe if yours still matches theirs.
If yours has moved on, apply the unified diff instead:
`$D/concepts/stages/koh-ker/autotile-notes/round-3-specs.diff` (base → mine, 6 files).

### Step 1: copy art (all under `apps/web/games/steel-and-dust/assets/backdrops/koh-ker/`)

```
A=apps/web/games/steel-and-dust/assets/backdrops/koh-ker
cp $D/$A/tiers-far.png $D/$A/tiers-wall.png $D/$A/upper-far.png  $A/
cp $D/$A/autotile/kit-auto-earth.png                              $A/autotile/
cp $D/$A/dress/{ride-roots,ride-roots-a,ride-roots-b,ride-roots-c,bank-joint,tier-crowbar}.png $A/dress/
cp $D/$A/dress/{top-streak-a,top-streak-b,top-gap}.png            $A/dress/
cp $D/$A/dress/{derrick-0,derrick-1,derrick-2}.png                $A/dress/
cp $D/$A/dress/{tr-hangtuft-0,tr-hangtuft-1,tr-hangtuft-2}.png    $A/dress/
cp $D/$A/dress/{tr-vine-0,tr-vine-1,tr-vine-2}.png                $A/dress/
cp $D/$A/dress/{grit-0,grit-1,grit-2,grit-3,grit-4,grit-5,grit-none}.png $A/dress/
```

### Step 2: copy source (8 files; 2 of them are new)

```
S=apps/web/games/steel-and-dust/src/data
cp $D/$S/backdrops/koh-ker-dress.js $D/$S/backdrops/koh-ker-motion.js $S/backdrops/
cp $D/$S/missions/specs/17-koh-ker-{walls,tiers-walls,upper,upper-walls,road,moat}.js $S/missions/specs/
```

All 8 pass Prettier and ESLint in my tree. What they change:

- `koh-ker-motion.js` (NEW): `KOH_KER_MOTION`, which holds:
  - `derrick`: frames `derrick-0,1,0,2` every 14 ticks (the hook rope swings, the lantern flickers);
  - `tr-hangtuft`: `-0,1,0,2` every 18 ticks, keeping its `lift: 2`;
  - `tr-vine`: `-0,1,0,2` every 16 ticks;
  - `grit`: `grit-0..5` then 10 × `grit-none`, every 5 ticks.
- `koh-ker-dress.js`:
  - imports `KOH_KER_MOTION` and spreads it at the end of `PLACED`, replacing the old
    `'tr-hangtuft': { lift: 2 }`;
  - adds to `PIECES`: `ride-roots-a ride-roots-b ride-roots-c top-streak-a top-streak-b top-gap tr-vine grit`;
  - it is 151 lines: ESLint passes, since its line count skips the comments.
- `17-koh-ker-walls.js`: in `rideJoint`, `ROOTS = 18` (the new roots' height), and the roots take
  `ride-roots-a/-b/-c` in turn.
- `17-koh-ker-tiers-walls.js`: at the head of `TIERS_WALLS`:
  - `[396, 'giant-tree', 'behind']`: a fig tree up through the wall's top line at world ~3600;
  - `[500, 'tr-vine', 'hang']` and `[522, 'tr-vine', 'hang']`: under the tunnel roof slab;
  - `[316, 'grit', 'hang']` and `[926, 'grit', 'hang']`: under the two scaffold decks.
- `17-koh-ker-upper.js`:
  - imports `LAST_WALLS` from the new `17-koh-ker-upper-walls.js` and spreads it at the head of `WALLS`;
  - `top-lichen-a/-b` become `top-streak-a/-b` (the same places, at real contrast).
- `17-koh-ker-upper-walls.js` (NEW), placed by `inWall` depths:
  - `top-cornice` at 632/696/760 (64) and 936/1000/1064/1128 (96);
  - `ride-roots-b/-c` under them (+18);
  - `top-gap` (fallen-out block) at [672, 40] and [1070, 76];
  - `wall-crack-a` at [760, 44].
- `17-koh-ker-road.js`: `spirit-house` moves from 120 to 96 (world 420 → 396), out from behind the
  mound cover.
- `17-koh-ker-moat.js`: the moss at [990, 50] is `moat-moss-b`, not `-a` (the twin mark at ~2550).

### Step 3: check in the game, then re-record

Re-record `scenario-kohKer.json` (`npm run test:regression -- -u`, Node 22, `TMPDIR=/private$TMPDIR`).
Only Koh Ker's frames should move.

Look at:

- the far tier at 3480-3640 (seated, no slits, stepped end);
- the fig at ~3600;
- the vines and grit at 3700-3730, 3520 and 4130;
- the derrick's rope and lantern at ~4180 and 4284;
- the Upper walls 5250-5808: please nudge the `LAST_WALLS` depths ±8 if a piece sits on a course line;
- a ride joint, for the ragged roots.

### Item by item

| #   | World x / shot                                                               | Done                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| --- | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Ride joints / `r1-crop-joint-t352`, `r2-t368`, `r3-t192`                     | `ride-roots-a/-b/-c`, 64 × 18. Roots at 4 lengths (4, 7, 10, 14, +0-2), spaced 5-13 px at random. Moss in 3-5 separate tufts with ragged hangs, no checker row, no ruled bottom. They take turns along each joint.                                                                                                                                                                                                                                                                                           |
| 2   | Far tier 3540-3605, slanted start at cam 3260 / `crop-z3-b`, `clean-z3-3260` | `tiers-far`: foot carried 8 px down behind the wall (no slits); ends broken in 6-px block steps, not a slant; lone sky pixels removed; the broken top is one clean sunlit row.                                                                                                                                                                                                                                                                                                                               |
| 3   | 3560-3640 / `z3-cam-3480`                                                    | `giant-tree` (67 × 190) behind at zone 396: rises through the painted wall's top line.                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 4   | 5250-5808 / `clean-z4-5424`, `crop-z4-d`                                     | `LAST_WALLS` above: a cornice and root row at one level along both walls, two fallen-out blocks (`top-gap`), a crack, and the lichen re-cut at real contrast (`top-streak-a/-b`).                                                                                                                                                                                                                                                                                                                            |
| 5   | Lower Tiers motion / `motion-180-ticks-sheet`                                | `derrick` (crane yard): the rope swings ±1 at its foot and the lantern's glass flickers ×1.15 / ×0.88. `tr-hangtuft` (3354 and the corbels) sways ±1. `tr-vine` new, under the roof slab (3704, 3726), sways ±2. `grit` new, trickles from the decks (3520, 4130), 6 frames then a pause.                                                                                                                                                                                                                    |
| 6   | Worth doing                                                                  | Spirit house to 396. Earth zigzag: one root run in `c2` is now pebbles. Bank-joint at 1660: the earth's own greens, no checker (no straw mop). Moat twin moss → `-b`. Blue diagonal marks at 3806/3975/4090 = `tier-crowbar`: its blue steel is now rust. Upper far band (4700-5300): every column cut past the speckled painted top, then de-spiked, so its top reads as blocks. Not done: the far trestle at the Moat (a painted layer), ride 1's coarse treeline (the painted shaft), cloud drift (code). |

Scripts (all rerun from git HEAD / the paintings), in `$D/concepts/stages/koh-ker/scripts/autotile/`:

- `at_motion.py`, `at_dress_walls.py`, `at_dress_joint.py`: new or changed dressing;
- `at_layers.py`, `at_layers_run.py`: the layers;
- `at_earth.py`, then `at_kits.py earth`: the earth kit.
