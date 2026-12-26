# BODY: the snake's sheet, its strips and points (round 6, kept true)

**In the game: `falseNaga` in `ENEMY_SPRITES` (`neak-pean-sheets.js`), its sheet, packed form (6 MB unpacked) and atlas.** What the two artists of the snake told each other: `snake-round6.md`.

## The frame

- 560 x 500, anchor x 360, y 260, `density` 1.5 at scale 1.5: one pixel of the sheet is one pixel of the 768 x 432 canvas, TWO to a pixel of the 384 x 216 screen, as fine as the hero. All numbers below and all points are world pixels.
- The anchor's column is the middle of the coil, its row the line of the coil's top (paving, water). The coil's foot lies 22 under it. The coil is 59 wide (29 ahead, 30 behind), its tail with the blades reaches 57 behind.
- The coil holds still from frame to frame, in all strips but `leap`: one place, one size, cut on the same grid of cells. `end` 4 and 5 are raised by 5 sheet pixels with their coil, so that the dead jaw lies ON the paving.
- `leap`: its highest row is 100 over the anchor's row in every frame. The anchor's column is the leg that stands in a pool (0, 1, 4, 5) or the middle between both legs, which stand 55 to either side (2, 3).

## The strips

| Strip     | Frames                                                                                                                                                                                                                                      | How they follow each other                                                                                         |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| `idle` 3  | 0 stands, 1 neck forward and lower, hood wide, jaw open, 2 neck back and up, hood half shut, pincers click                                                                                                                                  | a slow breath: 0 (16 ticks), 1 (22), 0 (12), 2 (22)                                                                |
| `rise` 6  | 0 dark, head bowed, a post; 1 looks up, the eye burns; 2 the three lowest blades come out; 3 all half way; 4 hood open; 5 between `rest` 4 and `idle` 0                                                                                     | up: 0 while it comes out of the water, 1 hold (12), 2 (4), 3 (4), 4. Down: 4, 3, 2 (3 each), 1 (5), 0 and it sinks |
| `bolts` 5 | 0 winds up, light between the plates of the throat; 1 stretches up; 2 high, throat open; 3 snaps forward; 4 has spat                                                                                                                        | 0 hold, 1 (4), 2 hold, 3 (2), 4. For three shots: 2, 3, 4, 2, 3, 4 ...                                             |
| `bite` 6  | 0 winds up; 1 shoots out, jaw half open; 2 all its length, jaw wide; 3 snapped shut; 4 draws its neck in; 5 between 3 and `rest` 4                                                                                                          | 0 hold (the tell), 1 (2), 2 (strikes), 3 hold, 5, `rest` 4, `rise` 5, idle                                         |
| `slap` 5  | 0 tail rises on the left; 1 blades as high as its head; 2 over the hood; 3 THE BOW over its head, crouched; 4 whips over and strikes                                                                                                        | 0, 1, 2 (5 each), 3 long hold (the tell), 4, and back over 3, 2, 0                                                 |
| `rest` 6  | 0 sags; 1 falls forward; 2 lies, vents open and orange; 3 a little lower, vents dark; 4 wakes, its eye burns; 5 between 3 and 4                                                                                                             | 0 (8), 1 (5), then 2 and 3 in turn, 14 each, as it pants; 5, 4, `rise` 5, idle                                     |
| `hurt` 3  | 0 flung back; 1 twisted away, arms up; 2 finds its balance, hood shut                                                                                                                                                                       |                                                                                                                    |
| `call` 3  | 0 bowed, shut, dark; 1 snaps open, every blade burns; 2 every second blade burns, it calls                                                                                                                                                  | 0 (10), 1 hold, then 1 and 2 in turn, 5 each: a signal of light                                                    |
| `over` 9  | 0 crouched flat; 1 half way up; 2 rises; 3 at its full height; then the sway: 4 far over to the front, 5 half way, 6 upright, arms wide, 7 leans back, 8 far back                                                                           | begins 0 hold, 1 (4), 2 (4), 3 hold. Sways 4 5 6 7 8 7 6 5 4: ends (4, 8) 12 ticks, the others 6                   |
| `leap` 6  | 0 straight up, a post; 1 its head tips over; 2 its head is past the top of a high bow; 3 head and tail both down; 4 its rear half follows round a tight bend; 5 a post again, its blades on top                                             | 0 to 5; when and how high each hangs: `LEAP_DRAWN` in `data/enemies/moves/false-naga-leaps.js`                     |
| `end` 9   | 0 a last jolt; 1 bends; 2 hangs, one spark in the eye; 3 rears up a last time, its seams dark; 4 has fallen, every light painted dark; 5 lies flatter; 6 the pool drags its neck back; 7 its head falls back; 8 only its open jaw stands up | 0 hold, 1 (8), 2 hold, 3 (14), 4, 5 hold; 6, 7, 8 as it goes under                                                 |

## How high and how far each reaches (over the row, ahead of the anchor)

`idle` 100 up. `rise` 91, 102, 102, 103, 111. `bolts` 2: 120 up. `bite` 2: 85 ahead, 3: 76. `slap` 3: 96 up, blades 60 ahead. `rest` 2: 35 up, 55 ahead. `call` 1 and 2: 108 up. `over` 3: 125 up. `leap`: 100. `end` 5: 40 up, 62 ahead; 6, 7, 8: 78, 111, 124 up.

## Points

In `FALSE_NAGA_POINTS`, measured on the frames as they are now; `test/unit/data/false-naga-sheet.test.js` holds them to the painted machine, and the coil to its place.

## How it is cut

One pixel of the sheet is one square cell of the painting. The cell is as big as makes the coil 59 world pixels (118 of the sheet) wide: the coil of every painting is laid over that of `x-idle` (size and place), so head, neck and coil have
one size in all strips and the coil holds still. A cell takes the kind that fills most of it (its light, its line, bone, metal; the light counts 1.35 times), then the painted tone nearest to all of that kind in it: no tone is mixed. 64
colours of the painter for all strips, and one more for the glow of its light when it calls. Each figure has its own start of its cells, where its eye and its alien signs read best, so a sign is the same in every frame. Nothing is drawn.

## How a new painting is cut in

In `concepts/stages/neak-pean/scripts/`, with `~/flux3-env/bin/python`:

1. Look at the painting: same figure, coil as wide as in the others. If not, the pose of today is better.
2. Give it a rough line in `PAINTED` of `np_false_naga_strips.py`, `'x-new': Painting(<coil's width / 59>, ((<middle of the first coil>, <row of its foot>), ...), ((0, 0), ...), rows=<two rows of figures>)`, and put its poses at the END of
   their strips in `STRIPS`: old numbers never move. The strip's count in `FALSE_NAGA_STRIPS` (`src/data/enemies/false-naga-sheet.js`) goes with it.
3. `np_false_naga_measure.py x-new` prints the true line (cell, places, starts): put it in place of the rough one. A leap has no coil: its cell is 6 and its places are set by hand, and only the starts are searched.
4. `np_false_naga.py`, then from the repo's root `python3 tools/pack_enemy_sheets.py falseNaga`. If a pose does not fit its frame it says so.
5. Points that moved go in `false-naga-sheet.js`; then `test/unit/data/{false-naga-sheet,enemy-atlas}.test.js`, `test/regression/bugs/{boss-frames-cut-off,boss-art-pixel-art,enemy-sheet-memory}.test.js`, and `scenario-falseNaga.json` once more.

## How it lies in the water and behind stone

- `render/fighters/false-naga-lake.js`: its sunk part, its long shape and its mirror are drawn on a small canvas from which the zone's own stones (`dress/is-joins.png`) are cut out. So every stone hides it by the stone's own edge, and no line stands upright on it.
- `false-naga-under-water.js`: under the line of each water (the lake's row 168, the open pool's 156) the lake's colour lies on it more with each row, and 13 rows down nothing of it is left: no closed foot. In the arch it stands 5 rows lower.
- `false-naga-over-lake.js`: over the line. The tail's blade that lies behind it is not drawn where less than 12 rows of it show over the paving or a standing pedestal is before it.

## Which paintings are in it

`x-idle, x-rise, x-rise-b, x-rest, x-rest-b, x-slap-a, x-slap-c, x-bite, x-bite-b, x-between, x-call, x-bolts, x-bolts-b, x-end-a, x-end-c, x-sink, x-hurt, x-over-a, x-over-b, x-over-c, x-leap-f-2, x-leap-g-2, x-leap-h-2`; `x-burst` is `fx/falseNagaBurst.png` (`np_false_naga_burst.py`).
Not used and moved to `scratchpad/unused/r6-snake-body/paintings/`: `x-leap-a, -b, -c` (flat leap), `x-leap-f, -g, -h` (letters and numbers on the plates).

Weak: in `leap` 4 the spines of the hood run on over the bend and down a third of the tail's leg (9 ticks). A `x-leap-g-3`, "spines only on the leg with the head", would cure it: same poses, put its name in `PAINTED` and in `leap` in place of `x-leap-g-2`.
