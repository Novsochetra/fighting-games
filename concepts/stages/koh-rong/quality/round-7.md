# Koh Rong (mission 19): quality review, round 7

Reviewer: a fresh Fable reviewer who did not build the stage and did not write rounds 1 to 6. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18, in a browser tab of the reviewer's own (closed at the
end). No server was started or stopped, and nothing in the game's code or art was changed.

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` and the
game's own `tick`. The hero came out of the entry door (the game's own way in from mission 18),
walked with held keys and jumps from there to the Cove, and raiders were knocked out with the game's
own `knockOut` about a second after they came. Every frame was drawn by the game's own
`renderFrame` onto a canvas of the reviewer's at the game's full size (768 by 432) and saved from
it, so no frame is stale; the game's own frame loop was held still so only hand ticks ran. All five
zones were walked end to end, both joins were walked, the hoist ride was kept every 20 ticks from
tick 0 to the arrival, the lamp lift every 20 ticks to tick 280 and **every 5 ticks from 300 to
460**, all thirteen hiding covers were recorded from tell to leap, and the boss was seen at the
start, in his slam, in his spike line, at half health with his two raiders, in his second-phase
spouts, through his fall, the loot time and ALL CLEAR. A second start of the mission gave the
sail's ambush and thirty-two close crops with no HUD at twice the size, nine of them of the lamp
lift's shaft and arrival. Earlier scores were not carried over.

Shots are in `round-7/` (109 files; the names below are in that folder). `z1…z5-cam<cameraX>-x<hero
x>` are whole frames, `join1-…` and `join2-…` the two joins, `z…-fight-…` frames with raiders,
`amb-z<zone>-x<world x>-<cover>` a cover from tell to leap (twelve cells: four of the tell, then
the gather and the leap), `ride1-t…` and `ride2-t…` four frames of a ride on one picture (the
numbers are the ride's ticks), `ride2-arrival-t…` the lamp lift's arrival four frames to a picture,
five ticks apart, `crops-01` to `crops-08` four close crops each (192 by 108 of the screen at twice
the size, each named in its corner). World x is the game's own; a zone's offset is world x less its
left wall (Beach 300, Village 1752, Pier 3204, Hill 4464, Cove 5916). Screen positions are in the
game's pixels (384 by 216).

**Result: FAIL. Four marks are under 8. Three are the lamp lift ride's (environment 7.5,
composition 7.5, tiles and edges 7): round 6's two decks and two Chiefs are gone, but the Chief,
the Cove's sky and its moon now show through holes in the grotto's rock, shards of that rock slide
over the Chief, and the shaft is three seconds of one flat wall. The fourth is the Stilt Village's
tile map and dressing (7.5): half a boat hangs in the air at the village's first punts, cut on a
ruled upright line. Every other mark is 8 or more.**

## Final scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8           | 8           | 8              | 8        | 8.5            | 8                    |
| Stilt Village   | 9           | 8           | 8              | 8        | 8.5            | 7.5                  |
| Long Pier       | 8.5         | 8.5         | 8              | 8        | 8.5            | 8.5                  |
| Lighthouse Hill | 8.5         | 8           | 8              | 8        | 8.5            | 8                    |
| The Cove        | 8           | 8           | 8              | 8        | 8              | 8                    |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 8.5         | 8           | 8              | 8        | 8              | 8               |
| Lamp lift ride | 7.5         | 7.5         | 8              | 8        | 8              | 7               |

## Round 6's one failed mark, looked at again

**Lamp lift ride, tiles and edges: was 7.5, now 7. The two decks and the two Chiefs are mended; the
new picture has its own faults.**

| Ticks   | What is on screen                                                                                                                                                                                                                 | Verdict                                                               | Shot                                                                             |
| ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| 0–60    | The yard, the tower and the winch rise away; the lift's lantern flares                                                                                                                                                            | Clean                                                                 | `ride2-t000-t060`                                                                |
| 70–260  | One flat wall of the hill's masonry from edge to edge, two rails, a candle niche or two, a vine, the counterweight, warm slanted bands of light. No bats in any frame kept                                                        | Flat and repeated: reads as the face of a wall, not as a shaft        | `ride2-t080-t140`, `ride2-t160-t220`, `crops-06-lamplift` (shaft t150)           |
| 240–300 | The masonry's ragged lip with drips, the blue grotto rock                                                                                                                                                                         | Clean                                                                 | `ride2-t240-t280`                                                                |
| 300–350 | The cave's mouth comes up with the ship's deck in it. Orange flecks, the Chief's body, lie scattered on the rock above and left of the mouth; a teal patch and then a white one (the Cove's sky and its moon) on the rock's right | Holes in the grotto's rock                                            | `ride2-arrival-t300-t315` to `t340-t355`, `crops-06-lamplift`, `crops-07-…`      |
| 340–420 | The lift's floor is level with the ship's deck and the Chief stands 40 px from it. Neither moves again: only the rock goes on rising, and its lower shards and two mooring rings slide over the Chief's chest and head            | Rock eats the Chief; the lift reads as stopped while the ride runs on | `ride2-arrival-t360-t375` to `t400-t415`, `crops-07-lamplift-shards`, `crops-08` |
| 420–520 | The Cove, whole: the lift on the stern, the Chief, the quay and the end door. Nothing moves for 100 ticks but the last rock leaving the top                                                                                       | One deck, one Chief: mended. A long still wait                        | `ride2-arrival-t420-t435`, `t440-t455`, `ride2-t480-arrive`                      |

## What is good and should not be touched

- The beach's dusk: the sky, the palms, the hut, the hauled-up boat with its nets, the boulders, the
  dune, the tidepool gully and its pool (`z1-cam0339-x0501`, `z1-cam0467-x0634`, `z1-cam0723-x0899`,
  `crops-01`).
- The first join's tree, which hides the change of sky (`join1-cam1141-x1320`,
  `join1-cam1243-x1423`).
- The whole village, still the best zone: far stilt houses in haze, the lit headland and its beam,
  hanging decks, punts, the roof walk over the low landing, the sail and the jars, the market
  (`z2-cam1692-x1865`, `z2-cam1868-x2030`, `z2-cam2139-x2316`, `z2-fight-market-lock-cam2505`).
- The second join's tall stilt house and the moon coming out from behind it (`join2-cam2705-x2885`,
  `join2-cam2905-x3085`).
- The pier: the moon and its glitter, the iron frame, the crane and its net of coconuts, the boat in
  the broken span, the hanging pallets, the barrel stack and the shed (`z3-cam3254-x3433`,
  `z3-cam3376-x3555`, `z3-cam3497-x3672`, `z3-cam3713-x3892`, `crops-04`).
- The hoist ride's pictures: the pier sinking away, the bay of lit boats, the ferns and the pine on
  the rock, the coast in mist, the cleft with the moon in it (`ride1-t000-t060`, `ride1-t080-t140`,
  `ride1-t280-t340`, `ride1-t360-t420`).
- The hill: the terrace wall and the fig boulder, the bridge with the store and the waterfall under
  it, the camp, the hollow under the slab, the lighthouse yard (`z4-arrive-bare-cam4464`,
  `z4-cam4586-x4765`, `z4-cam4999-x5178`, `ride2-wait-cue-cam5232`, `crops-05`).
- The Cove's picture: the cliff and its palms, the masts and furled sails, the moon, the storehouse
  on the quay, the glints along the waterline, the row of spouts (`z5-arrive-bare`,
  `z5-phase2-spikecross-spouts`, `crops-08-cove`).
- The ambushes. All thirteen read: a tell, a rise over the cover, a high leap black against the
  sky, a loose part from most.

## Doors, ladders, terrain, light

- Entry door (Bokor's door at dusk): flat on the sand, its steps down to the road's line
  (`z1-entry-door-wayin-t000-100`, `crops-01`): pass.
- End door (the keeper's storehouse): on the quay, its steps down to the quay's line; the hero
  stands at their foot on that line (`crops-08-cove`, `z5-loot-time-to-clear`): pass.
- No ladder stands anywhere. The nearest thing is the open flight on the tall stilt house of the
  second join (camera 2705, screen 255–305, 75–165): it has stringers, a rail and a landing and
  reads as a stair (`crops-03`): pass.
- Terrain: no zone is flat. Beach: sand, a dune, a plateau, a gully, boulders at two heights, two
  slabs. Village: boardwalks at two heights, hanging decks, punts, a stair, a roof walk. Pier: two
  deck heights, stairs, a boat, pallets, crate steps. Hill: a stair of six treads, a bridge over a
  gully, two steps, a slab over a hollow, the yard. Cove: stern castle, main deck with a hatch, a
  spar, a pallet, the quay.
- Light: the moon is on the left of the pier, the hoist and the hill and on the right of the Cove,
  and what stands on each screen is lit from its moon's side. On the beach the sun is on the right;
  the slabs carry their warm rim on the right, the boulders of the first two screens are lightest
  on their upper left (rows 13 and 14 below, small).

## Hiding covers, tell to leap

| Cover (world x)      | Tell                                   | Rise and leap | Loose part                        | Shot                   |
| -------------------- | -------------------------------------- | ------------- | --------------------------------- | ---------------------- |
| Boat (500)           | crab on the nets, small                | clean         | fish traps                        | `amb-z1-x0500-boat`    |
| Hut (730)            | crab on the ridge, small               | clean         | mat (the door keeps its mat)      | `amb-z1-x0730-hut`     |
| Boulder (1240)       | dark crab on the top, hard to find     | clean         | none                              | `amb-z1-x1240-boulder` |
| Fish traps (1902)    | gull, flies off as he stirs            | clean         | traps                             | `amb-z2-x1902-traps`   |
| Sail (2112)          | gull                                   | clean         | sail panel (the sail stays whole) | `amb-z2-x2112-sail`    |
| Jars (2222)          | gull                                   | clean         | none                              | `amb-z2-x2222-jars`    |
| Tarped crates (3444) | pale crab on the pale tarp, lost on it | clean         | tarp (the stack keeps its tarp)   | `amb-z3-x3444-crates`  |
| Barrels (3844)       | pale crab on the stack                 | clean         | barrel                            | `amb-z3-x3844-barrels` |
| Net shed (4004)      | pale crab on the roof                  | clean         | none                              | `amb-z3-x4004-shed`    |
| Fig boulder (4764)   | fireflies                              | clean         | none                              | `amb-z4-x4764-fig`     |
| Lean-to (4984)       | fireflies                              | clean         | tarp                              | `amb-z4-x4984-leanto`  |
| Banana clump (5104)  | fireflies                              | clean         | none                              | `amb-z4-x5104-banana`  |
| Casks (5364)         | fireflies                              | clean         | tarp                              | `amb-z4-x5364-casks`   |

The sail's raider was put there by holding the game's chance at its first choice for the second
start; the first play chose the jars. No fighter is hidden on the road: the hero's green rim holds
on the night decks. In the Cove the dark raiders are hard to pick out against the Chief's legs and
the cargo rolls (`z5-half-health-t020-220`).

## Cut off, floating or broken (every one found)

| #   | Where                                                                                          | What                                                                                                                                                                                                              | Shot                                                                                 |
| --- | ---------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 1   | First join, world ≈ 1520–1573 (camera 1344, screen 177–230, 122–178; camera 1445, 75–127)      | A fishing boat hangs in the air over the village's first punts with nothing under it but its own keel, and its stern is cut on one ruled upright line through cabin, hull and keel: half a boat                   | `join1-cam1344-x1520`, `join1-cam1445-x1641`, `crops-02` (boat join)                 |
| 2   | Lamp lift, t ≈ 300–350, screen ≈ 175–240, 90–130                                               | Orange flecks on the grotto's rock above and left of the cave's mouth: the Chief's body seen through small holes in `shaft-grotto`                                                                                | `ride2-arrival-t320-t335`, `crops-06-lamplift` (mouth t312, t322), `crops-07-…`      |
| 3   | Lamp lift, t ≈ 325–355, screen ≈ 305–320, 45–105                                               | A teal patch, then a white one, on the rock right of the mouth: the Cove's sky and its moon through a hole                                                                                                        | `ride2-arrival-t340-t355`, `crops-07-lamplift-shards` (mouth t332, t348)             |
| 4   | Lamp lift, t ≈ 375–420, screen ≈ 150–250, 60–170                                               | The rocks left standing where the grotto's pool was cut away slide up over the Chief as loose shards with ragged, holed edges, two mooring rings with them; for half a second he is in pieces                     | `ride2-arrival-t380-t395`, `t400-t415`, `crops-07-…` (shards t384, t394), `crops-08` |
| 5   | Lamp lift, t ≈ 340–520                                                                         | The lift's floor reaches the ship's deck at t ≈ 340 and never moves against it again, while the rock goes on rising for 180 ticks: the lift reads as stopped beside the Chief, and the ride as a curtain going up | `ride2-arrival-t340-t355` to `ride2-t480-arrive`                                     |
| 6   | Lamp lift, t ≈ 70–260                                                                          | The shaft is one plane of the hill's masonry from edge to edge, with no side wall, no depth behind it and two to four things on it a screen                                                                       | `ride2-t080-t140`, `ride2-t160-t220`                                                 |
| 7   | Both rides, every tick                                                                         | A hero who steps aboard running runs on the spot for the whole ride (nine seconds on the hoist). Set aboard standing still, he stands. The lift starts on the tick he is aboard, so most plays will show it       | `ride1-t000-t060` to `ride1-t440-t500` (running), `ride2-t000-t060` (standing)       |
| 8   | Hill, first screen, world ≈ 4553, screen x 89, y 0                                             | The hoist's rope runs past the tree and off the top of the screen: no jib, no pulley, no crane head. The winch stands on the ground beside it                                                                     | `z4-arrive-bare-cam4464`, `crops-04` (rope top)                                      |
| 9   | Hill, first screen                                                                             | The punt's hull is cut by the bottom edge where it rests, and the hero stands at the very foot of the screen                                                                                                      | `z4-arrive-t+30-cam4464`                                                             |
| 10  | Village, first deck, world ≈ 1832                                                              | The big jar on the porch deck glows gold inside a lamp's halo: a breakable set down on a lamp                                                                                                                     | `z2-cam1692-x1865`, `crops-02` (first deck)                                          |
| 11  | Pier, far layer, cameras 2832–3780                                                             | The pale far ships are still in blocks about three times the game's pixel (round 6, row 5, not done)                                                                                                              | `crops-03` (far ships), `join2-cam2905-x3085`                                        |
| 12  | Beach, beside the headland, world ≈ 1427                                                       | The pale upright line one pixel wide is still there (round 6, row 2)                                                                                                                                              | `crops-02` (headland), `z1-fight-lock-cam1040`                                       |
| 13  | Beach, the two slabs, world ≈ 1100–1148 and 1196–1228                                          | Navy stone bowls among tan granite: the darkest, coldest things on the dusk beach, a different rock from every boulder beside them                                                                                | `z1-cam0851-x1020`, `crops-02` (slabs)                                               |
| 14  | Beach, boulders behind the boat (camera 339, screen 200–265) and the hut (camera 467, 190–235) | Lightest on the upper left, shaded on the right, with the sun on the right                                                                                                                                        | `crops-01` (boat boulders)                                                           |
| 15  | Covers at 730, 2112, 3444                                                                      | The mat, the sail panel and the tarp fly off, and the hut, the sail and the stack still show them                                                                                                                 | `amb-z1-x0730-hut`, `amb-z2-x2112-sail`, `amb-z3-x3444-crates`                       |
| 16  | Pier, the crates' tell, world ≈ 3426                                                           | The pale crab now sits on the tarp, pale on pale: it reads as the tarp's knot                                                                                                                                     | `crops-04` (crane), `amb-z3-x3444-crates`                                            |
| 17  | Cove, the left mast                                                                            | A pale line still runs down both its sides; the moon is on the right (round 6, row 13)                                                                                                                            | `crops-08-cove` (cove rig)                                                           |
| 18  | Cove, the Chief, world ≈ 6036                                                                  | While the hero stays on the stern castle the Chief walks on the spot against the end of his deck for 300 ticks and more                                                                                           | seen in the run, ticks 295–629 of the fight                                          |

Mended since round 6 and seen to be so: the olive band on the headland's foot, the conifer's and
the casuarina's needles, the darker panel on the main deck's face, the waterline's glints (three
shapes at uneven steps), the lift's lantern (dark until the yard is cleared). Not judged again: the
bay's boats sinking through the hoist ride (stills 20 ticks apart do not show it either way).

## Fixes, zone by zone (every mark under 8)

### Lamp lift ride

- **Tiles and edges 7.** Rows 2, 3, 4 and 6.
  1. `shaft-grotto`: one hole only, the mouth. Fill every other see-through pixel in the rock
     above, left and right of it (t ≈ 300–355, screen 175–240, 90–130 and 305–320, 45–105;
     `crops-06-lamplift`, `crops-07-lamplift-shards`).
  2. `shaft-grotto`, rows ≈ 250–383: where the pool was cut out, do not leave its rocks as loose
     islands. Either keep one solid sill of rock under the mouth with a clean ragged foot, or cut
     everything under the mouth's lower lip away (t ≈ 375–420, screen 150–250, 60–170;
     `ride2-arrival-t380-t395`).
  3. Until the art is whole, do not draw the waiting Chief before the grotto's foot has passed his
     head (round 6's ask, lost again when `waitingAfter` and `waitingDrop` went): he must never be
     seen through or under moving rock.
- **Composition 7.5.** Row 5 (and row 7).
  1. Let the lift arrive last. Keep the Cove's picture rising with the rock until the final ticks,
     so the ship comes up from below through the mouth and the stern meets the lift's floor at
     t ≈ 500–520; or, if the Cove must stand in its own place, end the rock's travel by t ≈ 420 and
     shorten the ride to match, so nothing stands still for 100 ticks (`ride2-arrival-t420-t435` to
     `ride2-t480-arrive`).
  2. The Chief waits further down his deck while the lift comes in (world ≈ 6160, not 6115), so the
     hero is not set down 40 px from him behind a rail (`ride2-arrival-t440-t455`).
  3. A hero aboard stands: after the boarding tick his state is idle, whatever key is held (row 7).
- **Environment 7.5.** Row 6.
  1. Give the shaft sides: rock pilasters of `shaft-rock` at screen x ≈ 0–56 and 328–384, darker
     than the back wall, scrolling a little faster than it, so the lift is seen to go down between
     walls (t 70–260; `ride2-t160-t220`).
  2. Break the back wall in two or three places a screen where the masonry has fallen and darker
     rock shows behind it, at a slower scroll.
  3. Six to eight things a screen in place of two to four, never two alike in sight: roots through
     the courses, an iron bracket with a coil of rope, a wet streak under a drip, a bricked-up
     door, a bird's nest, more niches at uneven heights; and bats crossing at t ≈ 150–220, which no
     frame of this round shows.

### Stilt Village

- **Tile map and terrain 7.5.** Row 1.
  1. The boat at world ≈ 1520–1573: paint its whole stern in place of the ruled cut, and stand it
     on something: two props and a cradle down to the water, or its hull set down in the sea beside
     the punts. If its cut end was meant to sit behind the casuarina, move it left until it does at
     every camera from 1285 to 1500 (`join1-cam1344-x1520`, `crops-02`).
  2. Small: move the porch's jar off the lamp, or the lamp out from behind it (world ≈ 1832, row
     10).

Rows 7 to 18 cost no mark on their own, and are the next things the eye finds. Row 7 is seen in
every play and should go with this round's work.

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. Lamp lift arrival: the lift comes to rest last. The Cove rises with the rock to the final
   ticks, or the ride ends when the rock has gone (t ≈ 340–520, row 5).
2. Lamp lift: the waiting Chief is not drawn under or through moving rock (t ≈ 300–420, rows 2 and
   4, with the designer's art), and waits further down his deck (world ≈ 6160).
3. Both rides: a hero aboard stands still; clear his run after the boarding tick (row 7).
4. Lamp lift shaft: side walls and a slower back layer, if the designer's pictures need new layer
   options (t 70–260, row 6).
5. Small, hill: the hoist's rope ends at a jib or a pulley head on the first screen (world ≈ 4553,
   row 8, with the designer), and the punt rests a few rows higher so its hull is whole (row 9).
6. Small, covers: a cover that has thrown its loose part shows itself without it (730, 2112, 3444,
   row 15).
7. Small, cove: the Chief stands and waits, or steps back, when the hero is out of his reach on the
   stern castle (world ≈ 6036, row 18).

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. `shaft-grotto`: every hole but the mouth filled; the pool's leftover rocks made one solid sill
   or cut away (rows 2, 3, 4).
2. The join's boat, world ≈ 1520–1573: a whole stern and something under it (row 1).
3. The shaft: rock pilasters for its sides, breaks in the back wall, three times the dressing, bats
   (t 70–260, row 6).
4. Hoist head: the crane's jib and pulley at the rope's top on the hill's first screen (world ≈
   4553, row 8).
5. Village: the porch's jar and its lamp apart (world ≈ 1832, row 10).
6. Still open from round 6: `pier-far`'s ships on a finer pixel (row 11); the pale upright line by
   the headland out (world ≈ 1427, row 12); the moon's rim on the left mast's right side only (row
   17).
7. Small, beach: the two slabs in the boulders' tan granite with a blue shade under them, not navy
   all over (world ≈ 1100–1228, row 13); the near boulders' light turned to the sun's side (cameras
   339 and 467, row 14).
8. Small, pier life: a darker crab, or a darker patch of tarp under the pale one, on the crates
   (world ≈ 3426, row 16).

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the covers'
  shake, the lift's jolt, the sea's drift, the swell and the beam's sweep were not judged in motion.
- Long fights: raiders were knocked out about a second after they came, and the yard's last wave
  was knocked out as it walked in, so the yard has no frame with four raiders in it.
- The roof walk, the gully and the hollow with the hero in them by his own feet: the hero was set
  on the roof walk by hand; the gully and the hollow were seen from above only.
- The way out through the end door: mission 19 is the last in this build, so the run ends on ALL
  CLEAR where the hero stands; the hero at the door was set there by hand.
- The punts' bob under the hero, the boat raid on the Pier, the swell's tint, and two-player play.
- Set by hand: half health and the fall on the boss; the hero onto the main deck beside him; the
  hero onto the lamp lift standing still (the hoist was boarded running, by held keys); the second
  start's jumps from screen to screen for the close crops.
- Known stand-ins, noted and not scored against: the boss's sprite (brown, in pixels twice the
  game's, the first thing the eye goes to in the Cove) and the announcer's clips.
