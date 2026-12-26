# Judge, round 7: pools

{'environment': 8.5, 'composition': 8, 'effects': 8, 'light': 8.5, 'grading': 8.5, 'tiles': 7.5}

## best

Do not lose these when mending.

1. The calm hazy jade and cream wood behind everything. Its colour strength measures almost the same as the approved first zone: mean saturation 0.32 to 0.37 against 0.29 to 0.31.
2. The giant tree with its walk-under root at offset -90 to 60. Tree, root and ledge read as one painting, and the feet spread over the stones.
3. The candle vault, the one warm place on that screen.
4. The sanctuary screen (offset 700 to 900): temple, two nagas, two stone lotuses to cross on, one light shaft and an empty sky round it. This is the best screen of the zone and stands beside the approved ones.
5. The four carved spouts, each with its own real pour.
6. The fig that grips the dividing wall.
7. The lion's gush, and the emptied pool filling to clear jade once the hero has left it.
8. The whole ride down: brick, silt with shells and jars, carved frieze, two lit niches with raiders, the buried bell, then the jade hall opening below.
9. The dark quiet water at the foot, and fighters that read at once.

## toEight

Only tiles is under 8 (7.5). Three things are missing.

1. The stair and kerb module of the stone kit (cap, two upright slabs, one red brick) is stamped at least five times: at the fig wall's foot, both sides of the horse kerb and three times on the steps of the ox kerb. It needs one or two other step pieces. Cut them from chatgpt/rework/o-kerb.png or o-kit.png, or flip and vary them.
2. The ride and the hall under it meet on level dark edges. The shaft's last earth ends on flat lines and square corners over the pale vault. It needs a ragged foot.
3. The root of the broken roof hangs from nothing.
   With those three and the hoist's loose rope mended, I would bet on this owner's yes for the whole zone.
   Composition stands at 8, not higher, because the first screen (tree, chapel, silt heap, vault, elephant, stage) and the fig and bridge screen have no empty ground between things, as the approved screens have.
   Effects stands at 8, not higher, because the fish swim in a ruled row and the drone lies over the water instead of in it.

## ownerSays

1. Yes, this one is good: the big tree, the elephant with the water and the temple with the two nagas look old and real. Keep it.
2. Why is one rope of the lift cut off? It just stops above the planks and holds nothing, and I look at it the whole way down.
3. The lotus and the green leaves look stuck on, they do not lie on the water, and the small fish all swim in one straight line.

## drownedByCode_unused

none

## drawnByCode

1. ride/np-cradle-0..3.png and np-cradle-jade-*.png: the back left rope is a mended stump. It bends, thins to two pixels and stops at the middle of the deck's back edge with no knot. In the painting (chatgpt/rework/o-hoist.png) a jar stood there and hid its foot; the jar was taken out.
2. dress/cz-roots-64.png (conduit dress, offset 352, 'hang'): a pale root whose cut tip floats about 13 px under the soil. It is seen in the last part of the ride and at the landing.
3. ride/np-hoist-shaft.png, last rows: the earth ends on level black lines and square steps over the pale vault. Two paintings that do not meet.
4. dress/pl-lily-bloom.png and dress/pl-pads-b.png: flat bright green discs with a hard dark teal outline, seen from above and standing upright on the water line like stickers. They are brighter and simpler than all round them.
5. assets/sprites/fx/npReed.png (the divers' reed): a straight two-tone green bar with a flat top. It is cut from a painting but reads as a rectangle drawn by code.
6. Shoals from neak-pean-drowned.js and BARBS in neak-pean-air-pools-fish.js: same size, same gap, same row. A ruler line of fish.
7. dress/np-drone-0..3.png: well painted, but laid over the water with its full black outline and no tint, so it lies on the picture and not in the pool.
8. dress/pool-fig.png: the black hollows between the trunks end on one level line, and the pale sky begins straight under it.
9. Emptied pool while the hero stands in the returning water: a flat olive see-through band with a ruler-straight foot and few marks in it.
10. kit-np-pools.png: the step module with two upright slabs over one red brick repeats.

## faults

1. place: The hoist, zone offset 1060 to 1150 and the whole ride down (offset 1155 to 1430). Rope foot at picture x 610, y 262 (ride 1245); x 520, y 262 (ride 1275); x 345, y 262 (ride 1305).
   fault: One of the four ropes that carry the lift is cut. It bends, gets thin and stops at the middle of the deck's back edge with no knot, while the other three have fat knots at the corners. The hero stands beside it for over half a minute on a plain dark wall. This owner looks for cut things first.
   fix: Cut the cradle again from chatgpt/rework/o-hoist.png and leave the painted jar where it stands: it hides the rope's foot, as the painter meant. Or move the fire pot's post about 14 px to the right so that its foot stands before the rope's foot, and move the glow and the torchlight with it. Do the same in np-cradle-0..3 and all np-cradle-jade-* pictures.
   weight: high
2. place: Last part of the ride and the landing: picture x 712, y 244 (ride 1395), x 712, y 293 (ride 1388), x 573, y 35 (Conduit offset 230).
   fault: A pale root hangs from nothing. Its cut tip begins about 13 px under the soil, before a bare wall, while the two darker creepers beside it do come out of the soil. It is the lightest thing there, so the eye goes to it.
   fix: Lift dress/cz-roots-64 by 14 to 16 px so its top goes behind the ragged soil, or draw the soil's edge (np-hoist-mouth) in front of it. If it then hangs too short, take a longer root from chatgpt/rework/d-roots.png with its thick end hidden in the soil.
   weight: middle
3. place: Ride 1380 to 1395: picture x 0 to 210, y 310 to 365 (ride 1380), and x 716 to 768, y 260 (ride 1388 and 1395).
   fault: The brown earth of the shaft ends over the pale jade vault on level black lines and square corners. For some seconds one sees two paintings laid one on the other, not a hole broken through a roof.
   fix: Give the shaft's last rows a ragged foot: cut hanging earth, stones and root threads from chatgpt/rework/d-roof-hole.png over the join. If that does not fit, order a painting: "underside of broken earth and laterite, seen flat from the side, 384 by 48 game px, ragged lower edge with stones and hair roots, dark brown turning jade at the foot, light from below, plain pink ground, to match d-roof-hole.png".
   weight: middle
4. place: Full pool: x 637, y 258 and x 527 to 572, y 267 (offset 120). Great pool: x 485, y 258 (offset 670), x 270, y 257 (offset 760).
   fault: The lotus and the two pads stand upright on the water line like a wreath on a wall, half in the air. They are a brighter, cleaner green with a harder outline than anything near them. They look stuck on, and one stands beside the temple, the best picture of the zone.
   fix: Replace pl-lily-bloom and pl-pads-b in POOLS_FLOATS with pieces from chatgpt/rework/g-lake-plants.png: flat pads seen from the side, muted olive, one cream bloom on a stem. Set them so that the pads lie on the water row.
   weight: middle
5. place: Full pool x 440 to 640, y 316 (offset 120); lake at the foot x 450 to 620, y 420 (offset 310); great pool x 440 to 600, y 325 (offset 760).
   fault: Five to seven equal small fish swim nose to tail on one straight row with equal gaps, in three waters of the zone. It reads as a dotted line made by a machine, not as life.
   fix: In neak-pean-drowned.js and BARBS (neak-pean-air-pools-fish.js) give each fish its own depth (6 to 8 px up or down), uneven gaps and its own small rise and fall. Mix in the two larger kinds of chatgpt/rework/o-fish-small.png. Three or four fish are enough in a pool.
   weight: middle
6. place: Great pool, x 380 to 450, y 280 to 318 (offset 760); x 65 to 145, y 283 to 320 (offset 940).
   fault: The machine fish has a full black outline and full contrast while all else under the water is dim and green. It lies on the picture, not in the pool, and takes the eye from the temple. The idea is good: it tells of the boss.
   fix: Do not touch the drawing. Show it at alpha 0.6 to 0.7 over the water, as the barbs already are at 0.5, or draw it once under the water's sheet and once over it at half strength. The red eye may stay bright.
   weight: middle
7. place: The hoist's deck: x 560 to 750, y 225 to 265 (offset 940 to 1110) and the whole ride.
   fault: The deck is seen from above, planks running back and four ropes in depth, while everything else in the zone is flat from the side (rule 4). Fighters stand on the front rim of a tray. The approved lift in the sanctuary picture is flat.
   fix: Not for tonight if the rope is mended. Else order a new cradle: "bamboo hoist cradle, dead flat side view, no top surface seen, 111 px wide, deck of split bamboo 14 px thick with three cross logs under it, two thick ropes knotted at the ends of the deck and meeting at an iron hook 66 px above, old matte straw-brown bamboo, light from the upper left, plain pink ground, same wood and rope as o-hoist.png".
   weight: middle
8. place: Steps and kerbs: x 285 to 360, y 240 to 390 (offset 940); x 600 to 632, y 305 to 390 and x 445 to 478, y 290 to 390 (offset 580); x 277 to 312, y 325 to 385 (offset 310).
   fault: The same block of two upright slabs with a moss drip over one red brick is stamped at every step, three times side by side at the ox. It is the one place where the tile grid shows.
   fix: Give the step column of kit-np-pools two more faces cut from chatgpt/rework/o-kerb.png or o-kit.png (one long block, one broken corner), and let the three steps at the ox each take another one.
   weight: middle
9. place: First screen, x 380 to 768, y 80 to 390 (offset 20).
   fault: Chapel, silt heap, vault, elephant and stage stand shoulder to shoulder with the same sharpness. No empty ground lies between them, and the heap touches the holy chapel. The approved screens leave air between two things.
   fix: Move the silt cover (at(10), pool-silt-cover) about 16 px to the right or use the lower heap pool-silt-low there, so that a strip of pale wood shows between chapel and heap.
   weight: low
10. place: Great pool x 420, y 232 to 275 (offset 760); full pool x 667, y 235 to 275 (offset 120).
    fault: The diver's breathing reed is a stiff green bar with a flat top, right before the temple. At normal size it reads as a peg.
    fix: Use the bent reed or the one with a hanging leaf from chatgpt/rework/np-reed-tell.png, in its own dry brown, in place of sprites/fx/npReed.png.
    weight: low
11. place: The fig on the dividing wall, x 360 and x 408, y 153 (offset 310).
    fault: The black hollows between the trunks stop on one level line, and the pale sky begins straight under it. It is a small cut, but in a tree, where this owner looks.
    fix: Cut dress/pool-fig again from chatgpt/rework/o-fig.png with the hollows either all open or closed down to where the roots cross, so that no dark patch has a flat foot.
    weight: low
12. place: Emptied pool after its fight, x 100 to 415, y 347 to 368, while the hero still stands in it (offset 560, 6 to 16 seconds after the fight).
    fault: The water that comes back stops at the knee as a flat olive band with a straight foot and looks like mud. Only after he leaves does it become the clear jade pool, and then he has gone past it.
    fix: Tint the shallow stage toward the full pool's jade and put the ripple marks of the other pools in it. If the engine allows, let it rise one step more while he wades.
    weight: low
13. place: Way in from the causeway, x 185 to 260, y 340 to 390 (offset -90).
    fault: The small weir falls in a hard W shape with two square holes. Beside it a pale grey strip of the wall's foot stands in the blue water with a straight edge on both sides.
    fix: Pour a softer lip from chatgpt/rework/w-overflow.png or w-falls-b.png over pool-weir. Give the wall's foot (pool-way-corner) the water's own tint instead of grey.
    weight: low
14. place: Bridge over the emptied pool, x 60 to 430, y 185 to 370 (offset 580); raider at x 100, y 340 (offset 660).
    fault: The bridge's posts have a dark reddish outline above and almost none from their middle down, as if two pictures met there. Behind them wall, basket and earth are one brown, so a brown raider under the bridge reads less well than anywhere else in the zone.
    fix: Give the lower half of the posts the same outline as the upper half, cut whole from chatgpt/rework/o-bridge.png. Darken pool-wall-dry one step toward teal-brown behind the walk line.
    weight: low
