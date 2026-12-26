# Made: part small (2026-12-26)

Every picture below is cut from a painting; no script draws a figure, plant, stone or flame any more in
these. Scripts lie in `../scripts`.

| What                                                                 | Painted from                                                                                             | Script                                                |
| -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Breakables `sprites/lake/np-breakables.png`                          | `drain-wall.png` jar, `rework/e-things.png` ash jar (toward celadon), `np-breakables-crates`, `-baskets` | `np_small_breakables.py`                              |
| Conduit oil lamp                                                     | `np-lamps` bowls                                                                                         | `np_small_conduit.py`                                 |
| Lake floor and its light net, sunk temple things, weed, lotus stems  | `rework/e-beds.png`, `drowned-things.png`, `rework/c-plants.png`, `lotus-sway.png`                       | `np_small_bed.py`                                     |
| Leaping carp                                                         | `np-life-fish-r2b`, crowns of `rework/d-falls`                                                           | `np_small_fish.py`                                    |
| Causeway carp, gold carp, fry                                        | `np-life-fish-r2b`                                                                                       | `np_zone_causeway_water_life.py`                      |
| Hen, smoke, kingfisher                                               | `rework/e-small.png`                                                                                     | `np_small_yard.py`                                    |
| Butterflies, dragonflies, leaves, petals, monitor, turtle, deep gold | `np-life-insects`, `np-life-small`, `np-life-fish-r2b`, `np-fx-debris`, `np-water-plants`                | `np_small_critters.py`, the leaves `np_air_leaves.py` |
| Lotus, lily pads, flower tufts, leafy vines, hanging roots           | `lotus-sway.png`, `rework/c-plants.png`, `np-water-plants`, `rework/g-flowers.png`, `creepers.png`       | `np_small_plants.py`                                  |
| Egrets (all layers), herons, swallows                                | `chatgpt/egret-fly.png`, `np-life-birds`                                                                 | `np_air_birds.py`                                     |
| The Gallop's egrets and flock, with their painted legs               | `chatgpt/egret-fly.png`                                                                                  | `np_small_egrets.py`                                  |

Before and after, twenty places: `painted-small.jpg`.

## Still weak

- The Conduit's day before the road is `np_zone_conduit_day.py`'s, from `rework/d-light.png`.
- `d-jars` (request-7) is not painted. A wall torch in an iron bracket is still wanted; a niche
  lamp stands in its place.
- The conduit's hanging roots read thinner than the old bundle.
- The edge zone's dress table still lists unused dressing whose old pictures were drawn by script (`creeper-*`, `fish-string*`,
  `roots-a/b/wide`, the garland and jasmine swags, `fruit-tray`, `fallen-leaves`); the hang script that drew them
  is deleted and their old pictures remain.

## Gone

`np_air_wings.py`, `np_air_stands.py`, `np_air_stands_mid.py`, `np_air_swallows.py`, `np_air_small.py`,
`np_dress_water_hang.py`, `np_water_floor.py`, `np_water_stones.py`, `np_temple_hung.py`,
`np_zone_causeway_lamps.py`, `_glow.py`, `_stone.py`, `_works.py`.
