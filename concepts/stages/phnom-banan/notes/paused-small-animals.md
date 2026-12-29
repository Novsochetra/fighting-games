# Small animals: paused by the user, 2026-12-28

Nothing is staged or committed. The game is whole: every picture its data names is on disk.

## Done

- The letter-drawn animals are gone from the air and the dress. Egrets, kingfishers, mynas, swallows, dragonflies,
  butterflies, fish, frogs, cricket, tokay, bats, buffalo, macaques, falling leaves and flowers and the two far boats are cut
  out of paintings and went through Pixelize.
- `scripts/pb_life.py` makes them all. `pb_life_cut.py` cuts, `pb_life_day.py` and `pb_life_caves.py` say which pose is what.
- Frame counts changed in the data. The frogs hop between two spots (`phnom-banan-air-frog.js`). The cave bats hang from a
  cover's edge (`sink` in `26-phnom-banan-tells.js`). `phnom-banan-air-monkeys.js` was used by nothing and is removed.
- Tests on 2026-12-28: `test/unit/data` and `test/unit/render` pass; eslint and prettier are clean on the changed files. The
  whole `npm run check`, the sim and the regression tests were not run.

## Left

1. `pb_life.py` is ahead of the art in the game: the tokay on a sheet of its own (8 colours) and `GRAIN` 0.3, not 0.15. That run
   was stopped and never looked at. Run it into a folder first (`pb_life.py <folder>`), look at 6x, then run it bare.
2. Weak at 6x: the tokay (broken outline), the cricket (thin legs lost), the dragonfly (small and pale; 20 to about 18).
   About one pixel in ten still stands alone (10.7 to 13.6% by sheet).
3. Not seen in the game yet: the shrine roost while it hangs (171, 41), a macaque's leap, a frog in the air, the burst off a cover.
4. Still drawn by code: `zs-spires-22/34`, `zs-foot`, `zs-root-a/b`, `rb-stones-a/b/c`, `rb-weed`, `rb-rocks-a/b`, `rb-chute`,
   `river-stake` (wood), and the sleeping bats of the hoist ride (`pb_rides_roost.py`). Paintings for most: `chatgpt/columns.png`
   and `pb-tile-bank-dress`. `dp-sleepers` is painted, only its eyes are lit by code.
5. Do not run the old scripts: they draw letters over the new art. `pb_air_life`, `pb_dress_day_life`, `pb_dress_cave_life`,
   `pb_zone_shrine_life`, `pb_zone_river_air` (dragonfly), `pb_zone_stair_monkeys`, `pb_zone_river_banks` (buffalo), and
   `pb_life_{egret,kingfisher,myna,monkey,bats,water,cave,tools}`. Retire them and correct `made-life.md`.
6. No test yet holds a standing bird's `half` to its picture's height, or the frog's hop.

## Pictures to order from ChatGPT

Flat side view, facing right, plain magenta ground, poses in a row, one animal at one size:

- egret: stands, looks down, steps, and four wing beats (up, half, level, down)
- kingfisher: sits, dives with wings shut, four wing beats, nothing in its bill
- macaque: holds a banana, bites, chews
- tokay on a wall: still, head turned, throat swollen; cricket: sits, feelers moved, leaps
- dragonfly and butterfly: wings up, half, down
