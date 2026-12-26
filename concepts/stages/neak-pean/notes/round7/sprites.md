# Judge, round 7: sprites

{'counted': 1377}

## bad

1. file: apps/web/games/steel-and-dust-2/assets/backdrops/neak-pean/dress/ed-hide-canoe.png
   seenAt: zone 0 (edge), about 0:594 to 0:662, behind the leaning tree (on screen from about 0:520 to 0:760)
   why: recoloured flat
   note: In game it does not read as a canoe. It looks like a smooth brown loaf or thatch hood on two small bundles of pegs. The planks, patch, ropes and moss of the painting are lost in the shrink to 116 px wide and the brown grading in np_zone_edge_things.dugout().
   cure: Order a new painting: an old dugout canoe turned keel up on two low trestles of crooked branches tied with rope; flat side view, bow to the right, 68 x 36 game px painted large, light from the upper left, matte grey-brown teak matching chatgpt/rework/ed-jetty and the landing. Must read at that size: a sharp keel ridge on top, two pointed raised ends, three dark plank seams, one pale resin crack, a shadowed hollow under the rim, a torn mat hanging from it. No thatch, no smooth dome. Cut it plain. chatgpt/rework/ed-canoe-up.png recut without the brown grading is the only choice already on disk.
   weight: high
2. file: apps/web/games/steel-and-dust-2/assets/sprites/fx/falseNagaBlow.png
   seenAt: zone 5 (island) boss fight, above the False Naga each time it lies venting (shots at 5:200, ticks 800, 1200, 2200)
   why: too coarse
   note: A flat white and grey blocky cloud with no edge line. Its blocks are several times larger than the pixels of the snake right under it, so it looks like clip art pasted on the boss at the moment the player hits it.
   cure: Order a new painting replacing chatgpt/rework/x-steam.png: the same beats (puff with a stem rising, full billow, breaking into wisps) on magenta, with pixels as fine as the snake's in x-idle (about three times finer than x-steam), ragged thin wisps, soft warm-grey shading in 5 or 6 tones, light from the upper left. Cut at two sheet px to a world px, like the boss, in np_false_naga_blow.py.
   weight: high
3. file: apps/web/games/steel-and-dust-2/assets/sprites/fx/falseNagaSteam.png
   seenAt: zone 5 boss fight, small puffs drifting off the venting snake
   why: too coarse
   note: Same chunky x-steam cloud in the small size.
   cure: Cut from the same new finer steam painting ordered for falseNagaBlow.
   weight: middle
4. file: apps/web/games/steel-and-dust-2/assets/backdrops/neak-pean/ride/np-well-throat.png
   seenAt: ride from the Conduit up to the Island (4:1350, ticks 60 to 130)
   why: cut
   note: The top of the corbelled brick mass ends on a dead straight dark line about 215 world px long, with a thin strip of green rubble set on it, against the lake behind. It reads as two pictures laid together.
   cure: Plain cut of the torn paving in chatgpt/rework/i-holes.png (broken courses, fallen blocks) laid unevenly over that rim, so the top steps up and down. If that does not meet it, order: a broken stone well rim, side view, 216 x 28 game px, uneven top with two or three blocks missing, roots and moss hanging down over the joint, light from the upper left, matching np-well-throat and the island paving.
   weight: middle
5. file: apps/web/games/steel-and-dust-2/assets/backdrops/neak-pean/ride/np-overflow-5.png
   seenAt: end of the same ride, the raft reaching the Island rim (4:1350, about tick 170); strips np-overflow-3 to 9
   why: cut
   note: For about a second the well running over is a box of water: near-upright sides and a nearly level bottom edge, its gaps filled with one flat ink by filled() in np_water_overflow.py.
   cure: Recut from chatgpt/rework/w-overflow.png without the flat fill, ending the tongues at different heights and thinning them at both ends; if the four painted looks cannot close without the fill, order six beats of water spilling over a round stone rim, side view, 184 x 124 game px, ragged tongues, no straight side and no level foot.
   weight: middle
6. file: apps/web/games/steel-and-dust-2/assets/backdrops/neak-pean/dress/np-drone-0.png
   seenAt: zone 3 (pools), swimming in the pool about 3:850 to 3:1100; four frames np-drone-0 to 3
   why: too coarse
   note: The painted drone loses its carving when shrunk and reads as a small flat toy fish against the soft pool wall.
   cure: Order the drone from chatgpt/rework/x-drone.png repainted for about 44 game px of width, with larger plates, two or three tones per plate and a dimmer underwater palette, then cut it plain.
   weight: low
7. file: apps/web/games/steel-and-dust-2/assets/backdrops/neak-pean/dress/pale-stage.png
   seenAt: zone 1 (gallop), the elders' stage passing behind the raft (ride tick about 1150)
   why: other
   note: Painted, but three identical X braces and a reflection of evenly repeated chevron dashes look ruled. Passes quickly and sits back in the haze.
   cure: Break up the reflection into uneven, fading strokes; recut the stage from chatgpt/stages.png leaving one brace out. Polish only.
   weight: low
8. file: apps/web/games/steel-and-dust-2/assets/sprites/lake/np-fence.png
   seenAt: never drawn: no neakPean zone places a fence
   why: unused
   note: The mission's lake sprite set names npFence, so it is loaded. Pale bamboo with flat teal shade.
   cure: Take npFence out of the neakPean entry in src/data/lake-sprites.js, or leave it; the player never sees it.
   weight: low
9. file: apps/web/games/steel-and-dust-2/assets/backdrops/neak-pean/fx/reeds-0.png
   seenAt: nowhere: reeds-0 to 3 are fully transparent
   why: unused
   note: Four empty 8 x 44 pictures are loaded.
   cure: Drop them from the mission's art list and their maker.
   weight: low

## censusOpen

1. edge #11 Cover: the dugout on trestles - dress/ed-hide-canoe.png is now cut from rework/ed-canoe-up, but still reads as a brown loaf or thatch hood on two bundles of pegs
2. island #17 The raiders' bamboo barricade - sprites/lake/np-fence.png dates from before the census was last saved (26 Dec 11:24), still pale bamboo with flat teal shade; never drawn in this mission

## summary

The mission loads 1377 pictures and strips. I found no object or figure that a script still draws: the makers I checked cut ChatGPT or ComfyUI paintings, and the census items have been replaced, apart from the two lines listed. The water and light sheets are made by code, which the rules allow.

In game, what the owner would most likely send back:

1. The upturned canoe cover near the start reads as a loaf or thatch hood.
2. The boss's steam clouds are far coarser than the snake under them.

Next in line are two brief moments on the ride up to the Island: a ruler-straight rim at the top of the well, and the overflow that shows as a box of water. The rest is polish.

What I did not settle:

- A row of identical wave crests showed along the causeway only in shots that jumped there after the gallop. Continuous play from the gallop into the causeway did not show it. That film did not reach the later flood waves, so it is not listed.
- Census status comes from the files, the scripts and the contact sheets, not from checking each of the 161 lines in game.
- Nothing was tried on a real phone.

I changed no game file and ran no tests. My pictures are in work/inspect/r7.
