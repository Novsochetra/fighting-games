# Koh Rong (mission 19): quality review, round 8

Reviewer: a fresh Fable reviewer who did not build the stage and did not write rounds 1 to 7. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18, in a browser tab of the reviewer's own (closed at the
end). No server was started or stopped, and nothing in the game's code or art was changed.

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` and the
game's own `tick`, with the game's own frame loop held still. The hero came out of the entry door
(the game's own way in from mission 18), walked with held keys and jumps to the Cove, and raiders
were knocked out with the game's own `knockOut` one to three seconds after they came. Every frame
was drawn by the game's own `renderFrame` onto a canvas of the reviewer's at the game's full size
(768 by 432) and saved from it. All five zones were walked end to end and then looked at again
screen by screen with the camera set by hand (192 px apart), both joins the same way, the hoist
ride was kept every 20 ticks from tick 0 to the arrival, the lamp lift **every 10 ticks from 0 to
520 and every 5 ticks from 380 to 520**, with twelve of its frames at full size, eleven hiding
covers were recorded from tell to leap (nine kept), and the boss was seen at the start, in his
slam, in his spike line, at half health with his two raiders, in his second phase, through his
fall, the loot time and ALL CLEAR. A second start of the lamp lift (set by hand) gave the waiting
Chief every 6 ticks. Earlier scores were not carried over.

Shots are in `round-8/` (114 files; the names below are in that folder). `z1…z5-cam<cameraX>-x<hero
x>` are whole frames from the walk, `z…-pan-cam<cameraX>` whole frames with the camera set by
hand, `join1-…` and `join2-…` the two joins, `z…-fight-…` frames with raiders, `amb-z<zone>-x<world
x>` a cover from tell to leap (eight cells at twice the size), `ride1-sheet-a…c` and
`ride2-sheet-a…f` nine frames of a ride on one picture (the labels are the ride's ticks),
`ride2-arrival-a…c` the lamp lift's arrival five ticks apart, `ride2-full-t…` whole frames of it,
`crops-01` to `crops-08` close crops at twice the size, `zoom-01` to `zoom-08` at four times. World
x is the game's own; a zone's offset is world x less its left wall (Beach 300, Village 1752, Pier
3204, Hill 4464, Cove 5916). Screen positions are in the game's pixels (384 by 216).

**Result: FAIL. Two marks are under 8, both 7.5, both small to mend. The lamp lift ride's tiles and
edges: its arrival is rebuilt and is clean of holes, shards and second Chiefs, but a dark scrap,
the Cove's own leaf tips turned over, hangs in the open sky under the grotto's lip beside the lift
for a second. Lighthouse Hill's visual effects: the raiders' camp has a fire's glow and halo and
no fire. Every other mark is 8 or more.**

## Final scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8.5         | 8           | 8              | 8        | 8.5            | 8                    |
| Stilt Village   | 9           | 8.5         | 8.5            | 8        | 8.5            | 8                    |
| Long Pier       | 8.5         | 8.5         | 8              | 8.5      | 8.5            | 8.5                  |
| Lighthouse Hill | 8.5         | 8           | **7.5**        | 8        | 8.5            | 8                    |
| The Cove        | 8           | 8           | 8              | 8        | 8              | 8                    |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 8.5         | 8           | 8              | 8        | 8              | 8               |
| Lamp lift ride | 8           | 8           | 8              | 8        | 8              | **7.5**         |

## Round 7's four failed marks, looked at again

**Lamp lift ride: environment was 7.5, now 8; composition was 7.5, now 8; tiles and edges was 7,
now 7.5. Stilt Village tiles: was 7.5, now 8.**

| Ticks   | What is on screen                                                                                                                                                                                                                                              | Verdict                                                   | Shot                                                                     |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- | ------------------------------------------------------------------------ |
| 0–60    | The yard, the tower and the winch rise away; the lift's lantern flares; a hero who boarded running stands                                                                                                                                                      | Clean                                                     | `ride2-sheet-a`, `ride2-full-t000`, `ride2-full-t060`                    |
| 70–260  | A lined shaft between two darker rock sides: six breaks open on colder rock behind, lit and dark niches, a plank ledge, brackets and chain, roots, moss, the counterweight going up, warm slanted bands, five bats crossing at t 150–200                       | Reads as a shaft now. Never two things alike in sight     | `ride2-sheet-b`, `ride2-sheet-c`, `ride2-full-t150`, `-t185`, `-t240`    |
| 260–300 | The masonry's ragged foot with drips, the grotto's blue rock under it between brick sides                                                                                                                                                                      | Clean                                                     | `ride2-sheet-d`, `ride2-full-t300`, `zoom-03-lamplift-shaft`             |
| 300–390 | Solid grotto rock, three lantern niches, two iron mooring rings. No mouth, no hole, no patch of sky                                                                                                                                                            | Clean: round 7's rows 2 and 3 are gone                    | `ride2-sheet-d`, `ride2-sheet-e`, `ride2-full-t380`                      |
| 390–470 | The grotto's one ragged lip comes up the screen with the Cove's own night sky under it, then the cliff's palms, the mast heads and the moon. **A dark scrap like a fish's bones hangs in that sky at the screen's left edge, beside the lift, from t 405–465** | No shard, no loose rock. The scrap is new (row 1 below)   | `ride2-arrival-a`, `ride2-arrival-b`, `ride2-full-t420`, `zoom-02-…-lip` |
| 445–520 | The Chief rises with his deck, far down it (world 6159), under open sky the whole way. One Chief in every frame. The lift is still coming down onto the stern castle at t 500                                                                                  | Mended: the lift arrives last. He is frozen in mid-stride | `ride2-arrival-b`, `ride2-arrival-c`, `ride2-chief-waiting-t470-t512`    |
| after   | The Cove's first screen: the lift on the stern castle, the Chief, the cargo, the quay and the end door                                                                                                                                                         | Clean                                                     | `z5-arrive-t+0`, `z5-arrive-nohud`                                       |

The join's half boat (round 7, row 1) is gone: at cameras 1141 to 1546 the casuarina stands alone
on the strand's end, the change of sky lies behind its trunk at every camera (looked for by
counting upright colour steps down the screen: the only ones are the trunk at world 1489–1496 and
the stilt house's legs), and nothing hangs over the punts (`join1-pan-cam1243`,
`join1-pan-cam1344`, `join1-pan-cam1445`, `crops-02-beach-join1`).

Also seen to be mended: both rides carry a hero who boarded running with a key held as `idle` on
every tick (`ride1-sheet-a`, `ride2-sheet-a`); the hoist's rope ends on the pulley of the new jib,
and the punt's whole hull is on the screen (`ride1-sheet-c`, `z4-arrive-t+30-cam4464`,
`crops-05-hill`); the hut, the sail and the tarped crates show themselves bare after the leap
(`amb-z1-x0730`, `amb-z2-x2112`, `amb-z3-x3444`); the pale crab reads on its dark fold of tarp;
the porch's jar and its lamp are apart (`crops-03-village`); the far ships are at the game's pixel
(`join2-pan-cam2860`); the slabs are the boulders' granite (`zoom-07-platforms`); no pale line by
the headland or down the left mast.

## What is good and should not be touched

- The beach's dusk: the sky, the leaning palms, the hauled-up boat and its nets, the hut, the
  rock-walled tidepool gully with its turtle, the boulder terraces, the two slabs on their rock
  piles with the pool under them (`z1-pan-cam0300`, `z1-pan-cam0684`, `z1-pan-cam0876`).
- The first join: one tree, and the day turns to the blue hour behind it (`join1-pan-cam1243`).
- The village, still the best zone: far stilt houses in haze, the lit headland and its turning
  beam, the hanging decks on their rope rings, punts, the roof walk over the low landing with its
  own lamp under it, the sail and the jars, the market stall, lamps with halos and pools on the
  boards, the glow on the swell (`z2-pan-cam1752`, `z2-pan-cam2136`, `z2-pan-cam2328`,
  `z2-fight-market-cam2520`, `crops-03-village`).
- The second join's tall stilt house and the moon coming out from behind its thatch
  (`join2-pan-cam2740`, `join2-pan-cam2860`).
- The pier: the moon and its glitter path, the iron frame, the crane and its net of coconuts, the
  boat with its cabin and furled sail in the broken span, the pallets on chains, the lamp post, the
  barrel stack, the shed (`z3-pan-cam3204`, `z3-pan-cam3396`, `z3-pan-cam3588`, `crops-04-pier`).
- The hoist ride, all of it: the pier sinking away, the bay of lit boats, the glow bursting at the
  cliff's foot, ferns and a pine on the rock, the coast in mist, the cleft, the Hill coming down
  with the crane's jib and the rope on its wheel (`ride1-sheet-a`, `-b`, `-c`).
- The hill: the giant tree and the mist ranges, the fig boulder, the bridge over the gully with the
  store, the jar and the waterfall under it, the hollow under the slab, the lighthouse yard, the
  dark roots and leaves at the screen's foot (`z4-pan-cam4656`, `z4-pan-cam5040`,
  `ride2-wait-cue-cam5232`, `crops-05-hill`).
- The new shaft and grotto of the lamp lift (rows above).
- The Cove's picture: the jungle cliff and its arch, the masts and furled sails, the moon, the
  storehouse on the quay, the glints along the waterline, the swell in the second phase
  (`z5-arrive-nohud`, `z5-phase2-full-b`, `crops-08-cove`).
- The ambushes. All nine kept read: a tell (crab, gull that flies off, fireflies), a rise over the
  cover, a high leap black against the sky, a loose part, and the cover left bare.

## Doors, ladders, terrain, light

- Entry door (Bokor's door at dusk): flat on the sand, its steps down to the road's line
  (`crops-01-entry-door`, `z1-cam0000-x0106`): pass.
- End door (the keeper's storehouse): on the quay, its steps down to the quay's line; the hero
  stands at their foot on that line (`z5-end-door-hero-set-nohud`, `crops-08-cove`): pass.
- No ladder stands anywhere. The open flights on the stilt houses (first join, village cameras
  1752, 2136 and 2328, the tall house of the second join) each have stringers, treads that step
  sideways as they go down, a rail and a landing, and read as stairs at four times the size
  (`zoom-05-stairs-fire`): pass.
- Terrain: no zone is flat. Beach: sand, a dune, a gully, boulder terraces at three heights, two
  slabs. Village: boardwalks at two heights, hanging decks, punts, a stair, a roof walk. Pier:
  three deck heights by stairs, a low landing, a boat with a cabin roof, pallets, crate steps.
  Hill: a stair of three treads, a terrace, a bridge over a gully, a second stair, a slab over a
  hollow, the yard. Cove: stern castle, main deck with a hatch well, a spar, a pallet, the quay.
- Light: the moon is on the left of the pier, the hoist and the hill and on the right of the Cove,
  and what stands on each screen is lit from its moon's side (the lighthouse tower, the headland,
  the storehouse). On the beach the sky's glow is on the right and the headland at world ≈ 1350–1440
  and the boulders behind the boat carry their brightest faces on the left (row 8 below, small).

## Hiding covers, tell to leap

| Cover (world x)      | Tell                        | Rise and leap | Loose part and the cover after       | Shot               |
| -------------------- | --------------------------- | ------------- | ------------------------------------ | ------------------ |
| Boat (500)           | crab on the nets, a glint   | clean         | fish traps; nets stay                | `amb-z1-x0500`     |
| Hut (730)            | crab on the ridge           | clean         | mat; the door stands open and dark   | `amb-z1-x0730`     |
| Fish traps (1902)    | gull, flies off as he stirs | clean         | traps                                | `amb-z2-x1902`     |
| Sail (2112)          | gull, flies off             | clean         | sail panel; torn scraps on the spar  | `amb-z2-x2112`     |
| Jars (2222)          | gull                        | clean         | none                                 | `amb-z2-x2222`     |
| Tarped crates (3444) | pale crab on the dark fold  | clean         | tarp; the cage and sacks under a lid | `amb-z3-x3444`     |
| Barrels (3844)       | pale crab on the stack      | clean         | a barrel                             | `amb-z3-x3844`     |
| Fig boulder (4764)   | fireflies                   | clean         | none                                 | `amb-z4-x4764`     |
| Banana clump (5104)  | fireflies                   | clean         | leaves                               | `amb-z4-x5104`     |
| Lean-to (4984)       | (third wave, not recorded)  | seen, clean   | a frame, thrown                      | `z4-cam4922-x5101` |

The boulder (1240), the shed (4004) and the casks (5364) leapt in the walk and were not kept. No
fighter is hidden on the road: the hero's green rim holds on the night decks, under the roof walk
and in front of the lift's lantern. In the Cove the dark raiders are still hard to pick out
against the stern's rail and the Chief's legs (`z5-phase2-full-a`, `z5-half-health-t000-200`).

## Cut off, floating or broken (every one found)

| #   | Where                                                                                 | What                                                                                                                                                                                                                                                                                                                                                           | Shot                                                                                  |
| --- | ------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| 1   | Lamp lift, t ≈ 405–465, screen x 0–30, in the sky band 10–25 rows under the lip       | A dark shape like a fish's bones, 30 by 12, beside the lift's deck. It is the Cove's far plate: `back-cove.png` has the cliff's leaf tips in its rows 9–18 at x 0–13, the plate is set 18 rows down with those rows turned over above it, and the ride lays them on again under the lip. Its lower half also sits in the Cove's top left corner, under the HUD | `ride2-full-t420`, `ride2-full-t450`, `zoom-02-lamplift-lip`, `zoom-04-cove-top-rows` |
| 2   | Hill, the camp, world ≈ 5034 (zone x 570), rows 130–150                               | The fire's amber pool lies on bare grass and its halo hangs in the air over it; there is no fire: no logs, no flame, in a fresh start, after the fight and over 60 ticks. The camp's rack stands 20 px left of the glow (world ≈ 5005–5020). The Hill's spec has no `campfires`, though its own comment speaks of "the camp's fire at 570"                     | `zoom-06-campfire-8-frames`, `zoom-08-campfire-fresh`, `z4-pan-cam4848`, `crops-05`   |
| 3   | Lamp lift, t ≈ 445–520, the Chief, world 6159                                         | He waits in his `walk` state and is not stepped: one mid-stride pose, a leg lifted, for 75 ticks, then walks. Known stand-in sprite apart, a waiting boss should stand                                                                                                                                                                                         | `ride2-chief-waiting-t470-t512`, `ride2-arrival-c`                                    |
| 4   | Lamp lift, t ≈ 380–450, screen x ≈ 30, 64, 300, 344, 20–35 rows over the lip          | The sea's "caustics" are four pale flat rings on the brick side columns: ripples on a wall                                                                                                                                                                                                                                                                     | `ride2-full-t420`, `zoom-02-lamplift-lip`                                             |
| 5   | Village, first screen, camera 1752, screen x 0–14, rows 107–182 (world 1752–1766)     | A plain pale band 14 px wide between the screen's edge and the porch house's wall: the far sea in a sliver, ruled by the wall                                                                                                                                                                                                                                  | `z2-pan-cam1752`, `zoom-01-village-left-edge`                                         |
| 6   | Hill, the fig boulder's ledge, world 4720–4768, row 112                               | A bare block of turf and stone 48 by 16 hangs off the boulder's shoulder with nothing under it                                                                                                                                                                                                                                                                 | `zoom-07-platforms`, `z4-pan-cam4656`                                                 |
| 7   | Village and Pier, the sea's front band, every screen                                  | The same dark two-humped rock at the screen's foot: camera 1752 at screen x 310, 1944 at 67, 2136 at 265, 3204 at 300, 3396 at 50, 3588 at 235                                                                                                                                                                                                                 | `z2-pan-cam2136`, `z3-pan-cam3204`, `crops-06-misc`                                   |
| 8   | Beach, the headland (world ≈ 1350–1440) and the boulders behind the boat (camera 300) | Brightest on their left faces, with the sky's glow on the right                                                                                                                                                                                                                                                                                                | `z1-pan-cam1068`, `crops-02-beach-join1`, `zoom-07-platforms`                         |
| 9   | Cove, the second phase                                                                | The two raiders that come as he turns are near black on the dark stern and hull                                                                                                                                                                                                                                                                                | `z5-phase2-full-a`, `z5-half-health-t000-200`                                         |
| 10  | Hill, first screen, world ≈ 4504–4590, rows 176–210                                   | The punt's hull hangs over the face of the terrace wall, its deck level with the turf. Reads as hung in front of the wall                                                                                                                                                                                                                                      | `z4-arrive-t+30-cam4464`, `crops-06-misc`                                             |
| 11  | Village camera 1752, Pier camera 3396, screen row 6                                   | The beams the hanging decks and pallets hang from end in the air at both ends, half behind the HUD                                                                                                                                                                                                                                                             | `z2-pan-cam1752`, `z3-pan-cam3396`, `zoom-01-village-left-edge`                       |

## Fixes, zone by zone (every mark under 8)

### Lamp lift ride

- **Tiles and edges 7.5.** Row 1.
  1. `back-cove.png`: make rows 0–18 plain sky from x 0 to x 30 (take the cliff's leaf tips down
     under row 18), so nothing of the Cove is turned over above it, in the ride's sky band (t
     405–465, screen x 0–30; `zoom-02-lamplift-lip`) or in the Cove's own top left corner
     (`zoom-04-cove-top-rows`).
  2. Or, in code, lay the sky above an arriving zone from rows that are known to be plain (a
     `plainRows` on the plate's scene entry) in place of the plate's `offsetY` strip.
- Small, with it: row 3 (the Chief stands while he waits) and row 4 (a soft cyan wash along the
  lip's rim in place of the four rings).

### Lighthouse Hill

- **Visual effects 7.5.** Row 2.
  1. Give the camp its fire at zone x 570 (world 5034, row 152): the engine's own campfire
     (`campfires: [570]` on the Hill's spec, as the plan's table asks: "burns whoever is thrown
     into it") or a painted ring of stones and logs with the `flame-0…3` frames over it.
  2. Stand the camp's rack (the piece at zone x ≈ 540–555) over the fire, or move the pool and halo
     (`pool-ember`, `halo-ember` at 570) under the rack, so glow, flame and pot are one thing
     (`zoom-06-campfire-8-frames`).

Rows 3 to 11 cost no mark on their own. Row 3 is seen in every play.

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. Hill: the camp's fire burns. `campfires: [570]` on `LIGHTHOUSE_HILL` (world 5034), or wire the
   designer's fire piece if it is to be painted (row 2).
2. Lamp lift: the waiting Chief is put on his deck in `idle`, `vx` 0, and is stepped, or at least
   posed standing, while he rises (t 445–520, world 6159, row 3).
3. Lamp lift, only if the designer does not repaint the plate: `drawSkyAbove` lays plain rows only
   (row 1).
4. Small, Cove: a paler tint or a moon rim on the two turn raiders, with the designer's scene
   `enemyTint` (row 9).

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. `back-cove.png`: rows 0–18 plain sky at x 0–30 (row 1).
2. Hill camp: the fire's stones, logs and flame at zone x 570 if it is painted, and the rack, the
   pool and the halo brought onto one spot (row 2).
3. Lamp lift air: the four `ring-thin` / `ring-soft` lights on the brick columns become a soft wash
   on the lip's rim, or go (row 4).
4. Small, village: the porch house 14 px left, or a pile and a net in the sliver (world 1752–1766,
   row 5).
5. Small, hill: a root or a rock bracket under the fig boulder's ledge (world 4720–4768, row 6).
6. Small: a second shape for the sea's front rock, or one in three taken out (row 7); the
   headland's and the boat boulders' light turned to the right (row 8); short posts or a rope up
   off the screen at the hanging beams' ends (row 11).

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the covers'
  shake, the lift's jolt, the sea's drift, the swell and the beam's sweep were not judged in motion.
- Long fights: raiders were knocked out one to three seconds after they came; the yard has a frame
  with three raiders, none with four.
- The roof walk, the hanging decks, the gully and the hollow with the hero in them by his own feet:
  all were seen without him or from the road.
- The Chief at the end of his deck with the hero on the stern castle (round 7, row 18), the boat
  raid, the punts' bob, and two-player play.
- The way out through the end door: mission 19 is the last in this build, so the run ends on ALL
  CLEAR where the hero stands; the hero at the door was set there by hand.
- Three covers' leaps (boulder 1240, shed 4004, casks 5364) were played and not kept.
- Set by hand: half health and the fall on the boss; the hero at the end door; the second start of
  the lamp lift (the mission reset, the Hill's exit opened and the hero stood on the lift) for the
  waiting Chief's frames; the camera for every `-pan-`, `crops-` and `zoom-` picture.
- Known stand-ins, noted and not scored against: the boss's sprite (brass, in pixels twice the
  game's, the first thing the eye goes to in the Cove) and the announcer's clips.
