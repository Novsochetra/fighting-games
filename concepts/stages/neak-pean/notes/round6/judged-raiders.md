motion 6.5 drawing 7.5 effects 6.5 readability 6.5 play 6 setting 7.5
BEST The river crew itself. Prow Bearer, diver, poler and oarsman look like one crew by one hand: red and white headscarves, bare feet, warm brown skin, one clean dark outline, one pixel size. None of them is plastic.

Keep these exactly as they are:

- The Prow Bearer's striped teal and orange board.
- His wind-up with the paddle behind his head, his turn, and the lean-back stop at the end of his charge.
- The painted get-up: he sits, crouches, then lifts the board off the floor.
- At his death, board and paddle fly off and turn on their own. The board creaks, breaks, and he fights on without it.
- The oarsman's leap with the oar over his head and the poler's vault, with the red strip on the ground.
- The splashes round their feet in the shallows.
- The hoist: two raiders wait in two lit niches, seen before they jump, then two divers drop past the hook. It is the best staged fight of the crew.
- The calm haze behind the causeway, where every raider is seen at once.
  TOEIGHT MOTION (6.5): the paddle blow needs its missing drawing between 'behind the head' and 'full reach' (painted already in p-swing-b.png). The hop with the board needs a real leap pose. The charging board must tilt and shake. The paddle must turn while he is knocked through the air.

DRAWING (7.5): the swing comes from another painting than his walk, charge and get-up, so trousers and skin change colour when he strikes. Use one painting for all. The loose board must have the same orange as the held one. Assassin and knife man are from another crew.

EFFECTS (6.5): the straight white line on every throw and stab, and the assassin's flat white blades, must go. The thrown knife needs a new painting with a bright steel blade. The bomber's ground fire is good but reads as two separate tongues, with nothing between them.

READABILITY (6.5): keep raiders of different kinds 24 to 28 px apart, not 12. Move the fire pot out from behind their heads. Quieten the roots and bamboo behind the fight in the middle of the Four Pools.

PLAY (6): a raider far off, or on another level, must not hold the right to strike while those beside the hero stand still. The Prow Bearer must strike or charge at least once in every fight he comes to.

SETTING (7.5): the oarsman must not stand in the flames on the hoist, and the falling board must not go through the paving.
OWNER: Why do these two just stand there and do nothing? The hat man and the bomb man wait beside me for five seconds like dummies.
OWNER: I love the man with the board, but when three of them come they stand inside each other and I only see one brown lump, and in the pools I lose them in the roots.
OWNER: Who drew these white lines and white blades? That is code again, not painting. Take it off.
CODE: The straight white line, one step wide, on every throw and stab of the older raiders: slinger, bomber, knife man, assassin. It is a code trail (updateTrail in src/sim/fighters/update-fighter.js, drawn by src/render/fighters/trail.js). It lies away from the hand and the weapon and looks ruled.
CODE: The assassin's two attack smears in assets/sprites/enemies/assassin.png, attack row, drawings 3, 4 and 6: flat pure white leaf shapes as long as the man, no shade, smooth as a vector.
CODE: assets/sprites/fx/npKnife.png: the thrown knife is purple and pink all over with a broken outline. The painting w-knife.png stood on magenta and the ground coloured the blade. In the slinger's hand the same knife is bright steel.
CODE: assets/sprites/enemies/prow.png, attack strip (cut from p-swing-d.png): flatter and harder inks, grey-blue trousers and paler skin than his idle, walk, charge and get-up strips. Two paintings that do not meet.
CODE: assets/sprites/enemies/prow.png, loose strip (cut from p-board and p-board-b): the flying board has dull rust stripes, the held board bright orange. The colour jumps the moment he is hit.
CODE: The Prow Bearer's hop: the standing man lifted up by code, floating before the tree crown.
CODE: assets/sprites/enemies/assassin.png and cutter.png as a whole: almost pure black fill, glowing eyes, another crew and another hand than the river people beside them.
1 [high] Every zone, worst on the Causeway, zone 2 offset 631, third wave with a hero who stands still. Hat man at x 200, y 213 and bomber at x 65, y 213; oarsman and Prow Bearer in the water below at x 460 to 490, y 313.
FAULT Dummies. The poler stands at 59 px from the hero from tick 80 to 390 and the bomber stands with his lit bomb from tick 200 to at least 460 without a throw. The only two turns to attack are held by the oarsman and the Prow Bearer, who took them from more than 160 px away, on another level, and then walk or stand below. In the Edge the Prow Bearer alone gives no blow in 460 ticks. This owner names dummies at once.
FIX Rule, no art. In src/sim/brains/enemy/think-enemy.js, maybeTakeToken: give a turn only to a raider within about 90 px of the hero and on his level (onOneLevel); shots may take one from 150 px. Take the turn back after 90 ticks without a blow, or when the hero changes level. Let the bomber and slinger throw on a clock of their own of about 150 ticks, not from the same two turns.
2 [high] Zone 3 offset 928, x 550 to 640, y 195; zone 4 offset 984, x 255 to 380, y 300; zone 2 offset 992, x 430 to 530, y 230; zone 0 first wave, x 380 to 460, y 220.
FAULT Raiders of different kinds stand inside one another: board, diver, spear and oar in one brown lump of the same skin and the same red scarf. You cannot see who winds up. The good paintings are lost just when the fight is fullest.
FIX In src/sim/brains/enemy/twins.js, crowds() halves the distance for another kind, so it is only 12 px. Use the whole 24, and 30 for the Prow Bearer because his board stands 14 px before him. Those without a turn wait at 60 to 85 px, on both sides of the hero, not all behind the first.
3 [high] Prow Bearer, paddle swing, move ticks 11 to 35, seen at zone 2 offset 155 (any zone).
FAULT The paddle hangs behind his head in one still drawing for over 20 ticks, then in one step it is at full reach in the hero. No drawing between, no weight, no path of the paddle. It is his main blow and it pops.
FIX Plain cut from a painting on disk that is not used: chatgpt/rework/p-swing-b.png has the three missing poses (paddle straight up, paddle coming over the shoulder, low follow-through). Play up at tick 28, over at 32, reach at 34, low at 39. Bring the three to the height of the others by one whole scale before the pixel cut.
4 [high] The Four Pools, zone 3 offset about 500, x 20 to 170, y 130 to 210 (root wall and bamboo trestle); again in the auto fight on the root mass.
FAULT The weakest ground for the crew. Red-brown men stand before red-brown stone, pale-brown roots and bamboo of the same strength and the same fine detail. Oarsman, bomber and hat man are found only when they move. On the Causeway and in the Conduit the same men are seen at once.
FIX Order for a painting: 'The same root wall and bamboo trestle as in the Pools now, side view, same outline and size, but in two or three soft tones: cool grey-green haze over it, no dark lines inside, contrast half of the front path, light from upper left; match the hazy trees behind it and the approved pictures.' Until then let the raiders of this wave enter on the pale open side at the right, not over the roots.
5 [middle] Zone 3 offset 1060, the hoist's fire pot, x 584 to 730, y 185; and on the ride itself, x 290, y 255.
FAULT The flame stands on the fight floor behind the fighters, so fire grows out of the head of the bomber and out of the slinger's throwing arm, and hides his wind-up. On the ride the oarsman lands in the pot and stands in the flames with no harm.
FIX Move the same painted pot: hang it from the hook or the rear rope above head height (30 px higher), or set it on the far left corner outside the rail. Land the oarsman 26 px further in. No new art needed.
6 [middle] Every throw and stab of slinger, bomber, knife man and assassin; seen at zone 3 offset 1060 and zone 2 offset 155.
FAULT A straight white line, ruled, appears over the head at the throw. It follows no hand and no weapon. It is plainly drawn by code beside painted men.
FIX Switch the trail off for these four on this road, as is already done for bosses and for moves with their own timeline (inSwing in src/sim/fighters/update-fighter.js). The pose and the '!' already tell the blow.
7 [middle] The Gallop, zone 1, third wave: dead tree over the raft, x 330 to 470, y 190 to 270.
FAULT Assassin and knife man are not of this crew: black, hooded, glowing eyes, shoes, steel-blue cloth. The assassin is as dark as the hero himself, so for a moment there are two heroes on the roof. His strike is two huge flat white shapes that hide both men.
FIX Change the wave in the Gallop spec: two divers wait on the branch, or a diver and a poler, whose waiting and leaping poses are painted already. If a fifth raider is wanted, order: 'River knife woman, side view facing right, red and white dotted headscarf, short faded teal wrap, bare feet, warm brown skin, two short steel fish knives, 46 px tall in the game, light from upper left, 6 poses: wait crouched on a branch, leap, run, wind-up, cut, hurt; match p-idle-c.png and the spear diver.'
8 [middle] Prow Bearer, change from standing or walking to the swing and back, all zones.
FAULT Trousers turn from dark brown to grey-blue, skin from ember brown to pale pink, and the shading gets flatter, because the swing is cut from p-swing-d.png and the rest from p-idle-c, p-walk-c, p-rush and p-up. The eye catches it at every blow.
FIX Cut the swing from chatgpt/rework/p-swing.png instead: six poses of the same swing in the same hand and colours as p-rush.png and p-up.png, with p-swing-b.png between them. One plain cut, nothing drawn on him.
9 [middle] Slinger's knife in the air, zone 3 offset 1000 to 1060, y about 210; also in the Gallop and the Conduit.
FAULT The knife is a small dull purple thing with holes in its outline. It is hard to see against the horse's carved base, and it is not the bright steel knife he holds in his hand a moment before. The player is hit by something he did not see.
FIX Order: 'One short river knife turning in the air, 8 positions, 45 degrees apart, side view, bright steel blade with one white edge, dark steel shade, brown wood grip with a red cord, clean unbroken dark outline, 24 px long in the game, light from upper left, on a flat green ground, not magenta; match the knife in the slinger's hand on slinger.png.' Replaces npKnife.png.
10 [middle] Prow Bearer's hop between levels, zone 2 offset about 1000, x 600, y 150, before the tree crown; also zone 4 on the way down from the ledges.
FAULT He rises 50 to 60 px in his standing pose, board upright, feet flat, as if lifted by a string. Beside him the poler and the oarsman have real painted leaps.
FIX Order: 'The Prow Bearer, same man and board as p-rush.png, side view facing right, 3 poses: push off with bent knees and the board held low against his side, in the air with knees drawn up and the board tilted over his head, landing in a deep crouch with the board's foot on the ground; 46 px tall man in the game, light from upper left, green ground.' Until then the fifth run pose of p-rush.png (both feet off the ground) as a plain cut.
11 [middle] Prow Bearer's charge, zone 3 offset 900, x 500 to 620, y 190, and zone 2 offset 155.
FAULT The legs run and the board slides along beside them, upright, at one height, like a plank on rails. A board that heavy should lean into the run and strike sparks or splinters from the stone.
FIX Lean the board and man together: use the tilted board of p-swing.png, drawing 4, for the running part if it can be cut whole; else order the six poses of p-rush.png again with the board leaning 15 degrees forward and its foot off the ground on every second step. Add the painted dust under its foot at each step.
12 [middle] Prow Bearer knocked off his feet but not dead, zone 2 offset 155, from 6 to 36 ticks after the blow.
FAULT Man, board and paddle fly as one stiff group. The board slides under him like a surfboard, and the paddle hangs level above him for about 12 ticks without turning and then changes side. At his death the same things fly freely and look far better. The board is also duller in the air than in his hand.
FIX Use for the knock-down what is already on the sheet for the death: the bare man's fall, with the loose board and the paddle strip each on its own arc, landing beside him where the painted get-up picks them up. Take the board's orange for the loose strip from p-board painted anew beside the held board, or cut the loose board from p-up.png, drawing 1.
13 [low] Death of the Prow Bearer, zone 2 offset about 200, 64 ticks after the blow, board at the foot of the log pile.
FAULT The turning board goes through the paving with its lower end, then jumps up flat. A small thing, but the end lies in front of the stone edge.
FIX Stop the turn when the lower corner of the board touches the ground, not its middle: use half the board's height at that angle as its foot, then lay it down over two drawings.
14 [low] The raft up the well, end of zone 4, from the lotus wall to the island, about 9 seconds.
FAULT No raider comes at all; only coins and apples. After the full hoist down it is a pleasant rest, but the painted niches and side tunnels pass by empty and the way up has no shape of its own.
FIX One small beat only: a single diver waits in the lit side tunnel (ride tick about 150, x 385, y 230) and leaps to the raft as it passes, as on the hoist, with the poses that exist. Keep the last third free for the view of the island.
