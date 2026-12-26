# Scenery layers: the Four Pools, the Conduit, the Island

## Files

- `src/data/backdrops/neak-pean-scene-{pools,conduit,island}.js`: `POOLS_SCENE`, `CONDUIT_SCENE`,
  `ISLAND_SCENE` (plate, layers, fronts, grade; the air is merged in from `neak-pean-air*.js`).
- `scripts/np_layers_temple.py [pools|conduit|isle]` cuts the pictures into
  `assets/backdrops/neak-pean/`; its parts are `np_layers_temple_*.py`.
- `test/unit/data/neak-pean-scenes-temple.test.js`.

## Pictures (all 216 tall; name (parallax, width))

- Pools: `pools-sky` plate (504), `pools-far` (.15, 600), `pools-mid` (.3, 744, trunks and crowns),
  `pools-bank` (.35, 800), `pools-shrine` (.6, 900, sanctuary at column 480, horse at 550),
  `pools-back` (1, 1152, pools' far sides), `pools-stand` (1, 1344, starts 96 before the zone),
  `pools-canopy` (1.15, 1400), `pools-front` (1.25, 1400).
- Conduit: `conduit-deep` plate (504), `conduit-arches` (.35, 664), `conduit-wall` (.6, 864),
  `conduit-openings`, `conduit-near`, `conduit-beams` (1, 1152), `conduit-front` (1.2, 1320).
- Island: `island-sky` plate (504), `island-clouds` (.05, 512, drifts), `island-far` (.12, 506),
  `island-temple` (1, 416, starts 16 before the zone), `island-front` (1.15, 400).

## Tied to the maps: change these when a map changes

- `POOLS` in `np_layers_temple_pools_near.py`: the columns and top rows of the pools and hollows.
- Feet in `pools_stand` and in `near` (`np_layers_temple_conduit.py`): the floor rows.
- `OPENINGS` in `np_layers_temple_conduit_light.py`: inside the roof's gaps.
- `island_temple`: the sanctuary ends at screen column 268, before the gate pavilion.

## Weak

- The island's sanctuary and pavilion are placed round the stand-in gate (`neakPeanDoor` is Banteay
  Srei's picture): look again when its own picture comes.
- The hollow under the island's first arch shows as a flat dark rectangle: the tile kit's back wall
  in its hollow shade, not a backdrop.
- The Conduit's bays repeat every 75 px, so two screens of it can look alike.
- The Pools' crowns sit mostly behind the HUD, so the roof of leaves reads lighter than the mock's.
- The far shore on the island reads as low grey hills more than haze.
