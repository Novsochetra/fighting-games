# Koh Ker (mission 17): quality round 1

Reviewer: a fresh Fable reviewer who did not build the stage. Date 2026-12-09. Build: worktree
`.claude/worktrees/koh-ker` (branch `claude/koh-ker`), played in the real game on port 8885.

How it was looked at: the game was driven by hand (`window.__steelAndDust.game`, ticks stepped,
frames read straight off the canvas, so no stale screenshots). Every zone was walked end to end
with a free camera and again with the hero on the road; the three rides were sampled every ~50
ticks; hide ambushes were watched at the cart, the brick shrine, the supply stack, the islet's
block stack, the tunnel, the crated pedestal and the wind-break; the boss was seen in phase one,
phase two (rain, bolt on the mast, crawl down the chain) and after he falls. Missions 1, 14, 15
and 16 were shot the same way for the house look (`ref-m*.png`).

Shots are in `round-1/` (768 × 432, the canvas itself). `z1…z5-cam-<cameraX>` are free-camera
frames, `*-live-*` have the hero in them, `ride1/2/3-*` are the rides, `z5-boss-*` the boss.
Offsets below are px from the zone's left wall, as in the build spec.

## Verdict

Not there yet. The Moat and the Summit's look are at the bar; **no zone has every mark at 8**, and
terrain is under 8 everywhere. The Lower Tiers are the weakest zone and the rides have real bugs.

## Scores

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Jungle Road | 8           | 7           | 7.5            | 7.5      | 8              | 7                    |
| The Moat    | 9           | 8.5         | 7.5            | 8        | 8              | 7                    |
| Lower Tiers | 7           | 6.5         | 5.5            | 6        | 6.5            | 6.5                  |
| Upper Tiers | 8           | 7.5         | 7.5            | 7.5      | 8              | 6                    |
| The Summit  | 8.5         | 8           | 8.5            | 8        | 8              | 5.5                  |
| Three rides | 6.5         | 6           | 5              | 6.5      | 6.5            | 5.5                  |

What is good and should not be touched: the pyramid across the water and the Red Gate (the best
picture of the game so far), the storm sky, the boss's second phase (rain, the bolt's orb and
crawl, the sun fan after), the gully with the fallen giant, the fallen corner with the bridge and
the two ledges under it, the ox-cart, the spirit house, the spout. Both doors stand flat on the
road with nothing under their steps (`a-test`, `z5-cam-6108`); they are cut by the screen edge at
the road's two ends, as every mission's are (`ref-m1-0`, `ref-m14-0`, `ref-m15-0`). The stage sits
in the house look beside Kulen, Ta Prohm and Preah Vihear. The hide ambush works and reads: tuft,
leaf burst, leap, landing.

## Cut off, floating or broken (every one found)

| #   | What                                                                                                                                                                                              | Where                                | Shot                                                       |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | ---------------------------------------------------------- |
| 1   | The pedestal lift: the hero rides on its top, and on arrival the pedestal stands on the paving, taller than him, with the hero at its foot                                                        | end of rides 2 and 3                 | `ride2-pedestal-end`, `ride3-last-end`, `z5-live-arrive`   |
| 2   | `ride-canopy`'s flat opaque bottom edge shows as a block of trees with sky under it, and a flat cream block fills the left 18 px beside the tower                                                 | hoist ride, t ≈ 300                  | `ride1-hoist-309`                                          |
| 3   | The Red Gate's two fire-basket flames hang in mid-air, each in a visible square halo, after the gate has scrolled away; the gate's top then sinks under the water line                            | hoist ride, t ≈ 60–200               | `ride1-hoist-085`, `ride1-hoist-197`                       |
| 4   | The next zone's terrace comes down as a slab with a straight bottom edge, the shaft wall and trees showing under it                                                                               | last second of every ride            | `ride1-hoist-365`, `ride2-pedestal-363`, `ride3-last-179`  |
| 5   | A pale see-through rectangle with a hard top edge lies over the canopy                                                                                                                            | pedestal ride, t ≈ 240               | `ride2-pedestal-243`                                       |
| 6   | Tunnel mouth and the steps out of it: cornice strips stacked on each other and hard-edged see-through rectangles (the roof slab, the stair treads, the back panel and the shade wash overlap)     | Lower Tiers 430–570                  | `z3-cam-3500`, `z3-live-tunnel-tell`                       |
| 7   | `road-far` ends in a hard vertical edge: a pale rectangle of haze starts at screen x ≈ 46                                                                                                         | Jungle Road, camera ≈ 290–300        | `z1-cam-0290`, `z1-live-cart-land`, `dbg-no-mid`           |
| 8   | Zone join: the road's round trees are cut by a straight vertical line, and for a screen before it the pyramid and ruins show through the forest as a double exposure, with hard-edged shaft bands | Jungle Road → Moat, camera 1170–1320 | `z1-live-exit-1330`, `z2-live-bank-1480`, `z2-cam-1260`    |
| 9   | The giant tree's left roots are cut flat and float over the stair treads, haze under them                                                                                                         | Jungle Road 304–336                  | `z1-live-cart-land`, `z1-cam-0290`                         |
| 10  | The tuft on the fallen lintel floats about 12 px above the slanted slab                                                                                                                           | Moat 232                             | `z2-cam-1560`                                              |
| 11  | The bamboo bridge's left end stops about 8 px short of its pier                                                                                                                                   | Moat 496                             | `z2-cam-1850`                                              |
| 12  | Earth fill butts red masonry in one straight vertical line, a crate on the seam; the moat's water also starts in a straight edge half way along a wall                                            | Moat −150 and 128                    | `z2-cam-1260`, `z2-cam-1560`                               |
| 13  | The back wall is cut out over the fallen corner in two straight vertical lines, and again behind the last stair                                                                                   | Upper Tiers 296, 456, 736–816        | `z4-cam-4950`, `z4-live-ledge`, `z4-cam-5240`              |
| 14  | The back wall's left end is a straight vertical cut against the canopy and sky                                                                                                                    | Lower Tiers 100                      | `z3-cam-3204`                                              |
| 15  | The cloud flash is a blocky stepped shape with hard edges                                                                                                                                         | Upper Tiers sky                      | `z4-live-mast-hum`                                         |
| 16  | Kerb strips end in mid-wall right of the last stair                                                                                                                                               | Upper Tiers 816–850                  | `z4-cam-5240`                                              |
| 17  | Front-layer things that stand on nothing: a timber shore like a wooden figure, a rope-wrapped bollard, a tilted block, a mossy log lying on the earth wall                                        | Lower, Upper, Road, bottom of screen | `z3-cam-3972`, `z4-cam-4950`, `z4-cam-5240`, `z1-cam-0876` |
| 18  | A tuft of hanging grass sits on the bare back wall with no ledge under it                                                                                                                         | Lower Tiers ≈ 190                    | `z3-cam-3204`                                              |

Also seen, not a cut: the hero can stand on the stair landing among the candles and the offering
(`z3-live-stair-landing`): check it against "nothing holy is stood on". The boss is the Rust
Colossus stand-in, as the brief allows; he is brown on the brown gantry, see the Summit.

## Fixes, zone by zone (every mark under 8, in order)

### Jungle Road

**Composition 7**

1. `road-far` (cut 7): let the layer reach the open left end of the first zone (a part copy, or
   shift it so a copy covers camera 0–400). Check at camera 250, 300, 350.
2. The join to the Moat (cut 8): do not cross-fade a closed forest into an open lake. Stand a
   near layer of two forest giants and hanging boughs at 1000–1110 (the "roof of leaves ends"
   beat) and change the scene behind them; end `road-mid` in a painted tree edge, not a straight
   line; start the moat layers only once the camera is past 1330.
3. Three piles of overlapping things: the crate at 404 hides the anthill at 384 (only a red sliver
   shows); the crate at 570 covers the brick pile at 556 and a third of the shrine cover at 600;
   under the lintel the barrel, `rd-pot` 712, `rd-stump` 724 and `brick-stump` 692 sit on one
   spot. Give each thing 6 px of air: anthill to 372, crate to 548 and bricks to 636, pot to 676,
   stump to 734.
4. The bottom third of screens 2 and 3 is one swirl tile repeated (`z1-cam-0876`: 90 px tall,
   300 px wide). Set three inset pieces a screen into it: root strands, a laterite boulder, a
   buried carved block, a burrow; darken the two lowest rows.
5. Front log (cut 17): sink it so only its top 10 px shows, or use ferns there.

**Visual effects 7.5**

1. Feather the shafts' edges by 2 px and put motes inside them; the one beside the door is a hard
   pale column (`z1-cam-0290`, screen x 38–48).
2. The tuft reads as cargo on the cart and as a sack on the stack: draw it in the Lurker's cape
   colours with a dark outline, 2 px taller, and let two dry leaves fall from it at each twitch.
3. The plan's parakeets bursting from the nearest crown at a leap, and the hornbill, were not
   seen: add the burst (it is the ambush's best beat).
4. Leaves spinning down by the giant tree, gnats in the hollow's lamp light.

**Lighting 7.5**

1. No dapple on the road: lay 4–5 soft light patches on the walk line where the shafts land, and
   on the cart's top.
2. The hollow: lift the lamp's amber pool (α 0.22 → 0.35) with a small halo, and shade the gully
   under the trunk (a teal wash, α 0.15, feathered).

**Tile map and terrain 7**

1. Giant tree (cut 9): move it to 372, or add root pieces that step down the treads 304–336.
2. Every riser (96, 512–544, 736, 864–944) is the top strip cut straight: use a nose piece (turf
   lip with a root end) on each.
3. The gully 448–512 is a straight-edged hole through to the far forest: hang `under` roots down
   both sides and give it a shaded earth back to 2/3 of its height, the forest showing only over it.
4. Screen 1 is flat (0 then 8 for 272 px): add one perch, a root ledge at 176–208, top 24.
5. Fill variety, as in composition 4.

### The Moat

**Visual effects 7.5**

1. The front water band is a flat slate strip with dashes while the water behind is bright
   green-teal (`z2-cam-1850`): tint the band to the same family, add two rows of moving brick-red
   reflection under each pier and ripple rings at the pier feet and the lotus stems.
2. Not seen: the fish that jumps, dragonflies, the monitor lizard. Add the fish and the
   dragonflies at the broken spans.
3. A foam ring where the spout lands; make the fire baskets' halo round (it is a square, cut 3).

**Tile map and terrain 7**

1. The causeway is one line at rise 32 for 448 px, and again 624–880. Give it height: a raised
   broken parapet (rise 48, two blocks) at about 200 and 420; a sunken span at rise 16 with water
   lapping it at 300–340; the islet in two levels (624–700 at 32, 700–790 at 48 with the lone
   doorway on top, back down to 32).
2. Bridge end and lintel tuft (cuts 10, 11): bridge 8 px left; tuft onto the slab's top end.
3. The bank −300…112 is the causeway's red masonry: make it laterite earth with reeds and end
   the masonry in a stepped cap, so the causeway starts as a built thing and cut 12 goes.
4. Start the water at the bank's foot, behind reeds, not at a straight edge at 128.

### Lower Tiers (all six marks)

**Environment 7**

1. The zone's promise is "level with the treetops" and the trees show on 180 px of three screens.
   Break the back wall into three lengths with two gaps of 64 px or more (about 230–300 and
   900–960) with canopy and sky through them, and lower it one course.
2. Make the wall a looted wall: dark sockets where blocks were pried out with the red core
   showing, crowbars left in joints, lichen streaks, fig roots, geckos, the plan's squirrel.
3. Fruit crates stand three to a screen here as on the road: on the pyramid use crated carvings,
   stone-dust sacks and rope coils. The same crate, jar, barrel and block stack repeat in all four
   zones; each zone needs two breakables of its own.

**Composition 6.5**

1. Four beige bands lie on each other (paving, back wall, `tiers-wall`, `tiers-far`). Separate
   them: back wall 12% toward teal shade, `tiers-far` 20% toward the sky's blue, and put one
   strong diagonal on screen 1 (a derrick boom or a long hoist rope across the wall).
2. Front layer (cut 17): the timber figure goes; use treetops rising from the bottom edge for the
   whole zone. That alone says where the hero is.
3. Back wall's left end (cut 14): a broken stepped end with two loose blocks.

**Visual effects 5.5**

1. Nothing moves on screens 1 and 3. Add stone dust sifting off the scaffold decks and the torn
   facing (a puff every two seconds), pebbles off a deck when a fighter lands on it, birds
   crossing at eye level in front of the wall, a gust through the grass lip.
2. The shimmer and the tunnel's smoke cannot be seen (`z3-cam-3500`): double their strength or
   cut them.
3. The tunnel's lantern: a halo and moths.

**Lighting 6**

1. Hard midday sun with no shadows. Give every scaffold deck, hanging block, cover and the
   derrick a short teal shadow down to the right, and a 2 px contact shadow under props.
2. The tunnel: replace the wash rectangles with one gradient that deepens to the back, plus the
   lantern's amber pool.
3. A pale gold rim on the left edge of each buttress pier and of the grand stair.

**Colour grading 6.5**

1. The fighters' plane and the wall behind are one colour. Shade the wall under the walk line
   downward (25% darker toward teal at the bottom) and the back wall as above, so the paving is
   the lightest band.
2. The red core is the zone's only accent and shows once: repeat it in the pried-out sockets.
   Lift the grass lip toward olive and straw.

**Tile map and terrain 6.5**

1. Rebuild 430–570 (cut 6): one roof slab with teeth under it, stair treads as stair pieces on
   one stringer, the tunnel's back panel ending behind the stair, no stacked cornices.
2. Screens 1 and 3 are flat. Screen 1: a raised half tier at 160–224 (rise 32, walked steps both
   sides) or a pried-out pit. Screen 3: link three scaffold decks into a route over the crane
   yard (the one at 1000 stands alone), and a fallen block as a step.
3. The user asked for caves: open a dark arched niche in the wall under the second terrace
   (about 640–700) with the same lantern light, even if only loot is in it.

### Upper Tiers

**Composition 7.5**

1. Back wall cut-outs (cut 13): ragged broken ends, two or three blocks hanging on.
2. The mast's tip (y 46) sits under the HUD's clock and wave label, so the bolt is half hidden
   (`z4-live-mast-bolt`): lower the tip to about y 62.
3. Front layer (cut 17): dry grass, a vulture's perch or cloud wisps instead of the bollard and
   the block.

**Visual effects 7.5**

1. Cloud flash (cut 15): feather it and shape it to the cloud.
2. The bolt is about 30 px long: bring it from the top of the screen, leave an afterglow on the
   mast and sparks at its foot.
3. The wind is told only by a few leaves: bend the grass on the lips left, flap the wind-breaks'
   corners and the tarp, stream dust off the terrace edge.

**Lighting 7.5**

1. The spec's pale gold rim on left edges is not on the covers and props: add it.
2. Let the cloud flash light the back wall for its two ticks.

**Tile map and terrain 6**

1. Two walk heights in three screens (32 for 736 px, then 80). Break the first run: a slumped
   stretch at 120–200 down to rise 16, a raised broken parapet at 620–700 (rise 48).
2. The last stair is fill cubes with a cap on each (`z4-cam-5240`): build it from stair pieces
   with a nosing and a side wall.
3. The fill is one pillow block repeated to the bottom of the screen: add two more cells
   (cracked, a missing block's socket), lichen streaks, and fix cut 16.
4. Use the fallen corner's idea once more, small: a second gap at about 940–990 crossed on a
   hanging block.

### The Summit

**Tile map and terrain 5.5**

1. 440 px of flat paving with one 16 px hatch. Keep the fight's flat run, and build round it: a
   raised plinth of two walked steps in front of the sanctuary (from 400), a torn patch of paving
   8 px down at about 300–340, a second hanging block, and the crane's cross-beam reachable from
   the hatch as a high perch.
2. Open the left end: the paving should stop at a broken edge where the pedestal arrives, with
   open air and `summit-canopy` far below (today the wall hides the canopy layer completely).
3. Under the walk line: the kit's teeth, a cornice shadow, a drain, lichen.

Composition note (8, not a fix list): the gantry is as dark and as brown as the boss and stands
right behind the fight (`z5-boss-enter`); haze it 15% toward the sky.

### The three rides (all six marks)

1. Pedestal continuity (cut 1): arrive with the pedestal's top flush with the paving at the
   terrace's edge, as it leaves, the hook rope still on it.
2. `ride-canopy` (cut 2): paint 100 px more under it (trunks into haze) or fade its last 40 px,
   and check the sky left of the tower at t 280–330.
3. Zone air during a ride (cut 3): hide the zone's flame emitters once the ride starts, or
   scroll them with the scene. Scroll the moat's water with the gate.
4. Terrace arriving (cut 4): give it an underside (teeth, cornice, shadow), or end the shaft's
   last plate in the terrace's own wall.
5. The shaft is a rectangle of wall with a straight left edge and a row of other stone every
   410 px: make each repeat a real tier lip (cornice and grass) and give the edge corner stones.
6. Nothing happens on any ride. Hoist: the parakeets, boughs brushing past, the wheel's creak
   shown by dust. Pedestal: the sway, leaves starting to stream left, the far flash. Last ride:
   the first rain drops (none seen in `ride3-last-*`) and a bolt on the mast above.
7. Light: cross-fade the grade through the ride (it jumps at the swap), and darken the near posts.
8. The canopy plates of the rides are candy-pale round trees (white, peach, sage), another style
   from the road's painted forest: fold them to the leaf ramp.

## Next round

Fix cuts 1–8 first (they are bugs), then the Lower Tiers, then terrain in every zone. A zone
passes when all six of its marks are 8 or more.
