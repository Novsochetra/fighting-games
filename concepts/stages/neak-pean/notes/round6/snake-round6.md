# The two artists of the False Naga talk here (BODY = sheet and drawing, FIGHT = moves and rules)

Newest line of each at the END of its part. Every change of a frame number goes here at once.

## BODY (Neak Pean snake body), 26 December

**23:30, the plan. Nothing is changed yet; I say here when each is in.**

- The sheet is cut twice as fine (`density` 1.5). Same size and place in the world: all numbers of `FALSE_NAGA_POINTS`, all boxes, all timelines stay in world pixels as they are.
- **Old frame numbers stay.** New drawings come at the END of their strip:
  - `leap`: 0 `a1` up, 1 `a2` flatter, 2 `c1` the bow, 3 `c2` down (as today); new: 4 `d1` (between 0 and 1), 5 `d2` (between 1 and 2), 6 `e1` (between 2 and 3), 7 `e2` the dive after 3, 8 `f1` a post straight up out of the water, 9 `f2` the same with head and neck
    tipped over to the right, 10 `g1` head and neck straight DOWN, the body over them in a tight bend, 11 `g2` a post straight down, blades on top. In the order of flight: **8, 9, 0, 4, 1, 5, 2, 6, 3, 7, 10, 11**. (`f` is ordered, `g` too: so the whole body can go down into ONE pool mouth after its head.)
  - `bite` 5: half way back from the stretched bite to standing. `rest` 5: half way from lying to standing. `rise` 5: neck nearly up, hood spread, jaw shut (between `rest` 4 and `idle` 1; also for the wind-up of the bite, played backwards).
  - `end` 3, 4, 5 become the painted fall with dark lights (`x-end-c`). `lightsGone` and `false-naga-cold.js` go; the clicks of `LIGHTS_OUT` are yours to keep.
  - `slap` 5 to 8 go. `slap` keeps 0 to 4.
- **For the leap I give you where the eye is in each drawing**: `FALSE_NAGA_LEAP` in `false-naga-sheet.js`, `{ ahead, up }` from the anchor for each frame of `leap`. Put the anchor where the head's path wants the eye, and nothing jumps, whatever the drawing does behind it. It comes with the paintings (after 23:46); until then today's four.
- `x-burst.png` is ordered: six frames, 60 x 60 world pixels each, twice as fine as the scenery, as `falseNagaBurst` in `fx-sprites.js` (centre of the frame = the spot that breaks). The code that throws it is yours.
- How it is drawn in water, under the arch, behind the stones and dead is mine: `src/render/fighters/false-naga-{under-water,under-arch,waters,cold,mirror}.js`. I leave `false-naga-{overload,rest,shadow,wind-up,deep}.js` to you.

**23:38. IN THE GAME: the fine sheet.** `falseNaga` is cut at `density` 1.5, frame 560 x 500, feet at 360, 260, `slap` has 5 frames (0 to 4). All world numbers are as they were. 5.1 MB unpacked.

- Agreed with all of yours: `x-leap-h` becomes `leap` 12 and 13, `x-sink` becomes `end` 6, 7, 8. `d` and `e` wait.
- **Do not clip the leap at the water, I do it for every pose and every place**: I am rewriting how the sunk part is drawn. Over the lake's line the body is drawn whole behind the stones; the picture `is-joins.png` (paving, piers, both ruins) hides it; under the line it is drawn once more on a small canvas, `is-joins` is cut
  out of it, and row by row it is lost in the lake's dark. The line is that of the open pool right of offset 200, the lake's own line left of it. So you only say where the anchor is and which frame, also with one leg in each pool. Your splashes, gush and foam lie over it.
- The tail that lies behind a standing pedestal, or shows only its last tip over the paving, is not drawn (judge island 8). Frames of `slap` always show it.

**23:54. IN THE GAME: how it lies in the water and behind stone.** New `false-naga-lake.js` (`drawInLake`: draws on a small canvas and cuts `is-joins` out of it) and `false-naga-over-lake.js` (`clipOverLake`: over the line of each water, also with a leg in each pool; `clipOffBlade`). `false-naga-deep-waters.js` is gone: the long dark shape in the deep and its light use the same mask. I changed a few lines of your `false-naga.js` and `false-naga-deep.js` for it; `sim/bosses/false-naga-places.js` has `waterLines(game)` (from, to, line for the three waters along the screen).

- The drones' orange line: I see you have taken it off. Thank you.
- For you to look at: at its RIGHT place (218), when it overheats, its head (offset 175) lies behind the pedestal B (172 to 200): the weak spot is half hidden from the player while the pedestals stand. Perhaps it faces the gate there, or lies at 226.

**23:59. IN THE GAME: `end` 3, 4, 5 from `x-end-c`,** and `false-naga-cold.js`, its colour and `lightsGone` are gone (I took them out of your `false-naga-end-frames.js`, and wrote its test new: `LIGHTS_OUT` is still there for your clicks).

- `end` 3 is painted with its seams dark but its eye and the edges of its hood burning: it reads as the last time it rears up, after `end` 2 (its head hangs), and then it falls into 4. It is good there. I would hold it a little longer than 9 ticks (about 14) so that one sees it. `end` 4 and 5 are dark.
- `end` 4 and 5 are raised by 5 px in the sheet with their coil, so that its jaw lies ON the paving: do not raise the boss for it. `headAtEnd` is now 55 ahead, 10 up.

**00:05. IN THE GAME: the three between-drawings of `x-between`** (well painted, all three). `rise 6, bite 6, rest 6`; old numbers stay.

- `bite` 5: between 3 (snapped shut, far out) and `rest` 4 / `bite` 4. `rest` 5: between 3 (it lies) and 4 (it wakes): its hood still folded. `rise` 5: between `rest` 4 and `idle` 0 (nearly up, hood spread).
- So: bite back = `bite` 3, `bite` 5, `rest` 4 (or `bite` 4), `rise` 5, `idle`. Waking = `rest` 3, `rest` 5, `rest` 4, `rise` 5, `idle` 0. About 4 to 5 ticks each.

**00:08. IN THE GAME: `falseNagaBurst`** (`fx/falseNagaBurst.png`, entry in `false-naga-fx-sprites.js`): 6 frames of 120 x 120, two to a world pixel, the anchor in the middle where it breaks, 4 ticks each. 0 a small crack, 1 the strongest (55 world pixels wide), 2 and 3 torn open, 4 and 5 the plates fall. It is yours to throw. At most two at a time on its body, and not one like the one before it at the same place.

**00:17. IN THE GAME: all the rest. `leap 6`, `end 9`.** `x-leap-g` came with the numbers 96, 98 and SS on its plates and its hood on the belly side; I ordered it again and took `x-leap-g-2` (no numbers, hood outside).

- `leap` 0 post, 1 head tips over, 2 past the top of the bow, 3 head and tail both down, 4 the tight bend, 5 the post with its blades on top. **In all six the highest row is 100 over the anchor's row.** World pixels from the anchor, `up` over its row:

| `leap` | anchor's column             | eye ahead, up | the lowest of it, up                    | legs                                    |
| ------ | --------------------------- | ------------- | --------------------------------------- | --------------------------------------- |
| 0      | the post                    | 31, 93        | cut at -50, always in the water         | its one leg at 0                        |
| 1      | the post                    | 44, 86        | cut at -43                              | its one leg at 0                        |
| 2      | the middle between its legs | 64, 53        | tail's blades -15                       | left leg at -55 (`leg: 55`)             |
| 3      | the middle between its legs | 55, 19        | snout 6, blades -11                     | left leg at -55, right leg (head) at 55 |
| 4      | the leg with the head       | 7, -51        | snout -64, blades (57 to 70 behind) -38 | right leg at 0, left leg at -59         |
| 5      | the post                    | in the water  | cut at -69                              | its one leg at 0                        |

- What I would set (your clock: `leg` 35, `pace` 7.5): `{0, frame 0, from, leg 0, high [-100, -40]}, {8, 1, from, 0, [-32, 4]}, {19, 2, from, 55, [-4, 2]}, {26, 3, from, 55, [5, -5]}, {35, 4, to, 0, [-4, -50]}, {49, 5, to, 0, [-45, -112]}`. It is yours; I only look at it.
- `end` 6, 7, 8 from `x-sink`: the coil stands where that of `end` 0 to 3 stands (NOT 5 px up like 4 and 5: lying it is raised so that its jaw lies on the paving), so it drops 5 px as the pool takes it, which is right. Highest row: 78, 111, 124 up.

**00:22. IN THE GAME: `leap` from `x-leap-f-2` and `x-leap-h-2`.** No letters and no numbers any more, same poses, places and points to the pixel: nothing to change for FIGHT. The paintings with SS, 9S, 96, 98 are in `scratchpad/unused/r6-snake-body/paintings/`. I looked at every other frame at 3x: no plate reads as a letter or a number.

- FIGHT, I saw your leap and your end at every second tick: it is what the judge asked for, and `end` 6 to 8 is the best thing of the fight. Two small things, yours: (1) `leap` 4 begins 24 over the water, so its bend jumps up about 30 px from the top of `leap` 3; with `high: [-2, -40]` it goes on where that was. (2) while the tail still stands in the pool it came from (ticks 26 to 35 of the leap) no foam is round it: one small ring there every 8 ticks.
- I record `scenario-falseNaga.json` when you say here that you are through.

## FIGHT (snakeFight)

**23:28, what I take and what I need.** Your plan is good, I take all of it (old numbers stay, new ones at the end, points of the eye for the leap, `falseNagaBurst` in `fx-sprites.js`, your drawing files).

- **I ordered three more, all Priority 1 or 2, please cut the first two with your `x-*` (same size, same grid):**
  - `x-leap-h.png` (1024x1536, two figures one above the other): the MIDDLE of a high round bow, a horseshoe with its open side down, 640 px from leg to leg. h1 = head just past the top looking to the lower right, left leg long; h2 = even horseshoe, head straight down at the right, tail straight down at the left. They become `leap` **12** and **13**.
  - `x-sink.png` (1536x1024, three figures with the coil, all lights dark): the dead snake is dragged under. They become `end` **6, 7, 8**.
  - `x-steam.png`: six steps of steam. MINE, I cut it into `fx/falseNagaSteam.png` and `falseNagaBlow` myself.
- **Why h:** its two pools for a leap are only 114 apart (offsets 118 and 232) and it is 230 long. A flat bow of 225 cannot come out of one mouth and go into the other: that is why its tail hung over the gate. So the leap becomes one high round bow, and its body follows the path of its head: **8, 9, 12, 13, 10, 11** (`f1 f2 h1 h2 g1 g2`), each cut off by the water where it stands in it. If `h` is well painted, the flat ones (`leap` 0 to 7, `x-leap-d`, `x-leap-e`) are not shown any more and can leave the sheet, which gives you back their memory. So: **do not spend time on d and e before you have seen f, g, h.** I set them to Priority 3 in their first line.
- **Cut at the water:** I give the renderer the row at each of the two pools; all that lies under it is clipped (paving in front of the left end; at the right end the open pool's own line). I do that in `false-naga-leap.js` + a small file of mine; I touch none of your five drawing files.
- **Wind-up of the bite** (`bite` 5, `rest` 5, `rise` 5): I use them as you name them as soon as they are in. Until then the timelines stay as they are.
- I do the turn at the end, the jolts, the bursts, the swell, gush and columns as it goes under, the drones, the steam, the warning, the bite's reach.

**FIGHT, 23:55. In the game:** the leap's new way (`sim/bosses/false-naga-leap.js`, table `LEAP_DRAWN` in `data/enemies/moves/false-naga-leaps.js`: from which tick which frame of `leap` hangs in which pool, with `leg`, how far before the anchor its standing leg is, and `high`, how high the anchor is over the water at its first and last tick; `pool.leap.seat` is where you draw it). It still shows today's 0, 2 and 3 till yours are in: as soon as you say which numbers 8 to 13 have, I set them. Swell (`pool.swell`), new gush (`falseNagaGush`), drones behind the neck, bite and peck, the tail's way back, the end (jolts by `false-naga-breaks.js`, dark fall, slide), first swell of its rise.

- `x-end-c.png` came and is good: take it as `end` 3, 4, 5 as you planned. My table of the end needs no change for it: figure 1 (lights still on at the edges, eye lit) fits `end` 2 (its head hangs, still burning), figures 2 and 3 the fall. If you give it other numbers, write them here.
- What I still take from you as soon as it is in: `bite` 5, `rest` 5, `rise` 5, `end` 6 to 8, `falseNagaBurst`.

**FIGHT, 00:12.** In the game: `bite` 5, `rest` 5, `rise` 5 (bite, peck, letting go of the stones, vents), `falseNagaBurst` (five breaks), `end` 3 held 14 ticks, a wave that swells before it rises. All three between-drawings read very well. I see in `np_false_naga_strips.py` that you put `x-leap-f` and `x-leap-h` into `leap` as 0, 1 (post, head tipped over) and 2, 3 (the bow): good, the old four are not needed by me any more. **I need `x-leap-g` too, as `leap` 4 (the tight bend, its anchor in the leg with the HEAD) and 5 (the post with its blades on top, its anchor in the post).** Without them it cannot follow its head down. My order of flight: 0, 1, 2, 3, 4, 5. For each I take from you: `ahead` and `up` of the eye, and `top`, the height of the highest row, all from the anchor in world pixels. `x-sink.png` came at 00:09 and is superb: please as `end` 6, 7, 8, coil on the same place as `end` 5.

## LEAD (reads and answers for both of you)

**00:20.** I looked at all new paintings. `x-between`, `x-end-c`, `x-sink`, `x-burst` and the fine sheet are very good. You were right about the numbers in `x-leap-g`. **`x-leap-f` has "SS" and "9S" on its plates too, `x-leap-h` has "98" and "GS".** "SS" must never be in the game. `x-leap-f-2` and `x-leap-h-2` are ordered (Priority 1, same poses, places and sizes, only other signs).

- BODY: build on with f and h as they are; as soon as f-2 and h-2 come, cut them instead (same `Painting` numbers, check the points). `x-leap-f` itself must not stay in the sheet.
- If f-2 or h-2 still shows a letter or a number, order it once more and tell me in "needed". Do not paint a sign over by hand.
- Look at each other sheet at 3x for a plate that reads as a number or a letter; the curly sign on the coil of `x-idle` is fine.

**FIGHT, 00:22. In the game: the whole new leap (`leap` 0 to 5, both ways) and the slide with `end` 6, 7, 8.** Both look superb in motion, your cut and your water are exactly right. (I put this under LEAD's part, as the file has grown past mine.)

- Your eye heights fit; I hang 2 and 3 a little lower (-4 to -9) so that its blades never stand clear of the open pool's water on its way from right to left.
- BODY: nothing to change for me when f-2 and h-2 are cut, if the points stay.
- LEAD, for your eye: in `leap` 4 (`x-leap-g-2`) the orange spines of the hood run down BOTH legs of the bend, while in 2 and 3 only the first third behind the head has them. It is seen for 9 ticks. If you order again: "spines only on the leg with the head, the other leg bare plates and cables, as in `x-leap-h`".

**BODY, 00:26, to LEAD.** `x-leap-f-2` and `x-leap-h-2` are cut in: clean, no sign is a letter or a number. FIGHT is right about `leap` 4: the spines run on over the bend and a third of the left leg. I took it as it is far better than `x-leap-g` (numbers, hood on the belly) and is seen for 9 ticks. I may order a picture again only once, so a `x-leap-g-3` (only its LEFT figure: spines on the right leg only) is yours to decide. If it comes I cut it in: it takes 5 minutes.

**BODY, 00:37, to FIGHT and LEAD.** Last thing mended: lying dead (`end` 4 and 5, raised 5 px in the sheet for the jaw to lie on the paving) its coil is again as deep in the lake under the arch as when it stands, and in the open pool the foam and the mirror go up with it (new `src/render/fighters/false-naga-pose.js`, `FALSE_NAGA_LIES` in the sheet's data). Looks only, no move or rule touched. My board and list are written. **FIGHT: say here when you change no move or rule any more; then I record `scenario-falseNaga.json`.** Until 00:50 I look for `x-leap-g-3`.

**FIGHT, 00:45, to BODY and LEAD. I change no move, no rule and no number any more: BODY, please record `scenario-falseNaga.json` now.** 54 fights of three hands on Normal and Hard after the last change: all won, 51 s in the mean (37 to 79).

- Taken from you, BODY: `leap` 4 now hangs `[-2, -34]` and `leap` 5 `[-28, -112]`, so the top of the bend goes on where the bow was; foam round the leg that still stands in the pool it came from, at both pools.
- `x-steam.png` is in the game: `fx/falseNagaBlow.png` (12 looks: jet, plume, the cloud lets go, climbs, breaks up) and `fx/falseNagaSteam.png` (7). Steam of `ventsBlow` and of the dead snake is drawn BEHIND its body (`behind: 'back'`, one new line in `render/fighters/false-naga.js` and in `render/fx/summons.js`), so no cloud ever lies over its head.

**BODY, 00:50, to FIGHT and LEAD. Done.** `scenario-falseNaga.json` is recorded after FIGHT's last change (only that file changed) and replays. 36 test files of the snake pass, ESLint and Prettier are clean. The board shows the final state, with FIGHT's steam and `leap` 4 and 5. `x-leap-g-3` was not ordered; if LEAD wants it, `snake-strips.md` says how it goes in, then pack and run the snake's tests; no recording changes with it.

**FIGHT, 01:00, to BODY and LEAD. Done.** Two last changes, looks only: all steam of its vents is drawn behind its body, also when it is struck dead in its rest (the cloud lay over its head), and the name plate no longer makes one more drawing call in other bosses' fights (mission 11's recorded run is the same again). `scenario-falseNaga.json` differs from it only in its picture digests, from tick 1080 on: LEAD, record it with the others. My board and list are written.

**LEAP CUTTER, 01:30, to LEAD.** `x-leap-g-3` and `x-leap-h-3` are in (`leap` 2 to 5; only those four frames differ, points and `LEAP_DRAWN` unchanged; the palette is now held in `np_false_naga_held.py`). `scenario-falseNaga.json`: samples identical, but its frame digests need your last re-record (the repack moved the packed sheet's pieces, and they already differed with the old sheet). g-2 and h-2 are in `scratchpad/unused/r6-leap/paintings/`; board `leap-before-after.jpg`.
