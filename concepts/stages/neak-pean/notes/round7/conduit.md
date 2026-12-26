# Judge, round 7: conduit

{'environment': 8.2, 'composition': 7.5, 'effects': 7.8, 'light': 8, 'grading': 8.2, 'tiles': 7.4}

## best

Do not lose any of this:

- The root hall. The tree, its roots over the kerb and arches, and the one hard beam of day are a single painting. The lit roots run down past the lotus and end in points. It is the one thing you look at.
- The calm behind the fight: quiet jade walls, pale hazy openings with stairs and pillars, and only a few warm things (jar, crate, flame, gold wall).
- The worn laterite floor with its own arches, and the dark, quiet water at the foot.
- The water curtain on its beat, which gathers, falls, tears and runs down the steps.
- The start of the ride: the gate opens, the flood runs along the floor, the bell and boardwalk drown and are still seen under clear water, and the diver waits in his lit tunnel.
- The landing: the sheet of water closes over the drum and the island stands there in full noon.
- Raiders in red, straw and bone, who read at once on every floor.

## toEight

Composition (7.5):

- Fight the ride's only raider in the middle of the picture, not against the left edge with two thirds of the screen bare brick.
- Lift the hero off the dark roots and lily pads where wave 3 is fought.

Effects (7.8):

- The upper spout of the well must run down to the water. Now it splashes on a flat wall and is gone, while the ride stands still for the fight.
- The fall beside the great roots needs a source above the pillar.

Tiles (7.4):

- Take away the ruler line where the dark side walls of the throat stop.
- Tooth the straight upright joint between the jade roof and the gold chamber.
- Blend the jade roof into the brown well wall as the ride passes it.
- Change the two toy-size lamp niches for the painted niche the well already has.

Environment, light and grading stand at 8 or a little over. The walk alone, without the ride's joins, I would bet on tonight.

## ownerSays

1. The roots with the light on them are great, and I love the water that rises and carries the raft up. Keep that.
2. Why does the dark wall at the side stop on a straight line, and why does the water stop in the middle of the wall? It is cut off again.
3. On the raft everything happens in the left corner, and near the big roots I lose my fighter. The small orange lamps look like stickers.

## drawnByCode

1. ride/np-well-throat.png over ride/np-well-side-l.png and np-well-side-r.png: both dark side strips of the throat end on one ruler line, brown-black above and slate blue below. Two paintings that do not meet.
2. ride/np-pour-0..15 with np-spatter, used by trickle() in neak-pean-well.js (shaft row 350, 43 rows): the fall and its splash stop on a flat brick face with no ledge.
3. ride/np-well-lap.png and np-well-foot.png against the drain's roof tiles: straight upright joints beside the gold chamber, at picture x 452 and x 478.
4. The foot of ride/np-well-shaft.png (its last 40 rows) with np-well-lap.png: a jade broken roof and a brown slab in two different lights, laid one on the other.
5. dress/cz-torch-0..3.png and cz-torch-face-0..3.png: niches 16 px wide, coarse beside the wall, turned solid orange by their light; the second is wider than the pillar it is cut into.
6. ride/np-raft-*.png: single stray black pixels round the rail, lamp and jars, and open gaps between deck and jars, so it looks moth-eaten on the pale wall.
7. dress/cz-timbers.png: both posts end in a flat cut, and the right one stands half beside the brick it should carry.
8. ride/np-well-drum.png and np-well-jambs.png: big round bulging stones in a black outline, coarser and more toy-like than the island's paving beside them.
9. ride/np-cradle-jade-*.png: a thick black outline and flat grey-green, heavier than everything near it.
10. The light of dress/cz-lamp-0..2.png: a blocky khaki patch in about four flat steps with a hard left edge.
11. conduit-fore.png: the drowned block and the drowned root in front are flat teal smears with no material.
12. ride/np-well-shaft.png about row 605: flat courses meet curved courses with one thin sliver of a course between them. Hardly seen in motion.

## faults

1. place: The ride, ticks about 445 to 515 (film frame 486): left edge x 0-30 at y 287, right edge x 735-768 at y 287. The line runs down the screen from top to water in about a second. Clearest on frames 468 to 492.
   fault: The throat's dark side walls stop on one level ruler line on both sides, and slate-blue stone of another painting begins under it. A root on the right strip is cut through at the same line. It passes right beside the hero, who rides at the left edge. This is the kind of cut the owner looks for first.
   fix: In np-well-throat.png, end both side strips in a broken stone silhouette instead of a level row: stepped blocks and hanging points over 30 to 40 rows, like the underside of the ledge in chatgpt/rework/d-throat-b.png. Let the root on the right end in a point. Grade the last four courses from brown-black to the slate of np-well-side-l and -r, so the tone changes over stones and not on a row.
   weight: high
2. place: The ride, ticks about 270 to 455, and as long as the diver lives, because the raft waits there (film frame 350): picture x 150-185, y 55-150
   fault: Water falls from the upper slot, makes a full splash crown on a flat brick face and is gone. There is no ledge, no basin and no water running on. The ride stands still here for the fight, so the player looks at it for seconds. It reads as a fall cut off in mid-air.
   fix: Use pour() for this slot as for the lower one, in place of trickle(TRICKLE...) in neak-pean-well.js, so it runs down to the well's own water and splashes there. The np-pour and np-spatter frames exist. If a short fall is wanted, order a stone ledge from ChatGPT: a worn brown sandstone corbel basin seen flat from the side, 34 px wide and 14 high, brimming and mossy, light from the upper left, matching d-well-2.png. Put it under the splash and let two thin threads run on from its lip.
   weight: high
3. place: The ride, ticks 270 to 420 (film frames 280 to 406): raft at x 45-245, raider at x 30-60, x 250-768 empty brick
   fault: The only fight of the ride is played in the left corner, the raider pressed against the side wall, while two thirds of the picture is one even brick wall with nothing happening. The approved screens have quiet places round a main thing; here the main thing is at the edge.
   fix: Start the drift after the fight: in CONDUIT_EXIT set driftOver from [0.21, 0.5] to about [0.52, 0.76]. The raft then waits at mid-screen while the diver lives and is clear of the throat's ledge before that comes down to deck height (about 0.84). Check it against the ledge's lowest left point at x 480.
   weight: middle
4. place: Zone offset 620 to 700, the root hall in wave 3 (fight frame 660-0210): hero at x 318, y 255; also offset 670 with the hero before the roots
   fault: The black and green hero stands on dark jade roots and olive lily pads of the same value and hue, and his outline goes. Raiders read well there and he does not. This is the scene's best picture and also where the biggest fight is.
   fix: Lay a thin pale mist from the hall's own haze colour over the lowest 45 to 50 px of cz-rootwall.png, behind the fighters and strongest at the water's line, in two or three flat steps. Move pl-lily-bloom from offset 677 to the basin's left end near 640, or lower it so the pads lie under the fighters' feet and not behind their knees.
   weight: middle
5. place: Zone offset 960 to 1152, the whole last fight: picture x 452-478, y 15-62, and x 478, y 62-150
   fault: The jade roof and its dark navy shade end on two straight upright lines, and the gold chamber's stones begin right behind them. Above the pillar's capital nothing covers the joint. Two paintings side by side, on the brightest corner of the screen.
   fix: Tooth the joint: lay 5 or 6 broken laterite blocks of uneven length over it, from the ragged block ends in the lowest row of chatgpt/rework/d-kit.png, jade-graded on the left and warm on their right faces. Or carry the pillar up to the brown slab with a second block over its capital, cut from d-chamber.png.
   weight: middle
6. place: Zone offset 158 (picture x 316, y 200 at the start) and offset 966 (x 393, y 158 in the last fight)
   fault: The two lamp niches are doll-size and coarse. Their glow turns the whole frame solid orange, so they look like icons stuck on the wall. The second is cut into a pillar narrower than itself and the pillar around it is smudged. The well one minute later shows how good a painted niche is.
   fix: Cut the arched niche from chatgpt/rework/d-well-2.png or d-throat-b.png, fit it to about 24 by 36 px, grade it to the jade wall and light only the inner left cheek and the sill. Use the ride's own np-flame on a candle. Put the second on the carved bay beside the pillar (about offset 985), not on the shaft.
   weight: middle
7. place: The ride, ticks 70 to 126 (film frames 84, 98 and 112): the jade roof at x 0-445, the brown slab at x 405-768, y 90-350
   fault: The drain's roof goes by as a pale jade broken wall with moonlit tops, and the brown slab with a torn end lies on it, both before a brown well wall. Three paintings with three lights in one stack. For almost a second it reads as a collage.
   fix: In np-well-lap.png and the top 26 rows it joins, take the pale rim off the block tops and grade the upper two or three courses from jade to the well's dark brown. Break the slab's torn left end into two or three blocks that interlock with the jade courses.
   weight: middle
8. place: The ride, ticks 440 to 660: raft at x 45-250, y 215-320 on the pale wall
   fault: On the bright wall the raft falls apart. Stray single black pixels sit round the rail, lamp and jars, the wall shines through between deck and jars, and rail and jars have the wall's own brown. In the dark lower well the same raft looks fine.
   fix: Cut the raft again from chatgpt/rework/d-raft.png: one closed dark-brown outline, no loose pixels, a solid shaded back row of bamboo behind the jars. In the noon looks (np-raft-noon-0 to -2) keep the wood two steps darker than the wall and light only its top edges.
   weight: middle
9. place: Zone offset 560 to 760: the fall at x 372-392, from y 57 down (picture at 580)
   fault: The fall left of the great roots begins on a level row right under a pillar's capital, as if the pillar were a pipe. There is no crack or slot and nothing wet above it.
   fix: Start the water at the top of the screen, out of the roof's crack behind the capital, and let it slip over the capital's edge with a small broken lip (row 2 of chatgpt/rework/d-falls.png). Darken the stone above it as wet.
   weight: low
10. place: The ride, ticks 585 to 690: the drum's pillars at x 0-50 and x 240-330
    fault: The well's head is built of big round bulging stones in a heavy black outline. It looks like a toy beside the fine carved paving and roots of the island next to it.
    fix: Shrink the outline of np-well-drum.png and np-well-jambs.png to dark brown and add chips and lichen from the painting. If there is time, order a new head: the flat-side cut through an old round sandstone well, 168 by 93 px, square worn blocks with a lotus-petal rim, matching il-paving.png, noon light from the upper left.
    weight: low
11. place: Zone offset 0 to 130: the cradle at x 10-230, y 60-310
    fault: The first thing seen on arrival is the heaviest in outline: thick black lines and flat grey-green, with the deck seen a little from above. Only the left ropes take the torch's light. It goes up after a second or two, so it does little harm.
    fix: Turn the outline of np-cradle-jade-* from black to the wall's deep jade and warm the deck's left end and the hook with the torch's colour, as is already done on the ropes.
    weight: low
12. place: Zone offset 510: two posts at x 335-395, y 190-300 (picture at 490)
    fault: The diggers' shoring holds nothing. Both posts have a flat cut top with a small gap under the bricks, and the right one stands half beside its brick.
    fix: Move cz-timbers about 4 px to the right and 2 px up, and lay a short bamboo or plank cap across both posts under the bricks, cut from the same painting.
    weight: low
13. place: Zone offset 241: the oil lamp on the shelf, x 470-500, y 155-200 (picture at 40)
    fault: The lamp's light is a khaki block with a hard left edge. It looks like a stain on the wall, not like light.
    fix: Make the glow rounder and centred on the flame, warm orange instead of khaki, and let it catch the edge of the shelf and the left side of the jar.
    weight: low
14. place: The front at zone offset 850 to 1030 (x 310-430, y 378-432) and at 310 to 490 (x 480-690, y 390-432)
    fault: The drowned block and the drowned root in the front are flat teal shapes without grain or edges. They look like smears on the water.
    fix: Give conduit-fore.png two more value steps from the paintings: a chipped top edge and tool marks on the block, bark lines on the root. Keep them dark. The fallen blocks at the foot of d-chamber.png are a good source.
    weight: low
