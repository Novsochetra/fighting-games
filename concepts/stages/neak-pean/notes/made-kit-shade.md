# Made: the tile kits `np-pools` and `np-drain`, and three painted back walls

Since 26 December `np-pools` is cut from the paintings by `np_zone_pools_kit.py` (see `made-zone-pools.md`): all this note says of
its kerb, brick and ferns is of the first, drawn kit, which is gone with `np-pools-back`, a wall no hollow ever named.

Since 27 December the two back walls and their cutters are gone from here too: `np-drain-back` is the Conduit's own painting
(`np_zone_conduit_kit.py`), `np-edge-back` is out. `np_kits_shade.py` has no choices left; it draws the shapes of `np-drain` and
lays that painting over them. What this note says of back walls is of the past.

All in `assets/backdrops/neak-pean/`, drawn by `scripts/np_kits_shade.py` (over `np_kit_shade_*.py`; seeded, so a
run gives the same bytes):

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_kits_shade.py

| Picture                                          | Size                    | What                                                                  |
| ------------------------------------------------ | ----------------------- | --------------------------------------------------------------------- |
| `kit-np-pools`, `kit-np-drain`                   | 128 x 176               | the autotile atlas                                                    |
| `mat-np-pools`, `mat-np-drain`                   | 384 x 96                | long runs: tops, undersides, ledges 16 and 8 thick, sides             |
| `fill-np-pools`, `fill-np-drain`                 | 384 x 256               | the wall, laid in the world's own pixels                              |
| `fringe-np-pools`, `fringe-np-drain`             | 384 wide, under 48 tall | broken brick, ferns, creepers; corbel stones, flowstone, roots, drops |
| `np-pools-back`, `np-drain-back`, `np-edge-back` | 384 x 208               | walls for the back of hollows and halls                               |

## The fills know their height on the screen

A fill is laid in world rows and is 256 tall, more than the 216 of the view, so each of its rows is always at one
height of the screen. Used for: algae at the waterline (`LAKE` = row 194 in the pools, `WATER` = row 174 in the
drain), wet streaks under the kerbs (`KERB_FEET`), and roofs that fall into jade shade toward the screen's top.
**If a zone's water level or kerb height changes, change these numbers and run the script again.**

## Using the back walls

Loaded already: `NEAK_PEAN_BACK_TEXTURES` in `neak-pean-kits.js`, read by `neak-pean.js`. No zone names one yet, so
none shows. Tried in the real mission from a scratch copy of the shot tool; the zone files are the wiring part's,
so these lines are for it to add:

    // 25-neak-pean-conduit.js: the wall under the lintel, now the kit's plain stone
    backs: [[at(20), at(26), 48, -32, 'np-drain-back']],
    // 25-neak-pean-edge.js: behind the culvert's arch and the washed-out bank
    backs: [[at(10) - 4, at(15) + 4, 32, -32, 'np-edge-back'], [at(34) - 4, at(41) + 4, 48, -32, 'np-edge-back']],
    // 25-neak-pean-pools.js
    backs: [[at(1) - 4, at(3) + 4, 24, -32, 'np-pools-back'], [at(65) - 4, at(67) + 4, 32, -32, 'np-pools-back']],

All of them were tried so. Behind a hollow the wall goes 4 px past each edge, or a pale sliver of the scene shows
where a side stone is set in.

The engine lays no pale
tone over a painted wall, so its distance is in the picture (`FAR` in `np_kit_shade_backs.py`). The niches, spouts
and arches lie 38 to 80 rows over the wall's foot, for a wall that ends at the screen's foot (`-32`).

## Weak

- Seen up close, all stones of a kit share one way of being worn; no broken carving or fallen block in the wall.
- The great roof block over the Conduit's squeeze (blocks 29 to 35) is one plain mass 128 tall; a dress piece would
  help it.
- On a deck 16 thick over a hollow, the fringe's first brick row covers the lowest third of the lotus petals.
- Two brick ledges of `np-pools-back` are very level; a hollow only two blocks wide shows little of them.
