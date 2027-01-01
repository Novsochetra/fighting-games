# Art checklist for a mission

Read this before you make or change a picture, also when you go on with old work.

1. Read the user's first message again. Copy its rules word for word into each helper's brief.
2. List every picture the mission shows: which painting it comes from, and whether Pixelize made it. Old work counts too: do not trust it, look.
3. Use the user's own paintings first. Order a new one from ChatGPT only for what they lack.
4. Never draw art with code: no ground, wood, plants, animals, people or machines. Code may cut, set together, turn and lay out. Light, water glints, dust and smoke may be code.
5. Every picture goes through the user's Pixelize. Put the pieces of a place on one sheet so that they share one small set of colours (`pb_one_sheet.py`).
6. Zoom in on the ground, the wood and the animals of each zone at 3x. It looks like plastic when it has one long clean shine, ruler-straight lines, round even bricks, a dot pattern or no grain.
7. Show the user one close-up of the ground, the wood and the animals of a zone. Wait for their yes before the other zones.
8. Say plainly in the report which pictures did not follow this list.

## The plastic check

Zoom in on one screen and ask: does this look like one long smooth pipe, with one clean shine line, or the same stone again and again? If yes, it is plastic: make it again. Real stone has joints, holes, cracks, dirt and broken corners. Real wood has grain, splits, stains and uneven joints.

Words for the order of a painting (they gave good ground and bamboo on 2026-12-28):

- stone: "rough old stone, small holes, chips, cracks, broken corners, stains, moss and lichen; every stone a different size and shape; never one clean highlight along each edge; no grid; light in broken patches"
- wood: "weathered straw grey, long cracks, dark stains, uneven joints, frayed rope; no bright gold, no long smooth white shine; each pole a little different and slightly crooked"
- always: "true pixel art, hard square pixels all of one size, no blur, no smooth gradient, no glow, flat side view", then the size

## The mess check

Look at one screen for one second and ask: can I see the hero, the enemy and the path at once? If not, it is a mess. Then:

- fewer things: one large thing to look at on a screen, a few small ones, and empty quiet places between them
- pale, soft far side; clear middle; the path the brightest line; dark quiet ground under it
- near and far never share the same colour and the same light
- nothing busy right behind the hero's walk line
- take things away before you add any

## The corner check

After each change to the ground, and before the user sees it, zoom in 3x on every corner, hole and edge of each zone. Look for:

- gaps one can see through where a wall meets a ceiling or a floor
- things that touch nothing: a root that starts far from its tree, a post without ground
- pictures of old scripts that came back after a rebuild (compare with the last good picture)
- walls that are straight like a ruler

## The top stone check

The user saw this on 2026-12-29: the slabs one walks on had sharp, square ends. Look at the top line of each zone at 4x:

- each slab has small round corners, about 2 to 4 pixels, and no two are the same; cut temple stone is a bit sharper than earth or cave stone
- between two slabs the top line dips a little: a thin line drawn on one flat bar is not a joint
- the end of a slab at a step or a hole is worn too, never a ruler cut
- the roundness comes from the painting or the tile maker, never from a script that rubs pixels out

Words for the painting: "separate worn slabs, each with soft uneven rounded top corners, small dips between them, chipped ends".

## The water and air check

- where a wall goes into water: a heap of its own stones at the foot, never one straight line down to the bed
- each post, rope, brace, lamp and plant: point at what holds it. Nothing to point at: move it or take it away
- a waterfall comes out of something one can see
- on the line between two zones each side draws only its own half: list the piece in both zones

## The clean cut check

- A pillar, an arch or a tree cut out of a bigger painting often brings bits of its old wall along. Look at it
  alone on a flat light colour, 5 times as large, before it goes in a scene.
- The view shows between two pillars and through a broken arch: no dark blocks, no brick bits there.
- The outline is closed and smooth: one dark line all round, no torn teeth, no pixel that sticks out.
- Do not trim a bad cut again and again. Order the piece new, painted so that it stands free on magenta.

## Before the user sees a zone

1. Take new pictures and run the scene checker, with eyes that did not make the art.
2. Mend each mark it is sure of. Say which marks are left, and why.
3. Show the same spot before and after. Keep the new one only when it looks better and the game stays smooth.

## Learned on Banteay Srei (mission file 28)

- A long `top` painting is not shrunk by Pixelize as the `pattern` is: bring it to the block's scale first (0.6 there).
- Slabs need crooked lower sides, or the row looks like bricks with a ruler line under it.
- The back wall of a passage needs its own painting: the kit's bare wall is a smooth grey patch.
- A deck of the ground's own tiles shows the same stones twice, one row over the other. Paint a deck of another material.
- A deck lies on the bank at both ends (4 px over it), or light shows at its end.
- Look through every arch: there must be something painted behind it.
- Plants need a sheet of their own: on one sheet with the timber, Pixelize gives every colour to the brown and the green dies.
- A leg or a wire thinner than one pixel breaks. Try the pose a few painted pixels to the side and keep the whole one.
- Straw and other fine stuff turns into loose dots when it is small. Look at it 8 times as large; if no shape is left, leave it out.
- A front plant stays below the path's top edge, dark, or it hides the hero's feet in a dip.
- A still screen is dead. Give it slow life on each depth: far birds, a grazing beast, leaves that stir, smoke, cloth, a hen.
- What lives far out goes behind the nearer trees (`airBehind` of the layer), never over them.
- A house can be a second road: cut its floor boards out of its own finished picture and lay them as a deck.
- A layer's picture must run past the screen's edge or end ragged. A straight cut end shows as the camera moves.
- Leaves in front of the dark earth look like stray pixels. Keep them behind the ground.
- Plastic check: one long smooth pipe, one clean shine line, or the same stone again and again? Then paint it new, with
  "rough old stone, small holes, cracks, moss, no smooth surface, no shine line, every stone a different size".
- Mess check: one big thing, few small things, pale far side, clear path, dark ground. Too messy: take away, do not add.
- After each ground change look 3 times as large at every corner, hole and edge: no gap to see through, nothing that touches
  nothing, no smooth part.
- The ground's inside is seen in every scene: real painted stones, roots and bands of clay, a little darker than the path,
  never one flat dark brown. In Pixelize keep `middle_dark` at 0. Lay it next to another mission's ground to judge it.
- The underside of an arch is ragged, with a few roots. A straight one looks like a ruler (`underside` of the tile set).
- A picture that fills the ground must also join itself downward: cut the join along a winding line between the stones.
- Put a few old things into the cut earth (a jar, a carved beam, a millstone), or a long bank looks the same everywhere.
- A door from another mission never fits: wrong stone, wrong light. Each road gets its own, on flat ground, no foot over a step.
- A door is seen from the side: its doorway in the wall the hero comes to, its steps down to him, never straight from the front.
- A door's picture has two pixels for each of the game's: lay each pixel down twice, or it is finer than the ground it stands on.
- A wall behind the hero ends in a pillar, never in a cut. Its top reaches the ground beside it, at the same height.
- What one walks on and what carries it come from one painting, so stone lies on stone.
- The ends of steps, the underside and the inside of the ground are one stone: lay their mean colours side by side. A greyer end
  stands on the inside like a square pasted on, and a redder underside like a strip of another wall.
