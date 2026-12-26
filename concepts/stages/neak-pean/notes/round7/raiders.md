# Judge, round 7: raiders

{'motion': 7, 'drawing': 7.5, 'effects': 6, 'readability': 7.5, 'play': 7.5, 'setting': 7.5}

## best

The Prow Bearer himself. He is a real painted man: strong outline, matte bow board with worn teal and orange paint, and visible weight. His long wind-up with the paddle behind his head, the '!' and the red flash is a fair warning. His Board Charge crouches, runs and skids. The board splinters, cracks and breaks blow by blow, then flies off with the paddle. His get-up (lies, sits, kneels, lifts the board, stands) is the best motion in the crew.

Beside him the crew reads as one band: red and white krama cloth, brown leather, orange skin, a thin dark outline and one pixel size for all of them. No raider that comes is a dummy.

Keep the way they arrive: breathing through reeds before they burst out of the pools, wading with foam at the knees and tinted legs, riding log rafts and a buffalo in the Gallop, climbing the fallen tree, and waiting in the lit galleries of the hoist before they leap. Keep the poler's vault with the red mark where he will land.

## toEight

MOTION (7): the raiders have no painted leap. In nearly every wave the diver hangs in one frozen picture for about half a second. The oarsman flies standing with flat feet. On the hoist his legs shrink to a stump and grow back. One painted leap set of whole poses for these two men brings motion to 8.

DRAWING (7.5): the same leap set, because boarders.png is the only sheet in the crew put together from cut parts. After that, one matching front foot and one matching board for the Prow Bearer in all his poses.

EFFECTS (6): the bomber's ground fire must be the painted fire of the approved picture (fx/blaze.png), not coarse flat drops. His flying pot must be the pot he holds in his hand, not a shiny ball. The slinger's knife must keep its size when it leaves the hand.

READABILITY (7.5): on the boat of the Gallop, at the log cart and at the hoist camp, brown men stand before brown wood of the same value. The wood behind them must be calmer and darker there. Raiders in a tight group must stand further apart.

PLAY (7.5): the raft up the well has one weak diver for a ride of ten seconds. A second boarder in its upper half would give it a shape.

SETTING (7.5): the candles in the left gallery of the hoist hang on the wall with no ledge under them.

## ownerSays

1. The shield man is good, I like him, but why does the big man with the oar lose his legs when he jumps on the lift? Did you cut and paste him again? I told you never to do that.
2. This fire is not the painted fire I approved, it is flat orange blobs with big pixels, use the good one.
3. They all jump like a frozen picture, two divers hang in the air in the same pose, give them a real jump.

## drawnByCode

1. assets/sprites/enemies/boarders.png, row oarsmanLeap: put together by np_boarders.py from cut parts. In the fourth frame a foot grows out of the belly, there is no back leg, and the trousers are a dark lump. In the fifth a black trouser shard sticks out at the hip.
2. assets/sprites/enemies/boarders.png, row diverLeap: made by the same script. In the fourth frame a dark red-brown back leg from the run is swapped under a body with orange legs. Used on the hoist and on the raft up the well.
3. assets/sprites/fx/pkFlame.png (15 by 18, about 5 flat colours, drawn at double size): the fire of the broken pot. Its pixels are twice as big as those of the raiders standing in it, and it has flat orange drops with a pale yellow patch.
4. assets/sprites/fx/pkEmber.png: the red dashed line under that fire, with teeth on a ruler line.
5. assets/sprites/fx/pkPot.png: the flying fire pot, drawn by pk_fx_pot.py. It is a perfectly round orange ball with a cross-shaped shine, like a bauble, not like the clay pot in the bomber's hand.
6. The two candles in the left gallery of the hoist (flames placed by neak-pean-hoist.js on wax painted into the wall): a pale lump of wax hangs on the wall with no ledge under it.

## faults

1. place: Zone 3 exit, the hoist, first stop (ride 221 of 420). The oarsman leaps from the left gallery to the cradle, x 255 to 340, y 185 to 260. File assets/sprites/enemies/boarders.png, row oarsmanLeap.
   fault: This leap was put together by a script from cut parts, and it shows. First he rises like a statue, feet flat and legs wide. Then his legs turn into a dark lump with one foot growing out of the belly. Then wide legs come back with a black shard at the hip. All of it happens in about 20 ticks, at the most staged moment of the ride, when the player looks straight at him. It breaks the owner's hardest rule: no pose made by turning or bending cut limbs.
   fix: Order one ChatGPT picture, input assets/sprites/enemies/oarsman.png. The same oarsman (red and white head cloth, brown vest, leather apron, grey trousers, bare feet, grey oar), side view facing right, seven whole poses in one row, the same man and size in each: deep crouch with the oar low behind him; pushing off, back leg straight, toes on the ground; rising, front knee up, back leg trailing; top of the leap, both knees drawn up, oar held across the chest; coming down, legs reaching forward; landing in a deep squat, oar touching the floor; standing up. Standing he is about 62 px high at 768 by 432. Light from the upper left, thin dark outline, plain background. Cut each pose whole, change nothing by script, and use the set on the road and on the hoist. Until it is there, use only whole frames of oarsman.png for this leap and drop frames 3 to 5 of the row.
   weight: high
2. place: Everywhere the Fire-Pot Bomber throws: zone 2 third wave (x 284 to 347, y 215 to 238 at the stone gate), zone 3 second wave (x 272 to 310, y 205 to 235 on the bamboo bridge). Files assets/sprites/fx/pkFlame.png and pkEmber.png.
   fault: The ground fire is a row of fat flat orange drops with a pale patch, over a red dashed line with teeth. Its pixels are twice as big as those of the raiders who stand in it. In the pools it burns on the same road as the finely painted brazier flame. The owner approved a picture labelled 'painted fire', and this is a clear step down from it.
   fix: Use the painted fire on disk, assets/sprites/fx/blaze.png (six frames of 80 by 64: lit, four burning, dying), as a plain cut at the raiders' pixel size, so about 40 by 32 game px. That is close to the 36 game px the patch burns now. Keep its dark coals as the foot of the fire and drop pkEmber. On the stepped bridge use one fire on the step where the pot broke, not separate drops at different heights.
   weight: high
3. place: Every zone. Clearest in zone 3 third wave: two divers at once, x 360 and x 440, y about 170, in the very same picture. Also zone 2 fourth wave at x 645, y 170: oarsman and diver leap on top of each other.
   fault: The leap is one frozen picture. The diver hangs with his spear over his head for about 36 ticks, and nothing in him moves from the water to the ground. The oarsman's hop is his chop pose, so he flies standing with flat feet. Divers come in almost every wave, so the player sees this dozens of times. Two at once look like stamps.
   fix: Use the oarsman's new leap set from the first fault. Order the same set for the diver, input assets/sprites/enemies/diver.png, side view facing right, about 60 px high at 768 by 432, light from the upper left, seven whole poses: crouch; bursting up, body straight, spear along the body; rising, one knee up; top, knees drawn up, spear lifted; falling, spear point turning down, legs reaching; squat; standing up. Let the height of the leap choose the pose. Start two leaps of one group at least 20 ticks apart.
   weight: middle
4. place: Zones 2 and 3, the pot in flight, for example zone 3 second wave at x 400, y 150. File assets/sprites/fx/pkPot.png.
   fault: The flying pot is a perfectly round, shiny orange ball with a cross-shaped highlight, drawn by a script. It looks like a bauble or a fruit. It is not the dark clay pot with a rag that the bomber held a moment earlier. The owner forbids anything drawn on what they throw, and he hates plastic shine.
   fix: Make a plain cut of the pot with its burning wick from the bomber's hand in the bomber sheet, at the same pixel size, and let it fly like that. If the hand covers too much of it, order it: one small round clay pot, dark matte red-brown, short neck stuffed with a burning rag, four whole poses tumbling in the air, about 16 px across at 768 by 432, light from the upper left, matched to the pot in the bomber sheet.
   weight: middle
5. place: Zone 3 exit, the hoist, left gallery at the first stop, about x 203 to 220, y 232 to 255. Seen once the oarsman has left.
   fault: Two candle flames stand on a pale lump of wax that hangs on the dark wall with nothing under it. The right gallery shows how it should be, with a candle on a small stone ledge. The owner looks for floating things first, and the cradle stops exactly here during the fight.
   fix: Take the stone ledge with its candle from the right gallery of the same wall painting as a plain cut and set it into the left gallery in place of the lump. Put one flame on its wick. No new painting is needed.
   weight: middle
6. place: Zone 4 exit, the raft up the well. The diver leaps from the side tunnel, lands at about tick 174 and is beaten by tick 250 of about 610. The raft is at about x 480 to 640, y 330 at that time.
   fault: The whole ride has one fight against one light raider with 34 health. After him about six seconds pass with only coins, carp and leaves. For the last ride before the boss this has no shape. The hoist before it had two pairs of raiders and a falling sack.
   fix: Bring one more boarder in the upper half, about tick 330 to 380, where the wall turns light. The oarsman with his new leap can step out of a second side tunnel on the other side, using the tunnel painting that is already in the wall. Keep the last three seconds quiet before the island.
   weight: middle
7. place: Zone 1, the Gallop. The Prow Bearer stands under the thatched roof, about x 396, y 335 and x 346, y 336. The oarsman stands before the jars at the stern, about x 215, y 335.
   fault: A brown board, brown paddle and brown vest stand among bamboo posts, thatch, lanterns and brown jars of the same value. At normal speed only his red scarf is seen and the board looks like one more post, although the board is what the player must read to know he is blocked.
   fix: Leave the raiders alone. Lower the light and colour of the jars, the posts behind the fighters and the far wood under the roof by one step, so the water behind stays the light field and the men stand before it. Take one of the two jars at the stern away. Have the Prow Bearer wait on the open deck before or behind the roof, not under it.
   weight: middle
8. place: Zone 2 first wave at the log cart (diver about x 460, y 242), and zone 3 at the hoist camp near offset 1040 to 1070 by the trunk, ropes and brazier (slinger and bomber).
   fault: Brown and orange men stand before brown logs and ropes with hard dark lines of the same thickness. The diver at the cart and the slinger at the trunk melt into them when they stand still, just before they strike.
   fix: Darken and calm the log cart and the camp's trunk and ropes by one step behind the fight line, with fewer light edges. Or let raiders stop left or right of the cart, never in the middle of it. No change to the raiders.
   weight: low
9. place: Zone 3 exit, the hoist, first stop. Oarsman and diver together at x 370 to 430, y about 258, from tick 285 to 420 of my film. The hero stood still in it.
   fault: Both raiders end at the same end of the cradle, one drawn on top of the other. The paddle, the spear and four arms become one lump, and the player cannot see which of them starts his blow.
   fix: On the cradle give each boarder his own side: the oarsman keeps the left end he landed on, the diver the right end. If they must share a side, keep them at least 26 game px apart.
   weight: low
10. place: All zones, the Prow Bearer from standing to walking, charging and hopping, for example zone 4 first wave at x 387, y 285 and in his hop at x 485, y 255.
    fault: His front foot is dark red-brown like a boot when he stands, guards and swings, and pale bare skin when he walks, charges and hops. In the charge and the hop the board is narrower and lighter, with a dotted seam. It changes each time he starts to move.
    fix: Recut the standing, guard and swing poses from the paintings in concepts/stages/neak-pean/chatgpt/rework (p-idle-c, p-guard, p-swing) where the foot is bare. Where none has it, order those poses again with p-walk-a.png as input: the same man facing right, both feet bare, the wide board with teal and orange paint. Do not recolour by script.
    weight: low
11. place: Zone 4 first wave, the Knife Slinger's throw, knife at x 213, y 234 and x 369, y 256. File assets/sprites/fx/npKnife.png.
    fault: The knife in the air is about twice as long as the pale blade in his raised hand and gets a thick brown handle with red bands. It grows as it leaves him. It is easy to see, which is good for play, but it is not the same knife.
    fix: Use a smaller plain cut of concepts/stages/neak-pean/chatgpt/rework/np-knife-turn.png, about 18 px long instead of 26, so it stays readable and is close to the one in his hand.
    weight: low
12. place: Any zone, the poler's vault, tick 38 to 40 of the move, just before he comes down on the hero.
    fault: He flies in a round curl with his cape streaming, and in one tick he stands upright in the air with the pole over his shoulder. The curl and the blow do not join.
    fix: Hold the last curl frame until he is a third lower, then show the first frame of the blow, so the change falls into the fall. If a frame is missing, order one pose: the same poler, facing right, legs opening for the ground, pole swinging up over his head, matched to assets/sprites/enemies/poler.png.
    weight: low
13. place: Zone 0 second wave, the Prow Bearer's first appearance, on the ledge by the tree, about x 544, y 208, while the hero stands below at the sluice.
    fault: The new enemy walks in slowly and then stands on the edge for about two seconds, only breathing, before he drops down. This is his introduction, and he looks as if he does not know what to do.
    fix: When the hero is below, let him hop down after half a second at most, with the painted hop he already has, and put his board forward as he lands.
    weight: low
14. place: Any zone, the Prow Bearer thrown or beaten: in the air and on the first ticks on the ground.
    fault: In the air he lies on his board as if he were surfing, and as he lands the paddle sinks into his body for about three ticks.
    fix: Skip the lying frame in the air and show the painted hurt pose (p-hurt.png) until he touches the ground. Drop the one frame where the paddle crosses the body.
    weight: low
