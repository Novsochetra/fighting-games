# Koh Ker (mission 17): quality round 2

Reviewer: the same independent Fable reviewer as round 1, scoring as if fresh. Date 2026-12-09.
Build: worktree `.claude/worktrees/koh-ker`, played in the real game on port 8885 in a new tab,
its art loaded past the cache.

How it was looked at, as in round 1: ticks stepped by hand, frames read straight off the canvas.
Every zone with a free camera and with the hero on the road, the three rides sampled every 36–46
ticks (the hoist's first 150 ticks every 24), hide ambushes at the cart, the lintel, the tunnel,
the crated pedestal and the wind-break, the mast's bolt, the boss in both phases and after. Shots
are in `round-2/` (same names as round 1; `ride1-hoist-early-*` is the hoist's first part).

## Verdict

A big step: the Moat passes (all six marks at 8 or more), and the Jungle Road and the Upper Tiers
are one mark short each. Still under the bar: the Lower Tiers (five marks), the Summit's terrain,
and the rides, which have three new broken moments.

## Scores

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Jungle Road | 8.5         | 8           | 8              | 7.5      | 8              | 8                    |
| The Moat    | 9           | 8.5         | 8              | 8        | 8.5            | 8                    |
| Lower Tiers | 8           | 7.5         | 7              | 7        | 7.5            | 7.5                  |
| Upper Tiers | 8.5         | 8           | 8              | 8        | 8              | 7.5                  |
| The Summit  | 8.5         | 8           | 8.5            | 8        | 8              | 7                    |
| Three rides | 7.5         | 7           | 7              | 7        | 7.5            | 6.5                  |

Round 1 for comparison: Road 8/7/7.5/7.5/8/7, Moat 9/8.5/7.5/8/8/7, Lower 7/6.5/5.5/6/6.5/6.5,
Upper 8/7.5/7.5/7.5/8/6, Summit 8.5/8/8.5/8/8/5.5, rides 6.5/6/5/6.5/6.5/5.5.

Known exceptions, noted and not on any fix list: the boss, the Lurker and the Porter are stand-in
sprites; the announcer clips are stand-ins; the grade jumps at the zone swap on a ride.

## Round 1's 18 cuts

| #   | Round 1 item                                  | Now                                                                                                             |
| --- | --------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| 1   | pedestal arrives standing on the paving       | fixed: its top is flush with the paving at an open, broken edge (`ride2-pedestal-end`, `z5-live-arrive`)        |
| 2   | `ride-canopy`'s flat bottom, cream block      | fixed (`ride1-hoist-277`, `-321`)                                                                               |
| 3   | flames in mid-air, square halos, gate sinking | half: the halos are gone, two small flames still hang in the air at the left (`ride1-hoist-early-072`); see N1  |
| 4   | terrace arrives as a straight-bottomed slab   | fixed: teeth and a shadow under it (`ride1-hoist-365`, `ride3-last-180`)                                        |
| 5   | pale rectangle over the canopy on ride 2      | fixed at t 230; a faint pale band left of the terrace at t 368 (`ride2-pedestal-368`), minor                    |
| 6   | tunnel mouth patchwork                        | fixed: one roof slab with teeth, a real stair (`z3-cam-3500`, `z3-live-tunnel`); two small leftovers, N6 and N7 |
| 7   | `road-far`'s hard left edge                   | fixed (`z1-cam-0290`)                                                                                           |
| 8   | zone join: straight cut, double exposure      | fixed by the two forest giants (`z1-cam-1100`, `z1-live-exit-1400`); each trunk hides the hero for about 25 px  |
| 9   | giant tree's roots floating                   | fixed (`z1-cam-0290`)                                                                                           |
| 10  | lintel's tuft floating                        | fixed (`z2-cam-1560`)                                                                                           |
| 11  | bamboo bridge short of its pier               | fixed (`z2-cam-1850`)                                                                                           |
| 12  | earth butting masonry, water's straight start | fixed: earth bank, stepped masonry cap, reeds (`z2-cam-1260`, `z2-cam-1560`)                                    |
| 13  | Upper Tiers back wall's straight cut-outs     | fixed: stepped broken ends (`z4-cam-4950`, `z4-cam-5240`)                                                       |
| 14  | Lower Tiers back wall's straight left end     | fixed (`z3-cam-3204`)                                                                                           |
| 15  | blocky cloud flash                            | fixed (`z4-live-mast-hum`)                                                                                      |
| 16  | kerb strips ending in mid-wall                | fixed                                                                                                           |
| 17  | front-layer things standing on nothing        | fixed: treetops on the Lower Tiers, dry grass on the Upper Tiers; the road's log is sunk                        |
| 18  | grass tuft on a bare wall                     | fixed: it hangs from a lip now                                                                                  |

Also done and good: parakeets burst from the crown at a leap (`z1-live-cart-leap`), the tuft is
drawn in the cape's colours, the road's fill has roots, boulders, carved blocks and burrows, every
riser has a nose, the causeway and the islet have heights, the front water matches the moat, the
Lower Tiers' wall has pried-out sockets, vines, geckos and two gaps to the sky, the bolt comes
from the top of the screen and the mast's tip is clear of the HUD, the last ride has rain, the
shafts have corner stones and real tier lips, and the rides' canopy is the road's forest.

## New, or still cut off, floating or broken

| #   | What                                                                                                                                                                                                                                         | Where                      | Shot                             |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | -------------------------------- |
| N1  | The shaft wall and the hoist's towers end in a straight bottom edge in mid-sky, a band of cloud and canopy under them, while the gate, the cart and the wheel sink into that haze with no wall under them; two small flames hang at the left | hoist ride, t ≈ 60–90      | `ride1-hoist-early-072`          |
| N2  | A strip of the shaft's plate (ferns, roots, a trunk) with a straight top edge stands in the sky gap over the back wall, and two pale blocks float left of it; it pops out when the ride ends                                                 | hoist ride, t ≈ 400–420    | `ride1-hoist-409`                |
| N3  | The shaft wall stands behind the crane to the top of the screen and pops out as the ride ends                                                                                                                                                | last ride, t ≈ 210–220     | `ride3-last-216`                 |
| N4  | Brown wavy strands (smoke or lianas) hang in the air over the offering, their tops ending in nothing                                                                                                                                         | Lower Tiers ≈ 880          | `z3-cam-3790`, `z3-cam-3972`     |
| N5  | The front treetops stand 8 px over the tunnel's floor: a fighter's shins and the crate's foot are behind leaves                                                                                                                              | Lower Tiers 368–512        | `z3-live-tunnel`, `z3-cam-3500`  |
| N6  | A 16 × 5 px sliver of a far layer (sky and orange) shows through the tunnel floor under the crate                                                                                                                                            | Lower Tiers ≈ 450, rise −3 | `z3-cam-3500`                    |
| N7  | A see-through tread lies over the barrel at the stair's foot                                                                                                                                                                                 | Lower Tiers ≈ 512          | `z3-cam-3500`                    |
| N8  | The gully's open part is still a straight-edged window to the far forest beside the brick panel                                                                                                                                              | Jungle Road 448–512        | `z1-cam-0580`                    |
| N9  | The second hanging block (top 56) hangs at chest height in the middle of the fight's run; fighters pass in front of it                                                                                                                       | Summit 244–276             | `z5-cam-6108`, `z5-boss-p2-bolt` |

## Fixes for every mark under 8, in order

### Jungle Road: lighting 7.5

1. The hollow's lamp is unlit: give it a flame, a round amber pool (α about 0.35) and a halo.
2. Lay four or five soft dapples on the walk line and on the cart's top where the shafts land.
3. N8: carry the shaded earth back across the gully to two thirds of its height, roots down the
   left side as on the right.

### Lower Tiers: composition 7.5, effects 7, lighting 7, grading 7.5, terrain 7.5

1. N5, N6, N7 first: lower the treetops 12 px between 360 and 520 (or raise the tunnel floor to
   rise 8), fill the floor's hole at 450, drop the see-through tread.
2. N4: either pale incense smoke that rises and fades (two frames, 12 px tall), or lianas that
   hang from the wall's lip. Not brown strands in the air.
3. Lighting: the midday sun still casts nothing. A short teal shadow down to the right under each
   scaffold deck, the hanging block, the covers, the fig tree and the derrick, and a 2 px contact
   shadow under props. The tunnel's lantern needs its amber pool on the floor and the stack.
4. Effects: dust is the zone's own effect and it cannot be seen. A puff off the torn facing and
   off a deck every two seconds, pebbles when a fighter lands on a deck, the grass lip moving.
5. Composition and grading: three wall bands still lie behind the paving on screens 3 and 4
   (`z3-cam-3790`). Push `tiers-far` further toward the sky's blue, and shade the wall under the
   walk line darker toward the treetops, so the paving is clearly the lightest band.
6. Terrain: screen 3 (704–1040) is level but for the landing. Link the pit at 640–688 to the
   niche under it (drop in, walk out under the terrace at about 720), or step the terrace down
   16 px for 80 px before the crane yard.

### Upper Tiers: terrain 7.5

1. The pillow-block fill is one cell to the bottom of the screen on screens 3 and 4
   (`z4-cam-5240`, `z4-cam-5424`): break it into courses with two more cells, three sockets where
   blocks fell out, lichen streaks, one dark niche with a swift's nest.

### The Summit: terrain 7

1. Under the walk line the wall is the same bare pillow fill: the kit's teeth, a cornice shadow,
   a drain, lichen, and the broken left edge carried two courses down.
2. N9: raise the second hanging block to top 72 or move it to 300–332 over the plinth's steps,
   out of the fight's run.
3. One more thing to stand on that the boss cares about: the crane's winch drum (about 60–100) as
   a step of rise 32, so both ends of the run have a perch.

### The three rides: all six marks

1. N1: the shaft and the towers must stand on the moat's platform from the first tick. Start the
   first shaft plate at the hoist's foot (or add a foot plate under it), keep the moat's wall
   under the gate and the cart until they leave the screen, and hide the fire baskets' flames when
   the ride starts.
2. N2 and N3: at the end of a ride, fade the shaft's layers out before the next zone's back
   layers fade in, or clip the shaft under the arriving terrace's walk line.
3. Effects on the pedestal ride (`ride2-pedestal-*`): nothing but the scenery moves. Add the sway
   of the rope, leaves starting to stream left in the second half, a far flash in the cloud near
   the top, swifts.
4. Composition: for the middle 200 ticks of each ride the right half of the screen is one wall.
   Put two things on each shaft that pass once: a looters' ledge with a lamp and a crowbar, a bird
   leaving a niche, a rope end swinging.
5. The faint pale band at `ride2-pedestal-368`.

## Next round

The Moat is done: leave it. One short list each closes the Jungle Road (lighting) and the Upper
Tiers (fill). The work is in the Lower Tiers' light, dust and tunnel leftovers, the Summit's wall
and blocks, and the three ride moments N1–N3.
