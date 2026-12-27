# Krut's sprites

His body and his wings are cut from two Krea paintings, `pk-boss-b` and `pk-boss-fly-b` (`picks.md`), and set together pose by
pose. `scripts/pk_krut.py` makes the sheet, the previews and the table, `pk_krut_pack.py` the packed sheet and the atlas, with
`pk_krut_pixels.py`, `_parts.py`, `_wing.py`, `_rig.py`, `_poses.py` and what they load under them. A pose is a line of numbers in
`pk_krut_poses.py`: change it, run the two again (about two minutes). **No script changes a finished frame of his.**

Look at `sheets/krut-contact.png` and `sheets/krut-<strip>.gif`; `sheets/krut-fx.png` (`pk_krut_fx.py`) has what flies off him.

## Files

| File                                     | What                                                       |
| ---------------------------------------- | ---------------------------------------------------------- |
| `assets/sprites/enemies/krut.png`        | the grid, 14 rows of cells of 364 x 296, indexed           |
| `assets/sprites/enemies/packed/krut.png` | what the game loads: 1687 x 1811, 335 KB, 11.7 MB unpacked |
| `src/data/enemies/atlas/krut.js`         | where each frame lies in it                                |
| `src/data/enemies/preah-khan-sheets.js`  | his strips, the size of a cell, where his feet are in it   |

## Size

One pixel of the sheet is one pixel of the canvas (`1.5 / (2 x 1.5)` = half a world pixel), as the
Naga Raja and the tiger are drawn, so nothing is resampled on screen. He stands 82 w tall with his
crown and spans up to 175 w on the ground (`land`), 163 w in the hover. At their own size the Krea
pictures would have made him 62 w and 107 w. The body's parts are therefore drawn again at four
pixels for the painting's three (each new pixel one of the painting's colours, by majority, never
mixed), with the crown, collar, eye, palms and shoulder redone by hand; the wings are drawn feather
by feather at the final size. In his
last pose his palms reach the cornice, as those of the guardians of the painted wall do. As stone he is a picture of its own,
`sprites/fx/krutStonePainted` (74 x 87), out of the painted sheet `court-parts` (`pk_court_painted_krut.py`): he closes the hole
in the wall whole.

## Strips

| Strip    | Row | Frames | Ticks a frame | What                                                                                                        |
| -------- | --- | ------ | ------------- | ----------------------------------------------------------------------------------------------------------- |
| `idle`   | 0   | 8      | 5             | the hover, 8 frames a beat; also the engine's `idle`                                                        |
| `walk`   | 1   | 8      | 7             | wings folded; one frame of ground is 12 sheet px = 6 w, so 0.86 w a tick at 7 ticks                         |
| `attack` | 2   | 6      | 5             | feather throw and close wing blow; 0-2 draw back, **3 = the strike** (feathers leave), 4-5 through and back |
| `hurt`   | 3   | 3      | 5             | flinch in the air; reads on the ground too                                                                  |
| `ko`     | 4   | 5      | 9             | thrown back, sinks, a knee down, a hand on the other; 3-4 breathe, hold 4                                   |
| `windup` | 5   | 3      | 8             | rears back, wings high; hold 2                                                                              |
| `gale`   | 6   | 4      | 4             | loops: high, level, slammed down, up                                                                        |
| `swoop`  | 7   | 4      | 5             | 0 tips over, **1-2 loop for the pass**, talons first, 3 pulls out                                           |
| `rise`   | 8   | 3      | 6             | 0 gathers on the ground, 1 wings snap down, 2 gone up; hold 2                                               |
| `stoop`  | 9   | 3      | 4             | 0 the top of it, **1-2 loop** while he drops, feet first                                                    |
| `land`   | 10  | 4      | 11            | 0 the blow, **1-3 loop** (play 1 2 3 2): his long open moment                                               |
| `perch`  | 11  | 4      | 13            | wings folded, both feet on a stone 34 px wide, claws over its edge, breathing (loops)                       |
| `bow`    | 12  | 3      | 12            | fist to his chest, bows; hold 2                                                                             |
| `ascend` | 13  | 4      | 12            | a foot up on the ledge, up, arms rise, the cornice on his palms; hold 3                                     |

The knock-out strip never lies him down: he kneels.

## Where things are

World pixels from the point on the ground under him: right of it (the way he faces), then up. The
airborne strips keep his talons 0 to 6.5 w over that point, so his height in the air is the
fighter's own. "Feet" is how high the lowest talon is. The hurt box is a proposal: head, trunk and legs, never the
wings or the crown's point; for the pass it is long and low.

| Frame      | Feet | Eye        | Beak       | Chest      | Near hand   | Far hand   | Painted box (left, bottom, right, top) | Hurt box (left, bottom, right, top) |
| ---------- | ---- | ---------- | ---------- | ---------- | ----------- | ---------- | -------------------------------------- | ----------------------------------- |
| `idle` 0   | -0.5 | 0.5, 74    | 8, 71.5    | -0.5, 55   | -18, 35.5   | 18, 36.5   | -53, -0.5, 51, 133                     | -14, 0, 12, 82                      |
| `idle` 1   | -0.5 | 0.5, 73.5  | 8, 71      | -0.5, 54.5 | -19, 35     | 19, 36     | -63.5, -0.5, 57, 127.5                 | -14, 0, 12, 82                      |
| `idle` 2   | 1    | 0.5, 75    | 8, 72.5    | -0.5, 56   | -19.5, 37   | 19, 38     | -79.5, 1, 71.5, 107                    | -14, 1, 12, 82                      |
| `idle` 3   | 2    | 0.5, 76.5  | 8, 74      | -0.5, 57.5 | -18, 38     | 18, 39     | -83.5, 2, 79.5, 91                     | -14, 2, 12, 84                      |
| `idle` 4   | 3    | 0.5, 77.5  | 8, 75      | -0.5, 58.5 | -16.5, 38.5 | 16.5, 39.5 | -70, 3, 69, 92                         | -14, 3, 12, 86                      |
| `idle` 5   | 3    | 0.5, 77.5  | 8, 75      | -0.5, 58.5 | -16, 38.5   | 16, 39     | -59.5, 3, 57.5, 92                     | -14, 3, 12, 86                      |
| `idle` 6   | 2    | 0.5, 76.5  | 8, 74      | -0.5, 57.5 | -16, 37.5   | 16, 38     | -67, 2, 62, 91                         | -14, 2, 12, 84                      |
| `idle` 7   | 0.5  | 0.5, 75    | 8, 72.5    | -0.5, 56   | -16.5, 36   | 16.5, 37   | -67, 0.5, 65.5, 108                    | -14, 0, 12, 82                      |
| `walk` 0   | 0    | 0.5, 66    | 8, 63.5    | -0.5, 46.5 | -18.5, 29   | 23, 30.5   | -46, 0, 29, 80.5                       | -14, 0, 12, 74                      |
| `walk` 1   | 0    | 0.5, 65.5  | 8, 63      | -0.5, 47   | -17, 29     | 21, 30     | -42.5, 0, 25, 80                       | -14, 0, 12, 74                      |
| `walk` 2   | 0    | 0.5, 66    | 8, 63.5    | -0.5, 47.5 | -14, 28.5   | 16.5, 28.5 | -43, 0, 24, 80.5                       | -14, 0, 12, 74                      |
| `walk` 3   | 0    | 0.5, 66.5  | 8, 64      | -0.5, 47   | -8, 28.5    | 12, 27     | -47, 0, 26, 81                         | -14, 0, 12, 74                      |
| `walk` 4   | 0    | 0.5, 66    | 8, 63.5    | -0.5, 46.5 | -5.5, 28.5  | 9.5, 26.5  | -47, 0, 25.5, 80.5                     | -14, 0, 12, 74                      |
| `walk` 5   | 0    | 0.5, 65.5  | 8, 63      | -0.5, 47   | -8, 28.5    | 12, 27     | -43, 0, 22.5, 80                       | -14, 0, 12, 74                      |
| `walk` 6   | 0    | 0.5, 66    | 8, 63.5    | -0.5, 47.5 | -14, 28.5   | 16.5, 28.5 | -43, 0, 24, 80.5                       | -14, 0, 12, 74                      |
| `walk` 7   | 0.5  | 0.5, 66.5  | 8, 64      | -0.5, 47   | -17, 29     | 21, 30     | -46.5, 0.5, 28.5, 81                   | -14, 0, 12, 74                      |
| `attack` 0 | 1    | -1.5, 75.5 | 6, 73      | -2, 56.5   | -15.5, 37.5 | 27.5, 49   | -65.5, 1, 73, 126                      | -15, 1, 11, 84                      |
| `attack` 1 | 1.5  | -6.5, 76   | 1.5, 74    | -5, 57.5   | -24.5, 41   | 27.5, 66   | -84.5, 1.5, 72.5, 102                  | -18, 2, 8, 84                       |
| `attack` 2 | 3    | -2, 77.5   | 5.5, 75    | -2, 58.5   | -6.5, 45    | 30.5, 56   | -66.5, 3, 63, 130.5                    | -15, 3, 11, 86                      |
| `attack` 3 | 6    | 6, 78      | 13.5, 75   | 3, 59      | 17.5, 63    | 38.5, 66   | -29, 6, 76.5, 92.5                     | -10, 6, 16, 86                      |
| `attack` 4 | 5    | 7.5, 77.5  | 14.5, 74.5 | 4, 58.5    | 16.5, 55.5  | 39, 57     | -28.5, 5, 68.5, 92                     | -9, 5, 17, 86                       |
| `attack` 5 | 2    | 2.5, 76    | 10, 73.5   | 1, 57      | -4, 39      | 18, 37.5   | -65, 2, 64.5, 109                      | -12, 2, 14, 84                      |
| `hurt` 0   | 0    | -7.5, 75   | 0.5, 74.5  | -4, 56     | -25, 36.5   | 28, 54     | -66, 0, 51, 130.5                      | -17, 0, 9, 82                       |
| `hurt` 1   | 0    | -9.5, 74.5 | -1.5, 73.5 | -6.5, 56   | -26.5, 36.5 | 27, 62     | -85, 0, 63.5, 88.5                     | -20, 0, 6, 82                       |
| `hurt` 2   | 0    | -4, 75.5   | 3.5, 73    | -3.5, 56.5 | -19.5, 36.5 | 23, 44.5   | -83.5, 0, 71, 101.5                    | -16, 0, 10, 84                      |
| `ko` 0     | 0    | -7.5, 65   | 0.5, 64    | -4.5, 46   | -25.5, 26.5 | 29, 49     | -68.5, 0, 52, 117.5                    | -18, 0, 8, 73                       |
| `ko` 1     | 0    | 3.5, 61    | 10.5, 57.5 | 0.5, 42.5  | -10, 25.5   | 26.5, 27.5 | -81.5, 0, 80.5, 75.5                   | -12, 0, 14, 69                      |
| `ko` 2     | 0    | 9, 54.5    | 16, 50.5   | 2.5, 36.5  | -3, 21.5    | 20.5, 14.5 | -71, 0, 79.5, 69.5                     | -12, 0, 18, 62                      |
| `ko` 3     | 0    | 12, 52.5   | 18, 47.5   | 3, 36      | -7.5, 21    | 20.5, 12.5 | -79, 0, 90.5, 67                       | -11, 0, 19, 60                      |
| `ko` 4     | 0    | 12, 53     | 18, 48     | 3, 36.5    | -7.5, 21.5  | 20.5, 13   | -79.5, 0, 91, 67.5                     | -11, 0, 19, 61                      |
| `windup` 0 | 0    | -0.5, 73.5 | 7, 71      | -1, 54.5   | -18.5, 35   | 15.5, 36   | -73.5, 0, 67, 108.5                    | -14, 0, 12, 82                      |
| `windup` 1 | 0.5  | -4, 75     | 3.5, 73.5  | -3, 56.5   | -21, 37.5   | 14.5, 40   | -60.5, 0.5, 48.5, 137.5                | -16, 0, 10, 83                      |
| `windup` 2 | 2    | -6.5, 76.5 | 1.5, 75    | -4.5, 57.5 | -22, 39.5   | 14, 43.5   | -57.5, 2, 41.5, 144.5                  | -18, 2, 8, 84                       |
| `gale` 0   | 0    | -3, 75     | 4.5, 72.5  | -3, 56.5   | -10.5, 38.5 | 23.5, 48.5 | -60.5, 0, 48.5, 139.5                  | -16, 0, 10, 82                      |
| `gale` 1   | 3    | 0.5, 77    | 8, 74.5    | -0.5, 58   | 6, 49.5     | 32, 55.5   | -86, 3, 81.5, 92                       | -14, 3, 12, 84                      |
| `gale` 2   | 5.5  | 5, 78.5    | 12.5, 75.5 | 2.5, 59.5  | 14, 58.5    | 37, 58.5   | -67.5, 5.5, 71, 93                     | -10, 6, 16, 86                      |
| `gale` 3   | 4    | 1.5, 77.5  | 9, 75      | 0, 58.5    | 6, 49.5     | 32, 54.5   | -68.5, 4, 66, 92                       | -13, 4, 13, 86                      |
| `swoop` 0  | 1    | 8, 67.5    | 15.5, 64.5 | 3.5, 49    | -18.5, 39.5 | 30, 31     | -55.5, 1, 54, 126                      | -22, 1, 24, 76                      |
| `swoop` 1  | 5    | 15.5, 55.5 | 22.5, 52   | 5, 40      | -21, 42.5   | 40.5, 35.5 | -60, 5, 44.5, 126                      | -20, 5, 28, 64                      |
| `swoop` 2  | 5.5  | 16, 56     | 23, 52.5   | 5, 40.5    | -21, 44.5   | 40.5, 36   | -67, 5.5, 44.5, 123.5                  | -20, 6, 28, 64                      |
| `swoop` 3  | 6.5  | 11.5, 63   | 18.5, 60   | 5, 44.5    | -15.5, 36   | 33.5, 26.5 | -72, 6.5, 82.5, 87                     | -20, 6, 28, 70                      |
| `rise` 0   | 0    | 3, 63.5    | 10.5, 60.5 | 0.5, 44.5  | -17.5, 28.5 | 19.5, 25.5 | -50.5, 0, 51, 124                      | -12, 0, 14, 72                      |
| `rise` 1   | 2    | 0, 75.5    | 7.5, 73.5  | -0.5, 56.5 | -16, 36.5   | 16.5, 37.5 | -87.5, 2, 83, 90                       | -14, 2, 12, 84                      |
| `rise` 2   | 6    | -1, 78.5   | 6.5, 76.5  | -1, 59.5   | -14.5, 38.5 | 16.5, 41   | -57.5, 6, 52, 93                       | -14, 6, 12, 86                      |
| `stoop` 0  | 1    | 2.5, 75.5  | 9.5, 72.5  | 0, 56.5    | -11, 40.5   | 20, 40     | -53, 1, 50.5, 136.5                    | -13, 1, 13, 83                      |
| `stoop` 1  | 0.5  | 1.5, 73.5  | 9, 70.5    | -0.5, 55   | -20.5, 37.5 | 25, 40     | -39.5, 0.5, 35, 143                    | -14, 0, 12, 82                      |
| `stoop` 2  | 0    | 1.5, 73.5  | 9, 70.5    | -0.5, 55   | -21, 38     | 25.5, 40.5 | -41.5, 0, 37, 141.5                    | -14, 0, 12, 82                      |
| `land` 0   | 0    | 7.5, 55    | 14.5, 51.5 | 2, 36.5    | -8.5, 21    | 19.5, 15   | -83.5, 0, 91, 69.5                     | -12, 0, 18, 63                      |
| `land` 1   | 0    | 6, 55.5    | 13.5, 52.5 | 1.5, 37    | -9, 20.5    | 19, 15.5   | -83, 0, 88, 70.5                       | -12, 0, 18, 64                      |
| `land` 2   | 0    | 6, 56      | 13.5, 53   | 1.5, 37.5  | -9, 21      | 19, 16     | -84, 0, 89, 71                         | -12, 0, 18, 64                      |
| `land` 3   | 0    | 6, 56.5    | 13.5, 53.5 | 1.5, 38    | -9, 21.5    | 19, 16.5   | -84.5, 0, 89.5, 71.5                   | -12, 0, 18, 64                      |
| `perch` 0  | -0.5 | 0.5, 67    | 8, 64.5    | -0.5, 48   | -14, 29     | 15, 28.5   | -44.5, -0.5, 25.5, 81.5                | -14, 0, 12, 75                      |
| `perch` 1  | -0.5 | 0.5, 67.5  | 8, 65      | -0.5, 48.5 | -14.5, 29.5 | 15.5, 29   | -45, -0.5, 26.5, 82                    | -14, 0, 12, 76                      |
| `perch` 2  | -0.5 | 0.5, 68    | 8, 65.5    | -0.5, 49   | -15, 30     | 16, 29.5   | -45.5, -0.5, 27.5, 82.5                | -14, 0, 12, 76                      |
| `perch` 3  | -0.5 | 0.5, 67.5  | 8, 65      | -0.5, 48.5 | -14.5, 29.5 | 15.5, 29   | -45, -0.5, 26.5, 82                    | -14, 0, 12, 76                      |
| `bow` 0    | 0    | 3, 67      | 10.5, 63.5 | 0.5, 48    | 2.5, 48     | 13, 27     | -42.5, 0, 27, 81.5                     | -12, 0, 14, 75                      |
| `bow` 1    | 0    | 7.5, 66    | 14.5, 61.5 | 1.5, 48    | 4, 51       | 6.5, 25.5  | -42, 0, 32.5, 80.5                     | -12, 0, 14, 74                      |
| `bow` 2    | 0    | 10, 65     | 16.5, 60   | 2.5, 47.5  | 4.5, 52.5   | 2, 26      | -42.5, 0, 35.5, 81                     | -10, 0, 16, 72                      |
| `ascend` 0 | 0.5  | 2, 67      | 9.5, 64.5  | 0.5, 48    | -6, 31.5    | 9.5, 27    | -42.5, 0.5, 27, 81.5                   | -12, 0, 14, 75                      |
| `ascend` 1 | 0    | 1, 67      | 8.5, 64.5  | 0, 48      | -33.5, 41.5 | 24.5, 32.5 | -50, 0, 27.5, 81.5                     | -13, 0, 13, 75                      |
| `ascend` 2 | 0    | 0.5, 66.5  | 8, 64      | -0.5, 47.5 | -31.5, 67   | 24.5, 67.5 | -69.5, 0, 65, 81                       | -14, 0, 12, 74                      |
| `ascend` 3 | 0    | 0.5, 67    | 8, 64.5    | -0.5, 48   | -21.5, 75   | 16, 73.5   | -49, 0, 44.5, 85                       | -14, 0, 12, 75                      |

## Feathers, shadows and light

His feathers are PixelLab's (`pixellab/orders.md`), packed by `pk_pixellab_feather.py` and `pk_pixellab_plumes.py`.

`assets/sprites/fx/`, two pixels to a world pixel, strips for `FX_SPRITES`:

```js
  krutFeather: { frameWidth: 88, frameHeight: 88, frames: 13, ticks: 1, anchorX: 44, anchorY: 44 },
  krutFeatherStuck: { frameWidth: 56, frameHeight: 76, frames: 5, ticks: 4, anchorX: 28, anchorY: 75 },
  krutPlumes: { frameWidth: 112, frameHeight: 76, frames: 32, ticks: 2, anchorX: 56, anchorY: 73 }, // krutPlumesB the same
  krutKeepsake: { frameWidth: 72, frameHeight: 52, frames: 20, ticks: 6, anchorX: 36, anchorY: 42 },
```

| Strip              | What                                                                              |
| ------------------ | --------------------------------------------------------------------------------- |
| `krutFeather`      | in the air, tip first, a frame each 15 degrees: 0 dives, 6 level, 12 climbs       |
| `krutFeatherStuck` | quill in the paving: 0-3 quivering, 4 still; 33 w tall                            |
| `krutPlumes`, `-B` | the three, or two, it comes apart into: rock down, lie, are gone from the quill   |
| `krutKeepsake`     | the one left at the end: 0-15 one swing, 16 lies, 17-19 the sun runs over its tip |

The rest are in the same folder at one pixel to a world pixel, drawn at twice the size (`src/data/fx-sprites-krut.js`,
`fx-sprites-krut-wind.js`). They are loose tongues of the painted storm and of the painted wisps of sand, moved by whole pixels:

| Picture                                                 | Strip                                       | What                                                                                                                                          | Script                          |
| ------------------------------------------------------- | ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| `krutShadowSmall`, `-Close`, `-Middle`, `-Large`        | 18 x 5, 37 x 7, 59 x 8, 89 x 9              | his shadow on the floor, the painted flat shadow; `render/fx/krut-shadow.js` lays it and the grains that roll out from under him as he stoops | `pk_krut_painted_wind.py`       |
| `krutPassStreak`, `krutFallStreak`                      | 3 of 150 x 20, 3 of 104 x 92                | sand torn from the edges of his wings in the pass and the stoop                                                                               | `pk_krut_painted_wind.py`       |
| `krutDustBow`, `-BowThin`, `krutDustStroke`             | 6 of 152 x 72, 6 of 100 x 56, 6 of 112 x 68 | the beat of both wings, and the blow of one                                                                                                   | `pk_court_painted_gale.py`      |
| `krutDustRing`, `krutDustCrest`, `-Left`                | 13 of 244 x 58, 6 of 48 x 20                | the landing: dust that rolls out both ways, and its front                                                                                     | `pk_court_painted_gale.py`      |
| `krutDustWake`, `-B`, `krutDustGust`, each with `-Left` | 9 of 72 x 24, 9 of 124 x 14                 | what his wings lift off the paving in the pass and at each beat                                                                               | `pk_court_painted_gale.py`      |
| `krutDustGrit`, `krutDustGouge`                         | 11 of 128 x 64, 6 of 91 x 8                 | grit off a stone he stands on, and where he strikes the floor                                                                                 | `pk_court_painted_gale.py`      |
| `krutDustDevil`, `krutDustDevilB`                       | 20 of 80 x 128                              | the two dust devils of his gale, PixelLab's                                                                                                   | `pk_pixellab_devil.py`          |
| `krutRainMark`                                          | 8 of 31 x 12                                | where a feather of the rain will stand                                                                                                        | `pk_krut_marks.py`, drawn by it |
| `krutPerchShade`                                        | 25 x 3                                      | the dark under his talons on a stone                                                                                                          | `pk_krut_perch.py`, drawn by it |

In the storm his dark shape is `fx/krut-shade-0` to `-4` and the light of his eyes `fx/krut-glint-*`, both made of frames of his own
sheet (`pk_court_painted_storm_shade.py`). More on what lies where in the fight: `rework/court-screen.md`.
