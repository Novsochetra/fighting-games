# Koh Rong (mission 19): quality review, round 9

Reviewer: a fresh Fable reviewer who did not build the stage and did not write rounds 1 to 8. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18, in a browser tab of the reviewer's own (closed at the
end). No server was started or stopped, and nothing in the game's code or art was changed.

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` and the
game's own `tick`, with the game's own loop held in pause between the reviewer's ticks. The hero
came out of the entry door (the game's own way in from mission 18) and walked the whole road with
held keys and jumps; raiders were knocked out with the game's own `knockOut` a second and a half
after they came on screen. Every frame was drawn by the game's own `renderFrame` onto a canvas of
the reviewer's at the game's full size (768 by 432). All five zones were walked end to end and then
looked at again screen by screen with the camera set by hand (192 px apart), both joins the same
way, the hoist ride was kept every 20 ticks from 0 to 540, the lamp lift every 10 ticks from 0 to
520 and every 5 ticks from 400 to 515, thirteen hiding covers were recorded from tell to leap and
after, and the boss was seen at the start, in his spike line, in his slam, at half health with his
raiders, in a slam in the swell, through his fall, the loot time and ALL CLEAR. Earlier scores were
not carried over.

Shots are in `round-9/` (120 files; the names below are in that folder). `z1…z5-pan-cam<cameraX>`
are whole frames with the camera set by hand, `z…-walk-…` and `z…-fight-…` whole frames from the
walk, `join1-…` and `join2-…` the two joins, `amb-z<zone>-x<world x>` a cover from tell to leap
(nine cells at twice the game's pixel), `ride1-sheet-a…c` and `ride2-sheet-a…f` nine frames of a
ride on one picture (the labels are the ride's ticks), `ride2-arrival-a`, `-b` the lamp lift's
arrival five ticks apart, `zoom-01` to `zoom-28` close crops at four to ten times the size. World x
is the game's own; a zone's offset is world x less its left wall (Beach 300, Village 1752, Pier
3204, Hill 4464, Cove 5916). Screen positions are in the game's pixels (384 by 216).

**Result: FAIL, by one mark. Round 8's two failed marks are both mended: the Hill's camp has a real
fire, and the lamp lift's dark scrap is gone. But the first join has a seam no earlier round
caught: for 75 px of camera travel, as the hero steps onto the Village's first boardwalk, a strip
of another picture 1 to 3 px wide stands down the whole left edge of the screen. It is in round 8's
own shots too. Stilt Village's tiles and edges: 7.5. Every other mark is 8 or more.**

## Final scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8.5         | 8           | 8              | 8        | 8.5            | 8                    |
| Stilt Village   | 9           | 8.5         | 8.5            | 8        | 8.5            | **7.5**              |
| Long Pier       | 8.5         | 8.5         | 8              | 8.5      | 8.5            | 8.5                  |
| Lighthouse Hill | 8.5         | 8           | 8              | 8        | 8.5            | 8                    |
| The Cove        | 8           | 8           | 8              | 8        | 8              | 8                    |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 8.5         | 8.5         | 8              | 8        | 8.5            | 8               |
| Lamp lift ride | 8           | 8           | 8              | 8        | 8              | 8               |

## Round 8's two failed marks, looked at again

**Lighthouse Hill visual effects: was 7.5, now 8.** The camp has its fire at world 5034: a ring of
stones, logs, a flame that changes on every one of eight frames five ticks apart, a wisp of smoke
and sparks, with the amber pool under it and the halo round it (`zoom-14-hill-campfire-8-frames`,
`z4-pan-cam4848`). It is the engine's own fire: a raider thrown into it burns
(`amb-z4-x5104`, last cell). The lean-to stands beside it, so glow, flame and camp are one thing.

**Lamp lift tiles and edges: was 7.5, now 8.**

| Ticks   | What is on screen                                                                                                                             | Verdict                                  | Shot                                              |
| ------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- | ------------------------------------------------- |
| 0–60    | The yard, the tower and the winch rise away; the lantern flares; the hero stands                                                              | Clean                                    | `ride2-sheet-a`, `ride2-full-t000`                |
| 70–260  | The lined shaft between darker rock sides: breaks, lit and dark niches, a plank ledge, the counterweight, warm slanted bands, bats at 150–190 | Clean, never two things alike in sight   | `ride2-sheet-b`, `-c`, `ride2-full-t150`          |
| 260–390 | The masonry's ragged foot with drips, then solid grotto rock, lantern niches, two mooring rings                                               | Clean                                    | `ride2-sheet-d`, `-e`, `ride2-full-t300`          |
| 390–460 | The grotto's lip comes up with the Cove's sky under it, then the cliff's palms, the mast heads, the moon                                      | The dark scrap is gone (see below)       | `ride2-arrival-a`, `ride2-full-t420`, `zoom-20-…` |
| 445–520 | The Chief rises with his deck, standing at ease and breathing; one Chief in every frame; the lift comes down last onto the stern castle       | Mended: he no longer hangs in mid-stride | `ride2-chief-waiting`, `ride2-arrival-b`          |
| after   | The Cove's first screen                                                                                                                       | Clean                                    | `z5-arrive-t+00`, `z5-arrive-nohud`               |

The 30 by 12 dark shape under the lip is gone. What is left of it is a grey mark 3 px wide and 8
tall at screen x ≈ 28, in the open sky from t ≈ 405 to 455 (`zoom-20-ride2-lip-left-sky`, the
"S" beside the lift's left chain in cells t425 and t440; `ride2-full-t420` at screen 28, 162). It
is the plate's top rows 0 to 3 at x ≈ 27–30, turned over above it (`zoom-26-cove-top-left-rows-nohud`,
the olive speck on the top row). It is faint, a fortieth of the old scrap, and costs no mark; the
designer should still clear it. The four rings on the brick columns are gone, and the Chief waits
in `idle`.

## The new finding: a strip down the screen's left edge in the first join

From camera 1512 to 1585 (the hero at world ≈ 1675 to 1750, stepping off the second punt and
standing on the Village's first boardwalk, where its first crate is) the screen's left columns show
a strip of a different picture from top to bottom: 3 px wide at camera 1512–1516, 2 px at
1520–1552, 1 px at 1556–1584, gone at 1588. It is olive and brown in the sky rows and dark with
pale bars in the sea rows, against the bright teal sea beside it
(`zoom-28-join1-left-strip-x0-30`, eight cameras side by side; `zoom-05-join1-left-seam-cam1514`;
`join1-walk-cam1514-x1694`, a whole frame from the real walk; `join1-pan-cam1546`).

- It is counted, not guessed: on 175 to 198 of the screen's 216 rows the first column differs from
  the fifth by more than 40 levels at every camera from 1519 to 1582, and at no other stretch of
  the road (every 7 px of every camera the road can reach from 0 to 5916 was checked, both screen edges).
- It is not the reviewer's canvas: round 8's own `join1-pan-cam1546.png` and
  `join1-walk-cam1519-x1699.png` carry the same strip (there with the dusk sky's purple in it).
- It closes at about 1 px for every 32 px the camera moves, a far layer's drift, not the road's. So
  it reads as the Village's far plate or layer starting 1 to 3 px in from the screen's edge at the
  soft cut, with the Beach's picture left showing in the gap.
- A player who stops at that crate (world ≈ 1700) holds it on screen for as long as he stands.

The second join has no such strip (`join2-pan-cam2740` to `-cam3100`).

## What is good and should not be touched

- The beach's dusk: the sky, the leaning palms, the hauled-up boat and its nets, the hut, the
  rock-walled gully and its pool, the tall granite, the two slabs on rock piles with a pool under
  one, the far headland with its small white light (`z1-pan-cam0300`, `-cam0684`, `-cam0876`,
  `zoom-01-beach-headland-cam1068`, `zoom-03-…`).
- The first join's idea: one casuarina, the day turning to the blue hour behind it, the stilt
  house and the far village coming out of the haze (`join1-pan-cam1243`, `-cam1344`).
- The village, still the best zone: far stilt houses in haze, the lit headland and its beam, the
  hanging decks on rope rings under a beam that now runs off the screen on posts, punts, the roof
  walk over the low landing with a lamp under it, the porch table with its jar and lamp, the
  market stall, the plankton streak on the swell (`z2-pan-cam1752`, `-cam2136`, `-cam2520`,
  `zoom-07-…`, `zoom-08-…`, `zoom-09-…`, `zoom-10-…`).
- The pier: the moon, the iron frame under three deck heights, the crane and its net of coconuts,
  the boat with cabin and furled sail in the broken span, pallets on chains, the lamp post, the
  barrel stack, the shed, the hoist punt in its slings with the lantern and the arrow
  (`z3-pan-cam3204` to `-cam3780`, `zoom-12-pier-boat-span-cam3588`, `zoom-13-…`).
- The hoist ride, all of it: the pier sinking away, the bay of lit boats, glow bursting at the
  cliff's foot, ferns and a pine on the rock, the coast in mist, the Hill coming down with its
  crane (`ride1-sheet-a`, `-b`, `-c`, `ride1-full-t240`, `-t470`, `-t530`).
- The hill: the giant tree and mist ranges, the fig boulder and its ledge now on a rock pillar,
  the bridge over the gully with the jar, crate and waterfall under it, the camp and its fire, the
  hollow under the slab, the lighthouse yard and winch, dark roots and leaves at the screen's foot
  (`z4-pan-cam4464` to `-cam5232`, `zoom-15-…` to `zoom-19-…`).
- The lamp lift's shaft and grotto (table above).
- The Cove's picture: the jungle cliff, the masts and furled sails, the moon, the storehouse and
  its lantern, glints along the waterline, spouts on his slam and spike line, the swell lifting the
  lit crest once he turns (`z5-arrive-nohud`, `z5-boss-slam-sheet`, `z5-phase2-slam-full`,
  `zoom-22-…`, `zoom-23-…`).
- The ambushes. All thirteen read: a tell, a rise over the cover, a high leap black against the
  sky, a loose part, and the cover left bare.

## Doors, ladders, terrain, light, fighters

- Entry door (Bokor's door at dusk): flat on the sand, its steps down to the road's line; the hero
  comes out of the dark opening and down them (`z1-entry-sheet`, `z1-entry-after`): pass.
- End door (the keeper's storehouse): on the quay, its steps down to the quay's line; the hero
  stands at their foot on that line (`z5-end-door-hero-set-nohud`, `zoom-22-cove-end-door-quay`):
  pass.
- No ladder stands anywhere. The open flights on the stilt houses have stringers, treads, a rail
  and a landing (`zoom-08-village-roofwalk-stair-cam2136`, `join2-pan-cam2860`): pass.
- Terrain: no zone is flat. Beach: sand, a dune, a gully, boulder terraces at three heights, two
  slabs. Village: boardwalks at two heights, hanging decks, punts, a stair, a roof walk. Pier:
  three deck heights by stairs, a boat with a cabin roof, pallets, crate steps. Hill: stairs, a
  terrace, a bridge over a gully, a slab over a hollow, the yard. Cove: stern castle, main deck
  with a hatch well, a spar, a pallet, the quay.
- Light: the moon is on the left of the pier, the hoist and the hill and on the right of the Cove,
  and what stands on each screen is lit from its moon's side. On the beach the boulders behind the
  boat are still brightest on their left with the sky's glow on their right (row 5 below, small).
- Fighters: none is hidden on the road. The hero's green rim holds on the night decks, under the
  roof walk and before the lift's lantern (`z2-walk-cam2128-x2305`, `z4-walk-cam4964-x5141`). The
  Cove's turn raiders now come pale and red and read against the stern (`z5-phase2-raiders-full`,
  `z5-phase2-slam-full`): round 8's row 9 is mended.

## Hiding covers, tell to leap

| Cover (world x)      | Tell                        | Rise and leap | Loose part and the cover after     | Shot                  |
| -------------------- | --------------------------- | ------------- | ---------------------------------- | --------------------- |
| Boat (500)           | crab on the nets            | clean         | fish traps; nets stay              | `amb-z1-x0500`        |
| Hut (730)            | crab on the ridge           | clean         | mat; the door stands open and dark | `amb-z1-x0730`        |
| Boulder (1240)       | crab on the rock            | clean         | sand                               | `amb-z1-x1240`        |
| Fish traps (1902)    | gull, flies off as he stirs | clean         | traps                              | `amb-z2-x1902`        |
| Sail (2112)          | gull, flies off             | clean         | sail panel; scraps on the spar     | `amb-z2-x2112-byhand` |
| Jars (2222)          | gull                        | clean         | none                               | `amb-z2-x2222`        |
| Tarped crates (3444) | pale crab on the tarp       | clean         | tarp; the cage under it            | `amb-z3-x3444`        |
| Barrels (3844)       | pale crab on the stack      | clean         | a barrel                           | `amb-z3-x3844`        |
| Shed (4004)          | pale crab on the roof       | clean         | none                               | `amb-z3-x4004`        |
| Fig boulder (4764)   | fireflies                   | clean         | none                               | `amb-z4-x4764`        |
| Lean-to (4984)       | fireflies                   | clean         | its flap, thrown                   | `amb-z4-x4984`        |
| Banana clump (5104)  | fireflies                   | clean         | leaves                             | `amb-z4-x5104`        |
| Casks (5364)         | fireflies                   | clean         | tarp                               | `amb-z4-x5364`        |

The fireflies are the faintest tell: four yellow specks over the cover. They read, just.

## Cut off, floating or broken (every one found)

| #   | Where                                                                   | What                                                                                                                                                              | Shot                                                                 |
| --- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| 1   | First join, camera 1512–1585, screen x 0–2, every row (world 1512–1587) | A strip of another picture 1 to 3 px wide down the screen's left edge (section above). **Costs the mark**                                                         | `zoom-28-…`, `zoom-05-…`, `join1-walk-cam1514-x1694`                 |
| 2   | Lamp lift, t ≈ 405–455, screen x ≈ 28, in the sky under the lip         | A grey mark 3 by 8, the last of round 8's scrap: `back-cove.png` rows 0–3 at x ≈ 27–30                                                                            | `zoom-20-…`, `zoom-26-…`, `ride2-full-t420`                          |
| 3   | First join, the two punts, world 1560–1600, rows 180–196                | The sea rock stands in front of both punts' inner ends, so they read as two planks laid on a rock, not boats                                                      | `zoom-06-join1-punts-rock-cam1344`                                   |
| 4   | Village and Pier, the sea's front band, every screen                    | The same dark two-humped rock at the screen's foot (round 8's row 7, still there)                                                                                 | `z2-pan-cam1752`, `-cam2136`, `z3-pan-cam3396`, `-cam3780`           |
| 5   | Beach, the boulders behind the boat, world ≈ 530–600                    | Brightest on their upper left, with the sky's glow on their right (round 8's row 8, still there). The tall granite at 970–1050 is right: warm on its right edges  | `z1-pan-cam0300`, `zoom-04-…`, `zoom-03-…`                           |
| 6   | Beach, cameras 300–500, rows 185–216                                    | The sand in front of the road is a bare band on the first two screens: strata only, nothing standing in it                                                        | `z1-pan-cam0300`, `z1-pan-cam0492`                                   |
| 7   | Village, camera 2136: lamps at world 2258, 2351, 2393, 2456             | Four halos of one size and one strength on a single screen; side by side they read as stamped discs                                                               | `z2-pan-cam2136`, `zoom-08-…`                                        |
| 8   | Hill, the gully's back, world 4816–4928, rows ≈ 176–190                 | A pale lilac blotched band along the foot of the grotto wall, softer than everything round it and off the zone's teal                                             | `zoom-16-hill-bridge-gully-cam4656`, `zoom-15-…`                     |
| 9   | Hill, world ≈ 4815 and ≈ 5247, rows ≈ 150–200                           | A 1 px pale line down the wall's edge where it drops into the gully and the hollow: a lit edge on the shaded side                                                 | `zoom-15-…`, `zoom-17-hill-slab-hollow-cam5040`                      |
| 10  | Cove, under the lamp lift, world 5928–6032, rows 169–183                | A darker block with straight ends lies on the stern's planks under the lift; further on, the hull's planks change shade at straight joints under each deck height | `zoom-24-cove-stern-lift`, `zoom-23-…`, `z5-end-door-hero-set-nohud` |

Mended since round 8 and seen: the camp's fire (row 2 there), the waiting Chief (3), the rings on
the brick (4), the pale sliver at the Village's left edge (5: `zoom-27-village-left-edge-cam1752`),
the fig boulder's ledge (6), the turn raiders (9), the hanging beams' ends (11:
`zoom-10-village-hang-beam-cam1752`). The punt before the Hill's terrace wall (10) is as it was
and reads as hung there on its crane (`zoom-19-hill-arrival-crane-punt-cam4464`).

## Fixes, zone by zone (every mark under 8)

### Stilt Village

- **Tile map and terrain (edges) 7.5.** Row 1: world 1512–1587, the first join, on the Village's
  road in (`zoom-28-join1-left-strip-x0-30`, `join1-walk-cam1514-x1694`).
  1. Find which side leaves the gap. The strip closes at a far layer's drift (1 px in 32), so look
     first at where the Village's plate and far layers start at the Beach's soft cut:
     `drawZonePlates` / `drawCutPair` in `render/scene/zone-plates.js`, `layerTiles` in
     `zone-scenes.js`, and `insideCut` / `drawFaded` in `zone-cut.js` and `soft-cut.js` (the
     Beach's `cutAt` and `cutBlend`). The Village's side must cover the screen from column 0 once
     the Beach's side has faded out.
  2. Or end the Beach's side early: draw nothing of a scene whose kept width on the screen is
     under 4 px.
  3. Lock it with a regression test: at cameras 1500 to 1600 the first screen column of the
     recorded picture is drawn by the same scene as the fifth.

Rows 2 to 10 cost no mark on their own.

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. **First join, world 1512–1587: no strip at the screen's left edge** (row 1; the only fix the
   pass needs). Files above. Add the test.
2. Small, Cove: if the dark block under the lamp lift (world 5928–6032, rows 169–183) is the
   carrier's or the stern castle's fill and not painted, soften or drop it (row 10).

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. Small: `back-cove.png`, rows 0–3 at x ≈ 27–30: plain sky (row 2).
2. Small: the `sea-rocks` piece at the first join (beach zone x 1278) 24 px right or behind the
   punts, so both punts show their whole hulls (row 3).
3. Small: a second shape for the sea's front rock, or one in three taken out (row 4).
4. Small: the boat boulders' light turned to the right (row 5).
5. Small: two or three low front pieces on the beach's first two screens, world 320–760: a
   driftwood log, a grass tuft, a coil of rope (row 6).
6. Small: the Village's halos at world 2258–2456 in two sizes or two strengths (row 7).
7. Small: `back-grotto` in the Hill's gully: its foot in the wall's own teal-grey at the game's
   pixel (row 8); the kit's lit edge off the two shaded drops at world ≈ 4815 and ≈ 5247 (row 9).
8. Small: one shade for the ship kit's hull planks across the deck heights, or a rib painted over
   each joint (row 10).

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the
  covers' shake, the lift's jolt, the sea's drift, the swell and the beam's sweep were not judged
  in motion.
- Long fights: raiders were knocked out a second and a half after they came on screen.
- The roof walk, the hanging decks, the gully and the hollow with the hero in them: the walk kept
  to the road and jumped the gaps.
- The boat raid, the punts' bob, two-player play, and the way out through the end door (mission 19
  is the last in this build, so the run ends on ALL CLEAR).
- The Chief's swipe was seen and its frames were not kept.
- Set by hand: the hoist ride's clock put back to 0 after the hero boarded (its first 185 ticks
  had run unrecorded), so its first shake was not seen; the sail's raider (the game's own
  `hideBehind`, the hero stood at world 1940 and walked up); the hero's place on the ship's deck
  for the slam frames and at the end door; half health and the fall on the boss; the camera for
  every `-pan-` and `zoom-` picture.
- Known stand-ins, noted and not scored against: the boss's sprite (brass, in pixels twice the
  game's, the first thing the eye goes to in the Cove) and the announcer's clips.
