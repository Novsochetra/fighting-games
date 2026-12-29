# Made: dressing of the river, bridge, stair and cliff path

Choose pieces from the labelled catalogue (3x, on each zone's colour):
`/private/tmp/claude-501/s/421406288540/scratchpad/work/dressing/catalogue.png`. That folder is a
scratch one; draw it again with the command below.

## Files

- Pictures: `assets/backdrops/phnom-banan/dress/` (216 entries), `decks/` (10 of them are ours).
- Tables: `src/data/backdrops/phnom-banan-dress-{river,bridge,stair}.js`, written by the script, never
  by hand. The cliff path's pieces are in the stair table (keys are mission-wide). `hide-*` and `myna`
  stay listed in `-dress-covers.js`; only their pictures are ours.
- Road props: `assets/sprites/lake/pb-{breakables,fence,planks}.png`, `src/data/phnom-banan-sprites.js`.
- Test: `test/unit/data/phnom-banan-dress-day.test.js`.
- Scripts: `scripts/pb_dress_day*.py`. From that folder:
  `PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/flux3-env/bin/python pb_dress_day.py catalogue.png`
  (about ten minutes on a busy Mac; a picture not yet in `~/.cache/phnom-banan-pixels` takes longer).

## For the scene builders

`sink` and `behind` are already in the tables, so a placement is `[offset, name]`.

- River: `rain-tree` 254x117 is the toll camp's great tree. `toll-gate` with `toll-bar-0..3` (still
  frames, down to up). `wheel-channel`, `wheel-post` (stands still in front of the turning wheel),
  `wheel-posts`, `wheel-spout` (4 frames). `stilt-house`, `boat-on-logs`, `bamboo-cart`, `fish-rack`,
  `fish-stall`, `spirit-house`, three bamboo pieces, three palm pieces, buffalo, egrets, kingfisher.
- Bridge: `fisher-house` 207x63 and `fisher-leanto` 129x63 stand on the stage deck (`'top'`); the lamp
  is in `lit`. `sampan`, `sand-barge`, `dinghy`, `rail-bamboo-32/64/96`, poles, fish strings, lanterns.
- Stair, naga: `naga-rail-32/64/128` on the level, `naga-rise-64/80/128` up the steps of 8 (16 px
  blocks, one step each), `naga-foot-rise-64` at the bottom of a flight. All are anchored `left`: give
  the offset of the first step's left edge and the lengths join without a seam. `naga-hood`,
  `naga-hood-great` stand alone.
- Stair, landmarks: `gallery-arch` 235x127 (walk through it), `gallery-arch-narrow`, `gallery-stump`,
  `frangipani-old`/`-great`/`frangipani`/`-young`/`-bare`, `sala`, `juice-stall`, `raider-tent`,
  `palisade`, `bar-gate` and `bar-gate-broken`, `rockfall`, `fallen-roof`, macaques (`monkey-*`).
- Cliff path: `cave-mouth` 133x136 (4 frames, lamp spots in `lit`), `cliff-end-jars`, `cliff-end-pot`,
  `cliff-planks-hanging` (these three have large sinks: place them at a deck's end), `rope-rail-*`,
  `cliff-brace`.
- The two `'tile'` roofs of the stair can take `art: 'pbGalleryRoof80'` and `art: 'pbPavilion128'` on
  their platforms. Not set: the specs are the scene builders'. The pavilion's right pillar is 16 px
  shorter, for ground 16 higher under that end.

## How the art was made

- The lead's ordered pictures give the fishers' house, the gallery gate (and both stair roofs), the
  rain tree, the frangipani, the front plants, the wheel's channel and post, and the macaques. The
  older paintings give the rest; frames of water, flame, creepers and most small life are drawn or
  moved in the scripts.
- Each piece keeps to 16 colours; the test refuses plum and emerald.

## Still weak

- The older trees (bamboo, palm stands, `tall-tree`, `crag-tree`) are greyer and softer than the
  ordered rain tree and frangipani beside them.
- Small life (frog, crab, dragonfly, butterflies, fish leap) reads as a few pixels.
- The macaques are pale and small (about 20 px).
- `rope-rail`, `wheel-posts` and the hanging `creepers`/`roots` are plain.
- The dressing has been seen in the game only through the covers, decks and road props; the zones'
  dress lists were still being filled, so the placed pieces want a look in place.
