# The Four Pools, scene `pools` (zone 3) — what is where

## Round 5, 26 December 2026: taken away, calmed, joined

Before and after: `round5/after-pools.jpg`. Where this section and a later one differ, this one holds.

- **Behind the road**: the temple in the fig's roots (`pool-bank`) lies in the mist (haze .68), its door is no dark hole any more, and
  `pool-far` is out. The air is thinner at the top and at the foot (`air`: `TOP`, `FOOT`). Sanctuary .14 and stone horse .22 of haze
- **Roof** (`roof`, `front`): one dark roof from the way in to offset 700 and again from 890, open over the round sanctuary, laid from
  the strips of `o-canopy`, tables `LAID`, `UNDER`, `CREEPERS`
- **The great root** (`trees_near`, `root_walk`): the walk grows out from behind the giant's own front root, cut along `FRONT_ROOT`.
  Bark, stones, stage and bridges are settled: `np_pools_paint.settled` draws tones 18 % together
- **Stone** (`stone`, `walls`): a step's slab ends the returning water; three worn steps of `o-shaft-a` in place of the mint stair; the
  dry wall hazed .4, its window closed with a brick of its own row
- **Holy heads** (`heads`): elephant, lion and horse in one sandstone with the ox. The horse is the head of `stone-horse` in a niche.
  `spouts` cuts the bend out of each mouth (`pool-bend-*`) and the four beats of the refill (`pool-spout-*`) from `w-spouts`
- **Refill** (`ambient/np-refill.js`): the spout swells in 40 ticks, gives 300 and is gone at 340
- **Stores to hide behind** (`covers`): jars under cloth, and crate, basket and net, from `edge-props`; stand in for `o-silt`
- **Camp**: no thatch (`poolShelter`, which could be stood on, R112), no broken trunk, no lantern; bamboo and rope dry grey-brown
- **Out**: offerings and lamps outside the vault, mushrooms, marigolds, jasmine, incense, coconut, lotus bowl, second egret, windlass,
  gutter, way stone, bud, candle boat, four puddles, dragonflies. The pictures lie in the scratchpad's `unused/pools-round5/`
- **Water things**: the lotus is one still olive picture, the carp brown and gold (`cw-carp`)
- **Leaves that stir**: `POOLS_LIFE` in `neak-pean-life-temple.js` names boxes of the new pictures. New picture, new boxes

Open orders are in `chatgpt/rework/wanted/pools-*.md`, each with its priority:

| Picture                 | Priority | Fills                                                            | Script           |
| ----------------------- | -------- | ---------------------------------------------------------------- | ---------------- |
| `o-pedestals`           | 1        | elephant, lion, horse in their niches; two lotus stones          | `heads`, `lotus` |
| `o-canopy`              | 2        | the roof along the screen's top                                  | `roof`, `front`  |
| `o-silt`                | 2        | covers `poolSilt` (blocks 10 to 13) and `poolLow` (blocks 36 on) | `covers`         |
| `o-ruin-far-b`          | 3        | second length of the ruined wall in `pool-bank`                  | `forest`         |
| `o-kerb` (`pools-kerb`) | 3        | thin kerbs of the lane and the vault's terrace                   | `stone`          |

All of these are painted and cut in. Weak still: the jars under cloth
are seen in the first zone too; the road keeps 15 to 23 % hard edges, over the 12 wished for (`QUIET` in `stone` and `trees_near`).

## Painted anew, 26 December 2026

Every picture of the part up to the hoist is cut from a painting now; a script only cuts, scales by whole pixels (Pixelize), tones
a material with one gentle multiply and packs it. Before and after: `painted-pools.jpg`. `o-*` lie in `chatgpt/rework/`.

| What                                                                            | From which painting                                                                                                    | Script (`np_zone_pools_*.py`)   |
| ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Sky, far, middle and near forest, undergrowth                                   | `o-wood-far-b`, `o-wood-mid`, `o-under`                                                                                | `forest`                        |
| The garden's ruined wall (`pool-bank`)                                          | `o-ruin-far-b`                                                                                                         | `forest`                        |
| The giant and its root walk (`poolRoot`); its boughs                            | `o-giant`; `chatgpt/spung-tree`                                                                                        | `trees_near`, `leaves`, `stand` |
| Strangler fig on the dividing wall                                              | `o-fig`                                                                                                                | `trees_near`, `stone`           |
| Round sanctuary, stone horse, first chapel                                      | `chatgpt/round-temple`, `chatgpt/stone-horse`, `np-mock-pools`, in the painters' own colours again                     | `stones`                        |
| The road's whole stone, one picture over the tiles (`pool-stone`)               | `o-wall`, `o-wall-b`, `o-kit`, `o-corners`, `o-corners-right`, `o-full`                                                | `stone`, `np_pools_masonry`     |
| The corner over the seam with the causeway (`pool-way-corner`)                  | `o-corners`                                                                                                            | `stone`                         |
| The tiles under it (`np-pools`)                                                 | `o-wall`, `o-kit`, `o-corners-right`, `chatgpt/creepers`                                                               | `kit`                           |
| Vault                                                                           | `o-pit`                                                                                                                | `vault`                         |
| Far sides of the full, the emptied and the round pool, its steps                | `o-full`, `o-emptied`, `o-shaft-a`                                                                                     | `walls`                         |
| Bamboo bridge; dredging stage                                                   | `o-bridge`; `chatgpt/dredge-stage`                                                                                     | `decks`                         |
| Lotus stones to step on, two fallen ones on the beds                            | `i-paving-b` on the drained stack of `o-corners`                                                                       | `lotus`                         |
| Stores to hide behind                                                           | `edge-props`                                                                                                           | `covers`                        |
| Spouts: elephant, lion; horse; ox; the bends and the refill                     | `np-spouts`; `chatgpt/stone-horse`; `chatgpt/spout-ox`; `w-spouts`                                                     | `heads`, `spouts`               |
| Drum, stone lotus and lintel on the beds, blocks at the way in                  | `chatgpt/drowned-things`                                                                                               | `garden`, `camp`                |
| Ferns, moss, jug, spade, baskets, mushrooms, squirrel (`pl-*`, `pool-squirrel`) | `np-tile-pool-dress`, `-r2b`, `np-dress-raiders`, `np-water-plants`, `np-life-small`, `np-hoist-gear`, `np-pool-front` | `garden`                        |
| Front plants; the roof of leaves                                                | `chatgpt/reeds-front`; `edge-tree-bank`, `il-tree`                                                                     | `front`, `leaves`               |

By code still, and only light or damp: `pool-air`, `pool-shade`, `pool-sun`, the torch's warmth, the puddles, the weeping joints, the
drips and the silt's cloud (`air`, `shade`, `damp`), and the lamp's glow inside the sanctuary's door.

`np_zone_pools.py [part ...]` makes all of it again, the same pictures every run. Not mine: water (`np_water_pools.py`), the pit and
the gantry (`np_rides_pit.py`, `np_rides_craft.py`), breakables, lotus and lily pads, birds, fish, candles, lantern post (small).

Old drawn pictures (58 `pool*`, 79 `pl-*`, three `hide-*`, 12 decks nobody stood on, `np-pools-back`) lie in the scratchpad's
`unused/pools/`; the scripts that drew them are gone.

What follows was written for the first, drawn dressing: the road, its falls and its waves are still so, the pictures are not.

Blocks are `at(b) = 16b` from the zone's left wall; R is a rise over the road's line (row 184).

## The road, screen by screen

- **b-8 to b4, the sunken lane** (R24 to 56). A root of the first giant tree makes a walk over it
  (`poolRoot`, R88, on through the trunk's flank); candles, ferns and old paving under it, a squirrel on it
- **b4 to b11, chapel one** (R64) over a lit vault with three candles; the elephant spout on its wall
  pours to the lake. Silt heap (cover, empty)
- **b12 to b22, the full pool** (water R48). The dredging stage (`poolDredge`, R88) stands in it on
  braced legs, its bucket swinging on the arm. Under water: sunk lintel, jug, drum, stems, carp. Wave 1
  comes up out of it
- **b23 to b27, the dividing wall** (R72, 80) with the second giant, its roots down the face, a lamp post
  and an egret that flies off
- **b28 to b40, the emptied pool** (focal). The lion spout pours on to a cracked bed (R0) with puddles; the
  punts on trestles (cover, wave 2), a lamp in its niche. Over it the bamboo bridge (72, 64, 64), open for
  two blocks at its end where the steps come up. Once wave 2 is down the water stands at R40
- **b41 to b44, chapel two** (R64) in the arms of a strangler fig
- **b45 to b57, the central pool** (water R48; focal). The round sanctuary with its two nagas, whole, in a
  clearing of light; two stone lotuses to cross on (R72, 56); steps, finial and lintel under water
- **b58 to b66, the camp** (R72, 64). The stone horse whole on the pool's kerb, leaping toward the
  sanctuary; the thatch (`poolShelter`, R112) with its pot, lamp and jar; the third giant; the hoist. Wave 3

## Light and life

Cream clearings between green crowns, one light from the upper left; shafts over the lane, the full pool,
the dry bed and the sanctuary; sun coins on the kerbs; candles at both chapels, in the vault, on leaf
trays. Falls: elephant, lion (own pictures, four beats). Fish in both full pools, leapers, dragonflies,
butterflies, two pairs of swallows, leaves and petals.

## Polish after the judge (2026-12-22)

All 14 faults were worked on. What changed:

- Way in: a weir (`pool-weir`) holds the causeway's water over the lake, so both surfaces stay level
  (`still: true` in the pools' flood). Boundary stone, fallen blocks and a root on the causeway's end.
- Lane, vault, giants: the great root is painted in the trunk's bark (`np_zone_pools_root.py`); the
  vault and the elephant are repainted (`np_zone_pools_vault.py`, `_falls.py`); the second giant is a
  strangler fig, the third a broken trunk, chapel two's tree comes down in two roots
  (`np_zone_pools_giants.py`).
- Emptied pool: small lion under the deck, a post under the bridge, silt bed with drifts, lotus,
  puddles and a stranded punt (`np_zone_pools_bed.py`), a dark wet band on the back wall. The refill
  clips the pour, drowns the puddles and froths while the level moves.
- Stone horse, horse-head spout, camp corner fallen to a wet hollow with a seep
  (`np_zone_pools_camp.py`), plain slab pool floors, kerb stones with their own wear.
- Hoist: the pit is a real shaft (corbelled stone, struts, rope, glow, dressed jambs); cradle and
  gantry regraded to honey timber, the drum moved to the back.
- Near layer: reeds, roots, post and a carved kerb stone in place of the repeated growth and the bud.
- Fish: gold, silver and dark in two sizes, one gold. The painted carp pictures were not touched.

Shared files, small additions: `ambient/loops.js` (a loop with `shows` reads the water line),
`data/missions/floods.js` (`still`), `clear-water/clear-beds.js` (no laps for still water),
`clear-water/weirs.js` + `draw-clear.js` (`drawPour`: falls and froth), causeway dress (the way-in
props), `np_kit_shade_kerb.py` (wear), `np_rides_hoist.py` (`pit`), `np_rides_craft.py` (regrade).

Open, seen while testing, not from this scene: the route test loses 6 HP on the pools' ride (the
exit's new `sack`); `pale-*` dressing lies unused; `draw-clear.js` is two lines over the lint limit.

## The rework after the second judge (2026-12-22)

What stands otherwise than written above:

- **Light** (`np_zone_pools_shade.py`): two sheets over the road's stones, `pool-shade` (multiply) and
  `pool-sun` (lighter). Big leaf shapes of shade, cast shade under lips, decks and roots, walls darker to the
  right, three lit places: the first chapel's step, the dividing wall, the horse's kerb. Shafts land there.
  Its tables `RISES`, `DECKS`, `FACES` copy the ground: change the ground, change them, and run `shade` last
- **Air** (`np_zone_pools_air.py`, layer `pool-air`): green and shut by the giant, gold at the sanctuary, dusty
  at the camp
- **Ground**: dividing wall R72 and 96 (the true high); the bed's steps 16, 40, 64; bridge 80, 72, 64; both
  lotuses R56, so the nagas stand free; the horse's kerb slumped to R56 at b58; `poolShelter` one half block right
- **Spouts** (painted now, `np_water_pools.py`): the lion at full size; the horse's head on a pier pours into the round
  pool; a gutter of chapel one fills the first; the fourth is a jar in a niche of lotus petals
  (`np_zone_pools_pit.py`), over the lake the raiders have muddied
- **Refill**: `ambient/np-refill.js`, `np-refill-water.js`. A burst from the lion's mouth, foam 3 to 8 wide on
  the line, silt brown clearing to jade; the basin rises at its own `pace` 0.2
- **Broken walls** (`np_zone_pools_breaks.py`): a wedge with roots, an undercut under chapel two, the slumped
  kerb, worn edges
- **Camp**: no cook-pot, smoke, second lamp or drum; the breach under the hoist (`pool-pit`, the file behind
  `np-hoist-pit`) with a bucket chain, lamp, spade and baskets; the wheel has a groove and an iron axle
- **Stone** (`np_zone_pools_honey.py`): sanctuary, horse and kerbs on one honey run
- **Leaves before the road** (`np_zone_pools_boughs.py`): fig with aerial roots, broad leaves, bamboo, one each;
  the chapel-two screen has none
- **Far**: the ruin is whole and pale jade; no cut crowns. The egret stands on a stele out of the silt
- Offerings differ: bowls and jasmine; incense and coconut; a lotus bowl
- Out: niche and lamp behind the egret, tray of candles in the first pool, `pool-camp-corner`, `pool-plume`

Pictures nothing uses went to the scratchpad's `unused/pools/`: eight `pools-*` layers, `poolLotusHigh`, `-Low`,
`poolLotus`, `poolStage`, `pool-horse`, `pool-camp-corner`, `pool-plume-*`, `ride/np-hoist-pit`.

### Last changes of the rework

- The stranded punt is grey weathered wood with tan baskets (`np_zone_pools_punt.py`, part `punt`): its orange was the
  skin of the raiders who fight before it.
- The Causeway's far lake no longer stands in the pools' forest (`fade: 'ends'`, see `changed-shared-files.md`).

## The third round, after the strict judge (2026-12-22)

What stands otherwise than written above:

- **Spouts** (`np_zone_pools_heads.py`, part `heads`): the elephant is the painted one, its trunk let down straight; the
  fourth is the painted ox under the stone horse (`np_temple_ox.py`, 44x44, in place of the lotus bud), no jar and no
  man's head (rule 7: no human faces in carving). Each pours one narrow stream with rings and a low splash. The horse's block stands on a
  stepped corbel of its own stone
- **Wall ends** (`np_zone_pools_quoins.py`, part `quoins`): `pool-quoin-*`, corner stones long and short by turns, standing
  out 0 to 6 over the water, moss and roots over them. The `ENDS` table copies the ground's edges: change the ground,
  change it. The shade sheet covers them, ends inside the walls and stops at the lake (row 195), so the lake keeps one tint
- **Beds**: `footing()` in the same script, a course of slabs each cut, chipped and mossed by itself over a shaded recess
  and brick corbels; a different one under each pool; two seep (`pool-weep`)
- **Refill** (`ambient/np-refill-water.js`): the water takes on jade by its depth (0.16 at the line, 0.42 at the bed) and
  no longer recolours what lies in it. Caustics, a school of fry and one gold carp come with it
- **Emptied bed**: far wall cooler, flatter and hazed below its tide line; what fell lies in two groups, under the lion
  and by the steps; the middle is bare. The punt is out
- **Light**: a soft green veil at 300 to 700 with one shaft standing in it over the lion (`VEIL`, `SHAFTS` in
  `np_zone_pools_air.py`); the same shaft lies on the bridge, his brow, the wall and the bed in `pool-sun`. Leaf shade on
  the bridge and the upper courses
- **Lamps**: the candle boat and the pit's lantern are pieces without the common halo; the boat has a small weak warmth.
  The cradle's torch lights the thatch, the posts and the kerb only (`pool-torch-warm`, `np_zone_pools_hoist.py`)
- **Pit**: one thick rope with the painted bucket, tipped and dripping, in place of the chain; lamplight by whole stones
- **Hoist**: `pool-gantry`, the ride's sheer-legs weathered, their heads in leaf shade so they do not shine through the bars
- **Breakables**: no basket; a jug on the bridge off the tower's axis, the pot at the kerb's right edge clear of the fig
- **Chapel one**: a narrower heap 5 further right with one basket at its foot (cover 44 wide); the stage's bamboo a step
  greyer. A bush hides the bit of far wall that showed as a brown lump behind the horse's stream

Pictures and scripts nothing uses went to the scratchpad's `unused/pools/`: `pool-jar-*`, `pool-teeth-*`,
`pool-trunk-water-*`, `pool-punt` and its script.

- **Crate** before the zone: on the level floor under the giant's root (`crate: at(-3)`), as its old place was a step's edge
