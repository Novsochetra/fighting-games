# Koh Rong (mission 19): quality review, round 1

Reviewer: a fresh Fable reviewer who did not build the stage. Date 2026-12-14. Build: worktree
`.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the real game on port 8945,
mission index 18.

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` (ticks
stepped, the hero walked with held keys, raiders knocked out with the game's own `knockOut`), and
every frame was drawn by the game's own `renderFrame` onto a canvas of the reviewer's, so no frame
is stale. All five zones were walked end to end, both rides were kept every 30 ticks from start to
arrival, five hiding covers were watched from tell to leap, and the boss was seen walking in, in
both halves of his health and after he falls. Nothing in the game's code or art was changed.

Shots are in `round-1/` (79 files; the names below are in that folder). `z1…z5-*-cam<cameraX>` are
whole frames, `ride1-*` and `ride2-*` the rides (the number is the ride's tick), `sheet-*` several
frames or crops on one picture, `crop-*` close crops. World x is the game's own; a zone's offset is
world x less its left wall (Beach 300, Village 1752, Pier 3204, Hill 4464, Cove 5916).

## Verdict

**Not passed. Only the Stilt Village is close; no zone and neither ride has all six marks at 8.**

The paintings are the best of the game so far: the dusk sky and the headland, the blue-hour
village, the moon over the pier, the jungle behind the hill, the cove. Four of five zones have real
height. What holds the mission back:

- both rides are broken pictures (straight-edged slabs, a black band, art at two or three times the
  game's pixel size, rails that read as ladders),
- the zone joins are double exposures with a hard vertical line,
- the hiding raiders are spoiled by an engine bug in two zones, and where they do play the raider
  pops up in front of his cover,
- the tile fill is weaker than the pictures behind it (boxed sand, one cobble repeated, flat
  rectangles in the pier),
- the Cove is a flat, narrow deck with a stand-in boss whose dust and rock spikes belong to the
  desert, and nothing of the plan's glow, swell or second phase shows.

## Scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8           | 7.5         | 7              | 7.5      | 7.5            | 7                    |
| Stilt Village   | 9           | 7.5         | 7.5            | 8.5      | 8.5            | 8                    |
| Long Pier       | 8           | 8           | 7.5            | 8        | 8.5            | 7.5                  |
| Lighthouse Hill | 8           | 7.5         | 8              | 8        | 8.5            | 7                    |
| The Cove        | 8           | 7           | 6.5            | 7.5      | 7              | 6.5                  |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 7           | 7           | 6              | 7.5      | 7.5            | 5.5             |
| Lamp lift ride | 6.5         | 6.5         | 6              | 6.5      | 7              | 5               |

What is good and should not be touched: the three skies and their grades (dusk, blue hour, full
moon with the Milky Way); the headland with the lighthouse in the sun's haze (`z1-j`); the whole
village picture, its lamp halos (soft, round, no boxes), the roof walk over the low landing
(`z2-f`, `z2-g`); the pier's iron framing, the crane, the moored boat and the hoist punt in its
slings (`z3-c`, `z3-f`); the jungle backdrop, the fig boulder and the bridge on the hill (`z4-c`,
`z4-d`); the cove's cliffs, masts and storehouse (`z5-a`); the tidepool (`sheet-z1-crops-tidepool-wetsand`);
the small dressing of the first beach screen (fish rack, spirit house, shells, starfish); the gull
that takes off from the fish traps and the fireflies that scatter from the lean-to, the two tells
that read at once (`sheet-z2-ambush-traps-gull`, `sheet-z4-ambush-leanto-fireflies`).

Doors: the entry door (Bokor's beacon house in a dusk tint) stands flat on the sand, its steps on
the road's line, cut by the screen's left edge as on every mission (`z1-0-entry-door-cam0`): pass.
The end door (the keeper's storehouse) stands on the quay's line with nothing under its steps
(`crop-z5-end-door`, `z5-f-boss-down-loot-door`): pass. No ladder stands in any zone; the lamp
lift's ride has two (row 21).

Hiding covers: the boat, the hut, the tarped crates, the lean-to and the fish traps were watched
from tell to leap; the barrels' leap was seen in one frame. The great boulder, the sail, the jars,
the net shed, the fig boulder, the banana clump and the casks were seen standing, not leaping.

## Cut off, floating or broken (every one found)

| #   | Where                                        | What                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Shot                                                                                    |
| --- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| 1   | Engine, Village and Hill                     | The hidden raiders leap out by themselves before the hero is near. Leaving a zone raises `zoneIndex` and keeps the old `waveIndex` (3), so every hider of the next zone counts as "his wave has come, left alone" and goes after 90 ticks. All three Village hiders had gone (ticks 4078, 4238, 4584) before the hero reached the Village (entered at 1862); they run in from 300–500 px off. The Pier's and the Hill's hiders stand under the same rule (not replayed: the index was reset by hand there) | `z2-a-join-from-beach-cam1459` (raider in the air, top right, zone not entered), `z2-c` |
| 2   | Every cover                                  | On the leap's first tick the raider stands whole in front of his cover, at its foot, then jumps over it. He never comes from behind it, the cover never shakes, and no loose part flies (mat, tarp, traps, barrel)                                                                                                                                                                                                                                                                                         | `sheet-z1-ambush-hut`, `sheet-z1-ambush-boat`, `sheet-z3-islet-band-ambush-crates`      |
| 3   | Beach and Pier covers                        | The crab tell is a pale crab about 9 px wide on pale thatch, pale net and pale sacks; its twitch frames move one or two px; no glint was seen. It does not read at play size                                                                                                                                                                                                                                                                                                                               | `sheet-z1-hut-tell-crops`, `sheet-z1-ambush-hut`                                        |
| 4   | Beach, offset 400 (world 700–732)            | A flat cream block hangs in the air behind the hut's roof: the palm-crown platform is drawn as a bare sand tile                                                                                                                                                                                                                                                                                                                                                                                            | `crop-z1-floating-sand-block-behind-hut`, `z1-e`                                        |
| 5   | Beach, world 540–600                         | The front-layer mossy boulder covers the hero to the waist as he walks up the dune                                                                                                                                                                                                                                                                                                                                                                                                                         | `z1-e-front-boulder-covers-hero-cam388`                                                 |
| 6   | Beach, world 588–604, 860–876, 940–972, 1308 | The dune and the gully are square sand boxes with upright faces: 8 px steps drawn as blocks, no slope piece                                                                                                                                                                                                                                                                                                                                                                                                | `z1-d-dune-hut-cam446`, `z1-g-gully-cam749`                                             |
| 7   | Beach, the whole road                        | The sand fill carries one row of dark dots at an even 16 px, like rivets; a dark root tuft sits on the open sand face (world ≈ 150)                                                                                                                                                                                                                                                                                                                                                                        | `sheet-z1-crops-boulder-door-sandfill`, `sheet-z1-crops-tidepool-wetsand`               |
| 8   | Beach end, world 1310–1560                   | The sea strip starts in a straight upright edge beside a sand column; the strand ends as a flat rectangle over the water; the "stepping rock" is a 32 px box of sand                                                                                                                                                                                                                                                                                                                                       | `crop-z2-join-stepping-blocks`, `z1-j`                                                  |
| 9   | Beach → Village, camera 1300–1460            | A double exposure for a whole screen: the dusk sky, palms and headland lie see-through over the village, the first stilt house is see-through, with a straight upright cut at screen x ≈ 5 and a pale column at 50–75                                                                                                                                                                                                                                                                                      | `z2-c-join-double-exposure-cam1333`, `crop-z2-join-seam-left`, `z2-a`                   |
| 10  | Village → Pier, camera 2904–3140             | The same join: a pale upright band with a straight edge down the left 50 px of the screen for a whole screen                                                                                                                                                                                                                                                                                                                                                                                               | `z3-a-join-from-village-cam2904`, `crop-z3-join-pale-band`, `z3-b`                      |
| 11  | Village, world ≈ 1975–2050                   | The two hanging decks over the gap have posts standing up from them and nothing holding them: no rope, no beam, no stilt                                                                                                                                                                                                                                                                                                                                                                                   | `z2-e-square-cam1963`, `sheet-z2-crops-square`                                          |
| 12  | Village, world ≈ 2200, front layer           | A black half disc at the screen's bottom edge in the front water (a bollard of which only the top shows)                                                                                                                                                                                                                                                                                                                                                                                                   | `sheet-z2-crops-square`, `z2-d`                                                         |
| 13  | Pier, world ≈ 3314, 3450, 3780, 3890, 4040   | Flat one-colour rectangles, 16–48 px wide, let into the plank deck where a piece is missing; the one under the lamp (3780) is lit pale and reads as a box                                                                                                                                                                                                                                                                                                                                                  | `crop-z3-deck-flat-rect`, `sheet-z3-crops-flat-blocks-islet`, `z3-b`                    |
| 14  | Pier, far layer, whole zone                  | Two islets with a tree float in the sky above the horizon, haze under them                                                                                                                                                                                                                                                                                                                                                                                                                                 | `sheet-z3-crops-flat-blocks-islet`, `z3-a`, `z3-d`                                      |
| 15  | Pier, world 3364, 3578, 3644                 | The pallets hang from a ring that hangs from nothing                                                                                                                                                                                                                                                                                                                                                                                                                                                       | `z3-c-stair-landing-cam3315`, `z3-d`                                                    |
| 16  | Hoist ride, t ≈ 60                           | The cliff comes in as a dark rectangle with a straight left and bottom edge, over the pier scene's own headland                                                                                                                                                                                                                                                                                                                                                                                            | `ride1-060`                                                                             |
| 17  | Hoist ride, t ≈ 120                          | The cliff's foot ends in a cut in mid-air with the sea and the boats under it                                                                                                                                                                                                                                                                                                                                                                                                                              | `ride1-120`                                                                             |
| 18  | Hoist ride, t ≈ 120 and 360                  | Clusters of bright white hollow squares on the cliff (barnacles that read as noise), and they pass twice: the cliff picture repeats                                                                                                                                                                                                                                                                                                                                                                        | `sheet-ride1-crops-white-rings-density`, `sheet-ride1-b-360-arrive`                     |
| 19  | Hoist ride, whole                            | The cliff is drawn in pixels about twice the size of the punt's and the hero's; at t ≈ 300 it is soft, mottled granite beside crisp sprites                                                                                                                                                                                                                                                                                                                                                                | `sheet-ride1-crops-white-rings-density`, `sheet-ride1-a-000-300`                        |
| 20  | Hoist ride, t ≈ 480–510                      | The Hill's ground comes down as a slab with a straight bottom edge and a straight left end, the crane on a floating stone base, the bay under it                                                                                                                                                                                                                                                                                                                                                           | `ride1-480-slab`, `crop-ride1-slab-edge`                                                |
| 21  | Lamp lift ride, t ≈ 120                      | Three bands with straight edges; two guide rails with rungs that read as ladders; a pure black band across the bottom of the screen                                                                                                                                                                                                                                                                                                                                                                        | `ride2-120-ladders-black-band`, `crop-ride2-ladders`                                    |
| 22  | Lamp lift ride, t ≈ 60–300                   | The lift goes down in front of the hill's wall, not in a shaft; from t ≈ 180 its two chains end at a ring with nothing above; the cave is near black, in pixels two to three times the game's; a flat pale-blue hole                                                                                                                                                                                                                                                                                       | `sheet-ride2-a-000-300`, `ride2-180`                                                    |
| 23  | Lamp lift ride, t ≈ 420                      | The grotto's water is in very coarse blocks and ends in a black bar with square notches; the Cove comes up under a straight line                                                                                                                                                                                                                                                                                                                                                                           | `ride2-420-coarse-water-seam`                                                           |
| 24  | Hill, arrival, world 4470–4530               | The hoist sets the hero down 8 px from the screen's left edge, in the bottom corner, behind the front-layer leaves                                                                                                                                                                                                                                                                                                                                                                                         | `z4-a-arrival-hero-under-leaves-cam4464`                                                |
| 25  | Hill, the whole zone                         | One round cobble repeats wall to wall in three or four rows: the cliff reads as a built wall, and the gully as a square box                                                                                                                                                                                                                                                                                                                                                                                | `crop-z4-cobble-repeat`, `z4-d-bridge-gully-cam4690`                                    |
| 26  | Hill, world ≈ 5424                           | The lighthouse stands on the play plane's ground line two and a half heroes tall, shorter than the palms beside it                                                                                                                                                                                                                                                                                                                                                                                         | `crop-z4-lighthouse-scale`, `z4-j`                                                      |
| 27  | Hill, world 5504–5584                        | A pale see-through rectangle with a straight top and left edge lies over the lamp lift's deck; the shaft's collar reads as snow                                                                                                                                                                                                                                                                                                                                                                            | `crop-z4-lamp-lift-pale-box`                                                            |
| 28  | Cove, arrival, world 5916–6110               | The hero is set down 20 px from the left edge among the lift's chains, its lantern and a draped figure; a pale see-through arc lies over the cliff behind the stern                                                                                                                                                                                                                                                                                                                                        | `z5-a-arrival-cove-cam5916`, `crop-z5-stern-landing`                                    |
| 29  | Cove, the ship                               | The hull is stacked rectangles in striped courses with upright ends: it reads as a brick platform, not a ship's side                                                                                                                                                                                                                                                                                                                                                                                       | `crop-z5-stern-landing`, `sheet-z5-crops-door-hull-stern`                               |
| 30  | Cove, the boss                               | Me Yutthka is the Rust Colossus stand-in; he walks in from the lift's landing behind the hero; his slam throws sand-coloured dust and his Spike Line raises brown rock spikes out of the deck and the quay                                                                                                                                                                                                                                                                                                 | `z5-c-boss-walks-in`, `z5-d-boss-slam-dust`, `z5-d-boss-spikes`                         |
| 31  | Cove, half health                            | Nothing changes at half health: no swell, no tilt, no light from the sea                                                                                                                                                                                                                                                                                                                                                                                                                                   | `z5-e-phase2-no-change`                                                                 |

Smaller: the lighthouse's beam is a flat wedge with crisp edges (`z2-g`, `z3-c`); the firefly tell
sits in a dark round disc (`sheet-z4-ambush-leanto-fireflies`); the "crate steps" on the pier
(world 3908–3940) are dark masonry with a plank cap (`crop-z3-deck-flat-rect`); the front lamp
posts on the village and pier (world ≈ 2000, 3770) hide the hero for a few steps.

## Fixes, zone by zone (every mark under 8)

### Sunset Beach

- **Composition 7.5.** 1) Row 5: lower the front boulder until its top is under the hero's knees
  (10 px over the road line at most) or move it to world 500, before the boat's bow. 2) Row 4. 3)
  The "palm grove" (world 610–860) is a hut and a boulder: stand two or three coconut palms on the
  play plane behind the fight, as the plan's beat 3 says (`z1-f-grove-cam644`). 4) Behind the hut
  the headland is one flat olive shape (`sheet-z1-ambush-hut`): two tones and a lit rim.
- **Visual effects 7.** 1) Row 3: a crab that reads, dark red-brown, 12–14 px, claws up in the
  twitch frame, moving 3 px or more; and the two glints at 2 px. 2) Row 2. 3) The plan's last beat
  is missing: from offset 1024 (world 1324) the first wave's edge lights blue, then the hero's own
  footprints; the hero's steps on the wet sand leave only pale dust now
  (`sheet-z1-crops-tidepool-wetsand`). 4) Long sun shafts between the palms of the grove.
- **Lighting 7.5.** 1) The kit's boulders (world 972–1052, 1240) are cold slate beside the warm
  tan painted boulders (`z1-g-gully-cam749`): tint them warm as the plan says, with an orange rim
  on their right side, where the sun is. 2) The painted boulders are lit from above and a little
  from the left (`sheet-z1-crops-boulder-door-sandfill`): a warm rim on their right edges ties them
  to the sun.
- **Colour grading 7.5.** 1) As lighting 1. 2) The sky is still full orange on the last screen and
  the village is blue one screen on: ramp the grade toward blue over the last screen (world
  1068–1452), so the join is not a jump.
- **Tile map and terrain 7.** 1) Row 6: dune and rock-step pieces of `-beach-slopes` at offsets
  288–304, 560–576, 640, 672 and 1008–1024, so the sand reads as sand. 2) Row 7: three fill
  variants (a shell band, a pebble cluster, a root) so no dot row runs on; tufts hang only under
  overhangs. 3) Row 8: a foam lip and a wet-sand slope where the sea meets the strand, a real end
  cap, real stepping rocks.

### Stilt Village

- **Composition 7.5.** 1) Row 9: the zone opens on the double exposure. Do not cross-fade a beach
  into a village: change the scene behind a near piece (the first stilt house or a leaning palm
  40–60 px wide at world ≈ 1500) or wipe one way, and remove the pale column. 2) The fish market
  (world 2560–2860) is 300 px of level deck with five small things (`z2-h`, `z2-i`): the raiders'
  gate of the plan, the hatch, one more height (a crate stack or an awning to stand on).
- **Visual effects 7.5.** 1) Row 1: with the bug, no village ambush is ever seen. 2) Row 2 (the
  traps are never kicked off, the sail never cut). 3) The glow is in the front water only
  (`sheet-z2-crops-glow-water-punt`): add the rings round the stilts and the ring under each punt
  as it dips.
- Tile map and terrain is at 8; rows 11 and 12 are small and should still be done, and the piles
  under the decks read as a wall of dark panels, not posts with open water between
  (`sheet-z2-crops-square`).

### Long Pier

- **Visual effects 7.5.** 1) Rows 2 and 3. 2) The far sea is one flat teal band
  (`z3-a`, `z3-b`): a silver moon path under the moon and a faint field of sparkle. 3) The plan's
  picture, boats on glowing wakes, is not in: at least one wake of light crossing the far sea
  before wave 2. 4) The beam: a soft-edged cone that fades along its length.
- **Tile map and terrain 7.5.** 1) Row 13. 2) Row 15: one rope from each ring up off the screen. 3) Crate art for the crate steps. Environment is at 8 only if row 14 is fixed: sit the islets on
  the horizon with a waterline, or take them out.

### Lighthouse Hill

- **Composition 7.5.** 1) Row 24: set the hero down 60–80 px into the screen and move the front
  leaves to the bottom right, or under the punt's line. 2) Row 26: either draw the lighthouse two
  and a half times as big on the near layer with its foot behind the yard's wall, or show only its
  lower third at the yard (door, first windows) with the lamp room above the screen's top and the
  beam coming down from there.
- **Tile map and terrain 7.** 1) Row 25: three or four fill pieces (large granite blocks, earth
  with roots, a ledge course, a mossy seam), no piece more than three times in a row, a dark
  footing. 2) The gully (world 4816–4928) is a square pit with the bay showing through its back
  (`z4-d`): rock sides of `-hill-face`, the thin waterfall and its pool from the plan. 3) The
  camp's fire (world ≈ 4935) throws no light: an amber pool of 30–40 px.

### The Cove

- **Composition 7.** 1) The fight is on 144 px of deck and the boss is 80 px wide
  (`z5-d-boss-slam-dust`): 208 px or more of main deck. 2) Row 28: clear the left 200 px, set the
  hero down further in. 3) The boss should wait on the deck, not walk in behind the hero.
- **Visual effects 6.5.** 1) Row 31: at half health the swell comes (the cove's blue lift from
  below), the hull's glow pulses, the hatch and the tarped cargo let raiders out. 2) No glow shows
  at the hull's waterline (`z5-a`, `sheet-z5-crops-door-hull-stern`): the `streak` sprites do not
  read; bigger and brighter, and a ring where he lands. 3) Row 30: water and blue-white light for
  his slam and his line, not sand and rock.
- **Lighting 7.5.** A cool rim from the moon on the masts and rail; blue light from below on the
  hull and the fighters while the swell passes.
- **Colour grading 7.** Row 30: until his own frames are in, a cool tint on the stand-in and the
  pale-blue palette for his effects.
- **Tile map and terrain 6.5.** The flattest screen of the mission: a level deck between two 8 px
  rises. 1) A hatch well (−8) in the main deck, a stern castle at +32 that can be stood on, the
  spar and the pallet kept. 2) Row 29: a planked hull with a wale, a curved bow and stern. 3)
  Small things on the deck: coiled rope, a bucket, a lantern, wet patches that glow.
- **Environment 8** holds, but the plan's sea cave is not there: the ship lies in an open bay.

### Hoist ride

- **Tiles and edges 5.5.** Rows 16–20. 1) Bring the cliff in from the right behind a feathered,
  ragged edge. 2) Its foot stands in the surf. 3) Re-export `kr-shaft-cliff` on the game's 1 px
  grid; one pass, or two different pictures. 4) The white squares out, or small grey-white clusters. 5) The Hill's ground must not come down as a slab: hide its edge behind the cliff's rim and
  `kr-hoist-head`, with rock under it.
- **Visual effects 6.** Nothing happens in 540 ticks. From the plan, at least: bats out of a
  crack, one wave that hits the cliff's foot and lights the punt blue from below, vines that sway.
- **Environment 7, composition 7.** The bay with its boats and the two glowing bays at the top are
  good; the hero stands on the punt's very tip; rows 16, 17 and 20 break the picture three times.

### Lamp lift ride

- **Tiles and edges 5.** Rows 21–23. 1) Rails without rungs. 2) No black band, no straight seam
  between the wall, the masonry, the cave, the grotto and the Cove. 3) Re-export `kr-shaft-rock`
  and `kr-shaft-grotto` on the 1 px grid. 4) The lift inside a shaft's dark mouth from the first
  tick, its chains running up off the screen.
- **Visual effects 6, lighting 6.5.** No niche lights up, no beam pulses, no bats, no jam. The
  cave is near black against the plan's "never black": lift its darks, light each niche warm as it
  passes, blue ripples on the grotto's roof.
- **Environment 6.5, composition 6.5.** The cave mouth shows a flat pale blue, not the cove's
  night sky and the moored ship.

## Top fixes, most worth first

1. The stale wave index (row 1): one line, and it gives back two zones' ambushes.
2. Both rides: edges, slabs, the black band, the rungs, the pixel size (rows 16–23).
3. The two zone joins (rows 9, 10).
4. The leap from behind the cover, the cover's shake and loose part, a crab that reads (rows 2, 3).
5. The Cove: a wider deck with height, the second phase, the glow, the boss's effects (rows 28–31).
6. Tile fill: beach boxes and dots, hill cobble, pier rectangles (rows 6–8, 13, 25).
7. The lighthouse's size, the two arrivals in the corner, the front boulder (rows 5, 24, 26, 28).
8. Floating things: the sand block, the hanging decks, the pallets, the islets (rows 4, 11, 14, 15).

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. Reset `stage.waveIndex` to −1 when a zone is left and when a ride arrives (or let a hider's
   wave count as come only once the zone is entered); a test that the covers at world 1902 and 2222
   still hold their raiders when the hero reaches 1862.
2. The leap: for its first 8 ticks draw the raider behind his cover, clipped by it, rising from
   its top; shake the cover 1 px while he gathers himself; fly the cover's loose part.
3. Zone joins at camera 1300–1460 and 2904–3140: no cross-fade of two scenes; cut behind a near
   piece or wipe one way; no pale column.
4. Beach spec: the platform at offset 400 bare (the hut's roof is the perch); slope pieces at
   offsets 288–304, 560–576, 640, 672, 1008–1024; an end cap and rock pieces at world 1452–1560.
5. Pier: draw the missing deck pieces at world ≈ 3314, 3450, 3780, 3890, 4040.
6. Both rides: set the hero down 60–80 px into the screen (`toScreenX` 8 on the Hill, the Cove's
   landing); no slab of the next zone with a straight edge (ride 1 t 480–510, ride 2 t 420); no
   black band (ride 2 t 120); the lamp lift inside a shaft, chains up off the screen.
7. Ride events: bats and the wave's blue flare on the hoist; niches lighting, the beam's pulse and
   a jam on the lamp lift.
8. Cove geometry: main deck 208 px or more, a hatch well at −8, a stern castle at +32; the boss
   waits on the deck; at half health the swell, the hull's pulse and the raiders from hatch and
   cargo; his slam and line in water and blue-white light.
9. Beach: the first glow from world 1324 (the wave's edge, then footprints) and the grade ramping
   to blue over world 1068–1452.
10. Hill: the waterfall and pool in the gully (world 4816–4928); the beam as a soft cone.

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. Crab tell redrawn to read on thatch, net and sacks; the firefly tell without its dark disc.
2. Beach: front boulder lowered or moved (world 540–600); palms and sun shafts in the grove
   (world 610–860); two tones on the headland behind the hut; kit boulders tinted warm with a right
   rim (world 972–1052, 1240); three sand fill variants, no tuft on the open face (world ≈ 150);
   foam lip on the sea strip (world 1310+).
3. Village: ropes or stilts for the hanging decks (world ≈ 1975–2050); the front bollard raised
   or removed (world ≈ 2200); open bays between the piles; the market's gate, hatch and more
   dressing (world 2560–2860); glow rings round the stilts and under the punts.
4. Pier: islets on the horizon or out; a moon path and sparkle on the far sea; a rope over each
   pallet (world 3364, 3578, 3644); crate art for the crate steps (world 3908–3940); a wake of
   light on the far sea.
5. Hoist ride art: `kr-shaft-cliff` on the 1 px grid with a feathered left edge and a surf foot;
   the white squares out; a second cliff picture so nothing passes twice.
6. Lamp lift ride art: rails without rungs; `kr-shaft-rock` and `kr-shaft-grotto` on the 1 px
   grid and lighter; warm halos for the niches; `kr-sky-cove` and the ship through the cave's mouth;
   the pale box off the lift's deck, its ready light a soft round sprite (world 5504–5584).
7. Hill: three or four fill pieces and a footing; rock sides for the gully; front leaves moved
   off the arrival (world 4464–4530); the lighthouse big (near layer) or cut by the screen's top
   (world ≈ 5424); an amber pool at the camp fire (world ≈ 4935).
8. Cove: a planked hull with curved ends; the see-through arc out; the left 200 px cleared; hull
   streaks that read and a blue uplight; a moon rim on masts and rail; a cool tint on the stand-in;
   deck dressing.

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand.
- The drop ambushes from the palm crown and the roofs were seen only in passing; seven of the
  twelve hiding covers were not seen leaping.
- To see the Village's, the Pier's and the Hill's covers as they are meant, `stage.waveIndex` was
  set to −1 by hand in the browser after each zone was left (row 1); the Village's fish traps were
  watched on a second start with the hero placed at the Village's first deck.
- The way out after the boss (the end door opening) and two-player play.
- Known stand-in, scored as seen: the boss's sprite.
