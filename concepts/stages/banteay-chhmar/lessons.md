# What strict judges found in the last mission

Neak Pean was built the same way as this road and fresh judges gave it 6 to 7.5 of 10 in the first round. These are the faults
they called high. Do not make them again. Every builder reads this list before the work and walks down it before the report.

## Light

- Every lamp, candle, brazier and fire puts a warm pool on the floor, the wall and the people beside it. An empty light list is a fault.
- The air must say the hour: things throw shade away from the sun, the far wall and trees have mirrors in water, a shaft of light starts at a hole and
  ends on a floor.
- No haze or dust made of a checkerboard with straight ends. Haze is two or three flat tones in long uneven bands with stepped ends, behind the trees.
- Light nets, glows and shafts lie only on stone. Never over open air, never as a hard line, never as a half disc with a hard edge.

## Things that hang, stand and end

- Nothing floats: a gate on ropes, a gutter, a wheel, a sign: follow each rope with the eye to what holds it.
- No layer, tree, cloud, water or shade ends in an upright or level ruler line in the open. Crowns are not cut flat by the picture's edge.
- A far opening shows a finished place: posts have heads and carry something, arches have joints, the back is not a smooth gradient.
- No thing of another culture (Neak Pean's windlass read as a pirate's helm). No shelf rack scaffolds, no dense fence of posts.
- No piece twice in one screen, no row of small things at equal distance, no pair of the same hull.
- No small thing twice the size of another thing of its kind: a carved head, a door, a lamp agree with a man of 30 w.

## Focal pieces

- The focal piece of the map must be there, whole, as the map says it, and be the first thing the eye finds. It is not a poster in a frame: its roots,
  steps, vines and shade reach out and tie it to the floor and the walls beside it.
- Nothing else on the screen calls louder: no orange door at the edge, no pale plain column, no yellow plank.
- The far temple must not melt into the play floor: a band of water, shade or trees lies between them, in another value.
- The far picture changes as one walks: another tower, another tree group, nearer walls. The same picture on fifteen screens reads as wallpaper.
- The reveal (the plain, the wall, the black sun) is clear of trees and posts at the place where it should take the breath.

## Water

- Still water is level. Two heights of water are joined by a sill and a fall.
- Water has a bed: lit tops of stones just under the line, a clear middle, a deep blue-green end; drowned things with soft outlines.
- Its line is not one hard white rule: bright in the open, broken and darker where it meets a thing, with a wet band over it.
- A fall starts in a slot, has foam and rings where it lands, and stops there: never through a surface.
- Mirrors are broken strokes that thin out downward.

## Moving things

- Birds in flight are drawn with spread wings, stretched, six frames or more, never a lump; they fly long lines, not over the focal piece.
- A pose is not held for a long time and does not jump to one that is far away: put drawings between. Feet do not slide: the foot on the ground moves
  back exactly as fast as the man goes forward. A blow has a wind-up, an arc and an end; a tool never jumps from hand to hand.
- Effects come out of the right place: a splash out of water, dust off a floor, a spark off stone.
- What a boss does is told by a sign one can see at a glance, and the moment to strike him looks open.
- Nothing sails or walks through an animal, a villager or a carving.
- Raiders spread out: no clump of four in one brown behind brown baskets. The ground behind a fight is calm and of another value than the fighters.

## Rides

- The rope goes all the way up, off the screen. The hole one comes out of joins the next zone's picture without a level line.
- What is lit in the shaft (candles, falls) sits in its painted niche at every moment of the ride.
- Fronts of the old zone leave without a flat cut top.

## Play

- No raider comes in on top of a wall over the screen, or stays where he cannot be reached.
- No deck runs across a holy carving, and no feet stand on one.
- Quiet beats wait for the fight to end.

## True pixel art (2026-12-28)

No picture goes into the game before it is measured: `scripts/bc_true_pixels.py [files]` gives its colours, its half-clear
pixels and how many pixels lie alone. Two ways to clean, and they are not the same:

- A smooth thing (a machine, a body, a roof of straw): even it, few colours, join every lone pixel (`evened`, `joined`).
- Carved stone and leaves: only few colours and no grain (`cleaned`). The first way turns carvings into blots.

The frames of one thing are cleaned together, or their colours flicker. `scripts/bc_cleaned.py` does this for the whole
mission; run it last, after the cutters and `bc_mended.py`.
