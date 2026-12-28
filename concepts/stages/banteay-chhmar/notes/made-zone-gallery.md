# The Carved Gallery (zone 3, scene `gallery`), as built

Offsets are px from the zone's left wall, rises are over its 0. The moat stands at -12 and shows in every opening under the plinth.

## What is where

| Offset       | Ground (rise)                | What one sees                                                                                         |
| ------------ | ---------------------------- | ----------------------------------------------------------------------------------------------------- |
| -144 to 16   | 24, 32                       | the water gate: a culvert with reeds under the plinth, a fallen drum, the wall's naval battle         |
| 16 to 64     | 8                            | the drain, ankle deep, running out over the plinth                                                    |
| 64 to 272    | 32; vault top 88             | the army on the march; lamp niches in the plinth; the last two bays of the vault, a vigil in one      |
| 272 to 384   | 40, 48, 64                   | steps of the fallen bay                                                                               |
| 336 to 448   | (picture under 64 and 80)    | the crypt: a shaft of day with dust in it, a lotus bud with a gold sash, candles, the sun over it all |
| 384 to 512   | 80, a roof stone over a nook | the high way on to the stage; the nook (16) under it holds a basket; its step (48) leads out          |
| 512 to 704   | 32; stage top 80             | the raiders' cutting stage: lantern, bench, rollers, rope; the sledge                                 |
| 736 to 832   | 48, then 0; beam at 48       | the sunken bay: the wall's drain still runs on its pier, the crane swings a slab over it, a jar fills |
| 848 to 880   | 24                           | a brazier with its smoke                                                                              |
| 880 to 1104  | 32                           | the many-armed panel in the raiders' frame, lights at its foot and in three openings under it         |
| 1104 to 1312 | 40, 48, 64                   | the drummer's panel, the winch, crates, a lamp post, tea on a bench                                   |
| 1312 to 1536 | 80, a gap of 32 at 1344, 88  | the wall's top over a broken arch: the raiders' yard far below, a face tower, the bitten sun          |

Two ways: over or through the vault (160 to 272), over or under the stage (464 to 640), on the beam or through the water (736 to 848).
Waves at 144, 592 and 1008; covers `heap` 192, `sledge` 648, `duskCrates` 1232. Birds fly behind the wall (`behind` in the air file):
nothing crosses a carving.

## New names

- Decks `bcGalleryVault112` (walk 8), `bcGalleryStage128` (walk 27).
- Covers `hide-heap` (`heap`), `hide-crates-dusk` (`duskCrates`).
- Planes `gallery-carved` (was `gallery-wall`) and `gallery-yard` (was `gallery-court`). The old two are what the new are cut from: they are kept in `../layers/`, out of the game. A new cut of them (`bc_layers_*`) lands in the game folder: move it there.
- Dressing `zg-*`: `heap-drum`, `heap-little`, `heap-tall`, `heap-right`, `roots`, `roots-slim`, `fern`, `fern-low`, `spout`, `crane`, `frame`, `winch`,
  `coals`, `lantern`, `lamp-post`, `oil-lamp`, `vigil-wide`, `vigil`, `vigil-few`, `lotus-bowl`, `marigold-pot`, `bench`, `mallet`, `rope`, `rollers`, `jar`,
  `tea`.

All pictures come from `scripts/bc_zone_gallery.py`, which takes its parts from the `bc_zone_gallery_*.py` beside it. A light under the plinth
stands on a sill of the wall's picture at row 184: its height in the dress list is minus the ground's rise over it.

## What is weak

- The stone soldiers are the wall's own grey, so one standing before the relief is found by his outline and his movement only.
- The breakables' sheet (`bc-breakables.png`, shared) is bright: the basket in the nook and the jar in the bay call a little louder than they should.
- The opening under the raiders' stage (544 to 688) is plain walling and water, meant as the calm place; a boat moored there would tell more.
- The roots end square at the plinth's foot.
