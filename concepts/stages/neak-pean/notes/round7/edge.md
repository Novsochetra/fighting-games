# Judge, round 7: edge

{'environment': 8.2, 'composition': 8.1, 'effects': 7.4, 'light': 7.3, 'grading': 7.8, 'tiles': 8.1}

## best

Do not lose these. (1) The great tree on its two arches (offset 460-620): tree, roots, turf and red stone are one painting; roots bend over the edge, fork and thin out. This is the exact cure for the owner's first remark, and the best screen of the scene. (2) The painted laterite dyke with its culvert, the buffalo's head in the far mouth, and rust stains on the vault. (3) The story in order: rice fields in haze, stair, lake opening behind the palms, broken sluice with its slanting gate leaf and the fall behind it, camp under the tree, hut, gong, jetty. (4) The calm background: two or three soft tones, a low treeline, nothing fighting the raiders. Raiders with cream hats and brown skin read at once over the teal. (5) The gong pavilion alone against the sky at offset 900-1000, with empty lake to its right.

## toEight

Effects 7.4: no living fire, candle or lit lamp in the whole zone, although the colour script asks for candles and a campfire and most of the approved screens have a flame. From offset 400 to 550 almost nothing moves behind the road (1.0 to 1.6 % of the picture changes in 8 ticks, against 3.5 to 4.8 % elsewhere). The temple island turns see-through in the open. One small painted fire with smoke, a lit culvert lamp, a few rings on the lake seen through the tree's arches, and the island swapped behind solid things would reach 8. Light 7.3: the low sun at the left is right and calm, but it is the only light. Rule 5 of the direction (one warm light with its pool on what stands near it) is met in no screen: the post lantern is out, the spirit house shows no flame, and the culvert lamp is a pale beige box with a faint brown disc. Lighting the culvert lamp and adding one fire on the dyke gives two warm places against the jade. Grading 7.8: unity is very good, but clouds, treeline, grass and rice fields all lie in the same khaki-olive, so the morning looks slightly sour rather than gold. Turn the cloud undersides from olive to dove blue-grey, as in the approved first zone, and let one small orange accent stand in each screen. The meeting of the two lakes behind the mooring tree also needs one tone.

## ownerSays

1. The tree over the stone is good now, the roots are not cut any more. Keep it.
2. Why does the temple on the island become transparent and disappear when I walk, and then come back at another place?
3. It is nice and calm, but the lamps are not burning and there is no fire. Make it feel more alive, like the first zone of Beng Mealea.

## drawnByCode

1. edge-front.png (cattails, lotus leaves, fern, mooring post): smooth flat fill between a light edge and a thick dark teal outline, the smoothest and most toy-like things in the picture. The cattails, the lotus and the fern each come twice in the zone.
2. edge-reveal.png and edge-isle.png (temple island): foot is a ruler line, right end cut in a square corner, plum-grey shade on the trees, dashes instead of a reflection. The see-through fade is done by code.
3. ed-canoe-moored.png: grey canoe without the ink line of its neighbours, a dashed dead-straight cream rim, and a right third with another grain, as if two pictures were joined.
4. ed-glow-lamp.png: a faint round brown disc with a readable edge behind the culvert lamp. ed-lamp-hung.png reads as an unlit beige box.
5. ed-drip-*: white dashes two pixels wide, whose splash lands on the face of the brick wall and not in water.
6. Falling leaves (litter 'turn'): in one frame a flat olive lump nearly as wide as the hero's hood.
7. The handover at the mooring tree (edge-plate against gallop-plate, cutAt FIRST_TREE): two paintings of the lake and sky that do not meet, hidden only by the trunk.
8. Pale pinkish cube on the right end of the long basin (ed-pools-* or ed-dyke-c.png): another stone colour, cut square on all sides.
9. Entry door sprite (Banteay Srei): half-size pixels, and a slate-blue base that ends on straight upright lines. Allowed by the pixel rule, but another material than the dyke it stands on.

## faults

1. place: Hero offset 300 to 350, island at x 370-520, y 137-210. Again at offset 560 to 640, x 500-660, same height.
   fault: The temple island, the goal of the whole mission, turns see-through in the open sky over the broken lintel: the treeline shows through the tower and trees at offset 325 to 350. It is gone for 200 w, then melts back in at another place beside the hut. The first fight can hold the camera near where the fade begins. It reads as a bug, not as mist, and this owner looks for exactly such ghosts.
   fix: No painting needed, two number pairs in src/data/backdrops/neak-pean-scene-edge.js (camera offset into the zone). The tower is taller than the sluice, so the sluice can never hide it. Let the first copy stand whole until the tree's crown, trunk and dugout lie over it: fadeOut about [352, 372] in place of [130, 200]. Let the second come in only while the hut covers it: fadeIn about [482, 498] in place of [380, 470]. Then look at camera 640 to 680 and 775 to 805 and shift by a few w until no half-clear pixel stands in open sky.
   weight: high
2. place: Whole zone. Offset 0: post lantern at x 353, y 298. Offset -250: spirit house at x 280, y 290. Offset 200: culvert lamp at x 311, y 335.
   fault: There is no living flame in the scene. The lantern on the post is out, the spirit house shows no candle, and the culvert lamp is a pale beige box with a weak brown disc. The colour script gives this zone candles and a campfire; the approved first zone lives from its candle, oil lamp and cooking fire. Without one warm point the scene stays khaki and a little asleep.
   fix: Cut the tripod with the black pot and stone ring from chatgpt/rework/edge-props.png (lower left, not used in the zone now), set the smallest fire row of d-fires.png (6 frames) in it, with the smoke of e-small.png. Put it behind the road on the dyke's top at offset about 225 to 240, between the basket and the winch, with a small warm pool on the turf. Light the culvert lamp: amber panes, a warm patch on the vault bricks in the shape of the bricks instead of a disc, and its broken shine on the water. One candle flame (d-fires.png, last row) in the spirit house.
   weight: middle
3. place: The way out to the raft, hero offset 1160 to 1260: trunk at about x 440-500 (offset 1162) and x 340-400 (offset 1212), y 0-330.
   fault: The mooring tree divides two different worlds. Left of the trunk: a khaki treeline, flat streaked sky, light green jade water. Right of it: a pale blue-grey shore, piled clouds, a bright mist band under the horizon (about 203,203,173 against 172,189,164 at y 205) and darker teal water. It is two paintings that do not meet, with a trunk laid over the joint.
   fix: Bring the first 200 w of the Gallop's plate toward the Edge's: recolour the strip under the horizon and the water in steps from the Edge's values to its own, and carry the Edge's khaki treeline (from edge-plate.png) on to the right of the trunk, thinning into the haze over about 120 w. If the clouds still jump, order: 'one sky and lake strip, 480 x 150 game px, side view, matte pixel art, early morning, light from upper left; left end exactly as edge-plate.png (flat streaked clouds, low khaki treeline), right end exactly as gallop-plate.png (piled cream clouds, pale far shore), one calm passage between, no island, no tree'.
   weight: middle
4. place: Hero offset 336 to 352, picture x 322, y 252. Left pillar of the sluice.
   fault: The hero walks off the grass and stands in front of the pillar's flat face with nothing under his feet: his soles are on a joint line between two blocks, with the plank end lower and to the right. He seems glued to the wall.
   fix: Give the step a stone he can stand on: a corbel or short ledge of the same red laterite across the pillar at that height, cut from the blocks of chatgpt/rework/e-things.png (lower right), about 24 w wide and 6 high, with a tuft from edge-turf.png over its left end, painted into ed-dyke-b.png. Or lower that step to the plank's height and start the plank's left end there.
   weight: middle
5. place: Front plane. Offset 100-200: cattails at x 5-130, y 330-432. Offset 200-300: lotus at x 230-630. Offset 400-500: the same cattails mirrored. Offset 700: mooring post at x 570-650. Offset 0 and 900: fern.
   fault: The front plants and post are the one plastic thing left: smooth fill, light rim, thick dark teal outline, while everything behind them is grained and matte. The cattails, the lotus and the fern each come twice, so the player sees the same picture again. The fern also seems to grow out of deep lake water before the jetty.
   fix: Repack edge-front.png from chatgpt/rework/g-lake-plants.png (six matte plants: lotus with bud, tall lotus, bent dead lotus, reeds, sunk branch, bud), graded two steps darker toward deep olive-teal, each used once. Drop the fern at the jetty; put the sunk branch there. Keep them under y 350 so they never cover a fighter's legs on the low steps.
   weight: middle
6. place: Start of the mission, offset -250 to -200, x 0-220, y 325-368.
   fault: In the first picture the player sees, the black hero stands before the dark slate-blue base of the entry temple and half disappears. The base is also another material from the warm wall over it, and its shade ends on straight upright lines at x 75-125 and x 145-160.
   fix: Recolour only the shade steps of the base in the door's picture for this mission: from slate to the wall's own warm red-brown, one value lighter, so the hero's outline stands clear. No new painting.
   weight: middle
7. place: Temple island whenever it is whole: offset 100-250 at x 365-540, y 137-215; offset 900-1150 at x 480-650.
   fault: Its foot is a ruler line, its lower right end a square corner, its shade a plum-grey, and under it lie rows of dashes instead of a reflection. A moment later the Gallop shows the same island much better drawn, with a round shore and a true mirror picture. It is the focal point of the far plane.
   fix: Use the smallest island of the Gallop (gallop-isle0.png, about 82 x 63, with its shore and reflection) in place of the picture in edge-reveal.png and edge-isle.png, one step paler. Then it is one and the same island all the way.
   weight: middle
8. place: Offset 380 to 560, the lake behind the road: x 0-768, y 215-330, and through the tree's two arches.
   fault: Behind the finest screen the lake is an empty gradient. Between two pictures 8 ticks apart only 1.0 to 1.6 % changes here, against about 4 % elsewhere. Calm is right, but here it is a painted wall, and the owner asked for a scene that feels alive.
   fix: Keep it calm and add three small things: a slow ring (ed-ring) in the water seen through the right arch, a few pale ripple dashes under the horizon on a slow beat, and one egret of ed-egrets-small.png (lower row, standing and dipping) in the shallows between the sluice and the tree. Nothing bright.
   weight: middle
9. place: Sky in every picture, most at offset 300-600, x 330-768, y 50-130.
   fault: The undersides of the clouds are olive-green, the same family as grass, treeline and rice fields. The morning looks a little sour, where the approved first zone has peach over dove blue.
   fix: In edge-plate.png turn only the two darkest cloud steps from olive to a warm dove blue-grey and lift them half a step; leave the gold at the left. A plain recolour.
   weight: low
10. place: Offset 500-550, x 473-620, y 372-392.
    fault: The grey canoe at the foot of the tree's wall is weaker than all round it: no ink line, a dashed dead-straight cream rim, and its right third has another grain. It lies like a sticker on the bricks.
    fix: Cut the canoe anew from chatgpt/rework/g-canoe.png, without the goods in it, graded to old wet brown-grey, its lower third under the water sheet. Or take it away; the screen loses nothing.
    weight: low
11. place: Offset 500, x 339, y 366, and the same on the brick course at offset 600, x 442, y 355.
    fault: Drops from the roots splash in white on the upright face of the brick wall, well above the lake.
    fix: In drips() in neak-pean-air-edge-water.js move those points so they fall before the wall into the lake (y about 196), or end the drop without a splash on the stone.
    weight: low
12. place: Offset 700, x 575-590, y 322-338, right end of the long basin.
    fault: A pale pinkish cube sits on the rim, cut square, with a colour that no stone beside it has.
    fix: The end block of chatgpt/rework/edge-tree-pools.png is painted in the wall's own brown with moss: take it from there again with the wall's colours, or let the bank's grass hang over it.
    weight: low
13. place: Offset 460-560, for example x 403, y 225 at offset 500.
    fault: In one frame of its turn the falling leaf is a flat olive lump almost as wide as the hero's hood.
    fix: Use the smaller rows of chatgpt/rework/ed-leaves.png and leave out the two broad frames, so no leaf is wider than about 5 w.
    weight: low
14. place: Offset 700-800, hut at x 390-605, y 135-335.
    fault: The hut's door is about 52 px high and the hero 58, yet its legs stand in the basin he wades through. When he stands before it, it is a doll's house.
    fix: Set it one step back: legs ending behind the basin's far rim, outline one step softer, contrast a little lower, so it reads as farther out. Or cut chatgpt/rework/e-hut.png again about 1.2 times larger with the deck at the same height.
    weight: low
