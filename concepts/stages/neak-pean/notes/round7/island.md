# Judge, round 7: island

{'environment': 8.3, 'composition': 8.2, 'effects': 7.2, 'light': 8.3, 'grading': 8.3, 'tiles': 8}

## best

The screen reads in one second: great tree at the left, dark gate at the right, and the honey sanctuary with its two nagas between them over an open lake. I would bet this owner says yes to it as a whole. Do not lose these things. (1) The colour story. As the machine snake comes, the gold leaves the sanctuary, the horse and the lake. The pale snake with its orange fan then stands alone before grey stone, and the gold floods back when it lies still. (2) The great tree with its roots over the paving. They bend, fork, thin and end in points, and nothing is on a ruler line. This is the opposite of what he complained about on 22 December. (3) The worn lotus frieze and the two uneven arches, with the snake's coil and its dark swimming body seen through them. (4) The clear cut through the water with old masonry in it. (5) The calm sky, the empty lake round the horse, and the bare paving, so hero and boss stand out. (6) The torn water columns of the overload and the broken honey reflection under the sanctuary.

## toEight

Only effects is under 8. Three things are missing. (1) The payoff must be seen as water: the banner says the healing water is free, but no water runs anywhere afterwards. (2) The boss's steam must be steam: torn, thin, see-through wisps like the smoke in the approved gallery-roofs picture, not small hard clouds with flat blue undersides. (3) The raft at the start must sink in the lake, not inside the tree's roots with foam and a burning flame on the bark. The far egrets should also fly apart, so they read as birds. With the first two done I would give effects 8. The other five pass. The naga heads and the regular blocks under water keep them from going higher.

## ownerSays

1. Yes, this one is beautiful: the temple and the tree look old and real, and I love how the gold goes away when the snake comes and comes back after it.
2. But the smoke from the snake looks like small cartoon clouds, and it says the healing water is free but I do not see any water running.
3. Why does the raft sink inside the tree roots with the fire still burning? And look at the naga heads again, some of them look like faces, not like a snake.

## drawnByCode

1. assets/sprites/fx/falseNagaSteam.png (cut from rework/x-steam.png): frames 2 to 7 are tiny hard cumulus clouds with flat bellies, brighter and coarser than anything beside them. They look like a toy or an emoji and are the only plastic thing on the screen.
2. ride/np-raft-moored with dress/is-tree-grip-0 (src/data/backdrops/neak-pean-well.js, `sinks`): the raft's fence, lamp and foam lie on the great tree's trunk while the paving hides their feet. This is two paintings whose depths do not meet.
3. The well head behind the water curtain, arrival frames 4:1415 to 4:1420 (neak-pean-well-head.js): a blue-tinted copy of the well with ruler-straight upright edges at picture x 170 to 213 and a level line at y 390, with the paving's pier standing on it. It lasts well under a second.
4. The ride's daylight over the sky (`daylight: 'daylight'` in neak-pean-well.js): a one-pixel dot grid in two blues over the upper third of the sky. It pops away when the zone begins.
5. fx/air-egret-far-0..7: good birds cut from ed-egrets-small.png, but five fly so close that they merge into one pale rag with no outline.
6. Not at fault: island-temple.png, is-joins.png, the tree, the horse, the gate, the lotus and the reeds all read as painted, at one pixel size.

## faults

1. place: Zone 5, every time the snake overheats, and at its death (ticks 523 to 571 of the end film). Picture x 170 to 300, y 60 to 160, over the stone horse and the left naga.
   fault: The steam is three small, hard, white clouds with a flat blue-grey underside. They are brighter than the sky's own clouds and cover the horse's head and neck. After the hits this is the brightest thing on the screen, and it looks like a sticker. The owner's word for it is plastic, and he sees it several times in each fight.
   fix: Keep frame 1 of falseNagaSteam.png (the jet at the vent) and replace the rest. Order `x-steam-c.png`, 1536x1024, 8 px to a game px, pure magenta #FF00FF ground, two rows of four frames, each 40 wide by 52 high, foot of the steam at the bottom middle. Hot steam escaping from a crack in a machine, seen from the side: a thin fast jet, then a torn column that leans to the right, frays into uneven threads and opens holes through which the ground shows. The last three frames are only loose threads. Four matte tones from warm grey-white to jade-grey, lit from the upper left. No round puffs, no flat underside, no outline, no separate little clouds. Match the smoke in notes/approved/gallery-roofs.png and the torn edges of rework/w-column.png. Until it is painted, play only frame 1 and let it rise 12 px and fade in steps.
   weight: middle
2. place: Zone 5 after the snake is dead (ticks 640 to 2000). The whole picture, above all the sanctuary's stair at x 425 to 520, y 200 to 260, and the gap at x 440 to 470, y 290 to 337.
   fault: The banner says THE HEALING WATER IS FREE, but no water runs. Two bubbling rings and two splashes under the stones last about a second, then the lake is exactly as calm as before. The gold comes back, so the light tells the story, but the water, which is what this temple is about, does not.
   fix: Let water run from the sanctuary once the stone is gold again, and keep it running. Put two narrow veils, 5 to 7 px wide, from the lower basin's rim beside the stair (picture x about 418 and 528, y 205 to 258), cut from the narrow strips of rework/w-falls-b.png or from rework/o-pours.png, toned to the lake's jade and honey. Add a small broken foam ring where each meets the lake, from rework/w-spouts.png, bottom row. If the cut looks stuck on, order `il-sanctuary-water.png`, 1536x1024, same size and grid as rework/il-sanctuary.png and with that picture as input: only the water, on magenta, four frames. Clear water wells over the lower lotus basin at both sides of the stair and falls in thin, uneven, torn threads with gaps where the stone shows, light from the upper left, no even stripes and no smooth tube.
   weight: middle
3. place: Zone 5, arrival, ticks 24 to 66. Picture x 50 to 240, y 205 to 270, at the hero's feet.
   fault: The raft lies before the tree's trunk but behind the paving and the roots, so it seems to sink into the tree. White foam lies on the bark, and the lamp's flame burns on between the roots until it is gone. This is the first second of the scene, exactly where the player looks, and it is the 'joined from two paintings that do not meet' that he looks for first.
   fix: Put the raft in the lake. Draw the trunk and its big right-hand root over the raft, not only is-tree-grip-0, so that only the part right of picture x 105 is ever seen. Clip the foam (`rings`) to open water in the same way. Put the flame out in one puff as its bowl reaches the water's line. A cheaper cure: let the raft drift 40 px to the right and go down in the open water between the root's end (x 170) and the pedestal (x 345), where the arch shows it again.
   weight: middle
4. place: Zone 5, always. Both nagas, picture x 280 to 384, y 108 to 170, and x 535 to 638, y 108 to 170.
   fault: The heads are about 16 px round balls with a dot eye and an open square mouth. The middle head of each and the two beside it read as shouting monkey or human faces. The original painting still had fangs and snouts, which were lost in the cut. The owner is Khmer and this is the holy thing of the picture. Rule 7 forbids human faces.
   fix: Order `il-naga-heads.png`, 1536x1024, 12 px to a game px, with rework/il-sanctuary.png and rework/c-naga.png as input. Two hoods with seven heads, the left and the right one not mirrored, each 54 wide and 64 high, clear magenta round them, ending below in the same neck at the same width as in il-sanctuary.png. The three heads on each side are in clear profile: a flat cobra skull, a long snout pointing outward, one slit eye, the jaw closed or open by one pixel row, a pointed crest three px high. The middle head is seen from the front with a broad snout and two nostrils, the mouth a thin line. Honey-grey worn sandstone lit from the upper left, lichen, one chipped crest. No round face, no wide open mouth. Then lay the heads on island-temple.png and its robbed copy.
   weight: middle
5. place: Zone 5, the flock behind the left naga, start and end of the scene (for example end tick 681). Picture x 250 to 330, y 80 to 125.
   fault: Five pale egrets fly so close together, before pale cloud, that they melt into one torn cream rag. The birds should bring life, but here the eye sees scraps of paper.
   fix: EGRETS_FAR in neak-pean-air-island.js: three birds instead of five, at least 28 px apart and on three heights, their beats a third of a turn apart. Send them out right of the cloud bank, before the blue between x 330 and 430, so each outline is whole. The pictures (cut from ed-egrets-small.png) are good and stay.
   weight: middle
6. place: Zone 5, overload, and whenever the hero stands left of offset 45. Picture x 0 to 90, y 190 to 270.
   fault: As the overload darkens the scene, the black hero before the dark bark of the trunk almost disappears. Only the thin green rim is left. In the approved screens the hero stands out at once.
   fix: During the overload take the dark wash off the great tree by about a third. Or give the trunk between y 190 and 260 one lighter, cooler, flatter tone, so that it falls behind him. The `crowd` rim on the hero could also be one step brighter there.
   weight: middle
7. place: Arrival on the raft, the ride's last part (4:1405 to 4:1430). Picture x 120 to 620, y 0 to 110.
   fault: The ride's daylight lies on the sky as a regular grid of dots in two blues, and it jumps away the moment the zone begins. For a short time the calm sky looks like a printed screen.
   fix: Replace the dither by three whole steps of the flat sky colour (107,169,214 against 122,184,226), or let the daylight end 30 ticks before the zone starts, so nothing jumps.
   weight: low
8. place: Arrival, 4:1410 to 4:1420. Picture x 0 to 330, y 340 to 432.
   fault: While the water curtain falls, the well's heavy columns turn into the paving under it. Below the curtain a blue copy of the well stands behind the paving's pier with ruler-straight edges. It is quick and well hidden by the fall, but a still picture shows it.
   fix: Let the curtain (rework/w-overflow.png, full frames) reach down to the screen's foot for those ticks, or cover the lower part with the foam of rework/w-tide.png until the paving stands alone.
   weight: low
9. place: Zone 5, under the water. Picture x 330 to 450 and x 480 to 600, y 340 to 432.
   fault: The drowned masonry is laid in even courses of clean rectangles, each with a light upper edge. Beside the lively frieze above, it looks newer and more like a brick wall.
   fix: Break three or four joints: one block missing with dark depth behind it, one slipped, one long slab, a tuft of weed over a seam. Take the pieces from rework/cw-wall-wet.png or rework/i-paving-b.png in is-joins.png, and lower the light rims by one tone.
   weight: low
10. place: Zone 5 after the end, the two stones in the gap. Picture x 400 to 525, y 288 to 340.
    fault: The two raised stones are the same lotus block as the pedestals, side by side at one height with the same petals. Their pillars are plain boxes, so the way looks set down rather than risen from a ruin.
    fix: Use the second look for one of them (the cracked or broken-cornered pedestal in rework/i-paving-b.png). Set it 2 px lower and hang a thread of weed and dripping water from its edge for the first seconds.
    weight: low
11. place: Zone 5, left arch. Picture x 80 to 210, y 374 to 392.
    fault: Three or four copies of one small fish stand in a level row at equal distance and hardly move for a second. They look like a pattern, and over the pier they turn pale and half see-through.
    fix: Uneven distances (14, 31, 22 px), heights up to 6 px apart, one fish turned the other way, and let them pass behind the pier. rework/o-fish-small.png is already on disk.
    weight: low
12. place: Zone 5, always. Picture x 428 to 436, y 18 to 52.
    fault: The tower's lotus crown just touches the frame of the clock, so the top of the focal thing is pinched at its left edge.
    fix: Move the island-temple layer with its overlays (glow, shimmer, ripple, mirror, rim, road) 4 px to the right. The right naga still clears the gate.
    weight: low
