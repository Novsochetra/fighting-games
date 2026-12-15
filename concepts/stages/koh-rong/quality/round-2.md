# Koh Rong (mission 19): quality review, round 2

Reviewer: a fresh Fable reviewer who did not build the stage and did not write round 1. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18.

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` (ticks
stepped, the hero walked with held keys, raiders knocked out with the game's own `knockOut`), and
every frame was drawn by the game's own `renderFrame` onto a canvas of the reviewer's, so no frame
is stale. All five zones were walked end to end, both rides were kept every 30 ticks from the
waiting cue to the arrival, ten hiding covers were watched from tell to leap (13 frames each), and
the boss was seen as the hero arrives, appearing, in both attacks, at half health and after he
falls. Nothing in the game's code or art was changed. Round 1's scores were not carried over.

Shots are in `round-2/` (90 files; the names below are in that folder). `z1…z5-*-cam<cameraX>` are
whole frames, `ride1-*` and `ride2-*` the rides (the number is the ride's tick), `sheet-*` several
frames on one picture, `crop-*` close crops at four times. World x is the game's own; a zone's
offset is world x less its left wall (Beach 300, Village 1752, Pier 3204, Hill 4464, Cove 5916).

## Verdict

**Not passed. Every zone and both rides still have a mark under 8. The Stilt Village is closest:
only its composition is under, and only because of the two joins and the front layer.**

Round 1's biggest gains are real: the hidden raiders now wait for the hero in every zone, they rise
from behind their cover and seven covers throw a loose part, the lighthouse is a tower, the pier's
deck and the hanging decks are whole, the two arrivals are clear of clutter on the Cove. What still
holds the mission back:

- both rides are still broken pictures: stacked cliff pictures with straight seams, a floating
  block, the Hill's ground coming down as a slab, a black hole in the cave's mouth, a wipe line,
- the two zone joins are no longer double exposures but hard vertical cuts down the whole screen,
- the Pier's moon path is drawn over the deck, the covers and the hero,
- the Cove's ship reads as a brick quay, its boss pops in, throws desert rock and a boulder, and
  half health changes little,
- the tile fill is still weaker than the paintings (beach boxes, hill cobble course),
- the hoist still sets the hero down under a front leaf.

## Scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8.5         | 7.5         | 7.5            | 7.5      | 7.5            | 7                    |
| Stilt Village   | 9           | 7.5         | 8              | 8.5      | 8              | 8                    |
| Long Pier       | 8           | 7.5         | 7              | 8        | 8              | 8                    |
| Lighthouse Hill | 8.5         | 7.5         | 7.5            | 8        | 8.5            | 7                    |
| The Cove        | 7.5         | 7           | 6.5            | 7.5      | 6.5            | 6.5                  |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 7.5         | 7           | 6              | 7.5      | 8              | 5.5             |
| Lamp lift ride | 7           | 7           | 6.5            | 7        | 7.5            | 5.5             |

What is good and should not be touched: the three skies; the first beach screen (door, palms, fish
rack, spirit house, boulders: `z1-01`); the hut under the palms with the headland in the sun's haze
(`z1-04`); the tidepool (`crop-z1-gully-box-walls-boulder-fill-haze`); the whole village picture,
above all the roof walk over the low landing with the lit lighthouse behind (`z2-07`, `z2-08`) and
the hanging decks on their ropes (`z2-05`); the lamp halos; the pier's iron frame, the landing with
the moored boat and the pallets on chains, the blue wake under it (`z3-05`), the punt in its slings
(`z3-08`); the bay full of lit fishing boats under the hoist (`ride1-090`); the jungle, the bridge
over the dark gully, the root claws on the wall (`z4-02`, `z4-03`); the lighthouse yard with the
tower, the keeper's house and the lamp lift in its halo (`z4-06`, `crop-z4-lift-cue-cobble-courses`);
the shaft's lit niches and rails without rungs (`ride2-090`); the ship seen through the cave's mouth
(`ride2-330`, below the hole); the cove's masts, rigging and quay (`z5-00`).

Doors: the entry door (Bokor's door at dusk) stands flat on the sand, its steps on the road's
line, cut by the screen's left edge as on every mission (`z1-01-entry-door-cam0`): pass. The end
door (the keeper's storehouse) stands on the quay's line, its own steps down to it, nothing under
them (`crop-z5-end-door-quay-chest`, `z5-08`): pass. No ladder stands anywhere and the shaft's rails
have no rungs: pass (one small thing, row 33).

Hiding covers, tell to leap: boat, hut, great boulder, fish traps, jars, tarped crates, barrels,
fig boulder, lean-to, casks. The sail's and the net shed's leaps were seen in one frame each
(`z2-05`, `z3-07`); the banana clump was not seen leaping. In all ten the raider now rises from
behind the cover (blades, head, body over about 8 ticks) and jumps it. A loose part flies from the
hut (mat), the traps, the sail, the crates (tarp), the barrels, the lean-to (frame) and the casks
(tarp); nothing flies from the boat, the boulder, the jars or the fig. The gull and the fireflies
read at once; the crab reads on the boulder, fairly on the boat's nets, poorly on the hut's ridge.

## Round 1's rows, checked again

| Round 1 row                          | Now                                                                                              |
| ------------------------------------ | ------------------------------------------------------------------------------------------------ |
| 1 stale wave index                   | Fixed: Village, Pier and Hill hiders wait for the hero                                           |
| 2 leap in front of the cover         | Fixed for the rise; a loose part on seven of eleven; the shake cannot be seen in stills          |
| 3 crab tell                          | Better (dark crab); still weak on the hut                                                        |
| 4 floating sand block                | Fixed                                                                                            |
| 5 front boulder over the hero        | Fixed                                                                                            |
| 6 square sand boxes                  | Not fixed: the dune's steps and the gully are still boxes (rows 3, 4)                            |
| 7 dot row, tuft on the open face     | Partly: strata are in; a regular row of marks and dark tufts remain (rows 1, 2)                  |
| 8 sea strip's upright edge           | Partly: punts replace the sand boxes; the strip still starts at an upright edge (row 8)          |
| 9, 10 joins                          | Changed, not fixed: a hard cut instead of a double exposure (rows 10, 16)                        |
| 11 hanging decks                     | Fixed                                                                                            |
| 12 black half disc                   | Still there, small (row 13)                                                                      |
| 13 pier's flat rectangles            | Fixed                                                                                            |
| 14 islets in the sky                 | Fixed                                                                                            |
| 15 pallets on nothing                | Fixed                                                                                            |
| 16 cliff comes in as a rectangle     | Fixed at the first entry (`ride1-090`)                                                           |
| 17, 18 cut foot, white rings, repeat | Not fixed: every picture's foot is a straight cut with a band of white rings (row 21)            |
| 19 cliff's pixel size                | Fixed                                                                                            |
| 20 the Hill's ground as a slab       | Not fixed (row 24)                                                                               |
| 21 bands, rungs, black band          | Rungs gone; the black band is now a band of ghost tiles (row 28); seams remain                   |
| 22 not in a shaft, chains, dark cave | Chain fixed; still in front of the wall; the cave still very dark and coarse (rows 27, 29)       |
| 23 coarse water, black bar           | Water better; a black hole in the mouth and a wipe line instead (rows 30, 31)                    |
| 24 arrival under leaves              | Not fixed (row 25)                                                                               |
| 25 one cobble wall to wall           | Partly: three courses now, each still one piece repeated (row 26)                                |
| 26 lighthouse's size                 | Fixed                                                                                            |
| 27 pale box over the lift            | Fixed                                                                                            |
| 28 cove arrival                      | Fixed                                                                                            |
| 29 hull as stacked rectangles        | Not fixed (row 36)                                                                               |
| 30 boss walks in, sand and rock      | Partly: he pops in on the deck; spouts are water; rock debris and a boulder remain (rows 34, 35) |
| 31 nothing at half health            | Partly: two raiders and brighter streaks; no swell (row 37)                                      |

## Cut off, floating or broken (every one found)

| #   | Where                                           | What                                                                                                                                                                                                                                              | Shot                                                                                        |
| --- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| 1   | Beach, screen bottom at world ≈ 150, 540, 715   | A dark teal tuft sits on the open sand face at the screen's bottom edge, cut by it; three seen. It reads as a blot on the bright sand                                                                                                             | `crop-z1-screen1-dressing-sandfill-tuft`, `z1-02`, `z1-04`                                  |
| 2   | Beach, the whole road's fill                    | The lowest stratum carries one small mark about every 32 px in a level row                                                                                                                                                                        | `crop-z1-screen1-dressing-sandfill-tuft`                                                    |
| 3   | Beach, world 588–604                            | The dune is two 8 px sand blocks with upright faces                                                                                                                                                                                               | `z1-02`, `z1-04`                                                                            |
| 4   | Beach, world 876–964                            | The gully is a square pit: upright sand walls, a flat pale back, and the jar stands on a square sand pedestal (world ≈ 944–964)                                                                                                                   | `z1-06`, `crop-z1-gully-box-walls-boulder-fill-haze`                                        |
| 5   | Beach, world 972–1056                           | Under the two kit boulders the fill is two flat darker rectangles with straight upright edges                                                                                                                                                     | `crop-z1-gully-box-walls-boulder-fill-haze`, `z1-07`                                        |
| 6   | Beach, world 1100–1148 and 1196–1244            | The Harpooners' two slabs are slabs of beach sand floating in the air over the shelf, with dark scribbled root hangs under them                                                                                                                   | `z1-07`, `z1-08`                                                                            |
| 7   | Beach, mid layer, screens 2 and 3               | The headland's haze is in blocks three to four times the game's pixel, beside crisp palms and boulders                                                                                                                                            | `crop-z1-gully-box-walls-boulder-fill-haze` (lower half), `z1-05`                           |
| 8   | Beach, world ≈ 1340                             | The sea strip starts at a straight upright edge let into the sand, like a box of water                                                                                                                                                            | `z1-10-wet-sand-sea-box-cam1092`                                                            |
| 9   | Beach, world 1324–1500                          | No first glow: the wave's edge is not lit and the hero's steps leave nothing on the wet sand; one 6 px streak as he leaves it                                                                                                                     | `crop-z1-wet-sand-no-glow-cut-through-palm`                                                 |
| 10  | Beach → Village, world 1500, camera 1120–1500   | A hard vertical cut down the whole screen: orange dusk left, blue night right, straight through the sky, the headland and the palm's crown; the palms hide a third of its height. The dusk grade does not ramp: the sky is full orange at the cut | `z2-00`, `z2-01`, `z2-01b`, `z2-02`, `crop-z1-wet-sand-no-glow-cut-through-palm`            |
| 11  | Beach → Village, world ≈ 1600                   | The sea strip changes colour (dusk teal to night blue) at a straight upright seam                                                                                                                                                                 | `z2-02`, `z2-03`                                                                            |
| 12  | Village, camera 1500–1670                       | A pale upright band with a straight edge, 40–80 px wide, slides along the left of the screen (screen x 6–90 at camera 1501, 0–45 at camera 1666)                                                                                                  | `z2-03-join-pale-column-sea-seam-cam1501`, `z2-04`                                          |
| 13  | Village and Pier, front layer                   | Two black tackle blocks hang from the screen's top edge with no rope (`timber-front` x ≈ 390 and 1157), one over the HUD; two round bollard tops are cut by the bottom edge (x ≈ 310, 1015)                                                       | `z2-04`, `z2-07`, `z3-05`                                                                   |
| 14  | Village, world ≈ 2090, front layer              | The front lamp post stands on the square's first step, where wave 2 is fought, and covers the hero as he passes                                                                                                                                   | `z2-05`                                                                                     |
| 15  | Village, world ≈ 2205–2260                      | Behind the jars two flat cream boards read as blank cards; the lamp beside them is a noisy patch of white and cyan pixels in its halo. The traps that fly off are tan while the stack is dark navy                                                | `crop-z2-square-jars-boards-lamp`, `sheet-z2-ambush-traps-gull`                             |
| 16  | Village → Pier, world 2952, camera 2570–2960    | The same hard cut: the blue hour ends on a straight line, the granite headland is sliced off, the Milky Way starts on the line; then a 5 px sliver and a pale band (world ≈ 3062–3092)                                                            | `z2-10`, `z3-00`, `z3-01`, `z3-02`, `z3-03`                                                 |
| 17  | Pier, the whole zone, screen x ≈ 175–205        | The moon path is a column of white dashes drawn over the deck, the iron frame, the crane's cargo, the covers, the lamp and the hero, down to the waterline. It follows the moon, so it is on every screen                                         | `z3-04`, `crop-z3-moontrail-dashes-over-cover-and-deck`, `z3-06`, `sheet-z3-ambush-barrels` |
| 18  | Pier, world 3364–3394                           | The tarped crates stand under the crane's hanging pallet and the two merge into one tower                                                                                                                                                         | `z3-04`, `sheet-z3-ambush-crates-tarp-moontrail-over-cover`                                 |
| 19  | Pier, far and near layers                       | The far headlands are flat blocks in coarse pixels; the cliff at the pier's head (world ≈ 4085 on) starts at a straight upright edge and is soft beside the crisp punt                                                                            | `crop-z3-moontrail-dashes-over-cover-and-deck`, `z3-08`                                     |
| 20  | Hoist ride, start                               | The ride starts the tick the hero's foot touches the punt's end, so he rides on its very tip, half off the bow                                                                                                                                    | `sheet-ride1-a-wait-000-180`                                                                |
| 21  | Hoist ride, t ≈ 90, 240, 390, 420               | Bands of small white rings on the cliff; each stacked picture ends in a straight horizontal cut with such a band along it                                                                                                                         | `ride1-090`, `ride1-240-seam-white-rings`                                                   |
| 22  | Hoist ride, t ≈ 360–400                         | A rectangular block of cliff with straight left, right and bottom edges hangs in the sky beside the next picture                                                                                                                                  | `ride1-390-floating-block`                                                                  |
| 23  | Hoist ride, t ≈ 400–520                         | The cliff becomes a column with straight upright sides, and flat dark teal fills the screen to its right                                                                                                                                          | `ride1-420-column-straight-edges`                                                           |
| 24  | Hoist ride, t ≈ 450–510                         | The Hill's ground comes down as a strip across the whole screen with a straight underside and a pale see-through band on it, the bay showing under it                                                                                             | `ride1-480-hill-slab`, `sheet-ride1-c-450-arrive`                                           |
| 25  | Hill, arrival, world 4504–4560                  | The hoist sets the hero down behind the front layer's big dark leaf (`hill-front` x 40–95): his head and chest are covered. The front vine over the HUD has a pale 1 px outline                                                                   | `z4-00-arrival-hero-under-front-leaf-cam4464`                                               |
| 26  | Hill, world 4700–5616                           | The wall is three courses, each one piece repeated: the round cobble a dozen times in a row, a grey arc slab six times, then flat squares whose grid shows                                                                                        | `crop-z4-cobble-and-arc-tiles-repeat`, `crop-z4-lift-cue-cobble-courses`, `z4-03`           |
| 27  | Hill, world ≈ 4916                              | The waterfall is a straight white bar 10 px wide with no spray seen at its foot                                                                                                                                                                   | `crop-z4-gully-waterfall-bar`                                                               |
| 28  | Hill yard, world ≈ 5450–5540, top of the screen | A flat white bar and a see-through piece of a second tower lie beside the lighthouse under the HUD                                                                                                                                                | `crop-z4-yard-white-bar-ghost-tower`, `z4-06`                                               |
| 29  | Lamp lift ride, t ≈ 0–100                       | The lift sinks in front of the yard's wall, not in a shaft; under the wall a band of ghosted tile squares 70 px tall crosses the screen                                                                                                           | `sheet-ride2-a-000-210`, `ride2-090-ghost-tile-band`                                        |
| 30  | Lamp lift ride, t ≈ 140–250                     | A straight horizontal seam across the whole screen between the lit shaft and the cave; the cave is near black and in pixels two to three times the lift's                                                                                         | `ride2-180-straight-seam-dark-cave`, `ride2-240-coarse-grotto`                              |
| 31  | Lamp lift ride, t ≈ 270–360                     | A pure black hole fills the top of the cave's mouth, with a white fringe of loose pixels on its left edge                                                                                                                                         | `ride2-330-black-hole-in-mouth`, `sheet-ride2-b-240-450`                                    |
| 32  | Lamp lift ride, t ≈ 420–490                     | The Cove comes in under a straight line that sweeps up the screen with a ragged row of brown planks on it: a wipe, not an arrival                                                                                                                 | `ride2-450-wipe-line`, `sheet-ride2-c-480-arrive`                                           |
| 33  | Hill, world ≈ 4984                              | The lean-to's loose part is an open frame with two cross rails; for half a second it is close to a ladder                                                                                                                                         | `sheet-z4-ambush-leanto-frame`                                                              |
| 34  | Cove, world ≈ 6090–6116                         | The deck is empty while the lift lands and while the hero walks 80 px; 20 ticks after he passes world 6026 the boss is there, whole, from one tick to the next                                                                                    | `z5-00`, `z5-01`, `z5-02`, `sheet-z5-boss-pops-in`                                          |
| 35  | Cove, the boss                                  | The stand-in is rust brown under the moon (the tint does not show); his slam throws brown rock and tan dust, at half health he throws a desert boulder, he flashes orange; his spouts are two flat pale-blue bars (world ≈ 6275–6300)             | `z5-03`, `z5-04`, `sheet-z5-phase-two-boulder-throw`, `sheet-z5-boss-slam`                  |
| 36  | Cove, the ship                                  | The hull is three courses of short planks with staggered joints: a brick wall. No curve at bow or stern, the stern castle is one 16 px step, the hatch's well does not read. The glow along it is soft pale smudges                               | `crop-z5-stern-lift-cargo-brick-hull`, `z5-08`                                              |
| 37  | Cove, half health                               | Two raiders leap out and the waterline's glints brighten. No swell, no tilt, no blue light on the hull or the fighters that can be seen                                                                                                           | `z5-05`, `z5-06`                                                                            |
| 38  | Cove, behind the fight                          | The scene is the plate alone (no layer): an open bay, not a cave's mouth; the moon sits behind the score panel                                                                                                                                    | `z5-00`, `z5-08`                                                                            |

Smaller: the first screen's painted boulders are lit from the upper left while the sun is on the
right (`crop-z1-screen1-dressing-sandfill-tuft`); the boat's raider shows his feet under the hull
on the leap's first tick (`sheet-z1-ambush-boat`); the crab on the hut sits on a green tuft and is
hard to find (`sheet-z1-ambush-hut-mat`); the jars' raider shows between the jars at +2
(`sheet-z2-ambush-jars`); the camp's light pool is yellow-green, not amber (`z4-03`); the market is
370 px of one level (`z2-09`); the chest lands on the foot of the door's steps (`z5-08`).

## Fixes, zone by zone (every mark under 8)

### Sunset Beach

- **Composition 7.5.** 1) Row 10: the zone ends on a cut down the whole screen. 2) Row 6: the two
  slabs at world 1100–1148 and 1196–1244 are floating sand; make them granite shelves or driftwood
  and palm-trunk decks. 3) Row 1: take the dark tufts off the open face (world ≈ 150, 540, 715).
- **Visual effects 7.5.** 1) Row 9: light the first wave's edge blue and leave glowing footprints
  on world 1324–1500; neither shows. 2) A loose part for the boat (a net bundle or an oar, world 500) and a spray of sand for the boulder (world 1240). 3) The crab on the hut (world 730) on bare
  thatch, not on the green tuft. 4) The sun shafts are faint: one or two that read between the
  grove's palms (world 610–860).
- **Lighting 7.5.** The first screen's boulder group (near layer, screen x 280–380 at camera 0)
  is lit from the upper left: a warm orange rim on its right edges, as the kit boulders now have.
- **Colour grading 7.5.** Row 10: `fadeOver: 384` shows nothing; the plate and the layers stay full
  orange to the line. Cool the plate and the layers too over world 1068–1452, or the cut will
  always be a jump.
- **Tile map and terrain 7.** 1) Row 4: slope or rock sides for the gully, no pedestal under the
  jar (world 876–964). 2) Row 5: a real rock foot under the kit boulders (world 972–1056). 3) Row
  3: a slope piece on the dune (world 588–604). 4) Row 2: break the row of marks. 5) Row 8: the
  sea meets the sand on a wet slope, not an upright edge (world ≈ 1340).

### Stilt Village

- **Composition 7.5.** 1) Rows 10 and 16: the zone opens and closes on a hard cut. A near piece
  must cover the line from the ground to the screen's top (a house wall or a tall palm 40–60 px
  wide drawn in front of both scenes at world 1500 and 2952), and the two skies must be close in
  colour where they meet. 2) Row 12: remove the pale band. 3) Row 13: give the tackle blocks a rope
  to the top edge or take them out; keep them off the HUD. 4) Row 14: move the front lamp post off
  the square's edge (world ≈ 2090).
- Rows 11 and 15 are small and should still be done.

### Long Pier

- **Composition 7.5.** 1) Row 16. 2) Row 18: move the crates' cover or the pallet 40 px apart
  (world 3364, 3394). 3) Row 19: a ragged, feathered edge on the head's cliff (world ≈ 4085).
- **Visual effects 7.** 1) Row 17: the moon path must lie on the far sea only (screen y about
  118–150) and behind the pier, its props and the fighters; paint it into the plate or draw it on a
  back plane. 2) The plan's boats on glowing wakes before wave 2 were not seen in this walk; one
  wake across the far sea.

### Lighthouse Hill

- **Composition 7.5.** 1) Row 25: move the big leaf off `hill-front` x 0–160. 2) Row 28: take the
  white bar and the second tower out of the yard's top (world ≈ 5450–5540).
- **Visual effects 7.5.** 1) Row 27: a waterfall with a broken edge, two tones and spray at its
  foot (world ≈ 4916). 2) Row 28: the beam leaves the screen's top as a soft cone, not a white bar. 3) Row 33: a tarp or thatch panel instead of the two-rail frame.
- **Tile map and terrain 7.** Row 26: no piece more than three times running in any course; mix
  large granite blocks, earth with roots, a ledge course and a mossy seam through all three
  courses; hide the bottom course's grid (world 4700–5616).

### The Cove

- **Environment 7.5.** Row 38: a cave's arch or cliff layer over the bay, so the ship lies in the
  cave's mouth as the ride's last frames show it; the moon clear of the score panel.
- **Composition 7.** Row 34: he must stand on the deck from the first frame of the arrival, at
  world 6116, and turn as the hero steps down. The fight then drifts onto the quay in front of the
  door (`z5-05`): keep him on the main deck (world 6020–6228).
- **Visual effects 6.5.** 1) Row 35: sea spray and blue-white light for the slam, no rock; no
  boulder throw (a net of floats, an anchor on its chain); spouts as tapering water with a crown,
  not bars. 2) Row 37: the swell must be seen: the waterline rising and falling 3–4 px, the hull's
  glow pulsing wide, a blue wash up the hull and on the fighters. 3) Row 36: glow streaks along the
  hull that read as light on water.
- **Lighting 7.5.** A cool moon rim on the masts, the rail and the cargo; blue light from below
  in phase two.
- **Colour grading 6.5.** Row 35: until his own frames are in, tint the stand-in to moonlit
  blue-grey with brass (the tint of 0.36 does not show) and take the orange out of his flash.
- **Tile map and terrain 6.5.** Row 36: long strakes with a wale and a curved bow (world ≈ 6212)
  and stern (world ≈ 5916–5940); a stern castle that reads as one (rail, a second step); a hatch
  with coaming in its well (world 6148–6180).

### Hoist ride

- **Tiles and edges 5.5.** Rows 21–24. 1) One cliff from the surf to the rim with no joint that
  shows: overlap each picture on the next behind an overhang, a ledge with ferns or a fog band, not
  a cut. 2) The white rings out. 3) The cliff runs to the screen's right edge the whole way. 4) The
  Hill's ground does not come down as a strip: hide its underside behind the cliff's rim with rock
  under it.
- **Visual effects 6.** The rides file has no air at all. Bats out of a crack, one wave lighting
  the punt blue from below, a sway on the vines.
- **Composition 7.** Row 20: start the ride when he stands 20 px or more onto the punt, or carry
  him to its middle. Rows 22 and 24 break the picture twice.
- **Environment 7.5, lighting 7.5.** The bay is the best thing here; the lantern on the spreader
  throws no light on the cliff as it passes.

### Lamp lift ride

- **Tiles and edges 5.5.** Rows 29–32. 1) A shaft mouth in the yard, the lift inside it from the
  first tick. 2) No band of ghost tiles (t ≈ 90). 3) A ragged, lit lip between the shaft and the
  cave, not a line (t ≈ 150–180). 4) The cove's sky behind the whole mouth: no black (t ≈ 270–360). 5) The landing rises as the ship's stern with water round it, not under a sweeping line with
  planks on it (t ≈ 420–490). 6) `shaft-grotto` on the game's pixel.
- **Visual effects 6.5.** The niches light and the lift jams, which is right. Still missing: bats,
  the beam's pulse, blue ripples on the grotto's roof.
- **Lighting 7.** Lift the cave's darks to deep teal and let the lantern light the rock near it.
- **Environment 7, composition 7, colour grading 7.5.** Follow from the rows above.

## Top fixes, most worth first

1. Both rides' edges (rows 21–24, 29–32).
2. The two joins (rows 10, 12, 16).
3. The Pier's moon path (row 17).
4. The Cove: boss on the deck from the start, his effects and tint, the swell, a hull that is a
   ship (rows 34–38).
5. The front leaf on the Hill's arrival (row 25).
6. Tile fill: the hill's courses, the beach's gully, boulder foot and slabs (rows 3–6, 26).
7. The beach's first glow and grade ramp (rows 9, 10).

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. Joins at world 1500 and 2952: the cut needs a cover from the ground to the screen's top, or a
   soft change over 60–100 px behind it; the grade's `fadeOver` must also cool the plate and the
   layers; the sea strip's two colours must blend at world ≈ 1600 (rows 10, 11, 16).
2. Lights with a parallax draw behind the ground, the props and the fighters, or get a `back`
   plane, so the moon path lies on the far sea only (row 17).
3. Hoist ride: stack the cliff pictures with an overlap, keep the cliff to the right edge, and
   bring the Hill in behind the cliff's rim, not as a strip (rows 22–24); start the ride with the
   hero 20 px or more onto the punt (row 20).
4. Lamp lift ride: a shaft mouth in the yard; no ghost tile band; the cove's plate behind the
   whole of the grotto's mouth; the arrival without the sweeping line (rows 29, 31, 32).
5. Ride air on both rides: bats, the wave's flare, the beam's pulse, ripples on the grotto's roof.
6. The Cove: the boss on the deck at world 6116 from the arrival's first frame (row 34); spray and
   blue-white light for the slam, no rock and no boulder, spouts with a shape (row 35); a swell at
   half health that moves the waterline and lights the hull (row 37); keep him on the main deck.
7. Beach: glowing wave edge and footprints that show on world 1324–1500 (row 9); slope pieces on
   the dune and the gully, no pedestal under the jar, a wet slope where the sea starts (rows 3, 4,
   8); slabs at offsets 800 and 896 as a rock or driftwood deck kind (row 6).
8. Loose parts for the boat and a sand spray for the boulder; the boat's raider clipped at the
   hull's foot on the leap's first tick.

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. Join covers: a near piece the full height of the screen at beach 1200 and village 1200, drawn
   over both scenes; the pale band out of the village's and the pier's first screens (rows 10, 12,
   16).
2. `timber-front`: ropes for the two tackle blocks or take them out, bollards raised or removed,
   the lamp post off world ≈ 2090 (rows 13, 14).
3. `hill-front`: the big leaf off x 0–160; the vine's pale outline cleaned (row 25).
4. Pier: `moon-trail` only on the far sea until the coder's back plane is in; the cover and the
   pallet apart; a feathered edge and the game's pixel on the head's cliff and the far headlands
   (rows 17–19).
5. `shaft-cliff`, `-b`, `-c`: no white rings, ragged overlapping feet, full width (rows 21–23).
6. `shaft-rock` to `shaft-grotto`: a ragged lit lip; `shaft-grotto` on the game's pixel and
   lighter; the mouth cut clean with no white fringe (rows 30, 31).
7. Beach: tufts off the open face, the mark row broken, a rock foot under the kit boulders, slab
   art for the two decks, a warm right rim on the first screen's boulders, `beach-mid`'s haze on a
   finer pixel, the crab on bare thatch, stronger shafts in the grove (rows 1, 2, 5–7).
8. Hill: fill variety in all three courses, a waterfall with spray, the beam as a soft cone and
   no second tower at the yard's top, a tarp for the lean-to's loose part, an amber camp pool
   (rows 26–28, 33).
9. Village: the boards behind the jars, the square's lamp, the flying traps in the stack's colour
   (row 15).
10. Cove: a planked hull with a wale and curved ends, a stern castle and a hatch that read, glow
    streaks that read, a moon rim, a cave arch layer, the moon clear of the HUD, a cool tint on the
    stand-in (rows 35, 36, 38).

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the
  covers' 1 px shake, the lift's jam, the sea's drift and the swell's timing were not judged.
- The lock waves were cleared with `knockOut` as they came, so no long fight was watched on any
  screen; the drop ambushes from the roofs were seen only in passing.
- The banana clump's leap; the sail's and the shed's were seen in one frame each.
- The boat raid's wakes on the Pier did not show in this walk.
- For the boss's first frames and the wet sand the hero was placed by hand (zone index set in the
  browser); half health was set by hand on the boss.
- The way out after the boss (the end door opening) and two-player play.
- Known stand-in, scored as seen: the boss's sprite.
