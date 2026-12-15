# Koh Ker (mission 17), autotile rebuild: quality round 2

Reviewer: a fresh Fable reviewer who built nothing here and did not write round 1. Date
2026-12-14. Build: worktree `.claude/worktrees/agent-a3a384a744a26ada9` (branch
`claude/koh-ker-tiles`), the real game on port 8975, mission index 16, in a tab of my own, closed
at the end. No game code or art was touched. Round 1's scores were not carried over: every mark
below is from this round's frames.

How it was looked at: the game's own frame loop was taken over before it started and stepped by
hand, one tick at a time, and every frame was read straight off the game's canvas (768 x 432).

- Every screen of the five zones, the hero placed on the road and the camera set (`z*-cam-<x>`).
- The whole mission played start to end by the map tour's autopilot: ten cover ambushes from tuft
  to landing (`amb-<cover x>`, eight frames each), the boss twice, in both phases, his fall, the
  loot and the way out through the sanctuary's door.
- The three rides ridden again one by one, a frame kept every 4 ticks, shown every 12 ticks in
  sheets (`ride*-sheet-*`) and at full size where they arrive.
- Close crops at 6 screen pixels per game pixel (`crop-*-x3`): corners, risers, the cave, thin
  ledges, stairs, gap faces, fills and the small dressing.
- Standing still for 45 ticks on 15 screens and comparing the frames, to see what moves.

Shots are in `round-2/` (119 files). All x below are world x; ride times are the ride's own ticks.

Not checked: sound; a second hero; two of the twelve hiding raiders (covers 1792 and 2276 had
already been left when the hero came, because my autopilot knocks a long fight out); cloud drift
over more than 45 ticks.

## Verdict: FAIL

Round 1's worst faults are gone: no floating slab on any ride, no row of bottom pieces through a
wall, no ruled shade band on the road, the three stone kits now match their painted walls, the
bridge's ledges are corbels. The edges are what the user asked for on all five kits.

It still fails on four things:

1. the last second of every ride is a bare wall of tile grid;
2. Lower Tiers keeps its see-through far tier with a checkered line and a window of sky under it;
3. the back walls made from the kits are flat grey panels with stepped ends, in both tier zones;
4. the earth fill is one hatch texture over a whole screen, and the first screen is still flat.

## Scores

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map, terrain, dressing |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------------------- |
| Jungle Road | 8.5         | 8           | 8              | 8        | 8              | 7.5                         |
| The Moat    | 9           | 8.5         | 8              | 8        | 8              | 8                           |
| Lower Tiers | 7.5         | 7.5         | 8              | 7.5      | 8              | 7.5                         |
| Upper Tiers | 8           | 7.5         | 8              | 8        | 8              | 8                           |
| The Summit  | 8.5         | 8.5         | 8.5            | 8        | 8              | 8                           |

| Ride               | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| ------------------ | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Ride 1, hoist      | 8           | 7.5         | 8              | 8        | 7.5            | 7               |
| Ride 2, pedestal   | 8           | 7           | 8              | 7.5      | 7              | 7               |
| Ride 3, to the top | 8           | 7.5         | 8              | 7.5      | 7.5            | 7               |

## Against the user's words

| What they asked                                   | Result                                                                                                                                                                         | Shots                                                                                     |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- |
| One block per material, consistent across the map | Yes. Inside a zone every piece is the same everywhere, and no two pieces of a kit differ in colour. The kits now sit with their paintings in play. Not on the rides: see fixes | every `z*-cam-*`, `ride2-pedestal-296`                                                    |
| Rounded top corners, grass wrapping over them     | Yes on all five kits, steps, piers, ledges and gap faces included. Earth's 8 px steps show a small orange peg at each corner under the tuft                                    | `crop-z2-piers-x3`, `crop-z3-tunnel-stair-x3`, `crop-z4-stair-x3`, `crop-z1-stair-up-x3`  |
| Dark outline and lit rim on every side            | Yes: a pale rim on the left and top, a darker line right and under. Laterite's outline is now only one step darker than its joints, enough on the water                        | `crop-z2-piers-x3`, `crop-z4-gap-faces-x3`, `crop-z1-thin-ledge-x3`, `crop-z4-corbels-x3` |
| No fill cut straight through                      | True in play. On ride 2 the kit's wall ends against the painted shaft in one ruled line                                                                                        | `crop-ride2-seam-332-x3`                                                                  |
| Colour matches                                    | Laterite, sandstone, upper and summit match their painted walls in play. The kit-made back walls and all three ride walls do not                                               | `z2-cam-2400`, `z3-cam-3972`, `z4-cam-5424`, `crop-z4-back-wall-end-x3`, `ride3-top-140`  |
| Raiders hide and jump out                         | Works at all ten covers recorded: tuft, tell, leaf burst, a high vault, landing                                                                                                | `amb-524`, `amb-3678`, `amb-5176`, `amb-2720` and six more                                |
| Terrain never flat                                | One flat screen left: 0 to 304. The moat's bank now has its mound                                                                                                              | `z1-cam-0000`, `z1-cam-1200`                                                              |
| No ladders                                        | None                                                                                                                                                                           | all                                                                                       |
| Doors flat on one ground line                     | Both: the rest house on the road, the sanctuary on its plinth with painted steps                                                                                               | `crop-z1-entry-door-x3`, `z5-door-end-2`, `crop-z5-door-plinth-x3`                        |
| Brick blocks gone                                 | Yes, only painted brick props                                                                                                                                                  | `z1-cam-0600`, `z1-cam-0900`                                                              |

## What is good

- The Moat is the best zone of the rebuild: piers out of the water with wrapped grass and a lit
  rim, the quay's wall with split courses, moss and drain arches, lotus, ripples, dragonflies,
  the egret, the spout's foam, the whole pyramid behind (`z2-cam-1800`, `z2-cam-2100`,
  `crop-z2-piers-x3`, `crop-z2-wall-fill-x3`).
- Stairs in every kit: each tread a block with its own cap and rim, on the grid
  (`crop-z3-tunnel-stair-x3`, `crop-z4-stair-x3`, `crop-z2-bank-steps-x3`).
- The cave under the bank: outlined mouth, stone back, lamp pool, the trunk as its roof, and the
  hero reads in it (`crop-z1-cave-x3`).
- The upper kit is now the painted tier's cream stone with lichen, and its blocks vary
  (`z4-cam-5250`, `z4-cam-5424`).
- The bridge's two ledges stand out of the gap's walls as corbels (`crop-z4-corbels-x3`).
- The storm: the sky of the Upper Tiers, rain and the darker grade in the boss's second phase,
  the sun fan after his fall (`z4-cam-4950`, `z5-boss-3-landslide`, `z5-door-end-2`).
- Something moves on every screen checked: leaves, motes, parakeets, candles and the cookfire on
  the road; water, ripples and dragonflies on the moat; birds and dust on the tiers; rain, wind
  and the mast's sparks above.
- Light is from the upper left on every prop looked at: the Red Gate, the pedestals, the cover
  stacks, the hanging blocks. No wrong-side light found.
- The small dressing stands on the ground line, nothing sunk or cut (`crop-z1-cart-anthill-x3`,
  `crop-z3-landing-dressing-x3`, `crop-z4-mast-dressing-x3`, `crop-z5-door-plinth-x3`).

## Fixes, every mark under 8

### Jungle Road

**Tile map 7.5**

1. The earth fill is one diagonal-hatch texture, pale strokes on dark brown, the same stroke on
   every tile. Over the yard, 844 to 1164 and 64 px deep, it covers 45% of the screen and reads
   as wallpaper; the burrows, cracks and carved blocks are too few and too faint to break it
   (`z1-cam-0900`, `crop-z1-yard-fill-x3`). Lower the stroke's contrast by about a third and add
   two or three plain fill tiles with no stroke, so the insets carry the detail.
2. 0 to 304 is still one flat line, four fifths of the first screen (`z1-cam-0000`). Round 1's
   mound went in at 304 to 384, past it. A low root hump at about 150 to 230 keeps the door's
   ground line and breaks the run.
3. On the 8 px steps (396 to 420, 572 to 636, 1164 to 1244) each corner shows a 2 px orange peg
   under the tuft, so a stair reads as a row of pegs (`crop-z1-stair-up-x3`,
   `crop-z1-first-step-x3`). Give the short riser the left edge's rim, top to bottom.

### The Moat

Nothing under 8. Worth doing:

- at 1660 the earth bank and the laterite quay still meet in one ruled line from grass to water,
  two different grass caps side by side; the roots hung there do not hide it
  (`crop-z2-earth-laterite-seam-x3`);
- the spout at 2426 is a darker, noisier painted piece than the kit round it
  (`crop-z2-spout-x3`);
- the hero is lost in the Red Gate's dark doorway at about 2561 (`crop-z2-gate-hero-x3`).

### Lower Tiers

**Environment 7.5, composition 7.5**

4. The far tier is still a see-through pale slab across the sky of the whole zone, 3204 to 4356. Its lower edge is a ruled line of 1 px checker, and from 3537 to 3629 a window of sky
   and cloud shows under it, between two pieces of the painted wall (`crop-z3-far-band-window-x2`,
   `crop-z3-far-tier-x2`, `z3-cam-3500`). It reads as a layer fault. Round 1 asked for this
   (its item 8) and it is unchanged. Make the far tier opaque haze-coloured stone with a broken
   top and no checker, and close the window with the painted wall.
5. In the crane yard, 4140 to 4350, the hero and the raiders are dark figures on the dark brick
   band and the scaffolds, and are hard to follow in a fight (`play-lower-tiers-sheet`, frames
   71 to 79; `z3-cam-3972`). Lift the brick band behind the walk line by a step, or put the
   yard's pale dust wash behind the fighters.

**Lighting 7.5**

6. The pit at 3855 to 3903 is covered by a brown rectangle with ruled top and right edges, which
   cuts the painted dark arch in half (`crop-z3-pit-hangblock-x3`, `z3-cam-3800` at screen
   x 115 to 235). Shape the pit's back to the arch, or fade its edges.

**Tile map 7.5**

7. The back wall made from the kit at 3304 to 3434 (the spec lays the same at 3504 to 3556) is a
   flat grey-olive panel of
   16 px blocks with almost no joints, under a painted wall of 8 px courses, and its left end steps
   down in whole blocks like a ghost stair (`crop-z3-broken-back-end-x3`, `z3-cam-3204` at
   screen x 225 to 440). It needs the kit's own joints and rim at lower contrast, a top edge, and
   a broken end that is rubble, not steps.
8. The slots with a red sill are still set bare into the wall at about 3333, 3814, 3975 and 4153
   (`crop-z3-tunnel-stair-x3`, `crop-z3-crane-yard-x3`, `crop-z3-wall-fill-x3`). Round 1's item
   14, unchanged. Frame them as a putlog hole with a stone surround, or take them out.
9. The crack at about 3941 is a navy zigzag, the only blue line on a honey wall
   (`crop-z3-wall-fill-x3`). Draw cracks in the joint's dark brown.
10. Every joint crossing carries the same pale pip, so the wall reads as a studded grid
    (`crop-z3-crane-yard-x3`, `crop-ride1-wall-300-x3`). Keep the pip on about one crossing in
    four.

### Upper Tiers

**Composition 7.5**

11. The kit-made back wall, 4752 to 4952 and 5112 to 5392, is a flat olive panel with square,
    stepped ends and no top edge, right behind the fighters (`crop-z4-back-wall-end-x3`,
    `z4-cam-4656`, `z4-cam-4950`). Same fix as 7.
12. The far band is a flat grey strip with a noisy top across all four screens, 4656 to 5808,
    and it runs on past the back wall's ends, so it cannot be that wall's coping
    (`crop-z4-far-band-x2`, `z4-cam-4656`). Round 1's item 17, unchanged. Break it into two or
    three far terraces with gaps of sky, or drop it: the storm sky needs no help.

Not under 8, worth doing: the navy crack again at 4896 and down the gap's edge at 5553
(`crop-z4-cornice-crack-x3`, `crop-z4-gap-faces-x3`); the moss tufts under the two corbels hang
2 px clear of them at about 4990 and 5040 (`crop-z4-corbels-x3`); 5552 to 5712 is 160 px of flat
ground before the lift (`z4-cam-5424`).

### The Summit

Nothing under 8. Worth doing: every block carries the same four grey-blue blotches in its
corners (`crop-z5-summit-ground-x3`). On the summit only five courses show and it passes; on the
last ride it is the whole wall (fix 15).

### Rides

**All three: composition, colour, tiles**

13. Each ride ends on a bare wall of the arriving zone's kit: the hoist for ticks 280 to 350
    with nothing else on the screen but the two towers (`ride1-hoist-300`, `ride1-hoist-356`),
    the pedestal for ticks 288 to 350 (`ride2-pedestal-296`, `ride2-pedestal-332`), the last
    ride for ticks 112 to 170 (`ride3-top-112`, `ride3-top-140`). This cured round 1's floating
    slab, and the picture is now sound: the lift climbs the tier's own front wall. But the
    painted shafts are the best pictures in the mission and the last second of each is a tile
    grid. Carry the shaft's painting up to within three or four courses of the walk line and let
    the kit take over only there, under a cornice or a root line, as the Upper Tiers' own
    cornice at 4792 to 4920 does.
14. The painted shaft and the kit are two stones for one wall, changed within four ticks with
    nothing across the joint: honey ashlar with stains and brick bands to a plain tan grid at
    about hoist tick 278, cream ashlar to grey-khaki at about pedestal tick 284 and last-ride
    tick 110
    (`ride1-hoist-sheet-c`, `ride2-pedestal-sheet-c`, `ride3-top-sheet-b`).
15. The fill was not made to fill a screen: one keyhole stain about twelve times on the hoist's
    wall (`ride1-hoist-300`), the same four blotches on every block of the last ride's
    (`crop-ride3-wall-140-x3`). Fix 13 removes most of it; what stays needs stains on about one
    block in six.

**Ride 2: composition 7, lighting 7.5, colour 7**

16. The wall comes in as a flat grey-khaki rectangle, screen x 195 to 605, square at both sides,
    and meets the painted dark shaft in one ruled line at screen x 605, two block sizes side by
    side (`ride2-pedestal-296`, `crop-ride2-seam-332-x3`). Round 1's item 26, half done: the row
    of bottom pieces is gone, the bare rectangle is not.
17. Between about ticks 350 and 372 the same wall turns from grey-khaki to cream as the depth shade
    lifts, a colour change in plain sight (`ride2-pedestal-332` against `ride2-pedestal-364`,
    `ride2-pedestal-sheet-d`). Shade by depth under the walk line in the kit's own darker
    tones, not toward grey.
18. At tick 364 the shaft's dark wall shows in the open air under the rope bridge, where the
    zone has sky (`ride2-pedestal-364`, right third).

**Ride 3: lighting 7.5**

19. On arrival the plinth's wall is shaded in three flat steps that follow the walk line's
    stair, bright, khaki, grey (`ride3-top-176`). One or two more steps, or a dithered row
    between them.

## Seen, not scored

- The boss turns into a flat silhouette for many frames of a combo: flat yellow as he winds up
  a Swipe, flat white while he is juggled, about 150 by 190 px and over the sanctuary
  (`z5-boss-flash-sheet`, `z5-boss-2-fight`). It looks engine-wide, and Me Thmor is still the
  Rust Colossus stand-in. On this pale summit a white boss reads as a hole in the picture; a
  tint over his own colours would not.
- Raiders flash white the same way in every fight (`amb-3678`).
- The start of a mission from inside a running one left the hero-select menu on the stack and
  the canvas undrawn. This is the tour's `startMission` called by hand, not the game.

## Fix list by owner

### Coder: geometry, specs, the tile engine, effects code

1. Rides: draw the painted shaft up to three or four courses under the arriving walk line, the
   kit only above that (13, 14, 16).
2. Ride 2: no kit rectangle beside the shaft, and no shaft in the bridge's open air at tick 364
   (16, 18).
3. Depth shade: toward the kit's own dark tones, not grey, with no colour change as it lifts;
   softer steps on the summit's wall (17, 19).
4. Kit-made back walls (`auto-backs.js`): the kit's joints and rim at lower contrast, a top
   edge, ends broken as rubble; 3304 to 3434, 3504 to 3556, 4752 to 4952, 5112 to 5392 (7, 11).
5. Jungle Road: a low hump at about 150 to 230 (2).
6. Fill picking: pips on one crossing in four, stains on one block in six (10, 15).
7. Lower Tiers' pit at 3855 to 3903: no ruled rectangle (6).
8. Optional, engine-wide: a boss's hit and wind-up flash as a tint, not a flat fill.

### Designer: kit art, layers, dressing art and placement

1. Lower Tiers' far tier, 3204 to 4356: opaque, broken top, no checker line; close the sky
   window at 3537 to 3629 (4).
2. Upper Tiers' far band, 4656 to 5808: far terraces with gaps, or none (12).
3. Earth kit: lower the hatch's contrast, add plain fill tiles, stronger insets; a full rim on
   the 8 px riser (1, 3).
4. Ride joints: a cornice or root line where a painted shaft hands over to the kit (13, 14).
5. Crane yard, 4140 to 4350: a lighter band behind the fighters (5).
6. Slots at 3333, 3814, 3975, 4153: a stone surround, or out (8).
7. Cracks at 3941, 4896 and 5553: dark brown, not navy (9).
8. Summit kit: two or three plain blocks without the corner blotches (15).
9. Worth doing: the earth and laterite joint at 1660, the spout piece at 2426, the moss tufts at
   4990 and 5040.
