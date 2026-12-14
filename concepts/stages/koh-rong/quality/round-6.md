# Koh Rong (mission 19): quality review, round 6

Reviewer: a fresh Fable reviewer who did not build the stage and did not write rounds 1 to 5. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18, in browser tabs of the reviewer's own (the first was
closed from outside near the end, which lost seven unsaved beach shots; they were taken again in a
second tab, closed by the reviewer at the end).

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` and the
game's own `tick` (the hero walked with held keys and jumps from the entry door to the Cove; raiders
knocked out with the game's own `knockOut` one to two seconds after they came), and every frame was
drawn by the game's own `renderFrame` onto a canvas of the reviewer's at the game's full size (768
by 432) and saved from it, so no frame is stale. All five zones were walked end to end, both joins
were walked, both rides were kept every 20 ticks from the first tick to the arrival (the lamp
lift's shaft again every 10 and its arrival every 5), all thirteen hiding covers were recorded from
tell to leap, and the boss was seen on the ride, at the start, in his spike line, in his slam, at
half health, through the swell and after he falls. A second and a third start of the mission gave
the lean-to's ambush, the hero in the gully and in the sea arch, the hero at the end door, the
beach's lock wave and clean pans of the beach. Nothing in the game's code or art was changed.
Earlier scores were not carried over.

Shots are in `round-6/` (122 files; the names below are in that folder). `z1…z5-cam<cameraX>-…` are
whole frames (the first join is `z2-cam1285` to `z2-cam1650`, the second `z3-cam2700` to
`z3-cam3097`), `z…-clean-cam…` whole frames with the camera set by hand and no fighter in them,
`amb-z<zone>-x<world x>` a cover from tell to leap (twelve cells, left to right, top to bottom),
`ride1-t…` and `ride2-t…` four frames of a ride on one picture (the numbers are the ride's ticks),
`crop-*` close crops at two to six times. World x is the game's own; a zone's offset is world x
less its left wall (Beach 300, Village 1752, Pier 3204, Hill 4464, Cove 5916). Screen positions are
in the game's pixels (384 by 216).

**Result: FAIL, by one mark. The lamp lift ride's tiles and edges are at 7.5: the lift sinks past
the deck the Anchor Chief stands on, and then the same deck comes up from below with him on it.
Every other mark is 8 or more. All five zones and the hoist ride pass.**

## Final scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8           | 8           | 8              | 8        | 8.5            | 8                    |
| Stilt Village   | 9           | 8           | 8              | 8.5      | 8              | 8.5                  |
| Long Pier       | 8           | 8           | 8              | 8        | 8              | 8.5                  |
| Lighthouse Hill | 8.5         | 8           | 8              | 8        | 8.5            | 8                    |
| The Cove        | 8.5         | 8           | 8              | 8        | 8              | 8                    |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 8.5         | 8           | 8              | 8        | 8              | 8               |
| Lamp lift ride | 8           | 8           | 8              | 8        | 8              | 7.5             |

## The three marks round 5 failed, looked at again

- **Beach, environment (the headland): 8, mended.** The headland and its lighthouse are on the
  game's pixel, and opaque: at camera 1137 the far island and its boat lie on the sea beside it,
  not inside it (`crop-z1-headland-clean-cam1068`, `crop-z1-headland-clean-cam1137`,
  `z1-fight-lock-cam1068`). Two small things are left, rows 1 and 2 below.
- **Hoist ride, edges (the cliff's seaward face): 8, mended.** The face is boulders that bulge,
  with ferns and a pine, no slab and no square corner (`crop-ride1-t200-cliff-edge`,
  `ride1-t160-t220`, `ride1-t240-t300`).
- **Lamp lift ride, edges: 7.5, half mended.** The shaft is mended: niches at uneven heights and
  on both sides, no lattice and no mirrored panel, the counterweight passes up beside the lift,
  bats cross at t ≈ 180–220, the grotto's side bands are masonry (`ride2-shaft-every10-t090-240`,
  `crop-ride2-t180-shaft`, `ride2-t320-t380`). The two Chiefs are never on the screen together
  now. But the arrival is still wrong, row 9 below.

## What is good and should not be touched

- The beach's dusk: the sky, the palms, the hut, the hauled-up boat, the giant boulders, the dune,
  the tidepool gully, the two slabs, and the small dressing (fish rack, tuft, crate, shells, spirit
  house, driftwood) (`z1-cam0000-open`, `z1-cam0452-x0631`, `z1-cam0753-x0931`,
  `crop-z1-dressing-cam0000`, `crop-z1-slabs-cam1054`).
- The first join: the casuarina hides the change of sky, the strand slopes into the night sea, and
  the hero's first footprint lights (`z2-cam1285-x1448`, `crop-z1-sand-end-cam1285`).
- The whole village, still the best zone: far stilt houses, hanging decks on their spar, punts, the
  roof walk over the low landing, lamp halos, the sail and the jars, the market, the lit headland
  and its beam (`z2-cam1650-x1829`, `z2-cam1780-x1957`, `z2-cam2172-x2351`, `z2-fight-w4-cam2520`).
- The pier: the moon and its glitter on the sea, the iron frame, the boat in the broken span, the
  pallets on their beam, the lamps, the barrel stack, the hoist punt in its slings
  (`z3-cam3361-x3540`, `z3-cam3492-x3668`, `z3-cam3755-x3935`, `ride1-wait-t40`).
- The hoist ride: the pier sinking away, the bay of lit boats, the surf's flare under the punt,
  the ferns and the pine on the rock, the cleft with the moon in it, the crane's winch and the
  hill's first screen coming down (`ride1-t0-t60`, `ride1-t80-t140`, `ride1-t320-t380`,
  `ride1-t480-t520`).
- The hill: the stair and the fig boulder, the bridge with the store and the waterfall under it,
  the camp and its fire, the sea arch, the lighthouse yard (`z4-cam4464-x4536`,
  `z4-gully-hero-below-cam4713`, `crop-z4-campfire-clean-cam4900`,
  `z4-sea-arch-hero-inside-cam5123`, `z4-fight-w4-cam5232`).
- The lamp lift's start and its grotto: the yard rising away, the shaft's ragged lip with its
  drips, the blue rock (`ride2-t0-t60`, `ride2-t240-t300`).
- The Cove's picture: masts and furled sails, the cliff and its palms, the moon, the storehouse on
  the quay, the glowing waterline, the row of water spouts (`z5-all-clear-summary`,
  `z5-phase2-spouts`, `z5-swell-6x18t`).
- The ambushes. All thirteen read: a tell, a rise over the cover, a high leap against the sky, and
  a loose part from most.

## Doors, ladders, terrain

- Entry door (Bokor's door at dusk): flat on the sand, its steps down to the road's line
  (`crop-z1-entry-door-cam0000`): pass.
- End door (the keeper's storehouse): on the quay, its steps down to the quay's line, nothing
  under them; the hero stands at their foot on that line (`crop-z5-end-door-quay`,
  `z5-hero-on-end-door-steps`, `z5-hero-at-end-door`): pass.
- No ladder stands anywhere: plank stairs with rails, a bridge with a rail, shaft rails with no
  rungs: pass. The nearest thing to one is the steep flight on the first stilt house (camera 1409,
  screen x ≈ 258–282, `z2-cam1409-x1630`); it has a rail and a landing and reads as a stair.
- Terrain: no zone is flat. Beach: sand, a dune, a plateau, a gully, boulders at two heights, a
  shelf and two slabs. Village: boardwalks at two heights, hanging decks, punts, a stair, a roof
  walk. Pier: two deck heights, stairs, a boat, pallets, crate steps. Hill: a rock stair of six
  treads, a shelf, a bridge over a gully, two steps, a slab over the sea arch, the yard (it climbs
  64, not the plan's 112, and its middle terrace runs 224 flat). Cove: stern castle, main deck with
  a hatch, a spar, a pallet, the quay.
- Light: nothing is lit from the wrong side of its own screen. The sun is on the right of the
  beach; the moon is on the left of the pier, the hoist and the hill, and the rock, the tower and
  the headland are lit from that side; in the Cove it is on the right, and so is the light.

## Hiding covers, tell to leap

| Cover (world x)      | Tell                                 | Rise and leap | Loose part | Shot           |
| -------------------- | ------------------------------------ | ------------- | ---------- | -------------- |
| Boat (500)           | crab on the nets, small              | clean         | fish traps | `amb-z1-x0500` |
| Hut (730)            | crab on the ridge                    | clean         | mat        | `amb-z1-x0730` |
| Boulder (1240)       | crab on the top, small and dark      | clean         | none       | `amb-z1-x1240` |
| Fish traps (1902)    | gull, flies off as he stirs          | clean         | traps      | `amb-z2-x1902` |
| Sail (2112)          | gull                                 | clean         | sail panel | `amb-z2-x2112` |
| Jars (2222)          | gull                                 | clean         | none       | `amb-z2-x2222` |
| Tarped crates (3444) | pale crab, in the air beside the top | clean         | tarp       | `amb-z3-x3444` |
| Barrels (3844)       | pale crab on the stack               | clean         | barrel     | `amb-z3-x3844` |
| Net shed (4004)      | pale crab on the roof                | clean         | none       | `amb-z3-x4004` |
| Fig boulder (4764)   | fireflies                            | clean         | none       | `amb-z4-x4764` |
| Lean-to (4984)       | fireflies                            | clean         | tarp       | `amb-z4-x4984` |
| Banana clump (5104)  | fireflies                            | clean         | none       | `amb-z4-x5104` |
| Casks (5364)         | fireflies                            | clean         | tarp       | `amb-z4-x5364` |

The lean-to's raider was put there by holding the game's chance at its first choice in the
reviewer's tab; the first play chose the banana clump twice. In no sheet does the hero walk behind
a cover that still hides a raider, and no fighter is hidden or hard to read anywhere: the hero's
green rim holds on the night decks, and the leaps are black against the sky.

## Cut off, floating or broken (every one found)

| #   | Where                                                                                   | What                                                                                                                                                                                                                                                                                                                                                                                                         | Shot                                                                       |
| --- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------- |
| 1   | Beach, the headland's foot, cameras 1054–1068, screen (275–375, 162–184)                | A darker olive band lies over its foot and starts on one ruled line at screen y ≈ 162–168, about 100 px long (world ≈ 1335–1430)                                                                                                                                                                                                                                                                             | `crop-z1-headland-foot-cam1054`, `crop-z1-headland-clean-cam1068`          |
| 2   | Beach, beside the headland, world ≈ 1427                                                | A pale upright line one pixel wide, about 35 px tall (camera 1068 screen x ≈ 359, y 120–155; camera 1137 screen x ≈ 290). It reads as a pole standing on nothing                                                                                                                                                                                                                                             | `crop-z1-headland-clean-cam1068`, `crop-z1-headland-clean-cam1137`         |
| 3   | Beach, the tall conifer of the third screen (cameras 603–1137) and the join's casuarina | Their needles are painted soft, a smear beside the crisp palms, boulders and fighters                                                                                                                                                                                                                                                                                                                        | `crop-z1-conifer-headland-cam0904`, `z1-clean-cam1137`, `z2-cam1285-x1448` |
| 4   | Second join, camera 2700, screen x ≈ 300, y 108–160                                     | The pier's pale far band starts on an upright edge behind the stair tower                                                                                                                                                                                                                                                                                                                                    | `crop-z3-join-pale-box-cam2700`, `z3-cam2700-x2910`                        |
| 5   | Pier, far layer, cameras 2832–3780, and the hoist ride t 60–300                         | The pale far ships are in blocks about three times the game's pixel. The dark near boats beside them are on the game's pixel                                                                                                                                                                                                                                                                                 | `crop-z3-far-ships-cam3097`, `crop-ride1-bay-boats-t180`                   |
| 6   | Pier, the tarped crates' tell, world ≈ 3460                                             | The pale crab hangs in the air off the tarp's right corner, over the lower crate                                                                                                                                                                                                                                                                                                                             | `crop-z3-tell-crab-x3444`, `amb-z3-x3444`                                  |
| 7   | Hoist ride, t ≈ 300–340, screen x ≈ 250, y 112–152                                      | The bay's haze band ends on an upright edge 10 px short of the cliff                                                                                                                                                                                                                                                                                                                                         | `crop-ride1-t320-pale-box`, `ride1-t320-t380`                              |
| 8   | Hoist ride, t 80–260                                                                    | The boats of the bay stand still for 180 ticks while the cliff scrolls past; only the horizon sinks, about 5 px                                                                                                                                                                                                                                                                                              | `ride1-t80-t140`, `ride1-t160-t220`, `ride1-t240-t300`                     |
| 9   | Lamp lift ride, t ≈ 372–432                                                             | The grotto shows the ship's deck in the cave's mouth with the Chief on it. The lift does not stop at it: it sinks past, the Chief slides up and off the top of the screen (t 397–412), and 15 ticks later the same deck comes up from below with him on it again (t 427). From t 402 to t 427 the grotto's bright water lies above the Cove's deck. The plan has the lift stop level with the ship's landing | `ride2-arrival-every5-t372-447`, `ride2-t320-t380`, `ride2-t400-t460`      |
| 10  | Hill, the lamp lift's lantern, world ≈ 5545                                             | It burns from the start of the mission, so nothing but the gold arrow says the lift is ready                                                                                                                                                                                                                                                                                                                 | `z4-clean-cam5232`, `ride2-wait-t40`                                       |
| 11  | Cove, the main deck's face, screen (115–228, 168–192), world ≈ 6031–6144                | A darker panel with ruled upright sides lies on the planks                                                                                                                                                                                                                                                                                                                                                   | `crop-z5-deck-hull-waterline`, `z5-all-clear-summary`                      |
| 12  | Cove, the waterline, screen y ≈ 189–195                                                 | The white bursts of light are one sprite set down at even steps along the hull                                                                                                                                                                                                                                                                                                                               | `crop-z5-deck-hull-waterline`, `ride2-t480-t500`                           |
| 13  | Cove, the left mast, screen x ≈ 150–160                                                 | A pale line still runs down both its sides; the moon is on the right                                                                                                                                                                                                                                                                                                                                         | `crop-z5-rig-masts`                                                        |

Smaller: the hoist punt's hull is cut by the bottom edge where it rests at the crane, and the hero
stands at the very foot of the Hill's first screen (`ride1-arrive-t30`); the slam's spray is thin
beside so big a body (`z5-boss-slam`); the lamp halos of the village are flat discs
(`crop-z2-first-deck-dressing-cam1650`); the stand-in boss is in pixels twice the game's and brown
on a teal stage (known stand-in, not scored; it is now the thing in the Cove the eye goes to first,
`z5-boss-start`).

## Fixes, zone by zone (every mark under 8)

### Lamp lift ride

- **Tiles and edges 7.5.** Row 9. For a second the biggest and warmest thing on the screen goes
  out at the top and comes back in the middle: the mission's last reveal reads as two ships.
  1. Make it one deck. Either end the ride with the lift level with the deck the grotto shows, and
     bring the Cove in over it in place (no second rise), or take the deck and the Chief out of
     the grotto's picture, so the cave's mouth shows only the lit water and the ship's mast tops
     at its bottom edge, and the ship is first seen as the Cove rises (t ≈ 372–432;
     `ride2-arrival-every5-t372-447`).
  2. With either, set the waiting Chief down only once the Cove's picture holds his deck (he is
     now first drawn at t ≈ 320, a screen above where he fights; `ride2-t320-t380`).
  3. Keep the grotto's water from showing above the Cove's deck: wipe it out with the rising lip
     (t ≈ 402–427, screen y ≈ 110–150; `ride2-arrival-every5-t372-447`, cells t407 to t422).

Rows 1 to 8 and 10 to 13 cost no mark, and are the next things the eye finds.

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. Lamp lift arrival: the lift stops at the deck it shows, or the ship and the Chief are first
   drawn as the Cove rises; one deck, one Chief, no pass (t ≈ 372–432, row 9, with the designer).
2. Lamp lift: the waiting Chief is set down when the Cove's picture is in, not at t ≈ 320 (row 9).
3. Small, hoist: the bay's boats keep sinking 10–20 px from t 80 to t 260 (row 8).
4. Small, hill: the lift's lantern lights when the yard is cleared (world ≈ 5545, row 10).
5. Small, cove: the darker panel on the main deck's face, if it is drawn in code (screen 115–228,
   168–192, row 11).

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. `shaft-grotto`: no deck and no ship's body in the cave's mouth unless the lift stops at it
   (row 9, with the coder).
2. `beach-mid`: the band on the headland's foot without its ruled top (cameras 1054–1068, screen
   275–375, 162–168, row 1); the pale upright line out (world ≈ 1427, row 2).
3. Beach: the conifer and the casuarina on the game's pixel, as crisp as the palms (cameras
   603–1137 and 1285–1529, row 3).
4. `pier-far`: the far ships on a finer pixel (cameras 2832–3780, hoist t 60–300, row 5); its left
   end faded out behind the stair tower (camera 2700, screen x ≈ 300, row 4); its right end run
   under the cliff on the hoist (t ≈ 300–340, screen x ≈ 250, row 7).
5. Pier life: the crates' crab set on the tarp's top (world ≈ 3444, about 14 px left of where it
   is, row 6).
6. Cove: the waterline's bursts in two or three shapes at uneven steps (row 12); the moon's rim
   on the left mast's right side only (row 13); the panel on the deck's face, if it is a light
   sprite (row 11).

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the
  covers' shake, the lift's jolt, the sea's drift and the swell's timing were not judged in motion.
- Long fights: raiders were knocked out one to two seconds after they came.
- The way out through the end door: mission 19 is the last in this build, so the run ends on ALL
  CLEAR where the hero stands (`z5-all-clear-summary`); the hero at the door was set there by hand.
- The punts' bob under the hero, a fall into the sea, the boat raid on the Pier (its waves hide in
  this build), the slam in phase two, and two-player play.
- Set by hand: half health and the fall on the boss; the hero in the gully, the sea arch and at
  the end door; the second and third starts jumped to the Hill and ran the beach fast; the game's
  own frame loop was held still in the reviewer's tab so that only hand ticks ran.
- Known stand-ins, noted and not scored against: the boss's sprite and the announcer's clips.
