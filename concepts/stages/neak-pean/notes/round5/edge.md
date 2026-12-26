# edge, round 5

Scores: {'environment': 7.5, 'composition': 7, 'effects': 7, 'light': 7.5, 'grading': 6.5, 'tiles': 6.5}

## Must not be lost

Keep these. 1) The great leaning tree on its two washed-out caves (offset 560 to 650): one painting, roots that bend, grip and thin, the best picture of the zone and level with the approved root gallery. 2) The step from hazy rice fields to the open lake as the hero climbs the dyke, with palms hiding the change; it tells the place without a word. 3) The pale cream sky, low far shore and small temple island: calm air, not a second stage. 4) The culvert arch with its dark wet tunnel and the bathing buffalo in the far light (offset 110). 5) The silhouette of the fishing hut and of the horned pavilion roof, with empty lake between them. 6) The jetty stores (crates, lidded basket, floats), the lamp post, the winch, and the one egret that flies up before the hero. 7) The outline of the road: stair, arch, sluice, tree, pools, pavilion, jetty; no two screens look alike. The hero reads at once almost everywhere, and the real raider sheets read well.

## What is missing to reach 8

ENVIRONMENT (7.5): the place is believable, but toy things break it: the hut on four red flower pots, a gold tub, candles as tall as the hero. Bring in edge-hut-2 (open order), recut the props from edge-props.png and e-things.png, and make the candles small stubs.

COMPOSITION (7): the sluice and the tree camp are overfilled. Give the sluice three readable things (two pillars with a lotus lintel, one fallen leaf, one fall of water). Take the net, paddle and chips from behind the tree. Leave one empty stretch of about 60 w on each side of the tree.

EFFECTS (7): there is plenty of life, but the front water flickers all over (26 to 36 % of its pixels change within 8 ticks). Halve the shines, let water move at the falls and round legs, and keep the rest still. Mend the flock so that each bird has its own beat and none overlap.

LIGHT (7.5): the single low sun is good. Put out the halos of the lanterns that hang in full daylight, keep one warm lamp (in the culvert), and replace the ruled sun disc.

GRADING (6.5): the red stone runs at full strength along the whole road. 22 to 26 % of the road band is both saturated and bright on the dyke screens, against 1 to 5 % in the approved first zone and 12 to 15 % in the gallery. The water at the foot has a mean value of 0.43 to 0.47, against 0.24 to 0.30 in the approved screens; the rejected halves have 0.40. Age the red towards brown-grey, keep orange for the top edge in the sun, and darken the foot.

TILES (6.5): the drawing of the stone is good; the joins are not. The root against the first pool, the upright seam under the pools, the notched sluice pillar and the walk's posts cut on one line must go. These are exactly what this owner looks for first, so no 8 before they are gone.

## What the owner would say

- The big tree is good, I like it, but look at the root on the right: the water cuts through it and it does not connect to the stone, it is still cut off.
- The red stone is too strong everywhere and the water at the bottom is too busy; make it calmer and older like the Beng Mealea screens.
- Why does the hut stand on red pots, and why are the candles and the gold basket so big? They look like plastic toys, fix them and then it is good.

## Looks drawn by a script, plastic, cut or badly joined

- ed-root-front.png with ed-pools-0..7.png and ed-dyke-c.png: tree root, first trough and basin come from two paintings that do not meet; a pale level bar crosses the root and a 4 px upright white bar is the whole fall (offset 650, x 380-430, y 275-325)
- ed-dyke-c.png: a straight upright seam where the dark mossy foot of the tree bank stops and bright red pool wall begins (offset 560, x 494-500, y 358-390)
- ed-dyke-b.png: a stray upright black line at its right edge, and a notch cut square under the right sluice pillar in decks/npEdgeSluice96.png, so a slit of pale water shows beside the pillar's foot (offset 290, x 638-646, y 336-366)
- decks/npEdgeSluice96.png: the lintel shrunk until its lotus band is a mush of dots, and flat grey-brown strips hanging under both its ends on open water
- ed-gate-leaf-0..7.png: chains of evenly spaced black squares on a grey line, drawn by a script
- decks/npEdgeBridge96.png: painted boards shrunk to three ruled bars; the two right legs end on one level line, one of them in front of the pillar and over the gap
- decks/npEdgeWalk48.png: all three posts cut on one ruler line across the face of steps of different heights (offset 1010, y 365)
- decks/npEdgeHut96.png: four red shoes under the hut's legs that read as broken flower pots
- lantern-hung-0..7.png: neon orange outline, see-through frame, evenly lit; next to the good painted lamp of ed-lamp-post.png it is from another game
- candle-cluster-0..3.png with ed-glow-candles.png: a gold wax cake as tall as the hero, glossy
- sprites/lake/np-breakables.png: gold ribbed tub, round red pot with a smooth gradient, blue-green jar; plastic beside the edge-props crates
- ed-cook-fire-0..7.png: flat orange triangles left and right of the pot with hard upright sides
- edge-plate.png: the sun is a computed circle with a single pixel sticking out at top, foot, left and right
- fx/air-egret-far-0..7.png: crumpled cyan-white birds, several in the same pose, overlapping into one shape
- edge-near.png: white dead trees in four flat tones, coarser than the hut before them; the one at offset 1010 (x 745-765, y 317) ends on a level line and looks set down on the water
- ed-pavilion.png: the painting is good, but the roof weave is an even chequer of dots and the gong a near-black disc
- ed-dyke-a.png: round red clods like berries hanging in pairs under the first path
- ed-hide-stores.png: its foot stands one world pixel above the jetty's boards, so a light line shows under the crates (offset 1010, x 658-750, y 365)

## Faults, the most harmful first

1. **high**, Offset 650, x 380-430, y 275-325 (also offset 740, x 200-235, y 275-325): right end of the great tree's root and the first pool
   - Fault: The best painting of the zone ends in a broken joint. A pale level water bar runs across the root, the root's tip turns grey and half transparent, a short upright white bar stands in for a fall, and the root goes on over a kerb that belongs to another picture. This is the same fault the owner called 'cut off and so bad'.
   - Fix: Take out the first small trough and its white bar in ed-pools-*. End the bank with the painted right end of rework/edge-tree-bank.png, whose roots fork and thin into the stone by themselves, and start the pools behind that stone. Then order one new painting, edge-tree-pools.png (inputs edge-tree-bank.png and e-pools.png): the right root coming down over the first kerb, with two pools after it, all in one picture, about 160 by 90 game px.
2. **high**, Offset 110 to 740, the whole road band y 270-390, strongest at offset 110 and 290
   - Fault: The red laterite stands at full strength on every block, with a light rim on most edges, over turquoise water. 22 to 26 % of this band is saturated and bright; the approved first zone has 1 to 5 %, the gallery 12 to 15 %. It pulls the eye away from the tree, the sluice and the raiders, and it looks fresh, not a thousand years old.
   - Fix: No new picture is needed. In the palette step of ed-dyke-a to -d, kit-np-dyke and npEdgeSluice96, take about a third of the saturation out of the block faces, move them towards brown-grey, and bring back the black rain stains and grey-green lichen of rework/e-wall.png. Keep the hot orange only on the top 8 to 12 rows that the sun meets, and drop the light rim on the side edges.
3. **high**, All offsets, the front water y 388-432; worst at offset 470 (x 190-260 and 400-520) and offset 1010 (x 100-400)
   - Fault: Light, milky and restless. Bed stones, mirrors, plants and shines lie half transparent over each other and read as a blur, and a straight pale line runs across the whole screen at y 390. Its mean value is 0.43 to 0.47 against 0.24 to 0.30 in the approved screens. The owner approved dark calm water with few bright lines.
   - Fix: Darken the band by about a third to deep jade-teal, darker still in the last 12 rows. Show the bed of rework/e-beds.png in only two or three clear windows a screen (drum, lintel, lotus finial) and let the rest sink. Remove about half of ed-shine and ed-twinkle, keep mirrors only under lamps, pillars and hut, and break the waterline into pieces with gaps.
4. **high**, Offset 290, x 465-690, y 190-370 (offset 380, x 285-505): the broken sluice
   - Fault: It should be a focal piece but is a pile of six layers: lintel, dotted chains, plank bridge, torn mat, brown leaf and foam. The lintel's lotus band is lost in dots, flat grey strips hang under it, mat and leaf are brown on brown, and the bridge's right legs stop on a level line in front of the pillar. The right pillar is notched at the foot, so a slit of pale water shows at x 640-646, y 338-360.
   - Fix: Cut chatgpt/sluice.png again as one whole, larger, so that three lotus flowers stay readable, and tone the lintel to old grey-honey. Leave out the mat, the chains and the grey strips. Let the bridge end on the right pillar and drop its two extra legs. Fill the pillar's foot with whole blocks of e-things.png (e). Pillars, one leaf, one fall: nothing else.
5. **high**, Offset 560, x 494-500, y 358-390 (offset 470, x 674-680, y 365-392): foot of the bank under the pools
   - Fault: A straight upright seam: on its left dark brown-green wet stone, on its right bright red blocks with other joints and another light. Two paintings set side by side on a ruler line, only partly hidden by the boat's stern.
   - Fix: Carry the wet foot on under the pools: the last 20 to 25 rows of ed-dyke-c right of the seam take the brown-green algae palette of e-wall.png's lower rows. Break the seam with two whole fallen blocks from e-wall.png row C laid over it, and a tuft from edge-turf.png.
6. **middle**, Offset 1010, x 418-500, y 270-366: the stilt walk behind the pavilion steps
   - Fault: Three posts end on one level line (y 365) across the face of the red steps, although the steps lie at different heights. They touch nothing, so the walk looks pasted on the wall.
   - Fix: Cut each leg of npEdgeWalk48 to the height of the step it meets (rises 24, 16 and 8), or let all three go behind the steps down into the water. Cover each foot with a loose block of e-things.png (e) or a tuft of edge-turf.png.
7. **middle**, Offset 650, x 495-702, y 245-330: the fishing hut
   - Fault: The hut itself is very good, but its thin legs stand in four red shoes that look like broken flower pots in a row. The eye goes there first, and a poor fisher's hut turns into a toy.
   - Fix: Cured by the open order wanted/edge-hut-2.md (edge-hut-2.png, legs 50 long with dark algae-green feet). Until it is there, remove the shoes and use the legs of e-hut.png down into the basin, with a ring of ripples round each.
8. **middle**, Offset 1010, x 240-272, y 232-284 (candles) and x 285-335, y 215-285 (gong): the pavilion
   - Fault: The gong is the point of this place, but it is a near-black disc in a black frame. The candles beside it are as tall as the hero, glossy gold wax with a yellow halo, and they win over it.
   - Fix: Set the bronze gong with its red frame from edge-props.png into the pavilion, dulled one step. Replace candle-cluster with three small stubs on the floor board, about 6 by 12, dull cream. They are in request-7-conduit.md, item 18, d-fires.png, which is not on disk yet; until then no candles. Cut ed-glow-candles by half.
9. **middle**, Offset 110, x 340-370, y 305-362; offset 650, x 650-676, y 250-304; offset 1010, x 577-603, y 282-333: hanging lanterns
   - Fault: The same lantern three times, with a neon orange outline, a see-through frame and a light halo in broad morning. It is not of the same hand as the painted lamp on the post at offset 290.
   - Fix: Cut the small iron and paper lamp of edge-props.png (e) as the hanging lamp for all three places. Let it glow only in the dark culvert; under the hut and the walk it hangs unlit, or one of the two goes.
10. **middle**, Offset 560, x 400-525, y 170-238 (offset 650, x 220-345): the upturned dugout behind the tree

- Fault: It reads as a fallen purple-brown roof, not a boat. The trunk hides one trestle, the net looks like twigs, wood chips lie under it like popcorn and a paddle stands cut at the side. With the winch, tripod and fire it leaves the zone's best tree no quiet place.
- Fix: Cut the canoe again from e-things.png (a) at a larger size in grey-brown and move it right until both trestles stand clear of the trunk. Remove ed-chips and ed-paddle. Leave the ground between tree and dugout bare.

11. **middle**, Offset 110, x 275-315, y 228-273; offset 1010, x 440-483, y 227-275 and x 518-556, y 326-372; offset 20, x 172-216, y 325-368: things to break

- Fault: The ribbed gold tub, the blue-green jar and the round red pot have smooth shading and strong colour; they are plastic beside the crates and jars of edge-props. The tub sits high and alone on the walk and is the brightest thing there.
- Fix: Repack np-breakables.png from paintings: the grey-green jar whole and broken of e-things.png (c, d), and the lidded wicker basket of edge-props.png (b). For the pot, crate and fish basket use request-7-conduit.md, item 19, d-jars.png, which has whole and broken states but is not on disk yet.

12. **middle**, Offset 1010, x 705-768, y 155-318; offset 650, x 370-605, y 180-328; offset 290, x 670-725, y 155-305: white dead trees

- Fault: Nearly white with four flat tones and hard edges, they are the lightest shapes on the lake and stand right behind fighters. White stumps between the hut's legs look like pipes. The one at the right edge ends on a level line and seems set down on the water.
- Fix: Cut new ones for edge-near.png from g-dead.png and g-stump.png, hazed two steps towards the lake's colour, their root feet partly under water with a broken ripple. Two in the whole zone are enough, and none behind the hut.

13. **middle**, Offset -280, x 28-85, y 355-432 and x 100-370, y 378-405: the first picture the player sees

- Fault: A dark mooring post stands over the hero's legs at the start. The red path has round clods hanging in pairs like berries, above a ditch of dark blank lumps. The approved first screen opens with the hero free on a clean stone edge.
- Fix: Move the first post in edge-front.png out of the start, about 60 w to the left or away. Rebuild the path's under-edge in ed-dyke-a.png from the first or third row of edge-turf.png without clods, over the slumped bank of e-wall.png row C.

14. **low**, Offset 110, x 150-192, y 65-110 (sun); offset 20, x 205-295, y 80-145 and offset 650 with raiders, x 610-710, y 80-130 (flock)

- Fault: The sun is a computed disc with one pixel sticking out at each of its four points. The far birds are crumpled cyan-white scraps; three hold the same pose and two run into each other, so they read as litter, not as egrets.
- Fix: Take the sun from a painting with a soft uneven rim, partly behind a thin cloud, in two cream tones. For the flock, cut chatgpt/egret-fly.png small with whole colours, in warm cream with one shade, three to five birds, each on its own beat and never overlapping.
