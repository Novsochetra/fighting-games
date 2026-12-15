# Koh Ker (mission 17), autotile rebuild: quality round 3

Reviewer: a fresh Fable reviewer who built nothing here and wrote neither round 1 nor round 2.
Date 2026-12-14. Build: worktree `.claude/worktrees/agent-a3a384a744a26ada9` (branch
`claude/koh-ker-tiles`), the real game on port 8975, mission index 16, in a tab of my own, closed
at the end. No game code or art was touched. No score was carried over.

How it was looked at: the game's own frame loop was taken over and stepped by hand, one tick at a
time; every picture is the game's canvas (768 x 432) read with `toDataURL`.

- Every screen of the five zones, the hero placed by the map tour's seek (`z*-cam-<x>`, `clean-*`).
- The whole mission played start to end by the tour's autopilot with real fights: the way in
  (`start-door-sheet`), all twelve hiding raiders, fights in every zone (`fights-z*`), the boss in
  both phases, his fall, the loot and the way out (`boss*`, `end-*`).
- The three rides ridden one by one, a frame kept every 4 ticks. I looked at every 12th tick of
  rides 1 and 2 and every 8th of ride 3 in sheets (`r*-sheet-*`), and at full frames round each
  arrival (`r*-t<tick>`).
- Close crops at 4 screen pixels per game pixel, six to a picture (`crop-z*-*`).
- What moves: every screen compared over 45 ticks, six screens over 180 ticks with the raiders
  taken out (`motion-*-sheet`, changed pixels in magenta).

Shots are in `round-3/` (100 files). All x are world x; ride times are the ride's own ticks.

Not checked: sound; a second hero; cloud drift over more than 180 ticks. Covers 1792 and 2276 were
seen from tell to leap only after I put their raiders back by hand (see fix 1). The ride case of
fix 1 is read from the code, not played.

## Verdict: FAIL

Much is fixed since round 2: the rides now keep their painted shafts to four courses under the
landing, the pit's ruled rectangle is gone, the far tier is opaque, the slots have surrounds, the
earth fill is calmer, the depth shade no longer changes colour.

It fails on eight marks under 8 and on one of the user's own rules:

1. the first two hiding raiders of the Moat leave their covers before the hero arrives (a bug);
2. each ride's arriving terrace is a slab with a ruled underside, hanging over open sky or over
   the shaft's corner;
3. Lower Tiers: two slits of sky under the far tier, a banded second screen, and almost nothing
   moving at the walk line;
4. Upper Tiers: half a screen of bare block grid on its last two screens.

## Scores

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map, terrain, dressing |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------------------- |
| Jungle Road | 8.5         | 8           | 8.5            | 8.5      | 8.5            | 8                           |
| The Moat    | 9           | 8.5         | 8.5            | 8        | 8              | 8.5                         |
| Lower Tiers | 8           | **7.5**     | **7.5**        | 8        | 8              | 8                           |
| Upper Tiers | 8           | 8           | 8              | 8        | 8              | **7.5**                     |
| The Summit  | 8.5         | 8.5         | 8.5            | 8        | 8              | 8                           |

| Ride               | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| ------------------ | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Ride 1, hoist      | 8.5         | **7.5**     | 8              | 8        | 8              | **7.5**         |
| Ride 2, pedestal   | 8.5         | **7.5**     | 8              | 8        | 8              | **7.5**         |
| Ride 3, to the top | 8           | 8           | 8              | 8        | 8              | **7.5**         |

## Against the user's words

| What they asked                                   | Result                                                                                                                                                     | Shots                                              |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| One block per material, consistent across the map | Yes in all five zones. No piece of a kit differs in colour from another                                                                                    | every `z*-cam-*`                                   |
| Rounded top corners, grass wrapping over them     | Yes on all five kits: steps, piers, ledges, corbels, gap faces                                                                                             | `crop-z1-d`, `crop-z2-b`, `crop-z3-b`, `crop-z4-c` |
| Colour matches                                    | Kits match their painted walls. The kit-made back walls are a flat mud-olive, a fourth stone colour in both tier zones                                     | `clean-z3-3260`, `clean-z4-5080`, `crop-z4-a`      |
| Small dressing on the tiles                       | Rich on the road, the moat, the summit and the first Upper screen. Thin on 5250 to 5808                                                                    | `crop-z1-*`, `crop-z2-*`, `clean-z4-5424`          |
| Raiders hide and jump out                         | **Not met.** Ten of twelve work: tuft, leaf burst, high vault, landing. The Moat's first two (covers 1792, 2276) go before the hero reaches them, by a bug | `amb-*`, `bug-stale-wave-1792`                     |
| Terrain never flat                                | Nearly. One level run of 260 px, 1412 to 1672, on the moat's bank. The first 300 px are level by rule and their dressing carries them                      | `z1-cam-1400`, `z1-cam-0000`, `crop-z1-a`          |
| No ladders                                        | None to climb. A far trestle before the pyramid reads as a stepladder                                                                                      | `z2-cam-1800` at screen x 520                      |
| Doors flat on one ground line                     | Both: the rest house on the road, the sanctuary on its plinth                                                                                              | `crop-z1-a`, `crop-z5-a`, `end-door-strip`         |
| Brick blocks gone                                 | Yes, only painted brick props and the painted brick core                                                                                                   | `z1-cam-0900`, `clean-z3-3560`                     |

## What is good

- The Moat is the best zone: piers with wrapped grass and a lit rim, the quay's drains and moss,
  lotus, ripples, dragonflies, the egret, the spout, the whole pyramid behind (`z2-cam-1800`,
  `z2-cam-2060`, `crop-z2-b`).
- The road's light: shafts that slide, dapples, the lamp pool in the cave under the bank
  (`z1-cam-0600`, `crop-z1-c`, `motion-45-ticks-sheet`).
- The cart, the oxen and every cover: readable, lit from the upper left, tuft on top
  (`crop-z1-b`, `amb-524`, `amb-4140`).
- The painted shafts now fill the rides to their last second (`r1-sheet-b`, `r2-sheet-b`,
  `r3-sheet-b`), and the treetops rise over ride 1's joint with no pop (`r1-bottom-400-428`).
- The pit at 3855 is now an arch with a lantern and a sack (`crop-z3-c`).
- The summit: the crane, the plinth and its door, rain and a darker grade in the boss's second
  phase, the sun fan after his fall (`z5-cam-6108`, `boss2-sheet`, `boss-end-sheet`).
- Fighters read in every zone, in every fight frame kept (`fights-z1` to `fights-z4`).
- Light is from the upper left on every prop and kit looked at.

## Fixes, every mark under 8 and the broken rule

### The rule: raiders hide and jump out

1. **Coder.** Between leaving a walked zone and entering the next, `stage.waveIndex` keeps the
   last zone's value (`leaveZone` in `src/sim/stage/zones.js` does not reset it), and `wavesCome`
   in `src/sim/hazards/covers.js` reads it. Played with no seek: Jungle Road cleared, hero standing
   still at 1254, wave index 2. After 89 ticks the Moat's first raider leaves cover 1792, 538 px
   away, and appears in mid-air at the screen's right edge (x 1471) (`bug-stale-wave-1792`). In
   the full run the second (2276) went the same way, hero at 1662. The same path is open after
   each ride if the player waits 90 ticks before walking in (3454, 4872): not played. Reset the
   wave index when a zone is left or arrived at, or count a hider's wave as come only once the
   zone is entered.

### Lower Tiers

**Composition 7.5**

2. **Designer.** Two slits of sky, 4 px tall, between the far tier's foot and the painted wall's
   top: about 3540 to 3546 and 3580 to 3605, y 76 to 79 (`crop-z3-b` first crop, `clean-z3-3560`
   at screen x 70 to 110). The far tier also starts in mid-sky with a slanted end, at screen x 240
   with the camera at 3260 (`clean-z3-3260`). Round 2's item 4, half done. Seat the far tier on
   the wall with no gap and give its end a broken stair of blocks.
3. **Designer.** Screen 3480 to 3760 is five level bands: far tier, wall, core, ground, treetops.
   Nothing rises through the two ruled tops (`z3-cam-3480`). Put one tall thing through the
   wall's top line at about 3560 to 3640 (a scaffold tower up the back wall, or a breach in it),
   as the great stair does at 3990.

**Visual effects 7.5**

4. **Coder and designer.** Over 180 ticks nothing moves at the walk line on 3204 to 3440 or in the
   crane yard, 4100 to 4356: only the far tier's shimmer, one bird and a few motes
   (`motion-180-ticks-sheet`, cams 3204 and 3972). Sway the hanging vines at 3340 and 3700 to
   3740 and the hook's ropes at 4290, drop grit from the scaffold decks at 3520 and 4130, flicker
   the yard's lantern at 4284.

### Upper Tiers

**Tile map 7.5**

5. **Designer.** The walls at 5250 to 5470 and 5490 to 5808 are a bare block grid over half the
   screen with one niche (`clean-z4-5424`, `crop-z4-d`, `z4-cam-5200`). The lichen and sockets the
   spec lays there are too faint to see. Carry the cornice bands and root row of 4760 to 4900
   along one level, add two lichen streaks at real contrast, a crack and a fallen-out block:
   three or four pieces a screen.
6. **Coder.** The kit-made back wall, 4752 to 4952 and 5112 to 5392, is a flat mud-olive panel
   with joints all but gone and ends that step in whole blocks (`crop-z4-a`, `crop-z4-b`). The
   same at 3304 to 3434 (`crop-z3-a`). Round 2's items 7 and 11: the grass cap is new, the panel
   is not. Draw the joints at half the kit's contrast and darken toward the kit's own shadow
   tone, not olive.

### Rides

**All three: tiles and edges 7.5**

7. **Designer.** The joint under each arriving terrace is a filled strip with a ruled bottom
   edge: a one-pixel checker row for moss and the same root marks every 32 px
   (`r1-crop-joint-t352`, `r2-t368`, `r3-t192`). Give `ride-roots` a ragged see-through bottom,
   roots of three or four lengths hanging 4 to 14 px, and moss as tufts.

**Ride 1: composition 7.5**

8. **Coder.** Ticks 348 to 400: the terrace comes in as a slab across the whole screen, with open
   sky under its left 155 px (screen x 0 to 310) (`r1-t352`, `r1-t364`, `r1-t376`). Left of the
   shaft, draw the kit's own wall under the cornice, as the zone shows once arrived, or bring the
   treetops up with the slab from tick 348.

**Ride 2: composition 7.5**

9. **Coder.** Ticks 356 to 396: the terrace juts about 55 px past the shaft's corner on the left,
   and on the right the shaft's dark wall stands under the bamboo bridge, where the zone has open
   air (screen x 605 to 768) (`r2-t356`, `r2-t368`, `r2-t380`). Round 2's item 18, unchanged.
   Clip the shaft at the terrace's broken edge (about 4960) as it arrives.

## Worth doing, no mark lost

- Ride 3, ticks 168 to 204: the plinth juts about 55 px past the shaft, and one blue-grey quoin
  block shows alone under it at tick 192 (`r3-t180`, `r3-t192`). Coder, as fix 9.
- Ride 1: the far treeline and the near leaves are drawn at two to three times the game's pixel
  beside one-pixel birds (`r1-crop-treeline-t148`). Designer.
- Jungle Road: the spirit house at 420 is hidden behind the termite mound at 432, only a blue
  sliver shows (`crop-z1-b`); move it to about 396. The same zigzag crack about six times a
  screen in the earth fill (`crop-z1-d`). Designer.
- The bank, 1412 to 1672: 260 px level (`z1-cam-1400`). A root hump at about 1500 to 1560. Coder.
- The Moat: the pale clump on the earth and laterite joint at 1660 reads as a straw mop
  (`crop-z2-a`); the twin moss mark is stamped unchanged at about 2420 and 2550 (`crop-z2-c`);
  the far trestle reads as a stepladder (`z2-cam-1800`). Designer.
- Lower Tiers: blue diagonal marks in the honey wall at about 3806, 3975 and 4090 (`crop-z3-c`).
  Designer.
- Upper Tiers: the far band's top is pixel speckle, not broken blocks, 4700 to 5300
  (`crop-z4-b`, `clean-z4-5080`). Designer.
- No cloud moves in 180 ticks in any zone, the storm wall included (`motion-180-ticks-sheet`).

## Seen, not scored

- The boss and the raiders turn into flat fills when hit or winding up: yellow, white, orange
  (`boss2-full-b`, `boss2-sheet`). Engine-wide, and Me Thmor is still the stand-in body.

## Fix list by owner

### Coder: geometry, specs, the tile engine, effects code

1. Reset the wave index between zones, so no raider leaves his cover unseen (fix 1).
2. Ride 1: no open sky under the arriving slab, ticks 348 to 400 (fix 8).
3. Ride 2: clip the shaft at the terrace's broken edge; ride 3 the same (fix 9).
4. Kit-made back walls: real joints, the kit's own shadow tone; 3304 to 3434, 4752 to 4952,
   5112 to 5392 (fix 6).
5. Lower Tiers: movement at the walk line, 3204 to 3440 and 4100 to 4356 (fix 4, with the
   designer).
6. Worth doing: a hump at 1500 to 1560.

### Designer: kit art, layers, dressing art and placement

1. `ride-roots` and the moss row: ragged hanging roots, no ruled strip (fix 7).
2. Lower Tiers' far tier: no sky slits at 3540 to 3605, a broken end (fix 2).
3. Lower Tiers, 3560 to 3640: one tall thing through the wall's top line (fix 3).
4. Upper Tiers' walls, 5250 to 5808: cornice, lichen, crack, fallen block (fix 5).
5. Lower Tiers: the pieces that sway, fall and flicker (fix 4, with the coder).
6. Worth doing: the spirit house at 420, the zigzag crack, the clump at 1660, the moss mark, the
   far trestle, the blue marks at 3806, 3975 and 4090, the far band's top, the ride's far trees.
