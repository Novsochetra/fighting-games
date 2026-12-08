# Bokor Mountain (mission 18): quality review, round 1

Reviewer: a fresh reviewer who did not build it. Date 2026-12-09. Looked at the real game
(preview `bokor`, port 8895, mission index 16), driven by hand through `window.__steelAndDust.game`,
ticked by hand. Every zone walked end to end, both rides, the fall, the boss, the end door.
Screenshots: `quality/round-1/` (131 files; names below are in that folder).

**Result: not passed. No zone has all six marks at 8.** The paintings are strong (the chapel, the
pagoda, the hotel front, the cellar vaults, the roof skyline) and the ground has real height in
four of five zones. What holds it back is the same few things in every zone: effects drawn as hard
rectangles or flat discs, picture edges and seams that show, props that float, and tile fill that
is weaker than the pictures behind it. The two rides and the fall are the weakest parts.

## Scores

| Zone           | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Cliff Road     | 7           | 7.5         | 7              | 7.5      | 8              | 7.5                  |
| Chapel Heath   | 8.5         | 8           | 6              | 7        | 8              | 7                    |
| Hotel Terraces | 8.5         | 7.5         | 7.5            | 7.5      | 8              | 7.5                  |
| The Cellars    | 7.5         | 8           | 6.5            | 7        | 7              | 7.5                  |
| Roof Terrace   | 8           | 8           | 6.5            | 7.5      | 7              | 6.5                  |

Not zones, but part of the mission, one mark each: **cable car ride 5**, **the fall 5.5**,
**goods lift ride 6.5**. They need the same pass as the zones.

Hide-behind-cover ambushes: the car and the fountain were played (hidden, leap). The raider leaps
well, but the tell is too quiet (see "Every zone", 4). The tank, drums, fallen roof, lion, dust
sheet, trolley, piano, barrels and laundry cart covers were seen standing but their leaps were not
replayed in this round.

Doors: the end door (beacon house) stands flat on the roof tiles, as Pine Ridge's does
(`crop-z5-door.png`): pass. There is no entry door yet: the mission opens on a broken open edge
(waits on the Koh Ker merge), and that edge is itself broken art (Cliff Road, fix 1).

## Cut off, floating or broken (found in the game)

| #   | Where                        | What                                                                                                                                                      | Shot                                                      |
| --- | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| 1   | Cliff Road, start (x 55–130) | The entry edge is a blurred, soft smear of rubble with a dark slab: not on the pixel grid, reads as a broken asset                                        | `crop-z1-entry-edge.png`                                  |
| 2   | Cliff Road, front layer      | `road-front` rubble block (third piece) is the same blurred smear, with a pale 1 px outline on its left and top                                           | `crop-z1-front-rubble.png`                                |
| 3   | Cliff Road, near layer       | The cart floats over the sea: `road-near` is lifted 22 px, its wheels stand about 16 px above the road line with water behind                             | `z1-walk-1-x200.png`, `crop-z1-shelf-white-post-cart.png` |
| 4   | Cliff Road, far layer        | A straight vertical seam where `road-far`'s left end meets the plate's headland                                                                           | `crop-z1-far-seam.png`                                    |
| 5   | Cliff Road, mid layer        | `road-mid`: the tree on the arched bridge is cut flat on its left side; the bridge, hut and pylon stand on flat-cut slabs                                 | (asset `road-mid.png`, x 380–440)                         |
| 6   | Cliff Road, loot shelf (420) | A bright white brick post under the shelf (the slinger's shelf has a teal one); the shelf's underside is a flat black bar                                 | `crop-z1-shelf-white-post-cart.png`                       |
| 7   | Cliff Road, shelf (1084)     | A stray pale 1 px outline runs from the tank to the shelf's post and down the post's left side                                                            | `crop-z1-shelf-stray-outline.png`                         |
| 8   | Cliff Road, gully (860–940)  | The "broken bridge" is one thin plank hanging in the air: it touches neither the stone arch on the left nor the bank on the right                         | `crop-z1-culvert-plank.png`                               |
| 9   | Cliff Road, camp             | The cable starts in mid-sky (about 16 px in from the screen's left edge at camera 988)                                                                    | `crop-z1-cable-starts-midsky.png`                         |
| 10  | Cable car ride               | The cliff picture ends in a straight bottom edge; the foot station's wheel house, drums and a lamp hang in fog with no road under them                    | `ride1-0090.png`                                          |
| 11  | Cable car ride               | The Heath's ground comes down as a slab with a flat-cut bottom and sky under it; a vertical layer edge shows at x 553; fog blocks have straight edges     | `ride1-0450.png`, `ride1-0495.png`                        |
| 12  | Chapel Heath, arrival        | The cable is drawn across the whole screen, through the chapel's windows, far past the head station                                                       | `crop-z2-cable-halo-fill.png`                             |
| 13  | Chapel Heath, drive          | `heath-far`'s left edge shows as a vertical step in the pale band behind the lamps                                                                        | `crop-z2-far-seam.png`                                    |
| 14  | Chapel Heath, fog tide       | The tide has a rectangular notch at its foot, and it is cut in a straight vertical line at the zone's end, where the hotel's scene starts                 | `z2-tide-240.png`, `z2-gate-clear.png`                    |
| 15  | Hotel Terraces, forecourt    | The front balustrade (`hotel-front`) covers the hero completely for about 90 px of walking                                                                | `z2-to-z3-080.png`                                        |
| 16  | Hotel Terraces, loggia roof  | Stray baluster posts float in the sky above the loggia's rail (one between the HUD panels)                                                                | `crop-z3-stray-baluster.png`, `z3-walk-x3900.png`         |
| 17  | Hotel Terraces, balconies    | The three balconies (3508, 3804, 4028) hang in the air: no brackets, no wall at the play plane; the 3804 one is a bare dark slab                          | `z3-walk-x3520.png`, `z3-walk-x3760.png`                  |
| 18  | Hotel Terraces, loggia       | The arcade's left end is a straight vertical picture edge from roof to floor (no pier, no return wall)                                                    | `z3-walk-x4010.png`                                       |
| 19  | The fall                     | The hole is a flat dark rectangle; a pale hard-edged column is drawn over the roof and the HUD; the falling floor is flat pale rectangles                 | `sheet-fall.png`, `fall-0040.png`                         |
| 20  | Goods lift ride              | Hard-edged rectangles of another brick tone round the lift; near the top the clouds show through the brick wall, with a flat dark rectangle top left      | `ride2-0100.png`, `ride2-0500.png`                        |
| 21  | Roof Terrace                 | The boss is the blue djinn with sand-coloured whirlwinds and a desert raider: known stand-ins, but the pale-fog palette for the whirlwinds (P1) is not in | `z5-boss-480.png`, `z5-phase2-200.png`                    |

## Every zone (fix these once, they lift several marks at a time)

1. **Light drawn as boxes.** Lamp pools under the loggia and in the cellars are stacks of
   translucent rectangles; cellar light shafts are straight-sided columns; lamp halos on the Heath
   are flat pale discs with a hard rim (they read as a second moon behind the chapel). Fix: one
   soft radial sprite per halo (dithered to nothing over its last third), a cone sprite for each
   pool and shaft (wider at the foot, ragged dithered sides, brightest on the floor), drawn
   additive. Shots: `crop-z3-loggia-beams.png`, `z4-walk-x5220.png`, `z4-walk-x5300.png`,
   `z4-walk-x4722.png`, `crop-z2-cable-halo-fill.png`.
2. **Picture edges.** Every layer piece that ends inside the screen needs a feathered or
   overlapped end, and nothing may be lifted off its ground (rows 3–5, 10, 11, 13, 14, 18 above).
3. **Blurred pieces.** The entry edge and `road-front`'s rubble are soft, resampled art beside
   crisp tiles. Redraw or re-export them on the 1 px grid.
4. **The hiding tell.** The crow only sits; the raider is hidden one tick and at the top of his
   leap the next; the crow flies after him (`sheet-z1-tell.png`). Fix: over the 22 ready ticks the
   crow flaps and lifts off first, the cover shakes 1 px, a glint or hat brim shows over its top;
   then the raider rises from behind the cover (two or three frames clipped by it) with the leaf
   or dust burst at its top edge.

## Cliff Road

Good: six ground heights, the walked flight, the culvert cave under the upper road, the car with
its crow, the camp, the cable station, crisp masonry with drains, ferns and lichen.

- **Environment 7.** 1) Fix rows 1–5 and 9. 2) The far view is a sea plate with five small motifs:
  add one continuous far headland band (0.12) and a nearer scrub slope (0.45) that stands on the
  road line, so the cart and the ruined wall have ground. 3) The waterfall pillar is used twice in
  two screens (x ~200 and ~900): keep the gully's, swap the first for another piece.
- **Composition 7.5.** 1) The first screen opens on the broken edge and an empty left third: give
  it the entry door (or, until Koh Ker merges, a finished rock edge) and move the spirit house
  nearer the door. 2) The loot shelf at 420 runs into the car's back: move it 24 px left or drop
  it 8 px so the two do not touch.
- **Visual effects 7.** 1) Waterfall foot: a 3-frame foam and a mist patch 24 px wide (now a few
  white pixels). 2) Ground fog lying in the gully (the plan's first fog). 3) The hiding tell
  ("Every zone", 4). 4) Ripples on the puddles.
- **Lighting 7.5.** 1) The camp fire and the culvert candle throw no pool on the tiles: amber pool
  28–40 px on the ground and the culvert's wall. 2) The station lamp's halo when the car is ready.
- **Tile map and terrain 7.5.** 1) Rows 6, 7, 8: a stone or timber bracket post for the first
  shelf in the kit's colours and a dressed underside (roots, ferns, drops); remove the stray
  outline; build the broken bridge as the plan says (stone half-arch from the pier, then two
  planks 5 px thick, one cracked, rope lashings, resting on the far bank). 2) The retaining wall
  is one block repeated with the same cross joint for 1100 px: add two or three block variants
  (a long stone, a patched course, a weep hole row) and a darker footing course.

## Chapel Heath

Good: the chapel, the pagoda, the stone bridge, the well, the lion, the gate; the best small
dressing of the mission.

- **Visual effects 6.** 1) The fog tide is a flat white wall over half the screen with faint
  circles in it; it reads as a screen wipe and hides the level and the hero (`z2-tide-240.png`).
  Build it from the fog pictures: a soft leading edge of three tongues along the ground, wisps on
  top, 60–70 % cover at its densest so shapes still show through, the lamps' amber showing for the
  first 40 px, a swirl where a raider steps out. Remove the notch at its foot and let it fade out
  past the zone's end instead of being cut. 2) The stream gully has no water: a water strip with
  ripple and glint under the bridge. 3) Row 12, the cable. 4) Ghost lights were not visible in
  any frame: make them readable (aqua, 3–4 px, slow).
- **Lighting 7.** 1) Halos ("Every zone", 1). 2) Amber pools on the terrace under each lamp and on
  the chapel's sill.
- **Tile map and terrain 7.** The layout is good (0, +16, +32, −16, +48, 0, +24, +16; bridge, deck
  on posts, slab, shelf). The fill is not: under the top strip it is soft, large pale squares in a
  light-and-dark patchwork with no courses, then a row of round beads (`crop-z2-cable-halo-fill.png`).
  1. Redraw the heath fill as bedded rock or coursed rubble at the top strip's pixel density, with
     cracks, moss seams and a dark footing. 2) Drop the random per-block shading. 3) The leaning
     ladder by the well reads as climbable and is not: swap it for a broken trellis or a pole.

## Hotel Terraces

Good: the hotel front, the undercroft room under the upper terrace (a real second route), the
loggia, the rain, the lit windows.

- **Composition 7.5.** 1) Row 15: lower the front balustrade so its rail is under the hero's knees,
  or move it to the first 60 px before the walk starts. 2) The front urn stands over the grand
  stair: shift it left of the first step.
- **Visual effects 7.5.** 1) Light pools ("Every zone", 1). 2) The chandelier does not fall and
  has no pool under it. 3) Splashes where rain meets the tiles, and a drip line along the loggia's
  eave.
- **Lighting 7.5.** Same as 1 above; the window glows are large even blobs: make each smaller and
  brighter at the pane.
- **Tile map and terrain 7.5.** 1) Rows 16–18: remove the stray posts; give every balcony two
  iron brackets and a strip of wall or a pier behind it; close the arcade's left end with a corner
  pier. 2) The plaster fill is a wide, flat, pale band across the bottom fifth of the screen: add
  string courses, a plinth line, window slits or blind arches, and stains under the cornice. 3) The fallen-plaster brick patch is one goblet shape stamped six or more times per screen: three
  shapes, placed unevenly. 4) The grey rubble heap is used seven or more times in the zone: vary
  it (a slate pile, a broken shutter, a cafe chair). 5) The piano cover reads as a jar under a
  glassy sheet and is smaller than a raider: a real covered piano.

## The Cellars

Good: the vault picture, the barrels, the squeeze under the hanging brick mass, the lift.

- **Environment 7.5.** `back-cellar` (504 px) repeats: the same boiler door, wine rack and jar
  shelf pass four times, so the wine cellar, the boiler room and the kitchens are one room.
  1. Three back pictures, one per room (racks and barrels; boiler, pipes and gauges; range, copper
     pots, a table). 2) The kitchens' furniture barricade and the range from the plan.
- **Visual effects 6.5.** 1) The cistern is a flat dark slab: a water strip with a surface line,
  ripple, shimmer under the shaft, and the hero wading. 2) Steam is a short white smear: a rising
  3–4 frame puff at the pipe and a standing wisp at the boiler. 3) Shafts and pools ("Every zone",
  1). 4) Drips with a splash ring on the flagstones; bats on landing were not seen.
- **Lighting 7.** 1) As above. 2) The wall candles have no halo or pool on the play plane.
- **Colour grading 7.** The play-plane brick is warm, bright red-brown; the wall behind is cool
  grey-teal: the ground looks pasted on. Pull the kit's brick toward the ramp's darker, cooler
  end (about 15 % less saturation, 10 % darker, cool the shadows) or raise the cellar wash to
  match, and keep the flagstones the palest thing.
- **Tile map and terrain 7.5.** 1) Flagstones 6 px thick with joints (now a thin pale line on
  brick). 2) The catwalks over the cistern are thin bars: chain hangers up to the vault and a
  broken end. 3) The hanging brick mass over the squeeze needs an underside (arch stones, a pipe,
  drips). 4) Break the brick fill with a stone footing, an arch, a drain.

## Roof Terrace

Good: the moon, the skyline, the fog sea, the beacon house, the lift's head.

- **Visual effects 6.5.** 1) No intro (lamps lighting one by one). 2) Nothing changes at half
  health (lamps stay lit, no fog over the roof): `z5-phase2-200.png`. 3) The beacon does not light
  when he falls. 4) Wisps crawling over the tiles; the fog sea should move.
- **Lighting 7.5.** Lamp pools on the tiles; a moon rim on the left edges of the stacks and tank.
- **Colour grading 7.** Row 21: the blue djinn, tan whirlwinds and tan raider break the roof's
  blue-teal and amber. At least the pale palette for the whirlwinds and a cool tint on the
  stand-in, until his own frames are in.
- **Tile map and terrain 6.5.** The arena is a level floor with two 16 px bumps and two chimney
  tops; against "never flat" it is the flattest screen of the mission. 1) A sunken skylight well
  (−16) in the middle with a glass or iron grating to drop through. 2) The water tank on a raised
  deck (+32) reached from a chimney base. 3) A cornice ledge below the balustrade at the roof's
  end as a second way round. 4) More small things on the tiles: slates, a fallen weather vane,
  puddles with moon glints, a drip bucket.

## Rides and the fall

- **Cable car 5.** Rows 10 and 11. 1) Carry the road's tiles and camp down with the scroll until
  they leave the screen (or cover the cut with a fog band that rises with the car). 2) Feather the
  cliff's left edge; no straight bottom edge. 3) Bring the Heath in behind fog, not as a slab with
  sky under it. 4) The same cliff comes back after the white-out with the sea still under it: after
  the cloud the sea is gone.
- **The fall 5.5.** Row 19. A ragged hole with broken joists, dust and falling tiles, no column
  over the HUD; the shaft is one flat brick wallpaper: add beams, a broken pipe, the vault's crown,
  dust and bats, and cool the brick.
- **Goods lift 6.5.** Row 20. The four rooms are good pictures but each passes twice and the wall
  between them is flat wallpaper with seams: one pass of each room, iron bands and floor edges
  between them, and a clean cut to the sky at the head-house (no clouds through brick).

## Top fixes, most worth first

1. Fog tide redrawn (Heath VFX 6).
2. Light as soft sprites, not boxes and discs (lighting and VFX in every zone).
3. Rides and the fall: the cut edges, the floating station, the slab of Heath, the brick wallpaper.
4. Floating and cut things: cart, plank bridge, balconies, stray balusters, cable through the
   chapel and starting in mid-sky, layer seams.
5. Tile fill: Heath rock, Terraces plaster, Cellars brick colour and flagstones.
6. Roof: more ground heights; boss intro, half-health change, beacon; stand-in palette.
7. Cistern water, stream water, steam, waterfall foam.
8. Blurred entry edge and front rubble; white post; stray outline.
9. Cellars: three back pictures.
10. The hiding tell.
