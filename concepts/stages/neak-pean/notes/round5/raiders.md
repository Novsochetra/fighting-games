# raiders, round 5

Scores: {'motion': 7, 'drawing': 6.5, 'effects': 4, 'readability': 6, 'play': 5.5, 'setting': 7}

## Must not be lost

1. The new Prow Bearer. He is really painted: matte skin, a split and chipped teal and ochre bow board, bare feet, and the same man with the same board in every frame. There is real weight in the paddle swing, the brake on his heels, the fall, and the sitting up and taking the board again. The board cracks, breaks (GUARD BREAK), and he fights on bare. At his KO the board and paddle fly off separately. He stands out best on the raft (gallop, about offset 890-930) and warm on teal in the conduit.
2. The lake family of prow, oarsman, poler and diver: red dotted scarf, straw hat, reed cape, bare feet, soft brown outline, all in one pixel size. This is the crew the owner already called "real raiders".
3. How the gallop brings them in. The poler vaults across on his pole, the prow rides in on the buffalo raft with the board braced (screen about x 60-110, y 300-340), the diver leaps with his spear overhead, and two men wait in the drowned tree. This zone is the nearest to Metal Slug 3: pale calm water behind, everybody readable.
4. The start of the hoist fight: two lit niches come up out of the dark shaft, a man crouches in each, then leaps on. One stage, one light, nothing else. Also keep the stone bucket that swings down with its red warning mark.
   Do not touch any of these while curing the rest.

## What is missing to reach 8

MOTION (7): the prow's walk needs its second half, because the same leg passes twice and he limps (open order wanted/prow-walk-c.md). The board must rock a little with his step. Raiders who wait need a waiting act, not one held pose.
DRAWING (6.5): one crew. The slinger, bomber, assassin and Red Cutter are older sheets with hard black outlines, black fills and desert or ninja dress, next to finely shaded lake men. Three or four lake-dressed sheets by the same hand would bring this to 8.
EFFECTS (4): replace three pieces of drawing code with paintings: the ground fire, the flying pot and the flying knife (src/render/fx/enemy-shots.js and hazards.js). The painted fire is already on disk, so most of the way to 7 is one day's wiring. 8 needs a low pitch-fire strip that follows the ground, and a small painted burst when the pot breaks.
READABILITY (6): the pools. Brown men before a brown fig trunk and a brown wall, and the last wave fought in the right 60 px of the screen under the hit counter. Also the black assassin next to the black hero. A calmer, paler patch behind the root wall, an arena that ends inside the picture and an assassin who is not black would give 8.
PLAY (5.5): raiders must come down to the hero. Men stand on a ledge for ten seconds and longer while he fights below, and the first waves trail far behind him outside the picture. The poler, the oarsman and the bomber need a rule: if the hero is under me for more than about 1.5 s, I jump down or strike down.
SETTING (7): the gallop and the hoist are there. The pools and the causeway give the raiders no entrance or place of their own as good as those two, and the landing of the hoist and the throat of the well still show where two paintings meet.

## What the owner would say

- The fire is still drawn by code, it looks like a bar chart. I told you: painted fire, like in Beng Mealea.
- The man with the boat board is good, and the ones with the oar and the straw hat too. But who are the black ninja, the one with the goggles and the fat one with the turban? They come from another game.
- Why do they stand up there and look at me? They must come down and fight, and in the pools I cannot see them against the tree.

## Looks drawn by a script, plastic, cut or badly joined

- Ground fire of the bomber: drawFire in apps/web/games/steel-and-dust-2/src/render/fx/enemy-shots.js:50. Nine upright rectangles, each 3 world px wide with a flat red cap, at even gaps, jumping in height. Seen in the pools at offset about 425-460 and 960, and on the causeway at about 890-945.
- Flying fire pot: drawBomb in the same file, line 39. A 7x7 square with a frame, a cream dot and a blinking 1 px fuse. In his hand it is a round painted pot.
- Flying knife of the slinger: drawKnife in src/render/fx/hazards.js:54. A black line 3 px thick, a line 1 px thick on it and a square handle; no blade.
- Pot break: a ring of loose white and orange squares around the fire bars (pools, about offset 425, screen about x 305-395, y 150-220). The same ring of dots shows around the hero when he is hit on the hoist.
- Brazier flame at the hoist landing (pools, about offset 1015, screen about x 595, y 175-215): three flat tones with a smooth outline, coarser and brighter than the roof beside it.
- Glowing round lump in the red bowl in front of Balaha (pools, about offset 975): smooth, shiny and egg-like, no wick or wax.
- Balaha's back in the pools (about offset 960-1040): the top outline is a dashed row of black pixels, a cut-out edge and not a drawn line. The same dotted black crumbs run along the pillar and the ledges in the well ride (ride about 280-340, screen about x 330-480, y 60-230).
- Dragonfly: a plain bar with blue cross wings (causeway about x 205, y 250; conduit about x 510, y 235).
- Bamboo bundle on the causeway (about offset 185-250): every pole has the same clean bright line, with no split or stain.
- Landing of the hoist (ride about 340-385, screen about x 65-160, y 160-210): pale see-through rectangles with straight edges where the shaft's rock fades into the conduit, and in one frame a thin teal line across the whole screen at about y 102. Joined from two paintings.
- Well throat (raft up, ride about 270-340, screen about x 360-480): a pillar with two ruler-straight sides stands before the honey wall.

## Faults, the most harmful first

1. **high**, Every bomber. Pools offset about 425-460 (screen about x 300-370, y 180-210) and about 960; causeway about 890-945 (screen about x 335-410, y 245-272)
   - Fault: The ground fire is a bar chart: nine flat orange columns with red caps, all one width. On the causeway about 35 px of it hang in the air past the end of the ledge. This is exactly the thing the owner threw out in Beng Mealea, where the good picture is marked 'NOW: painted fire'. One look at it spoils the painted raiders around it.
   - Fix: Delete drawFire in src/render/fx/enemy-shots.js and draw the painted sheet assets/sprites/fx/blaze.png (480x64, six frames), already loaded for the forge hazard: its low frames 1, 5 and 6 for the burning, the tall one only when the pot breaks. Clip it to the ground under it, so that no flame stands past a ledge. If it is too tall for a 36 px patch, use pkFlame.png and pkEmber.png of Preah Khan (commit d87f9fd73, in games/steel-and-dust-2/assets/sprites/fx/). No open order covers this. New order if wanted: a low strip of burning pitch, 40 wide and 14 high, six ragged frames.
2. **high**, Every bomber's throw, for example causeway offset about 890 and pools about 425
   - Fault: The pot in his hand is a round clay pot with a flame. The moment he throws it, it becomes a small brown square with a frame. The player looks at nothing else in that second, because he must dodge it.
   - Fix: Replace drawBomb (enemy-shots.js:39) by a painted pot. pkPot.png of commit d87f9fd73 is on disk (four frames, burning fuse) and is the pot that missions 1 to 3 of Steel & Dust 2 already wear. Turn it a quarter every few ticks. Better later: a new order for a rough lake clay pot with a burning rag, eight turns, matte, without the plus-shaped highlight.
3. **high**, All zones where they appear; clearest on the raft, gallop offset about 895 (screen about x 440-530, y 190-265) and 800 (screen about x 280-380, y 310-375), and on the causeway about offset 890-930
   - Fault: Two crews by two hands. Slinger with goggles and straps, bomber with yellow turban, assassin in a black robe with two scimitars and the Red Cutter as a hooded ninja have hard pure black outlines and large black fills. The prow, oarsman, poler and diver have thin brown outlines, small shading steps and lake clothes. None is a dummy and the pixel size is the same, but side by side they are not one crew, and only half of them belong to Neak Pean.
   - Fix: New order, no open one covers it: a lake slinger, a lake fire-pot man and a lake knife man, each with p-idle.png and the diver's reference as picture input, red dotted scarf, bare feet, brown outline, on the same rows as their present sheets, so that no move changes. Until they are here, take the assassin, bomber and slinger out of most waves and put poler, oarsman, diver and prow in their places.
4. **high**, Pools offset about 425-455, on the fig's root wall (feet at rise 88, screen about x 200-290, y 110-180), hero below at rise 184; also the causeway's first wave at the ledge, and conduit about offset 755
   - Fault: The raiders become dummies by standing still. In one film two oarsmen stand on the root wall shoulder to shoulder in the same pose for some 3000 ticks and never come down, while the hero fights under them and the bomber waits 139 px away. In another it lasts about 600 ticks. The autopilot plays badly there, but a person who goes the lower way sees the same thing.
   - Fix: A rule for every ground raider: hero more than 40 below and within 60 sideways for 90 ticks means he jumps down, or strikes down with the oar or pole. Two of one kind may not stand within 24 px of each other; the second one takes the other side. Have them start different frames of the idle row.
5. **high**, Pools offset about 1040-1145, before the hoist: screen about x 700-756 of 768, y 100-300
   - Fault: The last wave of the zone is fought at the right edge of the picture. The camera has stopped, the raiders stand up to 130 px outside the screen, and the hit counter lies over what is left. A combo of 56 hits was mostly invisible. The Prow Bearer has one of his few pools fights here and nobody sees him.
   - Fix: End the arena inside the picture: a wall for raiders and hero about 60 px before the camera's stop until the wave is done, or let the camera go 120 px further. Bring two of the four in from the left. While the hero is in the right fifth of the screen, move the hit counter to the left side.
6. **high**, Pools offset about 380-460 before the great fig (screen about x 190-300, y 110-200), and offset about 110-480 on the low way before the brown pit wall and the silt baskets (screen about x 340-420, y 300-370)
   - Fault: Brown men before brown roots, a brown pot, a brown wall and yellow baskets, with an orange lamp at their backs. The poler and diver melt into the trunk; the poler's hat and the baskets are one colour. The owner's first rule is that fighters stand out at once.
   - Fix: Paint the strip behind the fighters 20 to 30 percent paler and cooler, as the haze behind the fig already is: let the trunk's lower third fall into green-grey haze, and move the lamp and the big pot 60 px away from the standing place. The paintings for it lie in rework/ from taken/pools-forest.md and taken/pools-wall.md. The open orders pools-canopy.md and pools-ruin.md do not cure this by themselves.
7. **middle**, Every slinger, for example pools offset about 960 and the edge's first wave
   - Fault: The thrown knife is a black stick with a white streak and a red square end. It has no blade and no point, and it turns by rotated lines, so its thickness changes from frame to frame.
   - Fix: Replace drawKnife (src/render/fx/hazards.js:54) for enemy shots by a small painted sheet. New order: a short Khmer throwing knife, dull steel, wrapped handle, 11 px long, eight turns, brown outline. No open order covers it.
8. **middle**, Causeway offset about 120-300 (screen about x 300-400, y 215-260), and the conduit's dark parts
   - Fault: The assassin is nearly black with a hood, as the hero is. When they cross, the player loses himself for a moment. In the conduit the same black sits on dark teal.
   - Fix: The lake knife man of the third fault cures it. Until then recolour the robe to rust red or straw in his palette, or leave him out of the causeway and the conduit and keep him in the drowned tree of the gallop, where the pale lake shows him well.
9. **middle**, The Prow Bearer's walk, all zones; seen best on the causeway offset 155-185
   - Fault: He limps: frames 5 to 7 of the walk are frames 1 to 3 again (src/data/enemies/atlas/prow.js), so the same leg passes twice. The board stands as stiff as a door while the man bobs behind it. The two hurt frames are the same picture, too.
   - Fix: The open order wanted/prow-walk-c.md (p-walk-c.png) brings the missing standing-leg poses; p-walk-b.png is already on disk. Let the board dip one or two pixels a beat after each step, and take the second hurt frame from p-hurt.png with the board pushed back.
10. **middle**, Edge offset 150-780 and the causeway's first wave

- Fault: The first waves have no shape. The poler and his friends trail 200 to 490 px behind the running hero and are outside the picture for five to nine seconds. The new Prow Bearer is met by chance and not presented.
- Fix: Let raiders of a wave come from the front or out of the reeds ahead of him, as the gallop does, and hold the road until two are down. Give the Prow Bearer one first meeting alone on the edge: he stands across the walk with the board braced, two seconds, nobody else.

11. **middle**, Pools, last wave and first wave: 'SWEPT OFF!' over a diver, and the poler

- Fault: The Reed Diver, a man who hides under the water and climbs out of it, drowns when he is knocked into a pool, with 34 health left. It reads as a mistake and gives a kill for nothing.
- Fix: Divers who fall into water dive, and come out again after about 90 ticks at the nearest surfaceIn place, with the row they already have for it. Keep SWEPT OFF for the others.

12. **middle**, Hoist down, ride about 221-237 (screen about x 180-330, y 190-300), for about 450 ticks

- Fault: A good entrance, then a slow fight. The lift stands still, the oarsman guards behind his upright oar, and the word BLOCK is stamped two and three times over both men (it even reads BLOCKK). On a floor 200 px wide the letters are bigger than the faces.
- Fix: Show BLOCK once per guard, small and above the head, never two at a time. Let the oarsman on the hoist guard twice at most and then swing. The stone bucket is better here than a sack: it reads at once and belongs to a dredging shaft, so use r-sack.png from wanted/rides-sack.md only as loot, not in its place.

13. **middle**, Landing of the hoist (ride about 340-385, screen about x 65-160, y 160-210) and throat of the well (raft up, ride about 270-340, screen about x 360-480)

- Fault: Two paintings meet on ruler lines. At the landing pale see-through squares lie over the conduit wall behind the ropes. In the throat a pillar with two straight sides and a dotted black edge stands before the honey wall. The raiders' fight ends in the first, so the eye is on it.
- Fix: Throat: wanted/rides-d-throat-b.md (d-throat-b.png), which leaves the way of the raft free. Landing: no order covers it. End the shaft's rock in a ragged broken lip, block by block, cut from the painting itself, and let the light come in after the rock has gone, not through a fading rectangle.

14. **low**, Causeway, lower way (screen about x 240-420, y 280-370) and offset about 270-300

- Fault: Fights half hidden: lotus leaves and the lotus pot stand before the men in the water, and the fallen Prow Bearer melts into the red-brown pot and plants beside him. Falling leaves, coarser than the figures, cross their faces.
- Fix: Keep the front leaves to the outer thirds of the screen and under knee height, move the red-brown pot 50 px on, or use a grey-green one from the causeway-props painting, and draw the falling leaves behind the fighters and at half their size.
