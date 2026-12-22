# Sambor Prei Kuk: art review (all 231 paintings)

Every painting was looked at, keyed, boxed, and most were seen at full size. Round 1 is
`~/ComfyUI-Shared/output/sambor-prei-kuk/<name>_00001_.png`, round 2 (names ending `-r2`, `-r2b`) is
`~/ComfyUI-Shared/output/round-2/sambor-prei-kuk/<name>_00001_.png`. Never edit them.

**Boxes** are raw pixels of the painting, `x0,y0,x1,y1`, right and bottom exclusive, found by keying
and connected pieces. **px** is how many raw pixels one painted "pixel" takes. **Verdicts**: USE,
PART (use the named boxes only), FIX (usable after the named fix), REJECT. Every name drops `sp-`.

## Read this first

1. **Key with `bs_cut.py`, not `painting_layers.py key`.** The backgrounds are not #FF00FF: they run
   from (217,20,104) crimson to (208,6,222), and `painting_layers.py`/`kulen_cut.unmixed` key on a fixed
   magenta and leave the crimson ones (`raft*`, `bridge-rope*`, `scaffold*`, `hide-dig*`, `dig-near*`,
   `hide-moat*`) as part paint. `concepts/stages/banteay-srei-20/scripts/bs_cut.py` reads the key off
   the border: `border_keys(rgb)`, `unkey(rgb, keys)`, `defringed(values)`, `unpurpled(values)`,
   `olive_leaves(values)`. All boxes here came from it and it leaves clean edges. `PAINTINGS` in it is
   Banteay Srei's folder: change it, and look in two folders (round 1, round 2).
   Run with `/usr/bin/python3` (has PIL, numpy, scipy; Homebrew's Pythons do not).
   Run `unpurpled` on every sprite: plum mortar and plum shade is in most brick sheets
   (`slab-crack-r2` 10 % of its pixels, `breakables-crates` 5 %, `dig-props` 3 %). Run `olive_leaves` on every plant.
2. **Do not scale the block A to 48 × 48 w.** That is what the plan and `kk_blocks.py` do, and it turns
   every brick sheet to mush: a brick course becomes 3 px (seen in `kit/t-fig.png`, `t-terrace.png`,
   `t-moat.png`). A is painted at about 64 to 96 painted pixels. Scale it so **one course is 4 w and one
   brick 16 w** (table below): the 16 w cell then wraps by itself, crisp, with no healing. A becomes
   about 70 to 100 w; take corners from its corners, edges and fill from windows inside it.
3. **Fig and Terrace kits look alike** (orange brick, pale stone rim), and Forest, Ravine, Fig and
   Terrace fills are all orange at saturation 0.7 to 0.84, brightness 100 to 130. The game's shipped kits
   sit at saturation 0.5 to 0.6, brightness 60 to 110. Tone the fills or raiders (orange, brown) vanish.
4. **The bare shell exists and one painting serves both states and both towers**: see "The shell".
5. **Seven things have no usable painting** (fallen door frame, upturned canoe, root-bound brick mass,
   root strike, ground dust, and most of the boss's poses, a clean mission card). See the end.
6. **Black bands and lines painted under things** must be cropped: `fig-near` rows 592+, `fig-far`
   rows 620+, `hide-cart-b` rows 728+, `sanctuary` rows 922+, `door-end` rows 904+, `raft-r2` rows 640+.

## The six kits

Pieces, raw boxes (A the block, B the frame, C the bar, D the single, L the lip strips, F the second strip):

| Sheet                 | A             | B                                    | C                             | D                                         | strips, top to bottom                                                          |
| --------------------- | ------------- | ------------------------------------ | ----------------------------- | ----------------------------------------- | ------------------------------------------------------------------------------ |
| tile-forest-blocks    | 45,30,436,449 | 477,30,885,449                       | 926,103,1333,216              | 926,258,1108,449; half 1148,336,1332,449  | leaves 44,457,1333,596; **grass over earth 45,603,1332,739**                   |
| tile-forest-blocks-b  | 32,0,466,448  | 501,0,924,446                        | 959,62,1342,196               | 959,239,1141,440; small 1177,255,1342,424 | leaves 32,463,1342,629; leaves 32,643,1342,760                                 |
| tile-moat-blocks      | 16,0,536,529  | 592,0,1105,520                       | none (use A's top row)        | 1159,304,1360,513; 1159,0,1360,225        | kerb 16,560,1360,641; wall 16,680,1360,768                                     |
| tile-moat-blocks-b    | 53,56,510,567 | 554,56,945,458                       | 990,56,1322,216               | 990,258,1184,458                          | kerb 554,504,1322,579; wall 53,620,1322,713                                    |
| tile-ravine-blocks    | 32,9,389,384  | 442,9,811,384                        | 865,9,1343,133                | 864,183,1057,384                          | rim grass 27,421,1347,515; **bed sand 32,553,1343,640**; grass 27,680,1346,759 |
| tile-ravine-blocks-b  | 27,3,428,361  | 472,3,825,361                        | half height 1055,281,1349,361 | 870,196,1010,361                          | grass 20,396,1352,502; sand 26,537,1350,629; grass 20,659,1352,767             |
| tile-fig-blocks       | 36,2,498,479  | 533,48,945,479                       | 982,89,1340,244               | 982,280,1174,479                          | long bars 36,514,1340,635 and 36,672,1340,755                                  |
| tile-fig-blocks-b     | 32,17,481,494 | 528,17,881,361; wide 928,18,1343,361 | 528,398,1047,494              | 1095,398,1189,494                         | long bars 32,518,1343,640 and 32,665,1344,752                                  |
| tile-dig-blocks       | 40,29,441,450 | 483,40,873,440                       | 916,80,1336,186               | 916,233,1122,440                          | plank ends 40,486,1337,560; tall planks 40,600,1336,738                        |
| tile-dig-blocks-b     | 24,0,447,435  | 479,0,911,435                        | 942,73,1353,189               | 942,223,1150,435                          | plank ends 24,466,1345,569; tall planks 24,601,1353,768                        |
| tile-terrace-blocks   | 8,3,561,596   | 944,3,1351,430; ring 567,3,938,384   | stone 816,467,1368,596        | 598,410,775,596                           | flags 8,613,1368,768                                                           |
| tile-terrace-blocks-b | 16,13,536,558 | 584,13,967,402                       | open top 585,450,1192,558     | 1016,239,1160,402                         | flags 17,601,1359,755                                                          |

`forest-blocks` and `terrace-blocks` lay their pieces about 4 px apart: find pieces with a join of 1, not the usual 4 to 9, or cut by these boxes.

What the trial showed, and the scale to use (raw to world pixel, x then y). "Course" is the raw height of one course.

| Kit     | Main sheet | Scale        | A in w   | Measured              | Verdict                                                                                                                                                                                                                                                                                                    |
| ------- | ---------- | ------------ | -------- | --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| forest  | `-b`       | 0.167        | 73 × 75  | px 6.0                | USE. The cream stones repeat as polka dots with one 16 w fill cell. Fill from 4 to 8 different windows laid as `pairs` (two cells wide), or paint out every stone over 4 w. Fill × 0.8, saturation × 0.8                                                                                                   |
| moat    | round 1    | 0.1345       | 70 × 71  | course 60, px 8       | USE. Square blocks of 8 w, reads best of all six. Its joints are uneven (57 to 62 raw), so choose windows by seam cost. The seed `-b` has 14 squares of 34 raw, mush at any scale that fits: REJECT its fill, take only its C bar and kerb. A touches row 0: its top outline is missing, draw one row back |
| ravine  | round 1    | 0.18         | 64 × 67  | px 5.6                | USE. Nearly flat orange, sat 0.82, lum 122, "salted" with dots: no rock layers as the plan asks. Lay `ravine-back` courses, darkened, into every third fill cell, fill × 0.75, saturation × 0.7. `-b` for variants (toned to it)                                                                           |
| fig     | `-b`       | 0.168, 0.184 | 75 × 88  | course 21.7, brick 95 | USE. Two-tone brick, wraps perfectly. (Round 1: 0.151, 0.164; course 24.4, brick 106; also good, for edges and variants.) Rim came as pale mossy stone, no roots gripping it: lay root pieces over it. Fill × 0.7, a little toward green                                                                   |
| dig     | round 1    | 0.162        | 65 × 68  | px 6.2                | USE as is: quiet and dark (lum 48). `-b` has bright orange stones that repeat loudly: only its cream rim is useful                                                                                                                                                                                         |
| terrace | `-b`       | 0.193, 0.180 | 100 × 98 | course 22.2, brick 83 | USE. (Round 1: 0.163, 0.143; course 28.1, brick 98.) Fill × 0.75, saturation × 0.7, toward pale to leave the fig kit. Round 1 has a hard black cast shadow on its right and bottom: trim 3 w                                                                                                               |

- **Edges, corners, undersides** of all six joined with no visible seam in `kit/n-*.png`: straight runs
  by window (seam cost over 16 px, as `kk_blocks_cells.tiling_window`), corners cut straight from A.
- **Lips.** Forest: the _grass over earth_ strip, its top 8 w (not the leaf strips: noisy orange confetti
  at 8 w). Moat: kerb, 8 w. Ravine rim: grass; bed: sand. Dig: plank ends. Terrace: `-b` flags, 8 to 10 w.
  Fig: none, the pale rim is the walk line. There is no fringe strip on any block sheet; F strips are second lips or bars.
- **B's hole** has a dark bevel on every sheet: do not cut tops or faces from it.
- **D** at 16 w loses its rim on fig-b and terrace; use at 20 to 24 w as dressing, or skip.

### Fringes

Every fringe came as a whole band of ground with something hanging under it. Only the hanging part is
useful: cut from about 20 raw rows above the last solid row down. Two copies on each sheet.

| Kit             | File                       | Upper copy: hang rows (full width 0 to 1368) | Lower copy | Note                                                                                                             |
| --------------- | -------------------------- | -------------------------------------------- | ---------- | ---------------------------------------------------------------------------------------------------------------- |
| forest          | **tile-forest-fringe-r2b** | 129 to 354                                   | 500 to 725 | USE: pale tap roots, fine teal roots, every 190 raw. Thin the fine ones (specks under 6 px)                      |
| forest, variant | tile-forest-fringe-c       | 242 to 336                                   | 532 to 626 | clods, calmer. `-r2` too dense; `fringe`, `-b`, `-d` nearly flat bottomed: REJECT                                |
| moat            | tile-moat-fringe           | 227 to 305                                   | 624 to 722 | USE: dark red rootlets. `-b`: smooth lumps, spare. Their green grass top is wrong for the zone: never include it |
| ravine          | tile-ravine-fringe-b       | 241 to 307                                   | 654 to 734 | USE: rust roots. Round 1 (236 to 291) rock teeth: USE as variant                                                 |
| fig             | tile-fig-fringe            | 257 to 347                                   | 638 to 728 | PART: dark and thin. Better: `forest-fringe-r2b` recoloured to root grey. `-b` 255 to 359                        |
| dig             | **tile-dig-fringe-b**      | 219 to 302                                   | 593 to 676 | USE: beam ends and clods, the ceiling the plan asks for. Round 1 (243 to 335) variant                            |

Scale 0.17 to 0.18; recolour onto the kit's palette (`kk_blocks_pieces.onto`). Bonus: the root stumps
standing on the fig bands are good back dressing: fig-fringe row 0 to 168, x 45 to 300 and x 700 to 960.

## The shell, the pier, the tree: what topples

**One piece does it all: `tower-topple-moat-r2b`, the lying shell, 610,457,1329,690** (without the
timber under it, which is rows 690 to 734). Plain brick, plaster patches, no door, no roof, no
carving, its upper side level from x 610 to 1321 at row 463 (99 % of its length within 2 px): a true deck.

- **Do not use the painted standing state** (63,2,475,728 with its shore from x 387 right; shell and shore touch above row 440).
  Rotate the lying piece 90° counter-clockwise and lean it 10 to 12° right. Tried: the foot (grey stone) lands at the bottom, the
  lit top becomes the lit left side, the dark bottom becomes the shaded right side, so the light stays
  upper left in both states and the two states are truly the same thing. See `slim.png`.
- **It is too thick for its job at bridge length.** At 150 w long (the Ravine's 128 w gap and two rests)
  it is 49 w deep; the bed is 64 w under the rim, so nobody (a hero is 30 w) can stand below it. Cut
  raw rows 517 to 607 out of the middle (the brick hides the join): 30 w deep. The standing shell is
  then 30 w wide and 150 tall; the plan wants 44 × 135, so keep the thick one only if nobody fights below after the fall.
- Moat: length 120 w (112 w gap): 39 w deep, 24 w slimmed. Ravine: 150 w. Give the Ravine one mirrored plaster pattern or a darker tone so the two do not look copied.
- `tower-topple-moat-r2` lying 622,366,1297,680: broken end, top not level past x 1163, spare. Its standing one is joined to its shore: REJECT. Round 1 (577,430,1306,709) tapers: REJECT.
- `tower-topple`, `-b`, `-r2`, `-r2b`: REJECT all. Tiny (240 × 520 raw), whole little temples with a roof, two with a door and pediment, in soft perspective: they break the "only bare shells fall" rule. `-r2` and `-b` also have a two-tone background.
- `tower-bridge`, `-b`, `-r2`, `-r2b`: REJECT. A tower with its carved roof storeys (and a door on three) lying down; `-b` is tilted and cut off; `-r2b` is cut off at the left. Not needed any more. (Its plain body, 0,117,870,560 of `-r2b`, is a spare wall.)

| Asset         | Verdict     | File and boxes                                                                                                                                                                                                                                                                                                                                                          |
| ------------- | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| tower-shores  | USE, px 6.2 | standing 142,38,371,730; falling 449,214,864,693; lying 772,593,1333,737; wedge 384,666,456,730. Bluish grey: warm it                                                                                                                                                                                                                                                   |
| pier-topple   | USE round 1 | standing, leaning 24,17,323,762 (the second, 342,17,639,762, is the same picture); lying 662,549,1337,762, walk row 579 level x 721 to 1271, its capital stands 30 raw higher. 84 × 26 w: right for the 64 w split. `-r2` (lying 656,482,1242,730) and `-r2b` (614,457,1249,732) are fat, 33 to 36 w deep at that length, and stand straight: REJECT, or terrace spares |
| terrace piers | USE         | terrace-props 340,69,524,707: flat, plain, 20 × 70 w; rotate it for the fall; rubble 564,530,914,707                                                                                                                                                                                                                                                                    |
| tree-fall     | USE, px 6.4 | standing 16,20,296,729; leaning 314,32,757,729; lying 660,532,1358,729, walk row 604 level only x 877 to 1331 (torn roots stand 12 w higher at the left end: let them stick up beyond the gap). Crop the red litter, rows 690+                                                                                                                                          |
| dig-props     | USE, px 6.6 | post and block 67,39,340,717 (block is rows 39 to 262); post falling 398,305,759,717; block falling 547,85,871,371; fallen 767,504,1280,729. Plum shade on the block: `unpurpled`                                                                                                                                                                                       |

## Skies, far and middle layers

| Asset         | Verdict     | Notes, boxes                                                                                                                                                                                                                                                               |
| ------------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| sky-forest    | FIX         | **Two aeroplane trails cross the sky** (rows 0 to 170): repaint those rows from a clean column gradient. Rest good. Wraps x 136 to 920                                                                                                                                     |
| sky-moat      | USE         | Wraps best x 260 to 1094 (rms 6)                                                                                                                                                                                                                                           |
| sky-noon / -b | USE round 1 | Clouds are stamps of one cloud; crop x 0 to 1195 so two unlike ones show. Wraps x 44 to 1098. `-b` (x 68 to 1128): spare, cloud cut at the left                                                                                                                            |
| forest-far    | FIX         | **A lump of brick floats in the air**: remove 1210,170,1295,310. No trees past x 1115: lay some again. Keyed top, wraps x 4 to 1204. Bushes like scales: haze them                                                                                                         |
| forest-mid    | USE         | trees 0,0,371,672 (cut at left and top: set where the canopy covers it); mound 306,123,652,672; bamboo 617,1,974,672; tower 976,278,1185,672; palms 1157,7,1554,672                                                                                                        |
| forest-near   | USE         | trunk 0,0,403,537 (with spirit house 285,290,390,537); ox-cart 405,295,790,536; boundary stone with krama 785,370,906,536 (pits, not a face: checked); mound 917,349,1082,536; log 1085,375,1568,536                                                                       |
| moat-far      | USE         | rows 137 to 384; far towers read eight-sided, good. Wraps x 44 to 1076. Pale shore line rows 360 to 384 changes colour at x 850: cover with water                                                                                                                          |
| moat-mid      | USE         | two towers and trees 0,228,535,672; wall 570,496,1028,672; palms 996,221,1270,672; fig tower 1218,114,1568,672 (crown touches the edge). **No eight-sided tower**: use `tower-octagon` small                                                                               |
| moat-near     | USE         | wall 0,430,308,621; gate tower 328,242,600,621; stone box 625,463,766,621 (nested frames, dull: skip); lintel on stumps 795,504,1011,621; kapok 823,86,1195,621; scaffolded shell 1189,176,1535,621                                                                        |
| ravine-far    | USE `-r2b`  | Wraps x 112 to 1558 (rms 8). Fig tower 928,64,1275,672, bright: haze 0.45. `-r2` the same, spare. Round 1: magenta mixed into towers, REJECT                                                                                                                               |
| ravine-near   | USE, px 3.9 | stump tower 30,172,281,622; table 276,440,574,622; dead tree 525,158,808,622; boulder 750,459,1007,622; bamboo 951,112,1262,622; sledge 1200,459,1532,622                                                                                                                  |
| fig-far       | USE         | An opaque green-lit wood, only the sky is keyed. Rows 79 to 620. Wraps x 24 to 1356. Sells the zone. Plum towers: `unpurpled`                                                                                                                                              |
| fig-mid       | USE `-r2b`  | tower 24,44,378,672; frame 404,318,688,672; fig tree 527,0,1275,672; wall 1088,175,1567,672. `-r2`: crown cut by the top, a branch floats at 1312,0: spare. **Round 1 REJECT: its wall holds a carved panel of standing figures (about 1237,400,1410,550), a god's image** |
| fig-near      | PART        | floor off (rows 0 to 592): root on wall 0,332,321,592; pedestal on its side 335,415,514,592; brick heap 532,282,837,592; offering 851,410,1061,592; tripod 1076,69,1327,592; colonette stump 1343,314,1543,592                                                             |
| terrace-mid   | USE         | One joined strip. Cut: wall 0,367,467,460; tower 498,243,621,458; big tree 629,126,1100,458; tower with tree 1073,158,1278,458; frame 1296,230,1503,458; hedge row 452 down. Wraps x 468 to 1550 with a visible join                                                       |
| dig-near      | USE `-r2b`  | frame 38,365,239,565; lintels 270,387,444,565; table 476,397,731,565; baskets 759,476,1117,564; windlass 1140,394,1338,565; root column 1354,138,1530,565. `-r2` the same set, spare. Round 1: table and stump show tops, REJECT                                           |

## Back walls, water, shafts

- **dig-back** PART: rows 0 to 516 only (a flat red floor is painted below). Wraps x 92 to 1120. Its bright
  orange brick fights the dark kit: × 0.5, saturation × 0.7. Torch baked at about 1040,85,1100,350: lay `fx-flame` on it.
- **ravine-back** USE whole: best rock of the zone; × 0.55 behind the bed. Wraps poorly (rms 32): the ravine needs only 300 w, so do not tile it.
- **moat-water** PART: rows 38 to 470 only. Above is a bank, below a big brick step in perspective. Two lotus
  stems loop through it. Take the surface lines, rows 38 to 135, and let code fill the body with the picture's teal.
- **moat-surface** USE, px 5.3: rows 222 to 489, x 430 to 1230 to wrap (seam shows, hide it with a pad). Lotus pads 1,1 cut: 50,345,340,480; 435,250,720,355; 800,325,1115,470; 1270,255,1560,390. Flowers are cream with a peach heart: fine.
- **shaft-dig** USE `-r2b`: grass, sandstone, brick with a niche, laterite, shored earth with a lamp gallery; clear bands. Its right 60 px are in a teal shadow: crop to x 0 to 700 or heal. `-r2`: spare. Round 1 and `-b`: pairs of roots look like walking legs, REJECT. The niche holds a leaf stone, no figure.
- **tile-hoist-frame** USE: strips 124,0,295,1368 and 463,0,633,1368, the same: a bamboo pole in a brick slot. Tiles over rows 400 to 1188.

## Landmarks and doors

| Asset         | Verdict                     | Notes, boxes                                                                                                                                                                          |
| ------------- | --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| tower-octagon | USE round 1, 158,31,866,985 | px 5.2. Small empty tower reliefs, no figures. Three faces show, as an eight-sided tower must. `-b`: plum shade, spare                                                                |
| tower-fig     | USE round 1, 150,38,869,985 | px 5.6, reads at once. `-b` px 8, coarser                                                                                                                                             |
| sanctuary     | USE `-b`, 127,42,898,961    | Round 1 has a floor line across the picture and a carved lintel blur. Baked cast shadow at the stair: fine for noon                                                                   |
| wall-palace   | USE round 1                 | No figures: checked. The fourth panel is in shade: cut one panel 398,108,782,563 and repeat it, period 384 raw. `-b` has upturned pagoda roofs, not Khmer: REJECT                     |
| door-end      | USE `-b`, 47,127,967,897    | three-quarter, as doors are, steps to the left, stands flat. Round 1 the same with a pebble line under it (crop at row 904). Lintel is noise, not letters. The barred window is solid |
| door-end-tall | spare, 16,306,750,1251      | good; cyan right edge to tone                                                                                                                                                         |

## Rides

| Asset         | Verdict                    | Notes, boxes                                                                                                                                                                                                                                                                                  |
| ------------- | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| raft          | USE `-r2b`, 39,360,985,600 | deck row 497, planks x 143 to 890; at 96 w of deck the scale is 0.128 (hull 121 w). Lamp at 849,377,920,479. `-r2`: plum outline and a black line under it. Round 1 and `-b`: second hull and deck top show, REJECT                                                                           |
| raft-landings | USE `-r2b`                 | near 79,44,656,629, deck row 395; far jetty 911,44,1568,628, deck row 394, runs off the right edge: join the kit's kerb to it. Bell 201,75,280,238; torch 585,100,645,395 (baked flame). `-r2` (46,52,661,612 and 867,52,1568,612; deck 388) equal, spare. Round 1 shows deck tops, REJECT    |
| canoe         | USE 25,311,687,462         | the tilted one 743,253,1352,462 for a canoe going under                                                                                                                                                                                                                                       |
| ride-passing  | USE `-r2`                  | stumps 29,384,140,579; 169,287,280,579; 308,256,419,579; tilted pinnacle 451,284,758,579; post 780,343,886,579; snag with nest 896,188,1082,579; lotus 1061,430,1352,579. `-r2b`: three equal stumps, spare                                                                                   |
| hoist         | USE `-r2`, 65,168,976,864  | deck row 728; deck 100 w at scale 0.11. Remove its lantern (850,310,976,515: a slit that looks like a mask) and hang ours. `-r2b`: the lantern has two eye holes. Round 1, `-b`: deck top shows, REJECT                                                                                       |
| hoist-gear    | USE round 1                | capstan 48,50,469,387; rope drum 489,43,861,387; counterweight 896,49,1136,393; pulley and hook 1186,49,1311,387; wheels 47,440,328,724; 349,519,554,723; 574,456,841,724; 865,519,1072,723; brake post 1105,424,1333,724. **No head frame**: use the top beam of `hoist-r2`, rows 168 to 340 |

## Crossings, set pieces, platforms

| Asset           | Verdict                           | Notes, boxes                                                                                                                                                                                                                                                        |
| --------------- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| scaffold        | USE `-r2b`, 105,16,1280,752, px 8 | treads at rows 624, 528, 432, 329, 232, 136, 40: six rises of about 97. At 0.083 it is exactly six 8 w steps, 48 w up, in 98 w. No landings: add a plank from `platforms`. `-r2`: nine steps, spare. Round 1: a hoist joined on, busy                               |
| boardwalk       | USE round 1, px 6.1               | long 109,77,816,293; short 856,77,1249,293 (deck row 83); steps 109,473,462,692; bays 481,431,806,692 and 856,431,1248,692. Greenish: warm to the raft's wood                                                                                                       |
| bridge-rope     | USE `-r2b`                        | whole 62,268,394,452, deck row 404; sagging 514,269,844,498; broken 950,268,1312,504. One log per section, thin: 24 w tall at 0.13. `-r2` equal. Round 1 shows plank tops, REJECT. **No anchor posts**: take the rope post of `raft-landings-r2b`, 1000,44,1130,395 |
| dig-plank-walks | FIX                               | 52,185,328,554; 416,184,828,554; 917,185,1327,554. A strip of deck top shows: paint rows 478 to 500 as the front edge                                                                                                                                               |
| platforms       | USE, px 5.3                       | bamboo 54,49,643,362; stone 715,54,1312,361; brick 55,431,643,739; moulded stone 715,436,1313,739. All flat, tops level                                                                                                                                             |
| tile-fig-roots  | USE, px 6.9                       | arches 38,54,363,336; 391,27,673,336; 49,432,327,714; 373,432,637,715; bridge 706,68,1329,336; column 673,385,839,714; ramp 871,443,1329,714. Bridge is level only x 848 to 1204 (row 140) and rises at both ends: cut x 800 to 1250 for the 80 w pit               |
| tile-moat-piers | PART 137,207,1238,562             | One wall with a stepped arch, no stumps or post: use as the drain. Stumps from `ride-passing-r2`                                                                                                                                                                    |
| palisade-break  | USE, px 6.4                       | shut 16,91,666,691; broken left 706,92,1006,691; right 1055,91,1358,691. Fill the thin keyed slit between the leaves                                                                                                                                                |
| barricade-break | USE, px 8                         | 25,176,449,600; 487,162,943,600; 976,481,1343,600                                                                                                                                                                                                                   |
| floor-break     | USE, px 5.4                       | whole 47,325,484,460; bent 542,325,902,477; stubs 961,325,1078,460 and 1199,325,1320,460. 80 w wide = 0.183                                                                                                                                                         |
| slab-crack      | USE `-r2b`                        | 38,361,443,423; 485,361,891,423; 933,361,1337,423. Only 11 w deep at 72 w: lay kit fill under it. `-r2` 32,360,431,408 and so on, spare. Round 1: seen from above, REJECT                                                                                           |
| terrace-props   | USE                               | plinth 59,536,315,706; pier 340,69,524,707; rubble 564,530,914,707; gateway 945,207,1318,707 (leaf scrolls only)                                                                                                                                                    |

## Things a raider hides behind

| Zone   | Verdict                                                                                                               | Boxes                                                                                                                                                                                                                                                                                                        |
| ------ | --------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| cart   | USE hide-cart, 99,129,1287,698                                                                                        | px 6.4. Tarp has a dark right side: fine. `-b`: black floor, box too tall                                                                                                                                                                                                                                    |
| forest | USE mound: hide-forest 23,160,434,596; log: hide-forest 446,286,923,596; brick stack: hide-forest-r2 915,243,1335,576 | round 1 brick stack is three-quarter. `-r2` mound 32,215,411,576 spare; `-r2` log 444,290,879,576 spare. **`-r2b` REJECT**: painted on a whole forest, cannot be keyed                                                                                                                                       |
| moat   | laterite stack only: hide-moat 1010,185,1341,592                                                                      | Lintels (34,260,471,592) show tops and stand in perspective, one end carries a mark like a T. Canoes: upright on stands in round 1; seen bow-on in `-r2`, `-r2b`. REJECT. Plain block stacks of `-r2` (95,40,385,736 and 967,39,1273,737) are usable dressing. **Door frame and upturned canoe are missing** |
| ravine | USE `-r2b`                                                                                                            | boulders 47,243,465,592; brick stack with awning 506,171,888,592; stone block on rollers 928,243,1328,592. `-r2` spare. Green awning: olive                                                                                                                                                                  |
| fig    | spoil heap: hide-fig-r2b 881,309,1344,609; pinnacle: **ride-passing-r2 451,284,758,579**                              | `-r2`, `-r2b` first two pieces are upright brick pyramids, twice the same: REJECT. Round 1 rubble 23,326,418,548 stands in for the brick mass. **Root-bound mass missing**                                                                                                                                   |
| dig    | USE `-r2b` lintels 56,251,363,532 and barrel cart 1039,239,1317,528                                                   | Baskets 410,306,996,525 are 96 w wide at 36 w tall: use the left two columns and mirror, or round 1's tower 485,68,886,697. Scrolls checked: no letters                                                                                                                                                      |

## Breakables, lamps, dressing

Order in each list is the sheet's: top row, then bottom, left to right.

- **breakables-crates** USE `-r2`, px 8: crate 182,24,553,384; brick basket 735,48,1208,384; broken crate 88,560,649,720 (a jar lies in it: crop to x 430); broken basket 711,432,1064,728; bricks 1072,624,1288,720. Round 1 shows tops, REJECT. `-r2b` spare.
- **breakables-jars** USE `-r2b`, px 8: jar 223,7,512,416; resin pot 799,23,1184,417; shards 127,551,592,752; 791,592,1232,752. Round 1: shards on a white oval, REJECT. `-r2` spare.
- **breakables-camp** USE round 1, px 8: gourd rack 136,40,553,393; sacks 704,64,1025,392; broken rack 40,520,545,728; torn sacks 560,560,816,696 (three the same).
- **lamps**: torch from round 1, unlit 65,16,208,368, lit 256,16,384,369. Hanging lantern from `-r2`: straight 108,385,219,748; swung 301,391,550,748 (mirror for the other side); steel blue, warm it. Candle row `-r2` 953,75,1268,300. Oil lamp: tile-dig-dress-r2b 894,218,1058,353, the only flat one. **REJECT every lantern of `-r2b`: two black holes in a round pot read as a skull.** Bell: from raft-landings.
- **dress-offerings** USE `-r2`, px 6: spirit house 85,17,265,361; candles 308,176,617,361; fruit 659,119,940,361; oil bowls 980,272,1312,361; incense 85,413,264,731; lotus bowl 351,501,579,731; stone with krama 677,456,928,731; stone with garland 999,457,1230,731. Crop the last 6 rows (plum shadow). Round 1: tops and plum shadows, REJECT. `-r2b` spare.
- **dress-carvings** USE `-r2b`, px 6.4: pediment 25,17,490,362; colonette 542,30,940,362; pedestal 990,23,1351,362; lotus finial 25,419,263,747; brick relief 304,413,613,747; bead panel 659,612,1016,747; spout 1056,449,1337,747. From `-r2`: whole pediment 36,45,458,366. `-r2` 360,414,656,722 is a pedestal seen from above, skip. Round 1 has turned blocks, only finial 88,408,289,648. No figure in any.
- **dress-raiders** USE `-r2`, px 5.6: tarp on bricks 48,68,398,361; pot on tripod 432,60,662,361; tool rack 698,73,926,361; framed panel 976,68,1330,361; bench 48,420,315,701; rope and wood 355,501,585,701; hammock 584,425,905,559; roll 613,597,760,701; sack 798,566,904,701; yoke stand 928,457,1330,700. Lit fire: `-r2b` 478,64,672,356. Round 1: tops.
- **tile-forest-dress** USE `-r2`: grass 59,95,209,337; cycad 237,171,430,338 (emerald: olive); leaves 434,257,653,338; branch 678,226,928,337; mound 945,185,1118,338; stump with fungus 1141,77,1318,337; stone 58,514,273,677; honey jar 326,526,465,676; dry fern 511,512,637,677; earth heap 684,563,929,677; bamboo bundle 974,383,1075,677; seedling 1126,501,1334,676. `-r2b` as good.
- **tile-moat-dress** USE `-r2`: reeds 52,113,191,367; lotus 209,132,430,368; slab 457,295,720,367; colonette 755,227,1014,367; brick steps 1050,201,1334,367; grass 40,521,191,624; pots 215,468,358,624; 384,467,550,624; rope post 583,409,687,624; laterite heap 713,526,901,624; stakes 922,419,1045,624; candles 1080,484,1317,624.
- **tile-ravine-dress** USE `-r2b`: rock 52,184,268,318; grass 312,146,465,318; thorn 486,153,743,318 (pink-white tips: `unpurpled`, then toward straw); branch 768,191,984,318; brick heap 1022,136,1328,318; pale stones 49,555,212,650; stump 247,427,439,650; brick basket 465,451,704,650; rope 754,433,876,650; jar 919,421,1096,650; gourds 1136,407,1264,562; small thorn 1202,555,1326,650.
- **tile-fig-dress** USE `-r2b`: leaves 56,185,301,318; root loop 336,79,537,318; fern 576,140,743,324; brick heap 758,120,1142,318; lotus brick 1168,151,1317,318; figs and fungus 56,571,254,675; seedling 74,364,242,521; brick finial 282,397,481,674; candles 512,509,783,674; nest 775,409,1036,674; tools 1042,422,1324,674. Mushrooms are orange, bright.
- **tile-dig-dress** USE `-r2b`: basket 66,231,260,353; hoes 285,192,456,354; soil 476,262,664,353; bricks 680,192,876,353; oil lamp 894,218,1058,353; unlit torch 1071,160,1147,353; leaf stone 1178,237,1282,353; rope 110,405,219,606; gourds 285,412,428,606; bench 470,494,882,606; stump 900,435,1098,606; spade in soil 1119,392,1290,606 (a modern D grip: skip or repaint). The leaf on the stone is a leaf, not a letter.
- **tile-terrace-dress** USE `-r2`, px 8: grass 64,202,225,337; slab 268,120,393,336; colonette 449,169,712,336; incense pot 752,153,960,336; brick heap 993,159,1321,337; oil lamp 48,551,240,656; garland on a post 268,432,385,657; pry bar 432,432,601,657; finial 647,521,753,656; candles 808,497,1074,656; rope 1136,432,1248,657. `-r2b` spare.
- **Round 1 of all six `tile-*-dress`**: REJECT, turned with tops and purple cast shadows.

## Front layers and things hanging

The painter left some shapes as flat two-colour blobs with no detail; those are rejected.

- **forest-front**: trunk 0,0,345,672 USE; grass 294,396,516,672 USE; cycad 522,396,943,672 FIX (emerald, darken × 0.5); bamboo 936,272,1152,672; branch 1074,487,1536,672 USE.
- **forest-canopy** USE, five sprigs: 20,0,292,308; 346,0,604,313 (with a vine loop); 651,0,921,322; 965,0,1230,233; 1279,0,1547,354. Leaves are huge (20 w): × 0.6 and overlap several.
- **moat-front**: reeds 14,276,224,672; lotus 224,288,577,672; mooring post 584,394,936,672 USE; grass 920,432,1194,672 (emerald). REJECT the blobs 1168,367,1568,672.
- **ravine-front**: boulder 85,480,345,672; grass 655,490,843,672; dead twig 1070,381,1211,672 and brick heap 858,550,1010,672 PART (a blob touches both). REJECT the maroon and blue blobs: 365,415,665,672 (roots on one), 1010,500,1070,672, 1228,364,1568,672.
- **fig-front**: root arch 0,425,400,672; fern 340,397,619,672; bricks 583,460,1018,672; sprig 916,362,1154,672 USE. REJECT 1052,243,1568,672 (cone blobs).
- **fig-hang** USE, px 8: 9,0,273,579; 327,0,593,328; 646,0,912,376; 966,0,1233,591; 1287,0,1553,328. Lime and emerald edges: `olive_leaves`, then × 0.7.
- **dig-front** USE: beam and tassels 0,0,1568,140; loose rope 1175,0,1300,255; post 36,75,136,672; baskets 144,456,656,672; block pile 776,480,1209,672; rope coil 1232,520,1553,672.
- **terrace-front** USE: pier 0,280,184,672; drums 199,535,345,672; 356,534,502,672; bricks 502,570,656,672; grass 676,593,778,672 and three copies; slabs 1178,592,1553,672 (some top shows, low: fine).

## Effects

| Asset               | Verdict                                                                                                                                                                                       | Boxes                                                                                                                                                                                                                                                                                                                                    |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| fx-bricks           | USE `-r2b`: heaps 64,638,196,708; 247,549,692,708; 738,459,1311,708; tumbling chunks 64,264,193,366; 223,210,375,366; 389,66,556,192; 402,228,556,366; 580,59,743,192; 586,227,732,366        | chunks show a top and a side: right for things in the air. Big cubes 759,145,993,367 and 1026,60,1311,367: do not stand them on the ground                                                                                                                                                                                               |
| fx-boss             | USE `-r2b`: chips 47,103,233,304; 279,111,441,296; 495,191,601,288; 663,224,728,280; 784,232,840,280; moss 1135,160,1329,304; cracked flags 47,576,192,624; 279,519,712,656; 800,487,1328,673 | flags are seen from the front, so set them into the floor's lip. Round 1's marks are seen from above, REJECT                                                                                                                                                                                                                             |
| fx-debris           | USE, px 8                                                                                                                                                                                     | bricks 64,144,240,312; 280,144,456,312; halves 496,144,656,312; 696,152,864,312; plank 904,112,1096,392; splinter 1120,145,1184,352; bamboo 1208,120,1312,408; shards 72,424,200,552; 184,480,288,584; 72,584,216,672; stone 320,424,464,520; 312,552,464,664; laterite 504,472,688,616; cloth 832,440,1064,656; leaves right            |
| fx-leaves           | USE, px 8                                                                                                                                                                                     | turning leaf 87,64,273,409; 559,64,648,408; 728,64,840,408; 904,64,1023,409; 1072,64,1264,408; winged seed 103,488,209,704 (all five alike); burst 1040,512,1280,704. Green leaf 552,528,704,704: recolour                                                                                                                               |
| fx-dust-burst       | FIX                                                                                                                                                                                           | five frames on row 430: 16,370,241,430; 271,293,593,430; 623,254,955,430; 983,320,1311,430; 1351,375,1550,430. Hard cartoon balls, and **frame 4 has a heart-shaped hole**: fill it, blur edges by a dither, tint pale gold                                                                                                              |
| fx-dust-low         | FIX `-r2`                                                                                                                                                                                     | Round 1 and `-b` are almost black, REJECT. `-r2`, `-r2b` are thick storm clouds sloping down to the right (left and right do not meet, rms 98 and 130), pink-brown in the middle. Use rows 420 to 672 of `-r2`, luminance only, tinted gold, at most 0.25, wrapped x 408 to 1456 with a cross-fade. Better: draw it from `fx-dust-puffs` |
| fx-dust-puffs       | USE                                                                                                                                                                                           | ball 76,57,177,159; puffs 280,51,588,159; 878,51,1115,159; trickles 702,50,756,318; 1217,50,1281,318; low trails 88,254,563,356; 132,652,742,735; 885,657,1294,735; kick 898,254,1083,356; ring 870,452,1109,556; curl 364,440,589,556                                                                                                   |
| fx-dust-shafts      | USE round 1                                                                                                                                                                                   | single shafts: 79,0,376,659; 316,0,650,657; 547,0,929,653; 789,0,1190,654; 1036,0,1376,510. Angles differ by up to 10°: cut one and reuse it so all are parallel. Edges are greenish: tint                                                                                                                                               |
| fx-dapple, fx-motes | USE                                                                                                                                                                                           | dapple wraps by eye. Motes sheets 90,105,430,448; 555,130,890,460; 945,95,1291,448; twinkle six cells at rows 564 to 670                                                                                                                                                                                                                 |
| fx-light            | USE                                                                                                                                                                                           | torch disc 57,40,328,312; candle 424,41,536,160; pool 744,64,1169,160; shafts 353,263,745,664 and 570,177,968,576; sparkle 912,232,992,319; glare 1055,280,1312,544; doorway 105,408,273,728; glints 384,695,608,720; streak 833,672,1294,712                                                                                            |
| fx-flame            | USE                                                                                                                                                                                           | candle 111,21,231,281; 507,35,625,282; 901,65,1021,282; 1286,80,1433,282; torch 66,354,290,656; 455,354,685,656; 848,354,1080,656; 1242,354,1478,656 (the four torch frames barely differ)                                                                                                                                               |
| fx-water            | USE                                                                                                                                                                                           | crowns 109,114,173,163; 251,102,398,169; 464,79,660,175; 713,68,1010,186; ripples 103,286,192,311; 294,276,484,320; 585,264,860,330; wake 102,414,704,512; lap line 102,637,428,677; columns 587,556,682,666 region 556,587,666,682; 785,477,960,688; 1070,269,1272,694                                                                  |
| fx-boss-light       | USE                                                                                                                                                                                           | roar arcs 66,25,248,376; 248,65,368,344; 384,96,495,320; 504,128,600,288; ring 768,96,1305,288; eyes 616,360,703,448 and 729,360,819,448; arcs 65,416,248,743; 265,456,409,704; 432,496,529,664; burst 640,537,824,735; crack 937,384,1016,736; wash 1155,377,1304,736                                                                   |

## Life, loot, raiders

- **life-doves** USE: 36,159,352,582; 335,272,773,506; 749,90,1145,534; 1109,153,1531,491. **life-birds** USE: hornbill 32,25,403,348; 395,56,773,354; 741,118,1114,364; perched 1114,40,1343,380; egret 32,395,277,734; 251,448,468,734; 478,467,807,685 (crop the ripples under its feet, rows 705+, on land); kingfisher 820,479,959,662; 970,465,1144,702; bee-eater 1158,454,1342,749.
- **life-oxen** FIX: 22,172,528,532; 538,172,1029,532; 1039,172,1547,532. A magenta-brown strip under them (cut at row 532) and **the front ox has an udder**: paint it out. Frames 1 and 3 are the same, no "startled" pose: jolt it in code.
- **life-small** USE: monitor 40,179,286,283; 299,203,537,278; gecko 542,190,773,273; squirrel 785,125,933,278; 970,125,1119,278; 1156,131,1333,267; frog 47,339,243,463; butterfly 270,317,390,457; 411,340,555,457; dragonfly 571,338,764,463; 792,316,933,463; ant 44,525,187,660 and four more; snake 787,536,1132,658; hare 1157,487,1301,660.
- **life-bees** USE: comb with bees 54,39,456,347; without 488,39,888,320; 921,39,1320,320; swarms 107,429,394,724; 471,442,870,724; piece 1012,480,1232,677. Purple between the swarm's dots: drop every pixel that is not dark or amber.
- **loot** USE, px 16 for the item (17 to 20 painted pixels wide, so scale 0.0625 gives 16 s cells): 80,79,337,368; 400,111,656,352; 720,95,977,352; 1056,79,1281,368; 96,463,289,672; 400,431,657,688; 752,479,945,656; charm 1072,463,1264,688. **The lion charm is a shapeless lump**: draw it by hand.
- **hodman** 111,32,873,1000, **hauler** 111,48,944,1008, **shorer** 64,39,1001,1008: USE as references and stand-in stills. Whole, right-facing, krama and leather, no uniform. px 8, so 0.0625 gives 60 s tall with 2 : 1 pixels. A bright cyan line runs down each right edge: tone it to the game's rim. One pose each: no walk, throw or hit frames.

## The boss

All faces are stone lions, whole. They look more like temple lions of China (spiral curls, chest tassel, collar) than the
smooth-maned Khmer lions of the real stair: say so to the user; hiding the tassel (about 736,550,832,697 on `boss-roar`) helps.

| Asset       | Verdict             | Notes                                                                                                                                                                                                                                                                                                                                                                             |
| ----------- | ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| boss-roar   | USE 48,80,969,945   | the Roarer, standing, mouth open, amber eye, orange lichen. Turned a little to the camera, as fighters are. 110 s long = 0.119 (103 s tall, 52 w); 0.125 keeps its pixels whole. `-b` 32,48,976,992: harder cyan, spare                                                                                                                                                           |
| boss-watch  | USE 39,112,985,905  | the Watcher, crouched, moss. Its mouth is half open (plan: shut) and no ear is chipped: small paint fix                                                                                                                                                                                                                                                                           |
| boss-pounce | USE 169,62,1319,612 | the leap, pure side view, the best of them. Its head is painted smaller than in `boss-roar`: at the plan's 220 s the lion would be 40 % bigger than when it stands. Scale 0.135, 155 s long. px 6.7                                                                                                                                                                               |
| boss-stone  | USE, px 8           | asleep 55,78,439,702; waking (cracks) 488,92,872,702; at rest with garland 921,92,1304,702. Plinth is rows 544 to 702 of each: the seated lion can be lifted off it. **The garland state still has cracks**; the plan says whole at the end: lay the garland (995,265,1304,362) on the first state without its leaf (310,78,392,125). Mouth open on all: for the Watcher close it |

All face right; mirror for the other lion and accept the light flip, or shade the mirrored one. **There are three action
poses and a statue, no frames.** Cut `boss-roar` into head (mane and jaw), body, two near legs and tail for a
puppet, use `boss-watch` as the crouch and `boss-pounce` whole.

## Cards and mocks

- **card** REJECT as painted: a carved tower with its door lies broken over the pit, the figure is a stranger with two
  sabres, and it is seen from above. Use a crop of the finished game or of `mock-ravine`.
- **card-boss** USE: fine picture for the summary. Both lions have open mouths and face the camera; no letters.
- **mock-forest, -moat, -ravine, -fig, -dig, -terrace-r2b**: look references, nothing cut. `mock-ravine` is the key picture:
  the shell stands on two long posts, not on the ground; that reads better than a shell on the rim leaning over. `mock-moat`
  shows the right kit value: dark red courses, pale kerb, green lotus band. Round 1 `mock-terrace` and `-r2`: older layouts.

## How it looks put together (`scene1.png`)

Ravine, Fig and Terrace were each composed with their far layers, kit, a landmark, a hiding place and a raider.
They sit well: the hazed far layers leave the raiders clear, `fig-far` with `tower-fig` is a finished picture by
itself, `sanctuary-b` over `terrace-mid` at 0.35 haze reads as noon. What hurt: orange fills until toned as above; the
thick shell filling the bed; emerald `fig-hang`; the terrace pier brighter than everything (× 0.8).

## Missing or wrong, by how much it matters to the picture

Each prompt is for a flat side view on flat magenta. End every one with: _pixel art game sprite, crisp square
pixels, clear dark outline, on a flat solid magenta #FF00FF background, evenly spaced, not touching, no shadows on the
background, nothing touching the picture's edges, no text, no letters, no pink, no purple._

1. **Boss poses** (1:1, one job each, `boss-roar` and `boss-pounce` as image references). Without them the pair is a sliding still.
   "one great guardian lion statue of grey-buff sandstone come alive, clearly carved stone, smooth heavy barrel body, thick
   straight legs, big round head with a cap mane of small bead curls, rust-orange lichen on the mane, amber eye, short tail up its
   back, strict side profile facing right, whole body, feet on one level line: **(a)** rearing its head back, chest out, mouth
   shut, about to roar; **(b)** head thrust forward low, mouth wide open, roaring; **(c)** crouched low, hindquarters up, ready to
   leap; **(d)** landing on its front paws, hindquarters still in the air; **(e)** walking, one front leg lifted; **(f)** slumped on
   its belly, head down, stunned; no collar, no tassel, no ball, no plinth, no glow, no dust".
2. **Root strike** (`root-burst`). Round 1 is a giant thumb with a nail; `-r2` an octopus arm; `-r2b` a hollow log; all on a brick wall
   instead of coming from the floor. Until then: `tile-fig-roots` arch 49,432,327,714 rising through the floor behind a dust puff.
   "four stages side by side of the same strangler fig root bursting straight up out of the ground, straight side view at eye
   level, flat with no perspective: a low knot of pale grey root just showing, the root knee high, the root chest high, the root as
   tall as a man, thick twisted woody root with bark grooves tapering to a bent pointed tip, two thinner roots beside it, a few loose
   orange bricks tipped aside at its foot, all four feet on one level line, no wall behind it, no bricks behind it, no hollow end,
   no face, no fingers, soft green-gold light from the upper left".
3. **Fallen sandstone door frame** (moat, wave 1's cover). Until then: `fig-mid-r2b` frame 404,318,688,672 turned a quarter
   clockwise with a brick heap (`fx-bricks-r2b` 247,549,692,708) in its opening.
   "one fallen sandstone door frame lying on its long side on level ground, seen straight from the front, flat with no
   perspective, only the front faces are visible and the top surfaces are not visible: two thick grey-buff stone beams one above
   the other joined by a short upright at each end, its opening packed solid with broken orange bricks, plain worn stone with a
   single line of lotus petals, no figures, chest high and wider than tall, light from the upper left with cool teal shade".
4. **Upturned canoe** (moat, wave 2's cover). Until then: turn `canoe` 25,311,687,462 upside down, swap its light and dark rows, set it on
   two blocks from `hide-moat-r2` 967,39,1273,737.
   "one long wooden dugout canoe turned upside down resting on two low laterite blocks, exact side view, the smooth curved
   hull on top like a long low hill, dark tarred planks with tan worn streaks, a coil of rope over one end, the space under it
   solid dark teal shadow, chest high, three times wider than tall, flat with no perspective, no inside visible, no bow-on view".
5. **Rock layers for the Ravine kit.** Its block is plain orange. "a square block of natural laterite cliff rock cut straight,
   seen from the front, flat with no perspective, uneven level layers of pitted rust-orange rock, tan sand seams and dark
   red earth, rounded lumpy rim on all four sides, muted, no bricks, no grid, no dots pattern". Until then use `ravine-back`.
6. **Root-bound brick mass** (fig, a decoy). "one broken lump of old orange brick wall held tight by thick pale grey fig roots that
   wrap over it like straps with wide gaps, seen straight from the front, flat, chest high, wider than tall, solid, mossy".
   Until then: rubble (`hide-fig` 23,326,418,548) with the root loop of `tile-fig-dress-r2b`.
7. **Ground dust** (on black, 21:9). "one thin low band of dry gold ground dust along the bottom eighth of a black picture, soft
   and even from the left edge to the right edge, small faint curls, no clouds, no smoke, no sky, pale gold only". Code can do it from `fx-dust-puffs`.
8. **Mission card.** "side view, a hooded swordsman in dark green standing on a leaning bare brick tower fallen across a red rock ravine,
   dry forest and distant brick towers in gold morning light, no other people, no statue, no letters" or a frame of the finished game.
9. **Forest sky** without the two trails (paint fix, no job needed) and **forest-far** without the floating brick (paint fix).
10. **Hoist head frame** and **rope-bridge posts**: made from `hoist-r2` and `raft-landings-r2b` as above. A job only if they look weak.
11. **Swinging lantern in warm clay**: "three poses of the same small round clay lantern hanging from a rope, one square opening with a
    flame, hanging straight, swung left, swung right, side view". Recoloured `lamps-r2` will do.
12. **Brick apron variants for Fig vs Terrace.** If toning does not part them: repaint the terrace block as "large pale sandstone blocks
    in level courses, no brick".
13. **Lion charm** for the loot, 16 × 16: by hand.
