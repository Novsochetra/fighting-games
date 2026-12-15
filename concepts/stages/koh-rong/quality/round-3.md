# Koh Rong (mission 19): quality review, round 3

Reviewer: a fresh Fable reviewer who did not build the stage and did not write rounds 1 or 2. Date
2026-12-14. Build: worktree `.claude/worktrees/koh-rong` (branch `claude/koh-rong`), played in the
real game on port 8945, mission index 18, in a browser tab of the reviewer's own.

How it was looked at: the game was driven by hand through `window.__steelAndDust.game` (the game's
own `tick`, the hero walked with held keys and jumps, raiders knocked out with the game's own
`knockOut` a second after they came), and every frame was drawn by the game's own `renderFrame`
onto a canvas of the reviewer's and saved from it, so no frame is stale. All five zones were walked
end to end with a frame every 64 to 128 px of camera, both rides were kept every 20 ticks from the
waiting cue to the arrival, all thirteen hiding covers were watched from tell to leap (16 to 22
frames each), and the boss was seen as the lift lands, in both attacks, at half health and after he
falls. Nothing in the game's code or art was changed. Earlier scores were not carried over.

Shots are in `round-3/` (258 files; the names below are in that folder). `z1…z5-cam<cameraX>-x<heroX>`
are whole frames, `ride1-t…` and `ride2-t…` the rides (the number is the ride's tick), `sheet-*`
several frames on one picture, `crop-*` close crops at two or three times. World x is the game's
own; a zone's offset is world x less its left wall (Beach 300, Village 1752, Pier 3204, Hill 4464,
Cove 5916). Screen positions are in the game's pixels (384 by 216).

## Verdict

**Not passed. The Stilt Village passes with every mark at 8 or more. The other four zones and both
rides each still have a mark under 8.**

Round 2's biggest faults are mended: both joins are covered (a casuarina at the beach's end, a tall
stilt house at the village's end), the hoist's cliff is one cliff with no floating block and the
Hill no longer comes down as a slab, the hero lands clear of the front leaf, the lift sinks into a
shaft that ends in a ragged lip, the moon path lies behind the pier, the lean-to throws a tarp and
not a frame, the Cove has its cliff and its moon. What still holds the mission back:

- both rides still break their picture near the end: the hoist shows two moons, then straight
  upright seams down the cliff and a lamp's disc drawn over the rock; the lamp lift still brings
  the Cove in under a straight line,
- the Anchor Chief still pops in, one tick after the lift lands, on a deck that stood empty all the
  way down; his slam throws grey rock; half health changes little,
- the tile fill is still weaker than the paintings: the Hill's wall is a grid of four tiles, the
  beach keeps its dot row, its square tidepool and its box of sea, the ship's hull is a plank wall,
- the Pier's moon path is a stack of white dashes that rides beside the hero on every screen.

## Scores

| Zone            | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Sunset Beach    | 8.5         | 8           | 7.5            | 7.5      | 8              | 7                    |
| Stilt Village   | 9           | 8           | 8              | 8.5      | 8              | 8                    |
| Long Pier       | 8.5         | 8           | 7.5            | 8        | 8              | 8.5                  |
| Lighthouse Hill | 8.5         | 8           | 7.5            | 8        | 8.5            | 7                    |
| The Cove        | 8           | 7.5         | 7              | 7.5      | 7.5            | 7                    |

| Ride           | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Hoist ride     | 8.5         | 7.5         | 7.5            | 7.5      | 8              | 6.5             |
| Lamp lift ride | 8           | 7.5         | 7.5            | 7.5      | 7.5            | 6.5             |

## What is good and should not be touched

- The three skies, and above all the dusk over the first beach screens (`z1-00-wayin-t300`,
  `z1-cam0256-x420`) and the full moon with the Milky Way over the pier (`z2b-cam2977-x3156`).
- The beach's small dressing: fish rack, crate, driftwood, conch, spirit house, the boat with its
  nets, the hut under the palms (`crop-z1-dressing-screen1-sandfill`, `z1-cam0386-x566`).
- The whole village: the hanging decks on their ropes, the punts, the roof walk over the low
  landing with the lit lighthouse behind, the lamp halos, the market (`z2-cam1794-x1969`,
  `z2-cam2177-x2356`, `z2b-cam2415-x2577`). It is the best zone of the mission.
- Both join covers: the casuarina (`z1j-cam1284-x1478`) and the tall stilt house
  (`z2b-cam2689-x2912`, `z2b-cam2882-x3061`). The jump from dusk to night now happens behind them.
- The pier's iron frame, crane and pallets on chains, the moored boat in the broken span, the punt
  in its slings with its lantern (`z3-cam3328-x3508`, `z3-cam3458-x3633`, `ride1-wait-b012-x4133`).
- The first half of the hoist ride: the bay full of lit boats, the wave's blue flare under the punt,
  the cliff with its ferns and pine, the birds by the moon (`sheet-ride1-a-t000-t160`, `ride1-t240`).
- The hill's jungle, fig boulder, rope bridge over the gully with the store under it, the camp, the
  sea arch, the lighthouse yard and the lamp lift in its halo (`z4-cam4610-x4790`,
  `z4b-cam5124-x5326`, `z4c-yard-wait-cam5232-x5610`).
- The shaft: niches with candles, plain rails with no rungs, the beam that sweeps through it, the
  ragged lip with stalactites into the grotto, the mooring rings at the water (`ride2-t160`,
  `ride2-t280`, `ride2-t400`).
- The Cove's picture: masts, yards and furled sails, the rolled sail, the cliff with its palms, the
  moon, the keeper's storehouse on the quay (`z5-out-mode-clear-t356`).
- The ambushes. All thirteen now read: a tell (crab, gull or fireflies), the raider rising from
  behind his cover over about 8 ticks, a high leap against the sky. A loose part flies from nine
  of them (`sheet-tells-all-covers`, and one `sheet-z…-amb-<x>` for each cover).

## Doors, ladders, terrain

- Entry door (Bokor's door at dusk): flat on the sand, its steps down to the road's line, cut by
  the screen's left edge as on every mission (`crop-z1-entry-door-cam0`): pass.
- End door (the keeper's storehouse): on the quay, which is the road's own line, its own steps down
  to it, nothing under them (`crop-z5-end-door-quay`): pass. Koh Rong is the last mission of this
  build, so the run ends "All clear" at the chest and the door is never walked through.
- No ladder stands anywhere and nothing reads as one: the stilt houses have stairs with rails, the
  shaft's rails have no rungs, the lean-to now throws a tarp (`sheet-z4d-amb-4984`): pass.
- Terrain: no zone is flat. Beach 0, 8, 16, a gully at −16, boulders at 32 and 56, two shelves;
  Village boardwalks at two heights, hanging decks, punts, a stair and a roof walk; Pier a high
  deck, a stair down, a boat, pallets, crate steps; Hill a rock stair, a bridge, a gully, an arch
  under a slab; Cove a stern castle, a main deck with a hatch, a spar, a pallet, a quay. The
  flattest stretches are the beach's first 290 px (the door's own ground) and the market
  (world 2536–2904, one level).

## Hiding covers, tell to leap (all thirteen seen)

| Cover (world x)      | Tell                               | Rise and leap                                            | Loose part                                | Shot                 |
| -------------------- | ---------------------------------- | -------------------------------------------------------- | ----------------------------------------- | -------------------- |
| Boat (500)           | crab on the nets, reads            | clean                                                    | fish traps                                | `sheet-z1-amb-500`   |
| Hut (730)            | crab on the ridge, small but reads | clean                                                    | mat                                       | `sheet-z1-amb-730`   |
| Boulder (1240)       | crab on top, reads                 | clean                                                    | none                                      | `sheet-z1-amb-1240`  |
| Fish traps (1902)    | gull, reads at once                | clean                                                    | traps, now dark navy                      | `sheet-z2-amb-1902`  |
| Sail (2112)          | gull, reads at once                | feet show under the sail at +0                           | sail panel                                | `sheet-z2c-amb-2112` |
| Jars (2222)          | gull, reads at once                | clean                                                    | none                                      | `sheet-z2-amb-2222`  |
| Tarped crates (3444) | crab on the tarp, reads            | clean                                                    | tarp                                      | `sheet-z3-amb-3444`  |
| Barrels (3844)       | crab on top, dark on dark, weak    | clean                                                    | barrel                                    | `sheet-z3-amb-3844`  |
| Net shed (4004)      | crab on the roof, reads            | clean                                                    | none                                      | `sheet-z3-amb-4004`  |
| Fig boulder (4764)   | fireflies, read at once            | clean                                                    | none                                      | `sheet-z4-amb-4764`  |
| Lean-to (4984)       | fireflies, read at once            | clean                                                    | tarp                                      | `sheet-z4d-amb-4984` |
| Banana clump (5104)  | fireflies, read at once            | clean; the clump itself blends into the jungle behind it | leaves, bright green against a teal clump | `sheet-z4-amb-5104`  |
| Casks (5364)         | fireflies, read at once            | clean                                                    | tarp                                      | `sheet-z4b-amb-5364` |

## Round 2's rows, checked again

| Row | Round 2                                 | Now                                                                                   |
| --- | --------------------------------------- | ------------------------------------------------------------------------------------- |
| 1   | dark tufts on the sand's open face      | Not fixed (row 1 below)                                                               |
| 2   | row of marks every 32 px                | Not fixed (row 2)                                                                     |
| 3   | dune as two blocks                      | Not fixed (row 3)                                                                     |
| 4   | gully a square pit, jar on a pedestal   | Partly: the pedestal is gone; still a square pit with a flat back (row 4)             |
| 5   | flat rectangles under the kit boulders  | Fixed: the boulders' feet break up into the sand                                      |
| 6   | slabs of floating sand                  | Mostly fixed: granite shelves now; the left one hangs on nothing (row 5)              |
| 7   | headland's haze in coarse blocks        | Not fixed (row 6)                                                                     |
| 8   | sea strip starts at an upright edge     | Not fixed, and now a see-through box and a checker (row 7)                            |
| 9   | no first glow                           | Partly: a thin pale line on the wave and one small ring under the foot (row 8)        |
| 10  | hard cut Beach → Village                | Fixed: the casuarina covers it                                                        |
| 11  | sea strip's colour seam                 | Not fixed (row 10)                                                                    |
| 12  | pale upright band                       | Not fixed (row 9)                                                                     |
| 13  | tackle blocks, bollards                 | Blocks fixed; one dark rock top cut by the bottom edge on almost every screen, small  |
| 14  | front lamp post over the hero           | Fixed                                                                                 |
| 15  | boards, lamp, trap colour               | Traps and boards fixed; the lamp's patch of loose cyan pixels remains, small          |
| 16  | hard cut Village → Pier                 | Fixed: the stilt house covers it; a stub of the beam is left (row 11)                 |
| 17  | moon path over the deck and the hero    | Depth fixed: it lies on the far sea, behind everything. Its look is not (row 12)      |
| 18  | crates merge with the pallet            | Fixed                                                                                 |
| 19  | far headlands, the head's cliff         | Same; soft and coarse beside the crisp punt, small                                    |
| 20  | hero rides the punt's tip               | Fixed on the hoist (26 px in); the lamp lift has the same fault (row 23)              |
| 21  | white rings, straight cut feet          | Mostly fixed: a few rings at t ≈ 80–120 and 360; no cut feet                          |
| 22  | floating block                          | Fixed                                                                                 |
| 23  | cliff as a column, flat teal            | Changed: the cliff fills the screen, with straight upright seams (row 15)             |
| 24  | the Hill's ground as a slab             | Fixed: rock stands under it                                                           |
| 25  | arrival under the front leaf            | Fixed                                                                                 |
| 26  | hill wall's repeated courses            | Not fixed (row 19)                                                                    |
| 27  | waterfall a white bar                   | Not fixed (row 20)                                                                    |
| 28  | white bar, ghost tower in the yard      | Fixed                                                                                 |
| 29  | lift in front of the wall, ghost tiles  | Fixed: a stone shaft mouth, no ghost tiles                                            |
| 30  | straight seam shaft to cave, black cave | Fixed: a ragged lip; the grotto is deep teal and reads                                |
| 31  | black hole in the cave's mouth          | Changed: a bright four-sided patch instead (row 25)                                   |
| 32  | wipe line at the arrival                | Not fixed (row 26)                                                                    |
| 33  | lean-to's frame like a ladder           | Fixed: a tarp                                                                         |
| 34  | boss pops in                            | Partly: there one tick after the landing; the deck is empty all the way down (row 28) |
| 35  | rust tint, rock, boulder, bar spouts    | Partly: grey-blue, no boulder; grey rock at the slam, small spouts (row 29)           |
| 36  | hull a brick wall                       | Partly: a rail and a wale line; still a box of short planks (row 31)                  |
| 37  | nothing at half health                  | Partly: two raiders, brighter glints, a faint swell (row 30)                          |
| 38  | no cave or cliff, moon behind the HUD   | Fixed                                                                                 |

## Cut off, floating or broken (every one found)

| #   | Where                                                           | What                                                                                                                                                                                                                                                                                           | Shot                                                                                                            |
| --- | --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| 1   | Beach, front layer, world ≈ 150, 540, 715                       | A dark tuft sits on the bright sand at the screen's bottom edge, cut by it                                                                                                                                                                                                                     | `z1-00-wayin-t300`, `z1-cam0256-x420`, `z1-cam0386-x566`                                                        |
| 2   | Beach, the whole road's fill                                    | The lowest stratum carries one small dark mark every 32 px in a level row, thirteen across a screen                                                                                                                                                                                            | `crop-z1-dressing-screen1-sandfill`                                                                             |
| 3   | Beach, world 588–604                                            | The dune is two 8 px sand blocks with upright faces                                                                                                                                                                                                                                            | `z1-cam0386-x566`                                                                                               |
| 4   | Beach, world 876–940                                            | The tidepool is a square pit: upright sand walls, a flat pale back, and its water is two flat navy rectangles under the rocks                                                                                                                                                                  | `crop-z1-gully-tidepool-kit-boulders`, `z1-cam0642-x821`                                                        |
| 5   | Beach, world 1100–1148                                          | The left granite shelf hangs in the air over the water with nothing under or behind it (the right one, world 1196–1228, leans on a boulder and reads)                                                                                                                                          | `crop-z1-slabs-headland-pixel`, `z1j-cam1068-x1333`                                                             |
| 6   | Beach, mid layer, screens 2 and 3                               | The headland with the lighthouse is drawn in blocks three to four times the game's pixel, with stair-step edges, behind a crisp casuarina and crisp boulders. It is the zone's landmark                                                                                                        | `crop-z1-slabs-headland-pixel`, `z1-cam0897-x1073`                                                              |
| 7   | Beach, world ≈ 1340–1520                                        | The sea strip under the wet sand starts at a straight upright edge as a see-through lilac box with the sand's strata showing through it, then turns into a coarse checker of blue squares, then into sea                                                                                       | `crop-z1-wet-sand-pale-box-cam1155`, `crop-z1-sea-strip-dither-cam1284`                                         |
| 8   | Beach, world 1324–1500                                          | The first glow is hard to see: one thin pale line along the wave, one small pale ring under the hero's foot, no trail of footprints                                                                                                                                                            | `crop-z1-sea-strip-dither-cam1284`                                                                              |
| 9   | Village, world ≈ 1536–1574 (camera 1536–1670)                   | A pale upright band with a straight side stands on the sea at the screen's left                                                                                                                                                                                                                | `crop-z2-join-pale-band-sea-seam-cam1536`, `z2-cam1671-x1868`                                                   |
| 10  | Village, world ≈ 1602                                           | The sea strip changes from pale dusk water to night blue at a straight upright seam                                                                                                                                                                                                            | `crop-z2-join-pale-band-sea-seam-cam1536`                                                                       |
| 11  | Village → Pier, camera ≈ 2785, screen (230–270, 32–42)          | A stub of the lighthouse's beam hangs in the sky to the right of the stilt house and stops dead                                                                                                                                                                                                | `z2b-cam2785-x2966`                                                                                             |
| 12  | Pier, every screen, screen x ≈ 160–175, y ≈ 118–145             | The moon path is a narrow stack of crisp white dashes. The moon stands at the screen's middle and so does the hero, so the stack rides beside his back or over his head the whole zone and reads as a mark on him, not as light on the sea                                                     | `sheet-z3-amb-4004`, `sheet-z3-amb-3844`, `z2b-cam2977-x3156`, `crop-z3-deck-dressing-crane-crates`             |
| 13  | Pier, world ≈ 3710                                              | Under the lamp post the dark hero in front of the dark post and the dark sea is hard to find                                                                                                                                                                                                   | `z3-amb-3844-rise-full`                                                                                         |
| 14  | Hoist ride, t ≈ 260–330                                         | Two moons: the pier's sky fades out while the Hill's fades in, each with its own moon, 25 px apart, and two horizons                                                                                                                                                                           | `ride1-t280`, `ride1-t300`, `ride1-t320`, `sheet-ride1-b-t180-t340`                                             |
| 15  | Hoist ride, t ≈ 360–520, screen x ≈ 127 and 298                 | The cliff is one picture laid side by side and mirrored: a dead straight upright seam runs the whole height at x ≈ 298, the sky slit's left side at x ≈ 127 is a ruled line, the same ferns sit at the same heights left and right                                                             | `crop-ride1-t400-straight-seams`, `ride1-t360`, `ride1-t400`                                                    |
| 16  | Hoist ride, t ≈ 440–520, screen (300, 52)                       | A round warm disc the size of the moon stays at one place on the screen while the cliff and then the Hill's ground scroll under it: it is drawn over the rock and the tiles, with a pale straight column beside it at x 288–299 (t 440–460). At t 520 it reads as a second moon                | `ride1-t440`, `ride1-t460`, `crop-ride1-t520-orange-disc-second-moon`                                           |
| 17  | Hoist ride, t 520 → arrival                                     | The Hill's near layer (the giant tree at the left, the fig, the palms, the lantern post, the vines) is not there in the ride's last frames and is all there on the arrival's first frame: a pop                                                                                                | `ride1-t520`, `z4-arrive-t00`, `sheet-ride1-c-t360-arrive`                                                      |
| 18  | Hill, sky, camera 4464–4610, screen ≈ (228–238, 48–63)          | A small dark wedge with a straight upright left side sits on the rim of the pale cloud bank. The bank itself is one flat tone with a staircase rim, and it slices the moon in the yard's frames                                                                                                | `crop-z4-sky-cloud-notch-cam4464`, `z4b-cam4992-x5172`                                                          |
| 19  | Hill, world 4700–5616                                           | The wall is a grid of four or five square tiles, each repeated: the arc stone twelve times in the top course, the round stone in its dark frame three and four times running, a cracked slab four times running with each square lit apart, flat squares at the bottom. The grid shows at once | `crop-z4-yard-wall-courses-cam5124`, `crop-z4-stair-wall-courses-cam4610`                                       |
| 20  | Hill, world ≈ 4916                                              | The waterfall under the bridge is a flat pale bar with no broken edge and no spray at its foot                                                                                                                                                                                                 | `crop-z4-camp-dressing-bridge`                                                                                  |
| 21  | Hill, world ≈ 5025 and ≈ 4555                                   | The camp's light pool under the crate is yellow-green, not amber; the two lanterns on the post at the hoist give no halo                                                                                                                                                                       | `crop-z4-camp-dressing-bridge`, `z4-arrive-t20`                                                                 |
| 22  | Hill, world 5104                                                | The banana clump's flying leaves are bright grass green; the clump they come from is dark teal                                                                                                                                                                                                 | `sheet-z4-amb-5104`                                                                                             |
| 23  | Lamp lift ride, start, world 5582                               | The ride starts the tick the hero steps on: he rides on the platform's right tip (the lift is world 5504–5584)                                                                                                                                                                                 | `ride2-t000`, `ride2-t040`                                                                                      |
| 24  | Lamp lift ride, t ≈ 1–40                                        | The big lantern's halo is on while the lift waits and goes out as the ride starts; the lantern is dark all the way down and lights no rock                                                                                                                                                     | `z4c-yard-wait-cam5232-x5610`, `ride2-t040`, `sheet-ride2-a-t000-t160`                                          |
| 25  | Lamp lift ride, t ≈ 260–340, screen ≈ (165–220, 55–92) at t 320 | A bright cyan four-sided patch with straight sides slides up the grotto's wall. The grotto's rock is one picture mirrored left and right, like a paper cut-out                                                                                                                                 | `crop-ride2-t320-bright-quad-mirrored-grotto`, `sheet-ride2-b-t180-t340`                                        |
| 26  | Lamp lift ride, t ≈ 420–460                                     | The Cove comes in under a straight line across the whole screen that sweeps up it (screen y ≈ 185, 117, 35): the grotto's water above the line, the ship and its sky below. A wipe, not an arrival                                                                                             | `crop-ride2-t440-wipe-line`, `ride2-t440`, `sheet-ride2-c-t360-arrive`                                          |
| 27  | Lamp lift ride, t ≈ 340–420                                     | The cove seen through the grotto's mouth is a pale bright bay with two ships that are the same picture; the Cove the lift lands in 40 ticks later is a dark night under a cliff. The two do not match                                                                                          | `ride2-t360`, `ride2-t400`, `ride2-t480`                                                                        |
| 28  | Cove, world 6116                                                | The deck is empty in every frame of the ride in which it shows (t 420–520) and on the arrival's first frame; one tick later the Anchor Chief stands there whole                                                                                                                                | `ride2-t480`, `ride2-t500`, `z5-arrive-t00`, `z5-arrive-t06`                                                    |
| 29  | Cove, the boss                                                  | The stand-in is a grey rock giant in pixels twice the game's, grey on the grey cliff behind him. His slam throws grey rock lumps; its spouts are a few pale spikes 6 px tall. He hides the rolled sail, the hatch and any raider or hero that stands in front of him                           | `z5-fight-a-018-GroundSlam-s18`, `z5-fight-a-028-GroundSlam-s28`, `z5-half-t090`                                |
| 30  | Cove, half health                                               | Two raiders leap out and the glints on the hull brighten. The swell is too small to see in the frames, no blue light reaches the hull or the fighters, and a band of flat colour blocks 8 px wide appears along the screen's top (x ≈ 215–305, y 0–16) and stays after he falls                | `crop-z5-phase2-hull-glow-raiders-t004`, `crop-z5-top-blocks-t240`, `crop-z5-top-blocks-arrive`, `z5-fall-t300` |
| 31  | Cove, the ship, world 5916–6228                                 | The hull is a wall of short planks with staggered joints and square patches of lighter and darker tint (the tile grid shows). No curve at bow or stern, no strakes. Under the bow, world ≈ 6196–6228, its lowest course is a smear of stretched pixels                                         | `crop-z5-hull-stern-hatch`, `crop-z5-end-door-quay`                                                             |
| 32  | Cove, masts and shrouds                                         | Every mast, yard and shroud has a pale 1 px line on both its sides, so the rig reads as cut out, not as lit by a moon on the right                                                                                                                                                             | `crop-z5-end-door-quay`, `z5-out-mode-clear-t356`                                                               |

Smaller: the first screen's painted boulders are still lit from the upper left while the sun is on
the right (`z1-cam0129-x309`); the hero is a dark figure and the assassins are dark figures, and
where they meet in front of a dark boulder or the boss they merge (`z1j-cam1068-x1333`,
`z5-half-t090`); the lamp by the jars is a patch of loose cyan pixels (`crop-z2-square-dressing-jars-lamp`);
the same dark rock top is cut by the bottom edge on nearly every village and pier screen; the
shaft's wall is one module repeated about every 58 px down, four rows on screen at once (`ride2-t200`).

## Fixes, zone by zone (every mark under 8)

### Sunset Beach

- **Visual effects 7.5.** 1) Row 7: the sea's first metres must be water, not a see-through box
  and a checker (world 1340–1520). 2) Row 8: light the wave's edge blue for its whole length and
  leave three or four glowing footprints behind the hero on world 1324–1500. 3) A loose part for
  the boulder (world 1240): a spray of sand and shells.
- **Lighting 7.5.** The first screen's boulder group (near layer, screen x 245–320 at camera 129)
  is lit from the upper left; give it a warm rim on its right sides, as the kit boulders have.
- **Tile map and terrain 7.** 1) Row 4: sloped or rock sides for the tidepool, a painted pool with
  a ragged edge instead of the two navy rectangles (world 876–940). 2) Row 2: break the row of
  marks. 3) Row 3: a slope piece on the dune (world 588–604). 4) Row 1: the tufts off the bottom
  edge (world ≈ 150, 540, 715). 5) Row 7: the sea meets the sand on a wet slope (world ≈ 1340). 6) Row 5: a rock or a driftwood post under the left shelf (world 1100–1148).
- Row 6 costs no mark by itself but is the first thing the eye finds on screens 2 and 3: redraw
  the headland on the game's pixel.

### Long Pier

- **Visual effects 7.5.** Row 12: 1) move the moon, and its path with it, off the hero's column
  (screen x ≈ 270 of 384, over the far sea at the right), 2) make the path a broken glitter two or
  three times as wide, in two tones, that thins toward the horizon, not a stack of full white
  dashes. 3) The plan's boats on glowing wakes did not come in this walk either: one wake across
  the far sea before wave 2 (world ≈ 3800).

### Lighthouse Hill

- **Visual effects 7.5.** 1) Row 20: a waterfall with a broken edge, two tones and spray at its
  foot (world ≈ 4916). 2) Row 22: leaves in the clump's own teal greens (world 5104). 3) Row 21:
  an amber pool at the camp (world ≈ 5025), small warm halos on the hoist post's lanterns
  (world ≈ 4555). 4) The false beacon is the story of this hill and no beam is seen from it: a
  soft cone leaving the screen's top over the yard (world ≈ 5400–5500), never a white bar.
- **Tile map and terrain 7.** Row 19: no tile more than twice running in any course; add large
  granite blocks two tiles wide, an earth course with roots, a ledge course; one light for a whole
  course, not one for each square; hide the bottom course's grid (world 4700–5616).
- Row 18 is small: take the wedge out and give the cloud bank a second tone along its rim.

### The Cove

- **Composition 7.5.** Row 28: he must stand on the deck at world 6116 in the ride's own frames
  from t ≈ 420 and on the arrival's first frame, and turn as the hero steps down.
- **Visual effects 7.** 1) Row 29: sea spray and blue-white light at the slam, no rock lumps;
  spouts 20 px tall or more that taper and crown. 2) Row 30: a swell that is seen (the waterline
  rising and falling 3–4 px along the hull, the glints pulsing wide), a blue wash up the hull and
  on the fighters' undersides; no block band at the screen's top.
- **Lighting 7.5.** Row 32: a moon rim on the right sides only of the masts, the yards, the rail
  and the cargo; blue light from below in phase two.
- **Colour grading 7.5.** Row 29: until his own frames are in, set the stand-in apart from the
  cliff (brass and dark sea-green, a pale rim on his right) so he and the fighters in front of him
  read.
- **Tile map and terrain 7.** Row 31: long strakes with a wale, a curved bow (world ≈ 6212) and
  stern (world ≈ 5916–5940), one tint along each strake; redraw the smear under the bow.

### Hoist ride

- **Tiles and edges 6.5.** Rows 15–17. 1) The upper cliff must not repeat side by side with a
  ruled seam: one picture the full width, or joints hidden behind an overhang, a fern ledge or a
  crack. 2) No pale column (t 440–460). 3) The last white rings out (t ≈ 80–120, 360). 4) The
  Hill's near layer comes up with its ground, not on the last frame.
- **Composition 7.5.** Row 14: never two moons. Hide the pier's sky behind the cliff before the
  Hill's shows, or carry one moon across.
- **Visual effects 7.5, lighting 7.5.** Row 16: the Hill's lights wait until the ride is over, or
  are drawn behind the ride's rock and ground. The spreader's lantern still throws no light on
  the cliff as it passes.

### Lamp lift ride

- **Tiles and edges 6.5.** Rows 25–26. 1) The Cove rises as the ship's stern with water round it,
  behind the grotto's last rock, not under a line (t 420–460). 2) No bright four-sided patch: the
  mouth opens with a ragged rock edge (t 260–340). 3) The grotto's rock not mirrored.
- **Composition 7.5.** Row 23: a `board` inset as on the hoist, so he stands 20 px or more in.
  Row 26 breaks the picture at the end.
- **Visual effects 7.5, lighting 7.5.** Row 24: keep the lantern's halo on all the way down and
  let it light the wall near it. Blue ripples on the grotto's roof are still missing.
- **Colour grading 7.5.** Row 27: the cove through the mouth in the Cove's own night colours, with
  one ship.

## Top fixes, most worth first

1. The lamp lift's arrival and the boss on his deck (rows 26, 28).
2. The hoist ride's two moons, upright seams, lamp disc and pop (rows 14–17).
3. The Hill's wall (row 19).
4. The Cove's effects, half health and hull (rows 29–32).
5. The Pier's moon path (row 12).
6. The beach's fill and first glow (rows 1–8).
7. The village's pale band and sea seam (rows 9–11), though the zone passes.

## Fix list by owner

### Coder (geometry, specs, engine, effects code)

1. Lamp lift ride: the Cove must not come in under a sweeping straight line (t 420–460, row 26);
   no bright four-sided patch at the grotto's mouth (t 260–340, row 25); a `board` inset on the
   lift so the hero stands in from its tip (world 5504–5584, row 23); the lantern's halo stays on
   through the ride (row 24).
2. Cove: the boss stands on the deck at world 6116 while the ride still shows it and on the
   arrival's first frame (row 28); the slam throws sea spray, not rock lumps, and its spouts are
   20 px or more (row 29); a swell at half health that moves the waterline and lights the hull and
   the fighters, with no band of blocks at the screen's top, x 215–305, y 0–16 (row 30).
3. Hoist ride: one moon across the change of sky (t 260–330, row 14); the Hill's light sprites not
   drawn over the ride's rock and ground (screen 300, 52, t 440–520, row 16); the Hill's near layer
   drawn in the ride's last frames, not popped at t 540 (row 17); the cliff pictures not laid side
   by side with ruled seams at screen x ≈ 127 and 298 (row 15, with the designer).
4. Pier: the moon and its path off the hero's column (row 12); the boat raid's wakes before wave 2
   (world ≈ 3800).
5. Beach: the sea strip's start as water on a wet slope, no see-through box and no checker
   (world 1340–1520, row 7); glowing wave edge and footprints that show (world 1324–1500, row 8);
   slope pieces on the dune and the tidepool (world 588–604, 876–940, rows 3, 4); a sand spray
   for the boulder's leap (world 1240).
6. Village: the sea strip's two colours blend at world ≈ 1602 (row 10); the sail's raider clipped
   at the sail's foot on the leap's first tick (world 2112).
7. Hill: if the kit's fill is picked by code, never the same tile more than twice running, and
   pieces two tiles wide (world 4700–5616, row 19).

### Designer (art cuts, layers, dressing, light sprites, the -dress / -lights / -glow / -fx data)

1. Hill: the wall's courses (row 19); the waterfall (row 20); an amber camp pool and halos on the
   hoist post's lanterns (row 21); the banana clump's leaves in its own colours (row 22); the wedge
   out of the cloud bank and a second tone on its rim (row 18); a soft beam cone over the yard.
2. `shaft-cliff` pictures: edges that join with no ruled seam and no mirror, the pale column and
   the last white rings out (rows 15, 16).
3. `shaft-grotto`: rock that is not mirrored, a ragged mouth, and the cove through it in the
   Cove's night colours with one ship (rows 25, 27).
4. Cove: a hull of long strakes with a wale and curved ends, one tint along each strake, the smear
   under the bow redrawn (world 5916–6228, row 31); a moon rim on the right sides only of the rig
   (row 32); the stand-in set apart from the cliff (row 29); glow that reads as a swell (row 30).
5. Pier: `moon-trail` as a wide broken glitter in two tones (row 12); a feathered edge and the
   game's pixel on the head's cliff and the far headlands; a pale crab on the barrels (world 3844).
6. Beach: the headland on the game's pixel (row 6); the mark row broken (row 2); the front tufts
   off the bottom edge (row 1); a painted tidepool (row 4); a foot under the left shelf (row 5);
   a warm right rim on the first screen's boulders.
7. Village: the pale band out of the first screen (world ≈ 1536–1574, row 9); the beam's stub out
   at the pier's side of the stilt house (row 11); the lamp by the jars cleaned.

## What this review did not cover

- Sound, and motion at full speed: everything was judged from frames ticked by hand, so the
  covers' shake, the lift's jam, the sea's drift, the tilt of the deck and the swell's timing were
  not judged in motion.
- Long fights: raiders were knocked out a second after they came, so each lock wave was seen in
  one or two frames. The drop ambushes from the roofs were seen only in passing.
- The sail's and the lean-to's leaps, and the beach's last wave, were seen in a second run in
  which the hero was placed by hand in front of them; half health and the fall were set by hand on
  the boss.
- The boat raid on the Pier did not show in this walk.
- The way out through the end door (the last mission ends at the chest) and two-player play.
- Known stand-ins, scored as seen: the boss's sprite and the announcer's clips.
