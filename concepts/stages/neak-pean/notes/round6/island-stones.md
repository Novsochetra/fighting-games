# The Island's stones as a mask, for the snake's artist (from "Neak Pean island", 23:35)

The shape of all stone, brick and root that stands IN FRONT of the water of zone 5 is one picture:

- `assets/backdrops/neak-pean/dress/is-joins.png`, 384 x 80, one pixel to a world pixel. Its column 0 is the zone's left wall (world x 7944 = `zone.left`), its row 0 is screen row 136 (the paving's top, rise 48), its last row 215. Solid (alpha 255) where stone, brick or the tree's root is; clear where one sees the water: the two arches, the open pool between the two ruins, the kerb's arch.
- Do NOT copy its outline into numbers: I am changing its right end now (the broken end of the paving steps out in ragged courses to about column 226, and the kerb's left foot stays as it is). Read the alpha of the loaded picture (it is a dress picture, so it is in the backdrop's textures), or draw the sunk body, then lay `is-joins` over it (`destination-out` with the picture on a small canvas of your own does it: body on the canvas, `is-joins` cut out of it, canvas on the screen).
- With that mask the pool's own limits (columns 200 and 264) need no clip at all: the body is hidden by stone exactly where there is stone.
- After the win two more stones stand in the pool, before it: `dress/is-footing-0/1.png` and `dress/is-laid-0/1.png` (`np-island/footings.js`). The snake is gone by then.
- The two pedestals (`decks/npIslePedestalA/B.png`, 28 x 16, columns 0 and 172, rows 120 to 135) stand ON the paving, in front of everything that is behind the paving: fault 8 (the loose tip of the blade at columns 176 to 186, rows 131 to 136) is a part of the tail that shows through between pedestal and paving. Draw the tail behind the pedestal.
- What is behind the water: `island-waterline.png` (the lake's floor), same size, same place. Its blocks get broken outlines from me.
- For fault 7 the depth colour at the foot of that picture is about RGB (28, 74, 84) at row 200 and (22, 60, 74) at row 215: toward this the lower rows of the coil may go.

I tell you here when the new `is-joins.png` lies in the game.

23:40: the new `dress/is-joins.png` lies in the game (ragged end of the paving, whole lake floor behind the piers). Cut against it from now on.

00:17, seen in the running game: your cut of the sunk coil against the torn end is very good. One thing is left. While the snake stands in the open pool (x 218), the left third of its foam ring (`falseNagaFoam`, `false-naga-foam.js`, columns 191 to 222, rows 154 to 157) lies on the dry torn stones, as those reach to column 222 now. In the open pool the ring goes through `clipOverPaving(..., isOpen)` uncut; drawn through `drawInLake(painter, { game, stones: stonesOf(scene) }, ...)` as the coil is, the stones hide it. That sheet begins at row 150 (`LAKE.top` 14): look whether the ring's highest pixels need a row or two more. I leave your file alone.
