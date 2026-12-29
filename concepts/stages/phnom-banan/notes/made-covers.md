# Made: the road's hiding places and the raiders' boat, from the ordered pictures

Paths below are from `apps/web/games/steel-and-dust/` unless they start with `concepts/`.

## Files

- `assets/backdrops/phnom-banan/dress/hide-{boat,bamboo,ox-cart,fish-baskets,juice-cart,sack-sledge,
crates,stalagmites,tub-sledge,sacks,guano-cart,cornice,laterite}.png`: same names, anchors and
  `sink` as before, so no list changes. Sizes are as before but boat 80x37 and cornice 56x40.
- `assets/sprites/boats/pb-raiders.png`, 118x46. In `src/data/bridge-boats.js`: `deckLeft` 28,
  `topY` 30. `deckY`, width 80 and seats 26 and 56 are unchanged.
- Test: `test/unit/data/phnom-banan-covers.test.js`.
- Scripts in `concepts/stages/phnom-banan/scripts/`: `pb_covers_tools.py` (new),
  `pb_dress_day_covers.py`, `pb_dress_cave_covers.py`, `pb_raider_boat.py`. Run the day covers and
  the boat directly with `~/flux3-env/bin/python`. The cave covers are saved by `pb_dress_cave.py`
  (it rewrites all cave dressing and `bat-cluster`, `bat-burst`).
- Sources: `chatgpt/covers-day`, `covers-cave`, `raider-boat`, `hill-stones`, `camp-things` (the last
  two copied in now).

## How

Each picture is put on its own pixels at a quarter of its width. It is brought to size by taking out
whole columns and rows of its plain middle and stacking parts again, so nothing is resampled. Only
the ox cart is shrunk (0.58). The boat's canvas load is the bamboo stack's cloth.

The broken boat is not cut: the engine sinks no boat on this road.

## For others

- `hide-deep-{tub-sledge,sacks,guano-cart}` (`pb_zone_deep_things.py`) are recoloured from mine:
  run it again after any change here.
- `hide-tower-cornice` and `hide-tower-laterite` are the towers scene's own
  (`pb_zone_towers_stones.py`). The summit now uses them, so `hide-cornice` and `hide-laterite` are
  drawn but stand nowhere.
- `phnom-banan-dress-cave.test.js` failed at the end on the plum pixel of `pbStubBroken32`, a deck of
  the towers scene, not of this part.
- `pb_dress_day_covers.build()` still draws the old `myna`; if the myna has been redrawn elsewhere,
  a full `pb_dress_day.py` run overwrites it.

## Weak

- The ox cart's wheel and canes are softer than the other covers (shrunk, not cut).
- The canvas load in the boat is smooth and a bit box-like.
- The bow of the raiders' boat is steeper and lower than in the painting, so two boats moored nose
  to nose do not cross; the gap between their cloths is only a few pixels.
- The stalagmites are still cream on a cream cave; a warm outline is all that parts them.
- Tried in the game without a raider mid-gather: the hat's rise behind each cover is checked by the
  test only.
