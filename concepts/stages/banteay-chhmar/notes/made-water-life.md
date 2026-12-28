# Water, air and small life: what was made

## Scripts (`concepts/stages/banteay-chhmar/scripts/`)

Run from that folder with `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python <script>`.

| Script                                             | Writes                                                                                                                                                                                            |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bc_water_tools.py`                                | the water's colours by zone (`LOOKS`, `HAZE`) and the noise it is drawn with                                                                                                                      |
| `bc_water.py`                                      | every look's face, far water, lines, depth and shore tints, with `bc_water_light.py` (caustics, glints) and `bc_water_marks.py` (ring, wade, wake, splashes, lap, surge, rush, near, reeds, weir) |
| `bc_water_fish.py`                                 | shoal minnows and the lake floor (`bc_water_floor.py`, `bc_water_stones.py`)                                                                                                                      |
| `bc_water_sunk.py`                                 | `dress/bc-sunk-*`, `bc-weed-*`, `bc-stems-*`, `bc-bubbles-*`                                                                                                                                      |
| `bc_water_falls.py`                                | `fx/bc-arch-a..c-0..3`, the spillway behind three causeway arches                                                                                                                                 |
| `bc_water_pipe.py`                                 | `fx/bc-pipe-0..5`, the baray's bamboo pipe and overflowing jar (34 x 30, ground on the last row)                                                                                                  |
| `bc_life_birds.py` (`bc_wings.py`, `bc_stands.py`) | egrets near 34, mid 26, far 18 (8 beats and a glide), standing and stalking, swallows, doves, dusk birds, owl, roosting rail 52 x 26                                                              |
| `bc_life_small.py`                                 | dragonflies, butterflies, moths, fireflies (added light), leaves, straw, frog leap, fish leap, monitor lizard 43 x 15                                                                             |
| `bc_life_air.py`                                   | smoke, stone dust, sparks, drips, heat rows, `bc-none`                                                                                                                                            |
| `bc_life_dog.py`                                   | the village dog whose head comes up, 26 x 16                                                                                                                                                      |

`bc-sparks-*` is drawn but not set anywhere: there is no fire of the dressing yet to throw it off.

## Data and code

- `data/backdrops/banteay-chhmar-air-<zone>.js`: each zone's `ambient`; `behind` (by layer name, becomes the layer's `airBehind`) in
  baray and causeway; `afterBoss` in the sanctuary.
- `-air-make.js` (flights, loops, `picturesOf`, which fills the backdrop's `fx`), `-air-life.js` (creatures), `-air-village.js`
  (ducks, dog, hens, straw).
- `-drowned.js` (what lies under the water), `-dress-water.js` (its pieces).
- `render/scene/ambient/bc-*.js`: five kinds of our own: `bcFlight`, `bcPerch` (stalks, flees a hero who comes within `near`, back
  on a new run), `bcFlutter` (`gone` fades as the camera goes), `bcFireflies`, `bcFall` (`lies: 0` never lands).
- Tests: `test/unit/render/ambient/bc-life.test.js`, `test/unit/data/banteay-chhmar-air.test.js`.

## Ambience and sound levels (suggested; the specs' `ambience` is as the lead left it)

| Zone      | `ambience` to set                                                    | What should be heard                                 |
| --------- | -------------------------------------------------------------------- | ---------------------------------------------------- |
| Baray     | `water`: 0.05, up to 0.2 at offset 468 (the pipe)                    | mynas, doves, hens, far village, frogs at the pools  |
| Causeway  | `water`: 0.35, 0.8 over offsets 390 to 660 (the falls), 0.4 past 900 | falls, egret wings, swallows                         |
| Moat      | `water`: 0.45                                                        | oar water, egrets going home, a fish leaping         |
| Gallery   | `water`: 0.05, 0.2 about offset 790 (the pool)                       | drips under the roof, swallows, wind on the wall top |
| Yard      | `water`: 0.1, 0.45 about offset 690 (the wheel)                      | wheel, drips, cooks' fire, birds roosting            |
| Heart     | `water`: 0.15, `cave`: 0.2 in the two hollows                        | frogs, drips, one owl, no day birds                  |
| Sanctuary | none while the sun is gone                                           | after the boss: egrets and swallows come back        |

No new sound files or cues were made.

## Weak or waiting

- Every zone's `-dress.js` was still empty when the animals were placed: check them against the dressing's own hens, dog, ducks, egrets
  and frogs, and take out the doubles from the air files.
- The yard's poured water is in the dressing's `ya-wheel`; the two drips at offsets 658 and 712 may need to move under it.
- Fireflies are quiet under the heart's teal grade; the moths at the yard's lamps and the dragonflies are very small at true size.
- Perches flee heroes only, not raiders.
- Only the causeway has a lake floor of stones.
- `fx/flood-mirror.png` is the same as Neak Pean's: it is an alpha mask with no colour.
