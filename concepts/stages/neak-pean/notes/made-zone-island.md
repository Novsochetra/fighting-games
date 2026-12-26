# The Island, painted

One screen, camera fixed. Offsets are from the zone's left wall, rows the screen's. Since 2026-12-26 every stone, tree, wave
and cloud of it is a painting in the painter's own colours, laid at one picture pixel to one world pixel. Scripts only cut,
clean, scale, place, multiply gently and pack (the gate and the torn ends at two sprite pixels, as fighters are). What the older parts below say about drawn stone, ramps, moss, panels, quoins,
the gutter and drawn roots no longer holds; what they say about staging, light, life, the arrival and the fight does.

## What is painted, and from which picture

Pictures are in `chatgpt/rework/` unless another folder is named.

| Thing                                         | Picture                                                      | Script (`np_zone_island*`) | Light laid on it                             |
| --------------------------------------------- | ------------------------------------------------------------ | -------------------------- | -------------------------------------------- |
| paving on two arches, 0-202                   | `il-paving`, broken end `i-paving`, `i-holes`                | `_masonry.py`              | multiply `NOON`, less red                    |
| kerb on one arch, 262-384, and the sunk stair | `il-kerb` (arch, walls), `i-paving` (stair, coping, carving) | `_masonry.py`              | the same                                     |
| the far waves running out in the pool         | the lake's own rows                                          | `_pool.py`                 | none                                         |
| clear water behind the arches                 | `i-deep`                                                     | `_stone.py` (`floor`)      | multiply `CLEAR`                             |
| great tree with its roots, one piece          | `il-tree`                                                    | `_tree.py`                 | none                                         |
| torn ends (`isleBreach`)                      | `i-holes`                                                    | `_breach.py`               | the course behind is in shade                |
| two pedestals, `npPoolSlab28`                 | `i-paving-b`                                                 | `_pedestals.py`            | as the paving                                |
| gate, its garland and lamp                    | `i-gate-first`; the walk behind it `o-far`                   | `np_door.py`               | brick worn to brown, frame to honey grey     |
| sanctuary                                     | `il-nagas` (27 December, the heads new)                      | `_temple.py`, `np_even.py` | a little warmer; air, more toward its foot   |
| stone horse                                   | `il-horse`, the right one (27 December)                      | `_horse.py`, `np_even.py`  | brown ochre, a fifth of air                  |
| lake                                          | `np-water-plane-b` (art folder)                              | `_lake.py`                 | multiply `NOON`; strokes off the path calmed |
| far shore                                     | `np-sky-noon` (art folder), its crowns                       | `_lake.py`                 | air                                          |
| sky with its far towers                       | `np-sky-baray` (art folder)                                  | `_sky.py` (`air`)          | multiply `NOON_AIR`                          |
| great cloud, small clouds                     | `il-cloud`, `il-clouds-small`                                | `_sky.py`                  | a third of air                               |
| sanctuary's reflection                        | the temple's own picture, turned over                        | `_mirror.py`               | alpha, row by row                            |
| lotus and reeds before the corners            | `chatgpt/lotus-sway`, `reeds-front`                          | `_front.py`                | multiply, out of the light                   |
| the well's drum behind the arches             | `d-head`, the drum the raft came up in                       | `_well.py`                 | drowned under the line                       |
| barricade `np-fence`                          | `barricade-break-r2b` (art folder)                           | `np_fence.py`              | multiply, less yellow                        |
| plain tiles `*-np-isle`                       | `c-wall`                                                     | `_tiles.py`                | shade; two or three pixels of them show      |

Made by script, as light or water of a few pixels: leaf shimmer, nets on the vaults, dapples, sparks, her gold (`_glory.py`),
the wet glints on the torn ends. (`_dusk.py` is asked for by nothing since the boss's
dance changed on 26 December: `isleDusk` may go with it.)

## Build order

From `scripts/`, with `~/flux3-env/bin/python`: `np_zone_island.py`, `_stone`, `_life`, `_mirror`, `np_door.py`, `_glory`, `_shade`,
`_pool`, `_pedestals` (then `np_touch.py lay`), `_robbed`, `_front`, `_well`, `_breach`, `_dusk`, `_tiles`; `np_fence.py` stands alone. `_life`, `_mirror`, `_glory`, `_pool`, `_pedestals` and `_front`
print the offsets that `neak-pean-air-island-life.js` holds.

## Measured on the paintings

- Feet: paving row 136 (0-200), kerb row 152 (264-384), the stair's top step row 168 (249-264). Lake line 168, basin line 156.
- Arch mouths under the line: 27-85, 107-165 and 299-355; crowns at rows 159 and 175. `WATERS` (`maiden-places.js`), `RING`
  (`maiden-waters.js`) and the shoals (`neak-pean-drowned.js`) follow them, so neither she nor a fish lies on a pier.
- Past the torn corner (190-203, rows 136-155) `_breach.py` lays the lake's own layers, reflection included. If one of them
  changes, build `_breach.py` again, or its edge shows.

## Round 6, 27 December: mended after the strict judge

What each fault became is in `round6/mended-island.md`, the pictures in `round6/mended-island.jpg`. Where it differs from the
lines below, it holds: no pads in the pool, no root across the stone but the tree's own, a new sanctuary and a new horse.

## Round 5, 26 December: taken away, calmed, joined

Before and after: `round5/after-island.jpg`. `calm.py` at offsets 60, 150 and 330: back 0.62 9 % 20 % 5 % to 0.60 5 % 19 % 4 %, road
0.53 25 % 18 % 3 % to 0.48 6 % 16 % 1 %, foot 0.39 to 0.38 (the water artist's).

- **Sanctuary** (`_temple_cut.py`): the width comes out of the terrace and the stair only. Each naga is lifted whole, seven heads, and
  stands in front of the terrace, 22 and 31 px nearer; the middle is column 236, so the gate hides no head.
- **Lake** (`_lake.py`): the Gallop's calm painted water, greyer; light strokes only in a path under the sanctuary. Its shore is one
  hazy line of crowns. The four moments of the swell, its shimmer, the far sparks and the petals are out.
- **Pool** (`_pads.py`, `is-pads`): the lake's own rows run out over the nearer water in ever fewer waves, and one whole group of pads
  lies over the place where they meet. The two pads cut level are out.
- **Stone** (`_masonry.py`): the paving's right end is broken: a stone lost from the moulding down, dark rubble behind, the old foot
  of the causeway under water. The kerb's stair, wall, coping and carving are one painting now; nothing is lifted.
- **The two stones of the way out** stand on piers (`is-footing`, `np-island/footings.js`), cut at the joints of the bridge's middle
  pier. The piers come up under the stones on the carps' backs. `is-laid` is the stone once more, before the pads, as what lies on
  the plane `road` is drawn over the decks.
- **Left pedestal**: a root of the tree lies across it, pixel for pixel where the tree has it; no black foot line or notch.
- **Gate**: brick 34 % less red, frame to honey grey, the garland its painted orange again, and a shaded walk with an old wall behind
  the doorway. `i-gate.png` was painted a second time at 11:34, smaller and with other proportions; the gate of the game is the first
  one, kept as `i-gate-first.png` (from the picture cache, as the file was overwritten).
- **Her gold and the way out** (`_glory.py`): no beams, no slanted light, no road behind the paving. A soft edge, a narrow path under
  the sanctuary; afterwards light on the painted edges of the gate's steps and on the pale of the walk behind it.
- Out as well: the carp that leapt through her in the pool, the white butterfly, the egret on the sanctuary's stair, the sky's shaft.

Orders: `island-holes`, `island-kerb-b` and `island-sky-b` are cancelled; what they were for is cured with paintings on disk.

## What is weak now

- The strip of nearer water (`fx/island-flood-back`, rows 158-168) is still more turquoise than the lake it meets, and the clear
  water under the arches has a level step of tint at row 190 and straight shafts: the water artist's.
- The gate's pediment still lies under score and coins, as at every road's end.
- The back keeps 19 % hard steps and 4 % near white: the sanctuary's own carving in the noon, and the clouds' tops.

## Before the paintings: how it was composed

One screen, camera fixed. Offsets are from the zone's left wall, rows the screen's.

### What is where

| Where                | What                                                                                                                          |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| rows 0-98            | deep blue sky, a tall cloud tower at 215-310 in the gap right of the clock, a low one at the left edge, small clouds drifting |
| row 98               | the far shore: `chatgpt/far-shore` at 230 px, its clouds cut out, 52% into the air                                            |
| rows 98-150          | the lake: lit strokes that lengthen as they come near, the sun's gold at 0-60 and 260-310                                     |
| 36-260, rows 31-147  | the sanctuary, `chatgpt/round-temple` at 262 px: whole, crown under the bars, a lamp in its door                              |
| 260-300, rows 94-130 | the stone horse in the lake, free of everything                                                                               |
| 0-200, row 136       | the paving on two low arches of cut stones (24-88, 104-168)                                                                   |
| 200-264, row 156     | the right pool, steps going down in it from the kerb, a sunken jar, lotus                                                     |
| 264-384, row 152     | the gate's kerb, a coconut and marigolds, a water stair under the gate's own stair                                            |
| 303-384              | the gate, cut at the edge between its pillar and its window                                                                   |
| both lower corners   | lotus out of the light                                                                                                        |

- The raft goes down as she comes in under it (`sinks` in `neak-pean-well.js`): 16 ticks after she is
  called, over 96, the well's mouth fading off the paving. It is gone in the fight and after it.
- She stands before the sanctuary at 150, so its foot is paler and cooler than its crown
  (`sanctuary()` in `np_zone_island.py`). Keep the paving from 50 to 200 bare: a pot there stands before her.
- When she turns, two shafts of sun come on. The grade's `sun` is laid in 12 px steps that show on this
  sky above about 0.1, so the gold comes from `multiply`, `lift` and the shafts.

### New names

- pictures: `island-sky`, `-clouds`, `-far`, `-temple`, `-front` drawn anew; `island-waterline` is new, dress
  `is-waterline` (`NEAK_PEAN_ISLAND_STONE`), as wide as the screen: arch rings, steps, stair, bed, pads, petals
- scripts: `np_zone_island.py` (run this one), `_kit.py`, `_sky.py`, `_stone.py`. They replace
  `np_layers_temple_isle.py` and `np_layers_temple_isle_far.py`, which nothing runs now: they may go
- `src/render/ride/raft-sinks.js`, its test `test/unit/render/ride/raft-sinks.test.js`

### What is weak

- The gate's pediment lies behind the score and the coins, as at every road's end.
- The left tree is cut by the screen's edge and its trunk is thin.
- The water stair is plain, and the trees of the sanctuary do not move.
- No well head: the raft's bamboo mouth is the only sign of the well, and it is gone once she comes.
- `neakPeanDoorOut` moves with the door's new edge; look at it when the next road starts at it.

### Polish after the judge

Where this differs from what is written above, this holds.

- **Arrival**: the raft lies in a well's head (`ride/np-well-head*.png`, np_zone_island_well.py), two
  shaft layers that come down with the island; when she is called it sinks into the paving and is gone
  (`render/ride/raft-sinks.js`). `np-well-mouth` and the hole in the paving are gone.
- **Sanctuary** (np_zone_island_temple.py): 14 rows shorter, over a strip of lit water behind the paving;
  shaded down the right of each mass, leaf shade on the upper terrace, flatter and cooler behind her
  middle place; reflections and a road of gold glitter; an incense urn beside the stair.
- **Horse, tree, sky**: Balaha's standing shape in lichened stone on a stepped base; a leaning forked
  tree at the left; the cloud towers are a layer of their own that sways 12 px and back (`sway`).
- **Stone before the water** (np_zone_island_joins.py, `dress/is-joins.png`): the lotus moulding and its
  bosses, the piers, the gate's water stair seen from the side, the tree's roots.
- **Gate door** (np_door.py): lower, lit, the lake seen through it. `neakPeanDoor` is now width 288,
  feetY 210, opening [100, 84, 122, 163], steps [0, 67].
- **Slabs**: they keep the kind `npPoolSlab28` and show `npIslePedestalA` and `B` (a platform's `art`).
- **Life**: leaves' shimmer, light on the serpents, the lamp, incense, a leaf and its ring, three egrets,
  two butterflies and a dragonfly behind the fighters.

### Reworked after the second judge

Where this differs from what is written above, this holds. Build order: `np_zone_island.py`, `_joins.py`,
`_life.py`, `_pedestals.py`, `_well.py`, `_wake.py`.

- **One light** (`_light.py`): one run of colours each for the sanctuary, the paving, leaves and moss, all from the
  upper left, shade in deep jade-teal. The sanctuary is gold-cream, so Sovanmacha's red and gold stand off it.
- **Composition**: the sanctuary stands right of the middle, its crown in the free sky between clock and score, the
  cloud over the open lake where she fights, the stone horse small and pale out in the lake (the same lying horse as
  in the Pools), the great tree a dark frame at the left. The pots, the fruit, the leaf tray and the incense bowl are out.
- **Paving** (`_paving.py`, `_masonry.py`, `_moss.py`): a painted frieze of different lotus and scroll units under
  sunk and broken caps, two true arches (`_stone.py`) that open onto the bright lake, gutter spouts at 184 and 276
  that tell why the pools lie lower than the lake, leaf dapples from the tree.
- **Kerb** (`_kerb.py`): a solid wall with bathing steps before it, down between two lotus posts under water.
- **The kit hangs no fringe** here (`np-isle`, `fringe: false`): the stone is painted whole over its tiles.
- **Arrival**: the raft lies in the lake behind the paving. `ride/np-well-arches.png` is the whole face as it comes
  down past the raft, with the clear water's tint laid on, so raft and hero are seen through its arches;
  `ride/np-well-head.png` is the part over the water's line, which lies before the raft till she takes it down.
- **Alive** (`npIsland`, `src/render/scene/ambient/np-island/`): egrets stand in the shallows and go up one after the
  other as she comes; a ring of foam and broken gold where she stands in the lake; the paving is wet after her waves
  and runs off over its edge. Also laps and broken pictures along the shore, light nets on the vaults, drips.
- **Second half** (45% health): `multiply` gold at 0.34 and `lift` at 0.14 turn blue sky to teal, cloud to cream and
  stone to honey, with a second road of gold on the lake and gold sparks. It fades in over 60 ticks of drawn frames,
  so a picture of it needs a frame drawn as she turns.
- **Gate view** (`np_door_light.py`): its horizon is the island's own, and lake fills it down to the sill.
- `np_zone_island_clouds.py` and `_shore.py` were cut from `_sky.py` and `_temple.py`.

What is weak now: the gate's pediment still lies under score and coins; the blocks of the pool's stair are the
plainest stone on the screen; the egrets are white before white cloud in the last part of their flight.

### Reworked after the third judge

Where this differs from what is written above, this holds. Build order: `np_zone_island.py`, `np_door.py` (with the
ComfyUI Python, which has scipy), `_joins.py`, `_shade.py`, `_spout.py`, `_front.py`, `_life.py`, `_glory.py`,
`_pedestals.py`, `_well.py`, `_wake.py`.

- **Arrival**: from tick 561 the drum goes down behind the arches in five pictures of four ticks (`ride/np-well-sinks-*`)
  while the sheet of water still falls; from 581 only the paving's face lies before the raft (`np-well-face`), both
  arches open on the lake. When she comes the raft goes 118 rows down and is seen dimmed through the arches
  (`np-well-curb` has the vaults and is clear where they are).
- **Second half**: the wash is cut to `multiply` 0.16 and `lift` 0.05. Her gold is light now (`_glory.py`,
  `HER_GLORY`): a pixel of low sun on every left edge, a broken road of gold behind her, thin beams under the arches.
- **Sanctuary** (`_temple.py`, `_temple_cut.py`): the serpents and the terrace they lie on have a run of their own,
  `SERPENTS`, honey-white with soft lines; full honey only from the lotus terrace up. Yellow leaf tips are leaves.
- **Paving and kerb** (`_carving.py`, `_paving.py`, `_kerb.py`): one frieze drawn pixel by pixel: 40 px blocks with one
  lotus in the middle, open over the key stones and in bud between, joints only between scrolls, a plain corner stone.
  Both are laid by the same functions; the kerb is the paving 16 rows lower.
- **Arches** (`_arches.py`): all rings end on impost blocks with the pier flush under them. A third arch, drowned to its
  crown, stands under the gate in place of the wide even wall and the water stair with its two posts.
- **Pool's corners** (`_quoins.py`): long and short stones, one gone; the pool's stair goes out of the light.
- **One gutter** (`_spout.py`) at 182 instead of two alike: a hollowed lip, three threads, bubbles, foam in six frames.
- **Shade** (`_shade.py`): contact and cast shade of the pedestals and the gate on the caps and over the edge; the
  tree's shade is dapples in four beats (`LEAF_SHADE`), nothing of it painted into the stone.
- **Before the corners** (`_front.py`): the painted lotus in its four poses and reeds, both swaying; the layer
  `island-front` is gone.
- **Gate**: the second pediment 4 rows lower and in the air behind the first; a landing seen through the doorway, warm
  light in it and down its steps once she is beaten (`WAY_ON`).
- **Fish**: a small shoal keeps the third arch; none swims through the stair.

What is weak now: the gate's pediment still lies under score and coins; the hollow the slab leaves in the paving's end
(`maidenSocket`, the boss's) is drawn over the new frieze and hides half a lotus; the third arch has no life but its fish.

### Reworked after the fourth judge

Where this differs from what is written above, this holds. Build order: `np_zone_island.py`, `np_door.py`, `_joins.py`,
`_shade.py`, `_spout.py`, `_front.py`, `_life.py`, `_mirror.py`, `_glory.py`, `_pedestals.py`, `_well.py`,
`_breach.py`, then `_dusk.py` and `_deep.py`; `np_water_overflow.py` for the arrival's falling sheet, `np_water_small.py` for the wake (`_wake.py` is gone).

- **The tree's roots** (`_roots.py`): each is one spline from the trunk over the coping, down the carved course and into
  the water, with its own bark and the shade it throws. The old crop that ended on the coping's line is gone.
- **Broken places** (`_breach.py`, `isleBreach`): where a pedestal stood, the coping and the carved course are torn to
  a ragged edge, the courses behind show their own top, two blocks lie in the hole and its low pool runs out over the
  lip. The sim's kind is still `maidenSocket`; the picture of that name is gone.
- **Her swimming shape** (`_deep.py`, `isleDeep`): five golds of deep water, no line round her, taken in by the deep a step
  at a time before each wall (`bandsOfDeep`), so no wall cuts her.
- **Her tail under the arch** (`maiden-under-arch.js`): seen from the crown down, dry over the line in her own colours,
  with foam where she goes in.
- **Her dance**: noon goes down by `multiply` (`FX_COLORS.lakeDusk`), so blue stays blue. The roots, the torn end and the
  gate go down with it (`isleDusk`, `drawDuskOnStones`); the lamp's flame on the gate's step burns on.
- **One lake line**, row 168: the pool in the gap is a basin `within` the lake, a place further in on the same water, so
  it has no line of its own. The stair's foot went down with it.
- **The sanctuary in the lake** (`_mirror.py`, `is-mirror`): the temple's picture read upside down in level strokes, cream
  under the serpents and honey under the tower, thinning toward the kerb and swinging in four beats.
- **The great cloud** (`_clouds.py`, `TOWER`, `modelled`): seven steps for five; each billow has a lit shoulder at its
  upper left, blue-grey hollows and undersides below, and the towers lie further off behind the horse.
- **Frieze** (`_panels.py`): a chipped, an overgrown and an open panel among the lotus ones; paving `bcfmbo`, kerb `Cfo`.
- **Danger marks** (`maiden-lane.js`, `maiden-wind-up.js`): a wet red stain, ragged at its ends and foot, on the paving only.
- **The arrival's sheet** (`_sheet.py`): ropes of water with a round lit front that tear apart, in place of even bars.
- **The raft** (`raft-sinks.js`, `raft-laps.js`): the brimming lake laps along it; it tips its far end up, slips off
  backward and goes under behind the pedestal.
- **Gate**: tufts rooted in a joint with a hanging strand, grass and worn stone along its foot; petals in three tones.
- **The screen's two sides** (`is-edge-left`, `is-edge-right`, the lotus four columns wider): no blue sliver as the camera
  shakes. They are `live`, as a zone's laid picture ends at its own columns.

What is weak now: the gate's pediment still lies under score and coins; the third arch has no life but its fish; the
leaf dapples are faint.

## Round 7 (27 December, 02:35)

- **The heads**: `il-nagas`, the sanctuary painted again with fourteen cobras, cut on its own squares by the same script. All that lies on it
  (`is-shore`, `is-shimmer`, `is-ripple`, `is-mirror`, `is-rim`, the robbed ones) is built from it.
- **The healing water** (`npIsland`, part `spring`, `neak-pean-air-island-spring.js`; np_zone_island_spring.py): from the fall of the False
  Naga on it wells up under the door, runs down the stair, then out of the outermost mouth of each naga, and runs as long as the hero is there.
- **The raft**: it lies behind the great tree's trunk (`is-tree-bole`), is dragged to the right over the open lake as it sinks, and its lamp
  goes out with a last smoke (`quench`). `np-well-curb` is 36 columns longer at both sides, so nothing of it shows before the paving.
- **The overload**: the trunk behind the hero is paler and cooler in that dusk (part `duskTree`, `is-tree-dusk`).
- **Build order**: `np_zone_island_stone.py`, `np_zone_island.py`, `_life`, `_mirror`, `_glory`, `_pedestals`, `_well`, `_robbed`, `_spring`.
