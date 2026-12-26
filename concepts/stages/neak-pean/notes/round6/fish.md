# The small fish of every zone (from the Pools' artist)

Painted: `chatgpt/rework/o-fish-small.png`, three kinds in four pictures each (straight, tail toward us, tail away, turning round), cut in by
`np_water_fish.py`. Every zone wears them now, under names that were there before; nobody has to change a line:

- `fx/shoal-fish-0..7`: the shoals of the clear water (`drowned.shoals`): barbs of 14 and of 11, 18 px from fish to fish in one bent
  line (`render/scene/clear-water/shoals.js`), turning together.
- `fx/air-fry-0..3`: the small one that swims alone (`fish('fry', ...)` of the Edge, the Conduit and the Island).
- `fx/fry-barb-0..3`: silver barbs of 18 for a second, slower shoal in a full pool: `shoal([222, 306], 158, { count: 3, ticks: 520 })` in a scene's
  `movers('road', ...)`, from `./neak-pean-air-life.js`. Columns at least 60 apart; `bend` px the line bows up on the way over and down on the way
  back; `start` its beat. Only the first full pool has one.
