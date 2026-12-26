# Judge, round 7: causeway

{'environment': 8.5, 'composition': 8, 'effects': 7.5, 'light': 7, 'grading': 8, 'tiles': 8}

## best

Do not touch these. (1) The gate screen (offset 540 to 610): the broken gate with the fig on it, the island's tower framed inside, the great lotus arch under it, the sunken naga and the False Naga gliding by. With raiders on it, this frame could hang beside the approved ones. (2) The hazy gold sky and the pale island that comes nearer; it is air, not a second stage, and its size steps are not seen in play. (3) The painted trees: the landing tree and the leaning shore tree grip their stones, fork, thin and end in points; at 3x I found no root or branch cut on a ruler line. (4) The weir with its two falls and the stork's nest over empty water. (5) The dark, quiet water at the foot. (6) Red-brown raiders and the black hero stand out at once on every fight floor. (7) One family of honey stone and old wood, with colour kept for the kingfisher, the jar, the candles and the lamp.

## toEight

Light (7): one thing holds it down, and it is the kind this owner looks for first. A straight vertical edge stands in the open sky and lake at world x 4800, about 10 percent darker on its right side, in view for some 200 px of walking after the last wave. It is the left edge of pool-air.png, which starts at full strength in its first column. Ramp that edge away and light is 8, because the rest is calm, comes from the upper left and has clean value steps. The see-through forest over the lake in the same 120 px is the smaller half of the same fault. Effects (7.5): there is plenty alive (falls, stork, egrets, kingfisher, swinging crane, the snake), but the fish hang in one evenly spaced string under the arch, the boat house and the quay, and the far fish rings begin as a hard white bar that reads as a bug on the screen. Break the string into loose small groups and start the ring soft, and it is 8.

## ownerSays

1. This one is good, the broken gate with the temple behind it is great, keep it.
2. But why is there a straight line in the sky near the big tree at the end? It is cut off, fix it.
3. The fish are all in one line like a necklace, and I cannot see the boat in the boat house clearly.

## drawnByCode

1. assets/backdrops/neak-pean/pool-air.png: a script-made shade wash whose left edge is cut on a ruler line (alpha 65, 42 and 26 already in column 0); seen in the causeway's sky at world x 4800
2. dress/cw-rise-0.png and cw-rise-1.png: the fish ring starts as a near-white solid bar and then a white box; under the great arch, cut by its edge, it looks like a square bracket
3. dress/sunk-post.png (22 December, the old set): cream, clean, with a teal side face in three-quarter view and a bright rim; it looks plastic beside the new honey stone of the stair
4. The shoals of the causeway in neak-pean-drowned.js: one fish painting set out at equal distances on one shallow curve, so it reads as placed by a script
5. dress/cw-lamp-post.png: a log as thick as the hero, cut level and set on a thin plank deck with no lashing or foot
6. dress/cw-sunk-lintel.png: the square block behind it has a ruled right side against open water, and the lintel with its four round bosses reads as a machine
7. dress/cw-boathouse.png: the boat is cut so low that only its rail and ribs are over the water; softer and more red-brown than the stone round it
8. dress/cw-end-shore.png beside dress/cw-shore-tree.png: two paintings of wall side by side, whose cap height, colour and courses do not meet (a small vertical break left of the roots)

## faults

1. place: Offset 1030 to 1250, after the last wave on the way to the shore tree (camera 4416 to about 4640). Picture x 732 at camera 4434, x 636 at 4482, x 441 at 4579; y 92 to 280, right of the leaning tree
   fault: A straight vertical line stands in the open sky and lake: everything right of it is about 20 to 25 levels darker and greyer. It is the left edge of pool-air.png (scene pools, laid at -240, world x 4800), which is at full strength from its first column. It moves with the road, so the tree does not hide it, and the player walks at it for about 200 px. This owner looks for cut things first.
   fix: Remake assets/backdrops/neak-pean/pool-air.png so that its alpha rises from 0 to its full value over the first 200 to 240 columns, in at least 14 small steps with a ragged or dithered border between them, or start the layer at -420 with that ramp. Then check cameras 4420, 4482, 4579 and 4640. No new painting is needed.
   weight: high
2. place: Offset 1150 to 1260 (camera 4579 to 4670), picture x 230 to 640, y 60 to 270, behind and right of the shore tree
   fault: The forest of the Pools fades in over the lake: giant trunks stand half see-through with the horizon, the far palms and the water showing through them. For two or three seconds it looks like two pictures laid over each other, which is the opposite of one painting.
   fix: In neak-pean-scene-pools.js take the fade off pool-mid, pool-under and pool-bank and let them come in solid from the right edge with their own parallax, under the canopy front. Or keep the fade but finish it within about 30 px of camera while the leaning tree's crown fills the middle (camera 4540 to 4570).
   weight: middle
3. place: Offset 740 to 1010 under the quay and boat house (picture x 420 to 690, y 380 to 400); offset 560 to 650 under the great arch (x 275 to 500, y 395 to 412); offset 110 under the quay arch (x 380 to 500, y 395)
   fault: Six to ten copies of the same small carp swim at equal distances on one shallow curve, like beads on a string, in most screens. It is the one moving thing under the water that looks set out by a script.
   fix: Split each shoal in neak-pean-drowned.js into one loose group of three or four and one single fish, with uneven gaps (8 to 40 px), rows 6 to 14 px apart and two sizes, and leave one of the three screens empty. Use the three sizes in chatgpt/rework/o-fish-small.png, the deeper ones smaller and bluer.
   weight: middle
4. place: Offset 740 to 1100, the boat house (picture x 575 to 768, y 285 to 340 at offset 830; x 375 to 565 at offset 1100)
   fault: The boat has no body: only its rail, ribs and paddle stand over the water, so it reads as a wooden frame or a rope. The room round it is the darkest and reddest patch of the screen, so the eye goes there and finds nothing clear.
   fix: Cut again from chatgpt/rework/cw-boathouse.png, where the boat has a full planked hull: lift the boat 6 to 7 px so that two rows of hull planks stand over the water line, and lower the shelf wall behind it if room is short. Pull the darkest red-brown toward the deep brown of the crane's shade.
   weight: middle
5. place: Offset 22 at the foot of the stair (picture x 312 to 335, y 292 to 370 at offset 20; x 30 to 56 at offset 110)
   fault: The small stone post is from the old set of 22 December: bright cream, a clean light rim, and a teal side face that shows it in three-quarter view. It is the palest hard thing in the screen, and it stands exactly in front of the white dead tree, so the two melt together.
   fix: Take out sunk-post here and set the broken standing post from the right end of chatgpt/rework/c-gallery.png in its place, cut plain, about 14 by 34 px, in the palette of cw-weir. Move it 20 px left so that the tree's trunk is free. Or leave the place empty.
   weight: middle
6. place: Offset 560 at picture x 377 to 400, y 293 to 299; offset 700 at x 368 to 382, y 294 to 299
   fault: A hard white bar, then a white box, blinks on the far water. Under the great arch the stone cuts its top and it looks like a bracket left over from a menu. It is brighter than anything on the lake.
   fix: In cw-rise drop frames 0 and 1, begin with frame 2, and lower the brightest tone to the pale jade of the plate's own glints. Move the rise at x 214, y 148 about 12 px down, so that no arch cuts it.
   weight: middle
7. place: Offset 1000 to 1100, the last wave's floor (picture x 455 to 610, y 90 to 260)
   fault: The right half of the crane screen is packed: the hanging load, the stone sledge, the egret, the tree's crown, the forked post and the rope stand over and behind each other in the same ochre and olive, just where up to five fighters meet. The left half is well spaced.
   fix: Move the cover cw-sledge about 24 px left so that it stands between the crane's legs and the edge with air on both sides, and take the egret off it here, or let it sit on the shore post. Let the forked post of cw-mooring stand clear against the lake.
   weight: middle
8. place: Offset 100 to 150 on the weir's head (picture x 180 to 245, y 175 to 258)
   fault: The broken crate, the stork's nest, the dead tree's arms and the hero stand on one spot. The stork, the best living thing of this screen, sits behind a box as the player climbs up.
   fix: Shift the crate (crate: at(6)) one and a half blocks right, or move the nest tree 30 px left in cw-near.png, so that the nest stands alone over the water while the hero is on the weir.
   weight: low
9. place: Offset 738 on the boardwalk (picture x 297 to 320, y 148 to 242 at offset 740)
   fault: The lamp post is a log as thick as the hero, cut level, and set down on planks a third of its width. Nothing holds it, so it looks placed there.
   fix: Lay it behind the deck and let it run down into the water like the boardwalk's other posts. For the missing lower part and lashing cut a whole post from chatgpt/rework/cw-walk.png, or order: one weathered hardwood mooring post seen flat from the side, 9 px wide and 80 px high, rope lashing at 34 px from its foot, wet and mossy below, a short arm to the right with a small bamboo lantern, light from the upper left, in the wood of cw-walk.png.
   weight: low
10. place: Offset 290 to 340 (picture x 575 to 665, y 80 to 240)
    fault: The island's tower stands exactly inside the bamboo lookout, behind its brace and brown cloth. Two towers in one another make the one confused spot of a calm screen; it clears again 60 px later.
    fix: Shift the pace of steps 1 and 2 of the island (PACES in neak-pean-scene-causeway.js) by about 25 px so that the tower passes left of the lookout sooner, or move cwLookout48 one block right on its pillar.
    weight: low
11. place: Offset 170 to 260 under the quay (picture x 365 to 455, y 330 to 420 at offset 110)
    fault: The drowned lintel with its four round bosses and pale tip over the water reads as a machine part or a boat, not as a temple stone, and the square block by it ends in a ruled right side.
    fix: Replace it with a plain cut of the fallen lintel in chatgpt/rework/cw-lintel-b.png (four lotus flowers, broken right end), laid at a slight angle wholly under the line, and leave the square block out.
    weight: low
12. place: Offset 1030 to 1130, the shore wall (picture x 410 to 475, y 272 to 335 at offset 1140)
    fault: Three walls meet beside the tree: grey cap stones on the left, honey ones under the roots, larger blocks on the right. Cap height and courses jump by about 2 px at the first joint. Only a second look finds it.
    fix: Lower cw-end-shore's cap to the row of cw-shore-tree's cap and tone its two grey stones to the honey, or let the left root of the tree's painting (chatgpt/rework/cw-shore-tree-b.png) lie over the joint.
    weight: low
