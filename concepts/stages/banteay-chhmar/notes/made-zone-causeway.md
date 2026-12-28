# The Long Causeway (zone `causeway`)

What stands where, by its offset in the zone. `b` is a half screen block of 16: offset = 16 x b + 8.

## Screen by screen

| Offsets      | What one sees                                                                                                                                                                      | What one does                                         |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| -300 to -105 | the red bank ends in the great fig's own root (`cz-fig-root`), laid over the line where the two roads' stones meet                                                                 | the ration crate at -120                              |
| -104 to -8   | the old bank, a ruined arch under it open to the lake (`cz-arch-bank`), the mossed serpent on top (`cz-serpent-old`)                                                               | up two steps                                          |
| -8 to 96     | the calm place: the washing place in ankle water, lotus, a jar with its ladle left on the step; the far temple between the two serpents                                            | down to the water and up again                        |
| 104 to 360   | the second serpent (`cz-serpent`), its rail, the small arch and the great arch (`cz-arches-road`), marigolds at its foot                                                           | wave 1; a raider behind the sheeted stone at 330      |
| 360 to 424   | the first break: the raiders' boards on one trestle, rope on two posts (`cz-bridge`, sheet `boards`)                                                                               | the boards fall; the rubble under them is the low way |
| 392 to 650   | the flat under the spillway, two pieces of the old paving on squat piers over it (`cz-piers`), a fern on a fallen block                                                            | wave 2, on the flat or on the paving                  |
| 648 to 728   | two broken courses the water runs down, three falls                                                                                                                                | the way up                                            |
| 728 to 840   | the second break, a tamarind on the one drowned pier (`cz-tree`)                                                                                                                   | two jumps                                             |
| 840 to 1016  | the loading place over a broken arch (`cz-arch-terrace`): the thatched lookout (`bcLookout64`) with a lit lamp and a teapot under it, mallet and pegs, the raft moored in the arch | wave 3; loot on the lookout                           |
| 930 to 1072  | the crane (`cz-crane`, 10 frames) with its hanging plain stone, the second sheeted stone under it                                                                                  | a raider behind the sheeted stone at 974              |
| 1016 to 1152 | the water stair, a lion looking back, the crooked lamp (`cz-lantern`), the mooring post                                                                                            | down to the boat                                      |

Behind: the far temple keeps clear till offset 400, then the spillway's arches stand before it, and the
brick shrine and the storks' tree show pale over them.

## New names

- Dress (`banteay-chhmar-dress-causeway-more.js`): all `cz-*`.
- Layers: `causeway-islets` (the lake's islets with the shrine and the tree moved and gone pale; from column
  780 on it is the same picture as `lake-islets`, as the moat goes on with it) and `causeway-bank` (the dark
  plants of the screen's lower corners). `lake-islets` and `causeway-front` are no longer used by a scene.
- Deck `bcLookout64`; sheet `bc-bridge-boards.png`.
- Scripts: `bc_zone_causeway_{tones,arches,stones,raiders,small,life,tree,layers}.py`, each run by itself
  from `scripts/` with `~/flux3-env/bin/python`.

## Good to know

- An arch of the dress wants a hollow of the same place in the spec with `{ plain: true }`; its `sink` is the
  rise of the ground under its middle plus 32.
- The flood is `still: true`: with it the lake begins in a step at the bank, hidden by the root. Without it
  the water line runs down a slope over the first hundred pixels.
- No woven traps under the water: at this size they read as nets.
- The great fig, the crate and the breakables are the road's own shared pictures.

## What is still weak

- The two serpents are one picture turned round, one mossed and one clean.
- The open lake laps at no wall any more, as `still` takes that foam away; the basins still do.
- The tile kit's blue-grey blocks by the second break are cooler than the arches beside them.
- The orange and blue jar is the strongest colour on the spillway's screens.
