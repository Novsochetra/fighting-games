# Bokor Mountain (mission 18): quality review, round 3

Reviewer: the round-1 and round-2 reviewer, scoring again as if fresh. Date 2026-12-09. Looked at
the real game (preview `bokor`, port 8895, mission index 16, page reloaded), driven by hand through
`window.__steelAndDust.game`, ticked by hand. Every zone walked end to end, both rides, the fall,
the boss (intro, half health, after he falls), the well and the chimney plinth stood on, the end
door. Shots: `quality/round-3/`.

**Result: four zones pass (Cliff Road, Hotel Terraces, The Cellars, Roof Terrace) and the goods
lift ride passes. Three marks are still at 7.5: Chapel Heath's visual effects (a new fault), the
cable car ride's edges, the fall's environment.**

## Scores (round 2 in brackets where it changed)

| Zone           | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Cliff Road     | 8 (7.5)     | 8           | 8 (7.5)        | 8        | 8              | 8 (7.5)              |
| Chapel Heath   | 8.5         | 8           | 7.5 (8)        | 8        | 8              | 8                    |
| Hotel Terraces | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Cellars    | 8           | 8           | 8 (7.5)        | 8 (7.5)  | 8              | 8                    |
| Roof Terrace   | 8           | 8           | 8              | 8        | 8              | 8 (7.5)              |

| Ride or fall    | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Cable car ride  | 8 (7.5)     | 8 (7)       | 8 (7.5)        | 8 (7.5)  | 8              | 7.5 (6)         |
| The fall        | 7.5 (7)     | 8 (7)       | 8 (7.5)        | 8 (6.5)  | 8              | 8 (6.5)         |
| Goods lift ride | 8           | 8           | 8 (7.5)        | 8 (7.5)  | 8              | 8 (7.5)         |

Known exceptions, noted and not in the fix lists: the start edge, the boss stand-in sprite, the
stand-in announcer clips, the chandelier that does not fall.

Not replayed this round: the leaps at the nine covers other than the car. The car's tell and leap
were played frame by frame.

## Round-2 list, item by item

| Item                                                | Round 3                                                                                  |
| --------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Cable ride: station and camp hanging over the sea   | Fixed: the road sinks into a soft cloud floor, the props fade with it (`ride1-0080.png`) |
| Cable ride: scalloped cloud band                    | Fixed: soft fog                                                                          |
| Cable ride: lantern halo                            | Fixed                                                                                    |
| Cable ride: head station's flat ledge               | Fixed: rock under it                                                                     |
| The fall: rectangle hole, pale column               | Fixed: ragged hole with joist ends, no column, bats (`sheet-fall.png`)                   |
| The fall: no light at the landing                   | Fixed: a soft shaft and a glow on the rubble                                             |
| Cellars: daylight shafts gone                       | Fixed: soft cones at the landing, the cistern and the gold                               |
| Cellars: flat cistern, bubble steam, no chains      | Fixed: glow and rings on the water, chains on the catwalks; steam is now pale wisps      |
| Cliff Road: `road-far` seam                         | Fixed                                                                                    |
| Cliff Road: tree piece's box edge (N1)              | Fixed                                                                                    |
| Cliff Road: stray outline under the slinger's shelf | Fixed                                                                                    |
| Cliff Road: flat shelf undersides                   | Fixed: roots and ferns hang under both                                                   |
| Cliff Road: raider appears at the top of his leap   | Fixed: hat brim, crow flaps, he rises behind the car, then leaps (`sheet-z1-tell.png`)   |
| Roof: well not readable (N5)                        | Fixed: brick sides, a warm glow, the hero stands in it (`crop-z5-well.png`)              |
| Roof: one level line                                | Fixed: a chimney plinth at +32 with its cap at +64                                       |
| Goods lift: no opening in the roof slab (N6)        | Fixed                                                                                    |
| Goods lift: lantern pool, dust                      | Fixed                                                                                    |
| Terraces: small balcony's legs in the air           | Fixed: the posts reach the floor                                                         |
| Heath: stream flat                                  | Rings in                                                                                 |
| Heath N2, Terraces N3 and N4, cloud floor's drift   | Not done, as the team said: still open (small)                                           |

## New this round (cut, floating or broken)

| #   | Where                        | What                                                                                                                                           | Shot                               |
| --- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| M1  | Chapel Heath, fog tide       | Where a raider steps out of the tide, the parting swirl is a round, marbled, hard-rimmed ball about 36 px wide: it reads as a boulder over him | `crop-z2-tide-swirl.png`           |
| M2  | Cable car ride               | A near-layer ruined hut stays at the same place on the screen, low on the left over the sea, for the whole climb before the cloud              | `ride1-0080.png`, `ride1-0240.png` |
| M3  | Cable car ride               | Two patches of even dither with straight edges beside the car as the cloud floor rises                                                         | `ride1-0080.png`                   |
| M4  | Roof Terrace and Heath lamps | Seen close, a lamp's halo is an even dither with a nearly square outline                                                                       | `crop-z5-well.png`                 |
| M5  | The Cellars                  | The steam wisps are pale straight-sided strips, close to small light shafts                                                                    | `crop-z4-cistern.png`              |

## Fixes for every mark under 8, in order

1. **Chapel Heath, visual effects 7.5.** M1: replace the ball with fog that parts: two or three
   ragged wisps curling away from him on either side, no closed outline, at most half as opaque,
   gone in 12–16 ticks. This is the stage's signature moment, so it has to read as fog.
2. **Cable car ride, tiles and edges 7.5.** 1) M2: the hut belongs to the road's near layer;
   let it sink with the road (or leave it out of the ride). 2) M3: break the two dither patches
   into the fog's own soft edge. 3) The slow drift on the cloud floor the team already has on its
   list.
3. **The fall, environment 7.5.** The middle of the fall is still one dark brick wall. One or two
   things to pass: a floor's edge with a broken beam, a doorway into a dark room, a pipe run
   crossing, so the fall goes through a building.

## Small leftovers on passed zones (not needed for 8)

- Chapel Heath N2: the hotel shows early at the gate as a faint block with a straight left and
  top edge.
- Hotel Terraces N3: a paler rectangle over the stair block right of the undercroft. N4: a
  straight tint line down the hotel's front where the pavilion meets the body.
- M4: give the lamp halo a round, fading rim.
- M5: let the steam wisps curl and thin toward the top.

## Order of work

1. The Heath's parting swirl (M1).
2. The cable car's hut and dither patches (M2, M3), then the cloud floor's drift.
3. One or two things to pass in the fall.
4. Leftovers: N2, N3, N4, M4, M5.
