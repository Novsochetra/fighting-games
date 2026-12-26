# Made: scenery layers of the Edge, the Gallop and the Causeway

## Build

    cd concepts/stages/neak-pean/scripts
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_layers_water.py [edge|gallop|cause]

Scripts: `np_layers_water*.py` (`_edge`, `_gallop`, `_cause` compose; `_sky` and `_shore` the plates;
`_kit` water and reflections; `_things` cuts from paintings; `_trees`, `_land`, `_spit` hand-drawn).

## Pictures

In `apps/web/games/steel-and-dust-2/assets/backdrops/neak-pean/`, all 216 tall, at most 32 colours.

| Zone   | Picture: width, parallax                                                                           |
| ------ | -------------------------------------------------------------------------------------------------- |
| edge   | plate 440 .03, isle 416 .02, far 525 .1, mid 737 .25, near 1160 .55, front 2147 1.25               |
| gallop | plate 472 .03, isle 428 .02, far 526 .07, trees 790 .2, mid 1297 .45, near 2007 .8, front 3021 1.3 |
| cause  | plate 448 .03, isle 450 .04, far 582 .12, mid 877 .3, near 1370 .6, front 2440 1.25                |

## Data

`src/data/backdrops/neak-pean-scene-{edge,gallop,causeway}.js`, with `-scene-layers.js`:
`lakeLayers(name, lead)` gives `standing(part, parallax)` and `front(parallax)`. Every layer is one
long picture, never tiled: `anchor: 'zone'`, `once`, `shiftX = -lead * parallax`
(lead 300 for the Edge, 534 for the other two). A column is on screen at
`column - (camera - (zone.left - lead)) * parallax`.

Test: `test/unit/data/neak-pean-scenes-water.test.js`.

## Water lines

The engine draws water over these layers from about row 196 (Edge), 178 (Gallop) and 172
(Causeway). Anything in a near layer must stand at or above that row or it is hidden. A change of
flood level in a zone's spec needs its near layer moved too.

## Weak

- The drowned trees are drawn by code; up close on the Gallop they read thin and busy.
- The paddies behind the Edge's first screen are code too, and flatter than the painted art.
- The Gallop's sandbar and fence are small and read as a faint path more than the mock's long spit.
- The island is cut from the mock screens, not from `isle-far`; mid trees cross it at some spots.
- Zone joins cross-fade, so two scenes show through each other for a few steps.
- Reflections and shimmer were judged in stills only, not in motion.
