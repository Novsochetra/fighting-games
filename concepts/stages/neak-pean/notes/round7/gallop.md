# Judge, round 7: gallop

{'motion': 8.1, 'drawing': 7.8, 'effects': 7.3, 'readability': 7.5, 'play': 7.4, 'setting': 8.1}

## best

The calm, hazy silver-gold lake with one big thing at a time and real emptiness between. Balaha himself: one figure and one pixel size in every pose, an eight-frame stride with weight, the rear, his reflection, and the marigold rope that sags and draws tight. The hand-painted raft with its jars seen through the water. The banyan with bells and the white egrets going up. The raiders waiting on the grey leaning trunk and the egrets leaving its boughs as it comes. The great root tree and gate at the landing, one painting whose roots grip the stone and end in the lake. Balaha's kneel at the end. Do not fill the quiet water with more things while curing the faults.

## toEight

DRAWING (7.8): the palm islet is the one big piece that looks plastic beside the banyan, the dead trees and the root tree; a new painting of it brings this over 8. EFFECTS (7.3): the fall splash must rise behind the raft and not through its planks; no foam left lying on the jars; Balaha's turning spray must start at his hooves; the thatch must not break into a grid of holes when someone lands on it. READABILITY (7.5): the log raft must not hide its crew behind the roof before they board; no palm behind the girl's head and no thanks given behind the thatch; the dropped shield must lie on something; the False Naga must be seen by a player who is not told of it. PLAY (7.4): the leaning trunk is a great moment once and a repeat after that, so once per wave with raiders and then another danger; a clear tell of where wave 2 boards; raiders a little more willing. In my two filmed rides (about 58 to 72 seconds, autopilot fighting) their blows reached the hero only four times and once. I did not test two players or a hero who stands idle.

## ownerSays

1. The white horse and the lake are great, this one I like, keep it.
2. Why is the horse's foot standing in the air, and why does the board float on the roof and in front of the boat?
3. The palm trees look plastic, make them like the big root tree, and don't put them behind the people.

## drawnByCode

1. Passing palm islet, second frame of assets/sprites/lake/np-covers.png: trunks with even dark bars and one straight flat dark strip down the whole right side, a level flat-cut foot of round bushes, stair-step edge on the leaning palm; coarse and plastic beside the banyan in the same sheet
2. Prow Bearer's dropped shield: lies level over empty air past the end of the roof ridge, and slides astern in front of the hull above the waterline (floating; the painting itself is fine)
3. Balaha's hind hooves at the farewell: over the gap past the end of the causeway stone (floating; placement, not drawing)
4. Fall splash npGreatSpray and npSprayFan (np-great-spray.png, np-spray-fan.png, placed by data/gallop-plunges.js): drawn over planks, jars, basket and bow post as if water broke through the deck
5. Spray fans at Balaha's turn: straight upright inner edge, standing 25 to 30 px off his hooves
6. Thatch eave as a body lands on the roof: a regular grid of small square holes for a few ticks
7. Mirror of the elders' stage (dress/pale-stage.png with the code reflection): eye-shaped diamonds and level ruler lines
8. Sky in gallop-plate.png: ruler-straight level edge at y 120 on the left; the left sun wash (grade goldRim) in upright bands about 24 px wide
9. Pale round tree crown without a trunk hanging over the far hills at the start of the ride (gallop-far.png or gallop-plate.png, not traced)
10. Mixed pixel size: raft, stage, canoe, boy's stump and horse at half a world pixel beside banyan, palms, dead trees and gate tree at a whole world pixel; it shows most where the canoe passes the palms

## faults

1. place: Farewell just past the landing, world x 3556 (between zone 1's end and the Causeway), picture x 495-513, y 360-370
   fault: Balaha stands and kneels with his hind hooves past the end of the broken causeway stone: the near hind hoof is wholly over the gap, with lake behind and under it, for about two seconds while nothing else moves. It is the most looked-at still moment of the ride, and this owner looks first for things that float.
   fix: No drawing. In BALAHA (src/data/gallop-run.js) bring `stop` from 372 to about 361, so all four hooves stand on the stone in the standing, kneeling and rising poses; his forelegs may pass in front of the loose block. Check the kneel and the leap off again from the new place.
   weight: high
2. place: Offset 548, wave 2, and offset 758, wave 3: on the roof x 308-377, y 263-280; in the lake x 325-395, y 376-391
   fault: The Prow Bearer's dropped shield floats. On the thatch it lies level with about a quarter of it over empty air past the end of the ridge for three seconds and more. Knocked off the bow it slides astern in front of the planks and jars with its underside about 7 px above the waterline.
   fix: No drawing on it. When it comes to rest within half its length of the roof's end, let it slide off to the deck or into the lake. In the lake lay its middle on the waterline row (world y 199), let the near water sheet cover its lower half, and draw it behind the hull while the raft passes it.
   weight: middle
3. place: Every fall off the bow at any offset, x 450-540, y 325-400, then x 335-425, y 385-402
   fault: A teal-white water column of about 50 x 70 px stands in front of planks, basket and bow post, as if the lake broke through the deck, and slides back along the hull. After it a white-rimmed foam patch lies on the jars. It hides who fights at the bow, and it happens many times in one ride.
   fix: Keep the painting, change the order. For a fall beside the raft draw npGreatSpray between the far water and the hull, with only its lowest foam in front and below the deck's edge. End rings and foam as soon as the hull reaches them (data/gallop-plunges.js, render/scene/gallop/plunges.js).
   weight: middle
4. place: Offset about 640-700, start of the open water after the lotus field, x 440-768, y 50-430
   fault: Palm islet, canoe with the boy and girl, thatch and horse all meet in one place. A palm trunk stands straight behind the girl's head (x 683, y 290), the boy goes wholly behind the roof, and the thrown basket of marigolds crosses the trunk. There is no one focal thing, at the moment made for the two people.
   fix: Part them: call the canoe about 160 px of the way before the palms, or let the island change (COVER and ISLE in src/data/gallop-scenery.js, sim/gallop/isle.js) wait until the canoe is astern. The pair gets open water behind them, then the palms get their own quiet screen.
   weight: middle
5. place: The same palms, offset about 640-760, x 480-740, y 50-430
   fault: They look plastic: even dark bars up the trunks, one straight flat dark strip down the right side, round equal bushes with a level cut foot. They are darker and harder than all round them and are the biggest thing in the picture as they pass.
   fix: New painting for the second frame of np-covers.png. Three old sugar palms on a small mud islet, seen flat from the side, no ground seen from above. Tallest about 165 game px, one shorter, one leaning to the right low over the water; whole group about 235 game px wide. Ragged fronds with some dead brown ones hanging under the crown, trunks uneven in width with worn broken rings, patches of moss, no ruled bars. Low scrub, reeds and bare roots at the foot, roots and mud going down into the lake in the same painting. Light from the upper left, morning haze over the lower third, muted olive and grey-brown. Match the banyan in the first frame of np-covers.png and chatgpt/rework/g-landing.png and g-dead.png. On flat pink.
   weight: middle
6. place: Offset 548, wave 2, x 330-500, y 270-340
   fault: The log raft passes along the far side behind the thatch, so the Prow Bearer and the pole man are hidden but for a hat and a stick for about a second, then come out under the roof among the fighters. The player gets no tell of where they board.
   fix: Let the raft hold and let them crouch and leap while it is still left of the roof's rear post (x under 290), or carry it on and board at the bow past the roof. Their crouch must be seen against open water.
   weight: middle
7. place: Offset 758, wave 3, x 330-768, y 150-400
   fault: The same leaning dead trunk with GET UNDER! comes three times in one wave, the second and third time with nobody on it. It passes behind the roof while the words say it strikes. The best moment of the ride becomes a repeat.
   fix: Bring it once, with its raiders and its egrets (LIMB.every in src/data/gallop-fight.js so long that a second is rare). If the wave lasts, send another danger: a drifting bough cut from chatgpt/rework/g-dead.png, low over the deck. Let one twig of the trunk pass in front of the ridge, so it is seen to sweep the roof.
   weight: middle
8. place: Offset 548, lotus field, x 580-768, y 130-240
   fault: The bush island of the far layer slides before the temple island for over four seconds in the quietest moment of the ride. The one focal thing turns into a brown lump. It happens again in wave 3.
   fix: Shift or shorten the loop of gallop-far.png (parallax 0.07, neak-pean-scene-gallop.js) so its bush island is never in front of gallop-isle1 or gallop-isle2 while the raft holds; leave open haze there.
   weight: middle
9. place: Offset 548, lotus field, x 590-768, y 390-432
   fault: The False Naga is hardly seen. The sheet is a fine machine snake with a red eye, but in the lake it is grey-blue coils on the lowest 30 rows, in the tone of the bed stones and under the horse's reflection. The first hint of the boss is lost.
   fix: No drawing. Let it swim 8 to 10 rows higher and through a stretch of clear dark water without bed stones, with the horse's reflection fainter for that time. Lead the eye with a line of bubbles before it and one slow swell on the surface over it.
   weight: middle
10. place: Offset 404 (elders), offset 338-548 (boy on the stump), and wave 2, roof x 290-560, y 260-330
    fault: The thanks of the people you pass go on behind the thatch: the elders are half hidden, of the boy only a head shows over the ridge. The life of the lake is there but the player does not get it.
    fix: Let them see the raft and throw while they are still ahead of the bow, keep still behind the roof, and bow or wave once more when clear of the stern (src/data/gallop-passers.js, STRANDED in gallop-run.js).
    weight: low
11. place: Offset 40-338, Balaha's turn before the first pull, x 568-620 and from 688, y 353-397
    fault: The two spray fans stand 25 to 30 px off his hooves with a straight upright inner edge, so the water does not come from him. The turn itself is two mirrored front views.
    fix: Move the fans in until they start under the hooves and lay one low painted splash there, cut from chatgpt/rework/g-wake.png or the water under g-horse-turn.png. If a new cut is wanted, one three-quarter pose between the two front views, same size and light as g-horse-turn.png.
    weight: low
12. place: Whenever a body lands on the roof, first seen at offset about 100-338, x 440-468, y 305-322
    fault: For a few ticks the eave of the thatch breaks into a regular grid of small square holes, like a pattern stamp, on the finest painting of the raft.
    fix: Take the stamped holes away. Let the whole eave dip one row and spring back, with two or three painted straws falling, or a second painted cut of the same eave with its straws pushed down.
    weight: low
13. place: Offset 404 elders' stage x 0-120, y 350-392; sky at the start x 0-200, y 120 and x 44-52, y 170-179
    fault: Small code marks: the stage's mirror is eye-shaped diamonds and level ruler lines, the sky has a ruler-straight level edge with upright bands in the left sun wash, and a pale round tree crown hangs over the hills without a trunk.
    fix: Reflection: only short broken strokes of the posts, fading in 12 rows. Sky: break the edge in gallop-plate.png with cloud strokes from the same painting and dither the wash. Take the round crown out.
    weight: low
14. place: Whole ride: fish at x 690, y 370; pole man at x 95, y 382; landmarks in waves 2 and 3
    fault: Carp leap through the horse's legs or behind the basket. One pole man stands upright on the water between the rafts for some ticks before he goes under. The stilt hut, the stone gate and the pair of dead trees with the nest each come by two or three times.
    fix: Keep leaps clear of the horse and raft (LEAPS in src/data/gallop-passers.js). Put him in his falling pose the moment he is off the deck. Let each landmark (src/data/gallop-fields.js) pass once and leave open water in place of the repeats, or add one more cut from chatgpt/dead-trees.png.
    weight: low
