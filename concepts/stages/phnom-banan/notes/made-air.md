# Air: light, moving water and small life (made)

`G` is `apps/web/games/steel-and-dust`.

## Pictures (`G/assets/backdrops/phnom-banan/fx/`)

Built by `scripts/pb_air.py` (from `scripts/`: `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_air.py`).

| Maker                               | Makes                                                                                                                      |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `pb_air_water.py`                   | the flood sheets: plain and `river-` (olive-jade), `shrine-` (teal, mint), `deep-` (dark teal, amber torch streaks)        |
| `pb_air_marks.py`                   | ring, wade, wake, splash, lap, surge, rush, wet, mirror, near, reeds, weir                                                 |
| `pb_air_floor.py`, `pb_air_life.py` | lake floor and its light, shoal fish                                                                                       |
| `pb_air_glow.py`                    | caustics, glints, shafts, halos, pools, dapples, roof light, smoke, mist, motes                                            |
| `pb_air_fall.py`                    | falls 4, 8, 16, 32 wide (`clear`, `cold`) with lip and foam; drips                                                         |
| `pb_air_life.py`                    | egrets, swallows, kingfisher, bats, calf, boats, leaves, frangipani, fireflies, tassels, leaping fish, wicks, stake, spout |

Rows are screen rows (road at 184). x is the offset from the zone's left wall on the plane's own depth.
Loops take x as the middle and `foot` or `y` as the bottom or top row.

## Data (`G/src/data/backdrops/`)

- `phnom-banan-air-<zone>.js`: `RIVER_AIR` ... `TOWERS_AIR`, each `{ fx, ambient, behind }`. `fx` is collected
  from what plays. `behind` is what moves behind a far layer, by the layer's name.
- Helpers: `-air-kit`, `-behind`, `-light`, `-water` (`fall`, `drip`, `leaper`), `-birds` (`flock`, `visitor`,
  `diver`), `-small` (dragonfly, butterfly, litter, fireflies, bat, burst, boat, caller), `-monkeys`,
  `-river-far`, `-shrine-water`, `-stair-life`.
- `phnom-banan-fx.js`: `PHNOM_BANAN_DROWNED` (lake floor and shoals: river, bridge, deep).
- Test: `G/test/unit/data/phnom-banan-air.test.js`.

## What plays where

- River: the water wheel (`WATER_WHEEL`, x 372, foot 204), creek spring, culvert runnel, buffalo and calf
  wading with a visiting egret, egret flocks, two far boats, a kingfisher that dives from a stake, myna,
  dragonflies, butterflies, leaping fish, frog, rain tree leaves and leaf light.
- Bridge: sampan under the deck, far boats, flocks, skimming swallows, tassels, kingfisher, leaping fish,
  myna, egret, dragonfly.
- Stair: gold shafts and dust, leaf light, spring from a laterite lip, a macaque that eats, leaps to the
  landing and back, two that groom, mynas, butterflies, petals and leaves, far egrets, `FIRST_WISP`.
- Shrine: gold mouth wedge, mint shafts, five rim-to-rim pours, drips, water light on rock, candle flames,
  bat burst, gecko, frog, motes, smoke, swallows on the cliff path.
- Deep: cold shaft, mist and cold beam at the painted fall, drips, torch smoke, two bat bursts, single bats.
- Towers: long amber rays, fireflies, petals, leaves, far flock, `EVENING_RIBBON`.

## For the others

- These animals already move, so dressing should not place a second one there: buffalo and calf at the
  river's start, macaques at x 66, 140 and 264 of the stair, the gecko at x -34 of the shrine, frogs at
  river 24, stair 548 and shrine 754. The wheel needs no dress piece.
- Water looks are set in the specs: `shrine` (shrine and the stair's spring), `deep`.
- Places are tied to the painted layers: the fall's mist (column 283 of `deep-columns`), the niche's flames
  and light (`shrine-niche` at its `shiftX` 566). Move them if those pictures move.

## Weak

- Thin dark dot trails cross the day skies (river, bridge, stair). They stay with the river's air emptied,
  so they come from another part; not traced.
- Checked in still shots, some a few ticks apart; not watched in motion. Ambience levels not listened to.
- Cliff path swallows read small; the towers' rays are faint; the roof light's net can look regular.
