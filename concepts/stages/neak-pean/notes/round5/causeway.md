# causeway, round 5

Scores: {'environment': 7, 'composition': 6, 'effects': 6, 'light': 6.5, 'grading': 6, 'tiles': 6.5}

## Must not be lost

The broken gate with its small tree (cw-gate, zone offset about 550 to 695) is the best thing in the zone. Tree, roots and stones are one painting, the roots grip, fork and thin, and the island's tower stands inside the arch. That screen is close to the approved ones, so leave the gate alone and only clear what lies round and under it. Also keep:

- the two painted arches with the lotus keystone (cw-arch-quay, cw-arch-great) and the two stepping pillars (cw-pier-low, cw-pier-high);
- the grey-green turf over the broken edges (cw-turf-*), which is the right green for the whole zone;
- the leaning shore tree at the end (cw-shore-tree), whose foot now spreads into real roots;
- the island with its tower, hazy and simple;
- the crane as a silhouette, with its two loads swinging;
- the idea of looking into the water: the sunk naga hood and the fish;
- the raiders, who are real sheets, matte, and read at once on every floor I saw.

## What is missing to reach 8

Environment (7): the story is clear and the place is Khmer, but a third of the props come from another hand and break the age of it: the pallet, the pink plinth, the plum lantern post, the varnished poles, the one-pipe boardwalk. Put in edge-props.png now, then cw-props.png, cw-walk.png and cw-ferry.png when they come.

Composition (6): no screen except the gate has one main thing and a quiet place. Take out about one prop in three, leave 60 to 80 w of bare paving between groups, and pale the far gallery so it does not merge with the quay.

Effects (6): there is plenty of life, but the big movers are wrong. The falls hang like torn cloth, the ivy slides along the wall by its cut top, an egret stands in the open sky, and the lake glitters everywhere. Needed: w-falls-b.png, vines pinned at the top, the egret's landing spot corrected, and a quiet lake.

Light (6.5): the left-hand morning is right and calm. Missing are soft rays instead of four parallel bands with ruled edges, one lit side and one shaded side on the stone instead of a light rim on every block, and fewer flames burning in full daylight (niche, lantern post, plinth, two bowls of candles).

Grading (6): the turquoise is at full strength over nearly half of each screen, and beside it stand neon ivy, bright lily green, orange pots and gold carp. Bring the lake toward pale jade haze (cw-plate.png), all leaves to the turf's sage, and remove plum and pink. Then one warm thing a screen will count.

Tiles (6.5): the arches and pillars are at 8 already. The wall under water is soft, rounded and outlined, the boat house is finer in grain than the wall beside it, and the weir is still the old layout. Needed: cw-wall-wet.png, cw-bed.png, cw-kerbs.png, cw-weir.png and cw-boathouse.png. All five are ordered, none is on disk yet.

## What the owner would say

- The green plants under the bridge are cut off flat at the top and just stuck on the stone, and the white trees in the lake have no roots, same problem as before.
- The gate with the tree is beautiful, but the water behind is too bright with too many white lines, and there is too much stuff everywhere, I don't know where to look.
- The crate with the brown cloth, the pink lamp stone and the big bamboo pipe look like plastic from another game, use ChatGPT to make them again.

## Looks drawn by a script, plastic, cut or badly joined

- dress/cw-roots-a, cw-roots-b, cw-roots-c (offsets 204, 234, 284, 566, 592, 656): cut from creepers.png just under its stone stubs, so every head is one ruled line; the same b clump hangs three times; neon green with black gaps; pink threads beside them
- dress/cw-sledge (offset 1020): a square frame, a flat brown triangle for a cloth, equal teal bricks; it is a recoloured hide-sledge and reads as a toy
- decks/cwLookout48 (offset 412 to 460): its leg rows are pasted twice (LOOKOUT in np_zone_causeway_bamboo.py), so two black bars cross each leg at the same height, and both feet end square on the pillar
- decks/cwWalk48High and cwWalk32High (offset 700 to 844): one thick smooth pipe as a floor with a long highlight, square-cut right end, equal posts with a black bar at one height
- dress/cw-lantern-post (offset 733): plum-red pole on a cone of plum stones, black specks for an outline, coarser than the walk under it
- dress/cw-lamp-stone (offset 1108): pale pink plinth with a pure black outline and a bright gold box with cyan dots on it
- dress/cw-lamp-niche with cw-warm-niche (offset 84): a brick niche on a plain square block with a straight left edge, stuck to the weir's side
- layers cw-near.png and cw-mid.png: the drowned white trees end level on the waterline, trunk at full width; the dugout lies tilted with its whole underside dry
- air-egret-mid-stand (the visitor in neak-pean-life-lake.js): a standing bird in the open sky
- fx reedTell, the divers' breathing reeds (offsets 188 and 268): two identical yellow pegs with flat ends
- fx/air-dragonfly-red: a red upright bar with the same wing on both sides, seen from above; dress/cw-butterfly: a cream speck with black corner pixels
- dress/cw-cascade: the left fall starts wider than its mouth, opaque cream swathes with a level head and torn tufts at the sides
- dress/lily-pads-bloom (offset 474) and lotus-a (offset 398): black outline and bright green, stickers beside the soft stone; lotus-a stands exactly behind a breakable jar, so it looks potted
- dress/cw-poles (offset 204): even yellow poles with a varnished highlight and black outline, on two wheel-like logs
- dress/cw-lintel (offset 516): a fine dark carved band on two plain square khaki cubes, two hands in one prop
- decks/cwFerry32 (offset 1068 to 1100): a tiny raft, blurred and too small for a man
- cw-deep and the wall under water (offset 610 to 960): blurred, rounded blocks inside thin dark teal outlines

## Faults, the most harmful first

1. **high**, Under both arches: zone offsets 204, 234, 284 (hero offset 200, picture x 311 to 510, y 305) and 566, 592, 656 (hero offset 560, picture x 315 to 415 and 492 to 535, y 272)
   - Fault: Six clumps of ivy (cw-roots-a, -b, -c) begin on one ruled line across the carved lotus band, with no ledge, joint or root over them. The same clump hangs three times. When they sway the cut top slides sideways along the stone by two or three pixels in 8 ticks. They are neon green with black holes, next to sage turf, and pink threads hang beside them. This is the exact fault the owner named on 22 December.
   - Fix: Remove all six now. Grow what hangs from the turf that is already right (cw-turf-vines, cw-turf-thick) where the paving is broken. If a vine is wanted, one a screen: cut it from chatgpt/creepers.png, colour it to the turf's sage, draw it behind cw-arch-quay or cw-arch-great so its head is hidden by the dark underside, and pin the top rows when it sways. Item 5 of the open order causeway-props (cw-props.png: tufts that grow out of a joint and hang) cures the rest.
2. **high**, The whole zone behind the road, worst at hero offset 20 (picture x 130 to 330, y 215 to 300) and 740 (x 350 to 620, y 245 to 330)
   - Fault: The lake is a second stage, not air: strong turquoise over nearly half the screen with hundreds of cream dashes, behind every fighter. In my measure 23 percent of the pixel steps in the open lake are hard light-dark jumps, against 4 percent in a patch of mist from the approved first zone. Colour strength is 0.23 to 0.40 against 0.15. Above it four parallel light bands cross the sky with ruled edges. Glitter all over and everything saturated is what the rejected halves had.
   - Fix: The open order causeway-plate (cw-plate.png: quiet, low contrast, no bands with ruler edges) cures it. Until then lay a pale jade haze over cw-plate from the horizon to the road, and keep glints only in one path at the left third. In neak-pean-life-lake.js drop the causeway's shimmerRows and cut sunRoad to a few strokes. Soften or remove the ray bands.
3. **high**, The landing, hero offset -60 (picture x 115, y 343; x 183, y 273; x 270, y 261) and 20 (x 40, y 343; x 130, y 272; x 213, y 261); also the dugout at hero offset 20 (x 200 to 330, y 308 to 342)
   - Fault: The drowned white trees stop on a ruler line at full trunk width: no roots, no wet foot, and the broken mirror strokes under them have the lake's own colour, so they cannot be seen. They look sawn off and set on glass. The old dugout lies tilted with its whole underside showing, so it hovers. It is the first thing the player sees in the zone.
   - Fix: In cw-near and cw-mid cut the trees lower from chatgpt/dead-trees.png, where the trunks spread into roots and tufts, or use chatgpt/rework/g-dead.png, whose foot is a full root plate. Let the foot go down into the water with a dark wet band 4 to 6 px high, an uneven waterline and a mirror two steps darker than the lake. Sink the dugout's low end under the line or lay the boat level.
4. **high**, Crane quay, zone offset 1020: hero offset 1100, picture x 460 to 545, y 165 to 258
   - Fault: The pallet the last raiders hide behind (cw-sledge) is a square frame with a flat brown triangle and equal teal bricks: ruled edges, flat fill, no weight, no age. It is the most plastic thing in the zone and stands in the middle of the last fight. The crane's right load hangs down over its cloth and an egret sits in the same spot, so three things tangle.
   - Fix: Replace it with the heap of old jars under a torn mended cloth at the upper left of chatgpt/rework/edge-props.png, fitted to 50 by 40 and greyed to this road. If the first zone uses that heap already, order a new one: squared temple blocks roped on a low wooden sledge, 50 by 40, strict side view, the hand of c-crane.png. Shorten the right rope so the load hangs clear in the sky, and move the egret to the crane's beam.
5. **high**, Quay and stepping pillars, zone offset about 225 at first: hero offset 200 from tick 88 (picture x 372, y 153), 290 (x 265, y 155), 380 (x 158, y 152)
   - Fault: A white egret stands with straight legs in the open sky and stays there for many seconds. Its landing spot no longer meets the top of the far gallery.
   - Fix: In neak-pean-life-lake.js, CAUSEWAY_LIFE, move the visitor's spot from [210, 86] to about [244, 90], the peak of the gallery in the new cw-near, and check it at three camera places. Add a test that the spot is an opaque pixel of cw-near.
6. **high**, Hero offsets 200 and 290 (whole picture), 560 (x 315 to 560, y 270 to 400), 1100 (x 190 to 690, y 160 to 345)
   - Fault: There is no quiet place. On one screen stand a crate, candles, niche, falls, pole stack, jar, turf, kingfisher, post, turtle, egret, pillar, potted lotus and carp, all about the same size, spaced evenly and equally sharp. The far gallery has the quay's own honey tone and joins its outline. Under the fine gate lie a naga face, two ducks, three vines, a gold carp and silver fish in one knot. Where everything is shown, nothing is the main thing.
   - Fix: Take out the crate and the candles on the weir's head, the jar at offset 268, the turtle, the lily at 474, the yellow post tells' twin and the ducks. Keep one main thing a screen: weir, tower pillar, gate, crane. Leave 60 to 80 w of bare paving between groups. Lay about a third more haze over the gallery in cw-near. Under the gate keep only the naga hood and the gold fish.
7. **high**, Boardwalk, zone offset 700 to 844: hero offset 740, picture x 245 to 530, y 240 to 355
   - Fault: The raiders' walk is one thick smooth bamboo pipe with a long highlight, sawn square at its right end, on equal posts that all have a black bar at the same height. It looks like plastic tube, and it is the quiet middle of the zone where the eye has time to see it.
   - Fix: The open order causeway-walk (cw-walk.png: round cut pole ends, spliced rail, thin mossy posts) cures it. Until then the grey split planks and crooked posts of chatgpt/rework/edge-walks.png are a better walk than this. Leave out the piece with the hanging net.
8. **high**, The weir, zone offset 90 to 160: hero offset 20, picture x 467 to 595, y 340 to 415
   - Fault: The falls hang like torn cloth: opaque cream swathes with level heads and tufts at the sides. The left one starts wider than its mouth and runs over the stone. At the foot of the right one two red-brown brick patches (x 590, y 383 and 405) shine through the foam from another zone's stone. The two mouths behind are different: one lit brown, one flat olive.
   - Fix: The open orders water-falls-b (w-falls-b.png: straight threads with dark gaps) and causeway-weir (cw-weir.png: two low mouths of the right size) cure it. Now: trim each fall to its sill, let dark wet stone show between the threads, and lay honey-grey or jade stone over the red patches.
9. **middle**, Three lamps: weir side at offset 84 (hero offset 20, picture x 448, y 310), boardwalk at 733 (hero offset 740, x 290, y 195), far shore at 1108 (hero offset 1145, x 680, y 235)
   - Fault: Each lamp is from another hand and another palette. The niche sits on a square patch with a straight left edge. The lantern post is plum red on plum stones. The far lamp is a pink plinth with a black outline and a bright gold box. All burn in full morning light. The user's rules say never pink or purple, and nothing stuck on.
   - Fix: Use one lamp for the zone: the worn post with the hanging lantern at the foot of chatgpt/rework/edge-props.png, dry grey-brown, on the boardwalk. Remove the niche and the pink plinth. The boat house lamp is then the second small light and enough.
10. **middle**, Watch tower, zone offset 412 to 460: hero offset 290, picture x 560 to 672, y 58 to 245

- Fault: The tower is stretched by pasting the same length of leg twice: black bars cross both legs at one height, and the legs end square on the pillar with a black line under them, so it is put down, not built there. Its wood is purple-brown while the crane's is ochre. It also stands right over the island's tower at this camera, so two towers cover each other.
- Fix: No open order covers it, so write one: cw-lookout.png, 60 by 94, one piece, strict side view, the bamboo and frayed rope of c-crane.png, crooked legs of unequal thickness wedged with small stones on the pillar's cap, torn thatch. For the time being use the trestle legs with their stone feet from chatgpt/rework/o-bridge.png under the painted stage. Shift the island step so its tower stands clear beside it.

11. **middle**, The masonry under water, zone offset 610 to 960: hero offset 740, picture x 180 to 580, y 345 to 432; hero offset 920, x 0 to 370

- Fault: The lowest fifth of the screen is a wall of large, soft, rounded blocks, each inside a thin dark teal outline, with little inside. It is blurred beside the crisp stone above it and reads as cement, the owner's own word for the rejected ground. It is also the longest plain stretch of the zone.
- Fix: The open order causeway-walls (cw-wall-wet.png and cw-bed.png) cures it. Until then darken the last 24 rows toward deep jade, take the thin outlines out of cw-deep, and tint chatgpt/rework/cw-wall-b.png, which is on disk and excellent, for this stretch.

12. **middle**, Hiding places and offerings: pole stack at offset 204 (hero offset 110, picture x 345 to 475, y 203 to 273), carved lintel at 516 (hero offset 470, x 358 to 470, y 168 to 240), candle bowls at 140 (hero offset 20, x 533 to 600, y 235 to 258) and -164

- Fault: The pole stack is evenly yellow with a glossy line on each pole and sits on logs like wheels. The lintel is a fine dark carving on two plain cubes, like a table. The candle bowls are the same sprite twice, orange with a black outline, burning in daylight, and the lotus at the end of one hangs over the ledge.
- Fix: The open order causeway-props (cw-props.png, items 1, 2 and 3) cures all three. Until then grey the poles down by half and take the shine off, and leave only one bowl of candles in the zone, at the landing.

13. **middle**, Between the pillars, zone offsets 398 and 474: hero offset 290, picture x 505 to 575, y 280 to 368 and x 662 to 718, y 308 to 345

- Fault: A big orange breakable jar stands half in the lake with a tall lotus exactly behind it, so it looks like a potted house plant. The lily beside it is bright green with a dark outline. Both are the most saturated things on the screen, larger than the raider who wades there, and hide his legs.
- Fix: Move the jar up onto the quay or drop it, and shift lotus-a to stand alone 30 w to the right against the pillar's shade. Bring lotus-a, lotus-b and lily-pads-bloom to the turf's sage, with a dark green outline instead of black.

14. **low**, Boat house and ferry, zone offset 874 to 1100: hero offset 1100, picture x 343 to 600, y 255 to 345 and x 600 to 662, y 305 to 342

- Fault: The boat house is lovely in its painting, but here boat, jars and oars shrink to brown noise in the dark, in a finer grain than the wall beside it, and it meets that wall on an upright line at x 343. The rope ferry is a blurred toy raft too small for a man, with no rope to hold it.
- Fix: The open orders causeway-boathouse (cw-boathouse.png: fewer, bigger shapes, ragged pier edges) and causeway-ferry (cw-ferry.png: raft, forked post, slack rope and rings) cure both. Let two or three blocks of the old wall run into the new pier.
