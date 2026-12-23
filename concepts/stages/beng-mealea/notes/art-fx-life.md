# Beng Mealea: review of the raw effect, life and loot paintings

Group: every `bm-fx-*` (19 files), every `bm-life-*` (6) and `bm-loot` (1). All 26 were opened at
full size, plus 2× to 4× crops where a detail mattered. Paintings:
`~/ComfyUI-Shared/output/beng-mealea/bm-{fx,life}-*_00001_.png` and `bm-loot_00001_.png`.
**Round 2 holds nothing of this group** (`~/ComfyUI-Shared/output/round-2/beng-mealea/` has 60 files,
none `bm-fx-*`, `bm-life-*` or `bm-loot`), so every asset has one take, and three have a second seed
from round 1 (`bm-fx-ap-glow-b`, `bm-fx-mist-low-b`, `bm-fx-shaft-cool-b`).

Sizes: 16:9 sheets are 1368 × 768, 21:9 sheets 1568 × 672. Every box below is `(x, y, w, h)` in
painting pixels of the full painting.

Scratch tests (may be cleared): `/private/tmp/claude-501/s/435537941025/scratchpad/understand/`

- `black_stats.py` (black level, pieces by brightness, edge touches), `edges.py` (mist left/right),
  `colours.py` + `where.py` (pink, purple, emerald pixels), `touch.py` (keyed pieces, joins, edges),
  `same.py` (repeated frames), `profile.py` (glow falloff), `reduce.py` → `reduced-life.png` (every
  life and loot piece shrunk to game size, ×6), `ribbon_try.py` → `ribbon-try.png` (the Ap's ribbon
  made into light, see "Recipes"), `existing-fx.png`, `existing-life.png`, `existing-loot.png`.
- Python: `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 -I <script>` (has scipy; the
  `~/flux3-env` python has PIL but no scipy).

## Verdict in one table

| asset                 | takes looked at | pick                                                          | why                                                                                                  | problems in the pick                                                                                                                                                                                                                                                                                                                                | how to cut / key                                                                                                                                                                                       | needs new art?                                                                                                                                                                                             |
| --------------------- | --------------- | ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bm-fx-ap-glow`       | r1, `-b`        | **r1** for the three ribbons and the stub; discs made in code | r1 has the full set (3 ribbons + stub + 2 discs), all hanging from row y=48; `-b` has only 2 ribbons | discs are flat plates (brightness 243 straight across, a 3-step rim); ribbons are solid "noodles": 96→62 px wide, brightness 237→193 to a **blunt end**, no fade                                                                                                                                                                                    | black, by brightness (`floor` 10); ribbons through the falloff recipe below (tested, `ribbon-try.png`); ribbons at ~0.18 (→ 20-27 × 121 s), stub same scale; discs: `bs_fx.halo` in the painted colour | no, if the falloff pass is done. Else: "a long thin wisp of pale jade-white light like rising smoke, brightest at a point at its top, fraying and fading into the black over its lower half, no hard edge" |
| `bm-fx-ap-lure`       | r1              | r1                                                            | only take; the dithered-ring lights already look like the game's halos                               | tails **hang straight down** (balloon / tadpole); only 3 ring brightness steps (+ one tiny square light); pillar patch and the spare tall patch **touch the bottom edge** (dither cut, x 676-1159 on the last rows); patches are flat plates                                                                                                        | black, by brightness; rotate the tailed lights 90° so the tail trails behind (lossless); trim the 2 bottom patches' cut dither; lights 0.2, patches ~0.13                                              | no                                                                                                                                                                                                         |
| `bm-fx-ap-moves`      | r1              | r1                                                            | everything but the arc is there and clean                                                            | **no wide flat crescent arc** (the second piece is a short hooked comet); comet lies at 45°, the swoop is level; kindle rings are ellipses (1.4 : 1)                                                                                                                                                                                                | black, by brightness; sparks as one box; crescent from the lower half of the big ring or `bs_fx`-style code                                                                                            | no (arc made from a ring half or code)                                                                                                                                                                     |
| `bm-fx-collapse`      | r1              | r1                                                            | only take; colours right (silver-grey timber with moss, blue-grey sandstone)                         | planks and posts drawn in 3/4 (top face + side face); **2 blocks, not 3, both square-on**; the 2 corbels are near copies; **no capping stone**; "snapped beam" is only a plank with a split end                                                                                                                                                     | key (bg median 200,54,175, sd 5-7); `pieces` join 3; planks ~0.11-0.12                                                                                                                                 | small: a capping stone + 1 block (prompt: "one long flat capping stone with a rounded top and moss, one squared sandstone block tilted, flat side view")                                                   |
| `bm-fx-debris`        | r1              | r1                                                            | 14 clean pieces, none touching                                                                       | "wet leaves" reads as a **fried egg / lemon slice**; the thorn cane reads as a log with 2 spikes; only 2 sandstone chunks; the 3 clay shards are one overlapping piece; bamboo is mustard yellow                                                                                                                                                    | key (bg 205,54,186); `pieces` join 3; 6-20 s each                                                                                                                                                      | no (drop the leaves piece or redraw by hand)                                                                                                                                                               |
| `bm-fx-dapple`        | r1              | r1                                                            | usable stripes and clusters, clean black                                                             | 9 clusters of **30-60 rectangular dashes** (sequins / LED look, asked 5-20 round spots) on a dim olive oval haze (67,66,38); 3 stripe bands, very dim (66,62,27)                                                                                                                                                                                    | black, by brightness; clusters with `floor` ~60 to drop the haze, stripes with `gain` ~3; 0.25                                                                                                         | optional. Prompt: "loose clusters of 5 to 15 small soft round spots of warm gold light, irregular, no base glow"                                                                                           |
| `bm-fx-drips`         | r1              | r1                                                            | drop shapes, crown and ripple are good                                                               | each cell carries a **painted pale overhang bar** (rows 127-161); frame order wrong (F3 drop at y323, F4 drop higher at y272, F4 also has the crown); bead repeats in F3-F6                                                                                                                                                                         | black; cut pieces, not cells: bead, stretched, falling drop, crown, rebound crown, ripple (boxes below); skip rows ≤ 163; fall done in code                                                            | no                                                                                                                                                                                                         |
| `bm-fx-dust`          | r1              | r1                                                            | 4 frames on one baseline (y≈467), clean black                                                        | **solid opaque balls** with hard light and shade (reads as cauliflower / bush), a flat grey-olive skirt; frame 4 is a small puff, not curls                                                                                                                                                                                                         | black, cut in fourths (x 0/392/784/1176/1568); scale 0.26; dither the outer third of each frame's cover                                                                                                | optional for frame 4 ("only a few thin fading curls of pale dust")                                                                                                                                         |
| `bm-fx-fireflies`     | r1              | r1                                                            | clean, gold-green (212,226,148), not emerald                                                         | swarm has 8 (asked 9); no "line of five"; a pair painted twice (dim and dim+bright)                                                                                                                                                                                                                                                                 | black, by brightness; or use the engine's own `render/scene/ambient/fireflies.js` with these colours and keep only the jar cluster                                                                     | no                                                                                                                                                                                                         |
| `bm-fx-flame`         | r1              | r1                                                            | best sheet of the group: 8 distinct flames, hard edges, gold core / orange / red-orange tip          | top-row tall flame starts at y=9 (tight, not cut); the plan's scale 0.1 is too big                                                                                                                                                                                                                                                                  | black, 4 × 2 grid (columns of 392 px, rows split at y=300); ~0.06 (lamp row → 6-11 × 10-15 s, fire row → 10-14 × 16-18 s)                                                                              | no                                                                                                                                                                                                         |
| `bm-fx-light`         | r1              | r1 (window, doorway, sparkle, streak)                         | patches and sparkle fine                                                                             | lamp and flame discs and the pool are flat plates (214 straight across); **only one streak** (gold-white), no blue-white streak                                                                                                                                                                                                                     | black, by brightness, 0.28; discs and pools in code (`bs_fx.halo/pool`, as Banteay Srei and Bokor did); the blue-white streak = the gold one tinted                                                    | no                                                                                                                                                                                                         |
| `bm-fx-mist-low`      | r1, `-b`        | **`-b`**                                                      | softer bigger billows, top fades through dark teal (adds little when added)                          | both: **left end far brighter than the right** (bottom-left 242,237,222 vs bottom-right 178,185,163; columns 0 and 1567 differ by 34 on average); bank is ~320 px tall (→ 103 w, plan ~56 w); faint bubble-outline arcs on the top edge (`-b`: ~7 at y 350-375; r1: 3 brighter crescents at x≈510, 970, 1420 and a dithered checker band y 370-390) | black (`black_fx` / Bokor `glow`), rows 340-672; flatten left/right, then `bk_fx.looped(overlap=120)`; 0.3214 then squash y ×0.55, or fade the lower half                                              | no                                                                                                                                                                                                         |
| `bm-fx-mist-veil`     | r1              | r1                                                            | five level streaks, good look                                                                        | **does not tile**: S1, S3, S5 come in cut by the left edge, S2, S4 cut by the right edge (columns 0 vs 1567 differ by 117)                                                                                                                                                                                                                          | black; cut the 5 streaks as sprites, fade each cut end over ~25 % of its length, drift them separately                                                                                                 | no                                                                                                                                                                                                         |
| `bm-fx-shaft-cool`    | r1, `-b`        | **`-b`** (pools, motes); shafts made in code                  | `-b` slants 42°/39°/34° (r1 49°/35°/31°), shafts apart from their pools, flat feet                   | shafts are **hard glass rods** with round caps and a bright core stripe, not soft light; slants still differ                                                                                                                                                                                                                                        | black, by brightness, 0.28; shafts: `bk_lights.beam` or `bs_fx.shaft` in `-b`'s colour (194,214,214), one slant; keep `-b`'s pools and motes                                                           | no new painting; code shafts                                                                                                                                                                               |
| `bm-fx-shaft-gold`    | r1              | r1, or shafts in code                                         | one slant (~37°), four shafts as asked                                                               | rods with **round caps at both ends** and a dark-brown rim (117,96,47); top is pale mint (195,253,181), foot amber; little fade along the length                                                                                                                                                                                                    | black; crop off the top cap, multiply by a length ramp, `gain`; or `bs_fx.shaft` in warm gold                                                                                                          | no                                                                                                                                                                                                         |
| `bm-fx-water`         | r1              | r1 (not the wake)                                             | glint band tiles by its period, splashes / ripples / column good                                     | the glint band is a ruler-regular dash pattern; **the wake is a V seen from above** (breaks the side view); 2 stray specks at ≈(250,158), (700,158)                                                                                                                                                                                                 | black, by brightness; glint band cut at 11 periods of 63 px; splashes and ripples ~0.1, column 0.3; wake: skip                                                                                         | no (draw the wake as a level foam streak from glint dashes)                                                                                                                                                |
| `bm-life-bats`        | r1              | r1 swarm bats only                                            | the swarm's small front-view bats read at 8-12 w                                                     | **5 of the 6 flight frames are the same frame** (mean diff 6-10); the bat reads as a blob with a brown crest; mint-green rim pixels (92,121,103); plum body (73,49,62); only 2 hanging bats, on a big green corbel                                                                                                                                  | key (bg 210,67,185); `pieces` join 3; swarm bats at 0.08                                                                                                                                               | **yes** for the flap and the hanging bats (prompt below), or use the engine's `bats.js` / Banteay Srei's `dress/bat-0..3`                                                                                  |
| `bm-life-buffalo`     | r1              | r1                                                            | side view, whole above the waterline, reads well at 44 w                                             | **frame 3 ≈ frame 1** (diff 7.6): no "sunk to its horns" pose; a **pink-red patch on the throat** (182,85,94) in all three reads as a wound or an open mouth; painted mint water strip + mauve reflection under each (rows ≥ 440)                                                                                                                   | key (bg 206,52,150); crop every frame at y < 440; recolour the throat patch to hide; 0.11                                                                                                              | small: the sunk pose ("only the top of its back, its eyes and its horns above a flat waterline")                                                                                                           |
| `bm-life-butterflies` | r1              | r1                                                            | complete set (6 + 3 sitting + cloud of 7), none touching                                             | yellow came lime-pale (242,249,144), fine; mauve specks at bodies / antennae; pinkish edge ring (15 %) on the pale ones                                                                                                                                                                                                                             | key (bg 212,69,198), defringe; 0.023-0.03 (→ 4-8 s)                                                                                                                                                    | no                                                                                                                                                                                                         |
| `bm-life-dove`        | r1              | r1                                                            | straight side view facing right, one bird in 4 frames                                                | frame 4 is wings up / back, not **wings down**, so the flap is weak; edge ring pinkish (26 %), visible at game size; red-brown feet (92,49,55)                                                                                                                                                                                                      | key (bg 209,56,196) + defringe; one shared scale ~0.04 (perched 13 w, flying 15-16 w)                                                                                                                  | no (down-stroke = frame 3 squashed in code)                                                                                                                                                                |
| `bm-life-egret`       | r1              | r1                                                            | side view facing right, reads well at 20 w                                                           | frames 3 and 4 both wings up (no down-stroke); frames 2 and 3 are **6 px apart** (beak tip vs wing); feet 2-10 px above the bottom edge (not cut); pinkish ring 22 % at the open wing-tip pixels                                                                                                                                                    | key (bg 212,55,174) + defringe; `pieces` **join ≤ 3**; one scale ~0.034-0.04                                                                                                                           | no                                                                                                                                                                                                         |
| `bm-life-small`       | r1              | r1                                                            | 10 clean pieces, side views, read at game size                                                       | the 2nd squirrel is sitting, **not running**; the monitor lies on a 3/4 teal slab; kingfisher has no perch (fine)                                                                                                                                                                                                                                   | key (bg 211,67,198); per-piece scales (below)                                                                                                                                                          | no                                                                                                                                                                                                         |
| `bm-loot`             | r1              | r1                                                            | 8 clear icons, thick dark outline like `sprites/loot/apple.png`                                      | **beads are the hero's emerald** (70,202,113, hue 140; 4896 px); sticky rice reads as a bread roll at 16 px; bracelet and lotus pod in 3/4                                                                                                                                                                                                          | key (bg 213,53,166); ~0.06 or 1:1 on the art-pixel grid (px 15.9, `code-art-pipeline.md` §4); recolour beads to blue-teal                                                                              | no                                                                                                                                                                                                         |

Black really black: in every on-black sheet every pixel more than 24 px from a light is 0-10, mean
0.00 (measured). No grey haze, no stray shapes except the two water specks and three tiny streak
bits in the veil. Nothing purple and nothing emerald in any on-black sheet.

## Effects on black, piece by piece

Cut on brightness: `alpha = max(r,g,b) > floor` (`bs_art.black_fx(name, box, scale, gain, floor)`;
it reads Banteay Srei's folder, so set `bs_art.painting = bm_art.painting` first, see
`code-art-pipeline.md` §5.5). Boxes are pieces at threshold 24 after a 3 px close.

### `bm-fx-ap-glow` (r1) and `-b`

r1, 1368 × 768:

- big disc (40,40,344,352), small disc (88,464,248,240): flat, `243` from rim to rim. Make the disc
  in code: `bs_fx.halo(96, (219,230,221), peak=0.85)` and `halo(56, ...)`, or apply a radial cover
  to the painted one. The plan's colour words were met: core (219,230,221), hue 160-165.
- ribbon straight (455,48,113,672), ribbon S to the left (641,48,152,672), ribbon S to the right
  (1112,48,136,673), stub (893,48,124,312). All four start at y=48, so "hang from the same top
  point" holds: align each by the centre of its top row.
- Ribbon profile measured: width 96 px at y80, 73 at y300 and y500, 62 at y700; centre brightness
  237 → 207 → 193 at y688, then 0. That blunt end is what makes it read as a solid strip.

`-b`: big disc (57,49,271,271), small dim disc (409,117,175,178), ribbon (706,48,111,666), ribbon
curved right (1000,48,129,664), stub (448,419,96,213). Only two ribbons; spare.

Nothing in either reads as a face, a body or a neck.

### `bm-fx-ap-lure` (r1)

- tiny light (80,77,56,65); light + short tail (248,33,128,214); + longer tail (473,33,127,246);
  dimmer light + long thin tail (690,48,103,240). Tails hang straight down: rotate 90° (or 270°)
  so the tail trails behind the way she drifts.
- three lights with dithered rings, dim → bright: (848,35,130,132), (1008,34,140,141),
  (1175,18,170,175). The tiny light makes the fourth step.
- wall patch (31,376,472,312); pillar patch (621,318,156,447) **touches the bottom**; spare tall
  patch (928,287,289,478) **touches the bottom**. Trim their last dither rows, or redraw the rim.
- At 0.2: lights 11-35 w, tails to 49 w. Patches at ~0.13 → wall 61 × 41 w, pillar 20 × 58 w.

### `bm-fx-ap-moves` (r1)

comet streak (64,31,350,322); short hooked comet (520,32,272,232) (spare, it is not the crescent);
wisps (912,40,112,105), (1192,72,80,88), (1152,272,112,104) and a round dot (1064,144,64,64); burst
ring with 8 spikes (800,256,232,184); kindle rings (336,320,257,183), (54,529,275,199), small
(424,608,136,104); lifting column (712,473,161,271); sparks: centre (1112,560,104,112) + 10 dots, cut
as one box (1040,490,240,240).

- Missing: "a wide flat crescent arc as her hair lashes round" (140 × 70 s). Take the lower half of
  ring (54,529,275,199), widen it in the middle in code, or draw it like `bs_fx.shaft`.
- The comet runs at 45° (tail lower-left, head upper-right). For a level swoop rotate it by 45° with
  nearest and redo the edge dither, or make the streak in code.

### `bm-fx-dapple` (r1)

- stripe bands (diagonal dashes, pitch ~20 px): A x 50-353, B x 501-784, C x 913-1296, all y 23-81.
  Dim (66,62,27): `gain` ~3. Tile a band by its 20 px pitch.
- clusters: (64,185,307,86), (514,202,264,89), (931,153,342,78), (899,320,408,130),
  (58,400,318,89), (542,423,215,91), (884,548,438,193), (46,622,343,114), (518,645,259,91).
  Each sits on an olive oval haze (67,66,38): `floor` ~60 keeps only the spots. Spots are bright
  (222,211,155) rectangles 8-14 px.
- At 0.25: clusters 16-110 w wide (plan 24-80), stripe band ~75 × 14 w (plan 96 × 16).

### `bm-fx-drips` (r1), 1568 × 672

Cells of 204 px at x 51, 298, 545, 792, 1041, 1288. Rows 127-161 of every cell are a painted bar:
leave them out. Pieces:

- bead (125,167,53,62), stretched (374,167,54,114), falling drop (620,323,56,104),
- crown with spray (818-966, 426-539: crown (843,469,105,70) + 5 specks), crown with rebound drop
  (1070-1215, 409-539), ripple ring (1288,478,204,70) with inner (1347,495,87,27).
- The extra beads at the top of F3-F6 (55 × 88) are the next drip forming: not needed.
- At 0.2 the drop is 11 × 21 s; for a 16-wide cell 0.12-0.15 reads better.

### `bm-fx-dust` (r1), 1568 × 672

Frames (117,351,183,117), (413,235,310,233), (822,174,346,294), (1277,377,171,91), each in its
fourth of the width, flat bottom at y≈467. Colours cream (201,205,183) and sage; skirt grey-olive.
Draw at 0.6 as planned; dither the outer third of each frame (the balls have hard rims).

### `bm-fx-fireflies` (r1)

swarm of 8 in box (890,55,260,320); dim pair (210,195,85,85); dim + bright pair (495,171,123,115);
four steps dim → bright (201,574,45,45), (305,566,63,62), (416,565,64,63), (526,565,65,62); one
bright single (635,488,73,70); jar cluster (904,464,250,246) on a dim green haze (76,102,48).
Core white, body (212,226,148), hue 87: gold-green, far from the hero's `#24be59`.
At the plan's 0.15 a single light is 7-11 s; for 2-4 w lights use ~0.05 or the engine's fireflies.

### `bm-fx-flame` (r1), 1568 × 672

Lamp row (y < 300): upright (149,94,110,166), leaning (499,76,148,184), tall thin (915,9,92,251), low
wide (1261,95,180,165). Fire row: tall with a tongue (119,349,169,307), bent right (489,387,170,269),
two tongues (848-1070, 397-656, two pieces), low flat + spark (1240-1471, 368-656, two pieces).
Banteay Srei cut its flames the same way (`bs_pieces.flames`: `pieces(black_fx(...), join=6)`,
resized to a height). Lamp flames to 10 s tall ≈ 0.06, fire flames to 18 s ≈ 0.06.

### `bm-fx-light` (r1)

amber disc (87,48,314,320) (252,212,138), flame disc (541,112,147,144), pool (791,173,482,131), window
(120,448,193,272) and doorway (455,360,234,360) in pale green-white (228,251,219), sparkle
(967,416,105,113), gold-white streak (793,632,471,56). Discs and pool are plateaus at 214 with a
3-step rim: Banteay Srei and Bokor made these in code (`bs_fx.halo`, `pool`; `bk_lights.halo`), round
and dithered, because reviews flagged boxed halos. The blue-white streak is missing: tint the gold
one toward (196,222,226).

### `bm-fx-mist-low` (r1) and `-b`, 1568 × 672

- Both: one bank (3,346-349,1562,~323), running off the bottom edge (fine for a ground bank).
- Left/right, measured: mean of the 120 left columns 95.6 vs right 67.1 (`-b`); bottom 200 rows
  left (242,237,222) vs right (178,185,163). Cross-fading the ends alone leaves a bright-to-dim ramp
  every 504 w. Flatten first: divide each column by its low-pass mean (e.g. a 400 px box over the
  column means) and multiply by the overall mean, then `bk_fx.looped(image, overlap=120)`.
- `-b` top: dark teal bumps (they add almost nothing) and ~7 faint bubble outlines on y 350-375 at
  x≈100-140, 380-450, 600-650, 730-770, 1010-1085, 1190-1235, 1540: clear them (`floor` ~40 on the
  top 40 rows, or paint them out).
- r1 top: a dithered checker band (y 370-390) and three brighter crescent outlines at x≈510, 970,
  1420; crescent highlight lines inside the bank make it read as fish scales.
- Height: rows 349-672 at 0.3214 = 104 w; for ~56 w squash y by 0.55 or keep rows 349-520 and
  fade them out downward.

### `bm-fx-mist-veil` (r1), 1568 × 672

S1 (3,7,1425,142) cut by the left edge; S2 (504,120,1061,108) by the right; S3 (3,203,1080,110) left;
S4 (544,284,1021,109) right; S5 (3,368,1044,108) left. Specks to drop: (432,174,52,9),
(473,338,49,9), (1104,255,52,9). Rows 476-672 empty. Each streak tapers to nothing at one end and is
cut flat at the other: fade the flat end over ~25 % of the streak's length and drift the five as
separate sprites (0.3214 → S1 458 × 46 w).

### `bm-fx-shaft-cool` (r1) and `-b`

- `-b`: wide shaft (79,32,521,576), middle (576,48,440,544), narrow (1039,224,249,352); pools
  (224,680,409,64), (753,688,279,48), (1139,696,165,40); motes box (895,50,125,115), 11 dots.
  Across the wide shaft at y300: 50, 119, 183, 218, 235, 232, 219, 178, 135, 99, 46 (banded but
  rimmed); the ends are round caps.
- r1: shafts merged with their pools (608 × 680, 480 × 584 after a close), slants 49° / 35° / 31°,
  darker tube shading: worse.
- The plan says the Passages are lit by nothing else, soft, one slant. Neither take is soft. Make
  the shafts in code (Bokor `bk_lights.beam(width, height, top, foot, colour, strength, pool)`, or
  `bs_fx.shaft(w, h, lean, colour, peak)`), colour (194,214,214), one lean for the whole zone; use
  `-b`'s pools and motes as painted.

### `bm-fx-shaft-gold` (r1)

wide (52,30,612,714), narrow (438,31,537,706), fan of three (743,40,234,305), (812,40,239,304),
(884,40,232,304), short (1033,434,296,310). One slant ~37°. Top pale mint (195,253,181), foot amber
(142,114,60), rim dark brown (117,96,47). Brightness along the wide shaft 234 → 119: some fade. Crop
the top cap so the shaft starts in the leaves, multiply by a length ramp, `floor` ~50 to drop the
brown rim. Same code-shaft option as the cool shafts, in warm gold.

### `bm-fx-water` (r1)

- glint band: three rows of dashes at y 74, 105, 134, pitch 63 px, x 103-1275. Cut 11 periods (693
  px) = 208 w at 0.3 (plan 200 w). It is very regular: when placing, drop dashes at random.
- splash crowns (113,288,63,39), (256,280,73,47), (424,264,97,64), (608,251,132,85), (829,241,171,98);
  ripple rings (113,462,63,30), (261,456,132,41), (472,455,177,43), (728,449,224,55); tall splash
  with its drops (1056,271,167,263).
- wake (144,601,560,91): a V seen from above, not usable in the side view. For the raft's wake lay
  a level streak of glint dashes and a small crown at the raft's stern.
- stray specks ≈(250,158) and (700,158), under the band.
- Splashes and ripples at 0.3 are 19-67 w; for the plan's 6-24 w use ~0.1.

## Keyed sheets (magenta), piece by piece

Key with Banteay Srei's cutter: `bs_cut.keyed(name, box=None, leaves=..., reach=95)` (border keys,
`defringed`, `unpurpled`, then `olive_leaves`), and `bs_cut.pieces(image, join)`. Note:

- `olive_leaves` turns every pixel with green > red + 25 and green > blue + 10 to olive. It fixes
  the loot beads, but also dulls the frog (108,159,46), the mango (160,195,64) and the moss tuft.
  Pass `leaves=False` for `bm-loot` and `bm-life-small` and recolour the beads by hand.
- `unpurpled` folds hues 260-345°: the bats' plum body (73,49,62, hue 327) goes dark rose-red. It
  does not touch the buffalo's throat (hue 354) or the dove's feet (hue 352).
- Every sheet's magenta is noisy (sd 2-7 per channel) and drifts per sheet: medians below.
- For life, scale all frames of one animal by one number, as Banteay Srei's
  `bs_pieces.sprites(name, indices, height, prefix, zone, join=4)` does
  (`scale = height / max(frame heights)`), then `fold` and `guard`.

### `bm-fx-collapse` (bg 200,54,175)

planks (37,45,350,311), (397,37,278,319), (693,38,254,318, the split-end one = the "beam"); posts
(973,38,160,326), (1173,38,151,326); blocks (45,440,270,276), (397,440,271,276); corbels
(742,440,277,276), (1070,440,269,276) (near copies). Plank rim highlight pale mint (192,215,182),
moss spots mid-green: fine. Missing: capping stone, third block. Blocks are square-on, which is
right; code tilts them.

### `bm-fx-debris` (bg 205,54,186)

top: splinter (61,53,175,294), grey plank with 2 rusty nails (221,45,246,302), split bamboo
(461,45,222,310), stone chunks (725,53,167,150) and (669,221,175,126), roof shard (869,53,214,303),
3 clay shards as one piece (1100,45,223,310). Bottom: splintered plank (61,436,134,287), tarp
(213,421,214,310), rope end (445,413,198,318), thorn cane (605,428,214,295), rice (789,621,118,94),
"leaves" (932,533,175,190) (reads as a fried egg: drop it or redraw), moss tuft on a stone
(1133,541,190,182) (moss 138,184,25, lime not emerald). Pink ring 6.7 %: light.

### `bm-life-bats` (bg 210,67,185)

- flight frames (63,62,191,189), (275,…), (485,…), (694,…), (909,62,188,190): one frame five times;
  glide (1109,157,200,95).
- hanging, each with its own green-grey corbel on top: (53,317,278,390), (317,317,334,390) (one
  stretches a wing). The corbel is 3/4-ish with a bright mint face; bats have a mint-green rim
  down their right side and a keyed hole between the feet.
- swarm: 8 small front-view bats (asked 7), each ~122 × 70: (672,452), (724,358), (772,494),
  (821,422), (655,542), (671,638), (765,582), (861,543). At 0.08 they are 10 w and read as bats
  (`reduced-life.png`); recolour their mint wing tips to slate-brown.
- Fallbacks already in the game: `render/scene/ambient/bats.js` (code-drawn 7 px bats, 2 wing
  frames) and `assets/backdrops/banteay-srei/dress/bat-0..3.png` (10 × 9, 4 frames).
- New prompt idea: "pixel art sprite sheet, 6 frames in one row, the same small bat flying to the
  right seen from the side, wings from fully raised to fully lowered, dark slate-brown fur, paler
  brown wing skin, not pure black, same size every frame, no green, no pink, no purple, dark
  outlines" and, separately, "three bats hanging upside down in a row, side view, no stone".

### `bm-life-buffalo` (bg 206,52,150)

frames (42,338,398,134), (485,302,392,171), (924,338,401,134). Waterline: the mint strip peaks at
y=445 in all three; crop at **y < 440** (the strip, its mauve reflection and the green specks go).
Throat patch to recolour to hide (slate 60,62,80): around (264,424,55,24) in frame 1, (710,372,53,24)
in frame 2, (1152,426,51,22) in frame 3. Head turned a little to us (both horns show): fine. Hide
not black. At 0.11 → 44 × 11-14 w. The "sunk deeper" pose: shift frame 1 down 4-5 w under the
waterline in code as a stopgap.

### `bm-life-butterflies` (bg 212,69,198)

top row: yellow open (13,29,262,206), yellow closed (277,21,182,214), orange open (461,29,262,206),
orange closed (725,21,182,214), blue-white open (909,29,262,206), blue-white closed
(1173,21,182,214); sitting: (509,293,182,214), (725,293,189,214), (941,293,182,214, blue-white);
cloud of 7: (79,318,123,107), (261,317,119,103), (36,471,117,103), (188,455,122,106),
(345,450,123,104), (79,619,123,103), (277,599,122,106). Open ones seen from above, as asked (the
flap squashes them). Top corners within 20 px of the edge, none cut.

### `bm-life-dove` (bg 209,56,196), 1568 × 672

perched (23,189,317,350), crouched (338,296,407,229), wings up (754,117,378,409), wings up / back
(1132,176,403,301). All face right, straight side view; spotted collar as a black-white checker
patch, buff breast, grey-brown wings, tail tips pale grey-green (112,131,112). Same bird, same body
size in all four. Frame 4's beak is 33 px from the right edge (not cut). For the ambush tell:
perched → crouched → wings up → (wings up squashed in y) and away. Banteay Srei's doves are 9 × 7-9
w for scale.

### `bm-life-egret` (bg 212,55,174), 1568 × 672

stand (33,73,301,597), neck forward (313,167,427,503), take-off (724,31,432,609), flying
(1107,138,451,400). With `join=6` frames 2 and 3 merge: use join ≤ 3 or fixed boxes. Cream
(248,241,210) with sage shade (151,185,153), yellow beak, dark legs. One scale for all four: 0.034
gives 20 w standing but only 15 w wingspan (plan 30 w); 0.04 gives 24 w / 18 w. The plan's two
numbers cannot both hold with one bird.

### `bm-life-small` (bg 211,67,198)

gecko on a wall seen straight-on (106,61,209,313); frog sitting (347,204,205,177); frog leaping
(572,174,232,194); squirrel sitting (817,156,206,219); squirrel crouched with nut (1057,174,223,195);
monitor lizard on a 3/4 slab (61,497,296,154) (cut the lizard off at its belly, ~y 600, or keep the
slab only on a block of the rubble); dragonfly A (355,446,203,186), B (592,427,205,205); kingfisher
(844,472,207,172); snail (1070,516,208,128). Suggested scales: snail 0.03 (6 w), dragonflies 0.05,
frog 0.05, gecko 0.045, kingfisher 0.055, squirrels 0.075, monitor 0.08. Frog green (108,159,46) is
yellow-green, not the hero's emerald.

### `bm-loot` (bg 213,53,166)

sticky rice (61,77,262,278), mango (365,77,278,262), lotus pod (701,93,262,262), sugar cakes on a leaf
(973,61,374,310), ox bell (61,413,278,294), bracelet (381,477,246,198), beads (685,413,310,294), firefly
jar (1021,429,278,278). None touch, none near an edge, pink ring 2.6 %. Beads (70,202,113) are the
hero's green: turn them blue-teal glass (hue ~185, e.g. 70,184,196 with 40,120,140 shade). The art
pixel is ~16 painting px (`code-art-pipeline.md` §4), so 1:1 on that grid gives 16 × 16 frames;
sugar cakes are wider (374 px) and need ~0.043. The game has no slot for mission loot yet
(`src/data/loot-sprites.js` lists coin, gem, apple, sparkle, chest; drawn at scale 0.5).

## What the group does not give (needs code, hand work or a new painting)

1. Soft light shafts, cool and gold: every painted shaft is a hard rod. Make them in code.
2. Soft round glows: the Ap's discs, the lamp and flame discs, the pools are flat plates. Make them
   in code (`bs_fx.halo`, `pool`).
3. The Ap's ribbon as light: shapes are right, the falloff is not (recipe below, tested).
4. The hair-lash crescent arc (`bm-fx-ap-moves`).
5. A level swoop streak (the comet lies at 45°).
6. A bat flap cycle and three clean hanging bats (painting or the engine's bats).
7. The buffalo sunk to its horns.
8. A side-view raft wake (the painted one is seen from above).
9. A mist veil that tiles, and a low mist with even brightness end to end (both fixable in the cut).
10. The blue-white wet streak (tint the gold one).
11. A capping stone and a third block for the collapse.
12. A running squirrel; wet leaves among the debris; thin curls for the last dust frame.
13. Wing-down frames for the dove and the egret (squash in code).
14. Round, sparse leaf dapple (the painted clusters are dense rectangles).

## Recipes

### The Ap's ribbon as light (tested on r1, `ribbon_try.py` → `ribbon-try.png`)

```python
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16

def ribbon_light(painted_rgb, colour=(214, 236, 226), levels=6):
    mask = painted_rgb.max(axis=2) > 60
    dist = ndimage.distance_transform_edt(mask)
    # each row's own half-width, so the centre line is 1 and the rim 0 all the way down
    half = np.maximum(dist.max(axis=1, keepdims=True), 1)
    across = np.clip(dist / half, 0, 1) ** 0.7
    down = np.clip(1 - np.arange(mask.shape[0])[:, None] / mask.shape[0], 0, 1) ** 1.3
    cover = across * down
    threshold = np.tile(BAYER, (mask.shape[0] // 4 + 1, mask.shape[1] // 4 + 1))[: mask.shape[0], : mask.shape[1]]
    stepped = np.floor(cover * levels + threshold) / levels
    return np.array(colour)[None, None, :] * stepped[..., None]  # on black, drawn `lighter`
```

Result: a pale jade trail, bright at the top point, fading and fraying to nothing; it reads as light
at game size (0.18). One flaw to fix: the top row comes out as a small bright V (the row max is
taken where the ribbon is widest); clamp the top 8 rows.

### Mist that tiles

```python
values = np.asarray(image, float)                     # rows 349-672 of bm-fx-mist-low-b
columns = values.mean(axis=(0, 2))
smooth = ndimage.uniform_filter1d(columns, 400, mode='wrap')
values *= (columns.mean() / smooth)[None, :, None]     # left and right ends equally bright
image = bk_fx.looped(picture(values), overlap=120)     # then scale 0.3214
```

### Halos, pools and shafts made in code

`concepts/stages/banteay-srei-20/scripts/bs_fx.py`: `halo(size, colour, peak, power)`,
`pool(width, height, colour, peak)`, `shaft(width, height, lean, colour, peak)` (6 dithered levels).
`concepts/stages/bokor/scripts/bk_lights.py`: `halo(size, colour, peak)`, `beam(width, height, top,
foot, colour, strength, pool)` (dither only on the outer rim). Colours to use from these paintings:
cool shaft (194,214,214), gold shaft (230,210,140), amber lamp (252,212,138), Ap jade (219,230,221).

## Risks for the builder

- The plan's scales for several fx (flame 0.1, fireflies 0.15, water 0.3, ap-glow 0.3) make pieces
  2-3 times larger than the plan's own sizes; scale each piece to its target size instead.
- `pieces(join=6)` merges egret frames 2 and 3; use join 3 on life sheets.
- `olive_leaves` will dull the frog, mango and moss; `unpurpled` will not catch the buffalo's red
  throat. Check every cut on a contact sheet.
- The pink edge ring is strongest on the dove (26 %), buffalo (27 %, mostly the water strip), egret
  (22 %) and butterflies (15 %): `defringed` needs its 3 passes, then look at them on a mid-tone.
