# Koh Rong (mission 19): quality review, round 5

Reviewer: a fresh Fable reviewer who did not build the stage and did not write rounds 1 to 4. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18, in browser tabs of the reviewer's own (the last one
closed at the end; two earlier ones were closed from outside mid-run and their work was redone).

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` (the game's
own `tick`; the hero walked with held keys and jumps from the entry door to the Cove; raiders
knocked out with the game's own `knockOut` about a second after they came), and every frame was
drawn by the game's own `renderFrame` onto a canvas of the reviewer's at the game's full size
(768 by 432) and saved from it, so no frame is stale. All five zones were walked end to end, both
joins were walked, both rides were kept every 20 ticks from the first tick to the arrival, twelve
of the thirteen hiding covers were recorded from tell to leap, and the boss was seen on the ride,
at the start, in both attacks, at half health, through six frames of the swell and after he
falls. Close crops were then taken from a fresh start of the mission with no raiders on screen.
Nothing in the game's code or art was changed. Earlier scores were not carried over.

Shots are in `round-5/` (117 files; the names below are in that folder). `z1…z5-cam<cameraX>-…` are
whole frames (the first join is `z2-cam1137` to `z2-cam1620`, the second `z3-cam2641` to
`z3-cam3122`), `amb-z<zone>-x<world x>` a cover from tell to leap (eleven cells, left to right, top
to bottom), `ride1-t…` and `ride2-t…` four frames of a ride on one picture (the numbers are the
ride's ticks), `crop-*` close crops at two to five times. World x is the game's own; a zone's
offset is world x less its left wall (Beach 300, Village 1752, Pier 3204, Hill 4464, Cove 5916).
Screen positions are in the game's pixels (384 by 216).

**Result: not passed. Three marks are under 8, each at 7.5: Sunset Beach's environment, and the
tiles and edges of both rides. Every other mark is 8 or more. The Stilt Village, the Long Pier,
Lighthouse Hill and the Cove pass.**

## Final scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 7.5         | 8           | 8              | 8        | 8.5            | 8                    |
| Stilt Village   | 9           | 8           | 8              | 8.5      | 8              | 8                    |
| Long Pier       | 8.5         | 8           | 8              | 8        | 8              | 8.5                  |
| Lighthouse Hill | 8.5         | 8.5         | 8              | 8        | 8.5            | 8                    |
| The Cove        | 8           | 8           | 8              | 8        | 8              | 8                    |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 8.5         | 8           | 8              | 8        | 8              | 7.5             |
| Lamp lift ride | 8           | 8           | 8              | 8        | 8              | 7.5             |

## What round 4 asked for and is now mended

- Beach: the first screen's boulders are lit warm on the right (`crop-z1-boulders-light-cam0000`);
  the dune is one slope, no blocks (`crop-z1-dune-cam0392`); the tidepool gully has an opaque back
  with a ragged top and rock rims (`crop-z1-gully-tidepool-cam0771`); the sand runs down into the
  sea on a slope and the sea no longer laps over its face (`crop-z1-sand-end-cam1285`).
- Village: the dusk sea and the night sea fade into each other, no seam and no pale box
  (`z2-cam1257-x1437`, `z2-cam1377-x1552`, `z2-cam1499-x1677`); the lighthouse beam tapers and
  fades (`z2-cam1804-x1980`, `z2-cam2186-x2365`).
- Pier: no boxed lamp pool on the deck (`z3-cam3594-x3772`, `crop-z3-deck-dressing-cam3594`).
- Hill: no clump floating under the score box (`crop-z4-top-clump-cam5037`).
- Lamp lift: the lantern's halo stays on from the wait to the landing (`ride2-wait-t40`,
  `ride2-t080-140`, `ride2-t320-380`); the cyan glows go by with the grotto's rock
  (`ride2-t240-300`); the Cove comes in behind a ragged lip of rock, no ruled line and no checker
  (`ride2-arrival-t380-400-410-420`, `ride2-arrival-t430-440-450-470`).
- Cove: no royal-blue strip on the sky at half health (`z5-half-health-t010-180`); no second pale
  disc under the timer (`crop-z5-rig-masts`); the waterline's lit crest rises and falls and a
  blue light lies on the hull in phase two (`z5-swell-6x18t`, `z5-phase2-full`); the slam throws
  spray, not rock (`crop-z5-slam-spray-t40`); the stomped line comes up as three water spouts
  (`z5-half-health-t010-180`, third frame).

## What is good and should not be touched

- The beach's dusk: the sky, the palms, the hut, the hauled-up boat, the giant boulders, the two
  slabs with their warm right rims, and the small dressing (fish rack, tuft, crate, shells, spirit
  house, driftwood) (`z1-cam0000-open`, `z1-cam0383-x0563`, `crop-z1-dressing-cam0000`,
  `crop-z1-slabs-cam1068`).
- The first join: the casuarina hides the change of sky and the strand runs down into the night
  sea (`z2-cam1257-x1437`).
- The whole village, still the best zone: far stilt houses, hanging decks, punts, the roof walk
  over the low landing, lamp halos, the sail and the jars, the market, the lit headland behind
  (`z2-cam1620-x1799`, `z2-cam1994-x2158`, `z2-cam2186-x2365`, `z2-fight-lock-cam2520`).
- The pier: the moon, the iron frame, the boat in the broken span, the lamps, the barrel stack, the
  hoist punt in its slings (`z3-cam3404-x3583`, `z3-cam3594-x3772`, `ride1-wait-t40`).
- The hoist ride's pictures: the pier sinking away, the bay of lit boats, the surf's flare, the
  ferns and the pine on the rock, the moon in the slit, the crane's winch and the hill's first
  screen coming down (`ride1-t000-060`, `ride1-t080-140`, `ride1-t320-380`, `ride1-t480-520`).
- The hill: the stair and the fig boulder, the bridge with the store and the waterfall under it,
  the camp, the long wall, the sea arch, the lighthouse yard (`z4-cam4555-x4728`,
  `z4-gully-hero-below-cam4690`, `z4-sea-arch-hero-inside-cam5128`, `z4-fight-yard-cam5232`).
- The lamp lift's start and end: the yard rising away, the shaft's ragged lip with its drips, the
  grotto with the Chief waiting in its mouth (`ride2-t000-060`, `ride2-t240-300`,
  `ride2-t320-380`).
- The Cove's picture: masts and furled sails, the cliff and its palms, the moon, the storehouse on
  the quay, the glowing waterline (`z5-before-half`, `z5-fall-t010-420`).
- The ambushes. Every one recorded reads: a tell, a rise over the cover, a high leap against the
  sky, and a loose part from most.

## Doors, ladders, terrain

- Entry door (Bokor's door at dusk): flat on the sand, its steps down to the road's line
  (`crop-z1-entry-door-cam0000`): pass.
- End door (the keeper's storehouse): on the quay, its steps down to the quay's line, nothing
  under them (`crop-z5-end-door-quay`, `z5-before-half`): pass. The hero standing at it was not
  shot this round.
- No ladder stands anywhere and nothing reads as one: plank stairs with rails, a bridge with a
  rail, shaft rails with no rungs: pass.
- Terrain: no zone is flat. Beach: sand, a dune, a plateau, a gully, boulders at two heights, a
  shelf and two slabs. Village: boardwalks at two heights, hanging decks, punts, a stair, a roof
  walk. Pier: two deck heights, stairs, a boat, pallets, crate steps. Hill: a rock stair, a shelf,
  a bridge over a gully, a long stair, a slab over the sea arch, the yard. Cove: stern castle,
  main deck with a hatch, a spar, a pallet, the quay.

## Hiding covers, tell to leap

| Cover (world x)      | Tell                        | Rise and leap | Loose part | Shot           |
| -------------------- | --------------------------- | ------------- | ---------- | -------------- |
| Boat (500)           | crab on the nets, small     | clean         | fish traps | `amb-z1-x0500` |
| Hut (730)            | crab on the ridge           | clean         | mat        | `amb-z1-x0730` |
| Boulder (1240)       | lost among wave 2's fight   | clean         | none seen  | `amb-z1-x1240` |
| Fish traps (1902)    | gull, flies off as he stirs | clean         | traps      | `amb-z2-x1902` |
| Sail (2112)          | gull                        | clean         | sail panel | `amb-z2-x2112` |
| Jars (2222)          | gull                        | clean         | none seen  | `amb-z2-x2222` |
| Tarped crates (3444) | pale crab                   | clean         | tarp       | `amb-z3-x3444` |
| Barrels (3844)       | pale crab, reads            | clean         | barrel     | `amb-z3-x3844` |
| Net shed (4004)      | pale crab on the roof       | clean         | none       | `amb-z3-x4004` |
| Fig boulder (4764)   | fireflies                   | clean         | none       | `amb-z4-x4764` |
| Banana clump (5104)  | fireflies                   | clean         | none seen  | `amb-z4-x5104` |
| Casks (5364)         | fireflies                   | clean         | tarp       | `amb-z4-x5364` |

The lean-to (4984) held no raider this play (its wave chose the banana clump). In no sheet does
the hero walk behind a cover that still hides a raider.

## Cut off, floating or broken (every one found)

| #   | Where                                                            | What                                                                                                                                                                                                                                                                                                                                                                               | Shot                                                                                |
| --- | ---------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| 1   | Beach, mid layer, cameras ≈ 520–1290 (screens 2 and 3)           | The headland with the lighthouse is drawn in blocks about three times the game's pixel, beside a pine, boulders and fighters on the game's pixel. It is the middle of the lock wave's screen                                                                                                                                                                                       | `crop-z1-headland-cam1068`, `z1-fight-lock-cam1068`, `z1-cam0904-x1079`             |
| 2   | Beach, the same headland, camera 1137, screen (227–290, 102–170) | It is see-through: the far island, with a small boat on it, shows inside its foot at screen (227–257, 127–160); a ruled line runs across at screen y ≈ 146 and a pale ruled upright line stands at screen x ≈ 290, y 102–170. On the first two screens the sea's horizon shows through its haze                                                                                    | `crop-z1-headland-foot-cam1137`, `z2-cam1137-x1323`, `z1-cam0383-x0563`             |
| 3   | Beach, first screen, near layer, screen (278–322, 166–175)       | A straight line crosses the left boulder of the group; it is darker below the line                                                                                                                                                                                                                                                                                                 | `crop-z1-boulders-light-cam0000`                                                    |
| 4   | Beach, world ≈ 620                                               | The dune's slope piece is a browner sand than the plateau and ends on an upright line 13 px tall                                                                                                                                                                                                                                                                                   | `crop-z1-dune-cam0392`                                                              |
| 5   | Beach, world ≈ 944                                               | A pale upright bar of sand, 5 px wide and 30 px tall, stands between the gully's back and the boulder                                                                                                                                                                                                                                                                              | `crop-z1-gully-tidepool-cam0771`                                                    |
| 6   | Beach, world ≈ 1500–1530                                         | The strand's banded sand meets the plain slope piece on an upright line; the casuarina's ground strip floats 3–4 px over the sand and runs out past its end                                                                                                                                                                                                                        | `crop-z1-sand-end-cam1285`                                                          |
| 7   | Village, world ≈ 1968–2050                                       | The four ropes of the two hanging decks go up off the top of the screen and hang from nothing                                                                                                                                                                                                                                                                                      | `crop-z2-hang-decks-ropes-cam1804`                                                  |
| 8   | Village, world ≈ 2406                                            | One of the roof walk's brackets still ends in the air                                                                                                                                                                                                                                                                                                                              | `crop-z2-roofwalk-braces-cam2186`                                                   |
| 9   | Pier, world ≈ 3380; world ≈ 3595 and 3660                        | The crane's chain runs on up past the jib's tip to the top of the screen; the two pallets over the broken span hang on chains from the sky                                                                                                                                                                                                                                         | `crop-z3-crane-chain-cam3213`, `crop-z3-pallet-chains-cam3404`                      |
| 10  | Pier, far layer                                                  | The far ships are in blocks about three times the game's pixel; pale and far, so they cost less than the headland                                                                                                                                                                                                                                                                  | `crop-z3-moon-path-cam3002`                                                         |
| 11  | Hoist ride, t ≈ 140–250, screen x ≈ 228–250, y 24–216            | The cliff's seaward face is a flat dark slab with a ruled upright side the whole height of the screen and a square top corner, just left of the punt                                                                                                                                                                                                                               | `crop-ride1-t200-cliff-edge`, `ride1-cliff-edge-t180-200-220-240`, `ride1-t160-220` |
| 12  | Hoist ride, t 80–240                                             | The bay and its boats do not move for 160 ticks while the cliff scrolls past                                                                                                                                                                                                                                                                                                       | `ride1-t080-140`, `ride1-t160-220`                                                  |
| 13  | Hill, world ≈ 5024–5034                                          | The camp's fire is hidden behind the breakable crate: an amber glow with no flame to be seen                                                                                                                                                                                                                                                                                       | `crop-z4-campfire-crate-cam4900`, `crop-z4-camp-dressing-cam4746`                   |
| 14  | Lamp lift ride, t ≈ 90–260                                       | The shaft is one tile again and again: the same lit niche stands eight times on the screen in a lattice (screen x ≈ 120 and 235, every 80 px down), the panel between the rails is mirrored about screen x ≈ 190 (the vines at screen x ≈ 59 and 295 are the same vine twice), and a faint ruled upright line stands at screen x ≈ 125. No counterweight, bracket or bat breaks it | `ride2-t180-shaft`, `ride2-t080-140`, `ride2-t160-220`                              |
| 15  | Lamp lift ride, t ≈ 400–415                                      | The Anchor Chief is on the screen twice: his legs go out at the top, screen (215–290, 0–50), while he comes up from the bottom, screen (150–200, 150–170). The lift goes down past his deck and then the same deck rises from below                                                                                                                                                | `ride2-arrival-t380-400-410-420`                                                    |
| 16  | Lamp lift ride, t ≈ 300–420, screen x 0–50 and 335–384           | Flat near-black bands beside the grotto's rock, with nothing in them                                                                                                                                                                                                                                                                                                               | `ride2-t320-380`                                                                    |
| 17  | Cove, the left mast, screen x ≈ 150–160                          | A pale line still runs down both its sides; the moon is on the right                                                                                                                                                                                                                                                                                                               | `crop-z5-rig-masts`                                                                 |

Smaller: the hoist punt's hull is cut by the bottom edge where it rests at the crane
(`ride1-arrive-t00`); the Hill's ground comes down on one straight line across the cliff
(`ride1-t400-460`, t 460); the slam's spray is made of straight strokes and is thin beside so big
a body (`crop-z5-slam-spray-t40`); the stand-in boss is in pixels twice the game's (known
stand-in, not scored).

## Fixes, zone by zone (every mark under 8)

### Sunset Beach

- **Environment 7.5.** Rows 1 and 2. The headland is the landmark of the beach and of the lock
  wave's screen, and it is the one thing there not on the game's pixel, and it is see-through.
  1. Redraw the headland and its lighthouse in `beach-mid` on the game's pixel (cameras ≈
     520–1290; `crop-z1-headland-cam1068`).
  2. Make it opaque from its top to the sand, so neither the horizon nor the far island shows
     inside it (camera 1137, screen (227–257, 127–160); `crop-z1-headland-foot-cam1137`).
  3. Take out the ruled line at screen y ≈ 146 and the pale upright line at screen x ≈ 290,
     y 102–170 (camera 1137; the same shot).
- Rows 3 to 6 cost no mark, and are the next things the eye finds: the line across the first
  screen's boulder; the dune slope's sand matched to the plateau and its right side run out
  (world ≈ 620); a rock or a sand slope over the pale bar (world ≈ 944); bands on the strand's
  slope piece and the casuarina's strip sat on the sand and ended with it (world ≈ 1500–1530).

### Hoist ride

- **Tiles and edges 7.5.** Row 11. For about two seconds the middle of the screen is a ruled
  upright edge.
  1. Give the cliff's seaward side in `shaft-cliff` a ragged outline: boulders that bulge out, a
     ledge, a hanging vine or a tuft every 30–40 px down, and no square corner at its top
     (t ≈ 140–250, screen x ≈ 228–250; `crop-ride1-t200-cliff-edge`).
  2. Row 12, small: let the bay keep sinking 10–20 px from t 80 to t 240.

### Lamp lift ride

- **Tiles and edges 7.5.** Rows 14 and 15.
  1. Break the shaft's lattice: three or four niches that differ (lit, dark, choked with roots,
     with a bracket lamp), set at uneven heights and not in two columns; un-mirror the panel
     between the rails (screen x ≈ 150–235) and the two vines (screen x ≈ 59 and 295); take out the
     upright line at screen x ≈ 125 (t ≈ 90–260; `ride2-t180-shaft`).
  2. Put something through it, as the plan says: the counterweight passing up, or bats, once in
     those 170 ticks.
  3. Show one Anchor Chief only: as the Cove begins to rise (t ≈ 395), stop drawing the one in
     the grotto's mouth, or keep the real one hidden until the grotto's deck is off the top
     (t ≈ 400–415; `ride2-arrival-t380-400-410-420`).
  4. Row 16, small: rock in the bands beside the grotto (screen x 0–50 and 335–384).

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. Lamp lift arrival: one Anchor Chief on the screen at a time (t ≈ 395–420, row 15).
2. Lamp lift: a counterweight or bats through the shaft (t ≈ 90–260, row 14, with the designer).
3. Hoist ride, small: the bay layer keeps sinking from t 80 to t 240 (row 12).
4. Hill, small: move the breakable crate at zone x 560 (world 5024) off the campfire at 570
   (world 5034), so the flame is seen (row 13).
5. Small: the hanging decks' ropes and the pallets' chains end at something (village world ≈
   1968–2050, pier world ≈ 3595 and 3660), and the crane's chain stops at the jib (pier world ≈
   3380), if these are drawn in code (rows 7, 9).

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. `beach-mid`: the headland and lighthouse on the game's pixel, opaque, no ruled lines (cameras ≈
   520–1290; camera 1137, screen (227–290, 102–170); rows 1, 2).
2. `shaft-cliff`: a ragged seaward outline, no slab and no square corner (hoist t ≈ 140–250,
   screen x ≈ 228–250, row 11).
3. `shaft-rock` and `shaft-dressing`: niches that differ and do not stand in a lattice, the
   middle panel and the two vines un-mirrored, no upright line at screen x ≈ 125 (lamp lift
   t ≈ 90–260, row 14).
4. `shaft-grotto`, small: rock in the side bands (screen x 0–50, 335–384, row 16).
5. Beach, small: the line across the first screen's boulder (row 3); `dune-slope`'s sand and
   right side (world ≈ 620, row 4); the pale bar by the gully (world ≈ 944, row 5); `sand-end`'s
   bands and the casuarina's strip (world ≈ 1500–1530, row 6).
6. Small: a spar or a cable for the hanging decks and the pallets to hang from, if they are
   pictures (rows 7, 9); the last bracket under the roof walk (world ≈ 2406, row 8); the moon rim
   on the left mast's right side only (row 17); the pier's far ships on a finer pixel (row 10).

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the
  covers' shake, the lift's jam, the sea's drift and the swell's timing were not judged in motion.
- Long fights: raiders were knocked out about a second after they came. The boulder's tell (1240)
  was not seen apart from the fight round it; the lean-to (4984) held no raider this play.
- The Pier's lock wave was not caught with three raiders on screen; the Pier's fight was judged
  from wave 2 (`z3-fight-w2-cam3758`).
- The slam in phase two, the boat raid on the Pier, the way out through the end door, the hero
  standing at the end door, the glowing footprints on the wet sand, and two-player play.
- Half health and the fall were set by hand on the boss; the close crops and the two re-ridden
  rides were taken with the hero placed by hand.
- Known stand-ins, noted and not scored against: the boss's sprite and the announcer's clips.
