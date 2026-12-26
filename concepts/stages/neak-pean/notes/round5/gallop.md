# gallop, round 5

Scores: {'motion': 7, 'drawing': 6.5, 'effects': 6.5, 'readability': 6, 'play': 7.5, 'setting': 6}

## Must not be lost

Do not touch these. (1) Balaha's gallop: real weight, hooves strike with rings and spray, mane and tail follow, and the marigold rope sags, then snaps tight and throws up the sheet of water (p2 t354-432). This is the best moment of the zone. (2) The raft from g-raft.png, with its jars seen through clear water, matte bamboo and thatch: the one piece that fully matches the approved screens. (3) The dead tree from g-dead.png that leans over the roof with two raiders on it and "GET UNDER!": a true Metal Slug idea. (4) The rain tree with the egrets (p1 t01380), the best composed screen of the ride because it has one big thing and quiet round it. (5) The painted bow wave (g-bow), the raiders' rafts breaking up, the fishing people who throw a basket of marigolds, the hazy sky and the temple that grows nearer, and the horse kneeling, leaving and looking back over the lake. Limits of this judgement: the game was watched from two filmed runs played by a bot (28 and 66 of 100 health lost), not by a person's hands, and sound was not judged.

## What is missing to reach 8

MOTION (7): the swimming buffalo hardly moves for about 70 ticks (order gallop-buffalo-swim cures it); the front plants must never blink out and in; the knife raider must sit on the wood, not in the air; two in-between frames for the horse's turn at the start (p2 t00315-324), in the same hand as the gallop, so his head and mane do not change and he does not jump 5 px.
DRAWING (6.5): a landing tree that is matte, aged and hazy, with a real room behind its door and roots that end in points; a landing edge of old broken stone; islets without the mirrored ball; front plants repainted; the lantern repainted. With the open orders for the boy, canoe, people and buffalo this reaches 8.
EFFECTS (6.5): the raiders' wash from the painted foam already on disk instead of squares; no pale disc round the lantern by day; about a third of the white dashes on the lake.
READABILITY (6): the lake behind the fight must be air. I measured hard light-to-dark steps between neighbouring pixels: 2 percent in the calm air of the approved first-zone picture, 10 to 16 percent in the lake band behind the raft. Take out about half of the near and middle pieces, make the rest paler, and set the log raft apart from ours.
PLAY (7.5): the last prow raider of wave 2 must not hold the ride for about 14 seconds behind his shield (p1 t1799-2655; part of that was the bot hitting the shield), and the quiet beat must really be quiet, with the golden one fully seen.
SETTING (6): one big thing for each beat with empty water round it; everything seen flat from the side; every foot in the water with a broken ring and a soft reflection; the lake bed must not stop on a vertical line at the landing.

## What the owner would say

- The horse and the raft are great, keep them. But the big tree at the end looks plastic, and the door is just a dark box with nothing inside.
- The roots are cut on a straight line again, and there are small islands that float in the air like a ball.
- The background is too busy: too many small trees, sticks and white lines. I cannot see what is the main thing, make it calm like the first zone.

## Looks drawn by a script, plastic, cut or badly joined

- dress/gl-gate-tree.png (from chatgpt/root-gate-b.png by np_gallop_gate.py): painted, but reads as plastic. Clean green crown, cream roots with a light rim, a flat dark-teal door, a base cut on a ruler line
- The landing kerb (causeway kit): one even grey slab with a straight top and a loose black dash, like new cement, with a red brick piece and a sunken block laid over its face
- backdrops/neak-pean/gallop-mid.png, the mangrove islets (sheet x about 750-815, 1112-1142, 1540-1570): the mirrored underside makes a ball or a hanging flower pot, so they float
- backdrops/neak-pean/gallop-front.png, the bent cattail clump and the bent branch: flat brown-black fill inside a light edge, coarser than the raft, with pinkish leftover pixels
- sprites/lake/np-spray.png as drawn by render/scene/bow-sprays.js under the raiders' rafts: big half-transparent cream squares, a mosaic
- sprites/lake/np-raft-lamp.png and its halo: glossy orange toy box with a tall double handle and a pale banded disc in full daylight
- sprites/lake/np-buffalo.png: smooth airbrushed grey hide, a ruler-straight white waterline, glassy legs; another animal than the painted g-buffalo he turns into
- backdrops/neak-pean/gallop-trees.png, the winding sandbar with the fence (sheet x about 320-490, from chatgpt/sandbar.png): painted from above, all else is flat from the side
- The straight white waterline dash under every piece in gallop-near.png and gallop-mid.png, always the same height and white
- The light streaks on the water (speed-water.js) together with the painted dashes: ruler-straight one-pixel bars over the whole lake
- The straight upper edge of the light front water strip across the whole picture at y about 372
- The white drowned trees at the landing (p1 t04260): cut on a line at the water, no ring, no reflection, no root
- sprites/lake/np-sandbar.png under the rain tree: flat yellow with an even ochre outline
- The palms of sprites/lake/np-covers.png: smooth columns with even stripes and a shine
- The canoe and the fish weir: canoe twice as coarse as its people, weir a neat picket fence
- The upright end of the lake bed at the landing (p1 t03960 x about 582, y395-432)

## Faults, the most harmful first

1. **high**, The whole ride, offset 0-1380: behind the fight, x0-768 y200-340. Worst at p1 t02940, p2 t01938-2118; also p1 t00540
   - Fault: The background is a second stage, not air. At every moment 20 to 30 small things (dead trees, poles, fences, nests, posts, huts, sandbars) stand evenly spread on three or four planes, of like size and contrast, with white and cream dashes over the whole lake. The same hut, fence and winding bar come back at p1 t03720-3960. Nothing is the main thing, and the raiders have to be searched for. This owner's approved screens have one calm hazy distance.
   - Fix: Give each beat one big thing and empty water round it: the hut, then the rain tree, then the lotus, then the leaning tree. Remove about half of the pieces in gallop-near.png and gallop-mid.png and in the FIELDS lists of gallop-scenery.js, never let two verticals stand behind the deck at once, fade the middle plane a further third toward the sky colour, and keep only about one third of the light dashes, gathered in the sun's road. No new painting is needed.
2. **high**, Landing, offset about 1380-1700, p1 t04080: door x372-408 y265-355, tree over most of the picture
   - Fault: The door is a flat dark-teal rectangle: no back wall, no depth, no light. That is the black hole this owner sends back each time. The whole tree is fresher and harder than the rest: saturated green crown, cream roots, a light rim and a dark outline on every root and stone, so it reads as plastic beside the hazy lake and the matte raft. It is the last big picture of the zone.
   - Fix: Order a new landing tree in the hand of g-raft.png and the approved screens, with g-dead.png as the reference for old wood: one great dull grey-brown tree grown over a low broken gate, soft morning haze on it, and through the door a dim inner wall with a worn relief and a shaft of light, or the far lake. Do not only recolour root-gate-b.png, as its own door is a flat dark fill. o-fig.png shows the right way for roots to grip and thin out over old brick.
3. **high**, Landing tree's foot: p2 t04035 x500-560 y372-380; p1 t04080 x520-680 y about 366
   - Fault: The roots end on one ruler line along the kerb's top and as square stubs at the left foot. This is exactly the owner's old complaint about cut roots.
   - Fix: In the new landing painting the roots must run over the edge of the stone, thin out to points at different heights and go into the water or into joints. Until it is there, cut hanging root ends from i-roots.png, tone them to the tree, and let 5 or 6 of them fall over the kerb's face at uneven lengths, with grass or fallen leaves over the joins.
4. **high**, Front plane in the quiet beat: gone between p2 t02808 and t02811 (branch at x90-195 y390-432); back between p2 t02964 and t02967 (cattail clump at x250-345 y385-432)
   - Fault: The front plants blink. A whole branch vanishes from the picture in one step as the quiet beat starts, and a whole dark clump appears from nothing in the middle of the raft as it ends, exactly on top of the golden one, hiding her in her only scene. The eye goes straight to the pop.
   - Fix: Do not switch the layer by beat (the `shown` test on QUIET_BEAT in neak-pean-scene-gallop.js). Leave a gap in the front plants, so the last one goes out at the left edge and the next comes in at the right edge, and keep it empty until she is out of the picture.
5. **high**, Mangrove islets: p2 t00903 x100-190 y255-310; p2 t01752 x165-225 y265-300; also p2 t02991 (gallop-mid.png)
   - Fault: The mirrored lower half has the same strength as the upper half and a round outline, with a pale band under it, so each islet reads as a ball or a hanging flower pot that floats in the air.
   - Fix: Cut the islets at the waterline: arching roots that go into the water at uneven points, a broken ring at each foot, and below it only a faint, stretched, broken reflection at about a quarter of the strength. If the piece has no real roots, order one small mangrove islet seen flat from the side, or remove them, which also calms the lake.
6. **high**, Raiders' rafts under way: p2 t03312 x75-145 y325-380; p2 t03444 x0-95 y325-360; p2 t01839 x0-35 y310-375
   - Fault: The wash is a cloud of big half-transparent cream squares over raft and water, a mosaic made by code. It stands right beside the finely painted foam at our own bow and stern, so the difference is plain, and it veils the feet of the raiders who board.
   - Fix: In bow-sprays.js replace np-spray.png for this zone with solid frames cut from g-bow.png and g-bow-b.png (low rows for a steady pull, high rows for the arrival) and g-wake.png behind the raft. Draw them opaque, at the same pixel size as our own bow wave, only at the waterline.
7. **middle**, Landing kerb: p1 t04080 and t04260, y368-388; block x622-700 y375-400; brick x328-400 y375-385; dash x626-640 y371
   - Fault: The edge is one flat clean grey slab with even height and a straight top, like modern cement. A dark strip under it makes it hover over the water. A red brick piece, a sunken block and reeds from the lake bed are laid over its face, so it looks joined from three paintings.
   - Fix: Build the edge from old broken blocks: the low bank pieces and single stones of c-banks.png, or il-kerb.png if its hand fits, toned to the grey-brown of the raft's morning light, with an uneven top, gaps, moss at the waterline and two stones slipped into the lake. Take the brick piece, the block and the black dash off its face, and put the lake bed's plants behind it.
8. **middle**, Wave 3, leaning tree: p2 t03225-3261, x637-684 y213-265; hovers again at t03306
   - Fault: The knife raider stands in the air: he is right of the slanting trunk with both feet over open water, and he covers part of the assassin, so two dark hoods become one shape. It spoils the best idea of the ride at the moment everybody looks at it.
   - Fix: Move his seat in PERCHED.seats (gallop-fight.js) to the fork of the branch, his feet on the wood, in a crouching frame, and at least one body width from the assassin. When he lets go, start the fall from that seat with a crouch frame and a shake of the branch.
9. **middle**, Wave 2, log raft on the far side: p2 t01860-1932, x190-560 y300-325
   - Fault: The raiders' log raft slides by right behind ours in the same wood, the same light and the same dark outline. The two decks melt together, and raiders seem to stand or lie between our planks and our roof posts. You cannot see at once who is on which raft.
   - Fix: Let it ride 10 to 14 screen pixels higher with a clear strip of water and foam between the hulls. Tint the raft (not the men) paler and cooler while it is in the far lane, with a softer outline. When a raider jumps over, show the splash and the dip at our deck's edge.
10. **middle**, Front plants, whole ride: p2 t02991 x200-265 y375-432; p1 t02460 x410-500 y390-432; p1 t01260 x230-350 y385-432; p1 t00300 x690-768 y390-432

- Fault: The cattail clump and the branch are flat brown-black fill inside a thin light edge, with pinkish leftover pixels, and coarser than all behind them. They pass over the jars under water, the finest part of the raft. The lily pads there are seen from above. They look like bad cut-outs.
- Fix: Keep only the mossy post with rope and the small upright cattails. Order one sheet of front plants for this zone: reeds, a lotus leaf from the side and a drowned branch, in dull olive and brown with inner shading, at the raft's pixel size. Let at most one be in the picture, and only before the stern or the open water, not before the jars.

11. **middle**, Quiet lotus beat, p2 t02919-3021: x130-460 y405-432, and the lake above it

- Fault: The gold shape is the reward of this beat, and it is half lost: pale and see-through, laid over the hull's lower bamboo and cut off by the foot of the picture. Around it are as many trees, posts and pads as in a fight, so nothing tells the player to look down. Most will miss her.
- Fix: Empty this beat: lotus, the boy and sky only. Bring her in ahead of the bow where the water is open (x about 540-760) before she goes under the raft, deeper gold with a soft light on the lake bed, her whole body inside the picture, and slow the horse for about two seconds while she passes.

12. **middle**, Lake bed at the landing: p1 t03960 x about 582 y395-432; p2 t04035 x598-652 y400-432

- Fault: The stony lake bed stops on an upright ruler line, and beside it stands a plain block of teal. It is a visible seam between two paintings, right under the place where the hero steps off.
- Fix: Let the bed rise to the shore: cover the seam with two or three slipped stones from c-banks.png and a dark slope under the kerb, and let the bed's stones thin out over 60 to 80 pixels.

13. **middle**, Swimming buffalo before each raid from astern: p2 t01833 x20-130 y340-390

- Fault: The hide is smooth airbrushed grey with square patches at the harness and waterline, and the body hardly moves for about 70 ticks. Then he turns and becomes another, rough-haired animal. It reads as a plastic toy pulled on a string.
- Fix: The open order gallop-buffalo-swim cures this. When it comes, make the shoulders rise and sink with each stroke, turn the head a little, break the white waterline into a wave at the chest, and add a puff of breath.

14. **middle**, Lantern on our raft, all frames: p1 t00300 x303-327 y300-365; halo at p2 t03294

- Fault: A glossy orange box with a tall double handle, bigger than a hero's chest, with a hard pale disc round it in full daylight. It is in every frame of the ride beside the hero and pulls the eye from the fight. It looks like a toy on the best painting of the zone.
- Fix: Hang the small old lantern from edge-props.png (the one on the post) at about 60 percent of today's size, in dull brass and bamboo, with a small warm core. Remove the disc by day: a few warm pixels on the nearest post are enough.
