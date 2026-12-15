# Koh Ker (mission 17), autotile rebuild: quality round 1

Reviewer: a fresh Fable reviewer who did not build it. Date 2026-12-14. Build: worktree
`.claude/worktrees/agent-a3a384a744a26ada9` (branch `claude/koh-ker-tiles`), the real game on
port 8975 in a tab of my own, closed at the end. No game code or art was touched.

How it was looked at: the game's own frame loop was stepped by hand, one tick at a time, and every
frame was read straight off the game's canvas (no stale screenshots). Each zone was stepped
through screen by screen with the hero placed on the road (`z*-cam-<cameraX>`), then the whole
mission was played start to end by the map tour's autopilot: every cover ambush, the three rides
every 26 to 36 ticks, the boss in both phases and his fall, and both doors. Close crops are cut
from those frames at 3 or 4 screen pixels per game pixel (`crop-*`).

Shots are in `round-1/` (119 files, 768 x 432, the canvas itself). All x below are world x.

Not checked: sound; the boss's bolt on the mast (my four phase-two frames show rain, the darker
grade and his boulders, not a bolt); a second hero.

## Verdict: FAIL

The edges are the win of this rebuild: on the three stone kits every corner I cropped is rounded,
grass-wrapped, outlined and rimmed, with no fill cut through. What fails is everything around the
edges: the fill repeats, the light is laid on in straight bands, three of the five kits do not
match the paintings they stand in front of, and all three rides now arrive under a floating slab.

## Scores

| Zone               | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map, terrain, dressing |
| ------------------ | ----------- | ----------- | -------------- | -------- | -------------- | --------------------------- |
| Jungle Road        | 8.5         | 8           | 8              | 7.5      | 8              | 7                           |
| The Moat           | 9           | 8           | 8              | 8        | 7.5            | 8                           |
| Lower Tiers        | 7.5         | 7.5         | 8              | 7        | 7.5            | 7                           |
| Upper Tiers        | 7.5         | 7.5         | 8              | 8        | 7              | 7                           |
| The Summit         | 8.5         | 8           | 8.5            | 8        | 8              | 7.5                         |
| Ride 1, hoist      | 8.5         | 7           | 8              | 8        | 7.5            | 6.5                         |
| Ride 2, pedestal   | 8           | 6           | 7.5            | 7        | 6.5            | 5.5                         |
| Ride 3, to the top | 8           | 7           | 8              | 8        | 7              | 6.5                         |

## Against the user's words

| What they asked                                   | Result                                                                                                                                                                                        | Shots                                                                                         |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| One block per material, consistent across the map | Yes inside each zone: the same piece is the same everywhere, no colour jump between two pieces of a kit. No against the mission's paintings: see the colour fixes                             | every `z*-cam-*`                                                                              |
| Rounded top corners, grass wrapping over them     | Yes on laterite, sandstone, upper and summit. Earth: rounded and wrapped, but the corner is 2 or 3 pixels of pale rim under a big tuft, so a stair reads as grass bumps more than as blocks   | `crop-z2-piers-x4`, `crop-z3-tunnel-corner-x4`, `crop-z4-left-wall-x4`, `crop-z1-stair-up-x4` |
| Dark outline and lit rim on every side            | Yes on the stone kits, but their inner joints are as dark and as thick as the outline, so the outline does not stand out from the grid. Earth's left faces show the rim and almost no outline | `crop-z2-wall-fill-x3`, `crop-z5-summit-ground-x3`, `crop-z1-stair-up-x4`                     |
| No fill cut straight through                      | True in play. False on the rides: the arriving zone's ground shows a straight underside, and ride 2 has a row of bottom pieces in the middle of a wall                                        | `ride1-hoist-360`, `crop-ride2-slab-seam-x3`, `crop-ride3-slab-underside-x3`                  |
| Raiders hide and jump out                         | Works at all twelve covers: tuft, tell, leaf burst, leap, landing                                                                                                                             | `amb-524-1-tuft` to `-6-land`, `amb-3678-*`, `amb-1792-*`, `amb-5176-*`                       |
| Terrain never flat                                | Two full flat screens: 0 to 396 and 1260 to 1640                                                                                                                                              | `z1-cam-0000`, `z2-cam-1350`                                                                  |
| No ladders                                        | None seen                                                                                                                                                                                     | all                                                                                           |
| Doors flat on one ground line                     | Both are: the rest house on the road, the sanctuary on the plinth with its own painted steps                                                                                                  | `z1-live-start`, `crop-z1-entry-flat-x3`, `z5-door-end`                                       |
| Brick blocks gone, painted brick props stay       | Yes                                                                                                                                                                                           | `z1-cam-0600`, `z1-cam-0885`                                                                  |

## What is good

- The edges of the stone kits, above all the laterite piers standing out of the water
  (`crop-z2-piers-x4`): this is the look the user asked for.
- The laterite wall's fill has real variety: cracked stones, split courses, moss, a vine, the
  spout, the drain arches (`crop-z2-wall-fill-x3`).
- 8 px stairs line up on the block grid in every kit, no half-joint slips
  (`crop-z4-stair-gap-x3`, `crop-z1-stair-down-x4`).
- The cave under the bank: outlined mouth, stone back, lamp pool, the fallen trunk as its roof
  (`crop-z1-cave-x4`).
- Small dressing is rich and stands on the mat, nothing sunk or cut: the egret, frogs, lotus,
  dragonflies and footbridge of the moat, the kerbstones, the candles and offering, the jars
  (`crop-z2-dressing-x3`, `crop-z2-piers-x4`, `crop-z1-entry-flat-x3`).
- The ambush reads at every cover, and the boss now reads: brown on cream, not brown on brown
  (`z5-boss-2-fight`). Rain, boulders and debris in phase two, the sun fan after
  (`z5-boss-5-phase2`, `z5-boss-9-after`).
- The painted ride shafts are still the best pictures in the mission (`ride1-hoist-180`).

## Fixes, every mark under 8

### Jungle Road

**Lighting 7.5**

1. A straight-edged shade band lies across the earth fill, 8 to 32 px under the road, from 660 to 1560. Its top is a ruled horizontal line through the yard's mass (`crop-z1-stair-down-x4`,
   `z1-cam-0885`). Fade it top and bottom, or follow the walk line.
2. The depth shade steps down in whole columns, so under the stair at 572 to 636 the fill shows
   dark rectangles shaped like the steps (`crop-z1-stair-up-x4`, bottom right). Dither the step,
   or shade by depth under the nearest surface, not per column.

**Tile map 7**

3. Earth edges are the softest of the five kits. Left faces at 396 to 420, 572 to 636 and the
   cave's steps at 800 to 830 show a pale rim and no readable dark outline; the corner is lost
   under the tuft (`crop-z1-stair-up-x4`, `crop-z1-cave-x4`). Give earth the stone kits' edge
   weight.
4. The fill is one diagonal-scratch texture. Over the yard's mass, 844 to 1164 and 64 px deep,
   it reads as wallpaper (`z1-cam-0885`, `z1-cam-0949`). It needs odd pieces as the stone kits
   have: buried stones, root runs, a darker seam of soil.
5. The buried insets are too faint to do that job: the carved blocks at about 960 and 1070 look
   see-through (`crop-z1-stair-down-x4`). Raise their contrast and give them an outline.
6. 0 to 396 is one flat screen (`z1-cam-0000`). A low root hump or a sunk cart rut would do.

### The Moat

**Colour grading 7.5**

7. The laterite is a hot, saturated orange with near-black joints, in front of a hazy pastel
   pyramid and beside the deep crimson Red Gate and the brown earth bank: three reds on one
   screen (`z2-cam-1500`, `z2-cam-2400`). Pull the kit toward the Gate's red and take about a
   fifth off its saturation; lift the joints from near-black to a dark red-brown.

Not under 8, worth doing: 1260 to 1640 is a second flat screen (`z2-cam-1350`); at 1660 the earth
bank and the laterite quay meet in one straight line from grass to water
(`crop-z2-earth-laterite-seam-x4`), and a root, a kerb or reeds across it would join them; the
last screen, 2420 to 2904, is nine courses of grid from edge to edge (`z2-cam-2520`).

### Lower Tiers

**Environment 7.5, composition 7.5**

8. The far tier is a see-through pale slab with ruled edges across the sky, and the honey wall
   under it has a square window of sky cut in it (about 3540 to 3625 at camera 3500). It reads as
   a layer fault, not as haze (`z3-cam-3500`, `amb-3678-3-burst`, `z3-cam-3204`). The old build
   had the same layer and passed with it; beside the new hard-edged tiles it no longer does. Give
   the far tier a broken top and soft ends, and close or shape the window.
9. The hero is dark green in a dark tunnel at 3634 to 3774 (`z3-cam-3500`, `amb-3678-1-tuft`).
   A rim light, or a lighter back wall in the tunnel.

**Lighting 7**

10. A ruled tonal step runs along the whole wall two courses under the walk line: lit above, one
    shade down below, in a straight line (`crop-z3-landing-dressing-x3`, 3800 to 4060).
11. A pale rectangle with hard edges lies over the blocks beside the tunnel's stair, about 3700
    to 3760 (`crop-z3-tunnel-corner-x4`, left).

**Colour grading 7.5**

12. Three materials meet that should be one building: the kit's tan with purple-brown joints,
    the pale honey painted wall behind, the rust brick wall (`z3-cam-3204`, `z3-cam-3800`). Move
    the kit to the painted wall's honey.

**Tile map 7**

13. The same dark drip stain sits on most blocks of a course, and every other block carries the
    same diagonal glint (`crop-z3-tunnel-corner-x4`, `crop-z3-landing-dressing-x3`). Keep stains
    to about one block in six and drop the glint from the plain block.
14. Small red brick shelves sit in the sandstone at about 3810 and 3975 with nothing round them
    (`crop-z3-landing-dressing-x3`). Frame them as a patched hole or take them out.

### Upper Tiers

**Environment 7.5, composition 7.5**

15. Two block islands float under the rope bridge at 4976 to 5007 and 5025 to 5055, moss hanging
    under them, held by nothing (`crop-z4-bridge-floaters-x4`). Join them to the gap's wall as
    corbels, or hang them from the bridge's chains.
16. The painted back wall ends in 8 px stair-step cuts at about 4754 and 4956, and a piece of it
    hangs in the sky beside the chains at about 5480 to 5550 (`z4-cam-4656`, `z4-cam-5424`).
17. The far band crosses the whole sky as a flat grey strip (`z4-cam-4656`).

**Colour grading 7**

18. The upper kit is olive khaki. The same tier's painted wall on the last ride is pale cream
    with grey lichen, and the sky is blue-grey, so the kit reads as mud (`z4-cam-5240`,
    `ride3-top-052`). Make it the painted wall's stone, cooler and lighter.

**Tile map 7**

19. The gap's two faces, 5487 to 5503 and 5553 to 5570, are one stained block six times over
    (`crop-z4-stair-gap-x3`).
20. Hay tufts on the front layer stand on nothing at the screen's bottom, about 4670, 4910 and
    5180 (`z4-cam-4656`, `z4-cam-5240`).

### The Summit

**Tile map 7.5**

21. Nearly every block has the same diagonal glint, so the plinth looks like glass tiles, and
    one dry tuft is stamped about eight times into the wall's joints, 6208 to 6492
    (`crop-z5-summit-ground-x3`). Two or three plain blocks without a glint, tufts on the mat
    only.
22. The joints and their corner pips are the heaviest of all kits against the palest stone.
    Thin them.

### Rides

**All three: composition, tile map**

23. The next zone's ground comes down as a slab four courses thick with a straight underside,
    the shaft's painting and open sky under it, and the lift's ropes run through it: hoist ticks
    about 340 to 400 (`ride1-hoist-360`), pedestal about 310 to 400 (`ride2-pedestal-324`),
    last ride about 170 to 210 (`ride3-top-182`, `crop-ride3-slab-underside-x3`). The old build
    had this fault in its round 1 and fixed it. Carry the ground down past the screen's bottom on
    a ride, or notch it where the lift comes up.
24. The slab's underside is a row of one bottom piece with one tuft, twelve times
    (`crop-ride3-slab-underside-x3`).

**Ride 2: composition 6, lighting 7, colour 6.5, tile map 5.5, effects 7.5**

25. A row of bottom pieces, outline and moss, runs through the middle of the Upper Tiers' wall
    where the zone's ground meets the wall drawn under it (`crop-ride2-slab-seam-x3`,
    `ride2-pedestal-360`). The two must be one mass.
26. At tick 324 that wall enters as a dark flat rectangle with square corners over the pale
    painted ashlar (`ride2-pedestal-324`); at 360 it is about 400 by 330 px of bare grid.
    Break it with the painted wall's cornice, a root, a window.
27. Nothing moves on this ride between ticks 180 and 290 but the rope (`ride2-pedestal-216`,
    `-252`): a bird, falling leaves, dust off the pedestal.

**Rides 1 and 3: colour 7.5 and 7**

28. The tile kits and the painted shaft walls are meant to be the same pyramid and are two
    different stones: tan grid against honey ashlar, olive against cream
    (`ride1-hoist-396`, `ride3-top-052`). Fixes 12 and 18 close this.

## Seen, not scored

- A one-pixel line of backdrop shows down the screen's left edge and along its top while the
  camera shakes (`z1-cam-0885`, column 0 and row 0). It looks engine-wide, not Koh Ker's.
- The hero is hard to see on the Red Gate's dark doorway at 2561 (`z2-cam-2400`).
- Me Thmor is still the Rust Colossus stand-in.
- On the rides the hero leans off the lift's right end: the autopilot pushing right, not the game.

## Fix list by owner

### Coder: geometry, specs, the tile engine, effects code

1. Rides: carry the arriving zone's ground below the screen, or notch it for the lift (23).
2. Ride 2: no bottom pieces where the zone's ground meets the wall under it (25).
3. Depth shade: no ruled steps, no per-column rectangles (2, 10).
4. Road's shade wash at 660 to 1560 and the pale wash at 3700 to 3760: soft edges (1, 11).
5. Fill variants: stains and glints on about one block in six, not on most (13, 19, 21, 24).
6. Two flat screens, 0 to 396 and 1260 to 1640: a rise or a dip in each (6, Moat note).
7. Upper Tiers' islands at 4976 to 5055: attach them (15).
8. Ride 2, ticks 180 to 290: something that moves (27).
9. The 1 px edge line on camera shake, if it is cheap.

### Designer: kit art, layers, dressing art and placement

1. Earth kit: the stone kits' outline and rim weight on `tl`, `l`, `tr`, `r` and the risers (3).
2. Earth fill: odd pieces, and stronger buried insets (4, 5).
3. Laterite: toward the Red Gate's red, less saturated, joints dark red-brown (7).
4. Sandstone: to the painted wall's honey; a plain block without the glint (12, 13).
5. Upper kit: to the painted tier's cream-grey stone (18).
6. Summit: plain blocks without the glint, thinner joints, tufts on the mat only (21, 22).
7. All stone kits: inner joints one step lighter and thinner than the outer outline.
8. Lower Tiers' far tier and the sky window; Upper Tiers' far band and the back wall's stepped
   cuts at 4754, 4956 and 5480 to 5550 (8, 16, 17).
9. Tunnel at 3634 to 3774: a lighter back or a rim light (9).
10. Brick shelves at 3810 and 3975, hay tufts at 4670, 4910 and 5180 (14, 20).
11. Ride 2's big wall: cornice, root or window across it (26).
12. The earth and laterite joint at 1660: a root, kerb or reeds across it.
