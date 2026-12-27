# The Lily Moat: the whole zone (offsets -261 to 676, sunset)

The near quay behind the last tower, the raft past the stone serpent, the shadow that goes over it, the landing with the sun in the gate's open
door, the steps up to the court. An offset is a world column less 6300, a camera the offset of the screen's left edge. Everything is cut out of
paintings of ChatGPT (`chatgpt/rework/`): the scene `moat-scene` and the sheet `moat-parts`, the scene `moat-landing-own` and the sheet
`moat-landing-parts-own`, the herons out of `baray-things`, the two more of their poses and what is left of two jars out of `dust-and-egrets-own`. The scripts cut, move, repeat, turn over and grade; none of them makes a stone, a
lotus or a cloud. What the oil cups of the last tower throw on the water is the galleries' `gleam-cups`, which PixelLab made shimmer
(`pk_pixellab_light.py`). Scripts and code still make the light round the cups (`fx/halo-oil`), the leaves on the wind, the water in the drain's mouth and the
drops off its lintel (`court-screen.md`, "Still from a script"). Krut's shadow is the outline of his own frame.

`moat-painting-new-old-fight.png`: the sample screen, camera 85: the painting, the game, the game before the painting, the game in the fight; it is
the screen the owner approved. `moat-landing-painting-new-old-sample.png`: the landing's painting, the game at camera 372, the game
before the painting, and the sample.

## Run it again

```
cd concepts/stages/preah-khan-kampong-svay/scripts
PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_moat_painted.py                     # everything, into the game
MOAT_OUT=<folder> PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_moat_painted.py   # a trial, into <folder> laid out as `assets`
PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_moat_painted_far_quay.py            # one part
```

`_scene.py` says which pixel of the first painting belongs to what, `_own.py` takes stones, posts and leaves out of the two landing pictures,
`_tones.py` holds the ramp of each stuff, `_keep.py` saves. Three parts begin with pictures that other scripts make: `_near_quay` with
`near-quay` (`pk_hall_painted_road.py`) and `_drain` with `drain-*` (`pk_hall_painted_drain.py`), both in `old/moat/`, as the game does not
show them, and `_flooded` with `gallery/evening-court` (`pk_hall_painted_court.py`). Run those first if they change.

## Which piece comes from where

`p` is the parallax, `x` the layer's `shiftX`, `y` its first row on the screen. Columns of a painting are world pixels.

### The sample, and what goes on through the zone

| picture                         | size                | place                                          | from                                                                                                                                      |
| ------------------------------- | ------------------- | ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `moat/evening`                  | 504 x 216           | plate, p 0.03, x -84                           | `moat-scene`: sky, clouds, half sun. Behind serpent, trees and gate each row goes on from the open sky beside them                        |
| `moat/far-bank`                 | 578 x 88            | p 0.25, x -61, y 74                            | `moat-scene`: pillars, trees, wall, gate house. Behind the hood four guardians of the same wall, cut at joints                            |
| `moat/water-mid`, `-near`       | 736 x 14, 1104 x 44 | p 0.45, x -118, y 160; p 0.7, x -184, y 172    | the plain water of `moat-parts`                                                                                                           |
| `moat/sun-path`                 | 84 x 82             | p 0.03, x 261, y 136, rocks                    | `moat-scene`; left of the pillar strokes of its right side, turned over. They end on uneven columns, but for four rows seen in the sample |
| `moat/serpent`, `-glass`        | 232 x 129, 224 x 28 | p 0.7, x 94, y 45 and 174                      | `moat-scene`, along its own outline, and its light on the water                                                                           |
| `moat/lotus-front`, `-bed`      | 100 x 29, 84 x 14   | front p 1.15, x 105, y 200; p 0.7, x 40, y 166 | `moat-parts`                                                                                                                              |
| `moat/stump-painted-0` to `-3`  | 34 x 54             | dress, offset 374                              | `moat-parts`; its likeness is that of the bridge's stones                                                                                 |
| `sprites/boats/rope-raft-swing` | 8 of 116 x 45       | the boat, same frame                           | `moat-parts`                                                                                                                              |
| `lake`, `lake-front`            | 504 x 30, 504 x 20  | the lake's strips, rows 186 and 196            | strokes alone of the plain water of `moat-parts`                                                                                          |

`far-bank` and `water-mid` go on two rows under the next band: at a hard blow the camera draws in, and a line of the sky opens between them.

### The near quay and the last tower

| picture                              | size                     | place                                                     | from                                                                                                                                                                                                                                                  |
| ------------------------------------ | ------------------------ | --------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `moat/near-road`                     | 412 x 57                 | dress of both zones, offset -328, rise -40                | columns 0 to 315 are `near-quay`, to the pixel; from offset -12 on the old quay of `moat-landing-parts-own`: four slabs, eight stones. Under the water its last stones end, and the older ones go over into them, two rows at a time on other columns |
| `moat/near-quay-ripples`             | 13 x 17                  | front, p 1, x 84, y 199                                   | the still tones of `water-near`, row by row, each as far out as it likes, or the sun's way over the lake begins on one upright line there                                                                                                             |
| `sprites/lake/pk-ferry-post-near`    | 33 x 55                  | the near winch, same frame                                | `moat-landing-parts-own`: the post with four turns of rope                                                                                                                                                                                            |
| `moat/drain-dusk`, `-flow-0` to `-5` | 88 x 28                  | dress, offset -104, rise -37                              | `drain-water` and `drain-flow` of the galleries' brown, in the moat's tones                                                                                                                                                                           |
| `moat/flooded-court`, `-ripple`      | 560 x 216, 4 of 560 x 78 | the galleries' scene, p 0.25, x 0, comes in at 668 to 742 | `gallery/evening-court` in the moat's tones, without the way of light on it, as the sun is behind the tower by then                                                                                                                                   |

The galleries' evening is brown, the moat's green. The moat's own evening comes up over the galleries' as the
tower comes in (their cameras 668 to 742), on the spot of the sky that it has past the tower, the flooded court and the water before the stones
with it.

### The omen

| picture                   | size         | place                                              | from                                                                                                                                                                                                                            |
| ------------------------- | ------------ | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `fx/krut-overhead`        | 167 x 89     | `WING_SHADOW`, from row 105, alpha 0.74            | `sprites/enemies/krut.png`, the second frame of its seventh strip: wings spread, crown and claws free of them. Every second pixel of it, in one tone                                                                            |
| `fx/heron-dusk-0` to `-4` | 32 x 26      | the air's `perchedFlock`; the piece `heron` at 596 | the lake's herons (`baray-things`, `pk_baray_painted_egrets.py`) in this evening's light. `-1`, which feeds, is `chatgpt/rework/mended/heron-feeds.png`: five lost pixels of its legs, put back by hand in Pixelize             |
| `fx/heron-dusk-5`, `-6`   | 32 x 26      | the one on the winch's post                        | the egret at rest and the one that cleans its feathers of `dust-and-egrets-own` (`pk_dust_own.py`, a painted pixel to a pixel), single rows and columns left out until they are as tall as the others, in the others' own tones |
| `sprites/fx/pkMoatSplash` | 7 of 78 x 99 | the wash `still`                                   | the game's own `spMoatSplash`, in the tones of this water. Its last five rows, which end level there, are broken into short strokes by hand in Pixelize (`chatgpt/rework/mended/moat-splash.png` says which pixels stay)        |

### The landing

| picture                          | size         | place                       | from                                                                                                                                                                                                                                                                                                       |
| -------------------------------- | ------------ | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `moat/far-quay-painted`          | 260 x 64     | dress, offset 468, rise -24 | `moat-landing-own`, stone by stone, laid on the rows that he walks on: 192, 184, 176, 184, 176, 168, 160, 152. Under row 200 the painting's own likeness of it                                                                                                                                             |
| `moat/far-quay-foot`             | 283 x 16     | front, p 1, x 455, y 200    | thirteen columns of ripples; the foot of the same picture once more (160 columns), over the near water that would fade out across it; then its likeness turned over, on to the arch at offset 738, with a torn line along the foot of the steps. So every lotus leaf lies on water, wherever the camera is |
| `sprites/lake/pk-ferry-post-far` | 6 of 36 x 73 | the far winch, same frames  | `moat-landing-parts-own`: the post with its drum; the rows of rope go four rows on from frame to frame                                                                                                                                                                                                     |
| `moat/lotus-landing`             | 145 x 25     | front, p 1.15, x 585, y 195 | `moat-landing-parts-own`: a group without its high leaf, two single leaves                                                                                                                                                                                                                                 |
| `terrace` (the court's)          |              | dress, offset 719, rise -64 | what stands past offset 726 is drawn from the court's list alone, so both lists lay it, on one column and row                                                                                                                                                                                              |

The two landing quays stand on the bare fill of the ground (`materials` to offset 728), without the kit's pale tops and leaves.

### What is left of the two jars in narrow places

| cell of `sprites/lake/pk-breakables` | place                                 | from                                                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------ | ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 29                                   | the jar on the stump, camera 6546     | the sixth heap of `dust-and-egrets-own`: the neck of the tall jar on what broke off it, its columns 17 to 35, as wide as the jar stood                                                                                                                                                                                                                                                                |
| 25                                   | the jar by the far winch, camera 6672 | three parts laid one over the other: the lower half of the round jar (the fifth heap, without the shards beside it, which would hang over the edge), on it the wall that stands high and jagged at the left, with its broad broken face (the fourth heap, columns 11 to 27), and a shard of the sixth on the next course, eight rows higher. The half alone has a level rim and reads as a whole bowl |

`pk_moat_painted_shards.py` lays them, in the clay of the whole jar. It writes over what `pk_breakables.py` puts there, so it runs again after
that one. The other breakables of the road leave the wider painted heaps of the Outer Wall (`pk_wall_painted_shards.py`).

The dust under feet, behind heels, under a body and over an edge is the whole mission's: `court-screen.md`, "The small dust".

## What was graded

- Stones: the kinds of the approved walls (sand, pale, rust, brown, umber, two in wine), no two red ones side by side. What feet stand on has the
  sun along its edge, a block has not.
- Serpent: in the honey of our sandstone. The far bank is one quiet brown, with less between its light and its dark.
- Water: `water_at` holds its still tone row by row, warm under the wall, cool and dark (`#313833` to `#2a302d`) under the raft. The pool before the near quay is filled in code: its `fade` and `body` in
  `art/painted-themes/preah-khan.js` are the tones that the painted lake beside it has on the same rows, or the two meet in an upright line.
- The scene has no `grade` of its own, no haze, no streamers: the painting carries its light.

## What moves

The far bank's light, the sun's path and the bridge's likeness rock on the water; the strokes under the raft drift; both groups of lotus ride; the
stump's likeness breaks; the bell swings; the far drum turns as the raft is drawn in; drops fall from the drain's lintel and its water runs out; oil
cups burn; five leaves, and red ones from the last third on. Half way over two herons leave the quay and the winch's post, then Krut's shadow goes
over once, behind whoever fights. A third heron feeds on the low course of the far quay till somebody comes near; it stands while the one on the
quay feeds, and feeds while that stands (the rests of both have one clock, so the quay's bird is the first of the flock). The one on the post is
at rest or cleans its feathers (`frames` of its own in the flock), which neither of the others does. So no two of the three are alike at any beat. No light of the
game's own blinks on the raft (`boards: []`): her logs have the evening painted on them.

## Where the sun stands

Behind the tower as one comes from the galleries, free over the near quay, behind the hood as he casts off (camera -29), free beside it half way
(85), behind the gate and in its open door as he stands on the far quay (364 to 372). From 384 to 476 the court's own storm comes up on the same spot of
the sky, and the light on the water goes with the sun: it is gone before it would stand free on the other side of the gate. `test/unit/data/preah-khan-moat.test.js` holds all of it, and
`preah-khan-moat-shores.test.js` where the water ends, `preah-khan-moat-herons.test.js` where the herons stand.

## Where to photograph it

At camera 85 both sides of the sample are clean. The landing: 372. The omen: 134 to 158, from a ride begun on the near quay. Who starts past
offset 420 sees no shadow, and the two herons still sit.

## In the shared files

The shadow, its place behind the fighters, and the splash of whoever falls in are in files that every mission shares (`data/wing-shadow.js`,
`render/draw-world.js`, `data/lake-washes.js`, `data/fx-sprites-road-shots.js`). The lines are in; only this mission asks for them.

The far bank is drawn at `order: 0.31`, so that it lies before the court's far wood (0.3), which comes in half seen through over its wall.

`shakeOverscan: 'exact'` (`data/missions/specs/23-preah-khan.js`, `render/camera-transform.js`) is this mission's own: the picture is stretched by
the shake, but the shake is not, so a hard blow leaves no part of a pixel bare at the screen's last row and column.

## Old pictures the scripts read

`near-quay`, `drain-water` and `drain-flow-*` in `old/moat/`: the game does not show them, `_near_quay` and `_drain` begin with them.
