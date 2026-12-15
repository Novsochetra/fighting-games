# Koh Rong (mission 19): quality review, round 10

Reviewer: a fresh Fable reviewer who did not build the stage and did not write rounds 1 to 9. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18, in a browser tab of the reviewer's own (closed at the
end). No server was started or stopped, and nothing in the game's code or art was changed.

How it was looked at: the game's own loop was held in that tab and every tick was the game's own
`tick`, called by hand. The hero came out of the entry door (the game's own way in from mission 18)
and walked the road three times with a held key (the whole of it once, then as far as the Hill's
lift and as far as the Cove): he jumped at drops and walls, stopped
before each cover until its raider had leapt, and raiders were knocked out with the game's own
`knockOut` 100 ticks (Beach) or 150 ticks after they came on screen. Every frame was drawn by the
game's own `renderFrame` onto a canvas of the reviewer's at the game's full size (768 by 432). All
five zones were then looked at screen by screen with the camera set by hand (192 px apart), the
first join every 4 px from camera 1490 to 1610, both screen edges counted every 7 px over the
whole road, the hoist ride kept every 15 ticks from 0 to 525, the lamp lift every 10 ticks from 0
to 400 and every 5 ticks from 400 to 515, all thirteen hiding covers recorded from tell to leap
and after, and the boss seen at the start, in his slam, in his spike line, at half health with his
raiders, in a slam after he turns, through his fall, the loot time and ALL CLEAR. Earlier scores
were not carried over.

Shots are in `round-10/` (120 files; the names below are in that folder). `z1…z5-pan-cam<cameraX>`
and `join…-pan-…` are whole frames with the camera set by hand, `…-walk-…` and `…-fight-…` whole
frames from the walks, `amb-z<zone>-x<world x>` a cover from tell to leap and after (eleven cells at
twice the game's pixel), `ride1-sheet-a…c` and `ride2-sheet-a…f` twelve frames of a ride on one
picture (the labels are the ride's ticks), `zoom-01` to `zoom-30` close crops at three to five times
the size, `fx-01`, `fx-02` the same crop some ticks apart. World x is the game's own; a zone's
offset is world x less its left wall (Beach 300, Village 1752, Pier 3204, Hill 4464, Cove 5916).
Screen positions are in the game's pixels (384 by 216).

**Result: FAIL, by one mark. Round 9's failed mark is mended: the strip down the screen's left edge
in the first join is gone, counted and seen. But in the Hill's two sunk places, the gully under
the bridge and the hollow under the slab, the mission's dark raiders stand on a back as dark as
they are and all but vanish; round 9 did not look there. Lighthouse Hill's lighting: 7.5. Every
other mark is 8 or more.**

## Final scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8.5         | 8           | 8              | 8        | 8.5            | 8                    |
| Stilt Village   | 9           | 8.5         | 8.5            | 8        | 8.5            | 8.5                  |
| Long Pier       | 8.5         | 8.5         | 8              | 8.5      | 8.5            | 8.5                  |
| Lighthouse Hill | 8.5         | 8           | 8              | **7.5**  | 8.5            | 8                    |
| The Cove        | 8           | 8           | 8              | 8        | 8              | 8                    |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 8.5         | 8.5         | 8              | 8        | 8.5            | 8               |
| Lamp lift ride | 8           | 8           | 8              | 8        | 8              | 8               |

## Round 9's failed mark, looked at again

**Stilt Village tiles and edges: was 7.5, now 8.5.** The strip is gone.

- Seen: the screen's left 12 px at every 4 px of camera from 1490 to 1610, thirty-one cameras side
  by side (`zoom-02-join1-left-strip-x0-12-cam1490-1610`), and the left 30 px at eight cameras at
  four times the size (`zoom-03-join1-left-x0-30-8-cameras`). The casuarina's leaves run to the
  screen's edge, then the Village's own sky and sea; no column of another picture at any camera.
  The whole frame from the real walk at round 9's worst camera is clean too
  (`join1-walk-cam1514-x1694`).
- Counted, round 9's own way: rows of the screen's 216 on which the first column differs from the
  fifth by more than 40 levels. At cameras 1480 to 1620 it is 42 to 118, the same as the road beside
  it; round 9 counted 175 to 198 there. Every 7 px of camera from 0 to 5916, both screen edges: the
  highest anywhere is 158, and each of the seventeen cameras at 140 or more was looked at or cannot
  be reached in play: ropes of the hanging decks and a post passing the edge
  (`zoom-04-edge-scan-highs-village`), the rest between a ride's two ends.
- What is left at that join is soft and costs nothing: a pale column of the Beach's brighter sea
  20 to 40 px wide lies along the screen's left edge from camera ≈ 1500 to ≈ 1700, fading to the
  right with no edge (`zoom-28-join1-left-80px-5-cameras-nohud`,
  `zoom-27-join1-sky-sea-8-cameras-nohud`). Its brightness falls evenly, 124 to 100 over 20 px.

Round 9's small rows: the grey mark under the lamp lift's lip is gone
(`zoom-30-ride2-lip-left-sky-6-ticks`; the specks there are the lip's drips, and they fall); the
bare sand of the Beach's first two screens now has a driftwood log (world ≈ 452), a pot (≈ 594)
and a shell (≈ 751); the sea's front rock now has a wreck among its shapes (world ≈ 2030); the
lilac band in the Hill's gully is gone; the ship's hull has ribs over its joints. Still as they
were: the sea rock before the two punts, the boat boulders' light, a faint lit edge at world
≈ 5247 (rows 1, 2 and 6 below).

## The new finding: dark raiders in the Hill's two sunk places

The Hill's road has two places below its line: the gully under the rope bridge (world 4816–4928,
floor 48 under the road) and the hollow under the slab (world 5248–5328). Both have the
`back-grotto` wall behind them, near black. The zone's raiders are the darkest in the game: an
assassin hides in every one of its four waves, and a scorpion walks in with the second.

- In both walks a raider ended up down there without being led: an assassin in the hollow
  (`z4-walk-cam5151-x5326`, screen 120, 185), an assassin in the gully
  (`zoom-29-raider-in-dark-assassin-x4868`) and a scorpion in the hollow
  (`zoom-29-raider-in-dark-scorpion-x5279`). The scorpion is a black shape on black: only a rust
  line along its tail shows. The assassin is found by his two pale blades and nothing else.
- Set by hand to see it at the game's own size: `z4-hollow-raiders-set-by-hand-cam5040` (a scorpion
  and an assassin in the hollow, a knife raider on the road above them) and
  `z4-gully-raiders-set-by-hand-cam4700` (an assassin, a scorpion and a grunt in the gully, a
  sentry on the road).
- Counted: the mean brightness of a raider's box (14 by 28 px) against the same box with nobody in
  it. On the road: knife raider 62 on 107, sentry 61 on 101, a gap of 40 and more. In the hollow:
  assassin 24 on 32, scorpion 43 on 60. In the gully: scorpion 27 on 36, assassin 33 on 64. The
  pale grunt reads by colour (`z4-fight-w0-cam4917`, lower right).
- The hero is fine there: his green rim holds in the gully, in the hollow and under the Village's
  roof walk (`zoom-25-hero-in-dark-places`). The Cove met the same trouble on its dark hull and
  mended it by lifting its raiders pale (`z5-phase2-raiders-t+036`); the Hill's sunk places need
  the same care.

A player who drops into the gully for its jar and crate, or is knocked into the hollow, is struck
by something he cannot see. It is 192 px of a 1152 px zone, so the mark falls by half a point and
no more.

## What is good and should not be touched

- The beach's dusk: the sky, the leaning palms, the hauled-up boat with its nets, spirit house and
  crab, the hut, the rock-walled gully and its pool, the tall cracked granite with the sun's shaft
  across it, the two slabs on rock piles with a pool under one, the far headland and its small
  white light, and now things lying in the front sand (`z1-pan-cam0192` to `-cam1152`,
  `zoom-08-…`, `zoom-09-…`, `zoom-10-…`).
- The first join: one casuarina, the day turning to the blue hour behind it, the far village coming
  out of the haze (`join1-pan-cam1344`, `join1-pan-cam1536`).
- The village, still the best zone: far stilt houses in haze, the lit headland and a beam that
  sweeps (`fx-02-…`), the hanging decks under their beam, punts, the roof walk over the low
  landing, lamps that light as the hero comes, the porch, the drying rack, the market stall, glow
  streaks that move on the swell (`fx-01-…`, `z2-pan-cam1728` to `-cam2496`, `zoom-12-…` to
  `zoom-15-…`).
- The second join: the tall stilt house, the sky going to night, the moon coming out from behind
  its roof with no second moon in sight (`zoom-26-join2-sky-8-cameras-nohud`, `join2-pan-cam2880`).
- The pier: the moon and its path on the water, the iron frame under three deck heights, the crane
  and its net, the boat with cabin, sail and lantern in the broken span, pallets on chains, the lit
  lamp post, the barrel stack, the shed, the hoist punt in its slings (`z3-pan-cam3264` to
  `-cam3780`, `zoom-17-…`, `zoom-18-…`, `zoom-19-…`).
- The hoist ride, all of it (table below).
- The hill's road: the giant tree and mist ranges, the fig boulder and its ledge on a rock pillar,
  the bridge with the jar, chest and waterfall under it, the camp and a fire that changes on every
  frame (`zoom-22-hill-campfire-8-frames`), the lighthouse yard, winch and lift, roots and a great
  leaf at the screen's foot (`z4-pan-cam4464` to `-cam5232`, `zoom-20-…`, `zoom-21-…`, `zoom-24-…`).
- The lamp lift's shaft and grotto (table below).
- The Cove: the jungle cliff, masts and furled sails, the moon, the storehouse and its lantern,
  glints along the waterline, spouts on his slam and spike line, the swell lifting the lit crest
  once he turns (`z5-arrive-t+00`, `z5-boss-slam-sheet`, `z5-boss-spikeline-sheet`,
  `z5-half-health-sheet`, `z5-phase2-groundslam-t+38`, `zoom-05-…`, `zoom-06-…`, `zoom-07-…`).
- The ambushes. All thirteen read.

## The two rides, start to arrival

Hoist ride (540 ticks, up; `ride1-sheet-a`, `-b`, `-c`, a frame every 15 ticks):

| Ticks   | What is on screen                                                                                  | Verdict | Shot                               |
| ------- | -------------------------------------------------------------------------------------------------- | ------- | ---------------------------------- |
| wait    | The lantern lit, a gold arrow over the punt                                                        | Clean   | `ride1-wait-cue-cam3780`           |
| 0–75    | The pier, its barrels and shed sink away; glow bursts on the water                                 | Clean   | `ride1-sheet-a`                    |
| 75–165  | The bay of lit boats; the cliff comes in on the right with ferns and vines                         | Clean   | `ride1-sheet-a`                    |
| 180–300 | The cliff, a pine on a ledge, the moon's path on the sea, glow bursting at the cliff's foot, birds | Clean   | `ride1-sheet-b`, `ride1-full-t240` |
| 300–360 | The coast in mist far below, palms, the cliff's flowered edge                                      | Clean   | `ride1-sheet-b`                    |
| 375–435 | Rock on both sides, ferns, a cleft of sky                                                          | Clean   | `ride1-sheet-c`                    |
| 450–480 | The Hill's terrace wall comes down across the screen, the rope before it                           | Clean   | `ride1-full-t470`                  |
| 495–540 | The crane, the yard lamp, the fig boulder, the moon behind the giant tree                          | Clean   | `ride1-full-t535`                  |
| after   | The Hill's first screen, the punt hung before the terrace wall on its crane                        | Clean   | `z4-arrive-t+00`                   |

Lamp lift ride (520 ticks, down; `ride2-sheet-a` to `-f`, a frame every 10 ticks, every 5 from 400):

| Ticks   | What is on screen                                                                                                                | Verdict                                                      | Shot                                              |
| ------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------- |
| wait    | The lantern flares, a gold arrow over the lift                                                                                   | Clean                                                        | `ride2-wait-cue-cam5232`                          |
| 0–60    | The yard, the tower and the winch rise away                                                                                      | Clean                                                        | `ride2-sheet-a`                                   |
| 70–250  | The lined shaft: guide rails, breaks, lit and dark niches, a plank ledge, the counterweight, warm slanted bands, bats at 160–210 | Clean, never two things alike in sight                       | `ride2-sheet-b`, `ride2-full-t150`                |
| 250–300 | The masonry's ragged foot with drips                                                                                             | Clean                                                        | `ride2-full-t300`                                 |
| 300–390 | Solid grotto rock, lantern niches, two mooring rings                                                                             | Clean; the rock is softer than the masonry beside it (row 8) | `ride2-sheet-c`, `-d`                             |
| 390–440 | The grotto's lip with its pale lit rim, the Cove's sky under it, treetops, mast heads, the moon                                  | Clean: no scrap in the sky                                   | `ride2-full-t420`, `zoom-30-…`                    |
| 445–515 | The Chief rises with his deck, standing; the storehouse roof; the lift comes down onto the stern                                 | Clean, one Chief in every frame                              | `ride2-sheet-e`, `-f`, `ride2-full-t450`, `-t505` |
| after   | The Cove's first screen                                                                                                          | Clean                                                        | `z5-arrive-t+00`                                  |

## Doors, ladders, terrain, light, effects

- Entry door (Bokor's door at dusk): flat on the sand, its steps down to the road's line; the hero
  comes out of the dark opening and down them (`z1-entry-sheet`, `zoom-01-entry-door`,
  `z1-pan-cam0000`): pass.
- End door (the keeper's storehouse): on the quay, on the road's own line (184), its steps from
  world 6228 up to the opening; the hero set at the deck's end before them
  (`z5-end-door-hero-set-nohud`, `zoom-05-cove-end-door-quay`): pass.
- No ladder stands anywhere. The steepest thing is the open flight on the stilt house at the second
  join (world ≈ 2960–3010): wide treads each set out from the last, a stringer, a rail and a
  landing, so it reads as plank stairs (`zoom-16-join2-stair-fence-cam2880`). The drying racks have
  four uprights and hang fish; the hanging decks and the Cove's spar are one plank on two ropes.
  Pass.
- Terrain: no zone is flat. Beach: sand, a dune, a gully, boulder terraces at three heights, two
  slabs. Village: boardwalks at two heights, hanging decks, punts, a stair, a roof walk. Pier: three
  deck heights by stairs, a boat with a cabin roof, pallets. Hill: stairs, a terrace, a bridge over
  a gully, a slab over a hollow, the yard. Cove: stern castle, main deck with a hatch well, a spar,
  a pallet, the quay.
- Light: the moon is on the left of the pier, the hoist and the hill and on the right of the Cove,
  and what stands on each screen is lit from its moon's side. The Beach's boat boulders are still
  lit from the wrong side (row 2).
- Effects, counted over one second with nobody on screen (share of pixels that change): the sea
  band 29 to 51 % in the Village, the Pier and the Cove; the Beach's sea 6 to 7 %; the sky band 2
  to 5 % in the Village and the Pier (stars, the beam), 0.3 % on the Hill and none in the Cove
  (row 7).

## Hiding covers, tell to leap

| Cover (world x)      | Tell                        | Rise and leap | Loose part and the cover after     | Shot           |
| -------------------- | --------------------------- | ------------- | ---------------------------------- | -------------- |
| Boat (500)           | crab on the nets            | clean         | fish traps; nets stay              | `amb-z1-x0500` |
| Hut (730)            | crab on the ridge           | clean         | mat; the door stands open and dark | `amb-z1-x0730` |
| Boulder (1240)       | crab on the rock            | clean         | sand                               | `amb-z1-x1240` |
| Fish traps (1902)    | gull, flies off as he stirs | clean         | traps                              | `amb-z2-x1902` |
| Sail (2112)          | gull, flies off             | clean         | sail panel; scraps on the spar     | `amb-z2-x2112` |
| Jars (2222)          | gull, flies off             | clean         | none                               | `amb-z2-x2222` |
| Tarped crates (3444) | pale crab on the tarp       | clean         | tarp; the cage under it            | `amb-z3-x3444` |
| Barrels (3844)       | pale crab on the stack      | clean         | a barrel                           | `amb-z3-x3844` |
| Shed (4004)          | pale crab on the roof       | clean         | none                               | `amb-z3-x4004` |
| Fig boulder (4764)   | fireflies                   | clean         | none                               | `amb-z4-x4764` |
| Lean-to (4984)       | fireflies                   | clean         | its flap, thrown                   | `amb-z4-x4984` |
| Banana clump (5104)  | fireflies                   | clean         | leaves                             | `amb-z4-x5104` |
| Casks (5364)         | fireflies                   | clean         | tarp                               | `amb-z4-x5364` |

Each raider rises over his cover, leaps high and black against the sky, and lands by the hero. The
fireflies are still the faintest tell: four to six yellow specks. They read, just.

## Cut off, floating or broken (every one found)

| #   | Where                                                        | What                                                                                                                                               | Shot                                                |
| --- | ------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| 0   | Hill, the gully (world 4816–4928) and the hollow (5248–5328) | Dark raiders on a dark back (section above). **Costs the mark**                                                                                    | `zoom-29-…` (two), `z4-hollow-…`, `z4-gully-…`      |
| 1   | First join, the two punts, world 1528–1612, rows 180–196     | The sea rock stands before both punts' inner ends and over the 12 px of open sea between them (1564–1576), so it reads as one plank laid on a rock | `zoom-11-join1-punts-rock-cam1500`                  |
| 2   | Beach, the boulders behind the boat, world ≈ 530–600         | Brightest on their upper left, with the sky's glow on their right. The tall granite at 970–1050 is right                                           | `z1-pan-cam0192`, `zoom-09-…`                       |
| 3   | First join, cameras ≈ 1500–1700, screen x 0–40, rows 105–150 | A pale column of the Beach's sea along the screen's left edge. Soft, no edge                                                                       | `zoom-28-…`, `zoom-27-…`                            |
| 4   | Cove, the spar (world 6100–6149) and the pallet (6164–6198)  | Each hangs on ropes that run off the top of the screen with no yard or boom in sight                                                               | `z5-arrive-t+00`, `zoom-06-cove-main-deck-dressing` |
| 5   | Hill, the four fireflies tells                               | Four to six specks; the faintest tell of the three kinds                                                                                           | `amb-z4-x4764`, `amb-z4-x5364`                      |
| 6   | Hill, world ≈ 5247, rows ≈ 150–200                           | A 1 px paler line down the wall's edge where it drops into the hollow: a lit edge on the shaded side. Faint                                        | `zoom-23-hill-slab-hollow-cam5040`                  |
| 7   | Hill and Cove, the sky                                       | Nothing in it moves but fireflies: no drifting mist band, no star that blinks, no sail that stirs                                                  | `z4-pan-cam4848`, `z5-all-clear`                    |
| 8   | Lamp lift, ticks ≈ 290–440                                   | The grotto's rock is painted softer, in bigger pixels, than the sharp masonry on both sides of it                                                  | `ride2-full-t300`, `ride2-full-t420`                |

Nothing is cut off and nothing floats on the road, in either ride or at either door. Rows 1 to 8
cost no mark.

## Fixes, zone by zone (every mark under 8)

### Lighthouse Hill

- **Lighting 7.5.** Row 0: the gully, world 4816–4928, and the hollow, world 5248–5328
  (`zoom-29-raider-in-dark-scorpion-x5279`, `zoom-29-raider-in-dark-assassin-x4868`,
  `z4-hollow-raiders-set-by-hand-cam5040`, `z4-gully-raiders-set-by-hand-cam4700`). Either of
  these alone is enough; both together is best.
  1. Designer: lift the `back-grotto` wall at the height a fighter stands (rows ≈ 150–200 in the
     gully, 136–200 in the hollow) to the moonlit mist-teal of the road's far ranges, or set a lit
     lantern niche in each as the wall under the lamp lift has (world ≈ 5500), so the wall's mean
     brightness behind a fighter is 80 or more (it is 32 to 64 now). Keep the corners dark.
  2. Coder: lift the raiders who stand below the road's line there, the way the Cove lifts its own
     (`raiderTint` in `render/fighters/zone-tint.js`): a pale teal rim or tint for a raider whose
     feet are under the road's line inside the zone's `backs` spans (zone x 352–464 and 784–864).
  3. The test of it: a scorpion and an assassin set in each place differ from the empty wall by 25
     levels or more in mean brightness (now 8 and 9 for the worst two, 17 and 31 for the others).

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. **Hill, world 4816–4928 and 5248–5328: raiders below the road's line lifted off the dark back**
   (row 0; with or in place of the designer's fix 1). Files above.
2. Small, first join: the two punts at world 1528–1564 and 1576–1612 as one deck, or the 12 px
   between them left in sight (row 1, with the designer's fix 2).
3. Small, Hill: the fireflies tell with eight specks, or a blink (row 5).

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. **Hill: `back-grotto` in the gully and the hollow paler at fighter height, or a lit niche in
   each** (row 0; with or in place of the coder's fix 1).
2. Small: the `sea-rocks` piece at the first join (beach zone x 1278) 24 px right or behind the
   punts (row 1).
3. Small: the boat boulders' light turned to the right, world 530–600 (row 2).
4. Small: the Beach's far sea at the first join faded out 100 px sooner, or over 80 px, so no pale
   column lies on the screen's edge (row 3).
5. Small: a yard or a cargo boom on the main mast over world 6100–6200 for the spar and the pallet
   to hang from (row 4).
6. Small: the kit's lit edge off the shaded drop at world ≈ 5247 (row 6).
7. Small: one slow mist band across the Hill's ranges and a few stars that blink over the Cove
   (row 7).
8. Small: the lamp lift's grotto rock redrawn at the masonry's pixel size (row 8).

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the
  covers' shake, the lift's jolt, the sea's drift, the swell and the beam's sweep were judged from
  frames some ticks apart, not in motion.
- Long fights: raiders were knocked out a second and a half to two and a half seconds after they
  came on screen, and the hero's health was kept full.
- The roof walk and the hanging decks with the hero on them: the walk kept to the road and jumped
  the gaps. The hero was set by hand under the roof walk, in the gully and in the hollow.
- The boat raid, the punts' bob, two-player play, and the way out through the end door (mission 19
  is the last in this build, so the run ends on ALL CLEAR).
- The Chief's swipe was not kept, and his spike line was seen only with the hero close, so only
  its first spouts.
- Set by hand: the camera for every `-pan-` and `zoom-` picture; the raiders in the two
  `…-set-by-hand-…` frames (the same thing was seen in the walks without it); the hero's place at
  the end door; half health and the fall on the boss. The lean-to's ambush, the lamp lift's wait
  cue, the two `zoom-29` crops and `zoom-30` come from the second and third walks.
- Known stand-ins, noted and not scored against: the boss's sprite (brass, in pixels twice the
  game's, the first thing the eye goes to in the Cove) and the announcer's clips.
