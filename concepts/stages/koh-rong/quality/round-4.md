# Koh Rong (mission 19): quality review, round 4

Reviewer: a fresh Fable reviewer who did not build the stage and did not write rounds 1 to 3. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18, in a browser tab of the reviewer's own (closed at the end).

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` (the game's
own `tick`, the hero walked with held keys and jumps, raiders knocked out with the game's own
`knockOut` about a second after they came), and every frame was drawn by the game's own
`renderFrame` onto a canvas of the reviewer's and saved from it, so no frame is stale. All five
zones were walked end to end, both joins were walked, both rides were kept every 20 ticks from the
waiting cue to the arrival, eleven of the thirteen hiding covers were recorded from tell to leap, and
the boss was seen through the ride, on arrival, in both attacks, at half health and after he
falls. Nothing in the game's code or art was changed. Earlier scores were not carried over.

Shots are in `round-4/` (114 files; the names below are in that folder). `z1…z5-cam<cameraX>-…` are
whole frames, `z1j` and `z2j` the two joins, `ride1-t…` and `ride2-t…` the rides (the number is the
ride's tick), `sheet-*` several frames on one picture, `crop-*` close crops at two to six times.
World x is the game's own; a zone's offset is world x less its left wall (Beach 300, Village 1752,
Pier 3204, Hill 4464, Cove 5916). Screen positions are in the game's pixels (384 by 216).

**Result: not passed. The Long Pier, Lighthouse Hill and the hoist ride pass with every mark at 8
or more. Sunset Beach, the Stilt Village, the Cove and the lamp lift ride each still have a mark
under 8: eight marks in all, none under 7.**

## Final scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8           | 8           | 8              | 7.5      | 8              | 7.5                  |
| Stilt Village   | 9           | 8           | 8              | 8.5      | 7.5            | 8                    |
| Long Pier       | 8.5         | 8           | 8              | 8        | 8              | 8.5                  |
| Lighthouse Hill | 8.5         | 8           | 8              | 8        | 8.5            | 8                    |
| The Cove        | 8.5         | 8           | 7.5            | 7.5      | 8              | 8                    |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 8.5         | 8           | 8              | 8        | 8              | 8               |
| Lamp lift ride | 8           | 8           | 7.5            | 7.5      | 8              | 7               |

## What round 3 asked for and is now mended

- The hoist ride: one moon across the change of sky (`ride1-t300`), no ruled seams down the cliff
  (`crop-ride1-t400-slit-and-seam`), no lamp disc over the rock (`ride1-t440`, `ride1-t460`), the
  Hill's near layer rides up with its ground (`ride1-t530` against `ride1-arrive-t00`).
- The Anchor Chief stands on his deck from the moment the grotto's mouth shows it (`ride2-t340`,
  `ride2-t380`) and on the arrival's first frame (`ride2-arrive-t00`). The cove seen through the
  mouth is the Cove's own night. No bright four-sided patch.
- The hero stands well in on the lamp lift (`ride2-t040`).
- The Hill: wall courses of mixed lengths lit as whole courses (`crop-z4-wall-courses-camp`), a
  waterfall with spray at its foot (`z4-cam-bridge-hero-on-it`), an amber camp pool, halos on the
  hoist post's lanterns (`ride1-arrive-t00`).
- The Pier's moon path is a wide two-tone glitter that thins to the horizon, stands at one place
  in the world and no longer rides beside the hero (`crop-z3-moon-path-cam2978`).
- The Beach: glowing footprints on the wet sand (`crop-z1j-wet-sand-glow-steps`), a stone-rimmed
  tidepool, a boulder stack under the left shelf (`z1-cam0897-x1072`), a sand spray at the
  boulder's leap (`sheet-z1-amb-1240`), no tufts cut by the bottom edge.
- The Cove: a hull of long strakes (`crop-z5-deck-hull-dressing`); the stand-in is warm brown and
  reads against the teal cliff (`z5-before-half`).

## What is good and should not be touched

- The dusk over the first beach screens, the palms, the hut, the hauled-up boat, the small
  dressing (fish rack, crate, spirit house, shells) (`z1-cam0000-open`, `crop-z1-dressing-screen1`).
- The whole village: hanging decks, punts, the roof walk over the low landing, lamp halos, the
  market, the lit lighthouse behind (`z2-wave-fight-a`, `z2-cam2178-x2353`, `z2-cam2520-market-lock`).
  Still the best zone.
- Both join covers, the casuarina and the tall stilt house, with the moon coming out from behind
  the roof (`z1j-cam1285-x1465`, `z2j-cam2883-x3063`).
- The pier's iron frame, pallets on chains, the boat in the broken span, the punt in its slings
  (`z3-cam3401-x3581`, `z3-cam3780-lock-wave`, `crop-z3-dressing-deck-cam3501`).
- The hoist ride from start to end: the bay of lit boats, the flare under the punt, the cliff with
  ferns and a pine, the sky slit with the moon in it (`sheet-ride1-a`, `sheet-ride1-b`).
- The hill's jungle, the fig boulder, the bridge over the gully with the store under it, the
  alcoves under the long stair, the lighthouse yard (`z4-cam-gully-hero-below`, `z4-cam5037-long-stair`,
  `z4-cam5232-yard-lock-wave`).
- The shaft, its niches and candles, the ragged lip into the grotto, and the grotto with the boss
  waiting below (`ride2-t160`, `ride2-t300`, `ride2-t380`).
- The Cove's picture: masts and furled sails, the cliff, the moon, the storehouse on the quay
  (`z5-fall-t420`).
- The ambushes. Every one recorded reads: a tell, a rise, a high leap against the sky, and a loose
  part from most (`sheet-z1-amb-500`, `sheet-z2-amb-2112`, `sheet-z3-amb-3844`, `sheet-z4-amb-5104`).

## Doors, ladders, terrain

- Entry door (Bokor's door at dusk): flat on the sand, its steps down to the road's line, cut by
  the screen's left edge as on every mission (`crop-z1-entry-door`): pass.
- End door (the keeper's storehouse): on the quay, which is the road's own line, its steps down to
  it, nothing under them (`crop-z5-end-door-quay`): pass.
- No ladder stands anywhere and nothing reads as one: stairs with rails, a bridge with a rail, a
  tent for the lean-to, shaft rails with no rungs: pass.
- Terrain: no zone is flat. Beach: sand, dune steps, a gully, boulders at two heights, a shelf and
  two slabs. Village: boardwalks at two heights, hanging decks, punts, a stair, a roof walk. Pier:
  a high deck, stairs, a boat, pallets, crate steps. Hill: a rock stair, a shelf, a bridge over a
  gully, alcoves, a long stair, the yard. Cove: stern castle, main deck with a hatch, a spar, a
  pallet, the quay. The flattest stretches are the beach's first 290 px and the market
  (world 2536–2904).

## Hiding covers, tell to leap

| Cover (world x)     | Tell                    | Rise and leap                       | Loose part | Shot                |
| ------------------- | ----------------------- | ----------------------------------- | ---------- | ------------------- |
| Boat (500)          | crab on the nets, reads | clean                               | fish traps | `sheet-z1-amb-500`  |
| Hut (730)           | crab on the ridge       | clean                               | mat        | `sheet-z1-amb-730`  |
| Boulder (1240)      | crab on top             | clean                               | sand spray | `sheet-z1-amb-1240` |
| Fish traps (1902)   | gull, reads at once     | clean                               | traps      | `sheet-z2-amb-1902` |
| Sail (2112)         | gull, reads at once     | clean                               | sail panel | `sheet-z2-amb-2112` |
| Barrels (3844)      | pale crab, reads now    | clean                               | barrel     | `sheet-z3-amb-3844` |
| Net shed (4004)     | pale crab on the roof   | clean                               | none       | `sheet-z3-amb-4004` |
| Fig boulder (4764)  | fireflies               | clean                               | none       | `sheet-z4-amb-4764` |
| Lean-to (4984)      | fireflies               | clean (the sheet's labels run late) | tarp       | `sheet-z4-amb-4984` |
| Banana clump (5104) | fireflies               | clean                               | none seen  | `sheet-z4-amb-5104` |
| Casks (5364)        | fireflies               | clean                               | tarp       | `sheet-z4-amb-5364` |

The jars (2222) and the tarped crates (3444) sprang while the hero walked past and were seen only
in passing. One thing holds for every cover: while a raider still hides in it, the cover is drawn
in front of the hero too, so the hero walks behind the boat, the hut and the boulder for about 9
ticks until it springs (`sheet-z1-amb-730`, cells +0 to +6). Small, costs no mark.

## Cut off, floating or broken (every one found)

| #   | Where                                                   | What                                                                                                                                                                                                                       | Shot                                                                                                |
| --- | ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| 1   | Beach, first screen, near layer, screen x ≈ 295–380     | The boulder group is lit on its left and top while the sun's glow is on the right; the palms beside it are lit from the right                                                                                              | `crop-z1-dressing-screen1`, `z1-cam0000-open`                                                       |
| 2   | Beach, world 876–940                                    | The tidepool gully is still a square pit: upright sand walls and a flat back with a ruled top that the painted boulders show through. The pool's left rock carries a blurred pale smear                                    | `crop-z1-gully-tidepool-cam0771`                                                                    |
| 3   | Beach, world ≈ 1504–1520                                | The sand ends at an upright face and the sea starts as a box beside it; the sea strip laps 6 px over the sand's face; the casuarina's ground strip hangs out over the water                                                | `crop-z1-sand-end-sea-start-cam1285`, `crop-z2-join-sea-seam-pale-box-cam1423`                      |
| 4   | Beach, world 588–604                                    | The dune is still two 8 px blocks with upright faces in front of a painted slope                                                                                                                                           | `crop-z1-dune-steps-cam0392`                                                                        |
| 5   | Beach, mid layer, screens 2 and 3                       | The headland with the lighthouse is still in blocks two to three times the game's pixel, and it is see-through: the horizon's glow runs straight across it, and a green mound shows inside its foot                        | `crop-z1-headland-cam1068`, `crop-z1-headland-horizon-through-cam1155`                              |
| 6   | Village, world ≈ 1602 (camera 1285–1602)                | The dusk sea and the night sea meet at a straight upright seam, pale water on the left, deep blue on the right                                                                                                             | `crop-z2-join-sea-seam-pale-box-cam1423`, `z1j-cam1351-x1527`, `z1j-cam1537-x1717`                  |
| 7   | Village, world ≈ 1496–1602                              | A pale box with a ruled right side stands on the far sea above that seam                                                                                                                                                   | `crop-z2-join-sea-seam-pale-box-cam1423`                                                            |
| 8   | Village sky, cameras 1351, 2301; Pier join, camera 2786 | The lighthouse's beam ends in three upright steps, not a fade. Past the tall stilt house it is a short block in the sky, screen (268–320, 10–38)                                                                           | `crop-z2-join-beam-hard-end-cam1351`, `crop-z2-beam-hard-end-cam2301`, `crop-z2j-beam-stub-cam2786` |
| 9   | Village, world ≈ 2340–2410                              | The roof walk's braces hang down as stubs that end in the air                                                                                                                                                              | `crop-z2-low-landing-dressing-cam2178`                                                              |
| 10  | Pier, world ≈ 3773                                      | The lamp's pool on the deck is a box with upright ends that runs down the deck's face                                                                                                                                      | `z3-cam3501-x3676`, `sheet-z3-amb-3844`                                                             |
| 11  | Hoist ride, t ≈ 300–360, screen x 0–12, y 165–216       | A pale upright bar with a straight right side stays at the screen's left bottom while the picture scrolls                                                                                                                  | `crop-ride1-t300-left-pale-bar`, `ride1-t360`                                                       |
| 12  | Hoist ride, last frame → arrival                        | The Hill's front layer (a hanging clump at the top right, a fern at the bottom right) is not in the ride's last frames and is there on the arrival's first                                                                 | `ride1-t530`, `ride1-arrive-t00`                                                                    |
| 13  | Hill, front layer, camera 5037, screen (257–300, 2–37)  | A clump of canopy with hanging vines floats in the sky under the score box, joined to nothing                                                                                                                              | `crop-z4-floating-clump-sky-cam5037`                                                                |
| 14  | Hill, world 4700–5616                                   | The wall's fourth course alternates the same two blocks (a forked crack, a dotted face) every 32 px along the whole zone                                                                                                   | `crop-z4-wall-courses-yard`                                                                         |
| 15  | Lamp lift ride, t ≈ 1–40                                | The big lantern's halo is on while the lift waits and goes out as the ride starts; on the way down it lights no rock                                                                                                       | `ride2-wait-a`, `ride2-t040`, `ride2-t160`                                                          |
| 16  | Lamp lift ride, t ≈ 340–440, screen y ≈ 31              | Soft cyan glows sit at fixed places on the screen, (230, 31) at t 340 and 420, (67, 31) at t 380 and 440, while the grotto's rock scrolls under them: the Cove's light sprites drawn during the ride                       | `ride2-t340`, `ride2-t380`, `ride2-t440`                                                            |
| 17  | Lamp lift ride, t ≈ 420–490                             | The Cove comes in as a coarse checker of dots laid over the whole picture, and at t 440 under a ruled line across the full width at screen y ≈ 116: the grotto's bright water above it, the Cove's sky and far rocks below | `ride2-t420`, `ride2-t440`, `ride2-t460`, `ride2-t480`                                              |
| 18  | Cove, half health, screen x ≈ 215–384, y 0–12           | The blue wash of phase two paints the top of the night sky royal blue, in blocks; it stays after he falls                                                                                                                  | `crop-z5-top-strip-before-half`, `crop-z5-top-strip-half-t180`, `sheet-z5-fall`                     |
| 19  | Cove, the slam, world ≈ 6020–6190                       | The slam still throws round brown rock lumps and dust diamonds on a ship's deck; its spouts are flat pale spikes 8 to 10 px tall that read as ice                                                                          | `crop-z5-slam-spray-lumps`, `z5-groundslam-t38`                                                     |
| 20  | Cove, half health                                       | The sea's glow brightens and two raiders come, but the waterline hardly moves and no blue light reaches the hull or the fighters                                                                                           | `z5-before-half`, `z5-half-t180`, `sheet-z5-half-health`                                            |
| 21  | Cove, screen (192–212, 25–40)                           | A pale round glow with white strokes sits under the timer and reads as a second, faint moon                                                                                                                                | `crop-z5-second-disc-top`                                                                           |
| 22  | Cove, masts, shrouds, the cliff's top                   | Every mast and shroud has a pale 1 px line on both its sides and the cliff's foliage has one all along its top, while the moon is on the right                                                                             | `crop-z5-rig-masts`                                                                                 |
| 23  | Cove, the hull, world ≈ 6031, 6143, 6168                | The hull's tint changes at straight upright lines                                                                                                                                                                          | `crop-z5-deck-hull-dressing`                                                                        |

Smaller: the same dark rock top is cut by the bottom edge on most village and pier screens; the
cliff's top meets the Hill's ground on one straight line as it comes down (`ride1-t460`); the
stand-in boss is drawn in pixels twice the game's (known stand-in, not scored).

## Fixes, zone by zone (every mark under 8)

### Sunset Beach

- **Lighting 7.5.** Row 1: give the first screen's boulder group (near layer, screen x 295–380 at
  camera 0) a warm rim on its right sides and shade its left faces, as the palms beside it are lit.
- **Tile map and terrain 7.5.** 1) Row 2: an opaque gully back with a ragged top, and rock or
  sloped sand sides (world 876–940); clean the smear on the pool's left rock (world ≈ 885). 2) Row
  3: a wet slope piece so the sand runs under the water at world ≈ 1504–1520, and the sea strip
  must start behind the sand's face, not over it. 3) Row 4: a slope piece or a drift of sand over
  the dune's two steps (world 588–604).
- Row 5 costs no mark but is the first thing the eye finds on screens 2 and 3: redraw the headland
  on the game's pixel and make it opaque where it crosses the horizon.

### Stilt Village

- **Colour grading 7.5.** Rows 6 and 7: the dusk and the night must not meet on a ruled line in
  the water. Cross-fade the two sea strips over 48 px or more round world 1602, end the pale far
  band the same way (world 1496–1602), or stand rocks or a moored boat on the joint.
- Rows 8 and 9 cost no mark: feather the beam's far end over 48 px or more; carry the roof walk's
  braces down to the piles or cut them as knee braces (world ≈ 2340–2410).

### The Cove

- **Visual effects 7.5.** 1) Row 18: clip phase two's blue wash to the hull and the water; nothing
  on the sky, screen x 215–384, y 0–12. 2) Row 19: sea spray and plank splinters at the slam, no
  rock lumps; spouts 20 px or more that taper and crown white (world ≈ 6020–6190). 3) Row 20: a
  swell that is seen, the waterline rising and falling 3–4 px along the hull. 4) Row 21: take the
  pale glow out from under the timer or tie it to a lantern that is drawn.
- **Lighting 7.5.** Row 22: a moon rim on the right sides only of masts, yards, shrouds and the
  cliff's foliage; none on the left. In phase two, blue light from below on the hull and on the
  fighters' undersides.
- Row 23 is small: one tint along each strake.

### Lamp lift ride

- **Tiles and edges 7.** Row 17: the Cove must rise from behind the grotto's own lower rock and
  water, with a ragged edge between them, not under a ruled line (t 440, screen y ≈ 116) and not
  as a checker over the whole picture (t 420–490).
- **Visual effects 7.5.** Row 15: keep the lantern's halo on from the wait to the landing. Row 16:
  the Cove's light sprites wait until the lift has landed, or scroll with the Cove's picture.
- **Lighting 7.5.** Row 15: a warm patch on the shaft's wall and the grotto's rock beside the
  lantern, moving with it.

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. Lamp lift arrival: no ruled line and no full-screen checker as the Cove comes in (t 420–490,
   row 17).
2. Lamp lift: the lantern's halo stays on through the ride (t 1–40, row 15); the Cove's light
   sprites are not drawn at fixed screen places over the grotto (t 340–440, row 16).
3. Cove, phase two: the blue wash clipped to hull and water, off the sky's top (screen x 215–384,
   y 0–12, row 18); a swell that moves the waterline 3–4 px and lights the hull (row 20).
4. Cove, the slam: spray and splinters in place of rock lumps and dust diamonds; spouts 20 px or
   more (world ≈ 6020–6190, row 19).
5. Village join: the two sea strips blended round world 1602 and the pale far band ended softly
   (world 1496–1602, rows 6, 7).
6. Beach: a slope piece at the sand's end and the sea strip started behind the sand's face
   (world ≈ 1504–1520, row 3); a slope piece on the dune (world 588–604, row 4).
7. Small: the beam's far end faded over 48 px or more (row 8); the pale bar out of the hoist ride
   (t 300–360, screen x 0–12, y 165–216, row 11); the Hill's front layer drawn in the hoist ride's
   last frames (row 12); a cover that still hides a raider drawn behind the hero.

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. Cove: a moon rim on right sides only of the rig and the cliff's foliage (row 22); the pale glow
   under the timer removed or tied to a lantern (screen 192–212, 25–40, row 21); one tint along
   each strake (world ≈ 6031, 6143, 6168, row 23).
2. Beach: a warm right rim on the first screen's boulders (row 1); an opaque, ragged gully back
   and the smear cleaned (world 876–940, row 2); the headland on the game's pixel and opaque over
   the horizon (row 5).
3. `shaft-grotto`: a ragged lower edge of rock and water for the Cove to rise behind (row 17, with
   the coder); a warm lantern patch for the shaft's wall (row 15).
4. Village: rocks or a moored boat on the sea's joint at world ≈ 1602 if it is not blended (row 6);
   the roof walk's braces (world ≈ 2340–2410, row 9).
5. Hill: two more blocks and one block two tiles wide in the wall's fourth course (world
   4700–5616, row 14); the floating clump in `hill-front` joined to a branch from the screen's top
   or lifted off it (row 13).
6. Pier: soft ends on the lamp's pool (world ≈ 3773, row 10). The beam sprite: a tapered,
   feathered far end (row 8).

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the
  covers' shake, the lift's jam, the sea's drift and the swell's timing were not judged in motion.
- Long fights: raiders were knocked out about a second after they came. The jars' and the tarped
  crates' leaps were seen only in passing; the lean-to's sheet starts late.
- The hero was placed by hand in the gully under the bridge, on the boss's deck and at the end
  door; half health and the fall were set by hand on the boss.
- The boat raid on the Pier, the way out through the end door, and two-player play.
- Round 3's row 13 (the hero under the pier's lamp post) and row 18 (the wedge on the Hill's cloud
  bank) were not looked at again.
- Known stand-ins, noted and not scored against: the boss's sprite and the announcer's clips.
