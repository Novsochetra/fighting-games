# Bokor Mountain (mission 18): quality review, round 2

Reviewer: the round-1 reviewer, scoring again as if fresh. Date 2026-12-09. Looked at the real game
(preview `bokor`, port 8895, mission index 16, page reloaded), driven by hand through
`window.__steelAndDust.game`, ticked by hand. Every zone walked end to end, both rides, the fall,
the boss (intro, half health, after he falls), the end door. Shots: `quality/round-2/`.

**Result: two zones pass (Chapel Heath, Hotel Terraces). Three zones are one or two marks short,
all at 7.5. The rides and the fall are better but still under 8.**

## Scores

| Zone           | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Cliff Road     | 7.5         | 8           | 7.5            | 8        | 8              | 7.5                  |
| Chapel Heath   | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| Hotel Terraces | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Cellars    | 8           | 8           | 7.5            | 7.5      | 8              | 8                    |
| Roof Terrace   | 8           | 8           | 8              | 8        | 8              | 7.5                  |

| Ride or fall    | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Cable car ride  | 7.5         | 7           | 7.5            | 7.5      | 8              | 6               |
| The fall        | 7           | 7           | 7.5            | 6.5      | 8              | 6.5             |
| Goods lift ride | 8           | 8           | 7.5            | 7.5      | 8              | 7.5             |

Known exceptions, noted and not in the fix lists: the start edge (waits for Koh Ker's end door),
the boss stand-in sprite, the stand-in announcer clips, the chandelier that does not fall.

Not replayed this round: the leaps at the tank, drums, fallen roof, lion, dust sheet, trolley,
piano, barrels and laundry cart. The car's tell and the fountain's leap were played.

## Round-1 list, item by item

| R1 row | Item                                             | Round 2                                                                                                                                             |
| ------ | ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1      | Blurred entry edge                               | Exception; a fern now stands over it                                                                                                                |
| 2      | Blurred `road-front` rubble                      | Fixed: crisp ferns and slabs                                                                                                                        |
| 3      | Cart floating over the sea                       | Fixed: it stands on the road line                                                                                                                   |
| 4      | `road-far` vertical seam                         | **Still there**, right of the car (`crop-z1-far-seam.png`)                                                                                          |
| 5      | `road-mid` pieces cut flat                       | Bridge and hut no longer seen cut; see the new tree edge below                                                                                      |
| 6      | White post, flat shelf underside                 | Post fixed (teal brick); **the underside is still a flat dark bar** on both shelves                                                                 |
| 7      | Stray pale outline under the slinger's shelf     | **Still there** (`crop-z1-shelf-outline.png`)                                                                                                       |
| 8      | Plank bridge hanging in the air                  | Fixed: a timber trestle carries it                                                                                                                  |
| 9      | Cable starting in mid-sky                        | Fixed                                                                                                                                               |
| 10     | Ride: foot station and camp floating             | **Still there**: the road's tiles go, the station stub and the camp's props stay (`ride1-0080.png`)                                                 |
| 11     | Ride: Heath arriving as a slab                   | Mostly fixed (the cliff is under it); the head station's ledge still has a flat bottom over cloud                                                   |
| 12     | Cable through the chapel                         | Fixed                                                                                                                                               |
| 13     | `heath-far` edge                                 | Softer; a faint step remains, acceptable                                                                                                            |
| 14     | Fog tide: notch, cut at the zone's end           | Fixed                                                                                                                                               |
| 15     | Front balustrade hiding the hero                 | Fixed                                                                                                                                               |
| 16     | Stray balusters                                  | Fixed                                                                                                                                               |
| 17     | Balconies with no support                        | Two fixed; **the small one (3804) has two legs that end in the air** (`crop-z3-small-balcony.png`)                                                  |
| 18     | Arcade's left end                                | Fixed: a corner pier                                                                                                                                |
| 19     | Fall: rectangle hole, pale column, flat slabs    | Debris, dust, pipes and the vault's crown are in; **the hole is still a rectangle and the pale column is still drawn** (`fall-0045.png`)            |
| 20     | Goods lift: seams, clouds through brick, repeats | Fixed: each room once, iron bands, clean head                                                                                                       |
| 21     | Boss palette                                     | Whirlwinds are pale fog now; the sprite is the exception                                                                                            |
| —      | Fog tide as a white wall                         | Fixed: a soft bank, shapes and lamps show through, raiders walk out of it                                                                           |
| —      | Light as boxes and discs                         | Fixed everywhere; but the Cellars' daylight shafts are gone with them (below)                                                                       |
| —      | Tile fills                                       | Fixed: coursed stone on the road and the Heath, string courses and blind arches on the Terraces, cooler brick and thicker flagstones in the Cellars |
| —      | Water, steam, foam                               | In: mist at the waterfall, stream strip, cistern strip with wading, steam puffs                                                                     |
| —      | Cellars: one back picture                        | Fixed: racks, boiler with pipes and gauges, kitchen                                                                                                 |
| —      | Hiding tell                                      | Better: a hat brim rises over the cover and the crow flaps first; the raider still appears at the top of his leap                                   |
| —      | Roof: flat, no intro, no half-health change      | Lamp flicker, lamps out and fog over the roof at half health, beacon lit after; a well and a tank deck added                                        |

## New this round (cut, floating or broken)

| #   | Where                          | What                                                                                                          | Shot                        |
| --- | ------------------------------ | ------------------------------------------------------------------------------------------------------------- | --------------------------- |
| N1  | Cliff Road, first screen       | The near tree-on-rock piece has a straight vertical edge on its left (a paler box round the tree)             | `crop-z1-start.png`         |
| N2  | Chapel Heath, gate, zone clear | The hotel shows early as a faint block with a straight left and top edge                                      | `z2-gate-clear.png`         |
| N3  | Hotel Terraces, stair block    | A paler rectangle with straight sides lies over the stair block right of the undercroft                       | `crop-z3-small-balcony.png` |
| N4  | Hotel Terraces, front          | A straight tint line down the hotel's front where the left pavilion meets the body (was there in round 1 too) | `z2-to-z3-040.png`          |
| N5  | Roof Terrace                   | The new well cannot be seen: the front fog and balusters cover it, only its grating shows as a dark bar       | `crop-z5-right.png`         |
| N6  | Goods lift, head               | The lift rises through a solid roof slab: no opening is drawn for it                                          | `ride2-0500.png`            |
| N7  | Cable car ride                 | The cloud band is drawn in round scalloped puffs, a different hand from the soft fog of the rest of the stage | `ride1-0080.png`            |

## Fixes for every mark under 8, in order

### Cliff Road

- **Environment 7.5.** 1) Feather `road-far`'s left end over 40 px, or slide it under the plate's
  headland (R1 row 4). 2) Cut the tree-on-rock piece to its outline, no box (N1). 3) The first
  screen now has two tree-on-rock pieces side by side: make one a different piece.
- **Visual effects 7.5.** 1) The raider rises from behind the cover for two or three frames
  (clipped by it) before the leap, with the leaf burst at its top edge. 2) Ripples on the puddles
  and the green pool by the spirit house. 3) A little more ground fog lying in the gully.
- **Tile map and terrain 7.5.** 1) Remove the stray outline under the slinger's shelf (R1 row 7). 2) Dress both shelves' undersides: roots, a fern, drops, a broken edge, instead of the flat dark
  bar. 3) Then it is an 8: the heights, the cave, the trestle and the new masonry are good.

### The Cellars

- **Visual effects 7.5.** 1) The cistern is still a flat strip: ripple rings where the hero wades,
  a moving glint line, drips with rings. 2) Steam is round translucent bubbles: a rising, thinning
  wisp shape. 3) Bats at the landing were not seen. 4) Chain hangers on the cistern's catwalks.
- **Lighting 7.5.** The boxes are gone, but so is the daylight: the landing has no shaft of light
  and the cistern and the loot have next to none, so the room is evenly dim. Bring back three soft
  cone shafts (landing, cistern, the gold in the kitchens), brightest on the floor, with motes.

### Roof Terrace

- **Tile map and terrain 7.5.** 1) Make the well read (N5): pull the front fog and balusters
  away from it, show its brick sides and a warm glow from the attic below. 2) One more real
  height on the walk line (for example the left chimney base at +32 with a step), so the fight is
  not on one level line with two 16 px bumps.

### Cable car ride

- **Tiles and edges 6, composition 7.** 1) R1 row 10: scroll the road's tiles, the station's
  base and the camp down with the screen until they leave it; nothing may hang over the sea. 2) Give the head station's ledge a rock underside (R1 row 11).
- **Visual effects 7.5, lighting 7.5, environment 7.5.** 1) Redraw the cloud band in the stage's
  own soft fog (N7). 2) The car's lantern needs its halo, strongest inside the white-out.

### The fall

- **Tiles and edges 6.5, lighting 6.5.** 1) A ragged hole: broken tile edge, joist ends, no
  straight sides. 2) Remove the pale column over the loggia. 3) A shaft of light and dust where
  he lands.
- **Environment 7, composition 7, visual effects 7.5.** 1) One or two things to pass on the way
  down (a floor edge with a beam, a pipe run, the vault's crown earlier). 2) Bats out of the hole.

### Goods lift ride

- **Tiles and edges 7.5.** An opening in the roof slab for the lift, with a curb (N6).
- **Visual effects 7.5, lighting 7.5.** 1) The lift's lantern throws a pool on the deck and the
  wall. 2) Dust falling at the start and the stop; the cold air at the top (a wisp across).

### Passed zones: small leftovers (not needed for 8)

- Chapel Heath: N2; the stream strip is flat (a ripple or two).
- Hotel Terraces: R1 row 17 (the small balcony's legs), N3, N4.

## Order of work

1. Cable car: nothing floating (R1 row 10), cloud band.
2. The fall: hole, pale column, landing light.
3. Cellars: three daylight shafts; cistern ripples; steam shape.
4. Cliff Road: stray outline, shelf undersides, `road-far` seam, tree box.
5. Roof: the well readable, one more height.
6. Goods lift: roof opening, lantern pool.
7. Leftovers on the Heath and the Terraces.
