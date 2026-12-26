# island, round 5

Scores: {'environment': 7.5, 'composition': 7, 'effects': 6, 'light': 7, 'grading': 6.5, 'tiles': 6}

## Must not be lost

Seen small, this is a real place and the strongest idea of the mission: the round sanctuary with its lotus crown, the lamp in the door, the two nagas and the horse statue in the lake. Do not lose these:

- The great tree (il-tree.png). Its roots fork, thin, go over the edge and end in points under the water. This is the cure for the owner's remark of 15:18. Keep trunk and roots as one painting.
- The paving with its carved lotus band and two real arches (il-paving.png), stone warm above the water line and mossy below it.
- The cut through clear water, with fish, sunk stones and her tail seen through the arch.
- Sovanmacha: matte, woven, red and gold with a black outline. She and the dark hero stand out at once on every frame I filmed.
- The calm blue sky with one tall cloud, and the dimmed noon while she dances. That is the best light in the scene, because the background steps back.

## What is missing to reach 8

Environment (7.5): make the right naga whole again, let the gate lead to something other than open lake, and give the two stepping pedestals something to stand on.

Composition (7): free the right naga from behind the gate, make the horse and the far lake quieter so the sanctuary is the one main thing, and leave one calm patch of water beside it.

Effects (6): remove the second hand under the arch. Replace the light shafts, the gate's light on the stair and the flat foot of the wave with painted or ragged ones. Reduce the glitter to a few slow glints. The motion itself is good: 13 percent of the screen changed in 8 ticks, in water, leaves, birds and fish.

Light (7): one sun from the upper left is respected in the stone. The hard-edged shafts and the level step from teal to blue under water break it. The lake is as bright as the lit stone, so the values do not step back with distance.

Grading (6.5): there are three stones in one screen (honey sanctuary, orange-brown paving, brick-red gate) under a turquoise lake with white dashes. Bring paving and gate nearer to the sanctuary's grey-honey, take the lake down one step, and keep full strength for her gold and the marigolds.

Tiles (6): remove the ruler lines: naga heads, lotus pads, pedestal foot on the roots, the seam in the sunk stair, the paving's knife-straight end, and the brown patch in the torn coping. The orders island-kerb-b.md and island-holes.md cure two of these. The rest can be done with paintings on disk.

## What the owner would say

- The naga on the right, its heads are cut off, and the lotus leaves are cut flat too. I told you I don't want cut things.
- Why is there a hand hanging under the bridge? And those two stones just float on the water.
- The temple and the tree are very nice, but the water is too bright and has too many white lines everywhere, and the red gate does not look like it belongs to the same place.

## Looks drawn by a script, plastic, cut or badly joined

- island-temple.png, right naga: the two heads left of its middle head are sliced off. A level line at y 156 from x 586 to 602 meets an upright line at x 602. The painting round-temple.png has seven whole heads there. The damage came when the picture was squeezed narrower.
- island-temple.png, left naga: between neck and terrace (x 365-386, y 195-215) lies a leftover slab with straight dark edges that belongs to no form. It also comes from the squeeze.
- island-waterline.png, lotus pads at x 415-475 and x 480-525: their undersides end on one level line at y 317, without far edge, reflection or ripple. Under them starts a strip of flat level cyan stripes (y 318-337).
- Sovanmacha's rest pose (kerbRest): a second copy of her hanging hand is drawn under the arch crown, cut off at the wrist, at x 107-114, y 320-330 (fight tick 1140) and x 261-270, y 320-328 (phase two tick 1000).
- is-way-0.png to -2.png: the light out of the gate after the boss is a flat see-through slanted shape over the red stair (x 650-720, y 262-303). It ignores the steps and turns red stone olive.
- is-beams-0.png to -3.png, and the pale shafts under every arch: straight-edged see-through bars that read as glass panes.
- The phase two sun shaft ('morning'): a pale column with a hard upright right edge at about x 331, y 80-170, over cloud and sky.
- The clear-water tint: one level step from teal to blue at y 380 across all open water.
- is-joins.png, sunk stair under the kerb: stair blocks and wall blocks do not meet along an upright line at x 528, y 337-390. The stair was moved up by a script (il-kerb.png has it lower).
- is-joins.png, kerb carving at x 528-640, y 315-335: noisy orange and cream speckle beside the clear carving of the paving on the left.
- Pedestal A (npIslePedestalA) at x 0-55, y 240-271: pasted over the trunk, its level foot is the line where the roots begin, with a pure black upright notch at x 48, y 254-260.
- The pedestals the carp carry into the gap (x 404-524, y 288-320): level feet on the water line, nothing under them in clear water.
- island-far.png: the far shore is a row of the same few round and cone trees at even spacing, with small pink-beige oblongs between them (x 76-100, y 194-198). Toy shapes.
- Falling petals (litter, kind 'petal'): 5-pixel white and green squares with a black corner, two identical ones side by side at x 480 and 504, y 282. They read as stray pixels.

## Faults, the most harmful first

1. **high**, Offset 286-310; picture x 586-602, y 124-156 (right naga, always visible)
   - Fault: The focal piece itself is cut. The right naga's two inner heads are sliced off by a level and an upright line, so it has five heads and a flat shoulder beside the left naga's full fan of seven. The left naga has a leftover slab with straight edges in the crook of its neck (x 365-386, y 195-215). The owner looks for cut things first, and this one is on the main thing of the screen.
   - Fix: Cut the sanctuary again from chatgpt/round-temple.png, where both nagas have seven whole heads. If it must be narrower, take the width out of the plain terrace and stair courses between naga and tower and move each naga as one whole piece in front. Never let one piece's mask trim another. If the joints show, order round-temple-narrow.png: the same picture, 190 game px wide, nagas whole.
2. **high**, Boss rest pose (kerbRest); x 107-114, y 320-330 at fight tick 1140, and x 261-270, y 320-328 in phase two
   - Fault: A second hand of the mermaid hangs in the air under the arch, cut off at the wrist, while her real hand lies on the coping above it. It looks like a severed hand and like a bug.
   - Fix: The part of her that is drawn behind the arches must hold only what is below the hip. Mask hands and arms out of that lower picture in the rest frames (m-rest.png). Check every rest and swim frame at both arches.
3. **high**, Offset 200-264; x 400-528, y 310-340 (the open gap)
   - Fault: The lotus pads end on a ruler line at y 317, and right under them a strip of flat level stripes begins. Far lake and near water are two paintings that do not meet, in the middle of the picture where she rises.
   - Fix: Cut whole pads with their own lower edge and set them 3 to 5 px lower, over the join, with a broken ripple and a dark reflection under each. Break the strip's top edge with ragged ripples from il-lake.png's front rows, so the far lake runs into the surface line of i-deep.png without a level start. If no whole pad exists, order one: three floating pads and one flower seen at eye level, whole, 60 by 14.
4. **high**, Offsets 40-150, 140-160 and 200-320; x 80-330, y 195-272 and x 400-640, y 262-300 (far lake)
   - Fault: The lake is bright turquoise with cream-white dashes everywhere. On the open patch left of the horse 16 to 18 percent of the pixels are nearly white. It is as bright as the lit stone and busier than the fight floor. This is what the owner's rejected halves have: teal at full strength and glitter all over. The approved screens have a hazy back and a few bright lines.
   - Fix: Keep il-lake.png, but fold its two lightest tones into the pale jade for the far half, leave perhaps one dash in six, in two loose groups along the sun's road under the cloud, and pull the whole band about 15 percent toward the sky's colour. i-lake.png shows the right calm (open deep patches, soft dark tree reflections): use its reflections under the far shore.
5. **high**, Offsets 200-264, after the carp have carried the pedestals; x 404-524, y 288-320
   - Fault: Two carved pedestals stand on the water with level feet and nothing under them, although one can see deep into the clear water below. They float.
   - Fix: Give them something to stand on. Put two short sunk piers under them, cut from the pier of il-paving.png (x 270-335 of the painting), tinted by the water, from the feet down to the sunk stair, with a dark wet band and a broken ripple at the water line. Or let them settle about 5 px deep and tilted, with i-paving-b.png's rubble pieces under them.
6. **middle**, Offset 0-28; x 0-55, y 240-272 (left edge)
   - Fault: The pedestal is pasted over the tree's trunk. Its level foot is exactly where the roots begin, so the roots seem to grow out of a ruler line. A pure black upright notch stands at its right end. The owner's words were about just such a joint of tree and stone.
   - Fix: Let one root of il-tree.png come over the pedestal's right foot and one grip its front, by drawing those roots after the pedestal, and lay moss and a small stone along the rest of the foot. Remove the black notch. Or move the pedestal onto the free paving, right of the roots at about x 230.
7. **middle**, Offset 310-384; x 620-768, y 100-305 (the gate)
   - Fault: The gate is a third stone: brick-red with olive-grey, the heaviest and most saturated block of the screen. It pulls the eye from the sanctuary and hides the right naga's outer heads. Its doorway shows only open lake with no path, so the way out leads into the water.
   - Fix: Regrade the laterite of i-gate.png toward worn brown-red (about 25 percent less colour) and its frame toward the sanctuary's grey-honey. Move the sanctuary about 12 px left so the naga's fan is free. Paint something behind the doorway: order gate-behind.png, 20 by 45 game px: a shaded paved walk, a low wall and a tree, side view, dim.
8. **middle**, Offset 310-360, after the fight; x 650-720, y 262-303
   - Fault: The light that comes out of the gate is one flat see-through slanted shape laid over stair and coping. It does not follow the steps and makes the red stone olive. It reads as a script's shape on the last picture of the mission.
   - Fix: Drop is-way as a shape. Light the stone itself instead: a lighter painted version of the same steps, with only the treads' top rows and the sill lit warm, edges broken by whole pixels, plus a few motes in the doorway.
9. **middle**, All open water, x 60-165, 215-330, 400-530, 590-720; y 340-432; also the sky at about x 331, y 80-170 in phase two
   - Fault: The light shafts are bars with straight clean edges, like panes of glass. The water's tint changes from teal to blue on one level line at y 380 through every arch. The clear water is this mission's own idea, and here it looks computed.
   - Fix: Use the painted water of i-deep.png as it is, with no second tint step, or break the step into loose patches 6 to 15 px long. Make the shafts ragged: uneven width, broken sides, fading in three whole-pixel steps, two at most in an arch. The order water-tide.md (w-tide.png) brings painted pale shafts in soft uneven water that can be cut for this.
10. **middle**, Offset 220-300; x 445-600, y 337-432 (sunk stair and wall under the kerb)

- Fault: The stair was lifted by a script. Its blocks and the wall's blocks do not meet along an upright line at x 528, and the masonry becomes one even field of blue-grey bricks.
- Fix: Cured by the open order island-kerb-b.md (il-kerb-b.png, the same wall with its steps higher). Until then lay weed and one long worn slab over the joint, cut from i-paving.png piece B, whose stair and wall are one painting.

11. **middle**, Offset 200; x 398-402, y 272-432 (the paving's right end)

- Fault: The paving ends like a slice of cake: one upright line 160 px tall against bright water, with no missing stone, no plant and no root. It is the strongest straight line of the picture and stands right beside the boss.
- Fix: Take the broken, stepped right end of i-paving.png piece A (it has a slipped block and stones of different lengths) for the part above and just under the water. Let two or three blocks of the pier stick out or be missing further down. Add one hanging fern and some weed from c-plants.png.

12. **middle**, Offset 165-205 in phase two; x 330-400, y 272-320 (torn end of the paving)

- Fault: The torn corner is another painting laid on. The orange coping turns dull brown on an upright line at x 335, and the broken blocks are smoother and larger than the carving beside them.
- Fix: Cured by the open order island-holes.md (il-paving-broken.png, the same picture edited). Until then match the coping tones of the patch to il-paving.png and move the joint into a crack between two slabs.

13. **low**, Tail slap and tide, fight ticks 600 and 1080; x 0-400, y 245-275

- Fault: The wave on the paving stands on a level, flat dark-teal band without drawing in it, in three hard tones. Beside the fine stone and the mermaid it looks like cut paper.
- Fix: The open order water-swell.md (w-roll.png, six frames) cures the rolling wave. Then let its foot break up: foam tongues of unequal length over the coping's top edge and a few threads running down the carved band, instead of a level foot.

14. **low**, Offsets 20-140; x 40-300, y 150-200 (far shore), and the falling petals all over

- Fault: The far shore is a row of round and cone trees of one size at even spacing with pink oblongs between them, like toys. The petals are white squares with a black corner and look like broken pixels.
- Fix: Use chatgpt/far-shore.png for the shore: one uneven, hazy tree line in two pale tones, taller at one side, nothing pink. For the petals cut two or three small leaf and petal poses without black pixels, at most three in the air at once, never two alike side by side.
